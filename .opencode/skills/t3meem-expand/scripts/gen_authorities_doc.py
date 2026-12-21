#!/usr/bin/env python3
"""Generate docs/AUTHORITIES.md — the human-readable directory of monitored bodies.

Usage: python3 gen_authorities_doc.py [--repo PATH]
Reads _data/authorities.json + _data/sweep_log.json and writes the markdown file.
"""
import argparse, datetime, json, os
from pathlib import Path

AR_METHOD = {'auto': 'آلي', 'aggregator': 'مجمّع', 'manual': 'يدوي'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    a = ap.parse_args()
    repo = Path(a.repo)
    auths = json.load(open(repo / '_data/authorities.json', encoding='utf-8'))
    sw = json.load(open(repo / '_data/sweep_log.json', encoding='utf-8')) if (repo / '_data/sweep_log.json').exists() else {}
    swa = sw.get('authorities') or {}
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    auto = [x for x in auths if x.get('method') != 'manual']
    manual = [x for x in auths if x.get('method') == 'manual']

    L = ['# دليل الجهات المرصودة — t3meem', '',
         f'مُولَّد آليًا بواسطة `gen_authorities_doc.py` في {datetime.date.today().isoformat()} — لا تُحرّره يدويًا.',
         '', f'- إجمالي الجهات في السجل: **{len(auths)}** (آلية/مجمّعة: {len(auto)} · يدوية: {len(manual)})',
         '- المصادر الآلية تُفحص في `coverage_audit.py`/`monitor.py` تلقائيًا؛ اليدوية تتطلب سجل فحص بتاريخه في `_data/sweep_log.json → authorities.<id>` وإلا فهي فراغ.',
         '- صفحة الموقع تعرض نفس القائمة داخل قسم «الجهات المرصودة» في التذييل.', '',
         '## جهات الفحص الآلي والمجمّعات', '',
         '| الجهة | الطريقة | صفحة التعاميم | مصادر التغطية | ملاحظات |', '|---|---|---|---|---|']
    for x in auto:
        srcs = '، '.join(x.get('coverage_sources', [])) or '—'
        L.append(f"| {x['name']} (`{x['id']}`) | {AR_METHOD.get(x.get('method'), x.get('method'))} | {x.get('listing', '')} | {srcs} | {x.get('notes', '')} |")
    L += ['', '## الجهات ذات الفحص اليدوي', '',
          '| الجهة | صفحة التعاميم | آخر فحص | وجد داخل النافذة | ملاحظات الفحص |', '|---|---|---|---|---|']
    for x in sorted(manual, key=lambda z: z['id']):
        e = swa.get(x['id']) or {}
        found = '، '.join(e.get('found', [])) or '—'
        L.append(f"| {x['name']} (`{x['id']}`) | {x.get('listing', '')} | {e.get('checked', '—')} | {found} | {(e.get('notes') or x.get('notes') or '—')[:180]} |")
    L += ['', '## إحصاءات الأرشيف حسب الجهة', '', '| الجهة | عدد السندات |', '|---|---:|']
    from collections import Counter
    for name, n in Counter(i['entity'] for i in items).most_common():
        L.append(f'| {name} | {n} |')
    out = repo / 'docs/AUTHORITIES.md'
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    print(f'wrote {out} ({len(auths)} bodies: {len(auto)} auto/aggregator, {len(manual)} manual)')


if __name__ == '__main__':
    main()
