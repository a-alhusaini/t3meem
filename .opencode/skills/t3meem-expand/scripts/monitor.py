#!/usr/bin/env python3
"""Continuous watch: report circulars visible on canonical sources but NOT yet archived.

Designed for cron / CI.  It changes nothing in the archive; it writes
``docs/INBOX.md`` (and lets ``inspect_websites.py`` update its state/report).
Default range: day after ``window.until`` through today.

Usage:
    python3 monitor.py [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--repo PATH]
                       [--cache /tmp/t3meem-harvest] [--no-network] [--skip-inspect]
                       [--inspect-threads 12] [--json]

Exit codes: 0 = nothing new and no stale/failed authority; 1 = pending candidates
or manual authorities that still need a dated fallback inspection (see INBOX.md).

Sources watched: arbiter cache, SAMA, SFDA, CMA circular PDFs + PR/NEWS, IA
direct list, Mawani API, Tourism page, direct RSS/Atom feeds, Umm Al-Qura
Fridays, undated rufof title indexes, and ALL registered authority websites via
``inspect_websites.py`` (incremental diff of circular-like links).
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as cm
from common import NON_CIRCULAR, fetch, find_archived, fridays, inspection_fresh, is_circularish, item_matches, load_json
import sources as src

REPO_DEFAULT = str(Path(__file__).resolve().parents[4])
SCRIPT_DIR = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--since')
    ap.add_argument('--until')
    ap.add_argument('--no-network', action='store_true')
    ap.add_argument('--skip-inspect', action='store_true', help='skip the authority website inspection step')
    ap.add_argument('--inspect-threads', type=int, default=12)
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache)
    win = load_json(repo / '_data/window.json', {})
    items = load_json(repo / '_data/circulars.json', [])
    ids = {i['id'] for i in items}
    sweeps = load_json(repo / '_data/sweep_log.json', {}) or {}
    today = datetime.date.today().isoformat()
    until = a.until or today
    since = a.since or (datetime.date.fromisoformat(win['until']) + datetime.timedelta(days=1)).isoformat()
    print(f'=== t3meem monitor | range {since} .. {until} | archived {len(items)} ===')
    news = []

    def add(source, date, title, url, action, page=''):
        news.append(dict(source=source, date=date or '', title=title, url=url or '', action=action, page=page))

    def archived_id(title, paths=()):
        for it in items:
            blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
            if any(p and p in blob for p in paths) or item_matches(it, title):
                return it['id']
        return None

    # 0) automated inspection of every registered authority website
    website_summary = None
    if not a.no_network and not a.skip_inspect:
        try:
            import inspect_websites as iw
            ires = iw.run(repo, cache=cache, threads=a.inspect_threads, follow=2)
            website_summary = ires.get('summary')
            for n in ires.get('notes', []):
                if 'خط الأساس' not in n:
                    print('[NOTE]', n)
            for n in ires.get('news', []):
                news.append(dict(source=n['source'], date=n.get('date', ''), title=n['title'],
                                 url=n['url'], action=n['action'], page=n.get('page', '')))
        except Exception as e:
            print('[WARN] inspect_websites failed:', e)
    elif a.no_network:
        print('[NOTE] inspect_websites skipped (--no-network)')

    # 1) undated title-index watcher (rufof agency indexes)
    if not a.no_network:
        try:
            import watch_indexes as wi
            wnews, wnotes = wi.run(repo, update=False)
            for n in wnotes:
                print('[NOTE]', n)
            for n in wnews:
                add(n.get('source', 'rufof'), n.get('date', ''), n.get('title', ''),
                    n.get('url', ''), n.get('action', ''))
        except Exception as e:
            print('[WARN] watch_indexes failed:', e)

    # 2) arbiter cache
    ij = cache / 'items.jsonl'
    if ij.exists():
        for line in ij.open(encoding='utf-8'):
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get('kind') != 'تعميم' or not r.get('greg'):
                continue
            if not (since <= r['greg'] <= until):
                continue
            if any(x in r['title'] for x in cm.SHAREHOLDER) or r['slug'] in ids:
                continue
            add('arbiter', r['greg'], r['title'], f"https://law.arbiter.sa/circular/{r['slug']}",
                f"python3 .opencode/skills/t3meem-expand/scripts/sync_originals.py --slugs {r['slug']} && "
                f"python3 .opencode/skills/t3meem-expand/scripts/update_arbiter_data.py")
    else:
        print('[WARN] no arbiter cache — run harvest_arbiter.py --refresh to include arbiter in this check')

    if not a.no_network:
        # 3) SAMA
        h = fetch(src.SAMA_URL)
        if not h:
            print('[WARN] SAMA page fetch failed — check manually')
        for it in src.parse_sama(h):
            if since <= it['iso'] <= until and not archived_id(f"{it['num']} {it['title']}", [f"/node/{it['node']}", it['num']]):
                add('SAMA', it['iso'], f"{it['num']} — {it['title']}", it['url'],
                    'save SAMA_AR_<node>_VER1.pdf to assets/pdf/, add manual_item, rebuild')

        # 4) SFDA
        h = fetch(src.SFDA_URL)
        if not h:
            print('[WARN] SFDA page fetch failed — check manually')
        for it in src.parse_sfda(h):
            if not (since <= it['date'] <= until):
                continue
            if any(x in it['title'] for x in ('حظر', 'قائمة الدول', 'المحظورة')):
                continue
            if not archived_id(it['title'], [f"/circulars/{it['nid']}"]):
                add('SFDA', it['date'], it['title'], it['url'],
                    'confirm تعميم/آلية (not قرار), download PDF with browser UA + Referer, add manual_item')

        # 5) CMA circular PDFs (latest 15 not archived and not visually dated in sweep_log)
        checked_files = (sweeps.get('cma_pdf_dates') or {}).get('checked_files') or {}
        h = fetch(src.CMA_CIRC)
        if not h:
            print('[WARN] CMA circulars page fetch failed — check manually')
        for it in src.parse_cma_circulars(h)[:15]:
            n, fname, title, href = it['n'], it['fname'], it['title'], it['href']
            if archived_id(title or fname, [fname, href]) or fname in checked_files:
                continue
            add('CMA-circular', '', title or fname, it['url'],
                f'NEW file {fname}: convert page 1 to PNG, read its date; if in the window save assets/pdf/cma-<num>.pdf '
                f'+ add manual_item; else record it in sweep_log.json (cma_pdf_dates.checked_files)')

        # 6) CMA PR + NEWS cards dated in range
        def classify_non_circular(title):
            for k, r in NON_CIRCULAR:
                if k in title:
                    return r
            return None

        for label, url, parser, kind in (
            ('CMA-PR', src.CMA_PR, src.parse_cma_pr, 'PR'),
            ('CMA-NEWS', src.CMA_NEWS, src.parse_cma_news, 'NEWS'),
        ):
            h = fetch(url)
            if not h:
                print(f'[WARN] {label} page fetch failed — check manually')
                continue
            for it in parser(h):
                if not (since <= it['iso'] <= until):
                    continue
                title, path = it['title'], it.get('path')
                if archived_id(title, [path] if path else ()):
                    continue
                if is_circularish(title, kind) or not classify_non_circular(title):
                    action = ('circular-like press release — save snapshot to assets/html/, add manual_item, rebuild'
                              if kind == 'PR' else
                              'check whether it is a circular/regulatory decision — add manual_item or record dismissal')
                    add(label, it['iso'], title, it.get('url', ''), action)

        # 7) IA direct list (page 1 only via postback emulation)
        try:
            r = subprocess.run([sys.executable, str(SCRIPT_DIR / 'harvest_ia.py'),
                                '--repo', str(repo), '--pages', '1', '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=120)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|')]
                    add('IA-direct', parts[0] if parts else '', parts[1] if len(parts) > 1 else line,
                        parts[2] if len(parts) > 2 else '', 'تعميم هيئة التأمين ظهر في قائمتها الرسمية وغير مُدرج — نزّل الـPDF وأضفه')
        except Exception as e:
            print('[WARN] harvest_ia failed:', e)

        # 8) direct RSS/Atom feeds
        if (repo / '_data/feeds.json').exists():
            try:
                r = subprocess.run([sys.executable, str(SCRIPT_DIR / 'harvest_feeds.py'),
                                    '--repo', str(repo), '--since', since, '--until', until],
                                   capture_output=True, text=True, timeout=90)
                for line in (r.stdout or '').splitlines():
                    if line.startswith('[GAP]'):
                        parts = [x.strip() for x in line[6:].split('|', 1)]
                        add('feed', parts[0] if parts else '', parts[1] if len(parts) > 1 else line, '',
                            'عنصر شبيه بالتعميم في خلاصة رسمية — افتح الرابط وأضفه إن كان تعميمًا')
            except Exception as e:
                print('[WARN] harvest_feeds failed:', e)

        # 9) Mawani direct API
        try:
            r = subprocess.run([sys.executable, str(SCRIPT_DIR / 'harvest_mawani.py'),
                                '--repo', str(repo), '--cache', str(cache), '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=90)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|')]
                    add('Mawani', parts[0] if parts else '', ' | '.join(parts[1:3])[:120] if len(parts) > 2 else line,
                        parts[3] if len(parts) > 3 else '', 'تعميم موانئ في واجهتها الرسمية غير مُدرج — نزّل الـPDF وأضفه')
        except Exception as e:
            print('[WARN] harvest_mawani failed:', e)

        # 10) MT direct page
        try:
            r = subprocess.run([sys.executable, str(SCRIPT_DIR / 'harvest_mt.py'),
                                '--repo', str(repo), '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=90)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|')]
                    add('MT', parts[0] if parts else '', parts[1] if len(parts) > 1 else line,
                        parts[2] if len(parts) > 2 else '', 'تعميم سياحة في صفحتها الرسمية غير مُدرج — نزّل الأصل وأضفه')
        except Exception as e:
            print('[WARN] harvest_mt failed:', e)

    # 11) Umm Al-Qura Fridays in range not yet reviewed
    reg = load_json(repo / '_data/uqn_issues.json', []) or []
    seen = {x['date'] for x in reg}
    for fd in fridays(since, until):
        if fd not in seen:
            add('UmmAlQura', fd, f'عدد الجمعة {fd} لم يُراجع', f'https://portal.uqn.gov.sa/digital?date={fd}',
                'download the issue, render hot pages to PNG and READ them, record result in _data/uqn_issues.json')

    # 12) stale manual authorities: fresh sweep_log OR fresh healthy automated inspection
    auths = load_json(repo / '_data/authorities.json', []) or []
    ins_state = (load_json(repo / '_data/inspection_state.json', {}) or {}).get('authorities') or {}
    manual_auths = [x for x in auths if x.get('method') == 'manual']
    stale_auths = []
    swa = sweeps.get('authorities') or {}
    for au in manual_auths:
        aid = au['id']
        if au.get('ledger') is False:
            e = sweeps.get(au.get('sweep_key') or aid) or {}
        else:
            e = swa.get(aid) or {}
        manual_fresh = (e.get('checked') or '') >= win['collected']
        auto_fresh = inspection_fresh(ins_state.get(aid), win['collected'])
        if not manual_fresh and not auto_fresh:
            ins = ins_state.get(aid) or {}
            stale_auths.append(dict(id=aid, name=au.get('name', aid), url=au.get('listing', ''),
                                    checked=e.get('checked', ''), auto_status=ins.get('status', ''),
                                    auto_error=ins.get('error', '')))

    # ---------- report ----------
    def render_inbox():
        lines = [f'# صندوق الوارد — تعاميم جديدة محتملة (آخر فحص: {today})', '',
                 f"النطاق المفحوص: {since} → {until} · المؤرشف حاليًا: {len(items)} سندًا", '']
        if news:
            lines += [f'عدد المرشحات الجديدة: **{len(news)}**', '']
            for i, n in enumerate(news, 1):
                lines += [f"## {i}. {n['title']}", '',
                          f"- المصدر: `{n['source']}` · التاريخ: {n['date'] or '—'}",
                          f"- الرابط: {n['url']}"]
                if n.get('page'):
                    lines.append(f"- الصفحة: {n['page']}")
                lines += [f"- الخطوة: {n['action']}", '']
            lines += ['', 'بعد المعالجة: أضف السند إلى `_data/manual_items.json` (أو `arbiter_items`)، '
                          'شغّل `rebuild.py` ثم `coverage_audit.py`.']
        else:
            lines += ['لا توجد تعاميم جديدة معلّقة ضمن النطاق.', '']
        if stale_auths:
            lines += ['', '## جهات تحتاج فحصًا يدويًا مؤرّخًا (تعذّر الفحص الآلي أو الفحص قديم)', '']
            for au in stale_auths:
                extra = f" — الحالة الآلية: `{au.get('auto_status') or 'غير مفحوصة'}`"
                if au.get('auto_error'):
                    extra += f" (`{au['auto_error']}`)"
                lines.append(f"- [ ] {au['name']} (`{au['id']}`) — {au.get('url', '')}{extra} — "
                             f"سجّل الفحص في `sweep_log.authorities.{au['id']}` أو صحّح رابط الإدراج.")
        lines += ['', '## قنوات الفحص',
                  '- مواقع جميع الجهات: `inspect_websites.py` (خط أساس في `_data/inspection_state.json`، التقرير `docs/WEBSITE_INSPECTIONS.md`).',
                  '- مصادر آلية: آربيتر (الكاش)، ساما، الغذاء والدواء، ملفات هيئة السوق وPR/NEWS، التأمين، الموانئ، السياحة، الخلاصات، أم القرى، فهارس رفوف.',
                  '- البحث العربي على الويب (`web_search`) يبقى يدويًا ويُسجَّل في `_data/sweep_log.json`.']
        (repo / 'docs/INBOX.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    render_inbox()
    pending = bool(news or stale_auths)
    if news:
        print(f'NEW CANDIDATES: {len(news)}')
        for n in news:
            print(f"[NEW] {n['source']:16} {n['date'] or '????-??-??'}  {n['title'][:90]}")
            print(f"      url : {n['url']}")
            if n.get('page'):
                print(f"      page: {n['page']}")
            print(f"      next: {n['action']}")
    else:
        print('RESULT: 0 new candidates — inbox has no pending circulars (docs/INBOX.md)')
    if stale_auths:
        print('MANUAL AUTHORITIES TO RE-CHECK:', ', '.join(x['id'] for x in stale_auths))
    if website_summary:
        print(f"WEBSITES: ok={website_summary.get('ok')} failed={website_summary.get('failed')} "
              f"pages={website_summary.get('pages')} new={website_summary.get('new_candidates')}")
    if a.json:
        print(json.dumps(dict(new=news, manual_to_recheck=stale_auths,
                              website_summary=website_summary), ensure_ascii=False, indent=1))
    elif pending:
        print(f'RESULT: {len(news)} pending candidate(s), {len(stale_auths)} stale/failed authority(ies) — see docs/INBOX.md')
    sys.exit(1 if pending else 0)


if __name__ == '__main__':
    main()
