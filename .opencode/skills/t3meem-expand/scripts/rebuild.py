#!/usr/bin/env python3
"""Rebuild t3meem site data from _data/arbiter_items.json + _data/manual_items.json.

Usage:
    python3 rebuild.py [--repo PATH]

Writes:
    _data/circulars.json     merged, filtered, sorted list (source of truth for the page)
    _data/groups.json        items grouped by Gregorian month
    _data/meta.json          window label, count, collected date
    assets/data/circulars.json   public JSON export for reuse
"""
import json, os, sys, argparse
from collections import Counter

AR_MONTH = {'01': 'يناير', '02': 'فبراير', '03': 'مارس', '04': 'أبريل', '05': 'مايو', '06': 'يونيو',
            '07': 'يوليو', '08': 'أغسطس', '09': 'سبتمبر', '10': 'أكتوبر', '11': 'نوفمبر', '12': 'ديسمبر'}

DEFAULTS = dict(
    id=None, kind='تعميم', entity=None, issuer=None, num=None, hijri=None,
    title=None, greg=None, pdf=None, html=None, img=None, source=None, note=None,
)


def norm(it, repo):
    out = dict(DEFAULTS)
    out.update({k: v for k, v in it.items() if v is not None or k in it})
    # keep only files that actually exist
    for k in ('pdf', 'html', 'img'):
        p = out.get(k)
        if p:
            if not os.path.exists(os.path.join(repo, p.lstrip('/'))):
                print(f'WARN missing local file for {out.get("id")}: {p}')
                out[k] = None
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    a = ap.parse_args()
    repo = a.repo
    win = json.load(open(f'{repo}/_data/window.json', encoding='utf-8'))
    rows = []
    for fname in ('arbiter_items.json', 'manual_items.json'):
        p = f'{repo}/_data/{fname}'
        if os.path.exists(p):
            rows.extend(json.load(open(p, encoding='utf-8')))
    # corrections verified against the original PDFs (survive harvest re-syncs)
    ovp = f'{repo}/_data/overrides.json'
    if os.path.exists(ovp):
        ov = json.load(open(ovp, encoding='utf-8'))
        for r in rows:
            if r.get('id') in ov:
                r.update(ov[r['id']])

    seen, out = set(), []
    for r in rows:
        it = norm(r, repo)
        if not it.get('id') or not it.get('greg'):
            continue
        if it['id'] in seen:
            print('dup skipped:', it['id']); continue
        if not (win['since'] <= it['greg'] <= win['until']):
            continue
        seen.add(it['id'])
        it['window'] = win.get('recent_label_ar', 'آخر أسبوعين') if it['greg'] >= win['recent_start'] else 'آخر 3 أشهر'
        out.append(it)

    out.sort(key=lambda x: (x['greg'], x['id']), reverse=True)

    groups = {}
    for it in out:
        groups.setdefault(it['greg'][:7], []).append(it)
    gl = [dict(key=m, name=f"{AR_MONTH[m[5:]]} {m[:4]}", items=v) for m, v in sorted(groups.items(), reverse=True)]

    def dump(obj, rel):
        with open(f'{repo}/{rel}', 'w', encoding='utf-8') as fh:
            json.dump(obj, fh, ensure_ascii=False, indent=1)

    dump(out, '_data/circulars.json')
    dump(gl, '_data/groups.json')
    auths = json.load(open(f'{repo}/_data/authorities.json', encoding='utf-8')) if os.path.exists(f'{repo}/_data/authorities.json') else []
    dump(dict(window_ar=win['label_ar'], count=len(out), collected=win['collected'],
              authorities_total=len(auths),
              authorities_manual=sum(1 for x in auths if x.get('method') == 'manual')),
         '_data/meta.json')
    os.makedirs(f'{repo}/assets/data', exist_ok=True)
    dump(out, 'assets/data/circulars.json')

    print(f'items: {len(out)} | recent: {sum(1 for i in out if i["window"] == win.get("recent_label_ar", "آخر أسبوعين"))}')
    print('by entity:', dict(Counter(i['entity'] for i in out)))


if __name__ == '__main__':
    main()
