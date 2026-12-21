#!/usr/bin/env bash
# PostToolUse (Write|Edit) on LEDGER/last_run.md: the compounding patch must carry its required keys, must
# carry pending_prs (the only surfacing mechanism), and must NOT carry a signals: block (W-only register —
# the one time signals lived here, two other letters erased them). Exit 2 = the model is told and must fix.
IN="$(cat)"
fp="$(printf '%s' "$IN" | sed -n 's/.*"file_path"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)"
case "$fp" in *LEDGER/last_run.md) ;; *) exit 0;; esac
f="$fp"; [ -f "$f" ] || f="${CLAUDE_PROJECT_DIR:-.}/$fp"; [ -f "$f" ] || exit 0
missing=""
for k in run_id run_usable pending_prs; do grep -qE "^[[:space:]]*${k}:" "$f" || missing="$missing $k"; done
bad=""
grep -qE '^[[:space:]]*signals:' "$f" && bad="$bad signals:(W-only — belongs in LEDGER/signals.md)"
grep -qE '^[[:space:]]*(targets|allocation|allocation_rules):' "$f" && bad="$bad allocation(Q-only — belongs in LEDGER/allocation_rules.md)"
n="$(grep -c '^run_id:' "$f" || true)"; [ "${n:-0}" -gt 1 ] && bad="$bad multiple-run_id(retained a prior patch — this file carries ONE patch)"
# The sourced-rate is derived, never asserted (PROMPTS/_CORE.md §B8): (e_tagged + ledger + calc) / cells, every number carrying
# its own tag. A deep-dive run in the reference system stated a rate about fifteen points high by adding cells of a category the
# contract does not define ("row-sourced": one tag for a whole table row). This refuses the patch and names the arithmetic.
dq="$(grep -m1 -E '^[[:space:]]*data_quality:' "$f")"
if [ -n "$dq" ]; then
  m="$(printf '%s' "$dq" | python3 -c '
import re, sys
d = sys.stdin.read()
g = lambda k: (lambda m: int(m.group(1)) if m else 0)(re.search(r"\b" + k + r":\s*(\d+)", d))
c, t = g("cells"), g("e_tagged") + g("ledger") + g("calc")
m = re.search(r"\brate:\s*\"?(\d{1,3}(?:\.\d+)?)%", d)
if c and m:
    st = m.group(1); dec = len(st.split(".")[1]) if "." in st else 0
    if abs(100 * t / c - float(st)) > max(10 ** -dec, 0.05):
        print(f"data_quality-rate({st}% is not (e_tagged+ledger+calc)/cells = {t}/{c} = {100 * t / c:.1f}% — only per-number E, LEDGER and CALC tags count, PROMPTS/_CORE.md B8)")
' 2>/dev/null)"
  [ -n "$m" ] && bad="$bad $m"
fi
[ -z "$missing" ] && [ -z "$bad" ] && exit 0
echo "PATCH REJECTED by .claude/hooks/validate-patch.sh — LEDGER/last_run.md:" >&2
[ -n "$missing" ] && echo "  missing required keys:$missing" >&2
[ -n "$bad" ] && echo "  must not contain:$bad" >&2
echo "  Fix the file before continuing. The next run compounds off this; a malformed patch is a malformed week." >&2
exit 2
