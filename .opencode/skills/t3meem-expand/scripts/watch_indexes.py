#!/usr/bin/env python3
"""Baseline-diff watcher for circular indexes that have NO dates.

Covered: rufof.com agency circular indexes (SAMA, Insurance Authority, MOJ, Municipalities & Housing, HRSD).
The index is an alphabetical list of titles; we store a compact hashed baseline in `_data/watch_state.json`
and report any title that appears since the last accepted baseline.

Usage:
    python3 watch_indexes.py                     # report new items since baseline (exit 1 if any)
    python3 watch_indexes.py --update-baseline   # accept current lists as the new baseline
    python3 watch_indexes.py --json              # machine-readable JSON only (same exit code)

First run for a source just establishes the baseline (no alerts for the existing archive).
Workflow after handling reported items: run with --update-baseline, then rebuild/commit.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import html
import json
import re
import sys
import urllib.parse as up
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import compliance_block_reason, fetch, load_json, save_json

AGENCIES = [
    ('sama', 'البنك المركزي السعودي'),
    ('ia', 'هيئة التأمين'),
    ('moj', 'وزارة العدل'),
    ('momah', 'وزارة البلديات والإسكان'),
    ('hrsd', 'وزارة الموارد البشرية والتنمية الاجتماعية'),
]
BASE = 'https://rufof.com/' + up.quote('التعاميم') + '/' + up.quote('الجهات') + '/'
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])
NEW_ACTION = (
    'مرشح جديد في فهرس رفوف (فهرس بلا تواريخ) — افتح الصفحة، تحقق من التاريخ؛ '
    'إن كان داخل النافذة أضفه إلى manual_items.json، ثم شغّل watch_indexes.py --update-baseline'
)


def _clean_title(raw: str) -> str:
    title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', raw))).strip()
    return html.unescape(title)


def key_of(title: str) -> str:
    clean = re.sub(r'\s+', ' ', html.unescape(title)).strip()
    return hashlib.sha1(clean.encode('utf-8')).hexdigest()[:12]


def parse_agency(page_html: str, base_url: str) -> list[dict[str, str]] | None:
    """Extract the hashed title entries from one rufof agency index page."""
    m = re.search(r'<ul[^>]*id="idx-agency"[^>]*>([\s\S]*?)</ul>', page_html or '')
    if not m:
        return None
    items = []
    for lm in re.finditer(r'<li[^>]*>\s*<a href="([^"]+)"[^>]*>([\s\S]*?)</a>', m.group(1)):
        href, title = lm.group(1), _clean_title(lm.group(2))
        if not title:
            continue
        items.append(dict(
            key=key_of(title), title=title,
            url='https://rufof.com' + up.quote(href) if href.startswith('/') else href,
        ))
    return items


def collect_agency(ar_name: str) -> tuple[list[dict[str, str]] | None, str]:
    url = BASE + up.quote(ar_name)
    return parse_agency(fetch(url), url), url


def run(repo: str | Path, update: bool = False) -> tuple[list[dict], list[str]]:
    repo = Path(repo)
    if compliance_block_reason(BASE):
        return [], ['rufof.com automated access disabled by compliance policy (ToS §6); see _data/compliance_blocklist.json']
    state_path = repo / '_data/watch_state.json'
    state = load_json(state_path, {}) or {}
    today = datetime.date.today().isoformat()
    news: list[dict] = []
    notes: list[str] = []
    ruf = state.get('rufof') or {}
    for aid, ar_name in AGENCIES:
        items, url = collect_agency(ar_name)
        if items is None:
            notes.append(f'rufof/{aid}: تعذّر جلب الفهرس ({url}) — تحقق يدويًا')
            continue
        cur_keys = sorted({i['key'] for i in items})
        prev = (ruf.get(aid) or {}).get('keys')
        if prev is None:
            notes.append(f'rufof/{aid}: أُنشئ خط الأساس ({len(cur_keys)} تعميمًا) — لا تنبيهات للقديم')
            keys = cur_keys
        elif update:
            added = len(set(cur_keys) - set(prev))
            notes.append(f'rufof/{aid}: حُدّث خط الأساس (+{added} مقبولًا، الإجمالي {len(cur_keys)})')
            keys = cur_keys
        else:
            keys = prev
            new = set(cur_keys) - set(prev)
            if len(new) > 200:  # safety: index shape changed -> reset instead of flooding
                notes.append(f'rufof/{aid}: قفزة كبيرة في العناصر ({len(new)}) — أُعيد ضبط خط الأساس')
                keys = cur_keys
            else:
                for i in items:
                    if i['key'] in new:
                        news.append(dict(source=f'rufof:{aid}', date='', title=i['title'],
                                         url=i['url'], action=NEW_ACTION))
        ruf[aid] = {'keys': keys, 'count': len(items), 'checked': today, 'url': url}
    state['rufof'] = ruf
    save_json(state_path, state)
    return news, notes


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--update-baseline', action='store_true')
    ap.add_argument('--json', action='store_true', help='print machine-readable JSON only')
    a = ap.parse_args()
    news, notes = run(a.repo, update=a.update_baseline)
    if a.json:
        print(json.dumps(dict(news=news, notes=notes), ensure_ascii=False, indent=1))
        sys.exit(1 if news else 0)
    for n in notes:
        print('[NOTE]', n)
    for n in news:
        print(f"[NEW] {n['source']:10} {n['title'][:85]}")
        print('      url :', n['url'])
        print('      next:', n['action'])
    print(f"RESULT: {len(news)} new title(s) since baseline"
          + (' — run --update-baseline after handling' if news else ''))
    sys.exit(1 if news else 0)


if __name__ == '__main__':
    main()
