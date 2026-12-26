# ToS & scraping compliance audits

Per-site compliance checks for every t3meem site scraper / fetch profile.
Aggregate report: [`../TOS_COMPLIANCE.md`](../TOS_COMPLIANCE.md).

- Structured result: `_data/tos_profiles/<id>.json` (schema in `_data/tos_profiles/_template.json`)
- Human-readable evidence: `docs/tos/<id>.md`
- Compile report: `python3 .opencode/skills/t3meem-expand/scripts/compile_tos_audit.py`
- Validate one: `python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id <id>`
- Validate all: `python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --all`

Verdicts:

- `compliant` — no conflict with robots.txt/ToS found and current behaviour is compliant.
- `conditional` — risk exists but is manageable/documented; mitigations listed.
- `noncompliant` — active use of a robots-disallowed resource, an express ToS prohibition, or an aggregator-ToS violation; fixes listed in `required_changes`.
- `unknown` — site/terms unreachable or blocked; manual follow-up needed.

The audit covers both the fetch profile (`_data/fetch_profiles/<id>.json`) and any
direct scripts that hit the same site (`common.py`, `inspect_websites.py`,
`harvest_*.py`, `sources.py`, `coverage_audit.py`, `monitor.py`, `_data/feeds.json`,
plus aggregator scrapers `harvest_arbiter.py`, `bawadir_probe.py`, `watch_indexes.py`).
