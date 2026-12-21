#!/usr/bin/env python3
"""Probe every registered authority's official listing URL for direct-harvesting capability.

Usage: python3 probe_authorities.py [--repo PATH] [--update-feeds] [--threads 8]
Writes _data/authority_probe.json and docs/SOURCE_HEALTH.md.
Detection per authority: fetch ok, title, circular keyword hits (تعميم/تعاميم/circular/directions/instructions),
PDF link count, candidate circular anchors, RSS/Atom/sitemap/api hints; capability class:
  auto            — already covered by a direct harvester/ledger source (coverage_sources)
  direct-html     — official HTML page exposes circular keywords + document links (harvestable)
  page-no-circ    — page reachable but no circular signals in static HTML
  fetch-failed    — blocked/timeout/403 (needs browser/headless or manual)
With --update-feeds: any RSS/Atom link that parses as a feed is appended to _data/feeds.json (deduped).
"""
import argparse, concurrent.futures as cf, datetime, html, json, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import fetch

KW = re.compile(r'(تعميم|تعاميم|التعاميم|تعميمية|circular|Circular|directions|instructions)')


def probe(au):
    url = au.get('listing') or ''
    out = dict(id=au['id'], name=au.get('name', ''), method=au.get('method', ''), url=url,
               ok=False, size=0, title='', kw_hits=0, pdf_links=0, candidates=[], feeds=[], hints=[])
    if not url:
        return out
    h = fetch(url, ttl=3600)
    if not h:
        return out
    out['ok'] = True
    out['size'] = len(h)
    tm = re.search(r'<title[^>]*>([\s\S]{0,200}?)</title>', h, re.I)
    out['title'] = re.sub(r'\s+', ' ', html.unescape(tm.group(1))).strip() if tm else ''
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', ' ', h))))
    out['kw_hits'] = len(KW.findall(text[:400000]))
    out['pdf_links'] = len(re.findall(r'href="[^"]+\.(?:pdf|PDF)"', h))
    # candidate circular anchors (text contains keyword)
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>([\s\S]{0,180}?)</a>', h):
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2)))).strip()
        if KW.search(t) and len(t) > 8:
            out['candidates'].append(dict(text=t[:140], href=m.group(1)[:300]))
        if len(out['candidates']) >= 6:
            break
    # feeds / sitemaps / api hints
    for m in re.finditer(r'<link[^>]+(?:type="application/(?:rss|atom)\+xml"[^>]*href="([^"]+)"|href="([^"]+)"[^>]*type="application/(?:rss|atom)\+xml")', h, re.I):
        out['feeds'].append(html.unescape(m.group(1) or m.group(2)))
    for m in re.finditer(r'href="([^"]*(?:rss|feed|sitemap)[^"]*)"', h, re.I):
        u = html.unescape(m.group(1))
        if u not in out['feeds'] and len(out['feeds']) < 5:
            out['feeds'].append(u)
    if re.search(r'__NEXT_DATA__|__NUXT__|self\.__next_f|<base href="/">|ng-version', h):
        out['hints'].append('js-app')
    if re.search(r'/_api/|/api/|graphql|strapi', h, re.I):
        out['hints'].append('api-hint')
    # capability
    if au.get('coverage_sources') or au.get('bawadir_id') and au.get('method') != 'manual':
        out['capability'] = 'auto'
    elif out['kw_hits'] > 0 and (out['pdf_links'] > 0 or out['candidates']):
        out['capability'] = 'direct-html'
    else:
        out['capability'] = 'page-no-circ'
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--update-feeds', action='store_true')
    a = ap.parse_args()
    repo = Path(a.repo)
    auths = json.load(open(repo / '_data/authorities.json', encoding='utf-8'))
    with cf.ThreadPoolExecutor(a.threads) as ex:
        res = list(ex.map(probe, auths))
    # fetch-failed classification
    for r in res:
        if not r['ok']:
            r['capability'] = 'fetch-failed'
            if r['method'] == 'auto':
                r['capability'] = 'auto'
    # feed validation & optional update
    feeds_p = repo / '_data/feeds.json'
    feeds = json.load(open(feeds_p, encoding='utf-8')) if feeds_p.exists() else []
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
            x = fetch(u, ttl=3600)
            if x and '<item' in x and '<rss' in x.lower() or (x and '<feed' in x):
                r.setdefault('valid_feeds', []).append(u)
                new_feeds.append(dict(id=(r['id'] + '_rss'), authority=r['id'], url=u,
                                      note=f"خلاصة RSS/Atom رسمية اكتُشفت آليًا من {r['url']}"))
    if a.update_feeds and new_feeds:
        feeds.extend(new_feeds)
        json.dump(feeds, open(feeds_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # outputs
    json.dump(dict(generated=datetime.date.today().isoformat(), count=len(res),
                   by_capability={k: sum(1 for r in res if r['capability'] == k) for k in set(r['capability'] for r in res)},
                   authorities=res), open(repo / '_data/authority_probe.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    L = ['# صحة المصادر وقدرة الحصد المباشر — t3meem', '',
         f'مُولَّد آليًا بواسطة `probe_authorities.py` في {datetime.date.today().isoformat()} — لكل جهة في السجل ({len(res)}) فُحصت صفحتها الرسمية.',
         '', '**دلالة الأعمدة:** `auto` = مغطاة بحاصد مباشر/سجل تغطية؛ `direct-html` = صفحة رسمية تحوي كلمات تعاميم وروابط ملفات (قابلة للحصد)؛ `page-no-circ` = الصفحة تعمل بلا إشارات تعاميم في HTML الساكن؛ `fetch-failed` = حجب/فشل (يحتاج متصفحًا أو فحصًا يدويًا).',
         '', '| الجهة | الطريقة | القدرة | كلمات تعاميم | PDF | مرشحات | خلاصات مكتشفة |', '|---|---|---|---:|---:|---:|---|']
    emoji = {'auto': '✅ auto', 'direct-html': '🟢 direct-html', 'page-no-circ': '⚪ page-no-circ', 'fetch-failed': '⛔ fetch-failed'}
    for r in sorted(res, key=lambda x: (x['capability'] != 'auto', x['capability'] != 'direct-html', x['id'])):
        L.append(f"| {r['name']} (`{r['id']}`) | {r['method']} | {emoji.get(r['capability'], r['capability'])} | {r['kw_hits']} | {r['pdf_links']} | {len(r['candidates'])} | {len(r.get('valid_feeds', []))} |")
    L += ['', '## جهات قابلة للحصد المباشر (direct-html) — مرشحة لأتمتة قادمة', '']
    for r in res:
        if r['capability'] == 'direct-html':
            L.append(f"### {r['name']} (`{r['id']}`) — {r['url']}")
            for c in r['candidates'][:4]:
                L.append(f"- {c['text']} → {c['href']}")
            L.append('')
    (repo / 'docs/SOURCE_HEALTH.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    from collections import Counter
    print('probed authorities:', len(res), '| by capability:', dict(Counter(r['capability'] for r in res)))
    print('new valid feeds found:', len(new_feeds), [f['url'] for f in new_feeds][:8])
    print('direct-html bodies:', [r['id'] for r in res if r['capability'] == 'direct-html'][:30])
    print('fetch-failed bodies:', [r['id'] for r in res if r['capability'] == 'fetch-failed'][:30])


if __name__ == '__main__':
    main()
