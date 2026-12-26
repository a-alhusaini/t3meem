#!/usr/bin/env python3
"""Continuous watch: report circulars visible on canonical sources but NOT yet archived.

Designed for cron / CI.  It changes nothing in the archive; it writes
``docs/INBOX.md`` (and lets ``inspect_websites.py`` update its state/report).
Default range: day after ``window.until`` through today.

Usage:
    python3 monitor.py [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--repo PATH]
                       [--cache /tmp/t3meem-harvest] [--no-network] [--skip-inspect]
                       [--skip-watch] [--inspect-threads 12] [--json]

Exit codes: 0 = nothing new and no stale/failed authority; 1 = pending candidates
or manual authorities that still need a dated fallback inspection (see INBOX.md).
With ``--json`` stdout contains only the machine-readable JSON payload.

Sources watched: arbiter cache, SAMA, SFDA, CMA circular PDFs + PR/NEWS, IA
direct list, Mawani API, Tourism page, direct RSS/Atom feeds, Umm Al-Qura
Fridays, undated rufof title indexes, and ALL registered authority websites via
``inspect_websites.py`` (incremental diff of circular-like links).
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as cm
from common import (
    archived_by_paths, classify_non_circular, fetch, fridays, inspection_fresh,
    is_circularish, load_json, sweep_entry_for_authority,
)
import inspect_websites as iw
import sources as src

REPO_DEFAULT = str(Path(__file__).resolve().parents[4])
SCRIPT_DIR = Path(__file__).resolve().parent

ACTIONS = {
    'ia': 'تعميم هيئة التأمين ظهر في قائمتها الرسمية وغير مُدرج — نزّل الـPDF وأضفه',
    'feed': 'عنصر شبيه بالتعميم في خلاصة رسمية — افتح الرابط وأضفه إن كان تعميمًا',
    'mawani': 'تعميم موانئ في واجهتها الرسمية غير مُدرج — نزّل الـPDF وأضفه',
    'mt': 'تعميم سياحة في صفحتها الرسمية غير مُدرج — نزّل الأصل وأضفه',
}


def resolve_range(win: dict, since_arg: str | None, until_arg: str | None, today: str) -> tuple[str, str]:
    """Default range: day after ``window.until`` through today (or explicit overrides)."""
    until = until_arg or today
    since = since_arg or (
        datetime.date.fromisoformat(win['until']) + datetime.timedelta(days=1)
    ).isoformat()
    return since, until


def _pipe_parts(line: str) -> list[str]:
    return [x.strip() for x in line[6:].split('|')]


def parse_ia_gaps(output: str) -> list[dict]:
    gaps = []
    for line in output.splitlines():
        if not line.startswith('[GAP]'):
            continue
        parts = _pipe_parts(line)
        gaps.append(dict(source='IA-direct', date=parts[0] if parts else '',
                         title=parts[1] if len(parts) > 1 else line,
                         url=parts[2] if len(parts) > 2 else '',
                         action=ACTIONS['ia'], page=''))
    return gaps


def parse_feed_gaps(output: str) -> list[dict]:
    lines = output.splitlines()
    gaps = []
    for i, line in enumerate(lines):
        if not line.startswith('[GAP]'):
            continue
        m = re.match(r'\[GAP\]\s+(\S+)\s+(\d{4}-\d{2}-\d{2})?\s*\|\s*(.*)$', line)
        if m:
            _feed, date, title = m.groups()
            date = date or ''
        else:
            date, title = '', line[6:].strip()
        url = ''
        if i + 1 < len(lines) and lines[i + 1].strip().startswith('url:'):
            url = lines[i + 1].split(':', 1)[1].strip()
        gaps.append(dict(source='feed', date=date, title=title, url=url,
                         action=ACTIONS['feed'], page=''))
    return gaps


def parse_mawani_gaps(output: str) -> list[dict]:
    gaps = []
    for line in output.splitlines():
        if not line.startswith('[GAP]'):
            continue
        parts = _pipe_parts(line)
        gaps.append(dict(source='Mawani', date=parts[0] if parts else '',
                         title=' | '.join(parts[1:3])[:120] if len(parts) > 2 else line,
                         url=parts[3] if len(parts) > 3 else '',
                         action=ACTIONS['mawani'], page=''))
    return gaps


def parse_mt_gaps(output: str) -> list[dict]:
    gaps = []
    for line in output.splitlines():
        if not line.startswith('[GAP]'):
            continue
        parts = _pipe_parts(line)
        gaps.append(dict(source='MT', date=parts[0] if parts else '',
                         title=parts[1] if len(parts) > 1 else line,
                         url=parts[2] if len(parts) > 2 else '',
                         action=ACTIONS['mt'], page=''))
    return gaps


def stale_manual_authorities(auths: list[dict], sweeps: dict, ins_state: dict,
                             collected: str) -> list[dict]:
    """Manual authorities without a fresh dated sweep or a healthy fresh inspection."""
    stale = []
    for au in auths:
        if au.get('method') != 'manual':
            continue
        aid = au['id']
        e = sweep_entry_for_authority(au, sweeps)
        manual_fresh = (e.get('checked') or '') >= collected
        auto_fresh = inspection_fresh(ins_state.get(aid), collected)
        if not manual_fresh and not auto_fresh:
            ins = ins_state.get(aid) or {}
            stale.append(dict(id=aid, name=au.get('name', aid), url=au.get('listing', ''),
                              checked=e.get('checked', ''), auto_status=ins.get('status', ''),
                              auto_error=ins.get('error', '')))
    return stale


def inbox_markdown(today: str, since: str, until: str, archived_count: int,
                   news: list[dict], stale_auths: list[dict]) -> str:
    lines = [f'# صندوق الوارد — تعاميم جديدة محتملة (آخر فحص: {today})', '',
             f'النطاق المفحوص: {since} → {until} · المؤرشف حاليًا: {archived_count} سندًا', '']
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
    return '\n'.join(lines) + '\n'


def _harvest_gaps(script: str, args: list[str], parser, label: str, emit=print) -> list[dict]:
    try:
        r = subprocess.run([sys.executable, str(SCRIPT_DIR / script), *args],
                           capture_output=True, text=True, timeout=120)
        return parser(r.stdout or '')
    except Exception as e:
        emit(f'[WARN] {label} failed: {e}')
        return []


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--since')
    ap.add_argument('--until')
    ap.add_argument('--no-network', action='store_true')
    ap.add_argument('--skip-inspect', action='store_true', help='skip the authority website inspection step')
    ap.add_argument('--skip-watch', action='store_true', help='skip the undated rufof title-index watcher')
    ap.add_argument('--inspect-threads', type=int, default=12)
    ap.add_argument('--json', action='store_true', help='print machine-readable JSON only')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache)
    cm.CACHE_DIR = cache / 'http'
    win = load_json(repo / '_data/window.json', {})
    items = load_json(repo / '_data/circulars.json', [])
    ids = {i['id'] for i in items}
    sweeps = load_json(repo / '_data/sweep_log.json', {}) or {}
    today = datetime.date.today().isoformat()
    since, until = resolve_range(win, a.since, a.until, today)

    def note(msg: str) -> None:
        print(msg, file=sys.stderr if a.json else sys.stdout)

    if not a.json:
        print(f'=== t3meem monitor | range {since} .. {until} | archived {len(items)} ===')
    news: list[dict] = []

    def add(source: str, date: str, title: str, url: str, action: str, page: str = '') -> None:
        news.append(dict(source=source, date=date or '', title=title, url=url or '',
                         action=action, page=page))

    def archived_id(title: str, paths=()) -> str | None:
        return archived_by_paths(items, title, paths)

    # 0) automated inspection of every registered authority website
    website_summary = None
    if not a.no_network and not a.skip_inspect:
        try:
            ires = iw.run(repo, cache=cache, threads=a.inspect_threads, follow=2)
            website_summary = ires.get('summary')
            for n in ires.get('notes', []):
                if 'خط الأساس' not in n:
                    note(f'[NOTE] {n}')
            for n in ires.get('news', []):
                news.append(dict(source=n['source'], date=n.get('date', ''), title=n['title'],
                                 url=n['url'], action=n['action'], page=n.get('page', '')))
        except Exception as e:
            note(f'[WARN] inspect_websites failed: {e}')
    elif a.skip_inspect and not a.no_network:
        ins_state = load_json(repo / '_data/inspection_state.json', {}) or {}
        for n in iw.pending_news(ins_state):
            news.append(dict(source=n['source'], date=n['date'], title=n['title'],
                             url=n['url'], action=n['action'], page=n['page']))
        website_summary = ins_state.get('summary') or iw._summary(ins_state.get('authorities') or {})
        note('[NOTE] inspect_websites skipped (--skip-inspect); using recorded pending candidates')
    elif a.no_network:
        note('[NOTE] inspect_websites skipped (--no-network)')

    # 1) undated title-index watcher (rufof agency indexes)
    if not a.no_network and not a.skip_watch:
        try:
            import watch_indexes as wi
            wnews, wnotes = wi.run(repo, update=False)
            for n in wnotes:
                note(f'[NOTE] {n}')
            for n in wnews:
                add(n.get('source', 'rufof'), n.get('date', ''), n.get('title', ''),
                    n.get('url', ''), n.get('action', ''))
        except Exception as e:
            note(f'[WARN] watch_indexes failed: {e}')

    # 2) arbiter cache
    ij = cache / 'items.jsonl'
    if ij.exists():
        with ij.open(encoding='utf-8') as fh:
            for line in fh:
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
        note('[WARN] no arbiter cache — run harvest_arbiter.py --refresh to include arbiter in this check')

    if not a.no_network:
        # 3) SAMA
        h = fetch(src.SAMA_URL)
        if not h:
            note('[WARN] SAMA page fetch failed — check manually')
        for it in src.parse_sama(h):
            if since <= it['iso'] <= until and not archived_id(f"{it['num']} {it['title']}", [f"/node/{it['node']}", it['num']]):
                add('SAMA', it['iso'], f"{it['num']} — {it['title']}", it['url'],
                    'manual follow-up only (SAMA rulebook blocked by robots); if written permission later, add metadata/link only — never re-host PDFs')

        # 4) SFDA
        h = fetch(src.SFDA_URL)
        if not h:
            note('[WARN] SFDA page fetch failed — check manually')
        for it in src.parse_sfda(h):
            if not (since <= it['date'] <= until):
                continue
            if any(x in it['title'] for x in ('حظر', 'قائمة الدول', 'المحظورة')):
                continue
            if not archived_id(it['title'], [f"/circulars/{it['nid']}"]):
                add('SFDA', it['date'], it['title'], it['url'],
                    'confirm تعميم/آلية (not قرار); record metadata + official source link only — never re-host the PDF without written permission')

        # 5) CMA circular PDFs (latest 15 not archived and not visually dated in sweep_log)
        checked_files = (sweeps.get('cma_pdf_dates') or {}).get('checked_files') or {}
        h = fetch(src.CMA_CIRC)
        if not h:
            note('[WARN] CMA circulars page fetch failed — check manually')
        for it in src.parse_cma_circulars(h)[:15]:
            n, fname, title, href = it['n'], it['fname'], it['title'], it['href']
            if archived_id(title or fname, [fname, href]) or fname in checked_files:
                continue
            add('CMA-circular', '', title or fname, it['url'],
                f'NEW file {fname}: record metadata + official source link only (link-only; no local PDF/HTML re-hosting) and check date manually')

        # 6) CMA PR + NEWS cards dated in range
        for label, url, parser, kind in (
            ('CMA-PR', src.CMA_PR, src.parse_cma_pr, 'PR'),
            ('CMA-NEWS', src.CMA_NEWS, src.parse_cma_news, 'NEWS'),
        ):
            h = fetch(url)
            if not h:
                note(f'[WARN] {label} page fetch failed — check manually')
                continue
            for it in parser(h):
                if not (since <= it['iso'] <= until):
                    continue
                title, path = it['title'], it.get('path')
                if archived_id(title, [path] if path else ()):
                    continue
                if is_circularish(title, kind) or not classify_non_circular(title):
                    action = ('circular-like press release — record metadata + official source link only (no HTML snapshot); add manual_item if approved'
                              if kind == 'PR' else
                              'check whether it is a circular/regulatory decision — add manual_item or record dismissal')
                    add(label, it['iso'], title, it.get('url', ''), action)

        # 7) IA direct list (page 1 only via postback emulation)
        for n in _harvest_gaps('harvest_ia.py',
                               ['--repo', str(repo), '--pages', '1', '--since', since, '--until', until],
                               parse_ia_gaps, 'harvest_ia', note):
            add(n['source'], n['date'], n['title'], n['url'], n['action'])

        # 8) direct RSS/Atom feeds
        if (repo / '_data/feeds.json').exists():
            for n in _harvest_gaps('harvest_feeds.py',
                                   ['--repo', str(repo), '--since', since, '--until', until],
                                   parse_feed_gaps, 'harvest_feeds', note):
                add(n['source'], n['date'], n['title'], n['url'], n['action'])

        # 9) Mawani direct API
        for n in _harvest_gaps('harvest_mawani.py',
                               ['--repo', str(repo), '--cache', str(cache), '--since', since, '--until', until],
                               parse_mawani_gaps, 'harvest_mawani', note):
            add(n['source'], n['date'], n['title'], n['url'], n['action'])

        # 10) MT direct page
        for n in _harvest_gaps('harvest_mt.py',
                               ['--repo', str(repo), '--since', since, '--until', until],
                               parse_mt_gaps, 'harvest_mt', note):
            add(n['source'], n['date'], n['title'], n['url'], n['action'])

    # 11) Umm Al-Qura Fridays in range not yet reviewed
    reg = load_json(repo / '_data/uqn_issues.json', []) or []
    seen = {x['date'] for x in reg}
    for fd in fridays(since, until):
        if fd not in seen:
            add('UmmAlQura', fd, f'عدد الجمعة {fd} لم يُراجع', f'https://portal.uqn.gov.sa/digital?date={fd}',
                'Umm Al-Qura is compliance-blocked (ToS/robots); manual review only after written permission — do not auto-download or re-host issues')

    # 12) stale manual authorities: fresh sweep_log OR fresh healthy automated inspection
    auths = load_json(repo / '_data/authorities.json', []) or []
    ins_state = (load_json(repo / '_data/inspection_state.json', {}) or {}).get('authorities') or {}
    stale_auths = stale_manual_authorities(auths, sweeps, ins_state, win['collected'])

    (repo / 'docs/INBOX.md').write_text(
        inbox_markdown(today, since, until, len(items), news, stale_auths), encoding='utf-8')
    pending = bool(news or stale_auths)

    if a.json:
        print(json.dumps(dict(new=news, manual_to_recheck=stale_auths,
                              website_summary=website_summary), ensure_ascii=False, indent=1))
    else:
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
        if pending:
            print(f'RESULT: {len(news)} pending candidate(s), {len(stale_auths)} stale/failed authority(ies) — see docs/INBOX.md')
    sys.exit(1 if pending else 0)


if __name__ == '__main__':
    main()
