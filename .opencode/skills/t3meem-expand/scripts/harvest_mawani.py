#!/usr/bin/env python3
"""Direct harvester for الهيئة العامة للموانئ (Mawani) — mawani.gov.sa Strapi API.

Endpoint (discovered in the site's JS chunk `Circulars-*.js`):
  GET https://mawani.gov.sa/api/circulars?populate=*&locale=ar&pagination[pageSize]=100&pagination[page]=N&sort=ReleaseDate:desc
  optional filters: filters[$and][0][ReleaseDate][$gte]=YYYY-MM-DD  &  [$lte]

Usage:
    python3 harvest_mawani.py [--repo PATH] [--cache /tmp/t3meem-harvest] [--since] [--until] [--pages 0=all]
Prints harvest count/date range and any in-window circular NOT matched by an archived item (exit 1 if gap).
Saves all harvested circulars to <cache>/mawani_catalogue.json.
"""
import argparse, html, json, os, sys
from pathlib import Path
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import fetch, find_archived

API = 'https://mawani.gov.sa/api/circulars'


class HarvestError(RuntimeError):
    """Raised when the official API cannot be reached or returns invalid data."""


def media_url(f):
    try:
        a = f['data']['attributes']
        return 'https://mawani.gov.sa' + (a.get('url') or '') if (a.get('url') or '').startswith('/') else (a.get('url') or '')
    except Exception:
        return ''


def collect(since=None, until=None, max_pages=0):
    items, page, page_count = [], 1, 1
    while page <= page_count and (not max_pages or page <= max_pages):
        q = [('populate', '*'), ('locale', 'ar'), ('pagination[pageSize]', '100'), ('pagination[page]', str(page)), ('sort', 'ReleaseDate:desc')]
        if since:
            q.append((f'filters[$and][0][ReleaseDate][$gte]', since))
        if until:
            q.append((f'filters[$and][{1 if since else 0}][ReleaseDate][$lte]', until))
        h = fetch(API + '?' + urlencode(q))
        try:
            d = json.loads(h)
        except Exception as e:
            if page == 1 and not items:
                raise HarvestError(f'Mawani API returned invalid JSON for page {page}: {e}') from e
            break
        if not isinstance(d, dict):
            if page == 1 and not items:
                raise HarvestError('Mawani API returned unexpected payload')
            break
        data = d.get('data') or []
        page_count = int(((d.get('meta') or {}).get('pagination') or {}).get('pageCount') or 1)
        for x in data:
            a = x.get('attributes') or x
            items.append(dict(
                id=x.get('id'), num=str(a.get('CircularNumber') or '').strip(),
                title=html.unescape(str(a.get('Description') or '')).strip(),
                date=str(a.get('ReleaseDate') or '')[:10],
                pdf=media_url(a.get('File'))))
        page += 1
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--since'); ap.add_argument('--until')
    ap.add_argument('--pages', type=int, default=0)
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache); cache.mkdir(parents=True, exist_ok=True)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until = a.since or win['since'], a.until or win['until']
    items = collect(since, until, a.pages)
    json.dump(items, open(cache / 'mawani_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dates = sorted(x['date'] for x in items if x['date'])
    print(f'Mawani circulars harvested: {len(items)} | date range: {dates[0] if dates else "?"} .. {dates[-1] if dates else "?"}')
    arch = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    inwin = [x for x in items if x['date'] and since <= x['date'] <= until]
    gaps = []
    for x in inwin:
        nums = [x['num']] if x['num'] else []
        aid = find_archived(arch, x['title'], extra_nums=nums)
        if not aid and x['pdf']:
            fname = x['pdf'].split('/')[-1]
            for it in arch:
                if fname and fname in (it.get('source') or '') + ' ' + (it.get('note') or ''):
                    aid = it['id']; break
        if not aid:
            gaps.append(x)
    print(f'in-window Mawani circulars ({since}..{until}): {len(inwin)} | unmatched (gaps): {len(gaps)}')
    for x in gaps:
        print(f"[GAP] {x['date']} | رقم {x['num']} | {x['title'][:85]} | {x['pdf'][:95]}")
    sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
