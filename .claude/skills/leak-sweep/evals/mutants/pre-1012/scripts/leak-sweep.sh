#!/usr/bin/env bash
# leak-sweep.sh [dir] — sweeps for YOUR identifying data, listed in .leak-patterns (gitignored in the template,
# committed in a private fork; see .leak-patterns.example).
# Sections: [scope] private_fork: true|false · [tickers] case-sensitive · [names] case-insensitive · [exempt] file::pattern
#
# SCOPE. In a private fork the operator's own data files are SUPPOSED to hold positions, so sweeping them
# with the operator's own patterns can never print CLEAN. With `private_fork: true` those files — a fixed
# list below, not operator-editable — are skipped, and the sweep guards everything that could be mirrored
# or upstreamed: REFERENCE/, PROMPTS/, RUNNERS/, skills, examples. With `private_fork: false` (a public
# repo, or a tree being prepared for one) EVERYTHING is swept.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; DIR="${1:-$ROOT}"; PF="$ROOT/.leak-patterns"
[ -f "$PF" ] || { echo "NO .leak-patterns — cannot sweep. Copy .leak-patterns.example and fill it (or run /onboard)."; exit 3; }
sec(){ awk -v s="[$1]" '$0==s{f=1;next} /^\[/{f=0} f && !/^[[:space:]]*(#|$)/' "$PF"; }
T="$(sec tickers | paste -sd'|' -)"; N="$(sec names | paste -sd'|' -)"
PRIV="$(sec scope | grep -E '^private_fork:' | awk '{print $2}' | tr 'A-Z' 'a-z')"
# the private-fork data set — hard-coded on purpose
DATA_RE='^\./(INPUTS/(portfolio|standard|sources)\.md|LEDGER/[^/]+\.md|OPERATOR\.md|TESTS/RUN_[^/]+\.md|REFERENCE/(lookthrough|standard_research|discovery)_[^/]+\.md|RUNNERS/routines\.json|\.leak-patterns)$'
cd "$DIR" || exit 1
INC=(--include='*.md' --include='*.json' --include='*.sh' --include='*.txt' --include='*.yaml')
raw=""
[ -n "$T" ] && raw="$raw$(grep -rnE  "${INC[@]}" "\b(${T})\b" . 2>/dev/null | grep -v '/\.git/')"$'\n'
[ -n "$N" ] && raw="$raw$(grep -rniE "${INC[@]}" "\b(${N})\b" . 2>/dev/null | grep -v '/\.git/')"$'\n'
hits="$(printf '%s' "$raw" | grep -v '^$' | sort -u || true)"
skipped=0
if [ "$PRIV" = "true" ]; then
  before="$(printf '%s\n' "$hits" | grep -c . || true)"
  hits="$(printf '%s\n' "$hits" | awk -v re="$DATA_RE" '{ f=$0; sub(/:[0-9]+:.*/,"",f); if (f !~ re) print }' || true)"
  after="$(printf '%s\n' "$hits" | grep -c . || true)"; skipped=$((before-after))
fi
while IFS= read -r line; do [ -z "$line" ] && continue; f="${line%%::*}"; p="${line#*::}"
  [ "$f" = "." ] && { echo "REFUSED: whole-file exemption '::.' silences the guard for the files that hold positions"; exit 4; }
  [ "$p" = "." ] && { echo "REFUSED: exempting every pattern in '$f' silences the guard"; exit 4; }
  hits="$(printf '%s\n' "$hits" | grep -viE "^\./?[^:]*(${f})[^:]*:[0-9]+:.*(${p})" || true)"; done < <(sec exempt)
hits="$(printf '%s\n' "$hits" | grep -v '^$' || true)"
if [ -z "$hits" ]; then
  [ "$PRIV" = "true" ] && echo "CLEAN: $DIR  (private-fork scope: $skipped hit(s) in the operator's own data files not swept)" || echo "CLEAN: $DIR  (full scope)"; exit 0; fi
echo "$hits"; echo; echo "$(printf '%s\n' "$hits" | grep -c .) hit(s) in files that could be mirrored or upstreamed — these match YOUR .leak-patterns. Fix, or add an [exempt] file::pattern line for a verified false positive."
[ "$PRIV" = "true" ] && echo "(private-fork scope: $skipped hit(s) in your own data files were not swept — that is by design)"; exit 1
