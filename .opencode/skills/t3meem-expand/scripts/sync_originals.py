#!/usr/bin/env python3
"""For arbiter.sa items (default: kind=تعميم inside the window) fetch:
  - the item detail page (snapshot -> assets/html/<slug>.html)
  - the official file linked from it (PDF -> assets/pdf/<slug>.pdf, image -> assets/img/<slug>.<ext>)
and write <cache>/originals.json  {slug: {source, file_url, local}}.

Usage:
    python3 sync_originals.py [--cache /tmp/t3meem-harvest] [--since ... --until ...]
                              [--slugs slug1,slug2 | --all]
"""
import re, json, os, subprocess, html, argparse, concurrent.futures as cf, time, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import UA, check_url_compliance

BASE = 'https://law.arbiter.sa'


def curl(url, dest, referer=None, timeout=60):
    """Download ``url`` to ``dest`` atomically; keep any previous file on failure."""
    dest = Path(dest)
    tmp = dest.with_name(dest.name + '.tmp')
    if not check_url_compliance(url)[0]:
        return False
    time.sleep(1.0)
    cmd = ['curl', '-sS', '-L', '--compressed', '--max-time', str(timeout),
           '--connect-timeout', '12', '-A', UA, url, '-o', str(tmp)]
    if referer:
        cmd[1:1] = ['-e', referer]
    try:
        for _ in range(2):
            try:
                r = subprocess.run(cmd, capture_output=True, timeout=timeout + 15)
            except Exception:
                continue
            if r.returncode == 0 and tmp.exists() and tmp.stat().st_size > 200:
                os.replace(tmp, dest)
                return True
    finally:
        if tmp.exists():
            tmp.unlink()
    return False


def source_links(h):
    src = re.findall(r'<a[^>]+href="([^"]+)"[^>]*>المصدر الرسمي', h)
    fil = re.findall(r'<a[^>]+href="([^"]+)"[^>]*>الملفّ', h)
    return (html.unescape(src[0]) if src else None, html.unescape(fil[0]) if fil else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--since'); ap.add_argument('--until')
    ap.add_argument('--slugs'); ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    cache = Path(a.cache); det = cache / 'arbdet'; det.mkdir(parents=True, exist_ok=True)
    repo = Path(a.repo)
    for d in ('pdf', 'img', 'html'):
        (repo / 'assets' / d).mkdir(parents=True, exist_ok=True)

    rows = [json.loads(l) for l in open(cache / 'items.jsonl', encoding='utf-8')]
    if a.slugs:
        want = set(a.slugs.split(','))
        rows = [r for r in rows if r['slug'] in want]
    elif not a.all:
        rows = [r for r in rows if r['kind'] == 'تعميم' and r['greg']
                and a.since and a.until and a.since <= r['greg'] <= a.until]

    orig_path = cache / 'originals.json'
    orig = json.load(open(orig_path, encoding='utf-8')) if orig_path.exists() else {}

    def work(r):
        slug = r['slug']
        prev = orig.get(slug, {})
        df = det / f'{slug}.html'
        if not df.exists() or df.stat().st_size < 200:
            if not curl(f'{BASE}/circular/{slug}', df, timeout=30):
                if prev:
                    return slug, prev
                return slug, dict(source=None, file_url=None, local=None, html=None,
                                  link_only=True, error='detail-fetch-failed')
        h = df.read_text(encoding='utf-8', errors='ignore')
        src, fil = source_links(h)
        # Link-only: never download or publicly re-host full PDFs/HTML snapshots.
        return slug, dict(source=src or prev.get('source'), file_url=fil or prev.get('file_url'),
                          local=None, html=None, link_only=True)

    with cf.ThreadPoolExecutor(6) as ex:
        for slug, rec in ex.map(work, rows):
            orig[slug] = rec
            print(slug[:44].ljust(44), '->', rec['local'] or 'NO-FILE')
    json.dump(orig, open(orig_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
