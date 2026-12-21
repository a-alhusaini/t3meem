#!/usr/bin/env python3
"""Automatic cycle runner for t3meem — the end of a cycle triggers the next one with NO approval.

Loop (until cycle 100, or an `ops/STOP` file exists, or --max-cycles reached):
  1. pick the next job from the rotation (direct harvesters + auto-ingest + window roll)
  2. execute it (subprocess, failures logged and non-fatal)
  3. whole-project reconciliation: rebuild, jekyll build, verify, coverage_audit, reconcile, gen docs, monitor(no fail)
  4. update `_data/cycle.json`, git commit anything changed
  5. immediately start the next cycle

Usage:
    python3 cycle_runner.py [--repo PATH] [--sleep 3] [--max-cycles 0=until 100]
    touch ops/STOP   # graceful stop after the current cycle
Log: /tmp/t3meem-cycle-runner.log (also pass --log FILE)
"""
import argparse, datetime, json, os, subprocess, sys, time
from pathlib import Path

DEFAULT_REPO = Path(__file__).resolve().parents[4]
JOB_ORDER = ['arbiter', 'mt', 'mawani', 'ia', 'roll', 'feeds', 'bawadir', 'rufof']


def run(cmd, cwd, timeout=600):
    try:
        r = subprocess.run([str(c) for c in cmd], cwd=str(cwd), capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout or '') + (r.stderr or '')
    except Exception as e:
        return 1, f'ERROR {e}'


def log(msg, logf):
    line = f'[{datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {msg}'
    print(line, flush=True)
    if logf:
        with open(logf, 'a', encoding='utf-8') as fh:
            fh.write(line + '\n')


def do_job(job, repo, S, logf):
    """Execute one cycle job. Returns a short summary string."""
    if job == 'arbiter':
        run([sys.executable, S / 'harvest_arbiter.py', '--refresh'], repo, 600)
        w = json.load(open(repo / '_data/window.json', encoding='utf-8'))
        run([sys.executable, S / 'sync_originals.py', '--repo', repo, '--since', w['since'], '--until', w['until']], repo, 600)
        rc, out = run([sys.executable, S / 'update_arbiter_data.py', '--repo', repo], repo, 120)
        return 'arbiter refresh + originals sync: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'mt':
        rc, out = run([sys.executable, S / 'auto_ingest.py', '--source', 'mt', '--repo', repo], repo, 300)
        return 'MT auto-ingest: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'mawani':
        rc, out = run([sys.executable, S / 'auto_ingest.py', '--source', 'mawani', '--repo', repo], repo, 300)
        return 'Mawani auto-ingest: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'ia':
        rc, out = run([sys.executable, S / 'auto_ingest.py', '--source', 'ia', '--repo', repo], repo, 300)
        return 'IA auto-ingest: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'feeds':
        rc, out = run([sys.executable, S / 'harvest_feeds.py', '--repo', repo, '--save'], repo, 180)
        return 'feeds: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'bawadir':
        rc, out = run([sys.executable, S / 'bawadir_probe.py', '--repo', repo], repo, 600)
        return 'bawadir probe: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'rufof':
        rc, out = run([sys.executable, S / 'watch_indexes.py', '--repo', repo], repo, 300)
        return 'rufof watcher: ' + (out.strip().splitlines()[-1] if out.strip() else '')
    if job == 'roll':
        wp = repo / '_data/window.json'
        w = json.load(open(wp, encoding='utf-8'))
        today = datetime.date.today().isoformat()
        if today > w['until']:
            w['until'] = today
            json.dump(w, open(wp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            return f'window rolled: until -> {today} (collected stays {w["collected"]})'
        return f'window unchanged (until={w["until"]})'
    return 'unknown job'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=str(DEFAULT_REPO))
    ap.add_argument('--sleep', type=float, default=3.0)
    ap.add_argument('--max-cycles', type=int, default=0)
    ap.add_argument('--log', default='/tmp/t3meem-cycle-runner.log')
    ap.add_argument('--once', action='store_true')
    a = ap.parse_args()
    repo = Path(a.repo)
    S = repo / '.opencode/skills/t3meem-expand/scripts'
    cyc_p = repo / '_data/cycle.json'
    logf = a.log
    # git identity (local)
    run(['git', 'config', 'user.name', 't3meem cycle bot'], repo)
    run(['git', 'config', 'user.email', 'cycles@t3meem.local'], repo)

    done = 0
    while True:
        if (repo / 'ops/STOP').exists():
            log('ops/STOP present — stopping runner', logf); break
        cyc = json.load(open(cyc_p, encoding='utf-8')) if cyc_p.exists() else {'cycle': 0, 'next': 1}
        n = int(cyc.get('next') or (int(cyc.get('cycle', 0)) + 1))
        if n > 100:
            log(f'cycle {n} > 100 — runner finished', logf); break
        if a.max_cycles and done >= a.max_cycles:
            log(f'max-cycles reached ({done}) — stopping', logf); break
        job = JOB_ORDER[(n - 22) % len(JOB_ORDER)] if n >= 22 else JOB_ORDER[0]
        log(f'--- CYCLE {n} START (job: {job}) ---', logf)
        summary = do_job(job, repo, S, logf)
        log(f'job result: {summary[:300]}', logf)

        # whole-project reconciliation at the end of the cycle
        steps = [
            ('rebuild', [sys.executable, S / 'rebuild.py', '--repo', repo]),
            ('gen-authorities', [sys.executable, S / 'gen_authorities_doc.py', '--repo', repo]),
            ('verify', [sys.executable, S / 'verify.py', '--repo', repo]),
            ('coverage', [sys.executable, S / 'coverage_audit.py', '--repo', repo]),
            ('reconcile', [sys.executable, S / 'reconcile.py', '--repo', repo]),
        ]
        ok = True
        for name, cmd in steps:
            rc, out = run(cmd, repo, 600)
            tail = out.strip().splitlines()[-1] if out.strip() else ''
            if rc != 0 and name in ('verify', 'coverage', 'reconcile'):
                ok = False
                log(f'  [{name}] rc={rc} :: {tail[:240]}', logf)
            else:
                log(f'  [{name}] {tail[:160]}', logf)
        rc, out = run(['jekyll', 'build', '-d', '_site', '-q'], repo, 300)
        if rc != 0:
            log(f'  [jekyll] rc={rc} {out.strip()[:160]}', logf)
        # monitor (non-fatal; it writes docs/INBOX.md)
        rc, out = run([sys.executable, S / 'monitor.py', '--repo', repo], repo, 600)
        tail = out.strip().splitlines()[-1] if out.strip() else ''
        log(f'  [monitor] rc={rc} {tail[:160]}', logf)

        # bump cycle.json & commit
        cyc_p.write_text(json.dumps({'cycle': n, 'last_done': f'cycle {n} [{job}] {summary[:200]}', 'next': n + 1,
                                     'at': datetime.datetime.now().isoformat(timespec='minutes')},
                                    ensure_ascii=False, indent=1), encoding='utf-8')
        st = run(['git', 'status', '--porcelain'], repo)[1].strip()
        if st:
            run(['git', 'add', '-A'], repo)
            msg = f'auto-cycle {n:03d} [{job}]: {summary[:120]}' + ('' if ok else ' (reconcile flagged — see log)')
            run(['git', 'commit', '-qm', msg], repo, 120)
            log(f'  committed cycle {n}', logf)
        else:
            log(f'  no changes in cycle {n}', logf)
        log(f'--- CYCLE {n} END -> auto-triggering cycle {n + 1} ---', logf)
        done += 1
        if a.once:
            break
        time.sleep(a.sleep)


if __name__ == '__main__':
    main()
