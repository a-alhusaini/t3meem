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
  * authorities.json: unique ids, every manual authority has a fresh sweep_log.authorities entry,
    every auto/aggregator authority references ledger sources present in coverage.json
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
    ID_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
    for i in items:
        if not ID_RE.match(i.get('id') or ''):
            ok = False; print('FAIL bad id (expected kebab-case):', i.get('id'))
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', i.get('greg') or ''):
            ok = False; print('FAIL bad greg date:', i.get('id'), i.get('greg'))
        if i.get('hijri') and not re.match(r'^\d{4}-\d{2}-\d{2}$', i['hijri']):
            ok = False; print('FAIL bad hijri date:', i.get('id'), i.get('hijri'))
        if not (i.get('title') or '').strip() or not (i.get('kind') or '').strip() or not (i.get('entity') or '').strip():
            ok = False; print('FAIL missing title/kind/entity:', i.get('id'))
        if i.get('source') and not str(i['source']).startswith(('http://', 'https://')):
            ok = False; print('FAIL source is not a URL:', i.get('id'), i['source'])
    ovp = repo / '_data/overrides.json'
    if ovp.exists():
        unknown = [k for k in json.load(open(ovp, encoding='utf-8')) if k not in ids]
        if unknown:
            ok = False; print('FAIL overrides.json references unknown ids:', unknown)
    for i in items:
        if not i.get('pdf') and not i.get('html') and not i.get('img'):
            ok = False; print('FAIL no local original:', i['id'])
        for k in ('pdf', 'html', 'img'):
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

    # authority registry consistency
    ap_ = repo / '_data/authorities.json'
    if ap_.exists():
        auths = json.load(open(ap_, encoding='utf-8'))
        aids = [x['id'] for x in auths]
        if len(aids) != len(set(aids)):
            ok = False; print('FAIL duplicate authority ids')
        sw = json.load(open(repo / '_data/sweep_log.json', encoding='utf-8')) if (repo / '_data/sweep_log.json').exists() else {}
        swa = sw.get('authorities') or {}
        manual = [x for x in auths if x.get('method') == 'manual' and x.get('ledger') is not False]
        missing_sw = [x['id'] for x in manual if x['id'] not in swa]
        if missing_sw:
            ok = False; print('FAIL manual authorities without sweep_log.authorities entry:', missing_sw)
        for x in manual:
            e = swa.get(x['id'])
            if e and e.get('checked', '') < win['collected']:
                ok = False; print('FAIL stale manual authority sweep:', x['id'], e.get('checked'))
        # every auto authority should name ledger sources present in coverage.json
        cp = repo / '_data/coverage.json'
        if cp.exists():
            led = {s_['id'] for s_ in json.load(open(cp, encoding='utf-8')).get('sources', [])}
            for x in auths:
                if x.get('method') in ('auto', 'aggregator'):
                    miss = [c for c in x.get('coverage_sources', []) if c not in led]
                    if miss:
                        ok = False; print('FAIL authority references unknown ledger source:', x['id'], miss)
        print(f"authorities: {len(auths)} total | {len(manual)} manual swept | {sum(1 for x in auths if x.get('method') in ('auto','aggregator'))} auto/aggregator")

    print(f"{'OK' if ok else 'FAILED'}: {len(items)} items | pdf {sum(1 for i in items if i['pdf'])} | html {sum(1 for i in items if i['html'])} | img {sum(1 for i in items if i.get('img'))} | recent {sum(1 for i in items if i.get('window') == win.get('recent_label_ar'))}")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
