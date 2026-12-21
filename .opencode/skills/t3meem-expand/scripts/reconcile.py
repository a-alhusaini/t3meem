#!/usr/bin/env python3
"""Whole-project reconciliation check (beyond a single cycle).

Usage: python3 reconcile.py [--repo PATH]
Checks:
  * every script file in scripts/ is mentioned in SKILL.md or site-and-data.md
  * every `scripts/<name>.py` mentioned in SKILL.md / docs exists
  * docs linked from docs/README.md exist
  * README meta counts (items, authorities) match _data/meta.json & _data/authorities.json
  * README mentions every doc in docs/
Prints PASS/FAIL lines; exit 1 on failures.
"""
import argparse, json, os, re, sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    a = ap.parse_args()
    repo = Path(a.repo)
    S = repo / '.opencode/skills/t3meem-expand'
    ok = True
    skill = (S / 'SKILL.md').read_text(encoding='utf-8') if (S / 'SKILL.md').exists() else ''
    ref = (S / 'references/site-and-data.md').read_text(encoding='utf-8') if (S / 'references/site-and-data.md').exists() else ''
    readme = (repo / 'README.md').read_text(encoding='utf-8')
    docs = sorted(p.name for p in (repo / 'docs').glob('*.md'))
    scripts = sorted(p.name for p in (S / 'scripts').glob('*.py'))

    for sc in scripts:
        if sc == '__init__.py':
            continue
        if sc not in skill and sc not in ref:
            ok = False; print(f'FAIL script not documented: {sc}')
    for name in sorted(set(re.findall(r'scripts/([a-z_0-9]+\.py)', skill + ref + readme))):
        if not (S / 'scripts' / name).exists() and not list((repo / '.opencode/skills').glob(f'*/scripts/{name}')):
            ok = False; print(f'FAIL documented script missing on disk: {name}')
    for m in re.findall(r'\]\(([A-Za-z0-9_.-]+\.md)\)', (repo / 'docs/README.md').read_text(encoding='utf-8')):
        if not (repo / 'docs' / m).exists():
            ok = False; print(f'FAIL docs/README link broken: {m}')
    for d in docs:
        if d not in readme and d not in ('INBOX.md', 'COVERAGE.md', 'README.md'):
            print(f'WARN doc not mentioned in README: docs/{d}')
    meta = json.load(open(repo / '_data/meta.json', encoding='utf-8')) if (repo / '_data/meta.json').exists() else {}
    auths = json.load(open(repo / '_data/authorities.json', encoding='utf-8')) if (repo / '_data/authorities.json').exists() else []
    if meta:
        if f"**{meta.get('count')} سندًا**" not in readme:
            ok = False; print(f"FAIL README item count does not match meta.count={meta.get('count')}")
        if meta.get('authorities_total') and f"({meta['authorities_total']} جهة" not in readme and f"{meta['authorities_total']} جهة" not in readme:
            print(f"WARN README may not mention authority count {meta['authorities_total']}")
    if auths and meta.get('authorities_total') != len(auths):
        ok = False; print('FAIL meta.authorities_total != len(authorities.json)')
    print(f"reconcile: scripts={len(scripts)} docs={len(docs)} authorities={len(auths)} items={meta.get('count')} -> {'OK' if ok else 'FIX NEEDED'}")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
