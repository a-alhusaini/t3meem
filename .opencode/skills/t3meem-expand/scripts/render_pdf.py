#!/usr/bin/env python3
"""Render PDF pages to PNG so they can be READ visually (the only reliable way for Arabic
government PDFs — extracted text is garbled/reordered).

Run with uv (deps are not installed system-wide):
    uv run --with pypdfium2 --with pillow --with pypdf python render_pdf.py <pdf> <pages> [options]

<pages>:
    1,4,9        explicit 1-based pages
    3-6          range
    all          every page
    hot          heuristic: pages whose extracted text mentions تعميم/برقية/آليات/قرار/توجيه
                 (always verify visually — the heuristic misses pages freely)

Options:
    --out DIR    output directory (default /tmp/t3meem-png)
    --scale S    render scale (default 1.6)
    --top F      keep only the top fraction F of each page, e.g. 0.6 for letter headers (default 1.0)
    --pair       also build side-by-side montages of 2 pages (labeled) to halve the number of reads
    --label P    optional prefix for output filenames (default: pdf stem)

It prints the generated file paths; open them with the image-reading tool (or any viewer).
"""
import argparse, re, sys
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageDraw

HOT_KW = ('تعميم', 'تعميمية', 'برقية', 'آليات', 'قرار', 'توجيه')


def parse_pages(spec, pdf, path):
    n = len(pdf)
    if spec == 'all':
        return list(range(1, n + 1))
    if spec == 'hot':
        import pypdf
        r = pypdf.PdfReader(str(path))
        out = []
        for i, pg in enumerate(r.pages):
            try:
                t = re.sub(r'\s+', ' ', pg.extract_text() or '')
            except Exception:
                t = ''
            if any(k in t for k in HOT_KW):
                out.append(i + 1)
        return out or [1]
    out = set()
    for part in spec.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-', 1)
            out.update(range(int(a), int(b) + 1))
        else:
            out.add(int(part))
    return sorted(p for p in out if 1 <= p <= n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('pages', help='e.g. 1 | 1,4,9 | 3-6 | all | hot')
    ap.add_argument('--out', default='/tmp/t3meem-png')
    ap.add_argument('--scale', type=float, default=1.6)
    ap.add_argument('--top', type=float, default=1.0, help='keep only the top fraction of each page (0-1)')
    ap.add_argument('--pair', action='store_true')
    ap.add_argument('--label')
    a = ap.parse_args()

    path = Path(a.pdf)
    outdir = Path(a.out); outdir.mkdir(parents=True, exist_ok=True)
    label = a.label or path.stem
    pdf = pdfium.PdfDocument(str(path))
    pages = parse_pages(a.pages, pdf, path)
    imgs = []
    for p in pages:
        img = pdf[p - 1].render(scale=a.scale).to_pil()
        w, h = img.size
        if a.top < 1.0:
            img = img.crop((0, 0, w, int(h * a.top)))
        f = outdir / f'{label}_p{p:02d}.png'
        img.save(f)
        imgs.append((p, img.convert('RGB')))
        print(f)
    pdf.close()

    if a.pair:
        for k in range(0, len(imgs), 2):
            grp = imgs[k:k + 2]
            W = 1250
            tiles = []
            for p, im in grp:
                t = im.resize((W, int(im.size[1] * W / im.size[0])))
                d = ImageDraw.Draw(t)
                d.rectangle([0, 0, 190, 28], fill=(0, 0, 0))
                d.text((6, 7), f'{label} p{p}', fill=(255, 255, 255))
                tiles.append(t)
            H = max(t.size[1] for t in tiles)
            m = Image.new('RGB', (sum(t.size[0] for t in tiles) + 10 * (len(tiles) - 1), H), 'white')
            x = 0
            for t in tiles:
                m.paste(t, (x, 0)); x += t.size[0] + 10
            f = outdir / f'{label}_pair{k // 2 + 1:02d}.png'
            m.save(f)
            print(f)


if __name__ == '__main__':
    main()
