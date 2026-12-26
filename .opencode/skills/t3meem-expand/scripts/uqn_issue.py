#!/usr/bin/env python3
"""Process one Umm Al-Qura Friday issue: download the official PDF and render candidate pages to PNG.

Usage:
    python3 uqn_issue.py 2026-12-18 [--repo PATH] [--out /tmp/t3meem-png/uqn-2026-12-18]
                             [--scale 1.6] [--top 0.85] [--no-render]

Steps performed:
  1. fetch https://portal.uqn.gov.sa/digital?date=DATE and extract the pdf-download/<id>
  2. download https://www.uqn.gov.sa/pdf-download/<id> -> assets/pdf/uqn-issue-DATE.pdf (if missing)
  3. call render_pdf.py with pages='hot' --pair (pages whose text mentions تعميم/برقية/آليات/قرار/توجيه)
  4. print the PNG paths and the exact checklist for recording results

After reading the PNGs (image-reading tool!):
  - add any circular to _data/manual_items.json (see docs/how-to-add-one-circular.md)
  - record the issue in _data/uqn_issues.json: {"date","issue","pdf","reviewed","found":[ids]}
  - run rebuild.py + coverage_audit.py
"""
import argparse, json, os, re, subprocess, sys, datetime
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parents[3]
sys.path.insert(0, str(SCRIPTS))
from common import UA, check_url_compliance


def curl(url, dest=None, head=False):
    ok, why = check_url_compliance(url)
    if not ok:
        print(f'[BLOCKED] {url}: {why}')
        return ''
    cmd = ['curl', '-sS', '-L', '--max-time', '90', '-A', UA, url]
    if dest:
        cmd += ['-o', str(dest)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout or ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('date', help='Friday issue date YYYY-MM-DD')
    ap.add_argument('--repo', default=str(REPO))
    ap.add_argument('--out')
    ap.add_argument('--scale', default='1.6')
    ap.add_argument('--top', default='0.85')
    ap.add_argument('--no-render', action='store_true')
    a = ap.parse_args()
    try:
        d = datetime.date.fromisoformat(a.date)
    except ValueError:
        sys.exit('date must be YYYY-MM-DD')
    if d.weekday() != 4:
        print(f'[WARN] {a.date} is not a Friday — Umm Al-Qura issues are dated Fridays; continuing anyway')
    repo = Path(a.repo)
    pdf = repo / 'assets/pdf' / f'uqn-issue-{a.date}.pdf'
    if not pdf.exists():
        html = curl(f'https://portal.uqn.gov.sa/digital?date={a.date}')
        m = re.search(r'pdf-download/(\d+)', html)
        if not m:
            sys.exit(f'could not find pdf-download id on https://portal.uqn.gov.sa/digital?date={a.date}')
        dl = f'https://www.uqn.gov.sa/pdf-download/{m.group(1)}'
        print('downloading', dl)
        curl(dl, pdf)
        head = pdf.read_bytes()[:4] if pdf.exists() else b''
        if not head.startswith(b'%PDF'):
            if pdf.exists():
                pdf.unlink()
            sys.exit('download did not produce a PDF (site may be rate-limiting; retry)')
    print('issue PDF:', pdf)
    if a.no_render:
        return
    out = a.out or f'/tmp/t3meem-png/uqn-{a.date}'
    cmd = ['uv', 'run', '--with', 'pypdfium2', '--with', 'pillow', '--with', 'pypdf',
           'python', str(SCRIPTS / 'render_pdf.py'), str(pdf), 'hot',
           '--pair', '--top', a.top, '--scale', a.scale, '--out', out, '--label', f'uqn-{a.date}']
    print('$', ' '.join(cmd))
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print('[WARN] render failed — run the render_pdf.py command manually:', ' '.join(cmd))
    print('\nNEXT:')
    print('  1) read every PNG above visually (do not trust extracted text)')
    print('  2) add any circular to _data/manual_items.json (use a gazette PDF path + page in note)')
    print(f"  3) record the issue in _data/uqn_issues.json: {{'date':'{a.date}','issue':'<issue no>','pdf':'/assets/pdf/uqn-issue-{a.date}.pdf','reviewed':'<today>','found':[ids]}}")
    print('  4) python3 .opencode/skills/t3meem-expand/scripts/rebuild.py && jekyll build -d _site && python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py')


if __name__ == '__main__':
    main()
