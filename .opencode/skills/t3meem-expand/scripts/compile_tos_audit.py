#!/usr/bin/env python3
"""Compile per-site ToS audits into docs/TOS_COMPLIANCE.md."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

ORDER = ['noncompliant', 'conditional', 'unknown', 'compliant']


def main() -> None:
    ap = argparse.ArgumentParser(description='Compile t3meem ToS audits into one Markdown report.')
    ap.add_argument('--repo', default=str(Path(__file__).resolve().parents[4]))
    a = ap.parse_args()
    repo = Path(a.repo)
    pdir = repo / '_data' / 'tos_profiles'
    audits = []
    for p in sorted(pdir.glob('*.json')):
        if p.stem == '_template':
            continue
        try:
            d = json.loads(p.read_text(encoding='utf-8'))
        except Exception as exc:
            print('skip', p, exc)
            continue
        if isinstance(d, dict) and d.get('id'):
            audits.append(d)
    counts = Counter(x.get('verdict', 'unknown') for x in audits)
    lines = [
        '# ToS & scraping compliance audit — t3meem site scrapers',
        '',
        f'Audited **{len(audits)}** site scrapers (94 authority fetch profiles + 3 aggregator scrapers: '
        '`arbiter`, `bawadir`, `rufof`) by independent OpenCode subsessions using '
        '`openrouter/deepseek/deepseek-v4.1-flash-1214`.',
        '',
        'Per-site structured results: `_data/tos_profiles/<id>.json` · Individual evidence: '
        '[`docs/tos/<id>.md`](tos/) · Validator: '
        '`.opencode/skills/t3meem-expand/scripts/verify_tos_profile.py`.',
        '',
        '## Summary',
        '',
        '| Verdict | Count |',
        '|---|---:|',
    ]
    for v in ORDER:
        lines.append(f'| {v} | {counts.get(v, 0)} |')
    lines += [
        '',
        '**Definitions:** **compliant** = no conflict found; **conditional** = risk exists and '
        'mitigations/changes are listed; **noncompliant** = active robots.txt or ToS violation '
        'requiring changes; **unknown** = site/terms unreachable.',
        '',
        '## All verdicts',
        '',
        '| id | Authority | Verdict | Summary |',
        '|---|---|---|---|',
    ]
    for v in ORDER:
        for x in sorted([x for x in audits if x.get('verdict') == v], key=lambda x: x.get('id', '')):
            s = (x.get('summary') or '').replace('|', '/').replace('\n', ' ')
            if len(s) > 240:
                s = s[:237] + '…'
            auth = (x.get('authority') or '').replace('|', '/')
            lines.append(f"| [`{x['id']}`](tos/{x['id']}.md) | {auth} | **{v}** | {s} |")
    lines.append('')
    for v, title in [('noncompliant', 'Noncompliant — required changes'),
                     ('conditional', 'Conditional — mitigations / changes'),
                     ('unknown', 'Unknown — manual follow-up')]:
        group = sorted([x for x in audits if x.get('verdict') == v], key=lambda x: x.get('id', ''))
        if not group:
            continue
        lines.append(f'## {title} ({len(group)})')
        lines.append('')
        for x in group:
            lines.append(f"### `{x['id']}` — {x.get('authority', '')}")
            lines.append('')
            lines.append((x.get('summary') or '').strip())
            lines.append('')
            if x.get('required_changes'):
                lines.append('**Required changes:**')
                for c in x['required_changes']:
                    lines.append(f'- {c}')
                lines.append('')
            if x.get('mitigations'):
                lines.append('**Mitigations:**')
                for c in x['mitigations']:
                    lines.append(f'- {c}')
                lines.append('')
            lines.append(f"Details: [`docs/tos/{x['id']}.md`](tos/{x['id']}.md)")
            lines.append('')
    comp = sorted([x for x in audits if x.get('verdict') == 'compliant'], key=lambda x: x.get('id', ''))
    if comp:
        lines.append(f'## Compliant ({len(comp)})')
        lines.append('')
        lines.append(', '.join(f"`{x['id']}`" for x in comp))
        lines.append('')
    out = repo / 'docs' / 'TOS_COMPLIANCE.md'
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'wrote {out} ({len(audits)} audits) counts={dict(counts)}')


if __name__ == '__main__':
    main()
