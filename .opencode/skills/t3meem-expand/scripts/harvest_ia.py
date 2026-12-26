#!/usr/bin/env python3
"""Direct harvester for هيئة التأمين (Insurance Authority) — https://www.ia.gov.sa/ar/Regulations

The «التعاميم» tab (category id 3) is an ASP.NET server-side list: switching tab triggers a postback
(`__doPostBack(paginationContainer, 'categoryChanged')` with hfSelectedCategoryId=3) and paging uses
`__doPostBack(...rptPager$ctlNN$lnkPagerPage, '')`. This script replicates that flow against ia.gov.sa directly.

Usage:
    python3 harvest_ia.py [--cache /tmp/t3meem-harvest] [--pages 0] [--since YYYY-MM-DD] [--until YYYY-MM-DD]

Output:
    <cache>/ia_catalogue.json   all circulars harvested (title, date iso, pdf url)
    prints count, date range, and any in-window item not matched by an archived record (exit 1 if gap).
"""
import argparse, html, json, os, re, subprocess, sys, urllib.parse as up
from pathlib import Path
from datetime import date

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import find_archived

from common import UA, check_url_compliance
URL = 'https://www.ia.gov.sa/ar/Regulations'
PREFIX = 'ctl00$ctl36$g_5f4221a9_c9f2_4a67_b580_7f432999ee85$ctl00$'
EVT = PREFIX + 'paginationContainer'


def curl(args, timeout=45):
    ok, why = check_url_compliance(URL)
    if not ok:
        return ''
    return subprocess.run(['curl', '-sS', '-L', '--max-time', str(timeout), '-A', UA] + args,
                          capture_output=True, text=True).stdout or ''


def hidden_fields(h):
    fields = {}
    for m in re.finditer(r'<input[^>]*type="hidden"[^>]*>', h):
        tag = m.group(0)
        n = re.search(r'name="([^"]+)"', tag); v = re.search(r'value="([^"]*)"', tag)
        if n:
            fields[html.unescape(n.group(1))] = html.unescape(v.group(1)) if v else ''
    return fields


def parse_cards(h, cat='3'):
    items = []
    parts = re.split(r"(?=<div class=\"nds-card[^\"]*\"[^>]*data-categoryid=['\"]%s['\"])" % cat, h)[1:]
    for p in parts:
        tm = re.search(r'<h3[^>]*class="[^"]*nds-card-title[^"]*"[^>]*>([\s\S]*?)</h3>', p)
        if not tm:
            continue
        title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(1)))).strip()
        dm = re.search(r'<span class="nds-label">\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*</span>', p)
        iso = f'{dm.group(3)}-{int(dm.group(2)):02d}-{int(dm.group(1)):02d}' if dm else ''
        pm = re.search(r'href="([^"]+\.pdf[^"]*)"', p, re.I)
        pdf = html.unescape(pm.group(1)) if pm else ''
        if pdf.startswith('/'):
            pdf = 'https://www.ia.gov.sa' + up.quote(pdf, safe='/')
        items.append(dict(title=title, date=iso, pdf=pdf))
    return items


def next_pager(h, page):
    """Return the __EVENTTARGET for the pager link labelled page+1 (or None)."""
    for m in re.finditer(r'__doPostBack\(&#39;([^&]+)&#39;,&#39;&#39;\)[^>]*>\s*<span[^>]*>(\d+)</span>', h):
        if int(m.group(2)) == page + 1:
            return html.unescape(m.group(1))
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--pages', type=int, default=0, help='0 = all pages')
    ap.add_argument('--since'); ap.add_argument('--until')
    a = ap.parse_args()
    cache = Path(a.cache); cache.mkdir(parents=True, exist_ok=True)
    jar = str(cache / 'ia_cookies.txt')
    repo = Path(a.repo)

    g = curl(['-c', jar, URL], timeout=35)
    fields = hidden_fields(g)
    cat_key = next((k for k in fields if k.endswith('hfSelectedCategoryId')), None)
    if not cat_key:
        sys.exit('IA: could not find hfSelectedCategoryId — page structure changed')
    fields[cat_key] = '3'
    for k in list(fields):
        if k.endswith('hfResetPage'):
            fields[k] = '1'
    fields['__EVENTTARGET'] = EVT
    fields['__EVENTARGUMENT'] = 'categoryChanged'

    def post(fs, target, arg):
        fs = dict(fs)
        fs['__EVENTTARGET'] = target
        fs['__EVENTARGUMENT'] = arg
        body = cache / 'ia_post.txt'
        body.write_text(up.urlencode(fs), encoding='utf-8')
        return curl(['-b', jar, '-c', jar, '-H', 'Content-Type: application/x-www-form-urlencoded',
                     '--data-binary', '@' + str(body), URL], timeout=45)

    r = post(fields, EVT, 'categoryChanged')
    if 'data-categoryid=' not in r:
        sys.exit('IA: postback returned no cards — aborting')
    all_items, seen, page = [], set(), 1
    while True:
        for it in parse_cards(r):
            if it['title'] in seen:
                continue
            seen.add(it['title']); all_items.append(it)
        fs = hidden_fields(r)
        nt = next_pager(r, page)
        if not nt or (a.pages and page >= a.pages):
            break
        r = post(fs, nt, '')
        page += 1
        if 'data-categoryid=' not in r:
            break
    out = cache / 'ia_catalogue.json'
    json.dump(all_items, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dates = sorted(x['date'] for x in all_items if x['date'])
    print(f'IA circulars harvested: {len(all_items)} | pages: {page} | date range: {dates[0] if dates else "?"} .. {dates[-1] if dates else "?"}')
    print('saved:', out)

    win_since = a.since; win_until = a.until
    if not (win_since and win_until):
        wp = repo / '_data/window.json'
        if wp.exists():
            w = json.load(open(wp, encoding='utf-8'))
            win_since, win_until = (win_since or w['since']), (win_until or w['until'])
    if win_since and win_until:
        items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
        inwin = [x for x in all_items if x['date'] and win_since <= x['date'] <= win_until]
        gaps = []
        for x in inwin:
            aid = find_archived(items, x['title'])
            if not aid and x['pdf']:
                for it in items:
                    if x['pdf'].split('/')[-1] in html.unescape(it.get('source') or '') or x['pdf'].split('/')[-1] in (it.get('note') or ''):
                        aid = it['id']; break
            if aid:
                continue
            # a first page entry may be the paginated list not yet refreshed; report as candidate
            gaps.append(x)
        print(f'in-window IA circulars ({win_since}..{win_until}): {len(inwin)} | unmatched (gaps): {len(gaps)}')
        for x in gaps:
            print(f"[GAP] {x['date']} | {x['title'][:90]} | {x['pdf'][:100]}")
        sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
