#!/usr/bin/env python3
"""Automated website inspection for every authority in ``_data/authorities.json``.

For each authority the inspector fetches its official listing URL, extracts
links, and optionally follows a small number of relevant internal pages
(تعاميم / أنظمة ولوائح / قرارات وإعلانات / أخبار).  Every circular-like anchor
(تعميم، تعاميم، برقية، آلية، ضوابط، توجيه، تعليمات، circular, directions …) is
hashed into a baseline stored in ``_data/inspection_state.json``.

On later runs any *new* circular-like link that does not match an archived item
or a recorded dismissal is reported as a pending candidate (and included in
``docs/INBOX.md`` by ``monitor.py``).  The inspection also records reachability
(HTTP status, TLS fallback, size, content hash) for every authority so healthy
automated checks can satisfy the manual-authority freshness requirement;
failed sites still require a dated manual fallback entry in ``sweep_log.json``.

Usage:
    python3 inspect_websites.py [--repo PATH] [--cache DIR] [--threads 12]
                                [--follow 2] [--timeout 20] [--force]
                                [--only id1,id2] [--update-baseline]
                                [--no-network] [--json] [--strict]
With ``--json`` stdout contains only the machine-readable JSON payload.

Exit code is 0 by default (monitor.py decides exit status for pending items);
``--strict`` exits 1 when pending new candidates exist.

State:  _data/inspection_state.json
Report: docs/WEBSITE_INSPECTIONS.md
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse as up
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as cm
from common import find_archived, load_json, norm, norm_ws, parse_date_flexible, save_json

CIRC_RE = re.compile(
    r'(تعميم|تعاميم|برقية|آلية|آليات|ضوابط|توجيه|تعليمات|'
    r'circular|directions|instructions|guideline|guidance|controls)',
    re.I,
)
GENERIC_LINK_TEXTS = {
    norm(x) for x in (
        'عرض الكل', 'قراءة المزيد', 'اقرأ المزيد', 'إقرأ المزيد', 'التفاصيل', 'تفاصيل',
        'المزيد', 'المزيد...', 'المزيد …', 'إقرأ المزيد', 'عرض المزيد', 'read more', 'view all',
    )
}
DISCOVERY_RULES = [
    (re.compile(r'(تعميم|تعاميم|circular)', re.I), 100),
    (re.compile(r'(الأنظمة|الانظمة|اللوائح|اللائحة|التشريعات|التنظيمية|regulations|laws|legislation|'
                r'rules-and|regulatory|legal)', re.I), 70),
    (re.compile(r'(القرارات|قرارات|الإعلانات|الاعلانات|إعلان|announcements|decisions)', re.I), 60),
    (re.compile(r'(الأخبار|الاخبار|أخبار|المركز الإعلامي|media-center|mediacenter|news|press)', re.I), 40),
]
EXCLUDE_EXT = ('.pdf', '.jpg', '.jpeg', '.png', '.gif', '.webp', '.doc', '.docx', '.xls', '.xlsx',
               '.zip', '.rar', '.mp4', '.mp3', '.svg')
EXCLUDE_PATH_RE = re.compile(
    r'/(login|logout|signin|sign-in|signup|register|search|wp-admin|print|feed'
    r'|_layouts|_vti_bin|_catalogs)(/|$)', re.I)
DATE_SCAN = re.compile(
    r'\b\d{4}[-/]\d{1,2}[-/]\d{1,2}\b|\b\d{1,2}[/-]\d{1,2}[/-]\d{4}\b|'
    r'\b\d{1,2}\s+(?:' + '|'.join(map(re.escape, cm.AR_MONTHS)) + r')\s+\d{4}\b'
)

PENDING_ACTION = (
    'مرشح تعميم جديد على الموقع الرسمي — افتح الرابط وتحقّق من التاريخ والأصل؛ '
    'إن كان داخل النافذة نزّل الأصل وأضفه إلى manual_items.json، وإلا سجّله في '
    'sweep_log.dismissed، ثم شغّل rebuild.py وcoverage_audit.py')
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


class _Extractor(HTMLParser):
    """Small stdlib HTML extractor: anchors (with nearby dates), title, feeds."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._len = 0
        self.title_parts: list[str] = []
        self._in_title = False
        self._stack: list[dict[str, Any]] = []
        self.links: list[dict[str, Any]] = []
        self.date_events: list[tuple[int, str]] = []
        self.feeds: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title':
            self._in_title = True
        elif tag == 'a':
            self._stack.append(dict(href=d.get('href', ''), title=d.get('title', ''),
                                    parts=[], start=self._len))
        elif tag == 'time':
            iso = parse_date_flexible(d.get('datetime', ''))
            if iso:
                self.date_events.append((self._len, iso))
        elif tag == 'link':
            typ = (d.get('type') or '').lower()
            href = d.get('href') or ''
            if href and ('rss' in typ or 'atom' in typ or re.search(r'(rss|feed)', href, re.I)):
                self.feeds.append(href)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        # <link .../> / <time .../> style self-closing tags
        self.handle_starttag(tag, attrs)
        if tag in ('a', 'title'):
            self.handle_endtag(tag)

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data)
        if self._stack:
            self._stack[-1]['parts'].append(data)
        self.parts.append(data)
        self._len += len(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == 'title':
            self._in_title = False
        elif tag == 'a' and self._stack:
            lk = self._stack.pop()
            text = norm_ws(''.join(lk['parts'])) or norm_ws(lk['title'])
            if lk['href']:
                self.links.append(dict(href=lk['href'], text=text,
                                       title=norm_ws(lk['title']),
                                       start=lk['start'], end=self._len))


def _nearest_date(start: int, end: int, events: list[tuple[int, str]]) -> str:
    best: tuple[int, str] | None = None
    for off, iso in events:
        if off < start - 250 or off > end + 350:
            continue
        dist = min(abs(off - start), abs(off - end))
        if best is None or dist < best[0]:
            best = (dist, iso)
    return best[1] if best else ''


def extract_page(page_html: str, base_url: str) -> dict[str, Any]:
    """Extract title, text, resolved links (with nearby dates) and feeds."""
    parser = _Extractor()
    try:
        parser.feed(page_html or '')
        parser.close()
    except Exception:
        pass
    text = re.sub(r'\s+', ' ', ''.join(parser.parts))
    title = norm_ws(''.join(parser.title_parts))
    events = list(parser.date_events)
    for m in DATE_SCAN.finditer(text):
        iso = parse_date_flexible(m.group(0))
        if iso:
            events.append((m.start(), iso))
    links = []
    for lk in parser.links:
        href = (lk['href'] or '').strip()
        if not href or href.lower().startswith(('#', 'javascript:', 'mailto:', 'tel:', 'data:')):
            continue
        full = up.urljoin(base_url, html.unescape(href)).split('#')[0]
        if not full.startswith(('http://', 'https://')):
            continue
        text_l = lk['text'] or lk['title']
        if not text_l:
            continue
        links.append(dict(href=full, text=text_l, title=lk['title'],
                          date=_nearest_date(lk['start'], lk['end'], events)))
    feeds = []
    for f in parser.feeds:
        u = up.urljoin(base_url, html.unescape(f))
        if u not in feeds:
            feeds.append(u)
    return dict(title=title, text=text, links=links, feeds=feeds)


PROFILE_STRATEGIES = {
    'html-listing', 'html-section', 'html-with-headers', 'alternate-listing',
    'rss', 'atom', 'json-api', 'api', 'sitemap', 'blocked',
}
PROFILE_DIR = Path('_data') / 'fetch_profiles'


def profile_path(repo: str | os.PathLike, aid: str) -> Path:
    return Path(repo) / PROFILE_DIR / f'{aid}.json'


def load_profile(repo: str | os.PathLike, aid: str) -> dict[str, Any] | None:
    """Load a per-authority fetch profile, or None when absent/invalid."""
    if not aid or not re.fullmatch(r'[a-z0-9_-]+', aid):
        return None
    p = profile_path(repo, aid)
    if not p.exists():
        return None
    data = load_json(p, None)
    return data if isinstance(data, dict) else None


def _extract_feed_items(page: str, base_url: str) -> list[dict[str, Any]]:
    links: list[dict[str, Any]] = []
    for block in re.findall(r'<(?:item|entry)\b[\s\S]*?</(?:item|entry)>', page or '', re.I):
        tm = re.search(r'<title[^>]*>([\s\S]*?)</title>', block, re.I)
        lm = re.search(r'<link[^>]+href=["\']([^"\']+)["\']', block, re.I) or \
            re.search(r'<link[^>]*>([\s\S]*?)</link>', block, re.I)
        if not lm:
            continue
        href = up.urljoin(base_url, html.unescape(cm.strip_tags(lm.group(1)).strip()))
        title = norm_ws(html.unescape(cm.strip_tags(tm.group(1)))) if tm else ''
        if href.startswith(('http://', 'https://')):
            links.append(dict(href=href, text=title, title=title, date=''))
    return links


def _extract_json_links(page: str, base_url: str) -> tuple[list[dict[str, Any]], str]:
    title = ''
    try:
        obj = json.loads(page or '')
    except Exception:
        return [], ''
    links: list[dict[str, Any]] = []
    url_order = ('url', 'link', 'href', 'serverrelativeurl', 'serverrelativepath',
                 'decodedurl', 'downloadurl', 'pdf', 'file', 'fileurl', 'document', 'attachment', 'path')
    title_order = ('title', 'subject', 'heading', 'name', 'label', 'description')

    def pick(d: dict[str, Any], order: tuple[str, ...]) -> str:
        low = {k.lower(): v for k, v in d.items()}
        for k in order:
            v = low.get(k)
            if isinstance(v, str) and v.strip():
                return v.strip()
        return ''

    def walk(x: Any) -> None:
        if isinstance(x, dict):
            u = pick(x, url_order)
            t = pick(x, title_order)
            if u and (not t or t.lower() == u.rsplit('/', 1)[-1].lower()):
                for v in x.values():
                    if isinstance(v, dict) and pick(v, title_order):
                        t = pick(v, title_order)
                        break
            if u and t and not u.startswith(('#', 'mailto:', 'javascript:')):
                # Compliance: only resolve path/absolute URLs. Relative fragments like
                # moi's "ws=&lid=HomeDocs&iid=..." would join against the API base and
                # produce disallowed paths (e.g. /api/MediaCenter/ws=... under
                # robots "Disallow: /api/"); skip them instead.
                u2 = html.unescape(u)
                if u2.startswith(('/', '//', 'http://', 'https://')):
                    href = up.urljoin(base_url, u2)
                if href.startswith(('http://', 'https://')):
                    # Compliance (sera audit): JSON payloads (Sitecore SSC Url/@odata.context
                    # fields) may carry absolute URLs on backend/internal hosts such as
                    # wera-prod-ex.sera.gov.sa (unresolvable DNS). Only the public host of
                    # base_url (or relative links, already joined above) may be recorded or
                    # followed, so no DNS requests go to internal names.
                    hp = (up.urlparse(href).hostname or '').lower()
                    bp = (up.urlparse(base_url).hostname or '').lower()
                    if not (hp and bp and hp != bp):
                        links.append(dict(href=href, text=norm_ws(html.unescape(cm.strip_tags(t))),
                                          title='', date=''))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(obj)
    return links, title


def extract_any_page(body: str, base_url: str, kind: str = '', content_type: str = '') -> dict[str, Any]:
    """Extract links from HTML, RSS/Atom XML or JSON API responses."""
    low_kind = (kind or '').lower()
    low_ct = (content_type or '').lower()
    body = body or ''
    is_json = low_kind in ('api', 'json', 'json-api') or 'json' in low_ct or \
        body.lstrip().startswith(('{', '['))
    is_feed = low_kind in ('feed', 'rss', 'atom', 'sitemap') or 'xml' in low_ct or \
        bool(re.match(r'\s*<(?:rss|feed|urlset)\b', body, re.I))
    if is_json:
        links, _ = _extract_json_links(body, base_url)
        return dict(title='', text=cm.strip_tags(body)[:400000], links=links, feeds=[])
    if is_feed:
        links = _extract_feed_items(body, base_url)
        return dict(title='', text=cm.strip_tags(body)[:400000], links=links, feeds=[base_url])
    return extract_page(body, base_url)


def candidate_key(url: str, title: str) -> str:
    clean = url.split('#')[0].rstrip('/')
    return hashlib.sha1((clean + '|' + norm(title)).encode('utf-8')).hexdigest()[:12]


def circular_candidates(extracted: dict[str, Any], page_url: str) -> list[dict[str, Any]]:
    """Return circular-like links on an extracted page, deduped by key."""
    out, seen = [], set()
    for lk in extracted.get('links', []):
        title = (lk.get('text') or '').strip()
        if len(title) < 4:
            continue
        href = lk.get('href') or ''
        unquoted_href = up.unquote(href)
        kw_text = bool(CIRC_RE.search(title))
        kw_href = bool(CIRC_RE.search(unquoted_href))
        if not kw_text:
            if not kw_href or norm(title) in GENERIC_LINK_TEXTS:
                continue
        key = candidate_key(href, title)
        if key in seen:
            continue
        seen.add(key)
        out.append(dict(key=key, title=title[:240], url=href, date=lk.get('date') or '',
                        page=page_url))
    return out


def _same_site(a: str, b: str) -> bool:
    ha = re.sub(r'^www\.', '', (up.urlparse(a).hostname or '').lower())
    hb = re.sub(r'^www\.', '', (up.urlparse(b).hostname or '').lower())
    return bool(ha and hb) and (ha == hb or ha.endswith('.' + hb) or hb.endswith('.' + ha))


def select_discovery_links(extracted: dict[str, Any], base_url: str, limit: int = 2,
                           exclude: Iterable[str] = ()) -> list[str]:
    """Pick up to ``limit`` relevant internal pages (circulars/laws/news)."""
    if limit <= 0:
        return []
    seen = {u.split('#')[0].rstrip('/') for u in exclude if u}
    seen.add(base_url.split('#')[0].rstrip('/'))
    scored: list[tuple[int, str]] = []
    for lk in extracted.get('links', []):
        full = (lk.get('href') or '').split('#')[0]
        norm_full = full.rstrip('/')
        if not full or norm_full in seen or not _same_site(base_url, full):
            continue
        parsed = up.urlparse(full)
        if parsed.scheme not in ('http', 'https'):
            continue
        # Compliance: query-string links are pagination/session URLs that are often
        # robots-disallowed (e.g. mot.gov.sa Disallow: /ar/news? catches
        # /ar/news?delta=4). Never use them for discovery; deep links come from
        # sitemaps and robots-allowed pages instead.
        if parsed.query:
            continue
        path_low = up.unquote(parsed.path).lower()
        if any(path_low.endswith(ext) for ext in EXCLUDE_EXT):
            continue
        if EXCLUDE_PATH_RE.search(path_low):
            continue
        text = (lk.get('text') or '').strip()
        if len(text) < 3 or norm(text) in ('english', 'en', 'arabic', 'العربيه'):
            continue
        hay = text + ' ' + up.unquote(full)
        score = 0
        for pat, pts in DISCOVERY_RULES:
            if pat.search(hay):
                score = max(score, pts)
        if score <= 0:
            continue
        scored.append((score, full))
        seen.add(norm_full)
    scored.sort(key=lambda x: (-x[0], len(x[1])))
    out: list[str] = []
    paths: list[str] = []
    for _score, full in scored:
        path = up.urlparse(full).path.rstrip('/') or '/'
        # Skip duplicates and item pages already covered by a chosen section index
        # (e.g. /ar/circulars/ covers /ar/circulars/1).
        if any(path == p or path.startswith(p + '/') or p.startswith(path + '/') for p in paths):
            continue
        paths.append(path)
        out.append(full)
        if len(out) >= limit:
            break
    return out


def _archived_match(items: list[dict[str, Any]], cand: dict[str, Any]) -> str | None:
    title = cand.get('title') or ''
    if len(norm(title)) >= 10:
        aid = find_archived(items, title)
        if aid:
            return aid
    clean = (cand.get('url') or '').split('#')[0].rstrip('/')
    if clean:
        for it in items:
            blob = ' '.join(str(it.get(k) or '') for k in ('source', 'note', 'html', 'pdf'))
            if clean in blob:
                return it.get('id')
    fn = clean.rsplit('/', 1)[-1] if clean else ''
    if len(fn) > 8 and '.' in fn:
        for it in items:
            blob = ' '.join(str(it.get(k) or '') for k in ('source', 'note', 'html', 'pdf'))
            if fn in blob:
                return it.get('id')
    return None


def _is_dismissed(title: str, dismissed: Iterable[dict[str, Any]]) -> bool:
    nt = norm(title)
    for d in dismissed or []:
        dt = norm(d.get('title') or '')
        if not dt:
            continue
        if dt[:30] in nt or nt[:30] in dt:
            return True
    return False


def diff_candidates(prev_keys: Iterable[str], candidates: list[dict[str, Any]],
                    items: list[dict[str, Any]], dismissed: Iterable[dict[str, Any]],
                    first_run: bool = False, accept_all: bool = False) -> tuple[list[str], list[dict[str, Any]], dict[str, int]]:
    """Compare current circular-like links with the baseline.

    Returns ``(new_keys, pending_candidates, stats)``.  ``new_keys`` is the
    union of the previous baseline and keys auto-accepted because they match an
    archived item or a recorded dismissal.  Pending candidates are *not* added
    to the baseline so they keep alerting until handled or accepted explicitly.
    """
    prev = set(prev_keys or [])
    current = {c['key'] for c in candidates}
    if first_run or accept_all:
        return sorted(prev | current if accept_all else current), [], dict(archived=0, dismissed=0)
    keys = set(prev)
    pending: list[dict[str, Any]] = []
    stats = dict(archived=0, dismissed=0)
    for c in candidates:
        key = c['key']
        if key in prev:
            continue
        if _archived_match(items, c):
            keys.add(key)
            stats['archived'] += 1
            continue
        if _is_dismissed(c.get('title', ''), dismissed):
            keys.add(key)
            stats['dismissed'] += 1
            continue
        pending.append(c)
    return sorted(keys), pending, stats


def _summary(entries: dict[str, Any]) -> dict[str, int]:
    """Aggregate inspection state counters for the report and monitor output."""
    return dict(
        total=len(entries),
        ok=sum(1 for e in entries.values() if (e or {}).get('status') == 'ok'),
        failed=sum(1 for e in entries.values() if (e or {}).get('status') not in ('ok', None)),
        pages=sum(1 for e in entries.values() for p in ((e or {}).get('pages') or []) if p.get('status') == 'ok'),
        new_candidates=sum(len((e or {}).get('new') or []) for e in entries.values()),
    )


def pending_news(state: dict[str, Any]) -> list[dict[str, Any]]:
    """Pending website candidates recorded in ``_data/inspection_state.json``.

    Lets ``monitor.py --skip-inspect`` (used by ``ci.sh`` after a single
    inspection pass) still list those candidates once in ``docs/INBOX.md``.
    """
    out: list[dict[str, Any]] = []
    for aid, rec in (state.get('authorities') or {}).items():
        for c in (rec or {}).get('new') or []:
            out.append(dict(
                source=f'web:{aid}', date=c.get('date') or '', title=c.get('title') or '',
                url=c.get('url') or '', action=PENDING_ACTION, page=c.get('page') or '',
            ))
    return out


def _profile_sources(au: dict[str, Any], profile: dict[str, Any] | None) -> list[dict[str, Any]]:
    """Return ordered fetch sources from a profile, falling back to the authority listing."""
    default = [dict(url=(au.get('listing') or '').strip(), kind='listing', headers=[])]
    if profile and (profile.get('strategy') == 'blocked' or profile.get('automated_disabled')
                    or profile.get('compliance_blocked')):
        return []
    if not profile:
        return default
    raw = profile.get('fetch_urls')
    if not isinstance(raw, list) or not raw:
        return default
    global_headers = [str(x) for x in (profile.get('headers') or [])]
    out: list[dict[str, Any]] = []
    for entry in raw:
        if isinstance(entry, str):
            entry = dict(url=entry)
        if not isinstance(entry, dict):
            continue
        u = (entry.get('url') or '').strip() if isinstance(entry.get('url'), str) else ''
        if not u.startswith(('http://', 'https://')):
            continue
        hdrs = global_headers + [str(x) for x in (entry.get('headers') or [])]
        out.append(dict(url=u, kind=str(entry.get('kind') or 'section'), headers=hdrs))
    return out or default


def _inspect_authority(au: dict[str, Any], follow: int, force: bool, timeout: int,
                       profile: dict[str, Any] | None = None) -> dict[str, Any]:
    url = (au.get('listing') or '').strip()
    aid = au.get('id', '')
    if au.get('automated') is False:
        return dict(id=aid, status='skipped', error='automated_disabled', http_status=0, pages=[],
                    candidates=[], keys=[], tls_insecure=False)
    sources = _profile_sources(au, profile)
    # GET-based fetching cannot prove POST-only APIs (kind=api, e.g. the Sitecore
    # GraphQL endpoint on www.mos.gov.sa whose WAF blocks GET queries); skip them
    # to avoid false WAF failures — the documented POST proof lives in
    # docs/fetch/<id>.md. Fall back to the full list if nothing else remains.
    non_api = [s for s in sources if str(s.get('kind') or '').lower() not in ('api', 'json-api')]
    sources = non_api or sources
    if not sources or not any(s.get('url') for s in sources):
        err = 'automated_disabled' if profile and (profile.get('automated_disabled')
              or profile.get('compliance_blocked') or profile.get('strategy') == 'blocked') else 'no_listing_url'
        return dict(id=aid, status='skipped', error=err, http_status=0, pages=[],
                    candidates=[], keys=[], tls_insecure=False)
    if all(cm.compliance_block_reason(s.get('url') or '') for s in sources):
        return dict(id=aid, status='skipped', error='compliance_blocked', http_status=0, pages=[],
                    candidates=[], keys=[], tls_insecure=False)
    main: dict[str, Any] | None = None
    main_source: dict[str, Any] = sources[0]
    last_fail: dict[str, Any] = {}
    for source in sources:
        attempt = cm.fetch_page(source['url'], force=force, timeout=timeout,
                                headers=source.get('headers') or None, allow_stale=False)
        if attempt['ok'] and cm.is_blocked_page(attempt.get('body') or ''):
            attempt = dict(attempt, ok=False, error='blocked_waf')
        if attempt['ok']:
            main, main_source = attempt, source
            break
        last_fail = attempt
    if main is None:
        return dict(id=aid, status='failed', error=last_fail.get('error') or 'fetch_failed',
                    http_status=int(last_fail.get('http_status') or 0), pages=[], candidates=[],
                    keys=[], tls_insecure=bool(last_fail.get('tls_insecure')))
    main_url = main.get('final_url') or main_source['url']
    parsed_main = extract_any_page(main['body'], main_url, main_source.get('kind', ''),
                                   main.get('content_type') or '')
    pages: list[dict[str, Any]] = []
    candidates: list[dict[str, Any]] = []

    def add_page(page_url: str, kind: str, resp: dict[str, Any], parsed: dict[str, Any],
                 harvest: bool = True) -> None:
        # meta robots noindex/none pages are not indexed: no circular candidates.
        cands = circular_candidates(parsed, resp.get('final_url') or page_url) if harvest else []
        candidates.extend(cands)
        pages.append(dict(
            url=page_url, kind=kind, status='ok',
            http_status=int(resp.get('http_status') or 0),
            final_url=resp.get('final_url') or page_url,
            bytes=len((resp.get('body') or '').encode('utf-8')),
            title=(parsed.get('title') or '')[:160],
            content_hash=hashlib.sha1((resp.get('body') or '').encode('utf-8')).hexdigest(),
            total_links=len(parsed.get('links') or []),
            circular_links=len(cands),
            tls_insecure=bool(resp.get('tls_insecure')),
            error='',
        ))

    # Honour <meta name="robots" content="noindex,nofollow"> (e.g. saso.gov.sa
    # maintenance mode): noindex pages are not indexed and nofollow pages are
    # not followed for discovery links.
    main_meta_flags = set(main.get('meta_robots') or cm.meta_robots_flags(main.get('body') or ''))
    no_index = bool(main_meta_flags & {'noindex', 'none'})
    no_follow = bool(main_meta_flags & {'nofollow', 'none'})

    add_page(main_url, main_source.get('kind', 'listing'), main, parsed_main, harvest=not no_index)
    fetched = {main_source['url'], main_url}
    # Named profile sources are fetched explicitly (HTML section, API, feed, sitemap).
    for source in sources:
        if source is main_source or source['url'] in fetched:
            continue
        fetched.add(source['url'])
        resp = cm.fetch_page(source['url'], force=force, timeout=timeout,
                             headers=source.get('headers') or None, allow_stale=False)
        if resp['ok'] and cm.is_blocked_page(resp.get('body') or ''):
            resp = dict(resp, ok=False, error='blocked_waf')
        if resp['ok']:
            add_page(source['url'], source.get('kind') or 'profile', resp,
                     extract_any_page(resp['body'], resp.get('final_url') or source['url'],
                                      source.get('kind', ''), resp.get('content_type') or ''),
                     harvest=not bool(set(resp.get('meta_robots') or []) & {'noindex', 'none'}))
        else:
            pages.append(dict(
                url=source['url'], kind=source.get('kind') or 'profile', status='failed',
                http_status=int(resp.get('http_status') or 0),
                final_url=resp.get('final_url') or source['url'], bytes=0, title='',
                content_hash='', total_links=0, circular_links=0,
                tls_insecure=bool(resp.get('tls_insecure')),
                error=resp.get('error') or 'fetch_failed',
            ))
    discovery_urls: list[str] = [] if no_follow else select_discovery_links(
        parsed_main, main_url, follow, exclude=list(fetched))
    for durl in discovery_urls:
        if durl in fetched:
            continue
        fetched.add(durl)
        resp = cm.fetch_page(durl, force=force, timeout=timeout, allow_stale=False)
        if resp['ok'] and cm.is_blocked_page(resp.get('body') or ''):
            resp = dict(resp, ok=False, error='blocked_waf')
        if resp['ok']:
            add_page(durl, 'discovered', resp, extract_page(resp['body'], resp.get('final_url') or durl))
        else:
            pages.append(dict(
                url=durl, kind='discovered', status='failed',
                http_status=int(resp.get('http_status') or 0),
                final_url=resp.get('final_url') or durl, bytes=0, title='',
                content_hash='', total_links=0, circular_links=0,
                tls_insecure=bool(resp.get('tls_insecure')),
                error=resp.get('error') or 'fetch_failed',
            ))
    dedup: dict[str, dict[str, Any]] = {}
    for c in candidates:
        dedup.setdefault(c['key'], c)
    return dict(
        id=aid, status='ok', main_url=main_url,
        http_status=int(main.get('http_status') or 0),
        final_url=main_url, title=(parsed_main.get('title') or '')[:160],
        bytes=len((main.get('body') or '').encode('utf-8')),
        content_hash=hashlib.sha1((main.get('body') or '').encode('utf-8')).hexdigest(),
        tls_insecure=bool(main.get('tls_insecure')),
        pages=pages, candidates=list(dedup.values()), keys=sorted(dedup.keys()),
        feeds=parsed_main.get('feeds') or [],
    )


def _write_report(repo: Path, state: dict[str, Any], news: list[dict[str, Any]],
                  notes: list[str], auths: list[dict[str, Any]], follow: int) -> None:
    data = state.get('authorities') or {}
    entries = [(a, data.get(a['id'])) for a in auths if a['id'] in data]
    ok = sum(1 for _a, e in entries if (e or {}).get('status') == 'ok')
    failed = sum(1 for _a, e in entries if (e or {}).get('status') != 'ok')
    pages_ok = sum(1 for _a, e in entries for p in ((e or {}).get('pages') or [])
                   if p.get('status') == 'ok')
    generated = datetime.date.today().isoformat()
    method = {
        'auto': 'آلي (حاصد مخصص)',
        'aggregator': 'مجمّع (مقارنة)',
        'manual': 'يدوي/موقع رسمي',
    }
    emoji = {'ok': '✅ OK', 'failed': '⛔ فشل', 'skipped': '— بلا رابط'}
    L = [
        '# الفحص الآلي لمواقع الجهات — t3meem',
        '',
        f'مُولَّد آليًا بواسطة `inspect_websites.py` في {generated} — لا تُحرّره يدويًا.',
        '',
        'يفحص هذا التقرير الصفحة الرسمية المدرجة لكل جهة في `_data/authorities.json` '
        f'(مع تتبّع حتى {follow} صفحة داخلية ذات صلة: تعاميم/أنظمة ولوائح/قرارات وإعلانات/أخبار). '
        'تُستخرج روابط التعاميم والبرقيات والآليات وتُقارن بخط أساس محفوظ في '
        '`_data/inspection_state.json`؛ أي رابط جديد غير مؤرشف وغير مستبعد يظهر كمرشح معلّق في '
        '`docs/INBOX.md` ويُوقف اعتبار الفحص نظيفًا. '
        'المواقع التي تمنع الفحص الآلي (فشل DNS/HTTP/JS) تبقى بحاجة إلى فحص يدوي مؤرّخ في '
        '`_data/sweep_log.json → authorities.<id>`.',
        '',
        '## الخلاصة',
        '',
        f'- الجهات في التقرير: **{len(entries)}** · ناجحة: **{ok}** · فاشلة: **{failed}**',
        f'- الصفحات المفحوصة بنجاح: **{pages_ok}**',
        f'- مرشحات جديدة معلّقة: **{len(news)}**',
        f'- تحديث خط الأساس: `python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py --update-baseline`',
        '',
        '| الجهة | الطريقة | حالة الفحص | آخر محاولة | HTTP | الصفحات | روابط تعاميم | جديدة | الصفحة الرسمية / الخطأ |',
        '|---|---|---|---|---:|---:|---:|---:|---|',
    ]
    def sort_key(item: tuple[dict[str, Any], Any]) -> tuple[int, str]:
        au, e = item
        return (0 if (e or {}).get('status') != 'ok' else 1, au.get('id', ''))
    for au, e in sorted(entries, key=sort_key):
        e = e or {}
        st = e.get('status', 'skipped')
        pages = e.get('pages') or []
        new_n = len(e.get('new') or [])
        detail = au.get('listing', '') if st == 'ok' else f"{au.get('listing', '')} — {e.get('error', '')}"
        L.append(
            f"| {au.get('name', au['id'])} (`{au['id']}`) | {method.get(au.get('method'), au.get('method', ''))} | "
            f"{emoji.get(st, st)} | {e.get('date') or '—'} | {e.get('http_status') or '—'} | "
            f"{sum(1 for p in pages if p.get('status') == 'ok')}/{len(pages)} | "
            f"{len(e.get('keys') or [])} | {new_n} | {detail} |"
        )
    failures = [(a, data.get(a['id'])) for a in auths
                if (data.get(a['id']) or {}).get('status') not in ('ok', None)]
    if failures:
        L += ['', '## مواقع تحتاج فحصًا يدويًا (فشل الفحص الآلي)', '']
        for au, e in failures:
            L.append(f"- **{au.get('name')}** (`{au['id']}`) — {au.get('listing', '')} — "
                     f"`{e.get('error', '')}` (HTTP {e.get('http_status') or '—'}) — "
                     f"سجّل الفحص في `sweep_log.authorities.{au['id']}` أو صحّح رابط الإدراج.")
    if news:
        L += ['', '## مرشحات جديدة معلّقة', '']
        for n in news:
            L.append(f"- **{n['title']}** — {n.get('date') or 'بلا تاريخ'} — {n['url']} "
                     f"(المصدر: `{n['source']}`)")
    if notes:
        L += ['', '## ملاحظات التشغيل', '']
        for n in notes:
            L.append(f'- {n}')
    (repo / 'docs' / 'WEBSITE_INSPECTIONS.md').write_text('\n'.join(L) + '\n', encoding='utf-8')


def _updated_record(au: dict[str, Any], res: dict[str, Any], old: dict[str, Any],
                    items: list[dict[str, Any]], dismissed: list[dict[str, Any]],
                    update_baseline: bool, today: str, now: str,
                    notes: list[str], failures: list[dict[str, Any]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Merge one authority's inspection result into its persisted state record."""
    aid = au['id']
    rec: dict[str, Any] = dict(old)
    rec.update(dict(
        id=aid, name=au.get('name', aid), method=au.get('method', ''),
        url=(au.get('listing') or '').strip(), checked=now, date=today,
    ))
    if res.get('status') != 'ok':
        rec.update(
            status='failed', http_status=int(res.get('http_status') or 0),
            error=res.get('error') or 'fetch_failed',
            pages=[], content_changed=False,
            keys=sorted(old.get('keys') or []),
            new=old.get('new') or [],
            last_ok=old.get('last_ok') or '',
        )
        failures.append(dict(id=aid, name=au.get('name', aid), url=rec['url'],
                             error=rec['error'], http_status=rec['http_status']))
        return rec, []

    first_run = 'keys' not in old
    old_keys = old.get('keys') or []
    if update_baseline:
        keys = sorted({c['key'] for c in res['candidates']})
        pending: list[dict[str, Any]] = []
        if old_keys or first_run:
            notes.append(f"web/{aid}: حُدّث خط الأساس ({len(keys)} رابط تعاميم)")
    elif first_run:
        keys, pending, _ = diff_candidates([], res['candidates'], items, dismissed, first_run=True)
        notes.append(f"web/{aid}: أُنشئ خط الأساس ({len(keys)} رابط تعاميم)")
    else:
        keys, pending, _ = diff_candidates(old_keys, res['candidates'], items, dismissed)
    old_hashes = {p.get('url'): p.get('content_hash') for p in (old.get('pages') or [])}
    pages = res['pages']
    for p in pages:
        if p.get('status') == 'ok':
            prev_h = old_hashes.get(p.get('url'))
            p['content_changed'] = bool(prev_h and prev_h != p.get('content_hash'))
    main_changed = bool(old.get('content_hash') and old.get('content_hash') != res.get('content_hash'))
    rec.update(
        status='ok', http_status=res['http_status'], final_url=res.get('final_url') or rec['url'],
        title=res.get('title', ''), bytes=res.get('bytes', 0),
        tls_insecure=res.get('tls_insecure', False),
        content_hash=res.get('content_hash', ''), content_changed=main_changed,
        pages=pages, keys=keys, new=pending, last_ok=today, error='',
        total_links=sum(p.get('total_links', 0) for p in pages if p.get('status') == 'ok'),
        circular_links=len(res.get('candidates') or []),
        feeds=res.get('feeds') or [],
    )
    return rec, pending


def run(repo: str | os.PathLike, cache: str | os.PathLike | None = None, threads: int = 12,
        follow: int = 2, force: bool = False, update_baseline: bool = False,
        only: Iterable[str] | None = None, no_network: bool = False, timeout: int = 20,
        write: bool = True) -> dict[str, Any]:
    """Inspect authority websites, update state/report, and return pending news."""
    repo = Path(repo)
    if cache:
        cm.CACHE_DIR = Path(cache) / 'http'
    auths = load_json(repo / '_data/authorities.json', []) or []
    all_auths = list(auths)
    if only:
        wanted = {x.strip() for x in only if x.strip()}
        auths = [a for a in auths if a.get('id') in wanted]
    items = load_json(repo / '_data/circulars.json', []) or []
    sweeps = load_json(repo / '_data/sweep_log.json', {}) or {}
    dismissed = sweeps.get('dismissed') or []
    state_path = repo / '_data/inspection_state.json'
    state = load_json(state_path, {}) or {}
    prev_auths = state.get('authorities') or {}
    today = datetime.date.today().isoformat()
    now = datetime.datetime.now().isoformat(timespec='seconds')
    notes: list[str] = []
    news: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []

    if no_network:
        notes.append('تم تخطي الشبكة (--no-network)؛ لم تُحدَّث حالة الفحص')
        current = {a['id']: prev_auths.get(a['id']) for a in all_auths}
        return dict(results=prev_auths, news=[], notes=notes, summary=_summary(current),
                    failures=[], state=state)

    if not auths:
        notes.append('لا توجد جهات مطابقة للفحص')
    profiles = {a['id']: load_profile(repo, a['id']) for a in auths}
    with cf.ThreadPoolExecutor(max_workers=max(1, int(threads))) as ex:
        raw = list(ex.map(lambda au: _inspect_authority(
            au, follow, force, timeout, profiles.get(au['id'])), auths))

    registered = {a['id'] for a in all_auths}
    updated = {aid: rec for aid, rec in prev_auths.items() if aid in registered}
    for au, res in zip(auths, raw):
        aid = au['id']
        old = prev_auths.get(aid) or {}
        rec, pending = _updated_record(au, res, old, items, dismissed, update_baseline,
                                       today, now, notes, failures)
        updated[aid] = rec
        for c in pending:
            news.append(dict(
                source=f'web:{aid}', date=c.get('date') or '', title=c.get('title') or '',
                url=c.get('url') or '', action=PENDING_ACTION,
                page=c.get('page') or '',
            ))

    summary = _summary(updated)
    out_state = dict(
        updated=today, generated=now,
        summary=summary,
        by_method=dict(Counter((a.get('method') or '') for a in all_auths)),
        authorities=updated,
    )
    if write:
        save_json(state_path, out_state)
        _write_report(repo, out_state, news, notes, all_auths, follow)
    return dict(results=updated, news=news, notes=notes, summary=summary,
                failures=failures, state=out_state)


def main() -> None:
    ap = argparse.ArgumentParser(description='Inspect all registered authority websites for new circulars.')
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--threads', type=int, default=12)
    ap.add_argument('--follow', type=int, default=2, help='relevant internal pages to follow per authority')
    ap.add_argument('--timeout', type=int, default=20, help='per-request timeout in seconds')
    ap.add_argument('--force', action='store_true', help='ignore cached HTTP responses')
    ap.add_argument('--only', help='comma-separated authority ids')
    ap.add_argument('--update-baseline', action='store_true',
                    help='accept current circular links as the new baseline')
    ap.add_argument('--no-network', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--strict', action='store_true', help='exit 1 when pending candidates exist')
    a = ap.parse_args()
    res = run(
        a.repo, cache=a.cache, threads=a.threads, follow=a.follow, force=a.force,
        update_baseline=a.update_baseline,
        only=a.only.split(',') if a.only else None, no_network=a.no_network, timeout=a.timeout,
    )
    s = res['summary']
    if a.json:
        print(json.dumps(dict(summary=s, notes=res['notes'], news=res['news'],
                              failures=res['failures']), ensure_ascii=False, indent=1))
    else:
        for n in res['notes']:
            if n.startswith('web/') and 'خط الأساس' in n:
                continue
            print('[NOTE]', n)
        for i, n in enumerate(res['news'], 1):
            print(f"[NEW] {n['source']:16} {n['date'] or '????-??-??'}  {n['title'][:90]}")
            print(f"      url : {n['url']}")
            print(f"      page: {n.get('page') or ''}")
            print(f"      next: {n['action']}")
        print(f"WEBSITES: authorities={s['total']} ok={s['ok']} failed={s['failed']} "
              f"pages={s['pages']} new={s['new_candidates']}")
        if res['failures']:
            print('FAILED:', ', '.join(f"{x['id']}({x['error']})" for x in res['failures']))
    if a.strict and res['news']:
        sys.exit(1)


if __name__ == '__main__':
    main()
