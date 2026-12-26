#!/usr/bin/env python3
"""Rebuild t3meem site data from _data/arbiter_items.json + _data/manual_items.json.

Usage:
    python3 rebuild.py [--repo PATH] [--json]

Source files (edit these, never the generated outputs):
    _data/window.json         window [since, until] and recent_start
    _data/arbiter_items.json  harvested arbiter items (managed by scripts)
    _data/manual_items.json   hand-added items and corrections
    _data/overrides.json      per-id corrections applied last (survive harvest re-syncs)

Writes (atomically):
    _data/circulars.json         merged, filtered, sorted list (source of truth for the page)
    _data/groups.json            items grouped by Gregorian month
    _data/meta.json              window label, count, collected date, authority counts
    assets/data/circulars.json   public JSON export for reuse

With ``--json`` stdout contains only the machine-readable summary.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_json, save_json, valid_iso

MONTH_NAMES = {'01': 'يناير', '02': 'فبراير', '03': 'مارس', '04': 'أبريل', '05': 'مايو', '06': 'يونيو',
               '07': 'يوليو', '08': 'أغسطس', '09': 'سبتمبر', '10': 'أكتوبر', '11': 'نوفمبر', '12': 'ديسمبر'}
DEFAULTS = dict(
    id=None, kind='تعميم', entity=None, issuer=None, num=None, hijri=None,
    title=None, greg=None, pdf=None, html=None, img=None, source=None, note=None,
)
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


def clean_item(item: dict, repo: Path) -> dict:
    """Fill defaults and null out local file paths that do not exist on disk."""
    out = dict(DEFAULTS)
    out.update(item)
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


def load_window(repo: Path) -> dict:
    win = load_json(repo / '_data/window.json', {})
    for key in ('since', 'until', 'recent_start', 'collected'):
        if not valid_iso(win.get(key)):
            sys.exit(f'rebuild: invalid or missing window.{key}: {win.get(key)!r}')
    if win['since'] > win['until']:
        sys.exit('rebuild: window.since is after window.until')
    return win


def load_rows(repo: Path) -> list[dict]:
    rows = []
    for fname in ('arbiter_items.json', 'manual_items.json'):
        data = load_json(repo / '_data' / fname, []) or []
        if not isinstance(data, list):
            sys.exit(f'rebuild: _data/{fname} must be a JSON list')
        rows.extend(data)
    return rows


def apply_overrides(rows: list[dict], overrides: dict) -> list[dict]:
    """Apply per-id corrections verified against originals (last before cleaning)."""
    overrides = overrides or {}
    out = []
    for r in rows:
        merged = dict(r)
        if isinstance(r, dict) and isinstance(overrides.get(r.get('id')), dict):
            merged.update(overrides[r['id']])
        out.append(merged)
    return out


def build_items(rows: list[dict], win: dict, repo: Path) -> list[dict]:
    """Clean, dedupe, window-filter and sort items (newest first)."""
    recent_label = win.get('recent_label_ar', 'آخر أسبوعين')
    other_label = win.get('other_label_ar', 'آخر 3 أشهر')
    seen, out = set(), []
    for row in rows:
        if not isinstance(row, dict):
            continue
        it = clean_item(row, repo)
        if not it.get('id') or not it.get('greg'):
            continue
        if not valid_iso(it['greg']):
            print(f"WARN invalid greg skipped: {it.get('id')} {it.get('greg')!r}")
            continue
        if it['id'] in seen:
            print('dup skipped:', it['id'])
            continue
        if not (win['since'] <= it['greg'] <= win['until']):
            continue
        seen.add(it['id'])
        it['window'] = recent_label if it['greg'] >= win['recent_start'] else other_label
        out.append(it)
    out.sort(key=lambda x: (x['greg'], x['id']), reverse=True)
    return out


def group_by_month(items: list[dict]) -> list[dict]:
    groups: dict[str, list[dict]] = {}
    for it in items:
        groups.setdefault(it['greg'][:7], []).append(it)
    return [
        dict(key=m, name=f"{MONTH_NAMES.get(m[5:], m[5:])} {m[:4]}", items=v)
        for m, v in sorted(groups.items(), reverse=True)
    ]


def run(repo: Path) -> dict:
    """Rebuild all generated data files and return the summary."""
    win = load_window(repo)
    rows = apply_overrides(load_rows(repo), load_json(repo / '_data/overrides.json', {}) or {})
    items = build_items(rows, win, repo)
    groups = group_by_month(items)
    auths = load_json(repo / '_data/authorities.json', []) or []
    meta = dict(
        window_ar=win.get('label_ar', ''),
        count=len(items),
        collected=win['collected'],
        authorities_total=len(auths),
        authorities_manual=sum(1 for x in auths if x.get('method') == 'manual'),
    )
    save_json(repo / '_data/circulars.json', items)
    save_json(repo / '_data/groups.json', groups)
    save_json(repo / '_data/meta.json', meta)
    (repo / 'assets/data').mkdir(parents=True, exist_ok=True)
    save_json(repo / 'assets/data/circulars.json', items)
    recent_label = win.get('recent_label_ar', 'آخر أسبوعين')
    return dict(
        items=items, groups=groups, meta=meta,
        count=len(items),
        recent=sum(1 for i in items if i['window'] == recent_label),
        by_entity=dict(Counter(i['entity'] for i in items)),
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--json', action='store_true', help='print the summary as JSON only')
    a = ap.parse_args()
    res = run(Path(a.repo))
    if a.json:
        print(json.dumps({k: res[k] for k in ('count', 'recent', 'by_entity', 'meta')},
                         ensure_ascii=False, indent=1))
    else:
        print(f"items: {res['count']} | recent: {res['recent']}")
        print('by entity:', res['by_entity'])


if __name__ == '__main__':
    main()
