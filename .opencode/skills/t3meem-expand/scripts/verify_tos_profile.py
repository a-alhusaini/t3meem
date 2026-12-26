#!/usr/bin/env python3
"""Validate a per-authority Terms-of-Service / robots compliance audit.

Each site scraper gets two files:
    _data/tos_profiles/<id>.json   structured audit result
    docs/tos/<id>.md               human-readable evidence and reasoning

Usage:
    python3 verify_tos_profile.py --repo PATH --id cma
    python3 verify_tos_profile.py --repo PATH --all [--json]

The validator is offline and structural; it does not re-fetch the sites.  It
enforces the schema, minimum evidence, and that a robots-disallowed component
can never be marked ``compliant``.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VERDICTS = {'compliant', 'conditional', 'noncompliant', 'unknown'}
ROBOTS_STATES = {'allowed', 'disallowed', 'partial', 'unreachable', 'not-applicable'}
SEVERITIES = {'none', 'low', 'medium', 'high'}
DOC_MIN_CHARS = 300
SUMMARY_MIN_CHARS = 25


def _load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        return exc


def validate(repo: Path, aid: str) -> list[str]:
    errs: list[str] = []
    prof_path = repo / '_data' / 'tos_profiles' / f'{aid}.json'
    doc_path = repo / 'docs' / 'tos' / f'{aid}.md'

    if not prof_path.exists():
        errs.append(f'missing audit JSON: {prof_path.relative_to(repo)}')
    else:
        data = _load_json(prof_path)
        if isinstance(data, Exception):
            errs.append(f'audit JSON is not valid JSON: {data}')
            data = None
        if data is not None:
            if not isinstance(data, dict):
                errs.append('audit JSON must be an object')
                data = None
        if data is not None:
            if data.get('id') != aid:
                errs.append(f'id must equal {aid!r}, got {data.get("id")!r}')
            if not isinstance(data.get('authority'), str) or not data['authority'].strip():
                errs.append('authority must be a non-empty string')
            audited = str(data.get('audited') or '')
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', audited):
                errs.append('audited must be YYYY-MM-DD')
            verdict = data.get('verdict')
            if verdict not in VERDICTS:
                errs.append(f'verdict must be one of {sorted(VERDICTS)}, got {verdict!r}')
            summary = data.get('summary')
            if not isinstance(summary, str) or len(summary.strip()) < SUMMARY_MIN_CHARS:
                errs.append(f'summary must be a string >= {SUMMARY_MIN_CHARS} chars')
            comps = data.get('components')
            if not isinstance(comps, list) or not comps:
                errs.append('components must be a non-empty list')
                comps = []
            any_disallowed = False
            for i, c in enumerate(comps):
                p = f'components[{i}]'
                if not isinstance(c, dict):
                    errs.append(f'{p} must be an object')
                    continue
                if not isinstance(c.get('name'), str) or not c['name'].strip():
                    errs.append(f'{p}.name must be non-empty')
                urls = c.get('urls')
                if not isinstance(urls, list) or not all(isinstance(u, str) for u in urls):
                    errs.append(f'{p}.urls must be a list of strings')
                elif not urls:
                    errs.append(f'{p}.urls must contain at least one URL')
                robots = c.get('robots')
                if robots not in ROBOTS_STATES:
                    errs.append(f'{p}.robots must be one of {sorted(ROBOTS_STATES)}')
                if robots == 'disallowed':
                    any_disallowed = True
                ev = c.get('robots_evidence')
                if not isinstance(ev, str) or len(ev.strip()) < 5:
                    errs.append(f'{p}.robots_evidence must describe the robots.txt result (>=5 chars)')
                cd = c.get('crawl_delay_seconds')
                if cd is not None and not (isinstance(cd, (int, float)) and cd >= 0):
                    errs.append(f'{p}.crawl_delay_seconds must be null or a non-negative number')
                tu = c.get('terms_urls')
                if not isinstance(tu, list) or not all(isinstance(u, str) for u in tu):
                    errs.append(f'{p}.terms_urls must be a list of strings')
                elif any(not u.startswith(('http://', 'https://')) for u in tu):
                    errs.append(f'{p}.terms_urls entries must be absolute http(s) URLs')
                tf = c.get('terms_findings')
                if not isinstance(tf, str) or len(tf.strip()) < 10:
                    errs.append(f'{p}.terms_findings must quote or explain the terms check (>=10 chars)')
                issues = c.get('issues')
                if not isinstance(issues, list) or not all(isinstance(x, str) for x in issues):
                    errs.append(f'{p}.issues must be a list of strings')
                sev = c.get('severity')
                if sev not in SEVERITIES:
                    errs.append(f'{p}.severity must be one of {sorted(SEVERITIES)}')
            if any_disallowed and verdict == 'compliant':
                errs.append('a robots-disallowed component cannot have verdict=compliant')
            for key in ('findings', 'required_changes', 'mitigations'):
                v = data.get(key)
                if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                    errs.append(f'{key} must be a list of strings')
            if verdict == 'noncompliant' and not (data.get('required_changes') or []):
                errs.append('noncompliant verdict requires non-empty required_changes')
            if verdict == 'compliant' and (data.get('required_changes') or []):
                errs.append('compliant verdict must have empty required_changes')
            if verdict == 'conditional' and not ((data.get('required_changes') or []) or
                                                 (data.get('mitigations') or [])):
                errs.append('conditional verdict requires mitigations or required_changes')
            evidence = data.get('evidence')
            if not isinstance(evidence, list) or not evidence:
                errs.append('evidence must be a non-empty list')
            else:
                for j, e in enumerate(evidence):
                    p = f'evidence[{j}]'
                    if not isinstance(e, dict):
                        errs.append(f'{p} must be an object')
                        continue
                    u = e.get('url')
                    if not isinstance(u, str) or not u.startswith(('http://', 'https://')):
                        errs.append(f'{p}.url must be an absolute http(s) URL')
                    q = e.get('quote') or e.get('note') or e.get('detail') or ''
                    if not isinstance(q, str) or len(q.strip()) < 5:
                        errs.append(f'{p} must include quote/note/detail (>=5 chars)')

    if not doc_path.exists():
        errs.append(f'missing audit doc: {doc_path.relative_to(repo)}')
    else:
        text = doc_path.read_text(encoding='utf-8')
        if len(text.strip()) < DOC_MIN_CHARS:
            errs.append(f'documentation too short ({len(text.strip())} chars, need {DOC_MIN_CHARS})')
        if 'verify_tos_profile.py' not in text:
            errs.append('documentation must include the verify_tos_profile.py proof command')
        if not re.search(r'##\s+(Evidence|Verdict|الأدلة|الحكم)', text, re.I):
            errs.append('documentation must include Evidence and Verdict sections')
        if aid not in text:
            errs.append(f'documentation must mention authority id {aid!r}')
    return errs


def main() -> None:
    ap = argparse.ArgumentParser(description='Validate t3meem per-authority ToS/robots audit files.')
    ap.add_argument('--repo', default=str(Path(__file__).resolve().parents[4]))
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--id')
    g.add_argument('--all', action='store_true')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    repo = Path(a.repo)
    if a.id:
        ids = [a.id]
    else:
        ids = sorted(p.stem for p in (repo / '_data' / 'tos_profiles').glob('*.json')
                     if p.stem != '_template')
    results = []
    for aid in ids:
        errs = validate(repo, aid)
        results.append(dict(id=aid, ok=not errs, errors=errs))
    if a.json:
        print(json.dumps(results, ensure_ascii=False, indent=1))
    else:
        for r in results:
            if r['ok']:
                print(f'OK   {r["id"]}')
            else:
                print(f'FAIL {r["id"]}')
                for e in r['errors']:
                    print(f'     - {e}')
    sys.exit(0 if all(r['ok'] for r in results) else 1)


if __name__ == '__main__':
    main()
