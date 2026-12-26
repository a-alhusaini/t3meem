#!/usr/bin/env python3
"""Probe every registered authority's official listing URL for harvesting capability.

Usage: python3 probe_authorities.py [--repo PATH] [--update-feeds] [--threads 8]
Writes _data/authority_probe.json and docs/SOURCE_HEALTH.md.

Detection per authority: fetch ok (with retry + insecure-TLS fallback for public
sites with incomplete certificate chains), HTTP status, title, circular keyword
hits (تعميم/تعاميم/circular/directions/instructions), PDF link count, candidate
circular anchors, RSS/Atom/sitemap/api hints.  Capability classes:
  auto            — already covered by a direct harvester/ledger source (coverage_sources)
  direct-html     — official HTML page exposes circular keywords + document links (harvestable)
  page-no-circ    — page reachable but no circular signals in static HTML
  fetch-failed    — blocked/timeout/DNS/HTTP failure (needs manual or browser fallback)

With --update-feeds: any RSS/Atom link that parses as a feed is appended to
_data/feeds.json (deduped).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime
import html
import json
import re
import sys
import urllib.parse as up
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import compliance_block_reason, fetch_page, is_blocked_page, load_json, save_json, strip_tags

KW = re.compile(r'(تعميم|تعاميم|التعاميم|تعميمية|circular|Circular|directions|instructions)')
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


def probe(au):
    url = au.get('listing') or ''
    out = dict(id=au['id'], name=au.get('name', ''), method=au.get('method', ''), url=url,
               ok=False, http_status=0, error='', tls_insecure=False, size=0, title='',
               kw_hits=0, pdf_links=0, candidates=[], feeds=[], hints=[])
    if not url:
        out['error'] = 'no_listing_url'
        return out
    if au.get('automated') is False or au.get('method') == 'aggregator' or compliance_block_reason(url):
        out['error'] = 'compliance_blocked'
        return out
    page = fetch_page(url, ttl=3600, timeout=25, allow_stale=False)
    out['http_status'] = int(page.get('http_status') or 0)
    out['error'] = page.get('error') or ''
    out['tls_insecure'] = bool(page.get('tls_insecure'))
    if not page['ok'] or is_blocked_page(page.get('body')):
        if page['ok']:
            out['error'] = 'blocked_waf'
        return out
    h = page.get('body') or ''
    out['ok'] = True
    out['size'] = len(h.encode('utf-8'))
    tm = re.search(r'<title[^>]*>([\s\S]{0,200}?)</title>', h, re.I)
    out['title'] = strip_tags(tm.group(1)) if tm else ''
    text = strip_tags(h)[:400000]
    out['kw_hits'] = len(KW.findall(text))
    out['pdf_links'] = len(re.findall(r'href="[^"]+\.(?:pdf|PDF)"', h))
    # candidate circular anchors (text contains keyword)
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>([\s\S]{0,180}?)</a>', h):
        t = strip_tags(m.group(2))
        if KW.search(t) and len(t) > 8:
            out['candidates'].append(dict(text=t[:140], href=up.urljoin(url, html.unescape(m.group(1)))[:300]))
        if len(out['candidates']) >= 6:
            break
    # feeds / sitemaps / api hints
    for m in re.finditer(
            r'<link[^>]+(?:type="application/(?:rss|atom)\+xml"[^>]*href="([^"]+)"|'
            r'href="([^"]+)"[^>]*type="application/(?:rss|atom)\+xml")', h, re.I):
        out['feeds'].append(up.urljoin(url, html.unescape(m.group(1) or m.group(2))))
    # Feed/sitemap hints only for genuine feed-looking URLs: a path segment
    # exactly rss/feed/feeds/atom, or a file ending in .xml/.rss/.atom.
    # Substring matching is wrong (e.g. "rss" inside MembersSearch.aspx or
    # "sitemap" inside SiteMap.aspx caused extra requests to non-feed pages).
    for m in re.finditer(r'href="([^"]+)"', h, re.I):
        u = up.urljoin(url, html.unescape(m.group(1)))
        sp = up.urlsplit(u)
        path = sp.path.lower()
        head, _, name = path.rpartition('/')
        segs = [s for s in head.split('/') if s]
        if (name.endswith(('.xml', '.rss', '.atom'))
                or any(s in ('rss', 'feed', 'feeds', 'atom') for s in segs)):
            if u not in out['feeds'] and len(out['feeds']) < 5:
                out['feeds'].append(u)
    if re.search(r'__NEXT_DATA__|__NUXT__|self\.__next_f|<base href="/">|ng-version', h):
        out['hints'].append('js-app')
    if re.search(r'/_api/|/api/|graphql|strapi', h, re.I):
        out['hints'].append('api-hint')
    # capability
    if au.get('coverage_sources') or (au.get('bawadir_id') and au.get('method') != 'manual'):
        out['capability'] = 'auto'
    elif out['kw_hits'] > 0 and (out['pdf_links'] > 0 or out['candidates']):
        out['capability'] = 'direct-html'
    else:
        out['capability'] = 'page-no-circ'
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--update-feeds', action='store_true')
    a = ap.parse_args()
    repo = Path(a.repo)
    auths = load_json(repo / '_data/authorities.json', []) or []
    with cf.ThreadPoolExecutor(a.threads) as ex:
        res = list(ex.map(probe, auths))
    # fetch-failed classification
    for r in res:
        if not r['ok']:
            r['capability'] = 'auto' if r['method'] == 'auto' else 'fetch-failed'
    # feed validation & optional update
    feeds_p = repo / '_data/feeds.json'
    feeds = load_json(feeds_p, []) or []
    have = {f['url'] for f in feeds}
    new_feeds = []
    seen = set()
    for r in res:
        for u in r['feeds']:
            if not u.startswith('http'):
                continue
            if u in seen or u in have:
                continue
            seen.add(u)
            x = fetch_page(u, ttl=3600, timeout=25, allow_stale=False)
            body = x.get('body') or ''
            is_feed = bool(x['ok'] and ((('<item' in body and '<rss' in body.lower()) or '<feed' in body.lower())))
            if is_feed:
                r.setdefault('valid_feeds', []).append(u)
                new_feeds.append(dict(id=(r['id'] + '_rss'), authority=r['id'], url=u,
                                      note=f"خلاصة RSS/Atom رسمية اكتُشفت آليًا من {r['url']}"))
    if a.update_feeds and new_feeds:
        feeds.extend(new_feeds)
        save_json(feeds_p, feeds)
    # outputs
    save_json(repo / '_data/authority_probe.json',
              dict(generated=datetime.date.today().isoformat(), count=len(res),
                   by_capability=dict(Counter(r['capability'] for r in res)),
                   authorities=res))
    L = ['# صحة المصادر وقدرة الحصد المباشر — t3meem', '',
         f'مُولَّد آليًا بواسطة `probe_authorities.py` في {datetime.date.today().isoformat()} — لكل جهة في السجل ({len(res)}) فُحصت صفحتها الرسمية.',
         '', '**دلالة الأعمدة:** `auto` = مغطاة بحاصد مباشر/سجل تغطية؛ `direct-html` = صفحة رسمية تحوي كلمات تعاميم وروابط ملفات (قابلة للحصد)؛ `page-no-circ` = الصفحة تعمل بلا إشارات تعاميم في HTML الساكن؛ `fetch-failed` = حجب/فشل DNS/HTTP (يحتاج فحصًا يدويًا أو متصفحًا).',
         '', '| الجهة | الطريقة | القدرة | HTTP | كلمات تعاميم | PDF | مرشحات | خلاصات مكتشفة | ملاحظة |',
         '|---|---|---|---:|---:|---:|---:|---:|---|']
    emoji = {'auto': '✅ auto', 'direct-html': '🟢 direct-html', 'page-no-circ': '⚪ page-no-circ', 'fetch-failed': '⛔ fetch-failed'}
    for r in sorted(res, key=lambda x: (x['capability'] != 'auto', x['capability'] != 'direct-html', x['id'])):
        note = r.get('error') or ''
        if r.get('tls_insecure'):
            note = (note + ' ' if note else '') + 'TLS insecure fallback'
        L.append(f"| {r['name']} (`{r['id']}`) | {r['method']} | {emoji.get(r['capability'], r['capability'])} | "
                 f"{r['http_status'] or '—'} | {r['kw_hits']} | {r['pdf_links']} | {len(r['candidates'])} | "
                 f"{len(r.get('valid_feeds', []))} | {note} |")
    L += ['', '## جهات قابلة للحصد المباشر (direct-html) — مرشحة لأتمتة قادمة', '']
    for r in res:
        if r['capability'] == 'direct-html':
            L.append(f"### {r['name']} (`{r['id']}`) — {r['url']}")
            for c in r['candidates'][:4]:
                L.append(f"- {c['text']} → {c['href']}")
            L.append('')
    (repo / 'docs/SOURCE_HEALTH.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print('probed authorities:', len(res), '| by capability:', dict(Counter(r['capability'] for r in res)))
    print('new valid feeds found:', len(new_feeds), [f['url'] for f in new_feeds][:8])
    print('direct-html bodies:', [r['id'] for r in res if r['capability'] == 'direct-html'][:30])
    print('fetch-failed bodies:', [r['id'] for r in res if r['capability'] == 'fetch-failed'][:30])


if __name__ == '__main__':
    main()
