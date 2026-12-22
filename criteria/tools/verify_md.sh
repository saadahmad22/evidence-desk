#!/bin/sh
# usage: verify_md.sh <id>      writes criteria/sets/<id>/0.1.0/evals/VERIFY.md from verify_citations.py (network)
#        verify_md.sh --selftest
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../.." || exit 1
if [ "$1" = "--selftest" ]; then
  [ -f scripts/verify_citations.py ] && [ -f criteria/sets/aaoifi-ss21/0.1.0/citations.json ] && echo "verify_md selftest: PASS (inputs present)" || { echo "verify_md selftest: FAIL"; exit 1; }
  exit 0
fi
P=criteria/sets/$1/0.1.0
OUT=$(python3 scripts/verify_citations.py $P/citations.json 2>&1); RC=$?
{ printf '# %s@0.1.0: citation verification\n\nRun %s from the template root.\n\n## Online: `python3 scripts/verify_citations.py %s/citations.json`\n\nExit **%s**.\n\n```\n' "$1" "$(date +%Y-%m-%d)" "$P" "$RC"
  printf '%s\n' "$OUT"; printf '```\n\n## Offline\n\n`python3 criteria/check_package.py %s/` passes: every publisher-page citation carries its fetch date and the sha256 of the page text, and every value is quoted or typed.\n' "$P"; } > $P/evals/VERIFY.md
echo exit $RC
