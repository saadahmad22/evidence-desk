#!/bin/sh
# start_when.sh [--until "YYYY-MM-DD HH:MM"] "<check command>" <command> [args...]
#
# Run <check command> every START_WHEN_POLL seconds (default 120) and exec the command the first time it exits 0. It spends no
# model tokens while it waits. Use it instead of a watch that runs idle model passes until another party answers: two such
# coordinators once ran 29 passes in 13 hours while the party they waited on had not answered (LESSONS §67).
# A check that errors is "not yet", never a start. A check that is empty, blank or only comment lines is refused (exit 2): it would pass at once.
# The check runs with </dev/null in the waiter's own process group and must bound itself (for example `timeout 60 <check>` where
# `timeout` exists). A check that hangs blocks the waiter: it never starts the command.
# Optional --until "YYYY-MM-DD HH:MM" (or START_WHEN_UNTIL in the environment; the option wins) gives up then (exit 3). It is optional only
# when unset: set but empty is refused (exit 2). An agent uses the option: Claude Code can stop a command that starts with NAME=value.
# The clock is read before each check, after a failing check and after a passing one, and each read must PROVE the time is before
# the deadline: `date` must exit 0 and print a plain number (digits only, no sign, no leading zero), else it is "not proven", so it
# gives up (exit 3) and starts nothing. A check that passes after the deadline starts nothing.
# Its own messages never kill it: a closed stdout (a reader that went away) is ignored, so the command still starts.
# Test: scripts/test_start_when.sh
{   # the whole body is one command, read before it runs: an in-place edit cannot change what a running copy reads
set -u
say() { env printf '%s\n' "$*" 2>/dev/null; return 0; }   # sigpipe-guard: an external printf takes the SIGPIPE of a closed stdout, not this shell (a builtin printf would also replay its unwritten text into the next $( ) in bash 3.2)
# before_end: 0 only when the clock read PROVES it is before END
before_end() {
  _n=$(date +%s 2>/dev/null) || return 1   # clock-status
  case "$_n" in ''|*[!0-9]*|0[0-9]*) return 1;; esac   # clock-read
  [ "$_n" -lt "$END" ] 2>/dev/null
}
[ "${1:-}" != --until ] || { [ $# -ge 2 ] && START_WHEN_UNTIL=$2 && shift 2; }   # until-option
[ $# -ge 2 ] || { echo "usage: start_when.sh [--until 'YYYY-MM-DD HH:MM'] '<check command>' command [args...]" >&2; exit 2; }
CHECK="$1"; shift
[ -n "$(printf '%s\n' "$CHECK" | sed 's/^[[:space:]]*#.*$//' | tr -d ' \t\r\n')" ] || { echo "start_when: the check command is empty" >&2; exit 2; }   # blank-check
case "${START_WHEN_POLL:-120}" in ''|*[!0-9]*) echo "start_when: START_WHEN_POLL must be a whole number of seconds, 1 or more" >&2; exit 2;; esac
[ "${START_WHEN_POLL:-120}" -ge 1 ] 2>/dev/null || { echo "start_when: START_WHEN_POLL must be a whole number of seconds, 1 or more" >&2; exit 2; }   # 00 is not a wait
END=
if [ "${START_WHEN_UNTIL+set}" = set ]; then   # until-set
  case "$START_WHEN_UNTIL" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]\ [0-9][0-9]:[0-9][0-9]) ;; *) echo "start_when: cannot read time '$START_WHEN_UNTIL'" >&2; exit 2;; esac   # strict-time
  # BSD date (macOS) first, then GNU date (Linux); whole minutes (BSD would take the seconds from the clock)
  END=$(date -j -f '%Y-%m-%d %H:%M:%S' "$START_WHEN_UNTIL:00" +%s 2>/dev/null || date -d "$START_WHEN_UNTIL" +%s 2>/dev/null) || { echo "start_when: cannot read time '$START_WHEN_UNTIL'" >&2; exit 2; }
  # read it back: BSD date rolls an impossible date over (2026-02-31 becomes Mar 3), so a time that does not round-trip is refused
  [ "$(date -d "@$END" '+%Y-%m-%d %H:%M' 2>/dev/null || date -r "$END" '+%Y-%m-%d %H:%M' 2>/dev/null)" = "$START_WHEN_UNTIL" ] || { echo "start_when: no such time '$START_WHEN_UNTIL'" >&2; exit 2; }   # strict-time
fi
say "start_when: $(date '+%Y-%m-%d %H:%M:%S') waiting (pid $$)${END:+ until epoch $END} on: $CHECK"
while :; do
  [ -z "$END" ] || before_end || { say "start_when: $(date '+%Y-%m-%d %H:%M:%S') gave up"; exit 3; }   # deadline-before
  if sh -c "$CHECK" </dev/null >/dev/null 2>&1; then   # check-stdin
    [ -z "$END" ] || before_end || { say "start_when: $(date '+%Y-%m-%d %H:%M:%S') gave up"; exit 3; }   # deadline-pass
    break
  fi
  [ -z "$END" ] || before_end || { say "start_when: $(date '+%Y-%m-%d %H:%M:%S') gave up"; exit 3; }   # deadline-after
  sleep "${START_WHEN_POLL:-120}"
done
say "start_when: $(date '+%Y-%m-%d %H:%M:%S') starting: $*"
exec "$@"
}
