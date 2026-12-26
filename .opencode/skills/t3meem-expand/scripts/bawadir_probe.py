#!/usr/bin/env python3
"""Cross-regulator probe of bawadir.io (78 Saudi regulators, server-rendered, with dates & types).

Usage:
    python3 bawadir_probe.py [--repo PATH] [--since YYYY-MM-DD] [--until YYYY-MM-DD]
                             [--threads 8] [--no-save]

What it does:
  1. lists regulators from https://bawadir.io/en/regulators
  2. fetches /en/regulators/<id>?from=<since>&to=<until>&sort=newest (pages if needed)
  3. parses every item: published date, title, notation (type), action, instrument URL, original source URL
  4. saves the snapshot to _data/bawadir_window.json
  5. flags "circular-like" items (title/notation mention circular / guide / instruction / direction / تعميم …)
     that are NOT matched by any archived item -> prints GAPS and exits 1 if any candidate needs review
"""
import argparse, concurrent.futures as cf, datetime, html, json, os, re, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import compliance_block_reason, fetch, find_archived

MONTHS = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July',
                                       'August', 'September', 'October', 'November', 'December'], 1)}
CIRC_HINTS = ('circular', 'guide', 'guideline', 'instruction', 'direction', 'policy', 'framework',
              'manual', 'rulebook', 'requirements', 'controls', 'controls', 'تعميم', 'دليل', 'ضوابط', 'تعليمات')
NOT_CIRC = ('press release', 'licensing', 'licence', 'license', 'tender', 'speech', 'statistic',
            'appointment', 'appoint', 'fine', 'penalt', 'consultation', 'draft', 'event', 'forum',
            'conference', 'workshop', 'news', 'announcement', 'launch', 'signs', 'sign', 'mou')


def parse_page(h):
    items = []
    for a in re.findall(r'<article class="item[\s\S]*?</article>', h):
        tm = re.search(r'<a href="([^"]*/instruments/[^"]+)" class="title js-detail">([\s\S]*?)</a>', a)
        if not tm:
            continue
        href, title = tm.group(1), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(2)))).strip()
        nm = re.search(r'class="notation">([\s\S]*?)</div>', a)
        notation = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', nm.group(1)))).strip() if nm else ''
        dm = re.search(r'Published on ([A-Za-z]+) (\d{1,2}), (\d{4})', a)
        iso = ''
        if dm and dm.group(1) in MONTHS:
            iso = f'{dm.group(3)}-{MONTHS[dm.group(1)]:02d}-{int(dm.group(2)):02d}'
        sm = re.search(r'<a href="(https?://[^"]+)" target="_blank" rel="noopener noreferrer" aria-label="[^"]*Original source', a)
        act = re.search(r'<span class="stamp[^"]*">([^<]+)</span>', a)
        items.append(dict(title=title, url='https://bawadir.io' + href if href.startswith('/') else href,
                          notation=notation, date=iso, source=html.unescape(sm.group(1)) if sm else '',
                          action=act.group(1).strip() if act else ''))
    m = re.search(r'data-pages="(\d+)"', h)
    return items, (int(m.group(1)) if m else 1)


def is_circularish(it):
    text = (it['title'] + ' ' + it['notation']).lower()
    if any(k in text for k in NOT_CIRC):
        return False
    return any(k in text for k in CIRC_HINTS)


def kind_of(x):
    """Classify an item: circular (must be archived), guide/controls, regulation/law, or other (news etc.)."""
    txt = (x['title'] + ' ' + x['notation']).lower()
    if any(k in txt for k in ('circular', 'telegram', 'تعميم')):
        return 'circular'
    if any(k in txt for k in ('guide', 'guideline', 'controls', 'requirements', 'framework', 'policy', 'manual')):
        return 'guide'
    if any(k in txt for k in ('regulation', 'law', 'rules', 'decree', 'ministerial decision', 'council decision',
                              'royal order', 'consultation', 'technical regulation', 'implementing', 'violation')):
        return 'regulation'
    return 'other'



def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--since'); ap.add_argument('--until')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--no-save', action='store_true')
    a = ap.parse_args()
    if compliance_block_reason('https://bawadir.io/'):
        print('bawadir.io automated access disabled by compliance policy (ToS §8(b)); see _data/compliance_blocklist.json')
        return
    repo = Path(a.repo)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until = a.since or win['since'], a.until or win['until']
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    listing = fetch('https://bawadir.io/en/regulators')
    regs = sorted(set(re.findall(r'href="/en/regulators/([a-z0-9-]+)"', listing)))
    print(f'regulators on bawadir: {len(regs)} | window {since}..{until}')

    def grab(rid):
        out, page = [], 1
        while True:
            u = f'https://bawadir.io/en/regulators/{rid}?from={since}&to={until}&sort=newest' + (f'&page={page}' if page > 1 else '')
            h = fetch(u)
            if not h:
                raise RuntimeError(f'fetch failed: {u}')
            its, pages = parse_page(h)
            out.extend(its)
            if page >= pages or page >= 4:
                break
            page += 1
        for x in out:
            x['regulator'] = rid
        return out

    all_items, failed = [], []
    with cf.ThreadPoolExecutor(a.threads) as ex:
        futs = {ex.submit(grab, rid): rid for rid in regs}
        for fut in cf.as_completed(futs):
            rid = futs[fut]
            try:
                all_items.extend(fut.result())
            except Exception as e:
                failed.append((rid, str(e)))
    if failed:
        print(f'[ERROR] bawadir: {len(failed)} regulator page(s) failed: {failed[:5]}')
        if not a.no_save:
            print('keeping previous _data/bawadir_window.json (not overwriting with a partial snapshot)')
        sys.exit(1)
    all_items = [x for x in all_items if not x['date'] or (since <= x['date'] <= until)]
    print('in-window items total:', len(all_items))
    print('by notation:', dict(Counter(re.sub(r'\s+', ' ', x['notation']).strip() for x in all_items).most_common(12)))
    if not a.no_save:
        with open(repo / '_data/bawadir_window.json', 'w', encoding='utf-8') as fh:
            json.dump(dict(since=since, until=until, count=len(all_items), items=all_items),
                      fh, ensure_ascii=False, indent=1)

    # classify every in-window item; only unmatched "circular" items are hard gaps
    gaps, guides = [], []
    for x in all_items:
        k = kind_of(x)
        if k == 'circular':
            nums = re.findall(r'\b\d{5}\b', x['title'])
            aid = find_archived(items, x['title'], extra_nums=nums)
            if not aid and x.get('source'):
                for it in items:
                    if x['source'] in (it.get('source') or '') or (it.get('source') or '') in x['source']:
                        aid = it['id']; break
            if not aid:
                gaps.append(x)
        elif k == 'guide':
            guides.append(x)
    print('circular-titled items unmatched (GAPS):', len(gaps))
    for x in gaps:
        print(f"[GAP] {x['regulator']:8} {x['date']} | {x['notation'][:30]:30} | {x['title'][:85]}")
        print(f"      url: {x['url']}  source: {x.get('source', '')[:95]}")
    print(f"guides/controls/requirements in window (review as regulation-like, not circulars): {len(guides)}")
    for x in guides:
        print(f"[GUIDE] {x['regulator']:8} {x['date']} | {x['notation'][:28]:28} | {x['title'][:80]}")
    print(f'RESULT: {len(gaps)} circular gap(s) | {len(guides)} guide(s) for review | {len(all_items)} in-window items checked')
    sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
