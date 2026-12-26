#!/usr/bin/env bash
# t3meem scheduled CI gate: self-tests + rebuild data + site + verify + audit
# + website inspection + coverage ledger + monitor (incl. rufof title watch).
# Exit codes: 0 = clean & nothing new; 1 = failure or pending candidates (see docs/INBOX.md).
set -uo pipefail
cd "$(dirname "$0")" || exit 1
PY=${PYTHON:-python3}
S=.opencode/skills/t3meem-expand/scripts

step() { local name=$1; shift; "$@" || { echo "$name: FAILED"; exit 1; }; }

step compileall "$PY" -m compileall -q "$S"
step selftest "$PY" "$S/selftest.py" >/dev/null
step rebuild "$PY" "$S/rebuild.py"
if command -v jekyll >/dev/null 2>&1; then step jekyll jekyll build -d _site -q; fi
step verify "$PY" "$S/verify.py"
step audit_gaps "$PY" "$S/audit_gaps.py"
if [ "${T3MEEM_INSPECT:-1}" = "1" ]; then step inspect_websites "$PY" "$S/inspect_websites.py"; fi
step coverage_audit "$PY" "$S/coverage_audit.py"

# monitor.py runs watch_indexes once and writes its findings to docs/INBOX.md;
# website inspection already ran above, so skip its second pass over all 96 sites.
args=()
[ "${T3MEEM_INSPECT:-1}" = "1" ] || args+=(--skip-inspect)
[ "${T3MEEM_WATCH:-1}" = "1" ] || args+=(--skip-watch)
if ! "$PY" "$S/monitor.py" "${args[@]}" "$@"; then
  echo "monitor: pending candidates — see docs/INBOX.md"; exit 1
fi
echo "t3meem CI: CLEAN"
