#!/usr/bin/env bash
# harness_case.sh — a hook's (or the harness's own) admission proof (design/modules.md §5 check 2: "scripts and hooks: ...
# harness-selftest.sh's case for the hook"). Usage:
#   bash scripts/harness_case.sh <label>   exit 0 when harness-selftest.sh ran at least one case labelled <label> and none failed
#   bash scripts/harness_case.sh --all     exit 0 when at least one case ran and none failed
# Inside a harness run (HARNESS_LOG set: the harness tees its output there), it reads the cases that run has printed so far,
# so the harness's own module loop never starts a second harness. Outside one, it runs the whole harness now, into a log of
# its own. Never a stored result from an earlier run.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
want="${1:-}"; case "$want" in --all) ;; ''|-*) echo "usage: harness_case.sh <label> | --all   (outside a harness run it starts the whole self-test)"; exit 2;; esac
if [ -n "${HARNESS_LOG:-}" ] && [ -f "$HARNESS_LOG" ]; then log="$HARNESS_LOG"; own=""
else log="$(mktemp)"; own=1; HARNESS_LOG="$log" bash scripts/harness-selftest.sh >/dev/null 2>&1; fi
if [ "$want" = --all ]; then ok=$(grep -c '^  ✓ ' "$log"); bad=$(grep -c '^  ✗ ' "$log")
else ok=$(grep -cF "  ✓ $want " "$log"); bad=$(grep -cF "  ✗ $want " "$log"); fi
[ -n "$own" ] && rm -f "$log"
echo "harness cases for $want: $ok passed, $bad failed"
[ "$ok" -gt 0 ] && [ "$bad" -eq 0 ]
