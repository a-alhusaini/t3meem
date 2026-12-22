#!/usr/bin/env python3
"""Generate docs/AUTHORITIES.md — the human-readable directory of monitored bodies.

Usage: python3 gen_authorities_doc.py [--repo PATH]
Reads _data/authorities.json + _data/sweep_log.json + _data/inspection_state.json
and _data/circulars.json and writes the markdown file.
"""
from __future__ import annotations

import argparse
import datetime
import json
from collections import Counter
from pathlib import Path

from common import inspection_fresh, load_json

AR_METHOD = {'auto': 'آلي', 'aggregator': 'مجمّع', 'manual': 'يدوي'}
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    a = ap.parse_args()
    repo = Path(a.repo)
    auths = load_json(repo / '_data/authorities.json', []) or []
    sw = load_json(repo / '_data/sweep_log.json', {}) or {}
    swa = sw.get('authorities') or {}
    ins_doc = load_json(repo / '_data/inspection_state.json', {}) or {}
    ins = ins_doc.get('authorities') or {}
    items = load_json(repo / '_data/circulars.json', []) or []
    win = load_json(repo / '_data/window.json', {}) or {}
    collected = win.get('collected', '')
    auto = [x for x in auths if x.get('method') != 'manual']
    manual = [x for x in auths if x.get('method') == 'manual']
    auto_fresh = sum(1 for x in manual if inspection_fresh(ins.get(x['id']), collected))
    auto_failed = sum(1 for x in manual if (ins.get(x['id']) or {}).get('status') == 'failed')

    L = ['# دليل الجهات المرصودة — t3meem', '',
         f'مُولَّد آليًا بواسطة `gen_authorities_doc.py` في {datetime.date.today().isoformat()} — لا تُحرّره يدويًا.',
         '', f'- إجمالي الجهات في السجل: **{len(auths)}** (آلية/مجمّعة: {len(auto)} · يدوية: {len(manual)})',
         f'- الفحص الآلي للمواقع (`inspect_websites.py`): **{auto_fresh}** جهة يدوية بحالة نظيفة حديثة'
         + (f' · **{auto_failed}** جهة فشل فحصها الآلي وتحتاج فحصًا يدويًا مؤرّخًا' if auto_failed else '')
         + ' — التفاصيل في `docs/WEBSITE_INSPECTIONS.md` وحالة خط الأساس في `_data/inspection_state.json`.',
         '- المصادر الآلية تُفحص في `coverage_audit.py`/`monitor.py` تلقائيًا؛ الجهات اليدوية تُعدّ مغطّاة بفحص يدوي مؤرّخ في '
         '`_data/sweep_log.json → authorities.<id>` أو بفحص آلي ناجح حديث بلا مرشحين جدد (وإلا فهي فراغ).',
         '- صفحة الموقع تعرض نفس القائمة داخل قسم «الجهات المرصودة» في التذييل.', '',
         '## جهات الفحص الآلي والمجمّعات', '',
         '| الجهة | الطريقة | صفحة التعاميم | مصادر التغطية | ملاحظات |', '|---|---|---|---|---|']
    for x in auto:
        srcs = '، '.join(x.get('coverage_sources', [])) or '—'
        L.append(f"| {x['name']} (`{x['id']}`) | {AR_METHOD.get(x.get('method'), x.get('method'))} | "
                 f"{x.get('listing', '')} | {srcs} | {x.get('notes', '')} |")
    L += ['', '## الجهات ذات الفحص اليدوي / الآلي للموقع', '',
          '| الجهة | صفحة التعاميم | آخر فحص يدوي | آخر فحص آلي | حالة الفحص الآلي | وجد داخل النافذة | ملاحظات |',
          '|---|---|---|---|---|---|---|']
    status_ar = {'ok': '✅ ناجح', 'failed': '⛔ فاشل', 'skipped': '— بلا رابط'}
    for x in sorted(manual, key=lambda z: z['id']):
        e = swa.get(x['id']) or {}
        i = ins.get(x['id']) or {}
        found = '، '.join(e.get('found', [])) or '—'
        auto_status = status_ar.get(i.get('status'), '—')
        if i.get('status') == 'failed' and i.get('error'):
            auto_status += f" ({i['error']})"
        note = (e.get('notes') or x.get('notes') or '—')[:180]
        L.append(f"| {x['name']} (`{x['id']}`) | {x.get('listing', '')} | {e.get('checked', '—')} | "
                 f"{i.get('date', '—')} | {auto_status} | {found} | {note} |")
    L += ['', '## إحصاءات الأرشيف حسب الجهة', '', '| الجهة | عدد السندات |', '|---|---:|']
    for name, n in Counter(i['entity'] for i in items).most_common():
        L.append(f'| {name} | {n} |')
    out = repo / 'docs/AUTHORITIES.md'
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    print(f'wrote {out} ({len(auths)} bodies: {len(auto)} auto/aggregator, {len(manual)} manual)')


if __name__ == '__main__':
    main()
