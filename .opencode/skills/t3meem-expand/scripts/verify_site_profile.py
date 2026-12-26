#!/usr/bin/env python3
"""Validate and live-prove a per-authority fetch profile.

Each government authority may have ``_data/fetch_profiles/<id>.json`` plus a
human explanation in ``docs/fetch/<id>.md`` describing the best known way to
fetch its circulars/announcements (official section URL, headers, feed, JSON
API, sitemap or documented blocked fallback).

Usage:
    python3 verify_site_profile.py --repo PATH --id cma [--live] [--json]
    python3 verify_site_profile.py --repo PATH --all [--live] [--threads 8]

Without ``--live`` only structure and documentation are checked.
With ``--live`` the profile's URLs are fetched with a fresh cache, using any
profile headers, and the fetched bytes are parsed by the same extractors used
by ``inspect_websites.py``. Exit 0 only when every checked profile is valid.

Profile schema (see ``_data/fetch_profiles/_template.json``):
    id, authority, strategy, summary, fetch_urls[{url, kind, headers, note}],
    headers[], discovered{}, limits
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import html
import json
import os
import re
import sys
import tempfile
import urllib.parse as up
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as cm
import inspect_websites as iw

REPO_DEFAULT = str(Path(__file__).resolve().parents[4])
ALLOWED_STRATEGIES = sorted(iw.PROFILE_STRATEGIES)
DOC_MIN_CHARS = 120


def _load_auths(repo: Path) -> dict[str, dict[str, Any]]:
    auths = cm.load_json(repo / '_data/authorities.json', []) or []
    return {a['id']: a for a in auths if isinstance(a, dict) and a.get('id')}


def _sources(au: dict[str, Any], prof: dict[str, Any]) -> list[dict[str, Any]]:
    """Fetch sources from profile, or the authority listing for blocked profiles."""
    if prof.get('strategy') == 'blocked' or prof.get('automated_disabled') or prof.get('compliance_blocked'):
        if prof.get('automated_disabled') or prof.get('compliance_blocked'):
            return []
        listing = (au.get('listing') or '').strip()
        return [dict(url=listing, kind='listing', headers=[]) ] if listing else []
    return iw._profile_sources(dict(au, listing=prof.get('listing') or au.get('listing')), prof)


def validate_structure(repo: Path, aid: str, au: dict[str, Any]) -> tuple[dict[str, Any] | None, list[str]]:
    """Validate profile JSON + documentation without network access."""
    errs: list[str] = []
    p = iw.profile_path(repo, aid)
    if not p.exists():
        return None, [f'missing profile: {p.relative_to(repo)}']
    prof = cm.load_json(p, None)
    if not isinstance(prof, dict):
        return None, [f'profile is not a JSON object: {p.relative_to(repo)}']
    if prof.get('id') != aid:
        errs.append(f'profile.id must equal {aid!r}, got {prof.get("id")!r}')
    strategy = prof.get('strategy')
    if strategy not in iw.PROFILE_STRATEGIES:
        errs.append(f'strategy must be one of {ALLOWED_STRATEGIES}, got {strategy!r}')
    if not isinstance(prof.get('summary'), str) or len(prof['summary'].strip()) < 12:
        errs.append('summary must describe the fetch approach (>=12 chars)')
    urls = prof.get('fetch_urls')
    if strategy == 'blocked':
        if not (prof.get('listing') or au.get('listing')):
            errs.append('blocked profile needs listing URL')
        if not prof.get('blocked_reason') and not prof.get('summary'):
            errs.append('blocked profile needs blocked_reason or summary')
    else:
        if not isinstance(urls, list) or not urls:
            errs.append('fetch_urls must be a non-empty list')
        else:
            for i, ent in enumerate(urls):
                if isinstance(ent, str):
                    ent = dict(url=ent)
                if not isinstance(ent, dict):
                    errs.append(f'fetch_urls[{i}] must be an object or URL string')
                    continue
                u = ent.get('url') or ''
                if not isinstance(u, str) or not u.startswith(('http://', 'https://')):
                    errs.append(f'fetch_urls[{i}].url must be an absolute http(s) URL')
                hdrs = ent.get('headers')
                if hdrs is not None and not (isinstance(hdrs, list) and all(isinstance(h, str) for h in hdrs)):
                    errs.append(f'fetch_urls[{i}].headers must be a list of strings')
    if prof.get('headers') is not None and not (isinstance(prof['headers'], list) and
                                                all(isinstance(h, str) for h in prof['headers'])):
        errs.append('headers must be a list of "Name: Value" strings')
    if prof.get('listing') is not None and not str(prof['listing']).startswith(('http://', 'https://')):
        errs.append('listing must be an absolute http(s) URL')
    doc = repo / 'docs' / 'fetch' / f'{aid}.md'
    if not doc.exists():
        errs.append(f'missing documentation: {doc.relative_to(repo)}')
    else:
        text = doc.read_text(encoding='utf-8')
        if len(text.strip()) < DOC_MIN_CHARS:
            errs.append(f'documentation too short ({len(text.strip())} chars, need {DOC_MIN_CHARS})')
        if 'verify_site_profile.py' not in text:
            errs.append('documentation must include the verify_site_profile.py proof command')
        if aid not in text and (au.get('name') or '') not in text:
            errs.append('documentation must mention the authority id or name')
    return prof, errs


def live_proof(repo: Path, aid: str, au: dict[str, Any], prof: dict[str, Any],
               timeout: int = 25) -> dict[str, Any]:
    """Fetch the profile sources freshly and prove the documented method works."""
    sources = _sources(au, prof)
    # Skip POST-only API sources (kind=api, e.g. Sitecore GraphQL on www.mos.gov.sa):
    # the GET-based fetcher cannot prove them and the WAF blocks GET queries;
    # the documented POST proof lives in docs/fetch/<id>.md.
    non_api = [s for s in sources if str(s.get('kind') or '').lower() not in ('api', 'json-api')]
    sources = non_api or sources
    old_cache = cm.CACHE_DIR
    tmp = tempfile.TemporaryDirectory(prefix=f't3meem-proof-{aid}-')
    results: list[dict[str, Any]] = []
    ok_any = False
    signal_any = False
    try:
        cm.CACHE_DIR = Path(tmp.name)
        for source in sources[:6]:
            url = source['url']
            try:
                resp = cm.fetch_page(url, force=True, timeout=timeout,
                                     headers=source.get('headers') or None, allow_stale=False)
            except Exception as exc:
                resp = dict(ok=False, http_status=0, error=f'{type(exc).__name__}: {exc}',
                            body='', final_url=url, content_type='', tls_insecure=False)
            if resp.get('ok') and cm.is_blocked_page(resp.get('body') or ''):
                resp = dict(resp, ok=False, error='blocked_waf')
            body = resp.get('body') or ''
            kind = source.get('kind') or ''
            final_url = resp.get('final_url') or url
            parsed = iw.extract_any_page(body, final_url, kind, resp.get('content_type') or '')
            cands = iw.circular_candidates(parsed, final_url)
            text = parsed.get('text') or ''
            kw_hits = len(iw.CIRC_RE.findall(text[:400000]))
            pdf_links = len(re.findall(r'href=["\'][^"\']+\.pdf(?:[?#]|["\'])', body, re.I))
            if kind.lower() in ('api', 'json', 'json-api') or body.lstrip().startswith(('{', '[')):
                try:
                    parsed_json = json.loads(body)
                    json_ok = True
                    json_items = len(parsed.get('links') or [])
                except Exception:
                    parsed_json, json_ok, json_items = None, False, 0
            else:
                json_ok, json_items = None, 0
            if kind.lower() in ('rss', 'atom', 'feed', 'sitemap') or \
                    re.match(r'\s*<(?:rss|feed|urlset)\b', body, re.I):
                feed_items = len(parsed.get('links') or [])
            else:
                feed_items = 0
            signals = dict(keyword_hits=kw_hits, candidate_count=len(cands), pdf_links=pdf_links,
                           extracted_links=len(parsed.get('links') or []),
                           feeds=len(parsed.get('feeds') or []), json_ok=json_ok,
                           json_items=json_items, feed_items=feed_items)
            positive = bool(resp.get('ok') and (len(body) > 200) and
                            (kw_hits or cands or pdf_links or signals['feeds'] or
                             signals['json_items'] or signals['feed_items'] or
                             len(parsed.get('links') or []) >= 3))
            # For blocked strategy we expect the listing NOT to succeed normally.
            has_signal = positive
            if prof.get('strategy') == 'blocked':
                ok = bool(resp.get('ok')) is False
                has_signal = ok
            else:
                ok = bool(resp.get('ok'))
            if ok:
                ok_any = True
            if has_signal:
                signal_any = True
            results.append(dict(
                url=url, kind=kind, ok=bool(resp.get('ok')), error=resp.get('error') or '',
                http_status=int(resp.get('http_status') or 0), final_url=final_url,
                content_type=resp.get('content_type') or '', bytes=len(body.encode('utf-8')),
                tls_insecure=bool(resp.get('tls_insecure')),
                title=(parsed.get('title') or '')[:160], signals=signals,
                positive=bool(positive), proof_ok=bool(ok and (has_signal if prof.get('strategy') != 'blocked' else True)),
                sample_candidates=[dict(title=c.get('title', ''), url=c.get('url', ''))
                                   for c in cands[:5]],
            ))
    finally:
        cm.CACHE_DIR = old_cache
        tmp.cleanup()
    if not sources and (prof.get('automated_disabled') or prof.get('compliance_blocked')):
        proven = True
    elif prof.get('strategy') == 'blocked':
        proven = bool(results) and all(not r['ok'] for r in results)
    else:
        proven = bool(ok_any and signal_any)
    return dict(id=aid, strategy=prof.get('strategy'), proven=proven, sources=results)


def check_one(repo: Path, aid: str, au: dict[str, Any], live: bool, timeout: int) -> dict[str, Any]:
    prof, errs = validate_structure(repo, aid, au)
    out: dict[str, Any] = dict(id=aid, name=au.get('name', ''), structural_ok=not errs,
                               errors=list(errs), live=None, ok=not errs)
    if live and prof is not None and not errs:
        live_res = live_proof(repo, aid, au, prof, timeout=timeout)
        out['live'] = live_res
        if not live_res['proven']:
            out['ok'] = False
            out['errors'].append('live proof failed: no working fetch with positive content signal')
    elif live and errs:
        out['ok'] = False
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description='Validate and live-prove t3meem per-authority fetch profiles.')
    ap.add_argument('--repo', default=REPO_DEFAULT)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--id', help='single authority id')
    g.add_argument('--all', action='store_true', help='check all non-aggregator authorities')
    ap.add_argument('--live', action='store_true', help='fetch URLs freshly to prove the method works')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--timeout', type=int, default=25)
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    repo = Path(a.repo)
    auths = _load_auths(repo)
    if a.id:
        if a.id not in auths:
            sys.exit(f'unknown authority id: {a.id}')
        ids = [a.id]
    else:
        ids = sorted(k for k, v in auths.items() if v.get('method') != 'aggregator')

    def work(aid: str) -> dict[str, Any]:
        return check_one(repo, aid, auths[aid], a.live, a.timeout)

    if len(ids) == 1 or not a.live:
        checks = [work(i) for i in ids]
    else:
        with cf.ThreadPoolExecutor(max_workers=max(1, a.threads)) as ex:
            checks = list(ex.map(work, ids))
    passed = [c for c in checks if c['ok']]
    failed = [c for c in checks if not c['ok']]
    if a.json:
        print(json.dumps(dict(total=len(checks), passed=len(passed), failed=len(failed),
                              live=a.live, results=checks), ensure_ascii=False, indent=1))
    else:
        for c in checks:
            if c['ok']:
                lv = c.get('live')
                extra = ''
                if lv:
                    s = lv['sources'][0] if lv['sources'] else {}
                    sig = s.get('signals') or {}
                    extra = (f" | http={s.get('http_status')} bytes={s.get('bytes')} "
                             f"candidates={sig.get('candidate_count')} kw={sig.get('keyword_hits')}")
                print(f"[OK ] {c['id']} ({c['name']}){extra}")
            else:
                print(f"[FAIL] {c['id']} ({c['name']}): {'; '.join(c['errors'])}")
    print(f"PROFILES: total={len(checks)} passed={len(passed)} failed={len(failed)} live={a.live}")
    sys.exit(0 if not failed else 1)


if __name__ == '__main__':
    main()
