#!/usr/bin/env python3
"""Direct harvester for وزارة السياحة (MT) — https://mt.gov.sa/ar/guidelines-and-regulations

MT blocks plain curl (403); it needs full browser-like headers. The page renders an Angular list of
`<li class="doc">` entries: <h3>title</h3><p><time datetime="YYYY-MM-DD">…</time> · category</p>
<a href="https://cdn.mt.gov.sa/...">. Category «التعاميم» = circulars.

Usage:
    python3 harvest_mt.py [--repo PATH] [--cache /tmp/t3meem-harvest] [--since] [--until] [--save]
Exits 1 when an in-window «التعاميم» entry is not matched by any archived item.
"""
import argparse, html, json, os, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import find_archived

URL = 'https://mt.gov.sa/ar/guidelines-and-regulations'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
HDRS = ['-H', 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
        '-H', 'Accept-Language: ar,en;q=0.9', '-H', 'Upgrade-Insecure-Requests: 1',
        '-H', 'sec-ch-ua: "Chromium";v="122"', '-H', 'sec-fetch-mode: navigate',
        '-H', 'sec-fetch-site: none', '-H', 'sec-fetch-user: ?1', '-H', 'sec-fetch-dest: document']


def fetch_mt(url=URL):
    for _ in range(2):
        r = subprocess.run(['curl', '-sS', '-L', '--max-time', '40', '-A', UA] + HDRS + [url],
                           capture_output=True, text=True)
        if r.stdout and 'class="doc"' in r.stdout:
            return r.stdout
    return (r.stdout or '')


def parse(h):
    out = []
    for m in re.finditer(r'<li[^>]*class="doc"[^>]*>([\s\S]*?)</li>', h):
        b = m.group(1)
        tm = re.search(r'<h3[^>]*>([\s\S]*?)</h3>', b)
        dm = re.search(r'<time[^>]*datetime="(\d{4}-\d{2}-\d{2})"', b)
        hm = re.search(r'href="(https://cdn\.mt\.gov\.sa/[^"]+)"', b)
        pm = re.search(r'</time>([\s\S]*?)</p>', b)
        if not tm:
            continue
        title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(1)))).strip()
        cat = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', pm.group(1)))).strip(' ·') if pm else ''
        out.append(dict(title=title, date=dm.group(1) if dm else '', url=html.unescape(hm.group(1)) if hm else '',
                        category=cat.split('·')[-1].strip() if cat else ''))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--since'); ap.add_argument('--until')
    ap.add_argument('--save', action='store_true')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache); cache.mkdir(parents=True, exist_ok=True)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until = a.since or win['since'], a.until or win['until']
    h = fetch_mt()
    if 'class="doc"' not in h:
        print('MT: page fetch failed or structure changed (no li.doc)'); sys.exit(2)
    docs = parse(h)
    circs = [d for d in docs if 'تعاميم' in d['category'] or 'تعميم' in d['category']]
    if a.save:
        json.dump(dict(since=since, until=until, docs=len(docs), circulars=circs),
                  open(cache / 'mt_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    arch = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    inwin = [d for d in circs if d['date'] and since <= d['date'] <= until]
    gaps = []
    for x in inwin:
        fname = x['url'].rsplit('/', 1)[-1]
        aid = None
        for it in arch:
            blob = (it.get('source') or '') + ' ' + (it.get('note') or '') + ' ' + (it.get('html') or '')
            if x['url'] in blob or (fname and fname in blob):
                aid = it['id']; break
        if not aid:
            aid = find_archived(arch, x['title'])
        if not aid:
            gaps.append(x)
    print(f'MT docs on page: {len(docs)} | circulars (التعاميم): {len(circs)} | in-window: {len(inwin)} | unmatched: {len(gaps)}')
    for x in gaps:
        print(f"[GAP] {x['date']} | {x['title'][:90]} | {x['url']}")
    sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
