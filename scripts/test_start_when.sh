#!/bin/sh
# Tests for start_when.sh, each with a mutant that must fail (LESSONS §67).
set -u
HERE=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; fail=0
# await PID SECONDS: wait for a background test run, but never longer than the limit; a run still alive then is killed (children first)
# and counts as a failed case (return 124), so a hung script fails its case instead of hanging the whole harness.
await() { bp=$1; lim=$2; i=0; while kill -0 "$bp" 2>/dev/null && [ $i -lt "$lim" ]; do sleep 1; i=$((i+1)); done
  if kill -0 "$bp" 2>/dev/null; then pkill -P "$bp" 2>/dev/null; kill "$bp" 2>/dev/null; wait "$bp" 2>/dev/null; return 124; fi
  wait "$bp"; }
# TSH is the shell the script under test runs under (default sh; run this test again with TSH=/bin/dash).
TSH=${TSH:-sh}
# A clock shim: only `date +%s` is changed; every other date call is the real one. Files in $T/sd choose the behaviour:
#   off (seconds added to the real clock), fixed (the clock reads exactly this epoch), mode (fail: exits 1 with no output; x: prints x; empty: prints nothing).
# A check that writes one of them changes the clock while it runs, so a clock that jumps or breaks mid-wait is tested in a moment.
mkdir "$T/shim" "$T/sd"; REAL_DATE=$(command -v date)
printf '%s\n' '#!/bin/sh' 'if [ "$1" = "+%s" ]; then' '  [ -f "$SHIM_DIR/fixed" ] && { cat "$SHIM_DIR/fixed"; exit 0; }' '  if [ -f "$SHIM_DIR/mode" ]; then case $(cat "$SHIM_DIR/mode") in fail) exit 1;; x) echo x; exit 0;; empty) exit 0;; big) echo 99999999999999999999; exit 0;; esac; fi' '  [ -f "$SHIM_DIR/off" ] && { echo $(( $("$REAL_DATE" +%s) + $(cat "$SHIM_DIR/off") )); exit 0; }' 'fi' 'exec "$REAL_DATE" "$@"' > "$T/shim/date"; chmod +x "$T/shim/date"
# shimmed ARGS...: run the script under test with the clock shim
shimmed() { SHIM_DIR="$T/sd" REAL_DATE="$REAL_DATE" PATH="$T/shim:$PATH" "$@"; }
when() { S="$1"; n=0; rm -f "$T"/go "$T"/ran
  # 1. a check that passes at once starts the command
  [ "$(START_WHEN_POLL=1 $TSH "$S" true echo ran 2>/dev/null | tail -1)" = ran ] || n=$((n+1))
  # 2-3. a check that fails waits, then starts once it passes
  START_WHEN_POLL=1 $TSH "$S" "test -e '$T/go'" touch "$T/ran" >/dev/null 2>&1 & p=$!
  sleep 2; [ ! -e "$T/ran" ] || n=$((n+1)); touch "$T/go"; await $p 15; [ -e "$T/ran" ] || n=$((n+1)); rm -f "$T/ran"
  # 4. a check that errors is "not yet"; past START_WHEN_UNTIL it gives up with exit 3 and runs nothing
  START_WHEN_POLL=1 START_WHEN_UNTIL="2000-01-01 00:00" $TSH "$S" "no-such-command-x" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?     # a script that never gives up is killed at 15 s and fails this case
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || n=$((n+1))
  # 5. a START_WHEN_UNTIL it cannot read exits 2 and runs nothing (fail closed)
  for t in "next tuesday" "2000-1-1 0:00" "2026-12-00 10:00"; do
    START_WHEN_POLL=1 START_WHEN_UNTIL="$t" $TSH "$S" true touch "$T/ran" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran"
  done
  # 6. a poll that is not a whole number of at least 1 is refused: exit 2, nothing run ("00" is a loop that spins)
  for v in 00 0 x; do
    START_WHEN_POLL=$v $TSH "$S" true touch "$T/ran" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran"
  done
  # 7. an empty or blank check is refused: exit 2, nothing run (it would pass at once)
  for c in "" "   "; do
    START_WHEN_POLL=1 $TSH "$S" "$c" touch "$T/ran" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran"
  done
  # 8. a deadline already past is checked before the check: the check is not even run, nothing starts, exit 3
  rm -f "$T/chk"
  START_WHEN_POLL=1 START_WHEN_UNTIL="2000-01-01 00:00" $TSH "$S" "touch '$T/chk'" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ] && [ ! -e "$T/chk" ]; } || n=$((n+1)); rm -f "$T/ran" "$T/chk"
  # 11. the deadline is read as a whole minute (its :00), not the minute plus the clock's seconds: the epoch it prints is a multiple of 60
  [ "$(date +%S)" != 00 ] || sleep 2
  o=$(START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" true echo ran 2>/dev/null); e=$(printf '%s\n' "$o" | sed -n 's/.*until epoch \([0-9][0-9]*\) .*/\1/p')
  { [ -n "$e" ] && [ $((e % 60)) -eq 0 ]; } || n=$((n+1))
  # 12. a check that finishes after the deadline starts nothing even when it passes: exit 3 (the clock jumps past the deadline inside the check)
  rm -f "$T/sd"/*
  shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo 3000000000 > '$T/sd/off'; true" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran" "$T/sd"/*
  # 13. a check that fails after the deadline gives up at once, not after another poll (POLL is 30 s; the case allows 10)
  shimmed env START_WHEN_POLL=30 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo 3000000000 > '$T/sd/off'; false" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 10; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran" "$T/sd"/*
  # 14. a clock that cannot be read PROVES nothing: exit 3, nothing started, at each of the three comparisons. Three broken reads: exit 1 with
  #     no output, prints x, prints nothing.
  for md in fail x empty big; do
    # before the first check: the clock is broken from the start; the check must not even run
    rm -f "$T/sd"/* "$T/chk"; echo $md > "$T/sd/mode"
    shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "touch '$T/chk'" touch "$T/ran" >/dev/null 2>&1 & p=$!
    await $p 10; rc=$?
    { [ $rc -eq 3 ] && [ ! -e "$T/ran" ] && [ ! -e "$T/chk" ]; } || n=$((n+1)); rm -f "$T/ran" "$T/chk"
    # after a passing check: the clock breaks while the check runs
    rm -f "$T/sd"/*
    shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo $md > '$T/sd/mode'; true" touch "$T/ran" >/dev/null 2>&1 & p=$!
    await $p 10; rc=$?
    { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran"
    # after a failing check: the clock breaks while the check runs; it gives up at once, not after another poll (POLL 30 s, the case allows 10)
    rm -f "$T/sd"/*
    shimmed env START_WHEN_POLL=30 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo $md > '$T/sd/mode'; false" touch "$T/ran" >/dev/null 2>&1 & p=$!
    await $p 10; rc=$?
    { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran"
  done
  # 15. at the exact deadline second it gives up (the comparison is "before", not "before or at"); one second earlier it starts
  EP=$(date -j -f '%Y-%m-%d %H:%M:%S' "2099-01-01 00:00:00" +%s 2>/dev/null || date -d "2099-01-01 00:00" +%s)
  rm -f "$T/sd"/*; echo "$EP" > "$T/sd/fixed"
  shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" true touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 10; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran"
  echo $((EP - 1)) > "$T/sd/fixed"
  shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" true touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 10; rc=$?
  { [ $rc -eq 0 ] && [ -e "$T/ran" ]; } || n=$((n+1)); rm -f "$T/ran" "$T/sd"/*
  echo $n; }
r=$(when "$HERE/start_when.sh"); [ "$r" -eq 0 ] && echo "PASS start_when (27 cases)" || { echo "FAIL start_when: $r"; fail=1; }
# mutant 1: the check is never run (starts at once)
sed 's/^  if sh -c "\$CHECK".*; then$/  if true; then/' "$HERE/start_when.sh" > "$T/m1.sh"; cmp -s "$HERE/start_when.sh" "$T/m1.sh" && { echo "FAIL mutant 1 did not apply"; fail=1; }
m=$(when "$T/m1.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 1 caught" || { echo "FAIL mutant 1 survived"; fail=1; }
# mutant 2: no strict time (both marked lines gone): an impossible or loose time is read and the command starts
sed '/# strict-time$/d' "$HERE/start_when.sh" > "$T/m2.sh"; [ "$(grep -c '# strict-time$' "$HERE/start_when.sh")" -eq 2 ] && ! grep -q '# strict-time$' "$T/m2.sh" || { echo "FAIL mutant 2 did not apply"; fail=1; }
m=$(when "$T/m2.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 2 caught" || { echo "FAIL mutant 2 survived"; fail=1; }
# mutant 3: it never gives up (the gave-up line is gone): case 4 must fail by the time limit, not hang
sed '/gave up/d' "$HERE/start_when.sh" > "$T/m4.sh"; cmp -s "$HERE/start_when.sh" "$T/m4.sh" && { echo "FAIL mutant 4 did not apply"; fail=1; }
m=$(when "$T/m4.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 4 caught (never gives up)" || { echo "FAIL mutant 4 survived"; fail=1; }
# mutant 5: a poll of 00 is accepted (the numeric check is gone)
sed '/# 00 is not a wait$/d' "$HERE/start_when.sh" > "$T/m5.sh"; cmp -s "$HERE/start_when.sh" "$T/m5.sh" && { echo "FAIL mutant 5 did not apply"; fail=1; }
m=$(when "$T/m5.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 5 caught (poll 00)" || { echo "FAIL mutant 5 survived"; fail=1; }
# mutant 6: a blank check is accepted; mutant 7: the deadline is not checked before the check; mutant 10: the deadline is read with the clock's seconds
sed '/# blank-check$/d' "$HERE/start_when.sh" > "$T/m6.sh"; cmp -s "$HERE/start_when.sh" "$T/m6.sh" && { echo "FAIL mutant 6 did not apply"; fail=1; }
m=$(when "$T/m6.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 6 caught (blank check)" || { echo "FAIL mutant 6 survived"; fail=1; }
sed '/# deadline-before$/d' "$HERE/start_when.sh" > "$T/m7.sh"; cmp -s "$HERE/start_when.sh" "$T/m7.sh" && { echo "FAIL mutant 7 did not apply"; fail=1; }
m=$(when "$T/m7.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 7 caught (no deadline before the check)" || { echo "FAIL mutant 7 survived"; fail=1; }
if date -j -f '%Y' 2000 +%s >/dev/null 2>&1; then
  sed "s/date -j -f '%Y-%m-%d %H:%M:%S' \"\$START_WHEN_UNTIL:00\"/date -j -f '%Y-%m-%d %H:%M' \"\$START_WHEN_UNTIL\"/" "$HERE/start_when.sh" > "$T/m10.sh"; cmp -s "$HERE/start_when.sh" "$T/m10.sh" && { echo "FAIL mutant 10 did not apply"; fail=1; }
  m=$(when "$T/m10.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 10 caught (seconds from the clock)" || { echo "FAIL mutant 10 survived"; fail=1; }
else echo "SKIP mutant 10: n/a (no BSD date; it changes only the BSD date -j branch)"; fi
# mutant 11: no deadline check after a passing check; 12: none after a failing check
sed '/# deadline-pass$/d' "$HERE/start_when.sh" > "$T/m11.sh"; cmp -s "$HERE/start_when.sh" "$T/m11.sh" && { echo "FAIL mutant 11 did not apply"; fail=1; }
m=$(when "$T/m11.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 11 caught (no deadline check after a passing check)" || { echo "FAIL mutant 11 survived"; fail=1; }
sed '/# deadline-after$/d' "$HERE/start_when.sh" > "$T/m12.sh"; cmp -s "$HERE/start_when.sh" "$T/m12.sh" && { echo "FAIL mutant 12 did not apply"; fail=1; }
m=$(when "$T/m12.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 12 caught (no deadline check after a failing check)" || { echo "FAIL mutant 12 survived"; fail=1; }
# mutants 13-15: the comparison at one site is fail-open (a failed clock read reads as "not past"); 16: "before or at" instead of "before"
for site in before:13 pass:14 after:15; do
  nm=${site%%:*}; k=${site##*:}
  sed "/# deadline-$nm\$/s/\[ \"\$(date +%s)\" -lt \"\$END\" \] 2>\/dev\/null/! [ \"\$(date +%s)\" -ge \"\$END\" ] 2>\/dev\/null/" "$HERE/start_when.sh" > "$T/m$k.sh"; cmp -s "$HERE/start_when.sh" "$T/m$k.sh" && { echo "FAIL mutant $k did not apply"; fail=1; }
  m=$(when "$T/m$k.sh"); [ "$m" -gt 0 ] && echo "PASS mutant $k caught (fail-open clock read at the $nm comparison)" || { echo "FAIL mutant $k survived"; fail=1; }
done
sed 's/-lt "\$END"/-le "$END"/' "$HERE/start_when.sh" > "$T/m16.sh"; cmp -s "$HERE/start_when.sh" "$T/m16.sh" && { echo "FAIL mutant 16 did not apply"; fail=1; }
m=$(when "$T/m16.sh"); [ "$m" -gt 0 ] && echo "PASS mutant 16 caught (at the deadline second it starts)" || { echo "FAIL mutant 16 survived"; fail=1; }
# An in-place edit of the file while a copy waits must not break that copy: the body is one { } command, read before it runs.
edit() { cp "$1" "$T/e.sh"; rm -f "$T/go3" "$T/ran3"
  START_WHEN_POLL=1 $TSH "$T/e.sh" "test -e '$T/go3'" touch "$T/ran3" >/dev/null 2>&1 & p=$!
  sleep 2; { head -1 "$T/e.sh"; i=0; while [ $i -lt 40 ]; do echo "# padding line $i, added while a copy runs"; i=$((i+1)); done; tail -n +2 "$T/e.sh"; } > "$T/e.new"; cat "$T/e.new" > "$T/e.sh"
  touch "$T/go3"; i=0; while kill -0 $p 2>/dev/null && [ $i -lt 10 ]; do sleep 1; i=$((i+1)); done
  if kill -0 $p 2>/dev/null; then pkill -P $p 2>/dev/null; kill $p 2>/dev/null; echo 1; return; fi    # a copy that hangs is broken too
  wait $p; rc=$?; { [ $rc -eq 0 ] && [ -e "$T/ran3" ]; } && echo 0 || echo 1; }
r=$(edit "$HERE/start_when.sh"); [ "$r" -eq 0 ] && echo "PASS an in-place edit does not break a waiting copy" || { echo "FAIL an in-place edit broke a waiting copy"; fail=1; }
sed -e '/^{   # the whole body is one command/d' -e '$d' "$HERE/start_when.sh" > "$T/mw.sh"; grep -q '^{   # the whole body' "$T/mw.sh" && { echo "FAIL mutant unwrapped did not apply"; fail=1; }
# 10 KB of comment before the last two lines: dash reads a script in 8 KB chunks, and a small one whole, so an edit could not reach it; with the
# start-and-exec lines more than a chunk after the wait loop, they are read after the edit, as in any long script
{ sed -n '1,/^done$/p' "$T/mw.sh"; i=0; while [ $i -lt 130 ]; do echo "# pad $i pad pad pad pad pad pad pad pad pad pad pad pad pad pad pad pad"; i=$((i+1)); done; sed -n '/^done$/,$p' "$T/mw.sh" | tail -n +2; } > "$T/mw2.sh"; mv "$T/mw2.sh" "$T/mw.sh"
m=$(edit "$T/mw.sh"); [ "$m" -gt 0 ] && echo "PASS mutant unwrapped caught" || { echo "FAIL mutant unwrapped survived"; fail=1; }
exit $fail
