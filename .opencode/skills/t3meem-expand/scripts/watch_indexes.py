#!/usr/bin/env python3
"""Baseline-diff watcher for circular indexes that have NO dates.

Covered: rufof.com agency circular indexes (SAMA, Insurance Authority, MOJ, Municipalities & Housing, HRSD).
The index is an alphabetical list of titles; we store a compact hashed baseline in `_data/watch_state.json`
and report any title that appears since the last accepted baseline.

Usage:
    python3 watch_indexes.py                 # report new items since baseline (exit 1 if any)
    python3 watch_indexes.py --update-baseline   # accept current lists as the new baseline
    python3 watch_indexes.py --json

First run for a source just establishes the baseline (no alerts for the existing archive).
Workflow after handling reported items: run with --update-baseline, then rebuild/commit.
"""
import argparse, hashlib, html, json, os, re, subprocess, sys, datetime
import urllib.parse as up
from pathlib import Path

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
AGENCIES = [
    ('sama', 'البنك المركزي السعودي'),
    ('ia', 'هيئة التأمين'),
    ('moj', 'وزارة العدل'),
    ('momah', 'وزارة البلديات والإسكان'),
    ('hrsd', 'وزارة الموارد البشرية والتنمية الاجتماعية'),
]
BASE = 'https://rufof.com/' + up.quote('التعاميم') + '/' + up.quote('الجهات') + '/'


def fetch(url):
    try:
        r = subprocess.run(['curl', '-sS', '-L', '--max-time', '35', '-A', UA, url],
                           capture_output=True, text=True, timeout=45)
        return r.stdout or ''
    except Exception as e:
        print(f'[WARN] fetch failed {url}: {e}')
        return ''


def key_of(title):
    return hashlib.sha1(re.sub(r'\s+', ' ', html.unescape(title)).strip().encode('utf-8')).hexdigest()[:12]


def collect_agency(ar_name):
    url = BASE + up.quote(ar_name)
    h = fetch(url)
    items = []
    m = re.search(r'<ul[^>]*id="idx-agency"[^>]*>([\s\S]*?)</ul>', h)
    if not m:
        return None, url
    for lm in re.finditer(r'<li[^>]*>\s*<a href="([^"]+)"[^>]*>([\s\S]*?)</a>', m.group(1)):
        href, title = lm.group(1), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', lm.group(2)))).strip()
        title = html.unescape(title)
        if not title:
            continue
        items.append(dict(key=key_of(title), title=title,
                          url='https://rufof.com' + up.quote(href) if href.startswith('/') else href))
    return items, url


def run(repo, update=False):
    repo = Path(repo)
    statep = repo / '_data/watch_state.json'
    state = json.load(open(statep, encoding='utf-8')) if statep.exists() else {}
    today = datetime.date.today().isoformat()
    news, notes = [], []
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
                        news.append(dict(source=f'rufof:{aid}', date='', title=i['title'], url=i['url'],
                                         action='مرشح جديد في فهرس رفوف (فهرس بلا تواريخ) — افتح الصفحة، تحقق من التاريخ؛ إن كان داخل النافذة أضفه إلى manual_items.json، ثم شغّل watch_indexes.py --update-baseline'))
        ruf[aid] = {'keys': keys, 'count': len(items), 'checked': today, 'url': url}
    state['rufof'] = ruf
    with open(statep, 'w', encoding='utf-8') as fh:
        json.dump(state, fh, ensure_ascii=False, indent=1)
    return news, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--update-baseline', action='store_true')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    news, notes = run(a.repo, update=a.update_baseline)
    if a.json:
        print(json.dumps(dict(news=news, notes=notes), ensure_ascii=False, indent=1)); sys.exit(1 if news else 0)
    for n in notes:
        print('[NOTE]', n)
    for n in news:
        print(f"[NEW] {n['source']:10} {n['title'][:85]}")
        print('      url :', n['url'])
        print('      next:', n['action'])
    print(f"RESULT: {len(news)} new title(s) since baseline" + (' — run --update-baseline after handling' if news else ''))
    sys.exit(1 if news else 0)


if __name__ == '__main__':
    main()
