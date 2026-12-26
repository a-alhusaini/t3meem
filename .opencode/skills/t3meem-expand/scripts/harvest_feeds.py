#!/usr/bin/env python3
"""Direct RSS/Atom feed harvester for authority sites listed in `_data/feeds.json`.

Usage:
    python3 harvest_feeds.py [--repo PATH] [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--save]

Parses RSS <item> / Atom <entry>, extracts title/link/date, keeps items in the range whose
text is circular-like (تعميم/ضوابط/توجيه/تعليمات/Circular/Directions/Instructions) and that are
not already matched by an archived item. Exit 1 when a candidate needs review.
"""
import argparse, email.utils, html, json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import fetch, find_archived, is_blocked_page

CIRC_KW = ('تعميم', 'تعميمية', 'ضوابط', 'توجيه', 'تعليمات', 'آلية', 'circular', 'directions', 'instructions',
           'guidance', 'controls')


def strip_tags(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def parse_date(s):
    s = (s or '').strip()
    if not s:
        return ''
    m = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', s)  # 12/20/2026 (HRSD style)
    if m:
        return f'{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}'
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', s)
    if m:
        return f'{m.group(1)}-{m.group(2)}-{m.group(3)}'
    try:
        dt = email.utils.parsedate_to_datetime(s)
        return dt.astimezone(timezone.utc).date().isoformat()
    except Exception:
        return ''


def parse_feed(xml):
    out = []
    for m in re.finditer(r'<(item|entry)\b[^>]*>([\s\S]*?)</\1>', xml):
        it = m.group(2)
        tm = re.search(r'<title[^>]*>([\s\S]*?)</title>', it)
        raw_title = tm.group(1).strip() if tm else ''
        # many Drupal/feeds wrap titles in an <a href>; prefer that link
        hm = re.search(r'href="([^"]+)"', raw_title)
        lm = re.search(r'<link[^>]*href="([^"]+)"', it) or re.search(r'<link>([^<]+)</link>', it)
        link = html.unescape(hm.group(1)) if hm else (html.unescape(lm.group(1)).strip() if lm else '')
        title = strip_tags(raw_title) or strip_tags(re.search(r'<title[^>]*>([\s\S]*?)</title>', it).group(1) if tm else '')
        dm = re.search(r'<(pubDate|dc:date|published|updated)[^>]*>([^<]+)</', it)
        d = parse_date(dm.group(2)) if dm else ''
        desc = strip_tags(re.search(r'<(description|summary|content)[^>]*>([\s\S]*?)</\1>', it).group(2)) if re.search(r'<(description|summary|content)[^>]*>', it) else ''
        out.append(dict(title=title, link=link, date=d, desc=desc[:300]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--since'); ap.add_argument('--until')
    ap.add_argument('--save', action='store_true')
    a = ap.parse_args()
    repo = Path(a.repo)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until = a.since or win['since'], a.until or win['until']
    feeds = json.load(open(repo / '_data/feeds.json', encoding='utf-8')) if (repo / '_data/feeds.json').exists() else []
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    sweeps = json.load(open(repo / '_data/sweep_log.json', encoding='utf-8')) if (repo / '_data/sweep_log.json').exists() else {}
    dismissed = [d.get('title', '') for d in (sweeps.get('dismissed') or []) if d.get('title')]
    allrows, gaps = [], []
    for f in feeds:
        if f.get('disabled') or f.get('automated_disabled') or f.get('compliance_blocked'):
            print(f"{f['id']:12} SKIPPED (disabled by compliance policy)")
            continue
        xml = fetch(f['url'])
        if is_blocked_page(xml):
            print(f"{f['id']:12} BLOCKED: WAF/challenge page detected (F5/TSPD or Request Rejected) "
                  f"— not treated as an empty feed; request formal access before re-enabling")
            continue
        its = parse_feed(xml)
        for x in its:
            x['feed'] = f['id']; x['authority'] = f.get('authority', '')
        allrows.extend(its)
        inwin = [x for x in its if x['date'] and since <= x['date'] <= until]
        circ = [x for x in inwin if any(k in (x['title'] + ' ' + x['desc']).lower() for k in CIRC_KW)]
        print(f"{f['id']:12} items={len(its):2} in-window={len(inwin):2} circular-like={len(circ)}")
        for x in circ:
            if find_archived(items, x['title']):
                continue
            if any(d[:30] in x['title'] for d in dismissed):
                continue
            gaps.append(x)
    if a.save:
        json.dump(dict(since=since, until=until, count=len(allrows), items=allrows),
                  open(repo / '_data/feeds_window.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for x in gaps:
        print(f"[GAP] {x['feed']:10} {x['date']} | {x['title'][:85]}")
        print(f"      url: {x['link'][:130]}")
    print(f"RESULT: {len(gaps)} circular-like feed candidate(s) to review")
    sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
