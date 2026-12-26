#!/usr/bin/env python3
"""Shared helpers for the t3meem scripts.

The module is deliberately dependency-free (stdlib + ``curl``) because the
project runs on plain runners without pip installs.

Contents
--------
* cached HTTP fetching (``fetch_page`` / ``fetch``) with retries, status codes,
  atomic cache writes and an opt-in insecure-TLS fallback for public Saudi
  government sites that omit intermediate certificates from their chain;
* JSON load/save helpers (atomic writes);
* Arabic text normalisation and archived-item matching;
* date helpers (Arabic/Gregorian/Hijri conversion, Friday enumeration);
* classification helpers shared by the ledger, monitor and tests.

Environment knobs
-----------------
T3MEEM_HTTP_CACHE  cache directory (default ``/tmp/t3meem-harvest/http``)
T3MEEM_HTTP_TTL    seconds a cached response stays fresh (default 900; 0 disables cache reads)
"""
from __future__ import annotations

import datetime
import hashlib
import html
import json
import os
import re
import subprocess
import tempfile
import threading
import time
import urllib.parse as up
from urllib.parse import unquote
from pathlib import Path
from typing import Any, Iterable

# COMPLIANCE_BASELINE_V1 — honest descriptive crawler identity, no browser impersonation.
UA = 't3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)'
BROWSER_HEADERS: list[str] = []
# Backwards-compatible alias for callers that expect curl args.
HDRS = [x for h in BROWSER_HEADERS for x in ('-H', h)]

CACHE_DIR = Path(os.environ.get('T3MEEM_HTTP_CACHE', '/tmp/t3meem-harvest/http'))
TTL = int(os.environ.get('T3MEEM_HTTP_TTL', '900'))

# curl exit codes that usually mean a server sent an incomplete certificate chain.
SSL_RCS = {35, 51, 53, 54, 58, 59, 60, 64, 66, 77, 80, 82, 83, 90, 91}

# --------------------------------------------------------------------------
# Compliance controls: blocklist, robots.txt (RFC 9309), polite rate
# --------------------------------------------------------------------------
POLITE_DELAY = float(os.environ.get('T3MEEM_MIN_HOST_DELAY', '1.0'))
ROBOTS_TTL = int(os.environ.get('T3MEEM_ROBOTS_TTL', '3600'))
REPO_ROOT = Path(__file__).resolve().parents[4]
BLOCKLIST_PATH = REPO_ROOT / '_data' / 'compliance_blocklist.json'
ROBOTS_CACHE: dict[str, dict[str, Any]] = {}
_HOST_NEXT: dict[str, float] = {}
_HOST_LOCK = threading.Lock()


def compliance_blocklist() -> dict[str, Any]:
    try:
        data = json.loads(BLOCKLIST_PATH.read_text(encoding='utf-8'))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def compliance_block_reason(url: str) -> str:
    """Return a reason string when ``url`` is barred by our compliance blocklist."""
    try:
        host = (up.urlsplit(url).hostname or '').lower()
    except Exception:
        host = ''
    bl = compliance_blocklist()
    for h in bl.get('blocked_hosts') or []:
        h = str(h).lower().strip()
        if h and (host == h or host.endswith('.' + h)):
            return f'host {host} is compliance-blocked'
    for pref in bl.get('blocked_url_prefixes') or []:
        if pref and url.startswith(str(pref)):
            return 'URL prefix is compliance-blocked'
    return ''


def _origin_of(url: str) -> str:
    p = up.urlsplit(url)
    return f'{p.scheme}://{p.netloc}'


def _polite_wait(url: str, delay: float) -> None:
    if delay <= 0:
        return
    origin = _origin_of(url)
    now = time.time()
    with _HOST_LOCK:
        wait = max(0.0, _HOST_NEXT.get(origin, 0.0) - now)
        _HOST_NEXT[origin] = now + wait + delay
    if wait > 0:
        time.sleep(wait)


def _parse_robots(body: str) -> list[dict[str, Any]]:
    '''Parse robots.txt into groups with RFC 9309 longest-match rules.'''
    groups: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    saw_rule = False
    for raw in (body or '').splitlines():
        line = raw.split('#', 1)[0].strip()
        if not line or ':' not in line:
            continue
        key, val = line.split(':', 1)
        key = key.strip().lower(); val = val.strip()
        if key == 'user-agent':
            if cur is None or saw_rule:
                cur = dict(agents=[], rules=[], crawl_delay=None)
                groups.append(cur)
                saw_rule = False
            cur['agents'].append(val.lower())
        elif key in ('allow', 'disallow') and cur is not None:
            saw_rule = True
            cur['rules'].append((key == 'allow', val))
        elif key == 'crawl-delay' and cur is not None:
            try:
                cur['crawl_delay'] = float(val)
            except Exception:
                pass
    return groups


def _matching_robot_groups(groups: list[dict[str, Any]]) -> list[dict[str, Any]]:
    token = UA.split('/', 1)[0].lower()
    specific = []
    wildcard = []
    for g in groups:
        agents = g.get('agents') or []
        if any(a and a != '*' and (token.startswith(a) or a in token) for a in agents):
            specific.append(g)
        elif any(a == '*' for a in agents):
            wildcard.append(g)
    return specific if specific else wildcard


def _robots_allows(groups: list[dict[str, Any]], url: str) -> bool:
    if not groups:
        return True
    matched = _matching_robot_groups(groups)
    parsed = up.urlsplit(url)
    target = unquote(parsed.path or '/')
    if parsed.query:
        target += '?' + unquote(parsed.query)
    if not target.startswith('/'):
        target = '/' + target
    best_len = -1
    best_allow = True
    for g in matched:
        for allow, pattern in g.get('rules') or []:
            if pattern == '':
                if not allow:
                    # Empty Disallow means allow everything; ignore.
                    continue
                pat = ''
            else:
                pat = unquote(pattern)
            end_anchor = pat.endswith('$')
            if end_anchor:
                pat = pat[:-1]
            rx = ''
            for ch in pat:
                if ch == '*':
                    rx += '.*'
                else:
                    rx += re.escape(ch)
            regex = '^' + rx + ('$' if end_anchor else '')
            if re.match(regex, target):
                plen = len(pattern)
                if plen > best_len or (plen == best_len and allow):
                    best_len = plen
                    best_allow = allow
    return best_allow if best_len >= 0 else True


def robots_decision(url: str, timeout: int = 10) -> dict[str, Any]:
    """Fetch/cache robots.txt for the URL host and evaluate our UA (RFC 9309).

    Conservative failure handling: 401/403 -> disallow all; 404/410 -> allow all;
    429/5xx/network/HTML-shell -> treat robots as unavailable (disallow until it
    can be read), so no scrape runs blind.
    """
    origin = _origin_of(url)
    now = time.time()
    cached = ROBOTS_CACHE.get(origin)
    if cached and now - cached['at'] < ROBOTS_TTL:
        return _eval_robots(cached, url)
    robots_url = origin + '/robots.txt'
    res = _curl_once(robots_url, timeout=timeout, headers=None, insecure=False)
    entry: dict[str, Any] = dict(at=now, robots_url=robots_url, http_status=res.get('status') or 0,
                                 crawl_delay=None, groups=[], allow_all=False,
                                 disallow_all=False, error='', body=(res.get('body') or '')[:200000])
    rc, status = res.get('rc'), int(res.get('status') or 0)
    body = res.get('body') or ''
    ctype = (res.get('content_type') or '').lower()
    if rc == 0 and 200 <= status < 300:
        if body.strip() and 'html' in ctype and 'user-agent' not in body.lower():
            entry['disallow_all'] = True
            entry['error'] = 'robots_unavailable'
        else:
            groups = _parse_robots(body)
            entry['groups'] = groups
            matched = _matching_robot_groups(groups)
            delays = [float(g['crawl_delay']) for g in matched if g.get('crawl_delay') is not None]
            entry['crawl_delay'] = max(delays) if delays else None
    elif rc == 0 and status in (401, 403):
        entry['disallow_all'] = True
        entry['error'] = 'robots_forbidden'
    elif rc == 0 and 400 <= status < 500 and status != 429:
        # 404/410 and other client errors: robots unavailable, no rules (RFC 9309).
        entry['allow_all'] = True
    else:
        entry['disallow_all'] = True
        entry['error'] = 'robots_unavailable' if rc == 0 else 'robots_unreachable'
    ROBOTS_CACHE[origin] = entry
    return _eval_robots(entry, url)


def _eval_robots(entry: dict[str, Any], url: str) -> dict[str, Any]:
    out = dict(robots_url=entry['robots_url'], http_status=entry['http_status'],
               crawl_delay=entry['crawl_delay'], allowed=True, error='')
    if entry.get('disallow_all'):
        out['allowed'] = False
        out['error'] = entry.get('error') or 'robots_disallowed'
        return out
    if entry.get('allow_all'):
        return out
    groups = entry.get('groups') or []
    if not _robots_allows(groups, url):
        out['allowed'] = False
        out['error'] = 'robots_disallowed'
    return out


_META_TAG_RE = re.compile(r'<meta\b[^>]*>', re.I)
_META_ROBOTS_NAME_RE = re.compile(r'name=["\']?\s*robots\s*["\']?', re.I)
_META_ROBOTS_CONTENT_RE = re.compile(r'content=["\']([^"\']*)["\']', re.I)


def meta_robots_flags(body: str) -> set[str]:
    '''Directives from ``<meta name="robots">`` tags (noindex/nofollow/none).

    Sites under maintenance (e.g. saso.gov.sa) serve ``noindex,nofollow``; we
    honour them by not indexing page content and not following its links.
    '''
    flags: set[str] = set()
    for tag in _META_TAG_RE.findall(body or ''):
        if not _META_ROBOTS_NAME_RE.search(tag):
            continue
        cm = _META_ROBOTS_CONTENT_RE.search(tag)
        if not cm:
            continue
        for token in re.split(r'[,\s]+', cm.group(1).lower()):
            if token in ('noindex', 'nofollow', 'none'):
                flags.add(token)
    return flags


def check_url_compliance(url: str, respect_robots: bool = True) -> tuple[bool, str]:
    """Central gate for scripts that call curl directly."""
    reason = compliance_block_reason(url)
    if reason:
        return False, 'compliance_blocked'
    if respect_robots:
        d = robots_decision(url)
        if not d['allowed']:
            return False, d['error']
    return True, ''


_UNSAFE_HEADER_PREFIXES = ('user-agent:', 'sec-ch-ua', 'sec-fetch-', 'upgrade-insecure-requests',
                            'referer:', 'origin:', 'accept-language:')

AR_MONTHS = {
    'يناير': 1, 'فبراير': 2, 'مارس': 3, 'أبريل': 4, 'ابريل': 4, 'مايو': 5, 'يونيو': 6,
    'يوليو': 7, 'أغسطس': 8, 'اغسطس': 8, 'سبتمبر': 9, 'أكتوبر': 10, 'اكتوبر': 10,
    'نوفمبر': 11, 'ديسمبر': 12,
}
SHAREHOLDER = ('تعميم المساهمين', 'تعميم مساهمي', 'مستند العرض الموجه لمساهمي')
# Press releases / news cards that are clearly not circulars (keyword -> reason).
NON_CIRCULAR = (
    ('تستطلع', 'استطلاع رأي عام على مشروع (غير ملزم)'),
    ('إعلان من هيئة السوق المالية بشأن الموافقة على طرح', 'إعلان طرح وحدات صندوق (قرار فردي)'),
    ('إلغاء الترخيص', 'قرار ترخيص (فردي)'),
    ('الترخيص', 'قرار ترخيص (فردي)'),
    ('التصريح', 'تصريح تجربة تقنية مالية (فردي)'),
    ('تغيير اسم', 'تغيير اسم شركة (إجراء فردي)'),
    ('موافقة الهيئة على', 'موافقة على طلب شركة (قرار فردي)'),
    ('توافق على تسجيل', 'موافقة على تسجيل (قرار فردي)'),
    ('قبول طلب', 'قبول طلب/دعوى (إجراء فردي)'),
    ('تتويج', 'خبر مؤسسي'),
    ('المنظمة الدولية', 'خبر مؤسسي'),
    ('تطلق', 'خبر/خدمة'),
    ('تفعّل', 'خبر/خدمة'),
    ('تصدر تقريرها', 'خبر مؤسسي'),
    ('تبدأ استقبال', 'خبر'),
    ('انضمام سوق', 'خبر'),
    ('السديري يرفع', 'خبر'),
    ('توضح', 'توضيح صحفي لتعديل لائحة (التعديل نفسه لائحة — ليس تعميمًا)'),
)

ITEM_KEYS_FOR_MATCH = ('title', 'note', 'source', 'num', 'entity')
BLOCK_PAGE_RE = re.compile(
    r'(just a moment|validation request|access unavailable|تعذر الوصول إلى الصفحة|'
    r'checking your browser|enable javascript and cookies|attention required|access denied)',
    re.I,
)
# Size-independent WAF interstitial titles (large pages such as the mos.gov.sa
# «تعذّر الوصول | Access Unavailable» WAF page, ~30 KB, are still blocked pages).
BLOCK_TITLE_RE = re.compile(
    r'<title[^>]*>[^<]{0,160}?(access unavailable|access denied|تعذ[ّر]+ الوصول|'
    r'request rejected|just a moment|attention required)',
    re.I,
)
# F5 ASM / BIG-IP interception pages (e.g. www.stats.gov.sa): positive content
# signatures that mean the response is a WAF block/challenge, not real content.
# These must be detected regardless of page size (TSPD challenges can exceed 6KB).
F5_BLOCK_RE = re.compile(
    r'(request rejected|the requested operation was rejected|'
    r'tspd_?\d+|support id\s*[:=]|bobcmn|the requested url .* was rejected)',
    re.I,
)


def is_blocked_page(body: str | None) -> bool:
    """Detect WAF / JS-challenge / F5 ASM pages so they are never counted as healthy."""
    body = body or ''
    if F5_BLOCK_RE.search(body[:20000]):
        return True
    # WAF interstitials can exceed 6 KB (e.g. www.mos.gov.sa «تعذّر الوصول |
    # Access Unavailable» page is ~30 KB); match their <title> at any body size.
    if BLOCK_TITLE_RE.search(body[:2000]):
        return True
    if len(body) > 6000:
        return False
    return bool(BLOCK_PAGE_RE.search(body[:6000]))


# --------------------------------------------------------------------------
# JSON helpers
# --------------------------------------------------------------------------

def load_json(path: str | os.PathLike, default: Any = None) -> Any:
    """Load a JSON file, returning ``default`` when it does not exist or is empty."""
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return default
    with p.open(encoding='utf-8') as fh:
        return json.load(fh)


def save_json(path: str | os.PathLike, obj: Any, indent: int = 1) -> None:
    """Atomically write JSON (UTF-8, Arabic preserved)."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=p.name + '.', suffix='.tmp', dir=str(p.parent))
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as fh:
            json.dump(obj, fh, ensure_ascii=False, indent=indent)
            fh.write('\n')
        os.replace(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


# --------------------------------------------------------------------------
# Cached HTTP
# --------------------------------------------------------------------------

def cache_path(url: str) -> Path:
    return CACHE_DIR / (hashlib.sha1(url.encode('utf-8')).hexdigest() + '.html')


def _meta_path(url: str) -> Path:
    return cache_path(url).with_suffix('.meta.json')


def _read_cache(url: str) -> dict[str, Any] | None:
    p = cache_path(url)
    if not p.exists():
        return None
    try:
        body = p.read_text(encoding='utf-8', errors='ignore')
    except OSError:
        return None
    meta = load_json(_meta_path(url), {}) or {}
    return {
        'body': body,
        'http_status': int(meta.get('http_status') or 200),
        'final_url': meta.get('final_url') or url,
        'content_type': meta.get('content_type') or '',
        'tls_insecure': bool(meta.get('tls_insecure')),
        'mtime': p.stat().st_mtime,
    }


def _curl_once(url: str, timeout: int, headers: Iterable[str] | None, insecure: bool) -> dict[str, Any]:
    """One curl attempt. Returns rc/status/final_url/content_type/body/error."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix='t3meem-http-', suffix='.body', dir=str(CACHE_DIR))
    os.close(fd)
    cmd = [
        'curl', '-sS', '-L', '--compressed',
        '--max-time', str(timeout), '--connect-timeout', str(max(5, min(15, timeout))),
        '-A', UA,
    ]
    if insecure:
        cmd.append('-k')
    extra_headers = []
    for h in list(BROWSER_HEADERS) + list(headers or []):
        low = str(h).strip().lower()
        if any(low.startswith(pref) for pref in _UNSAFE_HEADER_PREFIXES):
            continue
        extra_headers.append(str(h))
    for h in extra_headers:
        cmd += ['-H', h]
    cmd += ['-o', tmp_name, '-w', '%{http_code}\\n%{url_effective}\\n%{content_type}', url]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 15)
    except Exception as exc:  # pragma: no cover - depends on environment
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        return dict(rc=-1, status=0, final_url=url, content_type='', body='',
                    error=f'{type(exc).__name__}: {exc}')
    lines = (proc.stdout or '').splitlines()
    try:
        status = int(lines[0]) if lines else 0
    except ValueError:
        status = 0
    final_url = lines[1] if len(lines) > 1 else url
    content_type = lines[2] if len(lines) > 2 else ''
    try:
        body = Path(tmp_name).read_bytes().decode('utf-8', errors='replace')
    except OSError:
        body = ''
    finally:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
    err = ''
    if proc.returncode != 0:
        err_lines = [ln.strip() for ln in (proc.stderr or '').splitlines() if ln.strip()]
        # Drop the generic "More details here" noise line.
        err_lines = [ln for ln in err_lines if not ln.startswith('More details')]
        err = err_lines[-1] if err_lines else f'curl exit {proc.returncode}'
    return dict(rc=proc.returncode, status=status, final_url=final_url,
                content_type=content_type, body=body, error=err)


def _status_error(rc: int, error: str) -> str:
    if rc == 6:
        return 'dns_error'
    if rc == 7:
        return 'connect_error'
    if rc == 28:
        return 'timeout'
    if rc in SSL_RCS:
        return 'tls_error'
    if rc in (56, 52, 18, 92):
        return 'network_error'
    return error or f'curl exit {rc}'


def fetch_page(url: str, ttl: int | None = None, force: bool = False, timeout: int = 30,
               headers: Iterable[str] | None = None, insecure_fallback: bool = False,
               allow_stale: bool = True, retries: int = 1, respect_robots: bool = True) -> dict[str, Any]:
    """COMPLIANCE_FETCH_V1 — Fetch a URL with compliance gates, caching, retries and polite rate limiting.

    Compliance behaviour (enforced before every network request):
    * ``_data/compliance_blocklist.json`` hosts/prefixes are never contacted;
    * robots.txt is fetched/cached and evaluated with our honest UA; a disallowed
      or unavailable robots policy blocks the request (error ``robots_*``);
    * Crawl-delay (or at least ``POLITE_DELAY``) is respected per host;
    * TLS verification is strict by default — no silent ``curl -k`` fallback
      unless ``T3MEEM_ALLOW_INSECURE_TLS=1`` is explicitly set by an operator.
    """
    ttl = TTL if ttl is None else ttl
    block_reason = compliance_block_reason(url)
    if block_reason:
        return dict(ok=False, url=url, final_url=url, http_status=0, content_type='',
                    body='', error='compliance_blocked', tls_insecure=False,
                    from_cache=False, stale_cache=False)
    delay = POLITE_DELAY
    if respect_robots:
        decision = robots_decision(url)
        if not decision['allowed']:
            return dict(ok=False, url=url, final_url=url,
                        http_status=int(decision.get('http_status') or 0),
                        content_type='', body='', error=decision['error'],
                        tls_insecure=False, from_cache=False, stale_cache=False)
        delay = max(delay, float(decision.get('crawl_delay') or 0))
    p = cache_path(url)
    cached = _read_cache(url) if p.exists() else None
    if not force and ttl > 0 and cached and time.time() - cached['mtime'] < ttl:
        return dict(ok=True, url=url, final_url=cached['final_url'], http_status=cached['http_status'],
                    content_type=cached['content_type'], body=cached['body'], error='',
                    tls_insecure=cached['tls_insecure'], from_cache=True, stale_cache=False,
                    meta_robots=sorted(meta_robots_flags(cached['body'])))

    last: dict[str, Any] = {}
    tls_insecure = False
    attempts = max(1, retries + 1)
    allow_insecure = bool(insecure_fallback and os.environ.get('T3MEEM_ALLOW_INSECURE_TLS') == '1')
    for attempt in range(attempts):
        _polite_wait(url, delay)
        res = _curl_once(url, timeout, headers, insecure=False)
        tls_insecure = False
        if res['rc'] in SSL_RCS and allow_insecure:
            res = _curl_once(url, timeout, headers, insecure=True)
            tls_insecure = True
        last = res
        transient = res['rc'] in (18, 28, 52, 56, 92) or res['status'] >= 500
        if res['rc'] == 0 and 200 <= res['status'] < 400 and res['body']:
            break
        if not transient or attempt == attempts - 1:
            break
        time.sleep(1.0)

    rc, status, body = last.get('rc', -1), int(last.get('status') or 0), last.get('body') or ''
    if rc == 0 and 200 <= status < 400 and body:
        meta = dict(http_status=status, final_url=last.get('final_url') or url,
                    content_type=last.get('content_type') or '', tls_insecure=tls_insecure,
                    fetched_at=datetime.datetime.now().isoformat(timespec='seconds'))
        fd, tmp_name = tempfile.mkstemp(prefix='t3meem-cache-', suffix='.tmp', dir=str(CACHE_DIR))
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as fh:
                fh.write(body)
            os.replace(tmp_name, p)
            save_json(_meta_path(url), meta)
        finally:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
        return dict(ok=True, url=url, final_url=meta['final_url'], http_status=status,
                    content_type=meta['content_type'], body=body, error='',
                    tls_insecure=tls_insecure, from_cache=False, stale_cache=False,
                    meta_robots=sorted(meta_robots_flags(body)))

    if rc == 0:
        if status >= 400:
            err = f'http_{status}'
        elif not body:
            err = 'empty_body'
        else:
            err = f'http_{status}'
    else:
        err = _status_error(rc, last.get('error') or '')
    out = dict(ok=False, url=url, final_url=last.get('final_url') or url, http_status=status,
               content_type=last.get('content_type') or '', body='', error=err,
               tls_insecure=bool(tls_insecure), from_cache=False, stale_cache=False)
    if allow_stale and cached:
        out['body'] = cached['body']
        out['stale_cache'] = True
    return out

def fetch(url: str, ttl: int | None = None, force: bool = False, timeout: int = 35,
          headers: Iterable[str] | None = None) -> str:
    """GET a URL and return its body (backwards-compatible helper).

    Falls back to a stale cached copy if the live request fails, matching the
    historical behaviour expected by the existing harvesters.
    """
    page = fetch_page(url, ttl=ttl, force=force, timeout=timeout, headers=headers, allow_stale=True)
    return page['body'] if page['body'] else ''


# --------------------------------------------------------------------------
# Text / Arabic helpers
# --------------------------------------------------------------------------

def norm_ws(s: str | None) -> str:
    return re.sub(r'\s+', ' ', html.unescape(s or '')).strip()


def strip_tags(s: str | None) -> str:
    """Remove scripts/styles/tags and collapse whitespace."""
    s = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', ' ', s or '', flags=re.I)
    return norm_ws(re.sub(r'<[^>]+>', ' ', s))


def norm(s: str | None) -> str:
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s or '')
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ؤ', 'و'), ('ئ', 'ي')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip().lower()


def item_hay(it: dict[str, Any]) -> str:
    return norm(' '.join(str(it.get(k) or '') for k in ITEM_KEYS_FOR_MATCH))


def item_matches(it: dict[str, Any], title: str, extra_nums: Iterable[str] = ()) -> bool:
    """Does archived item ``it`` correspond to candidate ``title`` (or number)?"""
    nums = [str(n) for n in extra_nums if n]
    it_num = str(it.get('num') or '')
    hay = item_hay(it)
    for n in nums:
        if n == it_num or n in it_num or n in hay:
            return True
    t = norm(title)
    if not t:
        return False
    if t[:45] in hay or (len(t) > 30 and t[:30] in hay):
        return True
    ih = norm(it.get('title') or '')
    if len(ih) > 25 and (ih[:30] in t or ih[:45] in t):
        return True
    words = [w for w in re.findall(r'[\w\u0600-\u06FF]+', t) if len(w) >= 4]
    if len(words) >= 3:
        hit = sum(1 for w in words if w in hay)
        if hit / len(words) >= 0.6:
            return True
    return False


def find_archived(items: Iterable[dict[str, Any]], title: str, extra_nums: Iterable[str] = ()) -> str | None:
    for it in items:
        if item_matches(it, title, extra_nums):
            return it.get('id')
    return None


def item_blob(it: dict[str, Any], keys: Iterable[str] = ('source', 'note')) -> str:
    """Concatenate the text fields of an archived item used for URL/file matching."""
    return ' '.join(str(it.get(k) or '') for k in keys)


def archived_by_paths(items: Iterable[dict[str, Any]], title: str, paths: Iterable[str] = (),
                      extra_nums: Iterable[str] = (), keys: Iterable[str] = ('source', 'note')) -> str | None:
    """Match a candidate by URL path/filename in an item's blob, then by title/number.

    The per-item loop mirrors the historic behaviour of both the ledger and the
    monitor (a path match on any item or a title match on the current item wins).
    """
    paths = [str(p) for p in paths if p]
    for it in items:
        blob = item_blob(it, keys)
        if any(p in blob for p in paths) or item_matches(it, title, extra_nums):
            return it.get('id')
    return None


def classify_non_circular(title: str) -> str | None:
    """Return the documented exclusion reason when a CMA card is clearly not a circular."""
    for key, reason in NON_CIRCULAR:
        if key in (title or ''):
            return reason
    return None


def sweep_entry_for_authority(au: dict[str, Any], sweeps: dict[str, Any]) -> dict[str, Any]:
    """Return the manual sweep record that applies to an authority (or ``{}``)."""
    aid = au.get('id', '')
    if au.get('ledger') is False:
        return sweeps.get(au.get('sweep_key') or aid) or {}
    return (sweeps.get('authorities') or {}).get(aid) or {}


# --------------------------------------------------------------------------
# Date helpers
# --------------------------------------------------------------------------

ISO_DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def valid_iso(value: Any) -> bool:
    """True for a real calendar date formatted exactly ``YYYY-MM-DD``."""
    if not isinstance(value, str) or not ISO_DATE_RE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def _valid_iso(y: int, m: int, d: int) -> str:
    try:
        return datetime.date(y, m, d).isoformat()
    except ValueError:
        return ''


def parse_date_flexible(s: str | None) -> str:
    """Parse common Gregorian date formats into ``YYYY-MM-DD`` (or '').

    Handles ISO, ``YYYY/MM/DD``, ``DD/MM/YYYY`` with unambiguous fallback,
    Arabic-month dates (``20 نوفمبر 2026``) and leading/trailing text.
    """
    if not s:
        return ''
    s = str(s).strip()
    m = re.search(r'\b(\d{4})[-/](\d{1,2})[-/](\d{1,2})\b', s)
    if m:
        return _valid_iso(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r'\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b', s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12 >= b:
            return _valid_iso(y, b, a)  # DD/MM/YYYY
        if b > 12 >= a:
            return _valid_iso(y, a, b)  # MM/DD/YYYY (HRSD-style)
        return _valid_iso(y, b, a) or _valid_iso(y, a, b)
    m = re.search(r'\b(\d{1,2})\s+(' + '|'.join(map(re.escape, AR_MONTHS)) + r')\s+(\d{4})\b', s)
    if m:
        return _valid_iso(int(m.group(3)), AR_MONTHS[m.group(2)], int(m.group(1)))
    return ''


def h2g(h: str | None) -> str:
    """Approximate Hijri (YYYY-MM-DD) -> Gregorian ISO date (Kuwaiti algorithm)."""
    try:
        y, m, d = map(int, str(h or '').split('-'))
    except Exception:
        return ''
    jd = int((11 * y + 3) / 30) + 354 * y + 30 * m - int((m - 1) / 2) + d + 1948440 - 385
    if jd > 2299160:
        l_ = jd + 68569
        n = (4 * l_) // 146097
        l_ -= (146097 * n + 3) // 4
        i = (4000 * (l_ + 1)) // 1461001
        l_ = l_ - (1461 * i) // 4 + 31
        j = (80 * l_) // 2447
        day = l_ - (2447 * j) // 80
        l_ = j // 11
        month = j + 2 - 12 * l_
        year = 100 * (n - 49) + i + l_
        return _valid_iso(year, month, day)
    return ''


def fridays(since: str, until: str) -> list[str]:
    d0, d1 = datetime.date.fromisoformat(since), datetime.date.fromisoformat(until)
    out, d = [], d0
    while d <= d1:
        if d.weekday() == 4:
            out.append(d.isoformat())
        d += datetime.timedelta(days=1)
    return out


def is_circularish(title: str, kind: str = '') -> bool:
    if any(k in (title or '') for k in ('تعمم', 'تعميم')):
        return True
    if kind == 'PR' and 'تهيب' in (title or ''):
        return True
    if 'تعتمد الأحكام التنظيمية' in (title or ''):
        return True
    return False


def inspection_fresh(entry: dict[str, Any] | None, min_date: str) -> bool:
    """True when an automated website inspection is healthy, fresh and has no pending candidates."""
    if not entry or entry.get('status') != 'ok':
        return False
    if (entry.get('date') or '') < (min_date or ''):
        return False
    if entry.get('new'):
        return False
    return True
