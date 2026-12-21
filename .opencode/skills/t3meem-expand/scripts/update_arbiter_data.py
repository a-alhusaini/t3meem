#!/usr/bin/env python3
"""Merge harvested arbiter items (kind=تعميم, in window) + originals.json into
_data/arbiter_items.json, preserving items already in the file.

Usage:
    python3 update_arbiter_data.py [--cache /tmp/t3meem-harvest] [--repo PATH]
"""
import json, os, argparse
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    a = ap.parse_args()
    cache, repo = Path(a.cache), Path(a.repo)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    rows = [json.loads(l) for l in open(cache / 'items.jsonl', encoding='utf-8')]
    orig = json.load(open(cache / 'originals.json', encoding='utf-8')) if (cache / 'originals.json').exists() else {}

    out_path = repo / '_data/arbiter_items.json'
    existing = {i['id']: i for i in json.load(open(out_path, encoding='utf-8'))} if out_path.exists() else {}

    # Company-specific shareholder notices (CMA «تعميم المساهمين», offer documents) are not
    # regulatory instruments that change how laws are implemented -> excluded from the archive.
    EXCLUDE_TITLE = ('تعميم المساهمين', 'تعميم مساهمي', 'مستند العرض الموجه لمساهمي')

    def excluded(title):
        return any(x in (title or '') for x in EXCLUDE_TITLE)

    added = 0
    for r in rows:
        if r.get('kind') != 'تعميم' or not r.get('greg') or excluded(r.get('title')):
            continue
        if not (win['since'] <= r['greg'] <= win['until']):
            continue
        slug = r['slug']; o = orig.get(slug, {})
        html = o.get('html') or f'/assets/html/{slug}.html'
        note = existing.get(slug, {}).get('note')
        if not note and 'moj-monthly-report' in slug:
            note = 'ورد نصّه ورقمه وتاريخه في التقرير الشهري رقم (91) لوزارة العدل (PDF مرفق).'
        rec = dict(
            id=slug, kind='تعميم', entity=r['entity'], issuer=r.get('issuer'), num=r.get('num'),
            title=r['title'], hijri=r.get('hijri'), greg=r['greg'],
            pdf=o.get('local') if o.get('local') and (repo / o['local'].lstrip('/')).exists() else None,
            html=html if (repo / html.lstrip('/')).exists() else None,
            source=o.get('source') or f'https://law.arbiter.sa/circular/{slug}',
            note=note,
        )
        if slug not in existing:
            added += 1
        existing[slug] = rec

    # drop entries that fell out of the window or are company shareholder notices
    existing = {k: v for k, v in existing.items()
                if win['since'] <= v['greg'] <= win['until'] and not excluded(v.get('title'))}
    with open(out_path, 'w', encoding='utf-8') as fh:
        json.dump(list(existing.values()), fh, ensure_ascii=False, indent=1)
    print(f'_data/arbiter_items.json: {len(existing)} items ({added} added)')


if __name__ == '__main__':
    main()
