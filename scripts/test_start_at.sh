#!/bin/sh
# Tests for start_at.sh, with a mutant that must fail (a version that skips the wait).
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
# TSH is the shell the script under test runs under (default sh; run this test again with TSH=/bin/dash).
TSH=${TSH:-sh}
# A clock shim: only `date +%s` is changed. $T/sd/mode: fail (exits 1, no output), x (prints x), empty (prints nothing), big (20 digits, past what the shell compares), failsmall and failbig (print 1000 or a number past any target, but exit 1), neg (-5), zeros (0005); $T/sd/fixed: reads exactly that epoch.
SHIMS=$T/shim; mkdir "$SHIMS"; REAL_DATE=$(command -v date)
printf '%s\n' '#!/bin/sh' 'if [ "$1" = "+%s" ]; then' '  [ -f "$SHIM_DIR/fixed" ] && { cat "$SHIM_DIR/fixed"; exit 0; }' '  if [ -f "$SHIM_DIR/mode" ]; then case $(cat "$SHIM_DIR/mode") in fail) exit 1;; x) echo x; exit 0;; empty) exit 0;; big) echo 99999999999999999999; exit 0;; failsmall) echo 1000; exit 1;; failbig) echo 9999999999; exit 1;; neg) echo -5; exit 0;; zeros) echo 0005; exit 0;; esac; fi' 'fi' 'exec "$REAL_DATE" "$@"' > "$SHIMS/date"; chmod +x "$SHIMS/date"
shimmed() { SHIM_DIR="$T/sd" REAL_DATE="$REAL_DATE" PATH="$SHIMS:$PATH" "$@"; }
fail=0
# await PID SECONDS: wait for a background test run, but never longer than the limit; a run still alive then is killed (children first)
# and counts as a failed case (return 124), so a hung script fails its case instead of hanging the whole harness.
# It looks ten times a second.
await() { bp=$1; lim=$2; i=0; while kill -0 "$bp" 2>/dev/null && [ $i -lt $((lim*10)) ]; do sleep 0.1; i=$((i+1)); done
  if kill -0 "$bp" 2>/dev/null; then pkill -P "$bp" 2>/dev/null; kill "$bp" 2>/dev/null; wait "$bp" 2>/dev/null; return 124; fi
  wait "$bp"; }
# bad: one case failed. A mutant is caught by its first failed case, so its run ends there (FIRST=1), after its waiting copy is stopped.
# A run that must score 0 goes through every case.
bad() { n=$((n+1)); [ "${FIRST:-0}" = 1 ] || return 0
  jobs -p > "$T/jobs"; while read -r q; do pkill -P "$q" 2>/dev/null; kill "$q" 2>/dev/null; done < "$T/jobs"; echo $n; exit 0; }
run_suite() {  # $1 = script under test; prints the number of failed cases
  S="$1"; n=0; T=$(mktemp -d "$T/r.XXXXXX"); mkdir "$T/sd"   # always called in a subshell: a folder and clock files of its own
  # 1. a past time runs at once
  out=$(START_AT_POLL=1 $TSH "$S" "2000-01-01 00:00" echo ran 2>&1); echo "$out" | grep -q '^ran$' || bad
  # 2. a bad date runs nothing and exits 2
  START_AT_POLL=1 $TSH "$S" "not a date" touch "$T/bad" >/dev/null 2>&1; rc=$?
  { [ $rc -eq 2 ] && [ ! -e "$T/bad" ]; } || bad
  # 4. loose, impossible and fuzzy dates are refused: exit 2, nothing run. "2000-1-1 0:00" is one BSD date reads, and
  #    "2026-12-00 10:00" one it rolls over to Nov 30, so a missing check runs the command at once instead of refusing it.
  #    A tab or a newline in it, or an empty one, is no time either.
  TB=$(printf '\t'); NL='
'
  for t in "2000-1-1 0:00" "2026-12-00 10:00" "2026-02-31 10:00" "tomorrow 10:00" "2099-01-01${TB}00:00" "2099-01-01 00:00${NL}" "2099-01-01 00:00${NL}x" "${NL}2099-01-01 00:00" ""; do
    START_AT_POLL=1 $TSH "$S" "$t" touch "$T/loose" >/dev/null 2>&1 & bp=$!   # a script that wrongly reads the time waits for it: it is killed at 5 s and fails the case
    await $bp 5; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/loose" ]; } || bad; rm -f "$T/loose"
  done
  # 4b. a poll that is not a whole number of at least 1 is refused ("00" would be a loop that spins)
  for v in x 00 0; do
    START_AT_POLL=$v $TSH "$S" "2000-01-01 00:00" touch "$T/loose" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/loose" ]; } || bad; rm -f "$T/loose"
  done
  # 7. a clock that cannot be read proves nothing: exit 3 and nothing started (exit 1 with no output, prints x, prints nothing), for a time
  #    already past and for one in the future
  for md in fail x empty big failsmall failbig neg zeros; do for at in "2000-01-01 00:00" "2099-01-01 00:00"; do
    rm -f "$T/sd"/*; echo $md > "$T/sd/mode"
    shimmed env START_AT_POLL=1 $TSH "$S" "$at" touch "$T/bad" >/dev/null 2>"$T/err" & bp=$!
    await $bp 10; rc=$?
    # the message says which guard stopped it: a read that is not a number is refused as a read, a number too big as a comparison
    [ $md = big ] && want="cannot compare the clock" || want="cannot read the clock"
    { [ $rc -eq 3 ] && [ ! -e "$T/bad" ] && grep -q "$want" "$T/err"; } || bad; rm -f "$T/bad" "$T/err"
  done; done
  # 8. at the exact target second it starts; one second before it waits
  EP=$(date -j -f '%Y-%m-%d %H:%M:%S' "2099-01-01 00:00:00" +%s 2>/dev/null || date -d "2099-01-01 00:00" +%s)
  rm -f "$T/sd"/*; echo "$EP" > "$T/sd/fixed"
  shimmed env START_AT_POLL=1 $TSH "$S" "2099-01-01 00:00" touch "$T/ran8" >/dev/null 2>&1 & bp=$!
  await $bp 5; [ -e "$T/ran8" ] || bad; rm -f "$T/ran8"
  echo $((EP - 1)) > "$T/sd/fixed"
  shimmed env START_AT_POLL=1 $TSH "$S" "2099-01-01 00:00" touch "$T/ran8" >/dev/null 2>&1 & bp=$!
  sleep 3; [ ! -e "$T/ran8" ] || bad; pkill -P "$bp" 2>/dev/null; kill "$bp" 2>/dev/null; wait "$bp" 2>/dev/null; rm -f "$T/ran8" "$T/sd"/*
  # 9. a closed stdout (a reader that went away) does not kill it before it starts the command: the reader closes first, the first message is written after
  rm -f "$T/ran9"
  ( sleep 1; START_AT_POLL=1 $TSH "$S" "2000-01-01 00:00" touch "$T/ran9" 2>/dev/null ) | { exec <&-; sleep 4; } & bp=$!
  i=0; while [ ! -e "$T/ran9" ] && [ $i -lt 8 ]; do sleep 1; i=$((i+1)); done
  [ -e "$T/ran9" ] || bad; wait $bp 2>/dev/null; rm -f "$T/ran9"
  # 5. too few arguments exits 2
  $TSH "$S" "2000-01-01 00:00" >/dev/null 2>&1; [ $? -eq 2 ] || bad
  # 6. the time is read as a whole minute (its :00), not the minute plus the clock's seconds: the epoch it prints is a multiple of 60
  [ "$(date +%S)" != 00 ] || sleep 2
  START_AT_POLL=1 $TSH "$S" "2099-01-01 00:00" true >"$T/wm" 2>&1 & wp=$!
  sleep 2; pkill -P "$wp" 2>/dev/null; kill "$wp" 2>/dev/null; wait "$wp" 2>/dev/null
  e=$(sed -n 's/.*(epoch \([0-9][0-9]*\),.*/\1/p' "$T/wm")
  { [ -n "$e" ] && [ $((e % 60)) -eq 0 ]; } || bad
  # 3, last because it takes up to a minute: a future time waits: the command must not have run before the target minute, and must have run within 5 s of it (the target
  #    is the minute's :00, not the minute plus the clock's seconds). A run that outlives the limit is killed and fails the case.
  now=$(date +%s); tgt=$(( (now/60 + 1) * 60 ))              # the next whole minute
  at=$(date -r "$tgt" '+%Y-%m-%d %H:%M' 2>/dev/null || date -d "@$tgt" '+%Y-%m-%d %H:%M')   # BSD, then GNU
  START_AT_POLL=1 $TSH "$S" "$at" sh -c "date +%s > '$T/ran'" >/dev/null 2>&1 &
  pid=$!; sleep 1
  if [ $(( tgt - $(date +%s) )) -gt 1 ]; then [ ! -e "$T/ran" ] || bad; fi
  await $pid $(( tgt - $(date +%s) + 15 )); w=$?
  r=$(cat "$T/ran" 2>/dev/null || echo 0)
  { [ $w -ne 124 ] && [ "$r" -ge "$tgt" ] && [ "$r" -le $((tgt + 5)) ]; } || bad; rm -f "$T/ran"
  echo $n
}
# The suite runs on the real script and on every mutant side by side, at most JOBS at once, each run in its own folder (one after another
# they took over 10 minutes, nearly all of it waiting). The real script runs first and last in the same pool: it must score 0 both times, so
# a machine too loaded to keep the time limits usually fails here (a stall that hits only a mutant's run still reads as a catch, as it did one
# after another). settle prints the verdicts in order; a run that left no whole number fails (a crash is not a catch).
# Slots are counted by live process, so a run that was killed frees its slot. Ctrl-C starts nothing more; a step already running ends by itself.
JOBS=${JOBS:-12}; case $JOBS in ''|*[!0-9]*|0*) echo "FAIL JOBS must be a whole number of at least 1"; exit 1;; esac
J=0; pids=""; mkdir "$T/j"
live() { a=""; c=0; for q in $pids; do kill -0 "$q" 2>/dev/null && { a="$a $q"; c=$((c+1)); }; done; pids=$a; }
trap 'for q in $pids; do pkill -P "$q" 2>/dev/null; kill "$q" 2>/dev/null; done; exit 130' INT TERM
pool() { J=$((J+1)); printf '%s' "$1" > "$T/j/$J.want"; printf '%s' "$3" > "$T/j/$J.ok"; printf '%s' "$4" > "$T/j/$J.no"
  live; while [ "$c" -ge "$JOBS" ]; do sleep 0.2; live; done
  ( [ "$1" = mutant ] && FIRST=1 || FIRST=0; m=$(run_suite "$2" 2>/dev/null); echo "$m" > "$T/j/$J.tmp"; mv "$T/j/$J.tmp" "$T/j/$J.n" ) & pids="$pids $!"; }
clean() { pool clean "$1" "$2" "$3"; }     # FILE PASS-TEXT FAIL-TEXT: no case may fail
judge() { pool mutant "$1" "$2" "$3"; }    # FILE PASS-TEXT FAIL-TEXT: at least one case must fail
settle() { for q in $pids; do wait "$q" 2>/dev/null; done; pids=""; q=0; while [ $q -lt $J ]; do q=$((q+1)); m=$(cat "$T/j/$q.n" 2>/dev/null)
  case $m in ''|*[!0-9]*) echo "FAIL $(cat "$T/j/$q.no"): the run left no count"; fail=1; continue;; esac
  if [ "$(cat "$T/j/$q.want")" = clean ]; then [ "$m" -eq 0 ]; else [ "$m" -gt 0 ]; fi && echo "PASS $(cat "$T/j/$q.ok") ($m failed)" || { echo "FAIL $(cat "$T/j/$q.no") ($m failed)"; fail=1; }; done; J=0; rm -f "$T/j"/*; }
clean "$HERE/start_at.sh" "start_at.sh (41 cases)" "start_at.sh"
sed 's/^  if \[ "\$now" -ge "\$target" \] 2>\/dev\/null; then break; fi.*/  break   # mutant: no wait/' "$HERE/start_at.sh" > "$T/mutant.sh"
grep -q 'mutant: no wait' "$T/mutant.sh" || { echo "FAIL: mutant not planted"; fail=1; }
judge "$T/mutant.sh" "mutant caught" "mutant survived"
sed '/# strict-time$/d' "$HERE/start_at.sh" > "$T/mutant2.sh"
[ "$(grep -c '# strict-time$' "$HERE/start_at.sh")" -eq 2 ] && ! grep -q '# strict-time$' "$T/mutant2.sh" || { echo "FAIL: mutant 2 not planted"; fail=1; }
judge "$T/mutant2.sh" "mutant 2 caught: no strict time" "mutant 2 survived"
sed '/# 00 is not a wait$/d' "$HERE/start_at.sh" > "$T/mutant3.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant3.sh" && { echo "FAIL: mutant 3 not planted"; fail=1; }
judge "$T/mutant3.sh" "mutant 3 caught: poll 00 accepted" "mutant 3 survived"
if date -j -f '%Y' 2000 +%s >/dev/null 2>&1; then
  sed "s/date -j -f '%Y-%m-%d %H:%M:%S' \"\$AT:00\"/date -j -f '%Y-%m-%d %H:%M' \"\$AT\"/" "$HERE/start_at.sh" > "$T/mutant4.sh"
  cmp -s "$HERE/start_at.sh" "$T/mutant4.sh" && { echo "FAIL: mutant 4 not planted"; fail=1; }
  judge "$T/mutant4.sh" "mutant 4 caught: seconds from the clock" "mutant 4 survived"
else echo "SKIP mutant 4: n/a (no BSD date; it changes only the BSD date -j branch)"; fi
# mutant 5: a failed clock read is not checked (the read-check line is gone), so the comparison errors and the command starts
sed '/# clock-read$/d' "$HERE/start_at.sh" > "$T/mutant5.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant5.sh" && { echo "FAIL: mutant 5 not planted"; fail=1; }
judge "$T/mutant5.sh" "mutant 5 caught: a broken clock starts the command" "mutant 5 survived"
# mutant 6: the comparison is "after" instead of "at or after", so at the exact target second it waits one more poll (case 8 catches it)
sed 's/if \[ "\$now" -ge "\$target" \]/if [ "$now" -gt "$target" ]/' "$HERE/start_at.sh" > "$T/mutant6.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant6.sh" && { echo "FAIL: mutant 6 not planted"; fail=1; }
judge "$T/mutant6.sh" "mutant 6 caught: at the target second it waits one more poll" "mutant 6 survived"
# mutant 7: the read error of the start comparison is taken as a decision (the old one-line form), so a clock too big to compare starts
sed -e 's/^  if \[ "\$now" -ge "\$target" \] 2>\/dev\/null; then break; fi.*/  [ "$now" -lt "$target" ] || break/' -e '/# wait-compare$/d' "$HERE/start_at.sh" > "$T/mutant7.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant7.sh" && { echo "FAIL: mutant 7 not planted"; fail=1; }
judge "$T/mutant7.sh" "mutant 7 caught: an uncomparable clock starts the command" "mutant 7 survived"
# mutants 8-10: the exit status of date is ignored; a clock read with a leading zero is accepted; a closed stdout kills it
sed 's/ || { echo "start_at: cannot read the clock; starting nothing" >&2; exit 3; }   # clock-status$/   # clock-status/' "$HERE/start_at.sh" > "$T/mutant8.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant8.sh" && { echo "FAIL: mutant 8 not planted"; fail=1; }
judge "$T/mutant8.sh" "mutant 8 caught: a failed date that prints a number starts the command" "mutant 8 survived"
sed 's/|0\[0-9\]\*//' "$HERE/start_at.sh" > "$T/mutant9.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant9.sh" && { echo "FAIL: mutant 9 not planted"; fail=1; }
judge "$T/mutant9.sh" "mutant 9 caught: a clock read with a leading zero is accepted" "mutant 9 survived"
sed 's/^say() .*$/say() { echo "$*"; }/' "$HERE/start_at.sh" > "$T/mutant10.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant10.sh" && { echo "FAIL: mutant 10 not planted"; fail=1; }
judge "$T/mutant10.sh" "mutant 10 caught: a closed stdout kills it before it starts" "mutant 10 survived"
clean "$HERE/start_at.sh" "start_at.sh again, beside the last mutants" "start_at.sh beside the mutants"
settle
# The body is one { } command (see test_start_when.sh for the in-place edit case): an edit cannot shift what a running copy reads.
grep -q '^{   # the whole body is one command' "$HERE/start_at.sh" && [ "$(tail -1 "$HERE/start_at.sh")" = "}" ] && echo "PASS body wrapped" || { echo "FAIL start_at.sh body not wrapped"; fail=1; }
exit $fail
