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
    """Download ``url`` to ``dest`` atomically; keep any previous file on failure."""
    dest = Path(dest)
    tmp = dest.with_name(dest.name + '.tmp')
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
                                  error='detail-fetch-failed')
        h = df.read_text(encoding='utf-8', errors='ignore')
        src, fil = source_links(h)
        local = None
        tmp = cache / f'_tmp_{slug}'
        # Try the direct-file link first, then the official-source link; detect the type by magic bytes
        # (covers extension-less endpoints like SOCPA GetFile.aspx and MOJ ExportDocument/pdf).
        for u in (fil, src):
            if not u:
                continue
            low = u.lower()
            if any(x in low for x in ('.xlsx', '.doc', '.docx', '.zip')):
                continue
            if not curl(u, tmp):
                continue
            data = tmp.read_bytes() if tmp.exists() else b''
            head = data[:4]
            kind = None
            if head.startswith(b'%PDF'):
                kind = 'pdf'
            elif head.startswith(b'RIFF') and b'WEBP' in data[:16]:
                kind = 'webp'
            elif head[:2] == b'\x89P':
                kind = 'png'
            elif head[:3] == b'\xff\xd8\xff':
                kind = 'jpg'
            if kind:
                # MOJ: one shared monthly-report PDF for all five circulars
                if 'laws-gateway.moj.gov.sa' in low or 'exportdocument/pdf' in low:
                    name = 'moj-monthly-report-91'
                    sub = 'pdf'; ext = 'pdf'
                else:
                    name = slug
                    sub = 'img' if kind in ('webp', 'png', 'jpg') else 'pdf'
                    ext = kind
                out = repo / 'assets' / sub / f'{name}.{ext}'
                out.write_bytes(data)
                local = f'/assets/{sub}/{name}.{ext}'
                break
        if tmp.exists():
            tmp.unlink()
        # Keep an existing local original when a transient download fails (re-runs stay idempotent).
        if not local and prev.get('local') and (repo / prev['local'].lstrip('/')).exists():
            local = prev['local']
        # snapshot: MOJ shares one merged detail snapshot (no per-slug duplicates)
        if 'laws-gateway.moj.gov.sa' in (src or '').lower() or 'exportdocument/pdf' in (src or '').lower():
            snap = repo / 'assets/html/moj-monthly-report-91.html'
            snap.write_text(h, encoding='utf-8')
            return slug, dict(source=src, file_url=fil, local=local, html='/assets/html/moj-monthly-report-91.html')
        snap = repo / 'assets/html' / f'{slug}.html'
        snap.write_text(h, encoding='utf-8')
        return slug, dict(source=src, file_url=fil, local=local, html='/' + str(snap.relative_to(repo)))

    with cf.ThreadPoolExecutor(6) as ex:
        for slug, rec in ex.map(work, rows):
            orig[slug] = rec
            print(slug[:44].ljust(44), '->', rec['local'] or 'NO-FILE')
    json.dump(orig, open(orig_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
