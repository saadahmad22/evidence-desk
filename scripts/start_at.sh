#!/bin/sh
# start_at.sh "YYYY-MM-DD HH:MM" <command> [args...]
#
# Wait until a local wall-clock time, then exec the command. Use it to start a watch at a reset (a weekly
# credit, a usage window) instead of leaving a watch running idle passes until then (LESSONS §67).
#
# It polls the wall clock (START_AT_POLL seconds, default 60) rather than sleeping once, because a single
# sleep does not count the time the Mac spends asleep. A time already past runs the command at once.
# A date it cannot read exits 2 and runs nothing (fail closed). A clock read that fails while it waits exits 3 and runs nothing: `date`
# must exit 0 and print a plain number (digits only, no sign, no leading zero). Its own messages never kill it: a closed stdout is ignored.
# Test: scripts/test_start_at.sh
{   # the whole body is one command, read before it runs: an in-place edit cannot change what a running copy reads
set -u
say() { env printf '%s\n' "$*" 2>/dev/null; return 0; }   # sigpipe-guard: an external printf takes the SIGPIPE of a closed stdout, not this shell (a builtin printf would also replay its unwritten text into the next $( ) in bash 3.2)
[ $# -ge 2 ] || { echo "usage: start_at.sh 'YYYY-MM-DD HH:MM' command [args...]" >&2; exit 2; }
AT="$1"; shift
case "$AT" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]\ [0-9][0-9]:[0-9][0-9]) ;; *) echo "start_at: cannot read time '$AT'" >&2; exit 2;; esac   # strict-time
# BSD date (macOS) first, then GNU date (Linux); whole minutes (BSD would take the seconds from the clock)
target=$(date -j -f '%Y-%m-%d %H:%M:%S' "$AT:00" +%s 2>/dev/null || date -d "$AT" +%s 2>/dev/null) || { echo "start_at: cannot read time '$AT'" >&2; exit 2; }
# read it back: BSD date rolls an impossible date over (2026-02-31 becomes Mar 3), so a time that does not round-trip is refused
[ "$(date -d "@$target" '+%Y-%m-%d %H:%M' 2>/dev/null || date -r "$target" '+%Y-%m-%d %H:%M' 2>/dev/null)" = "$AT" ] || { echo "start_at: no such time '$AT'" >&2; exit 2; }   # strict-time
case "$target" in ''|*[!0-9]*) echo "start_at: cannot read time '$AT'" >&2; exit 2;; esac
POLL="${START_AT_POLL:-60}"
case "$POLL" in ''|*[!0-9]*) echo "start_at: START_AT_POLL must be a whole number of seconds, 1 or more" >&2; exit 2;; esac
[ "$POLL" -ge 1 ] 2>/dev/null || { echo "start_at: START_AT_POLL must be a whole number of seconds, 1 or more" >&2; exit 2; }   # 00 is not a wait
say "start_at: waiting until $AT (epoch $target, pid $$): $*"
# Fail closed: start only when a comparison PROVES the target is reached, and wait only when one PROVES it is not; a read that fails,
# prints no number, or cannot be compared (a number too big for the shell) proves neither, so exit 3 and start nothing.
while :; do
  now=$(date +%s 2>/dev/null) || { echo "start_at: cannot read the clock; starting nothing" >&2; exit 3; }   # clock-status
  case "$now" in ''|*[!0-9]*|0[0-9]*) echo "start_at: cannot read the clock; starting nothing" >&2; exit 3;; esac   # clock-read
  if [ "$now" -ge "$target" ] 2>/dev/null; then break; fi   # start-compare
  [ "$now" -lt "$target" ] 2>/dev/null || { echo "start_at: cannot compare the clock; starting nothing" >&2; exit 3; }   # wait-compare
  sleep "$POLL"
done
say "start_at: $(date '+%Y-%m-%d %H:%M:%S') starting: $*"
exec "$@"
}
