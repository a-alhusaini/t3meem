#!/usr/bin/env python3
"""Validate the t3meem archive after rebuild / jekyll build.

Usage: python3 verify.py [--repo PATH]

Checks:
  * every item is inside the window and has a greg date
  * every item has at least one locally saved original (pdf or html) that exists
  * no duplicate ids
  * built _site/index.html (if present) renders the same number of cards and all local links resolve
  * assets/data/circulars.json matches _data/circulars.json
  * reports unreferenced files in assets/
"""
import json, os, re, sys, argparse, glob
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    a = ap.parse_args()
    repo = Path(a.repo)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    ok = True

    ids = [i['id'] for i in items]
    if len(ids) != len(set(ids)):
        ok = False; print('FAIL duplicate ids')
    out_of_window = [i['id'] for i in items if not i.get('greg') or not (win['since'] <= i['greg'] <= win['until'])]
    if out_of_window:
        ok = False; print('FAIL out-of-window:', out_of_window)

    used = set()
    for i in items:
        if not i.get('pdf') and not i.get('html'):
            ok = False; print('FAIL no local original:', i['id'])
        for k in ('pdf', 'html'):
            p = i.get(k)
            if p:
                used.add(p.lstrip('/'))
                if not (repo / p.lstrip('/')).exists():
                    ok = False; print('FAIL missing file:', i['id'], p)

    pub = repo / 'assets/data/circulars.json'
    if not pub.exists() or json.load(open(pub, encoding='utf-8')) != items:
        ok = False; print('FAIL assets/data/circulars.json out of sync (run rebuild.py)')

    site = repo / '_site/index.html'
    if site.exists():
        h = site.read_text(encoding='utf-8')
        cards = len(re.findall(r'<div class="item"', h))
        if cards != len(items):
            ok = False; print(f'FAIL built page has {cards} cards, expected {len(items)}')
        for l in set(re.findall(r'href="(/assets/[^"]+)"', h)):
            if not (repo / '_site' / l.lstrip('/')).exists():
                ok = False; print('FAIL broken built link:', l)

    allfiles = {os.path.relpath(p, repo).replace(os.sep, '/')
                for p in glob.glob(str(repo / 'assets/*/*')) if os.path.isfile(p)}
    unref = sorted(allfiles - used - {'assets/data/circulars.json'})
    if unref:
        print('WARN unreferenced assets:', unref)

    print(f"{'OK' if ok else 'FAILED'}: {len(items)} items | pdf {sum(1 for i in items if i['pdf'])} | html {sum(1 for i in items if i['html'])} | recent {sum(1 for i in items if i.get('window') == win.get('recent_label_ar'))}")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
