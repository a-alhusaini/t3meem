#!/usr/bin/env python3
"""Validate the t3meem archive after rebuild / jekyll build.

Usage: python3 verify.py [--repo PATH]

Checks:
  * all JSON files under _data/ and assets/data/ parse;
  * every item is inside the window with valid ISO dates, unique ids, kebab-case id,
    required fields and at least one existing local original;
  * built _site/index.html (if present) renders the same number of cards and all local links resolve;
  * assets/data/circulars.json matches _data/circulars.json;
  * overrides.json only references known item ids;
  * reports unreferenced files in assets/;
  * authorities.json: unique ids; every manual authority has a fresh dated sweep OR a fresh
    healthy automated website inspection with no pending candidates; every auto/aggregator
    authority references ledger sources present in coverage.json;
  * inspection_state.json (if present): known authority ids and well-formed status/date fields.
"""
from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import inspection_fresh


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    a = ap.parse_args()
    repo = Path(a.repo)
    ok = True

    # 0) every JSON data file must parse
    for pattern in ('_data/*.json', 'assets/data/*.json'):
        for fp in sorted(glob.glob(str(repo / pattern))):
            try:
                json.load(open(fp, encoding='utf-8'))
            except Exception as e:
                ok = False
                print('FAIL invalid JSON:', os.path.relpath(fp, repo), e)

    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))

    ids = [i['id'] for i in items]
    if len(ids) != len(set(ids)):
        ok = False
        print('FAIL duplicate ids')
    out_of_window = [i['id'] for i in items if not i.get('greg') or not (win['since'] <= i['greg'] <= win['until'])]
    if out_of_window:
        ok = False
        print('FAIL out-of-window:', out_of_window)

    used = set()
    ID_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')

    def valid_date(s):
        if not isinstance(s, str) or not re.match(r'^\d{4}-\d{2}-\d{2}$', s):
            return False
        try:
            datetime.date.fromisoformat(s)
            return True
        except ValueError:
            return False

    for i in items:
        if not ID_RE.match(i.get('id') or ''):
            ok = False
            print('FAIL bad id (expected kebab-case):', i.get('id'))
        if not valid_date(i.get('greg')):
            ok = False
            print('FAIL bad greg date:', i.get('id'), i.get('greg'))
        if i.get('hijri') and not valid_date(i['hijri']):
            ok = False
            print('FAIL bad hijri date:', i.get('id'), i.get('hijri'))
        if not (i.get('title') or '').strip() or not (i.get('kind') or '').strip() or not (i.get('entity') or '').strip():
            ok = False
            print('FAIL missing title/kind/entity:', i.get('id'))
        if i.get('source') and not str(i['source']).startswith(('http://', 'https://')):
            ok = False
            print('FAIL source is not a URL:', i.get('id'), i['source'])
        if i.get('window') not in (win.get('recent_label_ar', 'آخر أسبوعين'), 'آخر 3 أشهر'):
            ok = False
            print('FAIL bad window label:', i.get('id'), i.get('window'))
    ovp = repo / '_data/overrides.json'
    if ovp.exists():
        unknown = [k for k in json.load(open(ovp, encoding='utf-8')) if k not in ids]
        if unknown:
            ok = False
            print('FAIL overrides.json references unknown ids:', unknown)
    for i in items:
        if not i.get('pdf') and not i.get('html') and not i.get('img'):
            ok = False
            print('FAIL no local original:', i['id'])
        for k in ('pdf', 'html', 'img'):
            p = i.get(k)
            if p:
                used.add(p.lstrip('/'))
                if not (repo / p.lstrip('/')).exists():
                    ok = False
                    print('FAIL missing file:', i['id'], p)

    pub = repo / 'assets/data/circulars.json'
    if not pub.exists() or json.load(open(pub, encoding='utf-8')) != items:
        ok = False
        print('FAIL assets/data/circulars.json out of sync (run rebuild.py)')

    site = repo / '_site/index.html'
    if site.exists():
        h = site.read_text(encoding='utf-8')
        cards = len(re.findall(r'<div class="item"', h))
        if cards != len(items):
            ok = False
            print(f'FAIL built page has {cards} cards, expected {len(items)}')
        cfg = (repo / '_config.yml').read_text(encoding='utf-8')
        m = re.search(r'^baseurl:\s*["\']?([^"\'\s#]*)', cfg, re.M)
        baseurl = (m.group(1).rstrip('/') if m else '')
        for link in set(re.findall(r'href="(' + re.escape(baseurl) + r'/assets/[^"]+)"', h)):
            if not (repo / '_site' / link[len(baseurl):].lstrip('/')).exists():
                ok = False
                print('FAIL broken built link:', link)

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
            ok = False
            print('FAIL duplicate authority ids')
        sw = json.load(open(repo / '_data/sweep_log.json', encoding='utf-8')) if (repo / '_data/sweep_log.json').exists() else {}
        swa = sw.get('authorities') or {}
        ins_doc = json.load(open(repo / '_data/inspection_state.json', encoding='utf-8')) if (repo / '_data/inspection_state.json').exists() else {}
        ins = ins_doc.get('authorities') or {}
        if ins:
            unknown_auth = sorted(set(ins) - set(aids))
            if unknown_auth:
                ok = False
                print('FAIL inspection_state references unknown authorities:', unknown_auth)
            for aid, entry in ins.items():
                if not isinstance(entry, dict):
                    ok = False
                    print('FAIL inspection_state entry is not an object:', aid)
                    continue
                if entry.get('status') not in ('ok', 'failed', 'skipped', None):
                    ok = False
                    print('FAIL inspection_state bad status:', aid, entry.get('status'))
                if entry.get('status') == 'ok':
                    if not valid_date(entry.get('date')) or not isinstance(entry.get('keys'), list):
                        ok = False
                        print('FAIL inspection_state ok entry missing date/keys:', aid)
        manual = [x for x in auths if x.get('method') == 'manual' and x.get('ledger') is not False]
        for x in manual:
            e = swa.get(x['id']) or {}
            manual_fresh = (e.get('checked') or '') >= win['collected']
            auto_fresh = inspection_fresh(ins.get(x['id']), win['collected'])
            if not manual_fresh and not auto_fresh:
                ok = False
                if e:
                    ins_e = ins.get(x['id']) or {}
                    print('FAIL stale manual authority sweep and no fresh automated inspection:',
                          x['id'], e.get('checked'), ins_e.get('status') or 'uninspected',
                          ins_e.get('error') or '')
                else:
                    print('FAIL manual authority without sweep_log entry or fresh automated inspection:', x['id'])
        # every auto authority should name ledger sources present in coverage.json
        cp = repo / '_data/coverage.json'
        if cp.exists():
            led = {s_['id'] for s_ in json.load(open(cp, encoding='utf-8')).get('sources', [])}
            for x in auths:
                if x.get('method') in ('auto', 'aggregator'):
                    miss = [c for c in x.get('coverage_sources', []) if c not in led]
                    if miss:
                        ok = False
                        print('FAIL authority references unknown ledger source:', x['id'], miss)
        fresh_manual = sum(1 for x in manual
                           if ((swa.get(x['id']) or {}).get('checked') or '') >= win['collected'])
        fresh_auto = sum(1 for x in manual if inspection_fresh(ins.get(x['id']), win['collected']))
        print(f"authorities: {len(auths)} total | {len(manual)} manual "
              f"(fresh sweep_log: {fresh_manual}, fresh automated: {fresh_auto}) | "
              f"{sum(1 for x in auths if x.get('method') in ('auto', 'aggregator'))} auto/aggregator")

    print(f"{'OK' if ok else 'FAILED'}: {len(items)} items | pdf {sum(1 for i in items if i['pdf'])} | "
          f"html {sum(1 for i in items if i['html'])} | img {sum(1 for i in items if i.get('img'))} | "
          f"recent {sum(1 for i in items if i.get('window') == win.get('recent_label_ar'))}")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
