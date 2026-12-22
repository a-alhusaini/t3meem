#!/usr/bin/env python3
"""Rebuild t3meem site data from _data/arbiter_items.json + _data/manual_items.json.

Usage:
    python3 rebuild.py [--repo PATH]

Writes (atomically):
    _data/circulars.json         merged, filtered, sorted list (source of truth for the page)
    _data/groups.json            items grouped by Gregorian month
    _data/meta.json              window label, count, collected date, authority counts
    assets/data/circulars.json   public JSON export for reuse
"""
from __future__ import annotations

import argparse
import datetime
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_json, save_json

MONTH_NAMES = {'01': 'يناير', '02': 'فبراير', '03': 'مارس', '04': 'أبريل', '05': 'مايو', '06': 'يونيو',
               '07': 'يوليو', '08': 'أغسطس', '09': 'سبتمبر', '10': 'أكتوبر', '11': 'نوفمبر', '12': 'ديسمبر'}
DEFAULTS = dict(
    id=None, kind='تعميم', entity=None, issuer=None, num=None, hijri=None,
    title=None, greg=None, pdf=None, html=None, img=None, source=None, note=None,
)
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


def _valid_iso(s: str | None) -> bool:
    if not isinstance(s, str):
        return False
    try:
        datetime.date.fromisoformat(s)
        return len(s) == 10
    except ValueError:
        return False


def clean_item(item: dict, repo: Path) -> dict:
    out = dict(DEFAULTS)
    out.update({k: v for k, v in item.items() if v is not None or k in item})
    # keep only files that actually exist
    for key in ('pdf', 'html', 'img'):
        p = out.get(key)
        if p:
            if not p.startswith('/'):
                p = '/' + p
                out[key] = p
            if not (repo / p.lstrip('/')).exists():
                print(f'WARN missing local file for {out.get("id")}: {p}')
                out[key] = None
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    a = ap.parse_args()
    repo = Path(a.repo)
    win = load_json(repo / '_data/window.json', {})
    for key in ('since', 'until', 'recent_start', 'collected'):
        if not _valid_iso(win.get(key)):
            sys.exit(f'rebuild: invalid or missing window.{key}: {win.get(key)!r}')
    if win['since'] > win['until']:
        sys.exit('rebuild: window.since is after window.until')

    rows = []
    for fname in ('arbiter_items.json', 'manual_items.json'):
        data = load_json(repo / '_data' / fname, []) or []
        if not isinstance(data, list):
            sys.exit(f'rebuild: _data/{fname} must be a JSON list')
        rows.extend(data)
    # corrections verified against the original PDFs (survive harvest re-syncs)
    overrides = load_json(repo / '_data/overrides.json', {}) or {}
    cleaned_rows = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        merged = dict(r)
        if r.get('id') in overrides and isinstance(overrides[r['id']], dict):
            merged.update(overrides[r['id']])
        cleaned_rows.append(merged)

    seen, out = set(), []
    for row in cleaned_rows:
        it = clean_item(row, repo)
        if not it.get('id') or not it.get('greg'):
            continue
        if not _valid_iso(it['greg']):
            print(f"WARN invalid greg skipped: {it.get('id')} {it.get('greg')!r}")
            continue
        if it['id'] in seen:
            print('dup skipped:', it['id'])
            continue
        if not (win['since'] <= it['greg'] <= win['until']):
            continue
        seen.add(it['id'])
        recent_label = win.get('recent_label_ar', 'آخر أسبوعين')
        it['window'] = recent_label if it['greg'] >= win['recent_start'] else win.get('other_label_ar', 'آخر 3 أشهر')
        out.append(it)

    out.sort(key=lambda x: (x['greg'], x['id']), reverse=True)
    groups: dict[str, list[dict]] = {}
    for it in out:
        groups.setdefault(it['greg'][:7], []).append(it)
    group_list = [
        dict(key=m, name=f"{MONTH_NAMES.get(m[5:], m[5:])} {m[:4]}", items=v)
        for m, v in sorted(groups.items(), reverse=True)
    ]

    save_json(repo / '_data/circulars.json', out)
    save_json(repo / '_data/groups.json', group_list)
    auths = load_json(repo / '_data/authorities.json', []) or []
    save_json(repo / '_data/meta.json', dict(
        window_ar=win.get('label_ar', ''),
        count=len(out),
        collected=win['collected'],
        authorities_total=len(auths),
        authorities_manual=sum(1 for x in auths if x.get('method') == 'manual'),
    ))
    (repo / 'assets/data').mkdir(parents=True, exist_ok=True)
    save_json(repo / 'assets/data/circulars.json', out)

    recent_label = win.get('recent_label_ar', 'آخر أسبوعين')
    print(f'items: {len(out)} | recent: {sum(1 for i in out if i["window"] == recent_label)}')
    print('by entity:', dict(Counter(i['entity'] for i in out)))


if __name__ == '__main__':
    main()
