#!/usr/bin/env python3
"""Validate the t3meem archive after rebuild / jekyll build.

Usage: python3 verify.py [--repo PATH] [--json]

Checks:
  * all JSON files under _data/ and assets/data/ parse;
  * every item is inside the window with valid ISO dates, unique ids, kebab-case id,
    required fields and at least one existing local original;
  * built _site/index.html (if present) renders the same number of cards, all local links resolve
    and _site/assets/data/circulars.json matches _data/circulars.json;
  * assets/data/circulars.json matches _data/circulars.json;
  * overrides.json only references known item ids;
  * reports unreferenced files in assets/;
  * authorities.json: unique ids; every manual authority has a fresh dated sweep OR a fresh
    healthy automated website inspection with no pending candidates; every auto/aggregator
    authority references ledger sources present in coverage.json;
  * inspection_state.json (if present): known authority ids and well-formed status/date fields.

Exit codes: 0 = OK; 1 = at least one FAIL (WARN is advisory).
With ``--json`` stdout contains only the machine-readable report (same exit code).
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import inspection_fresh, load_json, valid_iso

REPO_DEFAULT = str(Path(__file__).resolve().parents[4])
ID_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')


def baseurl(cfg_text: str) -> str:
    """Return baseurl from _config.yml ('' when unset)."""
    m = re.search(r'^baseurl:\s*["\']?([^"\'\s#]*)', cfg_text, re.M)
    return m.group(1).rstrip('/') if m else ''


def check_built_site(repo: Path, items: list[dict], fail) -> None:
    """Check the Jekyll build: card count, /assets/ links and the published JSON copy."""
    site = repo / '_site/index.html'
    if not site.exists():
        return
    h = site.read_text(encoding='utf-8')
    cards = len(re.findall(r'<div class="item"', h))
    if cards != len(items):
        fail(f'built page has {cards} cards, expected {len(items)}')
    prefix = baseurl((repo / '_config.yml').read_text(encoding='utf-8'))
    for link in set(re.findall(r'href="(' + re.escape(prefix) + r'/assets/[^"]+)"', h)):
        if not (repo / '_site' / link[len(prefix):].lstrip('/')).exists():
            fail(f'broken built link: {link}')
    pub_site = repo / '_site/assets/data/circulars.json'
    if pub_site.exists() and load_json(pub_site, None) != items:
        fail('_site/assets/data/circulars.json out of sync (run rebuild.py + jekyll build)')


def check_authorities(repo: Path, win: dict, fail, lines: list[str]) -> dict | None:
    """Validate the authority registry against sweep_log, inspection_state and coverage."""
    ap_ = repo / '_data/authorities.json'
    if not ap_.exists():
        return None
    auths = load_json(ap_, []) or []
    aids = [x['id'] for x in auths]
    if len(aids) != len(set(aids)):
        fail('duplicate authority ids')
    swa = (load_json(repo / '_data/sweep_log.json', {}) or {}).get('authorities') or {}
    ins_doc = load_json(repo / '_data/inspection_state.json', {}) or {}
    ins = ins_doc.get('authorities') or {}
    if ins:
        unknown_auth = sorted(set(ins) - set(aids))
        if unknown_auth:
            fail(f'inspection_state references unknown authorities: {unknown_auth}')
        for aid, entry in ins.items():
            if not isinstance(entry, dict):
                fail(f'inspection_state entry is not an object: {aid}')
                continue
            if entry.get('status') not in ('ok', 'failed', 'skipped', None):
                fail(f'inspection_state bad status: {aid} {entry.get("status")}')
            if entry.get('status') == 'ok':
                if not valid_iso(entry.get('date')) or not isinstance(entry.get('keys'), list):
                    fail(f'inspection_state ok entry missing date/keys: {aid}')
    manual = [x for x in auths if x.get('method') == 'manual' and x.get('ledger') is not False]
    for x in manual:
        e = swa.get(x['id']) or {}
        manual_fresh = (e.get('checked') or '') >= win['collected']
        auto_fresh = inspection_fresh(ins.get(x['id']), win['collected'])
        if not manual_fresh and not auto_fresh:
            if e:
                ins_e = ins.get(x['id']) or {}
                fail('stale manual authority sweep and no fresh automated inspection: '
                     f'{x["id"]} {e.get("checked")} {ins_e.get("status") or "uninspected"} '
                     f'{ins_e.get("error") or ""}')
            else:
                fail(f'manual authority without sweep_log entry or fresh automated inspection: {x["id"]}')
    cp = repo / '_data/coverage.json'
    if cp.exists():
        led = {s_['id'] for s_ in (load_json(cp, {}) or {}).get('sources', [])}
        for x in auths:
            if x.get('method') in ('auto', 'aggregator'):
                miss = [c for c in x.get('coverage_sources', []) if c not in led]
                if miss:
                    fail(f'authority references unknown ledger source: {x["id"]} {miss}')
    stats = dict(
        total=len(auths), manual=len(manual),
        fresh_manual=sum(1 for x in manual
                         if ((swa.get(x['id']) or {}).get('checked') or '') >= win['collected']),
        fresh_auto=sum(1 for x in manual if inspection_fresh(ins.get(x['id']), win['collected'])),
        auto_aggregator=sum(1 for x in auths if x.get('method') in ('auto', 'aggregator')),
    )
    lines.append(f"authorities: {stats['total']} total | {stats['manual']} manual "
                 f"(fresh sweep_log: {stats['fresh_manual']}, fresh automated: {stats['fresh_auto']}) | "
                 f"{stats['auto_aggregator']} auto/aggregator")
    return stats


def verify(repo: Path) -> dict:
    """Run every check and return a structured report with ordered output lines."""
    lines: list[str] = []
    fails: list[str] = []
    warns: list[str] = []

    def fail(msg: str) -> None:
        fails.append(msg)
        lines.append('FAIL ' + msg)

    def warn(msg: str) -> None:
        warns.append(msg)
        lines.append('WARN ' + msg)

    # 0) every JSON data file must parse
    for pattern in ('_data/*.json', 'assets/data/*.json'):
        for fp in sorted(glob.glob(str(repo / pattern))):
            try:
                with open(fp, encoding='utf-8') as fh:
                    json.load(fh)
            except Exception as e:
                fail(f'invalid JSON: {Path(fp).relative_to(repo).as_posix()} {e}')

    win = load_json(repo / '_data/window.json', {})
    items = load_json(repo / '_data/circulars.json', [])
    recent_label = win.get('recent_label_ar', 'آخر أسبوعين')
    other_label = win.get('other_label_ar', 'آخر 3 أشهر')

    ids = [i['id'] for i in items]
    if len(ids) != len(set(ids)):
        fail('duplicate ids')
    out_of_window = [i['id'] for i in items if not i.get('greg') or not (win['since'] <= i['greg'] <= win['until'])]
    if out_of_window:
        fail(f'out-of-window: {out_of_window}')

    used = set()
    for i in items:
        if not ID_RE.match(i.get('id') or ''):
            fail(f'bad id (expected kebab-case): {i.get("id")}')
        if not valid_iso(i.get('greg')):
            fail(f'bad greg date: {i.get("id")} {i.get("greg")}')
        if i.get('hijri') and not valid_iso(i['hijri']):
            fail(f'bad hijri date: {i.get("id")} {i.get("hijri")}')
        if not (i.get('title') or '').strip() or not (i.get('kind') or '').strip() or not (i.get('entity') or '').strip():
            fail(f'missing title/kind/entity: {i.get("id")}')
        if i.get('source') and not str(i['source']).startswith(('http://', 'https://')):
            fail(f'source is not a URL: {i.get("id")} {i["source"]}')
        if i.get('window') not in (recent_label, other_label):
            fail(f'bad window label: {i.get("id")} {i.get("window")}')

    ovp = repo / '_data/overrides.json'
    if ovp.exists():
        unknown = [k for k in (load_json(ovp, {}) or {}) if k not in ids]
        if unknown:
            fail(f'overrides.json references unknown ids: {unknown}')

    for i in items:
        if not i.get('pdf') and not i.get('html') and not i.get('img'):
            if not (i.get('link_only') and str(i.get('source') or '').startswith(('http://', 'https://'))):
                fail(f'no local original: {i["id"]}')
        for k in ('pdf', 'html', 'img'):
            p = i.get(k)
            if p:
                used.add(p.lstrip('/'))
                if not (repo / p.lstrip('/')).exists():
                    fail(f'missing file: {i["id"]} {p}')

    pub = repo / 'assets/data/circulars.json'
    if not pub.exists() or load_json(pub) != items:
        fail('assets/data/circulars.json out of sync (run rebuild.py)')

    check_built_site(repo, items, fail)

    allfiles = {Path(p).relative_to(repo).as_posix()
                for p in glob.glob(str(repo / 'assets/*/*')) if Path(p).is_file()}
    unref = sorted(allfiles - used - {'assets/data/circulars.json'})
    if unref:
        warn(f'unreferenced assets: {unref}')

    authority_stats = check_authorities(repo, win, fail, lines)

    counts = dict(
        items=len(items),
        pdf=sum(1 for i in items if i['pdf']),
        html=sum(1 for i in items if i['html']),
        img=sum(1 for i in items if i.get('img')),
        recent=sum(1 for i in items if i.get('window') == recent_label),
    )
    ok = not fails
    lines.append(f"{'OK' if ok else 'FAILED'}: {counts['items']} items | pdf {counts['pdf']} | "
                 f"html {counts['html']} | img {counts['img']} | recent {counts['recent']}")
    return dict(ok=ok, items=counts['items'], counts=counts, fails=fails,
                warnings=warns, lines=lines, authorities=authority_stats)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--json', action='store_true', help='print the report as JSON only')
    a = ap.parse_args()
    res = verify(Path(a.repo))
    if a.json:
        print(json.dumps({k: res[k] for k in ('ok', 'items', 'counts', 'fails', 'warnings', 'authorities')},
                         ensure_ascii=False, indent=1))
    else:
        print('\n'.join(res['lines']))
    sys.exit(0 if res['ok'] else 1)


if __name__ == '__main__':
    main()
