#!/usr/bin/env python3
"""Harvest the arbiter.sa /circulars catalogue (all pages) into <cache>/items.jsonl.

Usage:
    python3 harvest_arbiter.py [--cache /tmp/t3meem-harvest] [--refresh] [--since YYYY-MM-DD --until YYYY-MM-DD]

Notes:
  * List pages are server-rendered; pagination is `?page=N` (about 195 pages at 30 items each).
  * Dates appear in two orders (greg first OR hijri first). Each date chip is
    `<bdi>YYYY-MM-DD</bdi>هـ|م` — map by the trailing هـ/م, never by position.
  * Kinds are `تعميم`, `قرار`, `قرار تركز اقتصادي`. Only `تعميم` is in scope for t3meem.
"""
import re, json, glob, html, sys, argparse, subprocess, concurrent.futures as cf, os, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import UA, check_url_compliance

BASE = 'https://law.arbiter.sa'
CHIP_DATE = re.compile(r'<bdi>(\d{4}-\d{2}-\d{2})</bdi>\s*(هـ|م)')


def parse_page(path):
    h = open(path, encoding='utf-8', errors='ignore').read()
    out = []
    for b in re.split(r'<div class="item">', h)[1:]:
        m = re.search(r'<h3><a href="(/circular/[^"]+)"[^>]*>([\s\S]*?)</a></h3>', b)
        if not m:
            continue
        slug = m.group(1).rsplit('/', 1)[-1]
        title = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        kind = re.search(r'chip brand">([^<]+)</span>', b)
        num = None
        for nm in re.finditer(r'رقم <bdi>([^<]+)</bdi>', b):
            num = nm.group(1).strip()
        hijri = greg = None
        for d, suf in CHIP_DATE.findall(b):
            if suf == 'هـ' or d.startswith('14'):
                hijri = d
            else:
                greg = d
        ent = re.search(r'href="/circulars\?entity=[^"]*">([^<]+)</a>', b)
        rank = re.search(r'الصلاحية: ([^<]+)</a>', b)
        iss = re.search(r'المُصدِر:\s*([^<]+?)\s*(?:<span|</div>)', b)
        status = re.search(r'<div class="circ-meta">([^<]*(?:حالة|حالته)[^<]*)</div>', b)
        tag = re.search(r'<span class="circ-tag (\w+)">([^<]+)</span>', b)
        out.append(dict(
            slug=slug, title=title,
            kind=kind.group(1).strip() if kind else None,
            num=num, hijri=hijri, greg=greg,
            entity=html.unescape(ent.group(1)).strip() if ent else None,
            rank=rank.group(1).strip() if rank else None,
            issuer=html.unescape(iss.group(1)).strip() if iss else None,
            status=html.unescape(status.group(1)).strip() if status else None,
            tag=html.unescape(tag.group(2)).strip() if tag else None,
            tagkind=tag.group(1) if tag else None,
        ))
    return out


def fetch(url, dest):
    """Download a page to ``dest`` atomically; keep any existing copy on failure."""
    dest = Path(dest)
    tmp = dest.with_suffix(dest.suffix + '.tmp')
    ok, why = check_url_compliance(url)
    if not ok:
        sys.stderr.write(f'[SKIP] arbiter: {url}: {why}\n')
        return False
    time.sleep(1.0)
    try:
        r = subprocess.run(['curl', '-sS', '-L', '--compressed', '--max-time', '40',
                            '--connect-timeout', '12', '-A', UA, url, '-o', str(tmp)],
                           check=False, capture_output=True, timeout=60)
        if r.returncode == 0 and tmp.exists() and tmp.stat().st_size > 500:
            os.replace(tmp, dest)
            return True
    finally:
        if tmp.exists():
            tmp.unlink()
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--refresh', action='store_true', help='re-download pages even if cached')
    ap.add_argument('--since'); ap.add_argument('--until')
    a = ap.parse_args()
    cache = Path(a.cache); pages = cache / 'arb_pages'; pages.mkdir(parents=True, exist_ok=True)

    p1 = pages / 'p1.html'
    if a.refresh or not p1.exists():
        if not fetch(f'{BASE}/circulars', p1):
            sys.stderr.write('[ERROR] arbiter: could not download page 1 (keeping existing cache)\n')
            if not p1.exists():
                sys.exit(1)
    h1 = p1.read_text(encoding='utf-8', errors='ignore')
    if 'class="item"' not in h1 and '<div class="item">' not in h1:
        sys.stderr.write('[ERROR] arbiter: page structure changed or page is blocked — aborting\n')
        sys.exit(1)
    maxp = max([int(x) for x in re.findall(r'\?page=(\d+)', h1)] or [1])

    todo = [n for n in range(1, maxp + 1) if a.refresh or not (pages / f'p{n}.html').exists()]
    if todo:
        print(f'downloading {len(todo)} / {maxp} pages ...')
        with cf.ThreadPoolExecutor(1) as ex:
            list(ex.map(lambda n: fetch(f'{BASE}/circulars?page={n}', str(pages / f'p{n}.html')), todo))

    rows, seen = [], set()
    for n in range(1, maxp + 1):
        f = pages / f'p{n}.html'
        if not f.exists():
            continue
        for r in parse_page(f):
            if r['slug'] in seen:
                continue
            seen.add(r['slug']); rows.append(r)

    if not rows:
        sys.stderr.write('[ERROR] arbiter: parsed 0 items — keeping previous items.jsonl\n')
        sys.exit(1)
    out = cache / 'items.jsonl'
    tmp = out.with_suffix('.jsonl.tmp')
    with tmp.open('w', encoding='utf-8') as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + '\n')
    os.replace(tmp, out)
    gd = [r['greg'] for r in rows if r['greg']]
    print(f'items: {len(rows)} | pages: {maxp} | greg range: {min(gd)} .. {max(gd)}')
    from collections import Counter
    print('kinds:', dict(Counter(r['kind'] for r in rows)))
    if a.since and a.until:
        w = [r for r in rows if r['kind'] == 'تعميم' and r['greg'] and a.since <= r['greg'] <= a.until]
        print(f'in-window تعميم ({a.since}..{a.until}): {len(w)}')
        print('  copy them into _data/arbiter_items.json via update_arbiter_data.py or manually')


if __name__ == '__main__':
    main()
