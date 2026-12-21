#!/usr/bin/env python3
"""One-command expander for t3meem.

Usage:
    python3 expand.py --since 2026-12-08 --until 2026-12-21 [--recent-start 2026-12-08] \
                      [--collected YYYY-MM-DD] [--cache /tmp/t3meem-harvest] \
                      [--refresh] [--skip-harvest] [--no-build] [--no-audit]

What it does (in order):
  1. validates and writes _data/window.json
  2. harvest_arbiter.py        (all arbiter pages -> cache/items.jsonl)
  3. sync_originals.py         (arbiter in-window تعميم detail pages + PDFs -> assets/)
  4. update_arbiter_data.py    (merge into _data/arbiter_items.json)
  5. rebuild.py                (_data/circulars.json, groups, meta, assets/data/circulars.json)
  6. jekyll build -d _site     (unless --no-build)
  7. verify.py                 (must print OK)
  8. audit_gaps.py             (quick gap finder) + coverage_audit.py (full candidate ledger -> docs/COVERAGE.md)
  9. writes <cache>/SWEEP.md   (checklist for the manual sweep: Fridays, URLs, search queries)
 10. reminder: run monitor.py on a schedule to watch for newly issued circulars (docs/how-to-monitor.md)
"""
import argparse, datetime, json, os, shutil, subprocess, sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parents[3]


def run(title, cmd, allow_fail=False):
    print(f'\n===== {title} =====')
    print('$', ' '.join(str(c) for c in cmd))
    r = subprocess.run([str(c) for c in cmd])
    if r.returncode != 0 and not allow_fail:
        print(f'!! step failed ({title}), exit {r.returncode}')
        sys.exit(r.returncode)
    return r.returncode


def fridays(since, until):
    d0, d1 = datetime.date.fromisoformat(since), datetime.date.fromisoformat(until)
    out, d = [], d0
    while d <= d1:
        if d.weekday() == 4:
            out.append(d.isoformat())
        d += datetime.timedelta(days=1)
    return out


def write_sweep(cache, since, until, recent_start):
    items = json.load(open(REPO / '_data/circulars.json', encoding='utf-8'))
    reg_path = REPO / '_data/uqn_issues.json'
    reviewed = {x['date']: x for x in json.load(open(reg_path, encoding='utf-8'))} if reg_path.exists() else {}
    fr = fridays(since, until)
    months = sorted({since[:7], until[:7]})
    lines = [f'# t3meem sweep checklist — window {since} .. {until} (recent from {recent_start})', '']
    lines += ['## A. Umm Al-Qura Fridays (must review every Friday in the window)', '',
              'For each date: open the digital URL, extract the `pdf-download/<id>`, save the issue as',
              '`assets/pdf/uqn-issue-<date>.pdf`, render candidate pages to PNG and READ the images,',
              'then record the result in `_data/uqn_issues.json` (add date, issue number, found item ids).', '']
    for f in fr:
        st = 'reviewed: ' + reviewed[f].get('issue', '?') if f in reviewed else 'NOT REVIEWED'
        lines.append(f'- [ ] {f}  https://portal.uqn.gov.sa/digital?date={f}   ({st})')
    lines += ['', 'Quick helper for a date: `python3 .opencode/skills/t3meem-expand/scripts/uqn_issue.py YYYY-MM-DD` (downloads + renders hot pages to PNG).', '', 'Render helper (reads images with the read tool afterwards):', '```sh',
              "uv run --with pypdfium2 --with pillow python - <<'PY'",
              "import pypdfium2 as pdfium",
              "pdf = pdfium.PdfDocument('assets/pdf/uqn-issue-YYYY-MM-DD.pdf')",
              "for pno in (1, 4):   # 1-based page numbers",
              "    pdf[pno-1].render(scale=1.6).to_pil().save(f'/tmp/opencode/uqn_p{pno}.png')",
              'PY', '```', '']
    lines += ['## B. Agency pages (check every week)', '',
              '- CMA circulars PDFs: https://cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx',
              '- CMA press releases: https://cma.gov.sa/MediaCenter/PR/Pages/default.aspx',
              '- CMA news: https://cma.gov.sa/MediaCenter/NEWS/Pages/default.aspx',
              '- SFDA circulars: https://www.sfda.gov.sa/ar/circulars  (webfetch; only «تعميم/آلية», not «قرار» import bans)',
              '- SAMA circulars: https://rulebook.sama.gov.sa/ar/%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85-%D8%A7%D9%84%D8%A8%D9%86%D9%83-%D8%A7%D9%84%D9%85%D8%B1%D9%83%D8%B2%D9%8A',
              '- ZATCA announcements: https://zatca.gov.sa/ar/MediaCenter/Elan/Pages/default.aspx  and  /ar/MediaCenter/News/Pages/default.aspx',
              '- Chambers (ministerial telegrams): https://www.chamber.org.sa/chamber-service/isc/memos  |  https://abhacci.org.sa/Circulars',
              '']
    authp = REPO / '_data/authorities.json'
    if authp.exists():
        auths = [x for x in json.load(open(authp, encoding='utf-8')) if x.get('method') == 'manual' and x.get('ledger') is not False]
        lines += ['## B2. Manual authorities — check each, record in _data/sweep_log.json -> authorities.<id>', '']
        for au in auths:
            lines.append(f"- [ ] {au['name']} (`{au['id']}`) — {au.get('listing', '')} — {au.get('notes', '')}")
        lines.append('')
    lines += ['## C. Arabic web searches (run each)', '']
    for m in months:
        y, mo = m.split('-')
        names = {'09': 'سبتمبر', '10': 'أكتوبر', '11': 'نوفمبر', '12': 'ديسمبر', '01': 'يناير', '02': 'فبراير', '03': 'مارس',
                 '04': 'أبريل', '05': 'مايو', '06': 'يونيو', '07': 'يوليو', '08': 'أغسطس'}
        ar = names.get(mo, mo)
        lines += [f'- [ ] `"تعميم" "هيئة السوق المالية" {ar} {y}`',
                  f'- [ ] `"تعميم" "وزارة العدل" OR "المجلس الأعلى للقضاء" {ar} {y} السعودية`',
                  f'- [ ] `"تعميم" "الهيئة العامة للغذاء والدواء" {ar} {y}`',
                  f'- [ ] `"تعميم" "هيئة الزكاة والضريبة والجمارك" OR "الجمارك" {ar} {y}`',
                  f'- [ ] `"تعميم" السعودية {ar} {y} "للعمل بموجبه" OR "للاطلاع والعمل"`']
    lines += ['', '## D. Already archived in this window (do not duplicate)', '']
    for it in items:
        lines.append(f"- {it['greg']} | {it['id']} | {it['entity']} | {it['title'][:90]}")
    lines += ['', '## E. Definition of done', '',
              '- every Friday above is checked and recorded in `_data/uqn_issues.json`',
              '- `python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py` prints RESULT: 0 gap(s)',
              '- `python3 .opencode/skills/t3meem-expand/scripts/verify.py` prints OK',
              '- `jekyll build -d _site` succeeds and the served page shows the new count',
              '- README counts + docs updated; `git add -A && git commit`']
    out = cache / 'SWEEP.md'
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--since', required=True)
    ap.add_argument('--until', required=True)
    ap.add_argument('--recent-start')
    ap.add_argument('--collected', default=datetime.date.today().isoformat())
    ap.add_argument('--label')
    ap.add_argument('--repo', default=str(REPO))
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--refresh', action='store_true')
    ap.add_argument('--skip-harvest', action='store_true')
    ap.add_argument('--no-build', action='store_true')
    ap.add_argument('--no-audit', action='store_true')
    a = ap.parse_args()

    d0 = datetime.date.fromisoformat(a.since)
    d1 = datetime.date.fromisoformat(a.until)
    if d1 < d0:
        sys.exit('until must be >= since')
    recent = a.recent_start or (d1 - datetime.timedelta(days=13)).isoformat()
    if not (a.since <= recent <= a.until):
        sys.exit('recent-start must lie inside [since, until]')
    repo = Path(a.repo)
    win = {
        'since': a.since, 'until': a.until, 'recent_start': recent,
        'label_ar': a.label or f'النافذة: {a.since} إلى {a.until} (مع تمييز ما صدر في آخر أسبوعين: {recent} إلى {a.until})',
        'recent_label_ar': 'آخر أسبوعين', 'collected': a.collected,
    }
    json.dump(win, open(repo / '_data/window.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('window.json updated:', win)

    py = sys.executable
    if not a.skip_harvest:
        cmd = [py, SCRIPTS / 'harvest_arbiter.py', '--cache', a.cache, '--since', a.since, '--until', a.until]
        if a.refresh:
            cmd.append('--refresh')
        run('1/6 harvest arbiter', cmd)
    run('2/6 sync originals (arbiter)', [py, SCRIPTS / 'sync_originals.py', '--cache', a.cache, '--repo', repo,
                                         '--since', a.since, '--until', a.until])
    run('3/6 update arbiter data', [py, SCRIPTS / 'update_arbiter_data.py', '--cache', a.cache, '--repo', repo])
    run('4/6 rebuild data', [py, SCRIPTS / 'rebuild.py', '--repo', repo])
    if not a.no_build and shutil.which('jekyll'):
        print('\n===== 5/6 jekyll build =====')
        r = subprocess.run(['jekyll', 'build', '-d', '_site', '-q'], cwd=repo)
        if r.returncode != 0:
            sys.exit(r.returncode)
    run('verify', [py, SCRIPTS / 'verify.py', '--repo', repo], allow_fail=True)

    sweep = write_sweep(Path(a.cache), a.since, a.until, recent)
    print('\nSWEEP checklist written to', sweep)

    if not a.no_audit:
        rc = run('6/7 audit gaps', [py, SCRIPTS / 'audit_gaps.py', '--repo', repo, '--cache', a.cache], allow_fail=True)
        rc2 = run('7/7 coverage ledger -> docs/COVERAGE.md', [py, SCRIPTS / 'coverage_audit.py', '--repo', repo, '--cache', a.cache], allow_fail=True)
        if rc != 0 or rc2 != 0:
            print('\nNEXT: work through SWEEP.md and the GAP lines above; add finds to _data/manual_items.json,')
            print('      then rerun: rebuild.py && jekyll build -d _site && verify.py && audit_gaps.py && coverage_audit.py')
            print('      also record manual checks in _data/sweep_log.json (required by coverage_audit).')
        else:
            print('\nAll auto-checked sources are clean and the coverage ledger is CLEAN (docs/COVERAGE.md).')
            print('Finish the manual sweep items in SWEEP.md, record them in _data/sweep_log.json, then commit.')
    print('\nDONE. Restart the server if it is running (serve uses --no-watch).')
    print('ONGOING: schedule monitor.py (see docs/how-to-monitor.md) so newly issued circulars show up in docs/INBOX.md.')


if __name__ == '__main__':
    main()
