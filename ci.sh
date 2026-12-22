#!/usr/bin/env bash
# t3meem CI gate: self-tests + rebuild data + site + verify + audit + website inspection
# + coverage ledger + undated-index watcher + monitor.
# Exit codes: 0 = clean & nothing new; 1 = failure or pending candidates (see docs/INBOX.md).
set -uo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
S=.opencode/skills/t3meem-expand/scripts

$PY -m compileall -q "$S" || exit 1
$PY "$S/selftest.py" >/dev/null || { echo "selftest: FAILED"; exit 1; }
$PY "$S/rebuild.py" || exit 1
if command -v jekyll >/dev/null 2>&1; then jekyll build -d _site -q || exit 1; fi
$PY "$S/verify.py" || exit 1
$PY "$S/audit_gaps.py" || exit 1
if [ "${T3MEEM_INSPECT:-1}" = "1" ]; then
  $PY "$S/inspect_websites.py" || { echo "inspect_websites: FAILED"; exit 1; }
fi
$PY "$S/coverage_audit.py" || exit 1
if [ "${T3MEEM_WATCH:-1}" = "1" ]; then
  $PY "$S/watch_indexes.py" || { echo "watch_indexes: new rufof titles — see output/INBOX"; exit 1; }
fi
$PY "$S/monitor.py" "$@" || { echo "monitor: pending candidates — see docs/INBOX.md"; exit 1; }
echo "t3meem CI: CLEAN"
