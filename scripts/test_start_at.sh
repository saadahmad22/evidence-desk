#!/bin/sh
# Tests for start_at.sh, with a mutant that must fail (a version that skips the wait).
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
# TSH is the shell the script under test runs under (default sh; run this test again with TSH=/bin/dash).
TSH=${TSH:-sh}
# A clock shim: only `date +%s` is changed. $T/sd/mode: fail (exits 1, no output), x (prints x), empty (prints nothing), big (20 digits, past what the shell compares); $T/sd/fixed: reads exactly that epoch.
mkdir "$T/shim" "$T/sd"; REAL_DATE=$(command -v date)
printf '%s\n' '#!/bin/sh' 'if [ "$1" = "+%s" ]; then' '  [ -f "$SHIM_DIR/fixed" ] && { cat "$SHIM_DIR/fixed"; exit 0; }' '  if [ -f "$SHIM_DIR/mode" ]; then case $(cat "$SHIM_DIR/mode") in fail) exit 1;; x) echo x; exit 0;; empty) exit 0;; big) echo 99999999999999999999; exit 0;; esac; fi' 'fi' 'exec "$REAL_DATE" "$@"' > "$T/shim/date"; chmod +x "$T/shim/date"
shimmed() { SHIM_DIR="$T/sd" REAL_DATE="$REAL_DATE" PATH="$T/shim:$PATH" "$@"; }
fail=0
# await PID SECONDS: wait for a background test run, but never longer than the limit; a run still alive then is killed (children first)
# and counts as a failed case (return 124), so a hung script fails its case instead of hanging the whole harness.
await() { bp=$1; lim=$2; i=0; while kill -0 "$bp" 2>/dev/null && [ $i -lt "$lim" ]; do sleep 1; i=$((i+1)); done
  if kill -0 "$bp" 2>/dev/null; then pkill -P "$bp" 2>/dev/null; kill "$bp" 2>/dev/null; wait "$bp" 2>/dev/null; return 124; fi
  wait "$bp"; }
run_suite() {  # $1 = script under test; prints the number of failed cases
  S="$1"; n=0
  # 1. a past time runs at once
  out=$(START_AT_POLL=1 $TSH "$S" "2000-01-01 00:00" echo ran 2>&1); echo "$out" | grep -q '^ran$' || n=$((n+1))
  # 2. a bad date runs nothing and exits 2
  START_AT_POLL=1 $TSH "$S" "not a date" touch "$T/bad" >/dev/null 2>&1; rc=$?
  { [ $rc -eq 2 ] && [ ! -e "$T/bad" ]; } || n=$((n+1))
  # 3. a future time waits: the command must not have run before the target minute, and must have run within 5 s of it (the target
  #    is the minute's :00, not the minute plus the clock's seconds). A run that outlives the limit is killed and fails the case.
  now=$(date +%s); tgt=$(( (now/60 + 1) * 60 ))              # the next whole minute
  at=$(date -r "$tgt" '+%Y-%m-%d %H:%M' 2>/dev/null || date -d "@$tgt" '+%Y-%m-%d %H:%M')   # BSD, then GNU
  START_AT_POLL=1 $TSH "$S" "$at" sh -c "date +%s > '$T/ran'" >/dev/null 2>&1 &
  pid=$!; sleep 1
  if [ $(( tgt - $(date +%s) )) -gt 1 ]; then [ ! -e "$T/ran" ] || n=$((n+1)); fi
  await $pid $(( tgt - $(date +%s) + 15 )); w=$?
  r=$(cat "$T/ran" 2>/dev/null || echo 0)
  { [ $w -ne 124 ] && [ "$r" -ge "$tgt" ] && [ "$r" -le $((tgt + 5)) ]; } || n=$((n+1)); rm -f "$T/ran"
  # 4. loose, impossible and fuzzy dates are refused: exit 2, nothing run. "2000-1-1 0:00" is one BSD date reads, and
  #    "2026-12-00 10:00" one it rolls over to Nov 30, so a missing check runs the command at once instead of refusing it.
  for t in "2000-1-1 0:00" "2026-12-00 10:00" "2026-02-31 10:00" "tomorrow 10:00"; do
    START_AT_POLL=1 $TSH "$S" "$t" touch "$T/loose" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/loose" ]; } || n=$((n+1)); rm -f "$T/loose"
  done
  # 4b. a poll that is not a whole number of at least 1 is refused ("00" would be a loop that spins)
  for v in x 00 0; do
    START_AT_POLL=$v $TSH "$S" "2000-01-01 00:00" touch "$T/loose" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/loose" ]; } || n=$((n+1)); rm -f "$T/loose"
  done
  # 7. a clock that cannot be read proves nothing: exit 3 and nothing started (exit 1 with no output, prints x, prints nothing), for a time
  #    already past and for one in the future
  for md in fail x empty big; do for at in "2000-01-01 00:00" "2099-01-01 00:00"; do
    rm -f "$T/sd"/*; echo $md > "$T/sd/mode"
    shimmed env START_AT_POLL=1 $TSH "$S" "$at" touch "$T/bad" >/dev/null 2>"$T/err" & bp=$!
    await $bp 10; rc=$?
    # the message says which guard stopped it: a read that is not a number is refused as a read, a number too big as a comparison
    [ $md = big ] && want="cannot compare the clock" || want="cannot read the clock"
    { [ $rc -eq 3 ] && [ ! -e "$T/bad" ] && grep -q "$want" "$T/err"; } || n=$((n+1)); rm -f "$T/bad" "$T/err"
  done; done
  # 8. at the exact target second it starts; one second before it waits
  EP=$(date -j -f '%Y-%m-%d %H:%M:%S' "2099-01-01 00:00:00" +%s 2>/dev/null || date -d "2099-01-01 00:00" +%s)
  rm -f "$T/sd"/*; echo "$EP" > "$T/sd/fixed"
  shimmed env START_AT_POLL=1 $TSH "$S" "2099-01-01 00:00" touch "$T/ran8" >/dev/null 2>&1 & bp=$!
  await $bp 5; [ -e "$T/ran8" ] || n=$((n+1)); rm -f "$T/ran8"
  echo $((EP - 1)) > "$T/sd/fixed"
  shimmed env START_AT_POLL=1 $TSH "$S" "2099-01-01 00:00" touch "$T/ran8" >/dev/null 2>&1 & bp=$!
  sleep 3; [ ! -e "$T/ran8" ] || n=$((n+1)); pkill -P "$bp" 2>/dev/null; kill "$bp" 2>/dev/null; wait "$bp" 2>/dev/null; rm -f "$T/ran8" "$T/sd"/*
  # 5. too few arguments exits 2
  $TSH "$S" "2000-01-01 00:00" >/dev/null 2>&1; [ $? -eq 2 ] || n=$((n+1))
  # 6. the time is read as a whole minute (its :00), not the minute plus the clock's seconds: the epoch it prints is a multiple of 60
  [ "$(date +%S)" != 00 ] || sleep 2
  START_AT_POLL=1 $TSH "$S" "2099-01-01 00:00" true >"$T/wm" 2>&1 & wp=$!
  sleep 2; pkill -P "$wp" 2>/dev/null; kill "$wp" 2>/dev/null; wait "$wp" 2>/dev/null
  e=$(sed -n 's/.*(epoch \([0-9][0-9]*\),.*/\1/p' "$T/wm")
  { [ -n "$e" ] && [ $((e % 60)) -eq 0 ]; } || n=$((n+1))
  echo $n
}
r=$(run_suite "$HERE/start_at.sh"); [ "$r" -eq 0 ] && echo "PASS start_at.sh (23 cases)" || { echo "FAIL start_at.sh: $r case(s)"; fail=1; }
sed 's/^  if \[ "\$now" -ge "\$target" \] 2>\/dev\/null; then break; fi.*/  break   # mutant: no wait/' "$HERE/start_at.sh" > "$T/mutant.sh"
grep -q 'mutant: no wait' "$T/mutant.sh" || { echo "FAIL: mutant not planted"; fail=1; }
m=$(run_suite "$T/mutant.sh"); [ "$m" -gt 0 ] && echo "PASS mutant caught ($m case(s) failed)" || { echo "FAIL: mutant survived"; fail=1; }
sed '/# strict-time$/d' "$HERE/start_at.sh" > "$T/mutant2.sh"
[ "$(grep -c '# strict-time$' "$HERE/start_at.sh")" -eq 2 ] && ! grep -q '# strict-time$' "$T/mutant2.sh" || { echo "FAIL: mutant 2 not planted"; fail=1; }
m=$(run_suite "$T/mutant2.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 2 caught: no strict time ($m case(s) failed)" || { echo "FAIL: mutant 2 survived"; fail=1; }
sed '/# 00 is not a wait$/d' "$HERE/start_at.sh" > "$T/mutant3.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant3.sh" && { echo "FAIL: mutant 3 not planted"; fail=1; }
m=$(run_suite "$T/mutant3.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 3 caught: poll 00 accepted ($m case(s) failed)" || { echo "FAIL: mutant 3 survived"; fail=1; }
if date -j -f '%Y' 2000 +%s >/dev/null 2>&1; then
  sed "s/date -j -f '%Y-%m-%d %H:%M:%S' \"\$AT:00\"/date -j -f '%Y-%m-%d %H:%M' \"\$AT\"/" "$HERE/start_at.sh" > "$T/mutant4.sh"
  cmp -s "$HERE/start_at.sh" "$T/mutant4.sh" && { echo "FAIL: mutant 4 not planted"; fail=1; }
  m=$(run_suite "$T/mutant4.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 4 caught: seconds from the clock ($m case(s) failed)" || { echo "FAIL: mutant 4 survived"; fail=1; }
else echo "SKIP mutant 4: n/a (no BSD date; it changes only the BSD date -j branch)"; fi
# mutant 5: a failed clock read is not checked (the read-check line is gone), so the comparison errors and the command starts
sed '/# clock-read$/d' "$HERE/start_at.sh" > "$T/mutant5.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant5.sh" && { echo "FAIL: mutant 5 not planted"; fail=1; }
m=$(run_suite "$T/mutant5.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 5 caught: a broken clock starts the command ($m case(s) failed)" || { echo "FAIL: mutant 5 survived"; fail=1; }
# mutant 6: it starts one second late (before-or-at instead of before)
sed 's/if \[ "\$now" -ge "\$target" \]/if [ "$now" -gt "$target" ]/' "$HERE/start_at.sh" > "$T/mutant6.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant6.sh" && { echo "FAIL: mutant 6 not planted"; fail=1; }
m=$(run_suite "$T/mutant6.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 6 caught: starts a second late ($m case(s) failed)" || { echo "FAIL: mutant 6 survived"; fail=1; }
# mutant 7: the read error of the start comparison is taken as a decision (the old one-line form), so a clock too big to compare starts
sed -e 's/^  if \[ "\$now" -ge "\$target" \] 2>\/dev\/null; then break; fi.*/  [ "$now" -lt "$target" ] || break/' -e '/# wait-compare$/d' "$HERE/start_at.sh" > "$T/mutant7.sh"
cmp -s "$HERE/start_at.sh" "$T/mutant7.sh" && { echo "FAIL: mutant 7 not planted"; fail=1; }
m=$(run_suite "$T/mutant7.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 7 caught: an uncomparable clock starts the command ($m case(s) failed)" || { echo "FAIL: mutant 7 survived"; fail=1; }
# The body is one { } command (see test_start_when.sh for the in-place edit case): an edit cannot shift what a running copy reads.
grep -q '^{   # the whole body is one command' "$HERE/start_at.sh" && [ "$(tail -1 "$HERE/start_at.sh")" = "}" ] && echo "PASS body wrapped" || { echo "FAIL start_at.sh body not wrapped"; fail=1; }
exit $fail
