#!/bin/sh
# Tests for start_when.sh, each with a mutant that must fail (LESSONS §67).
set -u
HERE=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; fail=0
# await PID SECONDS: wait for a background test run, but never longer than the limit; a run still alive then is killed (children first)
# and counts as a failed case (return 124), so a hung script fails its case instead of hanging the whole harness.
# It looks ten times a second: with one look a second, most of this test's time was spent waiting for runs that had already ended.
await() { bp=$1; lim=$2; i=0; while kill -0 "$bp" 2>/dev/null && [ $i -lt $((lim*10)) ]; do sleep 0.1; i=$((i+1)); done
  if kill -0 "$bp" 2>/dev/null; then pkill -P "$bp" 2>/dev/null; kill "$bp" 2>/dev/null; wait "$bp" 2>/dev/null; return 124; fi
  wait "$bp"; }
# TSH is the shell the script under test runs under (default sh; run this test again with TSH=/bin/dash).
TSH=${TSH:-sh}
# A clock shim: only `date +%s` is changed; every other date call is the real one. Files in $T/sd choose the behaviour:
#   off (seconds added to the real clock), fixed (the clock reads exactly this epoch), mode (fail: exits 1 with no output; x: prints x; empty: prints nothing; big: 20 digits; failsmall and failbig: print a number before or after any deadline but exit 1; neg: -5; zeros: 0005).
# A check that writes one of them changes the clock while it runs, so a clock that jumps or breaks mid-wait is tested in a moment.
SHIMS=$T/shim; mkdir "$SHIMS"; REAL_DATE=$(command -v date)
printf '%s\n' '#!/bin/sh' 'if [ "$1" = "+%s" ]; then' '  [ -f "$SHIM_DIR/fixed" ] && { cat "$SHIM_DIR/fixed"; exit 0; }' '  if [ -f "$SHIM_DIR/mode" ]; then case $(cat "$SHIM_DIR/mode") in fail) exit 1;; x) echo x; exit 0;; empty) exit 0;; big) echo 99999999999999999999; exit 0;; failsmall) echo 1000; exit 1;; failbig) echo 9999999999; exit 1;; neg) echo -5; exit 0;; zeros) echo 0005; exit 0;; esac; fi' '  [ -f "$SHIM_DIR/off" ] && { echo $(( $("$REAL_DATE" +%s) + $(cat "$SHIM_DIR/off") )); exit 0; }' 'fi' 'exec "$REAL_DATE" "$@"' > "$SHIMS/date"; chmod +x "$SHIMS/date"
# shimmed ARGS...: run the script under test with the clock shim
shimmed() { SHIM_DIR="$T/sd" REAL_DATE="$REAL_DATE" PATH="$SHIMS:$PATH" "$@"; }
# bad: one case failed. A mutant is caught by its first failed case, so its run ends there (FIRST=1), after its waiting copy is stopped;
# before, a copy that hangs sat out the limit of every later case. A run that must score 0 goes through every case.
bad() { n=$((n+1)); [ "${FIRST:-0}" = 1 ] || return 0
  jobs -p > "$T/jobs"; while read -r q; do pkill -P "$q" 2>/dev/null; kill "$q" 2>/dev/null; done < "$T/jobs"; echo $n; exit 0; }
# Always called in a subshell, so its T (a folder of its own) and its clock files are its own.
when() { S="$1"; n=0; T=$(mktemp -d "$T/r.XXXXXX"); mkdir "$T/sd"
  # 1. a check that passes at once starts the command
  [ "$(START_WHEN_POLL=1 $TSH "$S" true echo ran 2>/dev/null | tail -1)" = ran ] || bad
  # 2-3. a check that fails waits, then starts once it passes
  START_WHEN_POLL=1 $TSH "$S" "test -e '$T/go'" touch "$T/ran" >/dev/null 2>&1 & p=$!
  sleep 2; [ ! -e "$T/ran" ] || bad; touch "$T/go"; await $p 15; [ -e "$T/ran" ] || bad; rm -f "$T/ran"
  # 4. a check that errors is "not yet"; past START_WHEN_UNTIL it gives up with exit 3 and runs nothing
  START_WHEN_POLL=1 START_WHEN_UNTIL="2000-01-01 00:00" $TSH "$S" "no-such-command-x" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?     # a script that never gives up is killed at 15 s and fails this case
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad
  # 4b. the same by option, which wins over the environment; empty or alone it is refused
  START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" --until "2000-01-01 00:00" true touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?; { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  START_WHEN_POLL=1 $TSH "$S" --until "2099-01-01 00:00" true touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?; { [ $rc -eq 0 ] && [ -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  START_WHEN_POLL=1 $TSH "$S" --until "" true touch "$T/ran" >/dev/null 2>&1; rc=$?; { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  $TSH "$S" --until >/dev/null 2>&1; [ $? -eq 2 ] || bad
  # 5. a START_WHEN_UNTIL it cannot read exits 2 and runs nothing (fail closed)
  #    A tab or a newline in it, or a set but empty value, is no time either.
  TB=$(printf '\t'); NL='
'
  for t in "next tuesday" "2000-1-1 0:00" "2026-12-00 10:00" "2099-01-01${TB}00:00" "2099-01-01 00:00${NL}" "2099-01-01 00:00${NL}x" "${NL}2099-01-01 00:00" ""; do
    START_WHEN_POLL=1 START_WHEN_UNTIL="$t" $TSH "$S" true touch "$T/ran" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  done
  # 5b. START_WHEN_UNTIL set but empty is refused, not read as unset (checked above with the empty item); unset still waits for the check
  # 6. a poll that is not a whole number of at least 1 is refused: exit 2, nothing run ("00" is a loop that spins)
  for v in 00 0 x; do
    START_WHEN_POLL=$v $TSH "$S" true touch "$T/ran" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  done
  # 7. an empty or blank check is refused: exit 2, nothing run (it would pass at once)
  for c in "" "   " "# only a comment" "  # indented comment" "# a${NL}# b" "${TB}# tab, then comment${NL}" "${NL}${NL}# after blank lines"; do
    START_WHEN_POLL=1 $TSH "$S" "$c" touch "$T/ran" >/dev/null 2>&1; rc=$?
    { [ $rc -eq 2 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  done
  # 8. a deadline already past is checked before the check: the check is not even run, nothing starts, exit 3
  rm -f "$T/chk"
  START_WHEN_POLL=1 START_WHEN_UNTIL="2000-01-01 00:00" $TSH "$S" "touch '$T/chk'" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ] && [ ! -e "$T/chk" ]; } || bad; rm -f "$T/ran" "$T/chk"
  # 7b. a check with a comment beside real work is a real check
  [ "$(START_WHEN_POLL=1 $TSH "$S" "true # note" echo ran 2>/dev/null | tail -1)" = ran ] || bad
  # 7c. the check runs with stdin from /dev/null: a check that reads stdin ends at once, though the waiter's stdin never closes
  rm -f "$T/ran"
  { sleep 9 | START_WHEN_POLL=1 $TSH "$S" "read x; true" touch "$T/ran" >/dev/null 2>&1; } & p=$!
  i=0; while [ ! -e "$T/ran" ] && [ $i -lt 5 ]; do sleep 1; i=$((i+1)); done
  [ -e "$T/ran" ] || bad; pkill -P $p 2>/dev/null; kill $p 2>/dev/null; wait $p 2>/dev/null; rm -f "$T/ran"
  # 7d. a reader that went away (a closed pipe) does not stop it: its own messages are not fatal, the command still starts
  rm -f "$T/ran"
  START_WHEN_POLL=1 $TSH "$S" "sleep 2; true" touch "$T/ran" 2>/dev/null | { exec <&-; sleep 5; } & p=$!
  i=0; while [ ! -e "$T/ran" ] && [ $i -lt 8 ]; do sleep 1; i=$((i+1)); done
  [ -e "$T/ran" ] || bad; wait $p 2>/dev/null; rm -f "$T/ran"
  # 11. the deadline is read as a whole minute (its :00), not the minute plus the clock's seconds: the epoch it prints is a multiple of 60
  [ "$(date +%S)" != 00 ] || sleep 2
  o=$(START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" true echo ran 2>/dev/null); e=$(printf '%s\n' "$o" | sed -n 's/.*until epoch \([0-9][0-9]*\) .*/\1/p')
  { [ -n "$e" ] && [ $((e % 60)) -eq 0 ]; } || bad
  # 12. a check that finishes after the deadline starts nothing even when it passes: exit 3 (the clock jumps past the deadline inside the check)
  rm -f "$T/sd"/*
  shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo 3000000000 > '$T/sd/off'; true" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 15; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran" "$T/sd"/*
  # 13. a check that fails after the deadline gives up at once, not after another poll (POLL is 30 s; the case allows 10)
  shimmed env START_WHEN_POLL=30 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo 3000000000 > '$T/sd/off'; false" touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 10; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran" "$T/sd"/*
  # 14. a clock that cannot be read PROVES nothing: exit 3, nothing started, at each of the three comparisons. Three broken reads: exit 1 with
  #     no output, prints x, prints nothing.
  for md in fail x empty big failsmall failbig neg zeros; do
    # before the first check: the clock is broken from the start; the check must not even run
    rm -f "$T/sd"/* "$T/chk"; echo $md > "$T/sd/mode"
    shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "touch '$T/chk'" touch "$T/ran" >/dev/null 2>&1 & p=$!
    await $p 10; rc=$?
    { [ $rc -eq 3 ] && [ ! -e "$T/ran" ] && [ ! -e "$T/chk" ]; } || bad; rm -f "$T/ran" "$T/chk"
    # after a passing check: the clock breaks while the check runs
    rm -f "$T/sd"/*
    shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo $md > '$T/sd/mode'; true" touch "$T/ran" >/dev/null 2>&1 & p=$!
    await $p 10; rc=$?
    { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
    # after a failing check: the clock breaks while the check runs; it gives up at once, not after another poll (POLL 30 s, the case allows 10)
    rm -f "$T/sd"/*
    shimmed env START_WHEN_POLL=30 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" "echo $md > '$T/sd/mode'; false" touch "$T/ran" >/dev/null 2>&1 & p=$!
    await $p 10; rc=$?
    { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  done
  # 15. at the exact deadline second it gives up (the comparison is "before", not "before or at"); one second earlier it starts
  EP=$(date -j -f '%Y-%m-%d %H:%M:%S' "2099-01-01 00:00:00" +%s 2>/dev/null || date -d "2099-01-01 00:00" +%s)
  rm -f "$T/sd"/*; echo "$EP" > "$T/sd/fixed"
  shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" true touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 10; rc=$?
  { [ $rc -eq 3 ] && [ ! -e "$T/ran" ]; } || bad; rm -f "$T/ran"
  echo $((EP - 1)) > "$T/sd/fixed"
  shimmed env START_WHEN_POLL=1 START_WHEN_UNTIL="2099-01-01 00:00" $TSH "$S" true touch "$T/ran" >/dev/null 2>&1 & p=$!
  await $p 10; rc=$?
  { [ $rc -eq 0 ] && [ -e "$T/ran" ]; } || bad; rm -f "$T/ran" "$T/sd"/*
  echo $n; }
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
  ( [ "$1" = mutant ] && FIRST=1 || FIRST=0; m=$(when "$2" 2>/dev/null); echo "$m" > "$T/j/$J.tmp"; mv "$T/j/$J.tmp" "$T/j/$J.n" ) & pids="$pids $!"; }
clean() { pool clean "$1" "$2" "$3"; }     # FILE PASS-TEXT FAIL-TEXT: no case may fail
judge() { pool mutant "$1" "$2" "$3"; }    # FILE PASS-TEXT FAIL-TEXT: at least one case must fail
settle() { for q in $pids; do wait "$q" 2>/dev/null; done; pids=""; q=0; while [ $q -lt $J ]; do q=$((q+1)); m=$(cat "$T/j/$q.n" 2>/dev/null)
  case $m in ''|*[!0-9]*) echo "FAIL $(cat "$T/j/$q.no"): the run left no count"; fail=1; continue;; esac
  if [ "$(cat "$T/j/$q.want")" = clean ]; then [ "$m" -eq 0 ]; else [ "$m" -gt 0 ]; fi && echo "PASS $(cat "$T/j/$q.ok") ($m failed)" || { echo "FAIL $(cat "$T/j/$q.no") ($m failed)"; fail=1; }; done; J=0; rm -f "$T/j"/*; }
clean "$HERE/start_when.sh" "start_when (53 cases)" "start_when"
# mutant 1: the check is never run (starts at once)
sed 's/^  if sh -c "\$CHECK".*; then.*$/  if true; then/' "$HERE/start_when.sh" > "$T/m1.sh"; cmp -s "$HERE/start_when.sh" "$T/m1.sh" && { echo "FAIL mutant 1 did not apply"; fail=1; }
judge "$T/m1.sh" "mutant 1 caught" "mutant 1 survived"
# mutant 2: no strict time (both marked lines gone): an impossible or loose time is read and the command starts
sed '/# strict-time$/d' "$HERE/start_when.sh" > "$T/m2.sh"; [ "$(grep -c '# strict-time$' "$HERE/start_when.sh")" -eq 2 ] && ! grep -q '# strict-time$' "$T/m2.sh" || { echo "FAIL mutant 2 did not apply"; fail=1; }
judge "$T/m2.sh" "mutant 2 caught" "mutant 2 survived"
# mutant 3: it never gives up (the gave-up line is gone): case 4 must fail by the time limit, not hang
sed '/gave up/d' "$HERE/start_when.sh" > "$T/m4.sh"; cmp -s "$HERE/start_when.sh" "$T/m4.sh" && { echo "FAIL mutant 4 did not apply"; fail=1; }
judge "$T/m4.sh" "mutant 4 caught (never gives up)" "mutant 4 survived"
# mutant 5: a poll of 00 is accepted (the numeric check is gone)
sed '/# 00 is not a wait$/d' "$HERE/start_when.sh" > "$T/m5.sh"; cmp -s "$HERE/start_when.sh" "$T/m5.sh" && { echo "FAIL mutant 5 did not apply"; fail=1; }
judge "$T/m5.sh" "mutant 5 caught (poll 00)" "mutant 5 survived"
# mutant 6: a blank check is accepted; mutant 7: the deadline is not checked before the check; mutant 10: the deadline is read with the clock's seconds
sed '/# blank-check$/d' "$HERE/start_when.sh" > "$T/m6.sh"; cmp -s "$HERE/start_when.sh" "$T/m6.sh" && { echo "FAIL mutant 6 did not apply"; fail=1; }
judge "$T/m6.sh" "mutant 6 caught (blank check)" "mutant 6 survived"
sed '/# deadline-before$/d' "$HERE/start_when.sh" > "$T/m7.sh"; cmp -s "$HERE/start_when.sh" "$T/m7.sh" && { echo "FAIL mutant 7 did not apply"; fail=1; }
judge "$T/m7.sh" "mutant 7 caught (no deadline before the check)" "mutant 7 survived"
if date -j -f '%Y' 2000 +%s >/dev/null 2>&1; then
  sed "s/date -j -f '%Y-%m-%d %H:%M:%S' \"\$START_WHEN_UNTIL:00\"/date -j -f '%Y-%m-%d %H:%M' \"\$START_WHEN_UNTIL\"/" "$HERE/start_when.sh" > "$T/m10.sh"; cmp -s "$HERE/start_when.sh" "$T/m10.sh" && { echo "FAIL mutant 10 did not apply"; fail=1; }
  judge "$T/m10.sh" "mutant 10 caught (seconds from the clock)" "mutant 10 survived"
else echo "SKIP mutant 10: n/a (no BSD date; it changes only the BSD date -j branch)"; fi
# mutant 11: no deadline check after a passing check; 12: none after a failing check
sed '/# deadline-pass$/d' "$HERE/start_when.sh" > "$T/m11.sh"; cmp -s "$HERE/start_when.sh" "$T/m11.sh" && { echo "FAIL mutant 11 did not apply"; fail=1; }
judge "$T/m11.sh" "mutant 11 caught (no deadline check after a passing check)" "mutant 11 survived"
sed '/# deadline-after$/d' "$HERE/start_when.sh" > "$T/m12.sh"; cmp -s "$HERE/start_when.sh" "$T/m12.sh" && { echo "FAIL mutant 12 did not apply"; fail=1; }
judge "$T/m12.sh" "mutant 12 caught (no deadline check after a failing check)" "mutant 12 survived"
# mutants 13-15: the comparison at one site is fail-open (a failed clock read reads as "not past"); 16: "before or at" instead of "before"
for site in before:13 pass:14 after:15; do
  nm=${site%%:*}; k=${site##*:}
  sed "/# deadline-$nm\$/s@ before_end ||@ ! [ \"\$(date +%s)\" -ge \"\$END\" ] 2>/dev/null ||@" "$HERE/start_when.sh" > "$T/m$k.sh"; cmp -s "$HERE/start_when.sh" "$T/m$k.sh" && { echo "FAIL mutant $k did not apply"; fail=1; }
  judge "$T/m$k.sh" "mutant $k caught (fail-open clock read at the $nm comparison)" "mutant $k survived"
done
sed 's/-lt "\$END"/-le "$END"/' "$HERE/start_when.sh" > "$T/m16.sh"; cmp -s "$HERE/start_when.sh" "$T/m16.sh" && { echo "FAIL mutant 16 did not apply"; fail=1; }
judge "$T/m16.sh" "mutant 16 caught (at the deadline second it starts)" "mutant 16 survived"
# mutants 17-23: mut ID LABEL SED-EXPRESSION. Each must change the file and make the suite fail.
mut() { k=$1; lb=$2; shift 2; sed "$@" "$HERE/start_when.sh" > "$T/m$k.sh"; cmp -s "$HERE/start_when.sh" "$T/m$k.sh" && { echo "FAIL mutant $k did not apply"; fail=1; }
  judge "$T/m$k.sh" "mutant $k caught ($lb)" "mutant $k survived ($lb)"; }
mut 17 "the exit status of date is ignored" -e 's/ || return 1   # clock-status$/   # clock-status/'
mut 18 "a signed clock read is accepted" -e '/# clock-read$/d'
mut 19 "a clock read with a leading zero is accepted" -e 's/|0\[0-9\]\*//'
mut 20 "an empty START_WHEN_UNTIL is read as unset" -e 's/\[ "\${START_WHEN_UNTIL+set}" = set \]/[ -n "${START_WHEN_UNTIL:-}" ]/'
mut 21 "a closed stdout kills the waiter" -e 's/^say() .*$/say() { echo "$*"; }/'
mut 22 "the check reads the waiter's stdin" -e '/# check-stdin$/s| </dev/null||'
mut 23 "a check that is only a comment is accepted" -e "s@ | sed '[^']*' | tr@ | tr@"
mut 24 "--until is read and not used" -e 's/START_WHEN_UNTIL=\$2 && shift 2/shift 2/'
clean "$HERE/start_when.sh" "start_when again, beside the last mutants" "start_when beside the mutants"
settle
# An in-place edit of the file while a copy waits must not break that copy: the body is one { } command, read before it runs.
# Always called in a subshell, in a folder of its own, so the sizes run side by side.
edit() { np=${2:-40}; T=$(mktemp -d "$T/e.XXXXXX"); cp "$1" "$T/e.sh"
  START_WHEN_POLL=1 $TSH "$T/e.sh" "test -e '$T/go3'" touch "$T/ran3" >/dev/null 2>&1 & p=$!
  sleep 2; { head -1 "$T/e.sh"; i=0; while [ $i -lt $np ]; do echo "# padding line $i, added while a copy runs"; i=$((i+1)); done; tail -n +2 "$T/e.sh"; } > "$T/e.new"; cat "$T/e.new" > "$T/e.sh"
  touch "$T/go3"; i=0; while kill -0 $p 2>/dev/null && [ $i -lt 100 ]; do sleep 0.1; i=$((i+1)); done
  if kill -0 $p 2>/dev/null; then pkill -P $p 2>/dev/null; kill $p 2>/dev/null; echo 1; return; fi    # a copy that hangs is broken too
  wait $p; rc=$?; { [ $rc -eq 0 ] && [ -e "$T/ran3" ]; } && echo 0 || echo 1; }
# An edit of any size: where a shell resumes reading depends on the size, so the real file must survive four sizes, and the unwrapped copy must break at one.
# edits FILE: how many of the four sizes broke the copy. A run that left neither 0 nor 1 makes it "lost", which passes neither test below.
edits() { D=$(mktemp -d "$T/s.XXXXXX"); ep=""; for np in 5 20 37 60; do ( edit "$1" $np > "$D/$np" ) & ep="$ep $!"; done
  for q in $ep; do wait "$q"; done; b=0
  for np in 5 20 37 60; do case $(cat "$D/$np") in 0) ;; 1) b=$((b+1));; *) echo lost; return;; esac; done; echo $b; }
r=$(edits "$HERE/start_when.sh")
[ "$r" = 0 ] && echo "PASS an in-place edit does not break a waiting copy (4 edit sizes)" || { echo "FAIL an in-place edit broke a waiting copy"; fail=1; }
sed -e '/^{   # the whole body is one command/d' -e '$d' "$HERE/start_when.sh" > "$T/mw.sh"; grep -q '^{   # the whole body' "$T/mw.sh" && { echo "FAIL mutant unwrapped did not apply"; fail=1; }
# dash reads a script in 8 KB chunks. So the wait loop is put to end just inside the first chunk (comment padding before it), the start and exec
# lines just past it, and the edit adds only a few lines: the next chunk is then read from a spot that is in the middle of the loop, as in any
# long script that is edited while it runs. A small script is read whole, and an edit cannot reach it.
sed -n '1,/^while :; do$/p' "$T/mw.sh" | sed '$d' > "$T/mw.head"; sed -n '/^while :; do$/,/^done$/p' "$T/mw.sh" > "$T/mw.loop"; sed -n '/^done$/,$p' "$T/mw.sh" | tail -n +2 > "$T/mw.tail"
# The padding is counted in bytes, and where the loop ends is checked: past 8192 the shell has read the rest before the wait, and no edit
# reaches it (Linux dash, 12-21: the loop ended at 8838 and this mutant survived there).
want=$(( 8100 - $(wc -c < "$T/mw.head") - $(wc -c < "$T/mw.loop") ))
{ cat "$T/mw.head"; i=$want; while [ $i -ge 160 ]; do printf '#%074d ) )\n' 0; i=$((i-80)); done; printf "#%0$((i-6))d ) )\n" 0; cat "$T/mw.loop"; } > "$T/mw.pre"
[ "$(wc -c < "$T/mw.pre")" -eq 8100 ] || { echo "FAIL mutant unwrapped: the loop does not end at byte 8100"; fail=1; }
{ cat "$T/mw.pre"
  i=0; while [ $i -lt 30 ]; do echo "# pad after $i pad pad pad pad pad pad pad pad pad pad pad pad ) )"; i=$((i+1)); done; cat "$T/mw.tail"; } > "$T/mw2.sh"; mv "$T/mw2.sh" "$T/mw.sh"
m=$(edits "$T/mw.sh"); case $m in [1-4]) true;; *) false;; esac && echo "PASS mutant unwrapped caught" || { echo "FAIL mutant unwrapped survived"; fail=1; }
exit $fail
