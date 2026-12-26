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
import time
from pathlib import Path
from typing import Any, Iterable

UA = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
    '(KHTML, like Gecko) Chrome/122.0 Safari/537.36'
)
BROWSER_HEADERS = [
    # Do not send a long explicit Accept header: some .gov.sa servers (e.g. MOH)
    # reset connections on it while accepting curl's default `Accept: */*`.
    'Accept-Language: ar,en;q=0.9',
    'Upgrade-Insecure-Requests: 1',
]
# Backwards-compatible alias for callers that expect curl args.
HDRS = [x for h in BROWSER_HEADERS for x in ('-H', h)]

CACHE_DIR = Path(os.environ.get('T3MEEM_HTTP_CACHE', '/tmp/t3meem-harvest/http'))
TTL = int(os.environ.get('T3MEEM_HTTP_TTL', '900'))

# curl exit codes that usually mean a server sent an incomplete certificate chain.
SSL_RCS = {35, 51, 53, 54, 58, 59, 60, 64, 66, 77, 80, 82, 83, 90, 91}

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


def is_blocked_page(body: str | None) -> bool:
    """Detect tiny WAF / JS-challenge pages so they are never counted as healthy checks."""
    body = body or ''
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
    for h in list(BROWSER_HEADERS) + list(headers or []):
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
               headers: Iterable[str] | None = None, insecure_fallback: bool = True,
               allow_stale: bool = True, retries: int = 1) -> dict[str, Any]:
    """Fetch a URL with caching, retries and an insecure-TLS fallback.

    Returns a dict with: ok, url, final_url, http_status, content_type, body,
    error, tls_insecure, from_cache, stale_cache.

    ``ok`` is False whenever the live request failed, even if ``body`` was
    served from a stale cache (``stale_cache=True``); this lets the website
    inspector distinguish a real check from cached evidence.
    """
    ttl = TTL if ttl is None else ttl
    p = cache_path(url)
    cached = _read_cache(url) if p.exists() else None
    if not force and ttl > 0 and cached and time.time() - cached['mtime'] < ttl:
        return dict(ok=True, url=url, final_url=cached['final_url'], http_status=cached['http_status'],
                    content_type=cached['content_type'], body=cached['body'], error='',
                    tls_insecure=cached['tls_insecure'], from_cache=True, stale_cache=False)

    last: dict[str, Any] = {}
    tls_insecure = False
    attempts = max(1, retries + 1)
    for attempt in range(attempts):
        res = _curl_once(url, timeout, headers, insecure=False)
        tls_insecure = False
        # Many .gov.sa servers omit intermediate certificates. A verified
        # connection fails (rc 60/51/...); retry insecurely for public reads.
        if res['rc'] in SSL_RCS and insecure_fallback:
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
                    tls_insecure=tls_insecure, from_cache=False, stale_cache=False)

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
