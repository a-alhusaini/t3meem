#!/usr/bin/env python3
"""Quick gap finder: audit the automated sources for in-window circulars not in the archive.

Usage:
    python3 audit_gaps.py [--repo PATH] [--cache /tmp/t3meem-harvest] [--no-network]

Prints ``[GAP]`` lines for candidates that need action and exits 1 if any exist, 0 when clean.
Sources checked automatically: arbiter.sa catalogue (from harvest cache), SAMA Rulebook,
SFDA circulars, CMA circular PDFs (latest 15), CMA PR + NEWS, Umm Al-Qura Fridays.

The full disposition ledger (including manual/automated authority website checks and
cross-regulator aggregators) is ``coverage_audit.py``; this script is the fast subset.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import SHAREHOLDER, fetch, find_archived, fridays, is_circularish, load_json, norm
import sources as src

REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


def covered_index(items):
    hay = ' || '.join(norm(' '.join(str(i.get(k) or '') for k in ('title', 'note', 'source', 'num'))) for i in items)
    nums = {str(i['num']) for i in items if i.get('num')}
    ids = {i['id'] for i in items}
    return hay, nums, ids


def is_covered_text(title, hay):
    t = norm(title)
    if not t:
        return True
    return t[:45] in hay or (len(t) > 30 and t[:30] in hay)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--no-network', action='store_true')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache)
    win = load_json(repo / '_data/window.json', {})
    since, until = win['since'], win['until']
    items = load_json(repo / '_data/circulars.json', [])
    sweeps = load_json(repo / '_data/sweep_log.json', {}) or {}
    checked_files = (sweeps.get('cma_pdf_dates') or {}).get('checked_files') or {}
    hay, nums, ids = covered_index(items)
    gaps, infos = [], []

    def archived_by_blob(title, *needles):
        for it in items:
            blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
            if any(n and n in blob for n in needles) or find_archived([it], title):
                return it['id']
        return None

    def gap(source, date, title, url, hint):
        gaps.append(dict(src=source, date=date, title=title, url=url, hint=hint))

    # 1) arbiter (harvest cache)
    ij = cache / 'items.jsonl'
    if ij.exists():
        for line in ij.open(encoding='utf-8'):
            if not line.strip():
                continue
            r = json.loads(line)
            title = r.get('title') or ''
            if any(x in title for x in SHAREHOLDER):
                continue  # company-specific shareholder notice — not a regulatory circular
            if (r.get('kind') == 'تعميم' and r.get('greg')
                    and since <= r['greg'] <= until and r['slug'] not in ids):
                gap('arbiter', r['greg'], title, f"https://law.arbiter.sa/circular/{r['slug']}",
                    f"run: sync_originals.py --slugs {r['slug']}  then  update_arbiter_data.py")
    else:
        infos.append('arbiter: no harvest cache (run harvest_arbiter.py first)')

    if not a.no_network:
        # 2) SAMA
        h = fetch(src.SAMA_URL)
        if not h:
            infos.append('SAMA: page fetch failed (check manually)')
        for it in src.parse_sama(h):
            if not (since <= it['iso'] <= until):
                continue
            if it['num'] in nums or f"node/{it['node']}" in hay or is_covered_text(it['title'], hay):
                continue
            gap('SAMA', it['iso'], f"{it['num']} — {it['title']}", it['url'],
                f"add manual item; PDF: https://rulebook.sama.gov.sa/sites/default/files/ar_net_file_store/SAMA_AR_{it['node']}_VER1.pdf")

        # 3) SFDA listing (skip import-ban decisions)
        h = fetch(src.SFDA_URL)
        if not h:
            infos.append('SFDA: page fetch failed (check manually)')
        for it in src.parse_sfda(h):
            if not (since <= it['date'] <= until):
                continue
            if any(x in it['title'] for x in ('حظر', 'قائمة الدول', 'المحظورة')):
                continue  # قرار/قائمة حظر — out of scope
            if f"/circulars/{it['nid']}" in hay or is_covered_text(it['title'], hay):
                continue
            gap('SFDA', it['date'], it['title'], it['url'],
                'confirm it is a تعميم/آلية (not قرار), download PDF with Referer header, add to manual_items.json')

        # 4) CMA circular PDFs (most recent 15 by numeric suffix)
        h = fetch(src.CMA_CIRC)
        if not h:
            infos.append('CMA circulars: page fetch failed (check manually)')
        for it in src.parse_cma_circulars(h)[:15]:
            tnums = [str(x) for x in re.findall(r'\b(26\d{5})\b', it['title'])]
            if (it['fname'] in checked_files
                    or find_archived(items, it['title'], extra_nums=tnums)
                    or any(x in nums or x in hay for x in tnums)
                    or is_covered_text(it['title'], hay)
                    or it['fname'].lower() in hay):
                continue
            gap('CMA-circular', '', it['title'] or it['fname'], it['url'],
                'open the PDF, read the date on page 1; if within window, save as assets/pdf/cma-<num>.pdf and add to manual_items.json')

        # 5) CMA PR + NEWS pages (circulars announced via press releases)
        for label, fetcher, parser, path_re in (
            ('CMA-PR', src.CMA_PR, src.parse_cma_pr, '/MediaCenter/PR/Pages/'),
            ('CMA-NEWS', src.CMA_NEWS, src.parse_cma_news, '/MediaCenter/NEWS/Pages/'),
        ):
            h = fetch(fetcher)
            if not h:
                continue
            for it in parser(h):
                if not (since <= it['iso'] <= until):
                    continue
                if not is_circularish(it['title'], label.split('-')[1]):
                    continue
                if archived_by_blob(it['title'], it.get('url'), it.get('path')) or is_covered_text(it['title'], hay):
                    continue
                gap(label, it['iso'], it['title'], it.get('url', ''),
                    'save HTML snapshot to assets/html/, add manual item with source=this URL')

    # 6) Umm Al-Qura Fridays
    dates_with_items = {i['greg'] for i in items}
    reg = repo / '_data/uqn_issues.json'
    reviewed = set()
    if reg.exists():
        reviewed = {x['date'] for x in load_json(reg, [])}
    for fd in fridays(since, until):
        pdf = repo / 'assets/pdf' / f'uqn-issue-{fd}.pdf'
        if pdf.exists() or fd in dates_with_items or fd in reviewed:
            continue
        gap('UmmAlQura', fd, f'عدد أم القرى ليوم الجمعة {fd} لم يُعالَج بعد',
            f'https://portal.uqn.gov.sa/digital?date={fd}',
            'extract pdf-download id, save assets/pdf/uqn-issue-<date>.pdf, render pages to PNG and read them (see SKILL.md step 3)')

    print(f"=== t3meem audit | window {since} .. {until} | archived {len(items)} ===")
    for g in sorted(gaps, key=lambda x: (x['date'], x['src'])):
        print(f"[GAP] {g['src']:13} {g['date'] or '????-??-??'}  {g['title'][:95]}")
        print(f"      url : {g['url']}")
        print(f"      next: {g['hint']}")
    for i in infos:
        print('[INFO]', i)
    print(f"RESULT: {len(gaps)} gap(s)")
    if gaps:
        print('ACTION: add each GAP to _data/manual_items.json (or run the suggested command), then:')
        print('        python3 .opencode/skills/t3meem-expand/scripts/rebuild.py && jekyll build -d _site && python3 .opencode/skills/t3meem-expand/scripts/verify.py')
        sys.exit(1)
    print('CLEAN: every auto-checked source has no in-window candidates left to add.')


if __name__ == '__main__':
    main()
