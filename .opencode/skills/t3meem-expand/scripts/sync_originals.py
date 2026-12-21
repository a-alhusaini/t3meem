#!/usr/bin/env python3
"""For arbiter.sa items (default: kind=تعميم inside the window) fetch:
  - the item detail page (snapshot -> assets/html/<slug>.html)
  - the official file linked from it (PDF -> assets/pdf/<slug>.pdf, image -> assets/img/<slug>.<ext>)
and write <cache>/originals.json  {slug: {source, file_url, local}}.

Usage:
    python3 sync_originals.py [--cache /tmp/t3meem-harvest] [--since ... --until ...]
                              [--slugs slug1,slug2 | --all]
"""
import re, json, os, subprocess, html, argparse, concurrent.futures as cf
from pathlib import Path

BASE = 'https://law.arbiter.sa'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'


def curl(url, dest, referer=None, timeout=60):
    cmd = ['curl', '-sS', '-L', '--max-time', str(timeout), '-A', UA, url, '-o', str(dest)]
    if referer:
        cmd[1:1] = ['-e', referer]
    subprocess.run(cmd, capture_output=True)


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
    elif not a['all']:
        rows = [r for r in rows if r['kind'] == 'تعميم' and r['greg']
                and a.since and a.until and a.since <= r['greg'] <= a.until]

    orig_path = cache / 'originals.json'
    orig = json.load(open(orig_path, encoding='utf-8')) if orig_path.exists() else {}

    def work(r):
        slug = r['slug']
        df = det / f'{slug}.html'
        if not df.exists():
            curl(f'{BASE}/circular/{slug}', df, timeout=30)
        h = df.read_text(encoding='utf-8', errors='ignore')
        src, fil = source_links(h)
        local = None
        for u in (fil, src):
            if not u:
                continue
            low = u.lower()
            if any(x in low for x in ('.pdf', '.webp', '.png', '.jpg', '.jpeg', '.docx')):
                ext = low.rsplit('.', 1)[1].split('?')[0][:4]
                sub = 'img' if ext in ('webp', 'png', 'jpg', 'jpeg') else 'pdf'
                out = repo / 'assets' / sub / f'{slug}.{ext}'
                curl(u, out)
                head = out.read_bytes()[:4] if out.exists() else b''
                if head.startswith(b'%PDF') or head.startswith(b'RIFF') or head[:2] == b'\x89P':
                    local = f'/assets/{sub}/{slug}.{ext}'
                    break
                elif out.exists():
                    out.unlink()
        (repo / 'assets' / 'html' / f'{slug}.html').write_text(h, encoding='utf-8')
        return slug, dict(source=src, file_url=fil, local=local)

    with cf.ThreadPoolExecutor(6) as ex:
        for slug, rec in ex.map(work, rows):
            orig[slug] = rec
            print(slug[:44].ljust(44), '->', rec['local'] or 'NO-FILE')
    json.dump(orig, open(orig_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
