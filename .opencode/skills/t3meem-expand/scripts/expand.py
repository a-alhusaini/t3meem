#!/usr/bin/env python3
"""One-command expander for t3meem.

Usage:
    python3 expand.py --since 2026-12-08 --until 2026-12-21 [--recent-start 2026-12-08] \
                      [--collected YYYY-MM-DD] [--label "..."] [--repo PATH] \
                      [--cache /tmp/t3meem-harvest] \
                      [--refresh] [--skip-harvest] [--no-build] [--no-audit]

Pipeline (in order):
    1. validate and write _data/window.json
    2. harvest_arbiter.py      (<cache>/items.jsonl)
    3. sync_originals.py       (assets/ + <cache>/originals.json)
    4. update_arbiter_data.py  (_data/arbiter_items.json)
    5. rebuild.py              (_data/circulars.json, groups.json, meta.json, assets/data/circulars.json)
    6. jekyll build -d _site   (unless --no-build; warned and skipped if jekyll is absent)
    7. verify.py               (MUST print OK; a FAIL aborts expand.py)
    8. write <cache>/SWEEP.md  (manual sweep checklist)
    9. audit_gaps.py + coverage_audit.py (advisory: GAPs are the manual sweep's work list)

Safe to re-run: cached HTTP/harvest is reused unless --refresh.
Ongoing: schedule monitor.py to watch for newly issued circulars (docs/how-to-monitor.md).
"""
from __future__ import annotations

import argparse
import datetime
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import fridays, load_json, save_json
from rebuild import MONTH_NAMES

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parents[3]
RECENT_DAYS = 13


@dataclass(frozen=True)
class Step:
    title: str
    cmd: list[str]
    fatal: bool = True
    cwd: Path | None = None


def die(msg: str) -> None:
    print(f'expand: {msg}', file=sys.stderr)
    raise SystemExit(1)


def valid_iso(value: str | None) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        datetime.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def window_config(a: argparse.Namespace) -> dict:
    """Validate CLI dates and build the _data/window.json record."""
    if not valid_iso(a.since) or not valid_iso(a.until):
        die('since and until must be valid YYYY-MM-DD dates')
    d0 = datetime.date.fromisoformat(a.since)
    d1 = datetime.date.fromisoformat(a.until)
    if d1 < d0:
        die('until must be >= since')
    recent = a.recent_start or (d1 - datetime.timedelta(days=RECENT_DAYS)).isoformat()
    if not valid_iso(recent) or not valid_iso(a.collected):
        die('recent-start and collected must be valid YYYY-MM-DD dates')
    if not (a.since <= recent <= a.until):
        die('recent-start must lie inside [since, until]')
    return {
        'since': a.since, 'until': a.until, 'recent_start': recent,
        'label_ar': a.label or (
            f'النافذة: {a.since} إلى {a.until} '
            f'(مع تمييز ما صدر في آخر أسبوعين: {recent} إلى {a.until})'
        ),
        'recent_label_ar': 'آخر أسبوعين', 'collected': a.collected,
    }


def py_cmd(name: str, *args: str) -> list[str]:
    return [sys.executable, str(SCRIPTS / name), *args]


def pipeline(a: argparse.Namespace, repo: Path, cache: Path) -> tuple[list[Step], list[Step]]:
    """Return (core steps, advisory audit steps) in execution order."""
    core: list[Step] = []
    if not a.skip_harvest:
        cmd = py_cmd('harvest_arbiter.py', '--cache', str(cache), '--since', a.since, '--until', a.until)
        if a.refresh:
            cmd.append('--refresh')
        core.append(Step('harvest arbiter', cmd))
    core += [
        Step('sync originals (arbiter)', py_cmd('sync_originals.py', '--cache', str(cache), '--repo', str(repo),
                                               '--since', a.since, '--until', a.until)),
        Step('update arbiter data', py_cmd('update_arbiter_data.py', '--cache', str(cache), '--repo', str(repo))),
        Step('rebuild data', py_cmd('rebuild.py', '--repo', str(repo))),
    ]
    if not a.no_build:
        if shutil.which('jekyll'):
            core.append(Step('jekyll build', ['jekyll', 'build', '-d', '_site', '-q'], cwd=repo))
        else:
            print('WARN jekyll not found — skipped jekyll build')
    core.append(Step('verify', py_cmd('verify.py', '--repo', str(repo))))
    # GAPs are expected until the manual sweep is complete, so audits never abort.
    audits = [
        Step('audit gaps', py_cmd('audit_gaps.py', '--repo', str(repo), '--cache', str(cache)), fatal=False),
        Step('coverage ledger -> docs/COVERAGE.md',
             py_cmd('coverage_audit.py', '--repo', str(repo), '--cache', str(cache)), fatal=False),
    ]
    return core, audits


def run_step(title: str, step: Step) -> int:
    print(f'\n===== {title} =====')
    print('$', ' '.join(step.cmd))
    rc = subprocess.run(step.cmd, cwd=step.cwd).returncode
    if rc != 0:
        print(f'!! step failed ({title}), exit {rc}')
        if step.fatal:
            raise SystemExit(rc)
    return rc


def write_sweep(cache: Path, since: str, until: str, recent_start: str, repo: Path = REPO) -> Path:
    """Write the manual sweep checklist using the freshly rebuilt data."""
    items = load_json(repo / '_data/circulars.json', [])
    reviewed = {x['date']: x for x in load_json(repo / '_data/uqn_issues.json', [])}
    lines = [f'# t3meem sweep checklist — window {since} .. {until} (recent from {recent_start})', '']
    lines += ['## A. Umm Al-Qura Fridays (review every Friday in the window)', '',
              'Run `python3 .opencode/skills/t3meem-expand/scripts/uqn_issue.py YYYY-MM-DD` to download',
              'the issue and render its hot pages to PNG under `/tmp/t3meem-png/uqn-<date>/`.',
              'READ the images (never trust extracted Arabic text), then record the result in',
              '`_data/uqn_issues.json` (date, issue, pdf, reviewed, found item ids).', '']
    for day in fridays(since, until):
        done = day in reviewed
        status = 'reviewed: ' + str(reviewed[day].get('issue', '?')) if done else 'NOT REVIEWED'
        lines.append(f'- [{"x" if done else " "}] {day}  https://portal.uqn.gov.sa/digital?date={day}   ({status})')
    lines += ['', '## B. Agency pages (check every week)', '',
              '- CMA circulars PDFs: https://cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx',
              '- CMA press releases: https://cma.gov.sa/MediaCenter/PR/Pages/default.aspx',
              '- CMA news: https://cma.gov.sa/MediaCenter/NEWS/Pages/default.aspx',
              '- SFDA circulars: https://www.sfda.gov.sa/ar/circulars  (webfetch; only «تعميم/آلية», not «قرار» import bans)',
              '- SAMA circulars: https://rulebook.sama.gov.sa/ar/%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85-%D8%A7%D9%84%D8%A8%D9%86%D9%83-%D8%A7%D9%84%D9%85%D8%B1%D9%83%D8%B2%D9%8A',
              '- ZATCA announcements: https://zatca.gov.sa/ar/MediaCenter/Elan/Pages/default.aspx  and  /ar/MediaCenter/News/Pages/default.aspx',
              '- Chambers (ministerial telegrams): https://www.chamber.org.sa/chamber-service/isc/memos  |  https://abhacci.org.sa/Circulars',
              '']
    auths = load_json(repo / '_data/authorities.json', [])
    manual = [x for x in auths if x.get('method') == 'manual' and x.get('ledger') is not False]
    if manual:
        lines += ['## B2. Manual authorities — check each, record in _data/sweep_log.json -> authorities.<id>', '']
        lines += [f"- [ ] {au['name']} (`{au['id']}`) — {au.get('listing', '')} — {au.get('notes', '')}"
                  for au in manual]
        lines.append('')
    lines += ['## C. Arabic web searches (run each)', '']
    for month in sorted({since[:7], until[:7]}):
        year, mm = month.split('-')
        ar = MONTH_NAMES.get(mm, mm)
        lines += [f'- [ ] `"تعميم" "هيئة السوق المالية" {ar} {year}`',
                  f'- [ ] `"تعميم" "وزارة العدل" OR "المجلس الأعلى للقضاء" {ar} {year} السعودية`',
                  f'- [ ] `"تعميم" "الهيئة العامة للغذاء والدواء" {ar} {year}`',
                  f'- [ ] `"تعميم" "هيئة الزكاة والضريبة والجمارك" OR "الجمارك" {ar} {year}`',
                  f'- [ ] `"تعميم" السعودية {ar} {year} "للعمل بموجبه" OR "للاطلاع والعمل"`']
    lines += ['', '## D. Already archived in this window (do not duplicate)', '']
    lines += [f"- {it['greg']} | {it['id']} | {it['entity']} | {it['title'][:90]}" for it in items]
    lines += ['', '## E. Definition of done', '',
              '- every Friday above checked and recorded in `_data/uqn_issues.json`',
              '- `python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py` prints `RESULT: 0 gap(s)`',
              '- `inspect_websites.py` report generated; failed sites have dated fallbacks in `_data/sweep_log.json`',
              '- `coverage_audit.py` prints `CLEAN` (0 gaps, 0 orphans) and regenerates `docs/COVERAGE.md`',
              '- `verify.py` prints `OK`; `selftest.py` passes; manual checks recorded in `_data/sweep_log.json`',
              '- README counts + docs updated; server restarted if running; `git add -A && git commit`',
              '- schedule `monitor.py` (see docs/how-to-monitor.md)']
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / 'SWEEP.md'
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return out


def main() -> None:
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

    repo = Path(a.repo)
    cache = Path(a.cache).resolve()
    win = window_config(a)
    save_json(repo / '_data/window.json', win)
    print('window.json updated:', win)

    core, audits = pipeline(a, repo, cache)
    for n, step in enumerate(core, 1):
        run_step(f'{n}/{len(core)} {step.title}', step)

    sweep = write_sweep(cache, a.since, a.until, win['recent_start'], repo)
    print('\nSWEEP checklist written to', sweep)

    if not a.no_audit:
        codes = [run_step(f'audit {n}/{len(audits)} {step.title}', step)
                 for n, step in enumerate(audits, 1)]
        if any(codes):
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
