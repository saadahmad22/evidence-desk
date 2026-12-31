#!/usr/bin/env bash
# harness-selftest.sh — proves every hook blocks what it must and allows what it must, on THIS checkout.
# Run after cloning, after editing any hook, and from /onboard. Exit 0 = all pass.
# --no-gh-login declares a machine with no GitHub login (the same as EVIDENCE_DESK_NO_GH_LOGIN=1 in the environment, which Claude Code
# stops for approval in front of a command).
# The git cases run in scratch repositories this script builds from nothing (a bare remote and a clone, seeded with one file
# per lane), so they run the same on the template — where LEDGER/ holds only *.template.md — as on an onboarded fork.
set -u
case "${1:-}" in '') ;; --no-gh-login) export EVIDENCE_DESK_NO_GH_LOGIN=1;; *) echo "usage: harness-selftest.sh [--no-gh-login]" >&2; exit 2;; esac
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"; export CLAUDE_PROJECT_DIR="$ROOT"; H=.claude/hooks
# A run that was killed (kill -9, a closed machine) cannot put the user's own .leak-patterns back: the invented one it was testing
# with stays. The next run would then save that as the user's file and hand it back, so stop here, before anything is written.
# (ZZZZ[Q], not the plain word: the case "clean tree allowed" below needs a tree in which that word stands alone nowhere.)
if grep -qxE 'ZZQXV|ZZZZ[Q]|FND1|jane\[ \._-\]\?doe' .leak-patterns 2>/dev/null; then
  echo "STOP: .leak-patterns holds this self-test's invented words, not yours: an earlier run was killed before it could put your file back."
  echo "  Nothing was run or changed. Put your own .leak-patterns back, or delete the file if you had none, then run this again."
  for f in "${TMPDIR:-/tmp}"/tmp.*/tmp.*/lp.bak; do [ -f "$f" ] && echo "  A copy saved by a killed run is here (check that it is yours): $f"; done
  exit 2
fi
# Every case line also goes to $HARNESS_LOG, so a module's proof run from the loop below (scripts/harness_case.sh) reads
# this run's own cases instead of starting a second harness. A caller that set HARNESS_LOG keeps the file.
HL_OWN=""; if [ -z "${HARNESS_LOG:-}" ]; then HARNESS_LOG="$(mktemp)"; HL_OWN=1; fi; export HARNESS_LOG; : > "$HARNESS_LOG"
exec > >(tee -a "$HARNESS_LOG")
unset LANE2_OK
# One temp root per run: every mktemp here and every child (each selftest, git, the hooks) lands under it, so restore() sweeps it
# on any exit, and the last check below fails if a selftest left anything in it (scripts/fixtures/tmp_leak.py).
TR="$(mktemp -d)"; export TMPDIR="$TR"
pass=0; fail=0; skip=0; O="$(mktemp)"; SCR="$(mktemp -d)"; bak=""; pb=""
restore(){ [ -n "$bak" ] && [ -f "$bak" ] && mv "$bak" "$LR"; [ -n "$pb" ] && [ -f "$pb" ] && mv "$pb" .leak-patterns; [ -n "$HL_OWN" ] && rm -f "$HARNESS_LOG"; chmod -R u+rwx "$TR" 2>/dev/null; rm -rf "$TR"; }
trap restore EXIT; trap 'exit 130' INT TERM PIPE
t(){ # t <hook> <expected-rc> <json> <label>
  printf '%s' "$3" | "$H/$1" >"$O" 2>&1; rc=$?
  if [ "$rc" = "$2" ]; then pass=$((pass+1)); printf '  ✓ %-22s %s\n' "$1" "$4"; else fail=$((fail+1)); printf '  ✗ %-22s %s  (expected %s, got %s)\n' "$1" "$4" "$2" "$rc"; head -1 "$O" | sed 's/^/      /'; fi; }
# tq <hook> <expected-rc> <json> <label>: as t, but the hook starts now, at most four at a time, and tw prints the lines in the order given.
# Only for calls that read the same files and write none; whatever they read may change only after tw.
qn=0; qp=""; qd="$SCR/tq"; mkdir -p "$qd"
tq(){ printf '%s\n' "$1" "$2" "$4" >"$qd/$qn.what"; ( printf '%s' "$3" | "$H/$1" >"$qd/$qn.out" 2>&1; echo $? >"$qd/$qn.rc" ) & qp="$qp $!"
  qn=$((qn+1)); [ $((qn%4)) = 0 ] && { wait $qp; qp=""; }; return 0; }
tw(){ local k=0 h w l; [ -z "$qp" ] || wait $qp; while [ $k -lt $qn ]; do
    { read -r h; read -r w; IFS= read -r l; } <"$qd/$k.what"; rc=$(cat "$qd/$k.rc" 2>/dev/null || echo none)
    if [ "$rc" = "$w" ]; then pass=$((pass+1)); printf '  ✓ %-22s %s\n' "$h" "$l"; else fail=$((fail+1)); printf '  ✗ %-22s %s  (expected %s, got %s)\n' "$h" "$l" "$w" "$rc"; head -1 "$qd/$k.out" | sed 's/^/      /'; fi
    k=$((k+1)); done; rm -f "$qd"/*; qn=0; qp=""; }
ck(){ # ck <rc> <column> <label> [show]: a check that is not one hook call; with a 4th argument, a failure prints the output
  if [ "$1" = 0 ]; then pass=$((pass+1)); printf '  ✓ %-22s %s\n' "$2" "$3"; else fail=$((fail+1)); printf '  ✗ %-22s %s\n' "$2" "$3"; [ -n "${4:-}" ] && head -3 "$O" | sed 's/^/      /'; fi; return 0; }
sk(){ # sk <column> <why>: a check this machine cannot run, declared so. Printed, counted, and said again on the RESULT line.
  skip=$((skip+1)); printf '  - SKIP %-22s %s\n' "$1" "$2"; }
# rp <command>: the Bash payload Claude Code really sends — fields after "command" (a description with spaces), then "tool_use_id".
# A hook tested only on {"command":…} can pass every case and still misread the real thing; lane2-guard did.
rp(){ printf '{"session_id":"s","hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":"%s","description":"Push the commit to main","timeout":120000,"run_in_background":false},"tool_use_id":"toolu_01"}' "$1"; }
LR="LEDGER/last_run.md"
[ -x "$H/no-schedule.sh" ] || { echo "no hooks at $H — wrong directory?"; exit 2; }

echo "── prerequisites"
for c in bash git python3; do command -v $c >/dev/null && printf '  ✓ %s\n' "$c" || { printf '  ✗ %s missing\n' "$c"; fail=$((fail+1)); }; done
# gh missing or logged out is a failure, unless the machine is DECLARED to have no GitHub login (--no-gh-login):
# then every check that needs a real gh is skipped, printed and counted. The declaration never skips anything a working gh runs.
NOGH=""; why=""
if ! command -v gh >/dev/null; then why="gh missing"; elif ! gh auth status >/dev/null 2>&1; then why="gh not authenticated"; fi
if [ -z "$why" ]; then printf '  ✓ gh authenticated\n'
elif [ "${EVIDENCE_DESK_NO_GH_LOGIN:-}" = 1 ]; then NOGH=1; sk gh "$why: a machine declared with no login (--no-gh-login)"
else printf '  ✗ %s — PRs, review-lane2 and the orphan check need it (gh auth login; a machine with none: --no-gh-login)\n' "$why"; fail=$((fail+1)); fi
# Identity lives in a clone's own .git/config, which a fresh clone never carries, and the routine platform commits under its
# own: a ✗ here failed every correctly onboarded fork checked from a new clone. Unset is a warning; a personal address is too.
em="$(git config user.email || true)"; case "$em" in *users.noreply.github.com) printf '  ✓ commit email is no-reply\n';; "") printf '  ⚠ no git user.email in this clone — the routine platform sets its own; to commit from here: git config user.email <handle>@users.noreply.github.com\n';; *) printf '  ⚠ commit email is not the no-reply form — a personal address is permanent in history (value not printed)\n';; esac
python3 -c "import json;json.load(open('.claude/settings.json'))" 2>/dev/null && printf '  ✓ settings.json parses\n' || { printf '  ✗ settings.json invalid JSON\n'; fail=$((fail+1)); }
for f in $(python3 -c "import json,re;s=json.load(open('.claude/settings.json'));print(' '.join(sorted({h['command'].split('/')[-1] for e in s['hooks'].values() for g in e for h in g['hooks']})))"); do [ -x "$H/$f" ] && printf '  ✓ %s executable\n' "$f" || { printf '  ✗ %s missing or not executable\n' "$f"; fail=$((fail+1)); }; done
[ -x scripts/git-hooks/pre-push ] && [ -f scripts/routine_scope_guard.py ] && printf '  ✓ git pre-push hook + routine_scope_guard.py present\n' || { printf '  ✗ scripts/git-hooks/pre-push (executable) or scripts/routine_scope_guard.py missing\n'; fail=$((fail+1)); }

echo "── no-schedule (§B12)"
t no-schedule.sh 2 '{"tool_name":"CronCreate","tool_input":{"cron":"0 9 * * *"}}' "CronCreate blocked"
t no-schedule.sh 2 '{"tool_name":"ScheduleWakeup","tool_input":{"delaySeconds":60}}' "ScheduleWakeup blocked"
t no-schedule.sh 2 '{"tool_name":"RemoteTrigger","tool_input":{"action":"create","body":{}}}' "RemoteTrigger create blocked"
t no-schedule.sh 2 '{"tool_name":"RemoteTrigger","tool_input":{"action":"run","trigger_id":"x"}}' "RemoteTrigger run blocked"
t no-schedule.sh 0 '{"tool_name":"RemoteTrigger","tool_input":{"action":"list"}}' "RemoteTrigger list allowed"
t no-schedule.sh 2 '{"tool_name":"Bash","tool_input":{"command":"curl -X POST https://x/v1/code/triggers"}}' "curl to triggers API blocked"
t no-schedule.sh 0 '{"tool_name":"Bash","tool_input":{"command":"git status"}}' "plain bash allowed"
# design/runtimes.md §3 A.6: at(1), schtasks, a workflow gaining a schedule, the headless launcher from a session
t no-schedule.sh 2 '{"tool_name":"Bash","tool_input":{"command":"schtasks /create /tn x /tr y"}}' "schtasks /create blocked"
t no-schedule.sh 2 '{"tool_name":"Bash","tool_input":{"command":"echo run | at 10pm"}}' "piped into at(1) blocked"
t no-schedule.sh 2 '{"tool_name":"Bash","tool_input":{"command":"at now + 1 hour"}}' "at(1) at the start blocked"
t no-schedule.sh 0 '{"tool_name":"Bash","tool_input":{"command":"git commit -m \"look at 5 files\""}}' "at 5 inside a message allowed"
t no-schedule.sh 2 '{"tool_name":"Bash","tool_input":{"command":"python3 modules/reasoning/claude-code/src/run_headless.py --routine W --cap-usd 1"}}' "the headless launcher from a session blocked"
t no-schedule.sh 0 '{"tool_name":"Bash","tool_input":{"command":"python3 modules/reasoning/claude-code/src/run_headless.py --selftest"}}' "the launcher's --selftest allowed"
t no-schedule.sh 2 '{"tool_name":"Bash","tool_input":{"command":"python3 x/run_headless.py --selftest; python3 x/run_headless.py --routine W"}}' "a run chained after the selftest blocked"
t no-schedule.sh 2 '{"tool_name":"Write","tool_input":{"file_path":"/x/.github/workflows/s.yml","content":"on:\n  schedule:\n    - cron: \"0 9 * * 1\"\n"}}' "a workflow written with schedule: blocked"
t no-schedule.sh 0 '{"tool_name":"Write","tool_input":{"file_path":"/x/.github/workflows/s.yml","content":"on:\n  push:\n    branches: [main]\n"}}' "a workflow with no schedule allowed"
t no-schedule.sh 2 '{"tool_name":"Edit","tool_input":{"file_path":"/x/.github/workflows/s.yml","old_string":"on:","new_string":"on:\n  schedule:\n"}}' "an edit adding schedule: to a workflow blocked"
t no-schedule.sh 0 '{"tool_name":"Write","tool_input":{"file_path":"/x/notes.md","content":"schedule: weekly\n"}}' "schedule: in a non-workflow file allowed"

echo "── no-git-dir-write"
# The file tools went around the Bash hooks: a Write could replace the pre-push hook or set core.hooksPath in .git/config.
t no-git-dir-write.sh 2 '{"tool_name":"Write","tool_input":{"file_path":".git/hooks/pre-push"}}' "Write to .git/hooks/pre-push → BLOCKED"
t no-git-dir-write.sh 2 "{\"tool_name\":\"Edit\",\"tool_input\":{\"file_path\":\"$ROOT/.git/config\"}}" "Edit of .git/config (absolute path) → BLOCKED"
t no-git-dir-write.sh 2 '{"tool_name":"Write","tool_input":{"file_path":"/elsewhere/another-repo/.git/hooks/pre-push"}}' "Write into ANY repo's .git (by its path alone) → BLOCKED"
# A git directory whose path holds no "/.git/" (git init --separate-git-dir): only the resolved-path test can see it.
git init -q --separate-git-dir="$SCR/sep.gitdir" "$SCR/sep" >/dev/null 2>&1
CLAUDE_PROJECT_DIR="$SCR/sep" t no-git-dir-write.sh 2 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$SCR/sep.gitdir/hooks/pre-push\"}}" "Write into a separate git directory (no /.git/ in its path) → BLOCKED"
t no-git-dir-write.sh 0 '{"tool_name":"Write","tool_input":{"file_path":"TESTS/RUN_W-9999-01-01.md"}}' "Write to a report → allowed"
t no-git-dir-write.sh 0 '{"tool_name":"Write","tool_input":{"file_path":".github/workflows/x.yml"}}' "Write under .github/ → allowed"
echo "── no-overwrite-run"
tmp="TESTS/RUN_Z-9999-01-01.md"; mkdir -p TESTS; : > "$tmp"
t no-overwrite-run.sh 2 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$tmp\"}}" "existing report blocked"
rm -f "$tmp"
t no-overwrite-run.sh 0 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$tmp\"}}" "new report allowed"
t no-overwrite-run.sh 0 '{"tool_name":"Write","tool_input":{"file_path":"LEDGER/theses.md"}}' "non-report allowed"

echo "── lane2-guard"
t lane2-guard.sh 0 '{"tool_name":"Bash","tool_input":{"command":"git push -u origin w-2026-01-01-x"}}' "branch push allowed"
t lane2-guard.sh 0 '{"tool_name":"Bash","tool_input":{"command":"ls"}}' "non-push allowed"
t lane2-guard.sh 0 '{"tool_name":"Bash","tool_input":{"command":"git push origin main # lane2-ok"}}' "override allowed"
t lane2-guard.sh 0 "$(rp 'git push origin main # lane2-ok')" "real payload: override allowed"

# ── Scratch repositories. Their git runs with no global or system config, so a signing key, an init template or a
# core.hooksPath on this machine cannot change what the cases mean (this clone's own hooksPath is reported at the end).
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
SEED="OPERATOR.md RUNNERS/_SHARED.md PROMPTS/_CORE.md LEDGER/CLAUDE.md LEDGER/screen_ledger.md LEDGER/trades.md LEDGER/theses.md LEDGER/watchlist.md LEDGER/adjustment.md INPUTS/portfolio.md INPUTS/standard.md LEDGER/signals.md LEDGER/allocation_rules.md LEDGER/run_log.md LEDGER/last_run.md LEDGER/x_queue.md TESTS/.keep DIGEST/.keep"
mk(){ # mk <dir>: <dir>/r.git (bare remote) and <dir>/c (a clone on main, tracking it), seeded and pushed
  git init -q --bare "$1/r.git" >/dev/null 2>&1; git -C "$1/r.git" symbolic-ref HEAD refs/heads/main
  git init -q "$1/c" >/dev/null 2>&1; git -C "$1/c" symbolic-ref HEAD refs/heads/main
  git -C "$1/c" config user.name t; git -C "$1/c" config user.email t@t
  for f in $SEED; do mkdir -p "$1/c/$(dirname "$f")"; echo seed > "$1/c/$f"; done
  git -C "$1/c" add -A && git -C "$1/c" commit -qm seed && git -C "$1/c" remote add origin "$1/r.git" && git -C "$1/c" push -q -u origin main; }

echo "── lane2-guard: lane membership, destinations, real payloads (scratch remote)"
# The cases above only ever ALLOW, so a wrong LANE2 regex could not fail them — that is how two Lane 1 files once sat in it and
# pushed a weekly run's signal register into an unrelated PR. Every Lane 2 file must be refused, and the Lane 1 files let through.
L2="$SCR/l2"; mk "$L2"; lg(){ git -C "$L2/c" "$@"; }; export CLAUDE_PROJECT_DIR="$L2/c"
l2c(){ echo x >> "$L2/c/$1" && lg commit -qam "edit $1"; }
P='{"tool_name":"Bash","tool_input":{"command":"git push origin main"}}'
for f in LEDGER/screen_ledger.md LEDGER/trades.md LEDGER/theses.md LEDGER/watchlist.md LEDGER/adjustment.md INPUTS/portfolio.md INPUTS/standard.md; do
  l2c "$f"; t lane2-guard.sh 2 "$P" "${f#*/} → main BLOCKED (Lane 2)"; lg reset -q --hard origin/main
done
# A decision file renamed away left main unreviewed: with rename detection on (git's default) the diff named only the new path.
lg mv LEDGER/trades.md LEDGER/archive_trades.md && lg commit -qm "archive the trade log"
t lane2-guard.sh 2 "$P" "trades.md renamed away → main BLOCKED (Lane 2)"; lg reset -q --hard origin/main
for f in LEDGER/signals.md LEDGER/allocation_rules.md LEDGER/run_log.md LEDGER/last_run.md LEDGER/x_queue.md; do
  l2c "$f"; t lane2-guard.sh 0 "$P" "${f#*/} → main allowed (Lane 1)"
done
# The destination decides, not the branch you are on. An earlier version counted any `origin HEAD…` as a branch push and skipped
# a detached HEAD, so HEAD:main — what a detached cloud clone reaches for — carried decision files through.
l2c LEDGER/screen_ledger.md
pj(){ printf '{"tool_name":"Bash","tool_input":{"command":"git push %s"}}' "$1"; }
t lane2-guard.sh 2 "$(pj '-u origin HEAD')" "bare HEAD on main, carrying screen_ledger → BLOCKED"
sha="$(lg rev-parse HEAD)"; lg checkout -q --detach
t lane2-guard.sh 2 "$(pj 'origin HEAD:main')"                 "detached HEAD:main → BLOCKED"
t lane2-guard.sh 2 "$(pj 'origin HEAD:refs/heads/main 2>&1')" "detached HEAD:refs/heads/main → BLOCKED"
t lane2-guard.sh 2 "$(pj 'origin +HEAD:main')"                "detached +HEAD:main → BLOCKED"
t lane2-guard.sh 2 "$(pj "origin $sha:main")"                 "detached <sha>:main → BLOCKED"
t lane2-guard.sh 2 "$(pj 'origin main')"                      "detached, bare main (local main carries it) → BLOCKED"
t lane2-guard.sh 0 "$(pj 'origin HEAD:w-9999-01-01-x')"       "detached HEAD:<branch> → allowed"
lg checkout -q -B l1only origin/main; l2c LEDGER/signals.md; lg checkout -q --detach
t lane2-guard.sh 0 "$(pj 'origin HEAD:main')"                 "detached HEAD:main, only signals → allowed (Lane 1)"
# The same pushes in the real payload. A sed that took the command up to the payload's last `"}` glued '","description":…' onto
# the last word, and every BLOCKED case below passed — `git push origin main` from main included.
lg checkout -q main
t lane2-guard.sh 2 "$(rp 'git push origin main')"                  "real payload: on main, push origin main → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git push')"                              "real payload: on main, bare git push → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git status\ngit push origin HEAD:main')" "real payload: the push on a second line → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git push origin \"HEAD:main\"')"         "real payload: quoted \"HEAD:main\" → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git push origin $SHA:refs/heads/main')"  "real payload: a source naming no commit → BLOCKED"
# Every spelling of the same push is the same push. A matcher that knew only `git push` let `git -C . push origin main` and
# `(cd x && git push origin main)` through, and the git hook is not installed everywhere (core.hooksPath, a foreign hook).
t lane2-guard.sh 2 "$(rp 'git -C . push origin main')"                "real payload: git -C <dir> push origin main → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -c k=v --no-pager push origin main')"   "real payload: git -c k=v --no-pager push → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -C \"a b\" push origin main')"          "real payload: git -C \"<dir with a space>\" push → BLOCKED"
t lane2-guard.sh 2 "$(rp '(cd . && git push origin main)')"           "real payload: in a subshell, refspec 'main)' → BLOCKED"
t lane2-guard.sh 2 "$(rp 'bash -c \"git push origin main\"')"         "real payload: inside bash -c \"…\" → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -c user.name=\"a b\" push origin main')"      "real payload: a -c value mixing quoted and bare text → BLOCKED"
t lane2-guard.sh 2 "$(rp '`git push origin main`')"                       "real payload: inside backticks → BLOCKED"
t lane2-guard.sh 2 "$(rp '\\git push origin main')"                       "real payload: \\git (alias bypass) → BLOCKED"
t lane2-guard.sh 2 "$(rp 'bash <<EOF\ngit push origin main\nEOF')"        "real payload: a heredoc a shell reads → BLOCKED"
# A commit message, a PR body or a report heredoc that MENTIONS the push is refused like one, by design: telling text from a
# command in a hook opened a new way to hide a real push every time it was tried (scripts/matcher-cases.tsv). Rephrase the text.
t lane2-guard.sh 2 "$(rp 'git commit -qm \"W-9999-01-01: trim (do not git push origin main)\"')" "real payload: a commit message quoting the push → refused by design"
t lane2-guard.sh 2 "$(rp 'gh pr create --title x --body \"never merge by hand with git push origin main\"')" "real payload: a PR body quoting the push → refused by design"
t lane2-guard.sh 2 "$(rp 'cat > TESTS/RUN_W-9999-01-01.md <<EOF\nmain untouched (no git push origin main)\nEOF')" "real payload: a report heredoc quoting the push → refused by design"
t lane2-guard.sh 2 "$(rp 'git push -o ci.skip origin')"               "real payload: -o <value>, no refspec, on main → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git push origin @')"                        "real payload: @ (HEAD) while on main → BLOCKED"
t lane2-guard.sh 0 "$(rp 'git -C . push origin w-9999-01-01-x')"      "real payload: git -C <dir> push of a branch → allowed"
t lane2-guard.sh 0 "$(rp 'git log --oneline --grep push')"            "real payload: 'push' as a word, not the subcommand → allowed"
lg checkout -q --detach l1only
t lane2-guard.sh 0 "$(rp 'git push origin HEAD:main')"             "real payload: detached HEAD:main, only signals → allowed"
t lane2-guard.sh 0 "$(rp 'git push -u origin w-9999-01-01-x')"     "real payload: branch push → allowed"
# What a push ADDS to main, not how main moved meanwhile. A tree diff (origin/main..<src>) also counted what main had gained:
# a routine's Lane-1-only push, made after a decision PR merged on main, was refused as Lane 2 and handed the override, when
# main had only moved — git refuses that push itself (non-fast-forward) and the runner's answer is `git pull --rebase`.
MM="$SCR/mm"; mk "$MM"; mg(){ git -C "$MM/c" "$@"; }; export CLAUDE_PROJECT_DIR="$MM/c"
git clone -q "$MM/r.git" "$MM/o" && git -C "$MM/o" config user.email t@t && git -C "$MM/o" config user.name t \
  && echo pr >> "$MM/o/LEDGER/trades.md" && git -C "$MM/o" commit -qam "Merge pull request: a decision" && git -C "$MM/o" push -q origin main
echo r > "$MM/c/TESTS/RUN_W-9999-01-01.md"; echo row >> "$MM/c/LEDGER/run_log.md"; mg add TESTS/RUN_W-9999-01-01.md LEDGER/run_log.md; mg commit -qm "W-9999-01-01: report"
t lane2-guard.sh 0 "$(rp 'git push origin main')"          "main moved by a merged PR under a Lane-1-only routine commit → not refused as Lane 2"
t lane2-guard.sh 2 "$(rp 'git push origin +HEAD:main')"    "the same push forced (+): it would revert main's decision file → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git push --force origin main')"  "the same push with --force → BLOCKED"
# No main on the remote yet (a fork made as git init + an empty private remote): every file is new, so the first push of an
# onboarded tree carries Lane 2 files. A diff against an origin/main that does not exist errored, read as nothing, and passed.
NR="$SCR/nr"; git init -q --bare "$NR/r.git"; git init -q "$NR/c"; nr(){ git -C "$NR/c" "$@"; }
nr symbolic-ref HEAD refs/heads/main; nr config user.email t@t; nr config user.name t; mkdir -p "$NR/c/LEDGER"; echo x > "$NR/c/LEDGER/screen_ledger.md"
nr add -A; nr commit -qm "onboard: all groups"; nr remote add origin "$NR/r.git"; export CLAUDE_PROJECT_DIR="$NR/c"
t lane2-guard.sh 2 "$(rp 'git push -u origin main')"       "first push to a remote with no main, carrying screen_ledger → BLOCKED"
export CLAUDE_PROJECT_DIR="$ROOT"

echo "── routine-scope-guard"
# A checker that never fired proves nothing: each routine's real output must pass, and each shape of a stale-tree commit must
# be flagged. sc <expected-rc> <subject> <label> <shell…> makes one commit in the scratch clone and judges it alone.
SG="$SCR/sg"; mk "$SG"; sg(){ git -C "$SG/c" "$@"; }; GD="$ROOT/scripts/routine_scope_guard.py"
sc(){ want="$1"; subj="$2"; lab="$3"; shift 3
  ( cd "$SG/c" && eval "$*" ) && sg add -A && sg commit -q --allow-empty -m "$subj"
  ( cd "$SG/c" && python3 -B "$GD" HEAD >"$O" 2>&1 ); rc=$?; [ "$rc" = "$want" ]; ck $? routine_scope_guard "$lab" show; }
sc 0 "W-9999-01-01: report"       "W adds its report, appends run_log → clean"          'echo r > TESTS/RUN_W-9999-01-01.md; echo row >> LEDGER/run_log.md'
sc 0 "B-9999-01-01: weekly brief" "B adds its brief → clean"                            'echo b > DIGEST/9999-01-01.md'
sc 0 "M-9999-01-01: review"       "M adds a dated look-through, reconciles portfolio → clean" 'mkdir -p REFERENCE; echo l > REFERENCE/lookthrough_9999-01-01.md; echo x >> INPUTS/portfolio.md'
sc 0 "D-9999-01-01: discovery"    "D adds a dated discovery file → clean"               'mkdir -p REFERENCE; echo d > REFERENCE/discovery_9999-01-01.md'
sc 0 "onboard: group 0"           "a human commit is not judged → clean"                'echo x >> PROMPTS/_CORE.md'
sc 2 "B-9999-01-08: weekly brief" "B also touching the ledger → flagged"                'echo b > DIGEST/9999-01-08.md; echo x >> LEDGER/run_log.md'
sc 2 "W-9999-01-08: report"       "W deleting a ledger file → flagged"                  'git rm -q LEDGER/x_queue.md'
sc 2 "W-9999-01-09: report"       "W editing the shared rules → flagged"                'echo x >> RUNNERS/_SHARED.md'
sc 2 "M-9999-01-09: review"       "M editing LEDGER/CLAUDE.md → flagged"                'echo x >> LEDGER/CLAUDE.md'
sc 2 "M-9999-01-10: review"       "M overwriting a dated REFERENCE file → flagged"      'echo y >> REFERENCE/lookthrough_9999-01-01.md'
sc 0 "X-9999-01-11: deep dive"     "X adds its report and a queue row → clean"           'echo r > TESTS/RUN_X-ZZZ-9999-01-11.md; echo x >> LEDGER/x_queue.md'
sc 2 "X-9999-01-12: deep dive"     "X editing a prompt → flagged"                        'echo x >> PROMPTS/_CORE.md'
sc 2 "D-9999-01-12: discovery"     "D deleting the shared rules → flagged"               'git rm -q RUNNERS/_SHARED.md'
sc 2 "Q-9999-01-10: allocation"   "Q deleting OPERATOR.md → flagged"                    'git rm -q OPERATOR.md'
sc 0 "S-9999-01-01: screen"       "S adds its report, its reading and a run_log row → clean" 'echo r > TESTS/RUN_S-9999-01-01.md; echo r > TESTS/RUN_S-9999-01-01-read.md; echo row >> LEDGER/run_log.md'
sc 2 "S-9999-01-02: screen"       "S also touching the standard (a routine row's file) → flagged" 'echo r > TESTS/RUN_S-9999-01-02.md; echo x >> INPUTS/standard.md'
sc 2 "S-9999-01-03: screen"       "S overwriting its own report → flagged"              'echo y >> TESTS/RUN_S-9999-01-01.md'
sc 2 "S-9999-01-04: screen"       "S writing another letter's ledger file → flagged"    'echo x >> LEDGER/signals.md'
# Its recovery recipe, followed literally without `git add`, restored files git never staged, and committed nothing.
grep -qF '> <path>; git add <path>' "$O"; ck $? routine_scope_guard "a violation's recovery recipe stages what it restores (git add)" show
( cd "$SG/c" && python3 -B "$GD" "$(git rev-list --max-parents=0 HEAD)" >"$O" 2>&1 ); ck $? routine_scope_guard "a root commit is read, not a git error" show
# A merge commit is judged against its first parent: `git diff-tree <merge>` alone prints nothing, so a routine-subject merge
# that deleted a prompt passed as clean.
sg checkout -q -b side; echo s > "$SG/c/TESTS/side.md"; sg add -A; sg commit -qm "a note"; sg checkout -q main
sg merge -q --no-ff --no-commit side >/dev/null 2>&1; sg rm -q PROMPTS/_CORE.md; printf 'x' > "$SG/c/TESTS/$(printf 'caf\303\251').md"; sg add -A; sg commit -qm "W-9999-01-13: merge"
( cd "$SG/c" && python3 -B "$GD" HEAD >"$O" 2>&1 ); rc=$?
[ "$rc" = 2 ] && grep -q 'D PROMPTS/_CORE.md' "$O" && [ "$(grep -c '^      ' "$O")" = 1 ]
ck $? routine_scope_guard "a routine-subject merge deleting a prompt → flagged, and only that (a non-ASCII TESTS/ name read whole)" show
# And through the hook, on a push: a routine commit that deletes a rules file is blocked; one that adds a report is not.
sg reset -q --hard origin/main; export CLAUDE_PROJECT_DIR="$SG/c"
echo x > "$SG/c/TESTS/RUN_W-9999-01-02.md"; sg add -A; sg commit -qm "W-9999-01-02: report"
t lane2-guard.sh 0 "$P" "routine adds a TESTS report → allowed"
sg rm -q OPERATOR.md; sg commit -qm "B-9999-01-02: weekly brief"
t lane2-guard.sh 2 "$P" "routine commit deleting OPERATOR.md → BLOCKED"
t lane2-guard.sh 0 "$(rp 'git push origin main # scope-ok')" "the same with a human's '# scope-ok' → allowed"
export CLAUDE_PROJECT_DIR="$ROOT"

echo "── stale clone (one-call checkout + reset --soft + commit + push, replayed)"
# A cloud clone can start DETACHED at the newest main, beside a local main and an origin/main cached when its environment was
# built. A weekly-brief run ran checkout main + reset --soft + add + commit + push as ONE call and committed a week-old tree.
ST="$SCR/st"; mk "$ST"; g(){ git -C "$ST/c" "$@"; }; OLD="$(g rev-parse HEAD)"
echo new > "$ST/c/PROMPTS/NEW_RULE.md"; echo more >> "$ST/c/RUNNERS/_SHARED.md"; echo verdict >> "$ST/c/LEDGER/screen_ledger.md"
g add -A; g commit -qm "a week of new rules and a merged decision"; g push -q origin main; TIP="$(g rev-parse HEAD)"
stale_refs(){ g branch -q -f main "$OLD"; g update-ref refs/remotes/origin/main "$OLD"; }
g checkout -q --detach "$TIP"; stale_refs; export CLAUDE_PROJECT_DIR="$ST/c"
printf '{}' | "$H/session-start.sh" >"$O" 2>&1
[ "$(g rev-parse main)" = "$TIP" ] && [ "$(g rev-parse origin/main)" = "$TIP" ]; ck $? session-start.sh "detached clone: stale main + origin/main moved to the tip" show
[ -x "$ST/c/.git/hooks/pre-push" ] && [ -f "$ST/c/.git/hooks/routine_scope_guard.py" ]; ck $? session-start.sh "git pre-push hook installed"
# Only forward: a local main holding a commit origin lacks is left alone — moving it would strand that work in the reflog.
FW="$SCR/fw"; mk "$FW"; echo z >> "$FW/c/LEDGER/run_log.md"; git -C "$FW/c" commit -qam "not pushed yet"; ahead="$(git -C "$FW/c" rev-parse main)"
git -C "$FW/c" checkout -q --detach origin/main; CLAUDE_PROJECT_DIR="$FW/c" "$H/session-start.sh" </dev/null >"$O" 2>&1
[ "$(git -C "$FW/c" rev-parse main)" = "$ahead" ] && grep -q 'left alone' "$O"; ck $? session-start.sh "detached, with a local main ahead of origin → main left alone, and said so" show
stale_refs   # as if that fetch had failed
B='git checkout -q main 2>&1; git reset -q --soft origin/main 2>/dev/null; git status -sb | head -3; git add DIGEST/9999-01-01.md && git commit -q -m \"B-9999-01-01: weekly brief\" && git push origin main'
t lane2-guard.sh 2 "{\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"$B\"}}" "the one-call stale-tree command → BLOCKED"
t lane2-guard.sh 2 '{"tool_name":"Bash","tool_input":{"command":"git reset -q --soft HEAD~1"}}' "git reset --soft → BLOCKED"
t lane2-guard.sh 2 '{"tool_name":"Bash","tool_input":{"command":"git checkout main"}}' "checkout of a stale main → BLOCKED"
t lane2-guard.sh 2 '{"tool_name":"Bash","tool_input":{"command":"git push --no-verify origin main"}}' "push --no-verify → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git checkout main')"                "real payload: checkout of a stale main → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git reset -q --soft HEAD~1')"       "real payload: git reset --soft → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git push --no-verify origin main')" "real payload: push --no-verify → BLOCKED"
t lane2-guard.sh 0 '{"tool_name":"Bash","tool_input":{"command":"git fetch -q origin main && git checkout -q -B main FETCH_HEAD"}}' "checkout -B main FETCH_HEAD → allowed"
t lane2-guard.sh 0 "$(rp 'git checkout main # scope-ok')"     "real payload: a human's '# scope-ok' → allowed"
# The incident's own spelling, and the others git accepts: global options, a subshell, and any unambiguous prefix of a long
# option (`--qui` is --quiet, `--so` is --soft). A list of known flags would let an abbreviation through.
t lane2-guard.sh 2 "$(rp 'git checkout -q main 2>&1')"            "real payload: checkout -q of a stale main (the incident's form) → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git checkout -qf main')"                "real payload: combined short flags (-qf) on a stale main → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -C . checkout main')"               "real payload: git -C <dir> checkout of a stale main → BLOCKED"
t lane2-guard.sh 2 "$(rp '(git switch --qui main)')"              "real payload: (switch --qui main) in a subshell → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -C . reset --soft HEAD~1')"         "real payload: git -C <dir> reset --soft → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git reset --so HEAD~1')"                "real payload: reset --so, which git reads as --soft → BLOCKED"
t lane2-guard.sh 0 "$(rp 'git switch -q -C main FETCH_HEAD')"     "real payload: switch -C main FETCH_HEAD (main reset to the tip) → allowed"
# --no-verify on a BRANCH push, where nothing else can refuse it (no Lane 2 file, no routine commit). A push to main carrying a
# decision file is refused by the Lane 2 check whether this test fires or not, so cases of that kind never pinned it.
t lane2-guard.sh 2 "$(rp 'git push --no-verify -u origin w-9999-01-01-x')"          "push --no-verify of a branch → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -C . push --no-verify origin w-9999-01-01-x')"        "git -C <dir> push --no-verify of a branch → BLOCKED"
t lane2-guard.sh 2 "$(rp '(git push --no-verify origin w-9999-01-01-x)')"           "(git push --no-verify …) in a subshell → BLOCKED"
t lane2-guard.sh 2 "$(rp 'bash -c \"git push --no-verify origin w-9999-01-01-x\"')" "bash -c \"git push --no-verify …\" → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git --no-pager push origin w-9999-01-01-x --no-veri')"    "--no-veri, abbreviated, after the refspec → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -C a\\ b push --no-verify origin w-9999-01-01-x')"   "git -C a\\ b (escaped space) push --no-verify of a branch → BLOCKED"
t lane2-guard.sh 2 "$(rp 'git -c credential.helper=\"!gh auth git-credential\" push --no-verify origin w-9999-01-01-x')" "gh's credential-helper -c form, push --no-verify of a branch → BLOCKED"
t lane2-guard.sh 0 "$(rp 'git push -u origin w-9999-01-01-x')"                      "the same branch push without it → allowed"
# The same call with the Claude hook out of the way: git's own pre-push hook must refuse it at the real push.
g update-ref refs/remotes/origin/main "$TIP"; echo brief > "$ST/c/DIGEST/9999-01-01.md"
g checkout -q main 2>/dev/null; g reset -q --soft origin/main; g add DIGEST/9999-01-01.md && g commit -qm "B-9999-01-01: weekly brief"
g push -q origin main >"$O" 2>&1; rc=$?   # the stale tree reverts a Lane 2 file too: name the scope check, or a Lane 2 refusal would hide it
[ "$rc" != 0 ] && grep -q 'pre-push hook (routine scope)' "$O" && [ "$(git -C "$ST/r.git" rev-parse main)" = "$TIP" ]; ck $? pre-push "the stale-tree commit is refused at the push (routine scope); remote untouched" show
# And the commit recipe a routine follows goes through — for a research letter and for the brief.
g checkout -q -f --detach "$TIP"; rm -f "$ST/c/DIGEST/9999-01-01.md"; echo x > "$ST/c/TESTS/RUN_W-9999-01-01.md"
g fetch -q origin main && g checkout -q -B main FETCH_HEAD && g add TESTS/RUN_W-9999-01-01.md && g commit -qm "W-9999-01-01: report"
g push -q origin main >"$O" 2>&1; rc=$?
[ "$rc" = 0 ] && [ "$(git -C "$ST/r.git" rev-parse main)" = "$(g rev-parse HEAD)" ]; ck $? pre-push "the documented recipe pushes a clean routine commit" show
echo brief > "$ST/c/DIGEST/9999-01-08.md"
g fetch -q origin main && g checkout -q -B main FETCH_HEAD && g add DIGEST/9999-01-08.md && [ "$(g diff --cached --name-status HEAD)" = "$(printf 'A\tDIGEST/9999-01-08.md')" ] && g commit -qm "B-9999-01-08: weekly brief"
g push -q origin main >"$O" 2>&1; rc=$?
[ "$rc" = 0 ] && [ "$(git -C "$ST/r.git" rev-parse main)" = "$(g rev-parse HEAD)" ]; ck $? pre-push "the brief's recipe (one staged file, checked) pushes" show
# A branch that merges main is not judged for main's history. Once a bad routine commit is on main for good (it reached main
# where no hook ran), a PR branch cut before it that merges main must still push — the first version judged $old..$new and
# blocked such a branch as if it had written that commit.
g checkout -q -B pre origin/main; echo z > "$ST/c/TESTS/pre.md"; g add TESTS/pre.md; g commit -qm "a note"; g push -q origin pre
g checkout -q -B main origin/main; g rm -q OPERATOR.md; g commit -qm "B-9999-01-15: weekly brief"
g push -q origin main >"$O" 2>&1; rc=$?
[ "$rc" != 0 ] && grep -q 'pre-push hook (routine scope)' "$O"; ck $? pre-push "a brief that deletes OPERATOR.md is refused at the push" show
g push -q --no-verify origin main >/dev/null 2>&1   # …and lands anyway, where no hook runs
g checkout -q pre && g fetch -q origin && g merge -q --no-edit origin/main >/dev/null 2>&1
g push -q origin pre >"$O" 2>&1; ck $? pre-push "a branch cut before a bad commit on main, that merges main, still pushes" show
# session-start installs the git hook only into the clone's own hooks directory, and never over someone else's hook.
# git-lfs writes its own pre-push into a repository it is set up in: the wall is then silently absent, so the banner names it.
FH="$SCR/fh"; mk "$FH"; printf '#!/bin/sh\ncommand -v git-lfs >/dev/null 2>&1 || exit 0\ngit lfs pre-push "$@"\n' > "$FH/c/.git/hooks/pre-push"; chmod +x "$FH/c/.git/hooks/pre-push"; cp "$FH/c/.git/hooks/pre-push" "$SCR/foreign"
CLAUDE_PROJECT_DIR="$FH/c" "$H/session-start.sh" </dev/null >"$O" 2>&1
cmp -s "$FH/c/.git/hooks/pre-push" "$SCR/foreign" && grep -q 'another pre-push hook' "$O"; ck $? session-start.sh "a pre-push hook it did not install is left alone, and said so" show
grep -q "git-lfs's" "$O" && grep -q 'Lane 2 / leak / routine scope check is NOT installed' "$O"; ck $? session-start.sh "…naming git-lfs as its owner, and all three checks it lacks" show
LANE2_OK=1 CLAUDE_PROJECT_DIR="$FH/c" "$H/session-start.sh" </dev/null >"$O" 2>&1
grep -q 'LANE2_OK is set in this session' "$O"; ck $? session-start.sh "LANE2_OK in the session's environment → warned before the first command" show
rm -f "$FH/c/.git/hooks/pre-push"; git -C "$FH/c" config core.hooksPath "$SCR/shared-hooks"
CLAUDE_PROJECT_DIR="$FH/c" "$H/session-start.sh" </dev/null >"$O" 2>&1
[ ! -e "$SCR/shared-hooks/pre-push" ] && [ ! -e "$FH/c/.git/hooks/pre-push" ] && grep -q 'core.hooksPath is set' "$O"; ck $? session-start.sh "core.hooksPath set → installs nothing there, and says so" show
export CLAUDE_PROJECT_DIR="$ROOT"

echo "── leaks at the git push"
# The Claude hooks read command TEXT; a push from a script, an interpreter or the operator's terminal never meets them. The git
# pre-push hook sweeps every version of every file the pushed commits add or change, so a push the matcher cannot read is still
# swept — and a leak a later commit deletes is still refused, because it would stay in history. An adversarial pass found the
# sweep passing without a word, each a case below: a file changed rather than added, a branch, a root commit, a quoted name, a
# merge, a malformed pattern, a remote tip never fetched, a type change, a tag on a blob, a missing piece, a second remote.
LV="$SCR/lv"; mk "$LV"; lv(){ git -C "$LV/c" "$@"; }; rv(){ git -C "$LV/r.git" rev-parse -q --verify "$1"; }
mkdir -p "$LV/c/scripts" && cp scripts/leak-sweep.sh "$LV/c/scripts/" && cp scripts/git-hooks/pre-push "$LV/c/.git/hooks/pre-push" \
  && cp scripts/routine_scope_guard.py "$LV/c/.git/hooks/" && chmod +x "$LV/c/.git/hooks/pre-push"
LPAT='[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\njane[ ._-]?doe\n[exempt]\n'; printf "$LPAT" > "$LV/c/.leak-patterns"
lv add scripts .leak-patterns && lv commit -qm "notes: sweep" && lv push -q origin main 2>/dev/null
# pz <1 refused|0 pushed> <remote ref> <label> <push args…>: a push from the scratch clone, as from a terminal (no Claude hook).
# Refused means a non-zero exit AND the remote ref unmoved.
pz(){ want="$1"; ref="$2"; lab="$3"; shift 3; before="$(rv "$ref")"; lv push -q "$@" >"$O" 2>&1; rc=$?
  if [ "$want" = 1 ]; then [ "$rc" != 0 ] && [ "$(rv "$ref")" = "$before" ]; else [ "$rc" = 0 ]; fi; ck $? pre-push "$lab" show; }
v0="$(rv main)"; echo "ZZQXV here" > "$LV/c/notes.md"
lv add notes.md && lv commit -qm "notes: a leak"
(cd "$LV/c" && python3 -c "import subprocess,sys; sys.exit(subprocess.run(['git','push','-q','origin','main'],capture_output=True).returncode)") >"$O" 2>&1; rc=$?
[ "$rc" != 0 ] && [ "$(rv main)" = "$v0" ]; ck $? pre-push "a push from python's subprocess, its commit holding a pattern → refused (leaks); remote untouched"
lv rm -q notes.md && lv commit -qm "notes: remove the leak"
pz 1 main "a leak added, then deleted by a later commit → still refused (it would stay in history)" origin main
lv reset -q --hard "$v0"; echo "nothing to see" > "$LV/c/notes.md"; lv add notes.md && lv commit -qm "notes: clean"
pz 0 main "a clean commit → pushed" origin main; v1="$(rv main)"
echo "ZZQXV" >> "$LV/c/notes.md"; lv commit -qam "notes: more"
pz 1 main "a leak appended to a file already tracked (M, not A) → refused" origin main; lv reset -q --hard "$v1"
# For main the remote's own tip says what it lacks, not the tracking ref: moving refs/remotes/origin/main hid every commit.
echo "ZZQXV" > "$LV/c/t.md"; lv add t.md; lv commit -qm "notes: t"; lv rm -q t.md; lv commit -qm "notes: t gone"; lv update-ref refs/remotes/origin/main HEAD
pz 1 main "refs/remotes/origin/main moved onto HEAD (git update-ref) → still swept from the remote's own tip, refused" origin main
lv update-ref refs/remotes/origin/main "$v1"; lv reset -q --hard "$v1"
lv checkout -q -b w-9999-01-01-leak; echo "ZZQXV" > "$LV/c/b.md"; lv add b.md; lv commit -qm "notes: b"
pz 1 refs/heads/w-9999-01-01-leak "a leak on a branch push, not main → refused" -u origin HEAD; lv checkout -q main; lv branch -q -D w-9999-01-01-leak
printf 'ZZQXV' > "$LV/c/résumé.md"; lv add -A; lv commit -qm "notes: accented"
pz 1 main "a leak in a non-ASCII file name (git C-quotes it) → refused" origin main; lv reset -q --hard "$v1"
grep -q 'adds text matching' "$O"; ck $? pre-push "…as a hit: the file was read, its quoted name was not taken for a path" show
printf 'ZZQXV' > "$LV/c/$(printf 'a\nb.md')"; lv add -A; lv commit -qm "notes: newline"
pz 1 main "a leak in a file name holding a newline → refused" origin main; lv reset -q --hard "$v1"
grep -q 'adds text matching' "$O"; ck $? pre-push "…as a hit, the name read whole (NUL-separated)" show
# Names: a pattern in a file name or a pushed ref name, the content harmless. Each mutant switches its check off and must push.
echo harmless > "$LV/c/ZZQXV_study.md"; lv add -A; lv commit -qm "notes: study"
pz 1 main "a held ticker in a FILE NAME, the content harmless → refused" origin main; lv reset -q --hard "$v1"
lv branch -q -f zzqxv-study "$v1"
pz 1 refs/heads/zzqxv-study "a held ticker in a BRANCH NAME, no new commit → refused" origin zzqxv-study
grep -q 'the name of refs/heads/zzqxv-study' "$O"; ck $? pre-push "…naming the ref" show
LVH="$LV/c/.git/hooks/pre-push"; cp "$LVH" "$SCR/lv.hook"
python3 - "$LVH" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read(); a = """if ! grep -qE '^private_fork:[[:space:]]*true' "$PF"; then"""; assert s.count(a) == 1; open(p, 'w').write(s.replace(a, 'if false; then', 1))
PY
pz 0 refs/heads/zzqxv-study "mutant ref-name-off: the same branch goes out — so the ref case above is a real check" origin zzqxv-study
cp "$SCR/lv.hook" "$LVH"; lv push -q origin :zzqxv-study 2>/dev/null; lv branch -q -D zzqxv-study
sed 's/r="\$(nm /r="$(true /' scripts/leak-sweep.sh > "$LV/c/scripts/leak-sweep.sh"
echo harmless > "$LV/c/ZZQXV_study.md"; lv add ZZQXV_study.md; lv commit -qm "notes: study"
pz 0 main "mutant path-names-off: the file-name case goes out — so it is a real check" origin main
cp scripts/leak-sweep.sh "$LV/c/scripts/leak-sweep.sh"; lv push -q -f origin "$v1:refs/heads/main" 2>/dev/null; lv reset -q --hard "$v1"
lv checkout -q -b side; echo side > "$LV/c/m.md"; lv add m.md; lv commit -qm "notes: side"; lv checkout -q main
echo main > "$LV/c/m.md"; lv add m.md; lv commit -qm "notes: main"; lv merge -q side >/dev/null 2>&1
echo "resolved: ZZQXV" > "$LV/c/m.md"; lv add m.md; lv commit -qm "notes: merge side"
pz 1 main "a leak only in a merge commit (typed into a conflict resolution) → refused" origin main; lv reset -q --hard "$v1"; lv branch -q -D side
echo "for janedoe" > "$LV/c/n.md"; lv add n.md; lv commit -qm "notes: n"
printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\njane[ ._-]?doe\n(5551234567\n[exempt]\n' > "$LV/c/.leak-patterns"
pz 1 main "a malformed [names] line (+1555…) → refused, never CLEAN" origin main
grep -q 'sweep could not run (exit 3)' "$O" && grep -q "INVALID: the \[names\] line '(5551234567'" "$O"; ck $? pre-push "…and the refusal names the line grep cannot compile" show
lv reset -q --hard "$v1"
# GitHub's 'Update branch' button moves a branch's remote tip; the next forced push names a tip this clone never fetched.
lv checkout -q -b w-9999-01-02-x; echo ok > "$LV/c/w.md"; lv add w.md; lv commit -qm "notes: w"; lv push -q -u origin HEAD 2>/dev/null
git clone -q "$LV/r.git" "$LV/o" && git -C "$LV/o" config user.email t@t && git -C "$LV/o" config user.name t && git -C "$LV/o" checkout -q w-9999-01-02-x \
  && echo more > "$LV/o/w2.md" && git -C "$LV/o" add w2.md && git -C "$LV/o" commit -qm "notes: w2" && git -C "$LV/o" push -q origin HEAD
echo "ZZQXV" > "$LV/c/w.md"; lv commit -qam "notes: w leak"
pz 1 refs/heads/w-9999-01-02-x "a forced push over a remote tip this clone never fetched → swept all the same, refused" -f origin w-9999-01-02-x
grep -q 'has not fetched' "$O"; ck $? pre-push "…and it says the remote tip was unknown" show
lv checkout -q main
ln -s notes.md "$LV/c/link.md"; lv add link.md; lv commit -qm "notes: link"; lv push -q origin main 2>/dev/null
rm "$LV/c/link.md"; echo "ZZQXV" > "$LV/c/link.md"; lv add link.md; lv commit -qm "notes: link made a file"
pz 1 main "a symlink turned into a file holding a leak (a type change, T) → refused" origin main; lv reset -q --hard origin/main
lv tag leakblob "$(echo ZZQXV | lv hash-object -w --stdin)"
pz 1 refs/tags/leakblob "a tag on a blob → refused (it holds no commit to sweep)" origin refs/tags/leakblob
grep -q 'not a commit' "$O"; ck $? pre-push "…and says it is not a commit" show; lv tag -d leakblob >/dev/null
# A fork that tracks .leak-patterns, pushed from a clone or a checkout that lacks a piece: unknown is not clean.
echo fine >> "$LV/c/notes.md"; lv add notes.md; lv commit -qm "notes: fine"; mv "$LV/c/.leak-patterns" "$SCR/lv.lp"
pz 1 main "no .leak-patterns in a clone of a fork that tracks it → refused, not pushed unswept" origin main
grep -q 'no \.leak-patterns' "$O"; ck $? pre-push "…naming .leak-patterns" show
mv "$SCR/lv.lp" "$LV/c/.leak-patterns"; mv "$LV/c/scripts/leak-sweep.sh" "$SCR/lv.sw"
pz 1 main "no scripts/leak-sweep.sh beside a .leak-patterns → refused" origin main
grep -q 'no scripts/leak-sweep\.sh' "$O"; ck $? pre-push "…naming scripts/leak-sweep.sh, not .leak-patterns" show
mv "$SCR/lv.sw" "$LV/c/scripts/leak-sweep.sh"
# Routine scope: a check that cannot run is a refusal. It once printed one line and let the push through.
cp "$LV/c/.git/hooks/routine_scope_guard.py" "$SCR/lv.rsg"; printf 'import sys\nsys.exit(1)\n' > "$LV/c/.git/hooks/routine_scope_guard.py"
pz 1 main "a routine scope check that cannot run (exit 1) → refused, not 'not checked'" origin main
cp "$SCR/lv.rsg" "$LV/c/.git/hooks/routine_scope_guard.py"; mv "$LV/c/.git/hooks/routine_scope_guard.py" "$SCR/lv.rsg"
pz 1 main "routine_scope_guard.py missing beside the hook → refused, not 'NOT checked'" origin main
mv "$SCR/lv.rsg" "$LV/c/.git/hooks/routine_scope_guard.py"
pz 0 main "…the same push with every piece back → pushed" origin main
# A private fork's data files are not swept, so a public destination would publish them. leak-guard.sh asked gh only inside a
# session; a terminal push to a public remote went unasked. The hook is run as git runs it, a stub gh answering.
mkdir -p "$SCR/ghvis"; printf '#!/bin/sh\n[ "$1 $2" = "repo view" ] && echo "$GH_VIS"\nexit 0\n' > "$SCR/ghvis/gh"; chmod +x "$SCR/ghvis/gh"
printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > "$LV/c/.leak-patterns"
hk(){ printf 'refs/heads/main %s refs/heads/main %s\n' "$(lv rev-parse HEAD)" "$(rv main)" \
  | (cd "$LV/c" && GH_VIS="$1" PATH="$SCR/ghvis:$PATH" .git/hooks/pre-push origin git@github.com:o/r.git) >"$O" 2>&1; }
hk false; [ $? != 0 ] && grep -q '(public remote)' "$O"; ck $? pre-push "private_fork: true, gh reports the destination PUBLIC → refused at the push itself" show
hk true; ck $? pre-push "…reported private → allowed" show
# Unknown is not clean (step 6, DESIGN.md §4.2): with no answer from gh, GitHub's REST API is asked without credentials; a
# non-local URL is refused when neither answers. A stub curl answers as $CURL_ANS says (a body line, then the status).
printf '#!/bin/sh\n[ -n "$CURL_ANS" ] || exit 7\nprintf "%%b" "$CURL_ANS"\n' > "$SCR/ghvis/curl"; chmod +x "$SCR/ghvis/curl"
hc(){ printf 'refs/heads/main %s refs/heads/main %s\n' "$(lv rev-parse HEAD)" "$(rv main)" \
  | (cd "$LV/c" && GH_VIS="$1" CURL_ANS="$2" PATH="$SCR/ghvis:$PATH" .git/hooks/pre-push origin git@github.com:o/r.git) >"$O" 2>&1; }
hc "" "{\"private\": false}\n200"; [ $? != 0 ] && grep -q '(public remote)' "$O"; ck $? pre-push "gh cannot answer, the API says public → refused" show
hc "" "{}\n404"; ck $? pre-push "gh cannot answer, the API says not found (private) → allowed" show
hc "" ""; [ $? != 0 ] && grep -q '(public remote unknown)' "$O"; ck $? pre-push "neither gh nor the API answers → refused: unknown is not clean" show
mv "$SCR/ghvis/gh" "$SCR/ghvis.gh"; mkdir -p "$SCR/nogh"; for b in git sed grep awk cat tail printf python3 mktemp rm env dirname basename tr head bash sh cut wc sort uniq paste; do
  w="$(command -v "$b" 2>/dev/null)"; [ -n "$w" ] && [ ! -e "$SCR/nogh/$b" ] && ln -s "$w" "$SCR/nogh/$b"; done; ln -sf "$SCR/ghvis/curl" "$SCR/nogh/curl"
printf 'refs/heads/main %s refs/heads/main %s\n' "$(lv rev-parse HEAD)" "$(rv main)" \
  | (cd "$LV/c" && CURL_ANS="" PATH="$SCR/nogh" .git/hooks/pre-push origin git@github.com:o/r.git) >"$O" 2>&1
[ $? != 0 ] && grep -q '(public remote unknown)' "$O"; ck $? pre-push "no gh at all and no API answer → refused (it was skipped)" show
mv "$SCR/ghvis.gh" "$SCR/ghvis/gh"
lv checkout -q -- .leak-patterns
# A second remote: judged by what THAT remote lacks. Excluding origin's main whatever the destination let a leak that reached
# origin where no hook ran (another clone, the web editor) go on to a new, public remote.
git -C "$LV/o" checkout -q main && git -C "$LV/o" pull -q origin main && echo "ZZQXV" > "$LV/o/x.md" && git -C "$LV/o" add x.md \
  && git -C "$LV/o" commit -qm "notes: from a clone with no hook" && git -C "$LV/o" push -q origin main
lv fetch -q origin && lv merge -q --ff-only origin/main; git init -q --bare "$SCR/lvpub.git"; lv remote add pub "$SCR/lvpub.git"
(cd "$LV/c" && LANE2_OK=1 git push -q pub main) >"$O" 2>&1; rc=$?   # LANE2_OK: a new remote's main is all new, so only leaks may refuse
[ "$rc" != 0 ] && grep -q 'pre-push hook (leaks)' "$O" && [ -z "$(git -C "$SCR/lvpub.git" rev-parse -q --verify main)" ]
ck $? pre-push "a push to a second remote with none of origin's history → swept in full: a leak origin already holds is refused there" show
# A root commit (a fresh fork's first push), and a linked worktree of a fork that keeps .leak-patterns gitignored — a fresh
# `git worktree add` has no copy of it, so the hook sweeps with the main work tree's.
RT="$SCR/rt"; git init -q --bare "$RT/r.git"; git init -q "$RT/c"; rt(){ git -C "$RT/c" "$@"; }
rt symbolic-ref HEAD refs/heads/main; rt config user.email t@t; rt config user.name t; rt remote add origin "$RT/r.git"
mkdir -p "$RT/c/scripts"; cp scripts/leak-sweep.sh "$RT/c/scripts/"; printf "$LPAT" > "$RT/c/.leak-patterns"; echo .leak-patterns > "$RT/c/.gitignore"
cp scripts/git-hooks/pre-push scripts/routine_scope_guard.py "$RT/c/.git/hooks/"; chmod +x "$RT/c/.git/hooks/pre-push"
echo "ZZQXV" > "$RT/c/notes.md"; rt add -A; rt commit -qm "notes: first"
rt push -q origin main >"$O" 2>&1; rc=$?
[ "$rc" != 0 ] && [ -z "$(git -C "$RT/r.git" rev-parse -q --verify main)" ]; ck $? pre-push "the first push of a root commit holding a leak → refused" show
echo clean > "$RT/c/notes.md"; rt add -A; rt commit -q --amend -m "notes: first"; rt push -q origin main >"$O" 2>&1; ck $? pre-push "…the root commit amended clean → pushed" show
rt worktree add -q -b w-9999-01-03-x "$RT/wt" >/dev/null 2>&1; echo "ZZQXV" > "$RT/wt/w.md"; git -C "$RT/wt" add w.md; git -C "$RT/wt" commit -qm "notes: wt"
git -C "$RT/wt" push -q -u origin HEAD >"$O" 2>&1; rc=$?
[ "$rc" != 0 ] && grep -q 'main work tree' "$O" && [ -z "$(git -C "$RT/r.git" rev-parse -q --verify w-9999-01-03-x)" ]
ck $? pre-push "a linked worktree without the gitignored .leak-patterns → swept with the main work tree's, refused" show
# A public fork's commit messages are published too: a subject naming a pattern is refused even when no file holds it.
lv checkout -q main; lv reset -q --hard origin/main; lv commit -q --allow-empty -m "notes: ZZQXV in the subject"
pz 1 main "public scope: a commit message holding a pattern → refused" origin main; lv reset -q --hard origin/main
# A branch push excludes what the remote's main REALLY holds (ls-remote), not this clone's tracking ref: moving that ref
# (git update-ref) once hid a branch's leak from the sweep.
lv checkout -q -b w-9999-01-01-y; echo "ZZQXV" > "$LV/c/b2.md"; lv add b2.md; lv commit -qm "notes: branch leak"; lv update-ref refs/remotes/origin/main HEAD
pz 1 refs/heads/w-9999-01-01-y "a BRANCH push after the tracking ref was moved onto the leak → still swept from the remote's real main, refused" -u origin HEAD
lv fetch -q origin; lv checkout -q main; lv branch -q -D w-9999-01-01-y
# Run from another pre-push hook (the documented merge with git-lfs or husky), the repo's copy finds its scope guard.
mv "$LV/c/.git/hooks/pre-push" "$LV/c/.git/hooks/pre-push.ours"; rm -f "$LV/c/.git/hooks/routine_scope_guard.py"
mkdir -p "$LV/c/scripts/git-hooks" && cp scripts/git-hooks/pre-push "$LV/c/scripts/git-hooks/" && cp scripts/routine_scope_guard.py "$LV/c/scripts/"
printf '#!/usr/bin/env bash\n# another tool owns this hook, and runs ours\nexec "$(git rev-parse --show-toplevel)/scripts/git-hooks/pre-push" "$@"\n' > "$LV/c/.git/hooks/pre-push"; chmod +x "$LV/c/.git/hooks/pre-push"
lv add scripts && lv commit -qm "notes: hooks in the tree"
pz 0 main "run from another hook (from scripts/git-hooks/), it finds the repo's scope guard → a clean push lands" origin main
mv "$LV/c/.git/hooks/pre-push.ours" "$LV/c/.git/hooks/pre-push"; cp scripts/routine_scope_guard.py "$LV/c/.git/hooks/"

# A ref name may hold any punctuation, may be longer than a file name can be, and an annotated tag carries a message.
for b in 'entry@zzqxv' 'entry+zzqxv=x'; do
  pz 1 "refs/heads/$b" "a ticker in a branch name joined by punctuation ($b) → refused" origin "$v1:refs/heads/$b"
done
grep -q '_ref/<name-regex>::<pattern-regex>' "$O"; ck $? pre-push "…the refusal names the _ref/ form of an exemption" show
printf "${LPAT}_ref/::zzqxv\n" > "$LV/c/.leak-patterns"
pz 0 'refs/heads/entry@zzqxv' "…and that line exempts it" origin "$v1:refs/heads/entry@zzqxv"
printf "$LPAT" > "$LV/c/.leak-patterns"; lv push -q origin ':entry@zzqxv' 2>/dev/null
lv tag -a -m "weekly: ZZQXV entry" ex-note "$v1"
pz 1 refs/tags/ex-note "a ticker in an annotated tag's message → refused" origin refs/tags/ex-note; lv tag -d ex-note >/dev/null
long="$(printf 'a%.0s' $(seq 200))/$(printf 'b%.0s' $(seq 100))"
pz 1 "refs/heads/$long" "a ref name too long to be written as a file → refused, never half swept" origin "$v1:refs/heads/$long"
grep -q 'could not be written' "$O"; ck $? pre-push "…and says why" show
# refmut <label> <ref> <old> <new>: the hook with one line put back as it was lets the same push out.
refmut(){ cp "$LVH" "$SCR/lv.hook"; python3 - "$LVH" "$3" "$4" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  pz 0 "$2" "$1" origin "$v1:$2"; cp "$SCR/lv.hook" "$LVH"; lv push -q origin ":$2" 2>/dev/null; }
refmut "mutant ref-punctuation-kept: the @ branch goes out" 'refs/heads/entry@zzqxv' "tr -c 'A-Za-z0-9\\200-\\377' '_'" "tr './-' '___'"
refmut "mutant long-ref-half-swept: the long name goes out" "refs/heads/$long" ': > "$t/_ref/$flat"; then' ': > "$t/_ref/$flat" || [ -f "$t/_ref/$rn" ]; then'
lv tag -a -m "weekly: ZZQXV entry" ex-note "$v1"; cp "$LVH" "$SCR/lv.hook"
python3 - "$LVH" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read(); a = '= tag ]; do'; assert s.count(a) == 1; open(p, 'w').write(s.replace(a, '= no-such-type ]; do', 1))
PY
pz 0 refs/tags/ex-note "mutant tag-message-unread: the tag goes out" origin refs/tags/ex-note
cp "$SCR/lv.hook" "$LVH"; lv push -q origin :refs/tags/ex-note 2>/dev/null; lv tag -d ex-note >/dev/null
# A public tree's commit author and committer are published with the commit, and so is an annotated tag's tagger.
lv fetch -q origin; lv reset -q --hard origin/main; va="$(rv main)"; echo harmless >> "$LV/c/notes.md"; GIT_AUTHOR_NAME='Jane Doe' lv commit -qam "notes: more"
pz 1 main "a commit whose author name is on [names] → refused" origin main; lv reset -q --hard "$va"
echo harmless >> "$LV/c/notes.md"; GIT_AUTHOR_EMAIL='jane.doe@example.com' lv commit -qam "notes: more"
pz 1 main "a commit whose author e-mail is a personal address on [names] → refused" origin main
cp "$LVH" "$SCR/lv.hook"; sed 's|>> "\$t/\.commit-author"|> /dev/null|' "$SCR/lv.hook" > "$LVH"; ! cmp -s "$SCR/lv.hook" "$LVH"; ck $? pre-push "…the mutant takes the author file out"
pz 0 main "mutant author-unread: the same commit goes out" origin main; cp "$SCR/lv.hook" "$LVH"; lv push -q -f origin "$va:refs/heads/main" 2>/dev/null; lv reset -q --hard "$va"
GIT_COMMITTER_NAME='Jane Doe' lv tag -a -m "weekly" ex-tag "$va"
pz 1 refs/tags/ex-tag "an annotated tag whose tagger is on [names] → refused" origin refs/tags/ex-tag; lv tag -d ex-tag >/dev/null
# A symbolic link: its name and its target are published, and neither is a regular file.
LS="$SCR/ls"; mkdir -p "$LS/scripts" "$LS/t"; cp scripts/leak-sweep.sh "$LS/scripts/"; printf "$LPAT" > "$LS/.leak-patterns"; sed_off(){ sed 's/-o -type l //' scripts/leak-sweep.sh > "$1"; }
ln -s ../scripts "$LS/t/ZZQXV_study"; bash "$LS/scripts/leak-sweep.sh" "$LS/t" >"$O" 2>&1; rc=$?
[ "$rc" = 1 ] && grep -q '^\./ZZQXV_study:0:' "$O"; ck $? leak-sweep.sh "a held ticker in a symbolic link's NAME → hit" show
rm "$LS/t/ZZQXV_study"; ln -s ../ZZQXV/notes "$LS/t/link"; bash "$LS/scripts/leak-sweep.sh" "$LS/t" >"$O" 2>&1; rc=$?
[ "$rc" = 1 ] && grep -q '^\./link:0:\.\./ZZQXV/notes' "$O"; ck $? leak-sweep.sh "a held ticker in a symbolic link's TARGET → hit" show
ln -s ok "$LS/t/ZZQXV_study"; sed_off "$LS/scripts/off.sh"; bash "$LS/scripts/off.sh" "$LS/t" >"$O" 2>&1; ck $? leak-sweep.sh "mutant links-off: the same links sweep CLEAN — so the two cases are real" show
# .leak-patterns as a person writes it: a comma list, small-letter tickers, patterns indented under their header, a byte-order mark.
# Each case, then the script with that repair taken out, which must give the old answer.
LP="$SCR/lpw"; mkdir -p "$LP/scripts" "$LP/t"; cp scripts/leak-sweep.sh "$LP/scripts/"; echo 'ZZQXV held, at ExBroker.' > "$LP/t/n.md"
lpw(){ # lpw <script> <text of .leak-patterns> <expected rc>
  printf "$2" > "$LP/.leak-patterns"; bash "$LP/scripts/$1" "$LP/t" >"$O" 2>&1; [ $? = "$3" ]; }
lpx(){ sed "$1" scripts/leak-sweep.sh > "$LP/scripts/off.sh"; ! cmp -s scripts/leak-sweep.sh "$LP/scripts/off.sh"; }
c='[tickers]\nQQQQ\n[names]\nEx Person, ExBroker\n'
lpw leak-sweep.sh "$c" 3 && grep -q '^INVALID: the \[names\] line' "$O"; ck $? leak-sweep.sh "a [names] line holding a comma list → refused, never CLEAN" show
lpx '/case "\$l" in \*,/d' && lpw off.sh "$c" 0; ck $? leak-sweep.sh "mutant comma-list-read: the same list sweeps CLEAN" show
c='[tickers]\nzzqxv\n'
lpw leak-sweep.sh "$c" 3 && grep -q 'has no capital letter' "$O"; ck $? leak-sweep.sh "a ticker typed in small letters → refused, never CLEAN" show
lpx 's/if \[\[ \$x =~/if false \&\& [[ $x =~/' && lpw off.sh "$c" 0; ck $? leak-sweep.sh "mutant small-ticker-read: the same line sweeps CLEAN" show
c='[tickers]\n  ZZQXV\n[names]\n  ExBroker\n'
lpw leak-sweep.sh "$c" 1 && grep -q '^\./n\.md:' "$O"; ck $? leak-sweep.sh "patterns indented under their header → hit" show
lpx 's/sub(\/^\[\[:space:\]\]+\/,""); print/print/' && lpw off.sh "$c" 0; ck $? leak-sweep.sh "mutant indent-kept: the same patterns sweep CLEAN" show
echo '| ZZQXV |' > "$LP/t/OPERATOR.md"; echo 'harmless' > "$LP/t/n.md"
c='\357\273\277[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n'
lpw leak-sweep.sh "$c" 0; ck $? leak-sweep.sh "a byte-order mark before [scope]: private_fork still read, the data file not swept" show
lpx 's/^pf(){ .*/pf(){ cat "$PF"; }/' && lpw off.sh "$c" 1; ck $? leak-sweep.sh "mutant bom-kept: the same file loses its scope" show

# A key by any route: by its shape, as os.environ["…"] = …, as a Dockerfile's ENV NAME value, and by OPERATOR.md's own name for it
# in a later commit that leaves OPERATOR.md alone. Each case, then the script with that repair taken out, which must pass it.
# The invented keys are built here from parts, so this file holds none.
fk="sk-"'ant-api03-EXAMPLEexampleEXAMPLEexample0123456789'; pl='EXAMPLEexampleEXAMPLEexample0123456789'
echo harmless > "$LP/t/n.md"; rm -f "$LP/t/OPERATOR.md"
kc(){ # kc <script> <line in the swept file> <expected rc>
  printf '%s\n' "$2" > "$LP/t/n.md"; lpw "$1" '[tickers]\nZZQXV\n' "$3"; }
kc leak-sweep.sh "c = Anthropic(api_key=\"$fk\")" 1 && grep -q '^\./n\.md:1: SECRET' "$O"; ck $? leak-sweep.sh "a key passed as an argument, no variable name → SECRET hit" show
lpx "s/ks='sk-ant-/ks='sk-off-/" && kc off.sh "c = Anthropic(api_key=\"$fk\")" 0; ck $? leak-sweep.sh "mutant key-shape-off: the same key sweeps CLEAN" show
c="os.environ[\"ANTHROPIC_API_KEY\"] = \"$pl\""
kc leak-sweep.sh "$c" 1; ck $? leak-sweep.sh "a credential set through os.environ[\"…\"] = → SECRET hit" show
lpx 's/]?\[\[:space:\]\]\*\[:=\]/[[:space:]]*[:=]/' && kc off.sh "$c" 0; ck $? leak-sweep.sh "mutant bracket-unread: the same line sweeps CLEAN" show
c="ENV ANTHROPIC_API_KEY $pl"
kc leak-sweep.sh "$c" 1; ck $? leak-sweep.sh "a Dockerfile's ENV NAME value → SECRET hit" show
lpx 's/\^\[\[:space:\]\]\*ENV/^NOENV/' && kc off.sh "$c" 0; ck $? leak-sweep.sh "mutant env-line-unread: the same line sweeps CLEAN" show
echo 'api_key_from: env:EX_KEY' > "$LP/OPERATOR.md"; export EX_KEY="exk_$pl"
kc leak-sweep.sh "x-api-key: $EX_KEY" 1 && grep -q 'named by api_key_from' "$O"; ck $? leak-sweep.sh "the key the desk's OPERATOR.md names, in a folder without that file (what the push hook sweeps) → SECRET hit" show
lpx 's|"\$ROOT/OPERATOR.md" ||' && kc off.sh "x-api-key: $EX_KEY" 0; ck $? leak-sweep.sh "mutant desk-operator-unread: the same file sweeps CLEAN" show
unset EX_KEY; rm -f "$LP/OPERATOR.md"
# A name is printed in more ways than it is typed in .leak-patterns, and text carries what a line-by-line read does not see.
np(){ # np <script> <bytes of the swept file, as printf takes them> <expected rc>
  printf "$2" > "$LP/t/n.md"; lpw "$1" '[names]\nex[ ._-]?person\nren\303\251e\no'"'"'exname\n' "$3"; }
# npc <label> <bytes> <sed that takes the repair out> <mutant label>
npc(){ np leak-sweep.sh "$2" 1 && grep -q '^\./n\.md:1:' "$O"; ck $? leak-sweep.sh "$1 → hit" show
  lpx "$3" && np off.sh "$2" 0; ck $? leak-sweep.sh "$4: the same file sweeps CLEAN" show; }
npc "a name wrapped over two lines" 'Paid by Ex\n  Person today.\n' 's/r="\$(vg -iE "\$NRE" sw\.w)"/r=""/' "mutant wrap-unread"
npc "a no-break space between the words of a name" 'Ex\302\240Person\n' "s/^SPACE = .*/SPACE = []/" "mutant space-narrow"
npc "an accented name in cp1252" 'REN\311E\n' "s/out += \[raw(b\[0\])\].*/pass/" "mutant cp1252-unread"
npc "an accented name decomposed (NFD)" 'Rene\314\201e\n' "s/out += (\[d\] if d != v else \[\]) + /out += /" "mutant nfd-unread"
npc "an accented name as a JSON escape" '{"n": "Ren\\u00E9e"}\n' "s/ + \[esc(v)\]\$//" "mutant escape-unread"
npc "a typographic apostrophe" 'O\342\200\231Exname\n' "s/^APOS = .*/APOS = []/" "mutant apostrophe-narrow"
# A picture inside text is a picture: refused as a binary file is.
b64="iVBORw0KGgo$(printf 'A%.0s' $(seq 60))"
np leak-sweep.sh "![c](data:image/png;base64,$b64)\n" 5 && grep -q '^BINARY' "$O"; ck $? leak-sweep.sh "a chart carried as a data: URI in markdown → refused as binary" show
np leak-sweep.sh "{\"image/png\": \"$b64\"}\n" 5; ck $? leak-sweep.sh "a notebook's chart, base64 with no data: prefix → refused as binary" show
lpx 's/bin="\$bin \$f";; esac; done$/:;; esac; done/' && np off.sh "![c](data:image/png;base64,$b64)\n" 0; ck $? leak-sweep.sh "mutant base64-read-as-text: the same file sweeps CLEAN" show
# A NUL late in a file: GNU grep reads nothing after it. The stand-in does that on a machine whose grep reads on.
mkdir -p "$LP/nulgrep"; cat > "$LP/nulgrep/grep" <<'SH'
#!/usr/bin/env bash
# grep, but a file named after -- that holds a NUL is not read (except to list it)
a=(); seen=""; left=0; list=""
for x in "$@"; do
  if [ -z "$seen" ]; then a+=("$x"); [ "$x" = -- ] && seen=1; case "$x" in -*l*) list=1;; esac
  elif [ -n "$list" ] || [ "$(tr -d '\000' < "$x" | wc -c)" -eq "$(wc -c < "$x")" ]; then a+=("$x"); left=1; fi
done
[ -n "$seen" ] && [ "$left" = 0 ] && exit 1
PATH="${PATH#*:}" exec grep "${a[@]}"
SH
chmod +x "$LP/nulgrep/grep"
{ printf 'date,ticker,qty\n'; printf '2026-01-02,EXBBB,1\n%.0s' $(seq 12000); printf '2026-02-01,\000,0\nZZQXV,40\n'; } > "$LP/t/n.md"; printf '[tickers]\nZZQXV\n' > "$LP/.leak-patterns"
PATH="$LP/nulgrep:$PATH" bash "$LP/scripts/leak-sweep.sh" "$LP/t" >"$O" 2>&1; [ $? = 1 ] && grep -q '^\./n\.md:12003:(NUL ' "$O"
ck $? leak-sweep.sh "a ticker after a late NUL, under a grep that stops there (GNU) → hit" show
lpx 's/r="\$(vg -E "\$TRE" sw\.z)"/r=""/' && { PATH="$LP/nulgrep:$PATH" bash "$LP/scripts/off.sh" "$LP/t" >"$O" 2>&1; [ $? = 0 ]; }
ck $? leak-sweep.sh "mutant nul-copy-unread: the same file sweeps CLEAN" show

echo "── lane 2 at the git push"
# lane2-guard.sh runs BEFORE the Bash call, so a commit made inside the call is invisible to it: `git add -A && git commit … &&
# git push origin main` carrying a decision-file edit passed it, and so did every `git -C <dir> push` before it learned git's
# global options — and a push from the operator's own terminal meets no Claude hook at all. Git's pre-push hook runs at the
# real push. run <command> is what Claude Code does with one Bash call: lane2-guard.sh on the real payload, then the
# command in the scratch clone if the hook let it through. The commits are W's, inside W's scope, so only Lane 2 can refuse them.
l2re(){ sed -n "s/^LANE2='\([^']*\)'.*/\1/p" "$1" | head -1; }
[ -n "$(l2re "$H/lane2-guard.sh")" ] && [ "$(l2re "$H/lane2-guard.sh")" = "$(l2re scripts/git-hooks/pre-push)" ]; ck $? pre-push "its LANE2 regex is lane2-guard.sh's, character for character"
# The Messages-API runner has no hooks: its commit_run makes the Lane 2 refusal in code, with its own copy of the regex.
l2py(){ sed -n "s/^LANE2 = r'\([^']*\)'.*/\1/p" "$1" | head -1; }
[ -n "$(l2py modules/reasoning/messages-api/src/runner.py)" ] && [ "$(l2py modules/reasoning/messages-api/src/runner.py)" = "$(l2re scripts/git-hooks/pre-push)" ]; ck $? messages-api "commit_run's LANE2 regex is pre-push's, character for character"
T3=$(mktemp -d); sed "s/^LANE2 = r'LEDGER\//LANE2 = r'LEDGERX\//" modules/reasoning/messages-api/src/runner.py > "$T3/runner.py"
[ "$(l2py "$T3/runner.py")" != "$(l2re scripts/git-hooks/pre-push)" ]; ck $? messages-api "mutant (the runner's regex drifted) is told apart — so the check above is a real check"; rm -rf "$T3"
LP="$SCR/lp"; mk "$LP"; lp(){ git -C "$LP/c" "$@"; }
rmain(){ git -C "$LP/r.git" rev-parse -q --verify refs/heads/main; }
run(){ rp "$1" | "$H/lane2-guard.sh" >"$O" 2>&1 || return 3; (cd "$LP/c" && eval "$1") >>"$O" 2>&1; }
export CLAUDE_PROJECT_DIR="$LP/c"; printf '{}' | "$H/session-start.sh" >/dev/null 2>&1   # installs the pre-push hook
m0="$(rmain)"; echo x >> "$LP/c/LEDGER/screen_ledger.md"
run "git add -A && git commit -qm 'W-9999-01-02: screen verdict' && git push -q origin main"; rc=$?
# The override it offers a human's terminal must be one zsh can run: interactive zsh hands '# lane2-ok' to git as refspecs.
[ "$rc" != 0 ] && grep -q 'pre-push hook (Lane 2)' "$O" && [ "$(rmain)" = "$m0" ] && grep -qF 'From your own terminal: LANE2_OK=1 git push origin main (' "$O"
ck $? pre-push "one call, add -A && commit && push origin main, carrying screen_ledger → refused at the push (terminal override, no comment); remote untouched" show
# INPUTS/standard.md joins Lane 2 (design §3.6, OQ 11b): a run never edits the screen it is judged by; a recompose is the
# operator's PR. A run's one-call commit and push of it to main is refused at the push, the remote untouched.
lp checkout -q -f -B main origin/main; m0="$(rmain)"; echo x >> "$LP/c/INPUTS/standard.md"
run "git add -A && git commit -qm 'W-9999-01-02: standard edit' && git push -q origin main"; rc=$?
[ "$rc" != 0 ] && grep -q 'pre-push hook (Lane 2)' "$O" && grep -q 'INPUTS/standard\.md' "$O" && [ "$(rmain)" = "$m0" ]
ck $? pre-push "a run's push of INPUTS/standard.md to main → refused at the push (Lane 2); remote untouched" show
lp checkout -q -f -B main origin/main; echo x >> "$LP/c/LEDGER/signals.md"
run "git add -A && git commit -qm 'W-9999-01-02: signals' && git push -q origin main"; rc=$?
[ "$rc" = 0 ] && [ "$(rmain)" = "$(lp rev-parse HEAD)" ]; ck $? pre-push "the same call carrying only signals → pushed (Lane 1)" show
# The same rename at the wall: git's own diff detected it and named only LEDGER/archive_trades.md.
m0="$(rmain)"; lp mv LEDGER/trades.md LEDGER/archive_trades.md && lp commit -qm "notes: archive the trade log"
lp push -q origin main >"$O" 2>&1; rc=$?
[ "$rc" != 0 ] && grep -q 'pre-push hook (Lane 2)' "$O" && grep -q 'LEDGER/trades\.md' "$O" && [ "$(rmain)" = "$m0" ]
ck $? pre-push "a decision file renamed away (git mv), pushed from a terminal → refused at the push (Lane 2)" show
lp reset -q --hard origin/main
m0="$(rmain)"; echo x >> "$LP/c/LEDGER/screen_ledger.md"
run "git checkout -q -b w-9999-01-02-screen && git add -A && git commit -qm 'W-9999-01-02: screen verdict' && git push -q -u origin HEAD"; rc=$?
[ "$rc" = 0 ] && [ "$(git -C "$LP/r.git" rev-parse -q --verify refs/heads/w-9999-01-02-screen)" = "$(lp rev-parse HEAD)" ] && [ "$(rmain)" = "$m0" ]
ck $? pre-push "a branch push carrying screen_ledger → pushed; main untouched (Lane 2's own route)" show
# The override. Git never sees '# lane2-ok' (a shell comment); the variable is what reaches this hook, and only a human sets it.
lp checkout -q -B main w-9999-01-02-screen        # the decision commit sits on local main, made in an earlier call
t lane2-guard.sh 2 "$(rp "git -C $LP/c push -q origin main")" "git -C <dir> push origin main, carrying screen_ledger → BLOCKED before the call"
git -C "$LP/c" push -q origin main >"$O" 2>&1; rc=$?   # the same push straight to git, as from a terminal: no Claude hook
[ "$rc" != 0 ] && grep -q 'pre-push hook (Lane 2)' "$O" && [ "$(rmain)" = "$m0" ]; ck $? pre-push "…and with no Claude hook in the way (a terminal), refused at the push" show
run "git push -q origin main # lane2-ok"; rc=$?
[ "$rc" != 0 ] && grep -q 'pre-push hook (Lane 2)' "$O" && [ "$(rmain)" = "$m0" ]; ck $? pre-push "'# lane2-ok' alone → refused at the push (git never sees it)" show
t lane2-guard.sh 2 "$(rp 'LANE2_OK=1 git push origin main')"                  "LANE2_OK=1 without '# lane2-ok' → BLOCKED"
t lane2-guard.sh 2 "$(rp 'export LANE2_OK=1')"                                "export LANE2_OK=1 → BLOCKED (a run never sets it)"
t lane2-guard.sh 0 "$(rp 'grep -n LANE2_OK scripts/git-hooks/pre-push')"      "reading LANE2_OK, not setting it → allowed"
# LANE2_OK exported into the session (set in the shell that started it) switches the git hook's Lane 2 check off for every push.
LANE2_OK=1 t lane2-guard.sh 2 "$(rp 'git push -u origin w-9999-01-01-x')" "LANE2_OK in the session's environment → any push BLOCKED"
LANE2_OK=1 t lane2-guard.sh 0 "$(rp 'unset LANE2_OK; git push -u origin w-9999-01-01-x')" "…unless the command unsets it first"
# A write made on GitHub itself never meets a pre-push hook: a run merging its own Lane 2 PR put decisions on main unreviewed.
t lane2-guard.sh 2 "$(rp 'gh pr merge 3 --merge')"                   "gh pr merge → BLOCKED (no pre-push hook runs on GitHub)"
t lane2-guard.sh 0 "$(rp 'gh pr merge 3 --merge # lane2-ok')"        "gh pr merge … # lane2-ok (a human, the operator present) → allowed"
t lane2-guard.sh 2 "$(rp 'git -c core.hooksPath=/dev/null push origin main')" "core.hooksPath, which skips the git hook → BLOCKED"
run "LANE2_OK=1 git push -q origin main # lane2-ok"; rc=$?
[ "$rc" = 0 ] && [ "$(rmain)" = "$(lp rev-parse HEAD)" ]; ck $? pre-push "LANE2_OK=1 git push origin main # lane2-ok → pushed (the human override)" show
export CLAUDE_PROJECT_DIR="$ROOT"

echo "── GitHub Actions (the triggers, then each run block under bash -e with a stub gh)"
# The issue each one opens is how a scope violation, and the weekly brief, reach the operator. GitHub runs a run: block that
# names no shell as `bash -e {0}`: routine-scope-guard's `out="$(…)"; rc=$?` ended the step at the violation, before the
# issue, and brief-notify's title line ended it on a brief with no '# ' heading. Neither block had ever run in a test: the only
# check grepped brief-notify, and the file's own comments satisfied it.
RSG=.github/workflows/routine-scope-guard.yml; BN=.github/workflows/brief-notify.yml
for w in "$RSG" "$BN"; do
  grep -qx '  push:' "$w" && grep -qx '    branches: \[main\]' "$w" && grep -qx '  issues: write' "$w"; ck $? "${w##*/}" "runs on every push to main, with issues: write"
done
grep -qxF "    paths: ['DIGEST/20*.md', 'TESTS/RUN_S-*.md', '!TESTS/RUN_S-*-read.md']" "$BN"; ck $? brief-notify.yml "watches DIGEST/20*.md and TESTS/RUN_S-*.md, never DIGEST/README.md or an S report's -read file"
grep -q 'python3 scripts/routine_scope_guard.py' "$RSG" && grep -qxE ' +exit 1' "$RSG"; ck $? routine-scope-guard.yml "runs scripts/routine_scope_guard.py and ends in exit 1"
mkdir -p "$SCR/ghstub"; cat > "$SCR/ghstub/gh" <<'SH'
#!/bin/sh
# a stub gh: logs each call (and an issue's body) to $GHLOG; issue create prints a URL; everything succeeds
echo "gh $*" >> "$GHLOG"
if [ "$1 $2" = "issue create" ]; then while [ $# -gt 0 ]; do [ "$1" = --body-file ] && cat "$2" >> "$GHLOG"; shift; done; echo "https://github.com/o/r/issues/9"; fi
exit 0
SH
chmod +x "$SCR/ghstub/gh"
wfrun(){ # wfrun <workflow> <before> <sha>: its run: block, as GitHub writes it to a file, run in the scratch clone under bash -e
  python3 - "$1" > "$SCR/wf.sh" <<'PY'
import re, sys
lines = open(sys.argv[1]).read().split('\n')
for i, l in enumerate(lines):
    m = re.match(r'^( *)run: \|$', l)
    if not m: continue
    body = []
    for x in lines[i + 1:]:
        if x.strip() and len(x) - len(x.lstrip(' ')) <= len(m.group(1)): break
        body.append(x)
    pad = min(len(x) - len(x.lstrip(' ')) for x in body if x.strip())
    print('\n'.join(x[pad:] for x in body).rstrip('\n')); break
PY
  ( cd "$GW/c" && : > "$SCR/gh.log" && GHLOG="$SCR/gh.log" PATH="$SCR/ghstub:$PATH" GH_TOKEN=x REPO=o/r MENTION=@op INPUT_FILE= \
      BEFORE="$2" SHA="$3" RUNNER_TEMP="$SCR" bash -e "$SCR/wf.sh" ) >"$O" 2>&1; }
GW="$SCR/gw"; mk "$GW"; gw(){ git -C "$GW/c" "$@"; }
mkdir -p "$GW/c/scripts"; cp scripts/routine_scope_guard.py scripts/notify_render.py "$GW/c/scripts/"; gw add scripts; gw commit -qm "the guard"; b0="$(gw rev-parse HEAD)"
echo r > "$GW/c/TESTS/RUN_W-9999-01-01.md"; gw add TESTS; gw commit -qm "W-9999-01-01: report"; b1="$(gw rev-parse HEAD)"
wfrun "$RSG" "$b0" "$b1"; rc=$?
[ "$rc" = 0 ] && ! grep -q '^gh issue create' "$SCR/gh.log"; ck $? routine-scope-guard.yml "a clean routine commit → exit 0, no issue" show
gw rm -q OPERATOR.md; gw commit -qm "B-9999-01-01: weekly brief"; b2="$(gw rev-parse HEAD)"
wfrun "$RSG" "$b1" "$b2"; rc=$?
[ "$rc" = 1 ] && grep -q '^gh issue create .*--label scope-violation' "$SCR/gh.log" && grep -qx '@op' "$SCR/gh.log" && grep -qF '> <path> && git add <path>' "$SCR/gh.log" \
  && grep -qF 'From your own terminal: `LANE2_OK=1 git push origin main` —' "$SCR/gh.log"
ck $? routine-scope-guard.yml "a violation → its issue (@op; the restore says git add; terminal override), then exit 1" show
printf 'a brief that opens with no heading\n' > "$GW/c/DIGEST/2099-01-08.md"; gw add DIGEST; gw commit -qm "B-9999-01-08: weekly brief"; b3="$(gw rev-parse HEAD)"
wfrun "$BN" "$b2" "$b3"; rc=$?
[ "$rc" = 0 ] && grep -qF -- '--title Weekly brief — 2099-01-08 --label brief' "$SCR/gh.log"; ck $? brief-notify.yml "a brief with no '# ' heading → its issue still opens, titled by its date" show
printf '# Weekly brief — 2099-01-15\n\nbody\n' > "$GW/c/DIGEST/2099-01-15.md"; gw add DIGEST; gw commit -qm "B-9999-01-15: weekly brief"; b4="$(gw rev-parse HEAD)"
wfrun "$BN" "$b3" "$b4"; rc=$?
[ "$rc" = 0 ] && grep -qF -- '--title Weekly brief — 2099-01-15 --label brief' "$SCR/gh.log" && grep -qx '@op' "$SCR/gh.log" \
  && grep -qxF 'New weekly brief (2099-01-15): https://github.com/o/r/blob/'"$b4"'/DIGEST/2099-01-15.md' "$SCR/gh.log"
ck $? brief-notify.yml "a brief with a heading but no count line → the template title, @op, the link-only body (fail closed)" show
printf '# Weekly brief — EX-ZZQ-HEAD\n**Nothing needs you this week.**\n' > "$GW/c/DIGEST/2099-01-22.md"; gw add DIGEST; gw commit -qm "B-9999-01-22: weekly brief"; b5="$(gw rev-parse HEAD)"
wfrun "$BN" "$b4" "$b5"; rc=$?
[ "$rc" = 0 ] && grep -qF -- '--title Weekly brief — 2099-01-22 --label brief' "$SCR/gh.log" && grep -qx 'Nothing needs you this week' "$SCR/gh.log" && ! grep -q 'EX-ZZQ-HEAD' "$SCR/gh.log"
ck $? brief-notify.yml "no notify.json → the summary body, titled by the template, never the brief's own heading" show
unset GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM

echo "── notifier (design/notifiers.md §7: the renderer, the issue's body modes, the three channels; stub gh and curl)"
# The §1.4 matrix on the real run: blocks: every sent line in its mode's grammar, no canary, each channel's limit, the
# unparseable brief link-only everywhere, no notify.json → the issue alone, the S report's template and trigger, the
# scope-violation body by mode, no notifier aimed at another repository; then each mutant under evals/mutants/ on a copy.
NM=modules/output/notify-render/evals/notify_matrix.py; ntfx=scripts/fixtures/notify_local
# The six runs of this part share nothing (temp folders and stub programs of their own), so they run side by side; nb prints one's result.
ntfd=$(mktemp -d); np=""
for nj in "matrix $NM" "matrix-m $NM --mutants" "test_notify_local $ntfx/test_notify_local.py" "test_notify_local-m $ntfx/test_notify_local.py --mutants" "test_notify_events $ntfx/test_notify_events.py" "test_notify_events-m $ntfx/test_notify_events.py --mutants"; do
  ( python3 -B ${nj#* } >"$ntfd/${nj%% *}" 2>&1 </dev/null; echo $? >"$ntfd/${nj%% *}.rc" ) & np="$np $!"
done; wait $np
nb(){ cp "$ntfd/$1" "$O" 2>/dev/null || : >"$O"; return "$(cat "$ntfd/$1.rc" 2>/dev/null || echo 1)"; }   # no exit code left: a failure
nb matrix; ck $? notify_matrix.py "the §1.4 matrix: $(tail -1 "$O")" show
grep '^  ✗' "$O" | head -5 | sed 's/^/    /'
nb matrix-m; ck $? notify_matrix.py "the notifier kind's mutants (renderer five, scope-paths, each channel's wrong-host, secret-echo, ceiling-ignored): $(tail -1 "$O")" show
grep '^  ✗' "$O" | head -5 | sed 's/^/    /'
# The local mail channel (email-connector; modules/output/notify-email-connector): the core, scripts/notify_local.py (the recipient
# from local config only, mailed once, the lease, no address in the ledger or the plan), then this tool's adapter through the real
# renderer (routing, modes, canaries); each with its mutants on a copy.
for t in test_notify_local test_notify_events; do
  nb "$t"; ck $? notify_local "$t: $(tail -1 "$O")" show
  nb "$t-m"; ck $? notify_local "$t mutants: $(tail -1 "$O")" show
done
rm -rf "$ntfd"

echo "── validate-patch ($LR)"
mkdir -p LEDGER; [ -f "$LR" ] && { bak="$SCR/lr.bak"; cp "$LR" "$bak"; }
printf 'run_id: W-9999-01-01\nrun_usable: true\npending_prs: []\n' > "$LR"
t validate-patch.sh 0 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$LR\"}}" "minimal valid patch"
printf 'run_id: W-9999-01-01\nsignals:\n  - x\n' > "$LR"
t validate-patch.sh 2 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$LR\"}}" "missing keys + signals block rejected"
printf 'run_id: A\nrun_usable: true\npending_prs: []\nrun_id: B\n' > "$LR"
t validate-patch.sh 2 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$LR\"}}" "retained prior patch rejected"
# The sourced-rate is derived from the tags, never asserted: a run once stated a rate fifteen points high by counting a category
# of cells the contract does not define.
printf 'run_id: X\nrun_usable: true\npending_prs: []\ndata_quality: { cells: 362, e_tagged: 179, e_row_sourced: 53, ledger: 0, calc: 125, na: 5, untagged: 0, rate: "98.6%%" }\n' > "$LR"
t validate-patch.sh 2 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$LR\"}}" "a data_quality rate its own counts do not give (98.6% for 304/362) rejected"
printf 'run_id: X\nrun_usable: true\npending_prs: []\ndata_quality: { cells: 250, e_tagged: 244, ledger: 0, calc: 0, rate: "98%%" }\n' > "$LR"
t validate-patch.sh 0 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$LR\"}}" "a whole-number rate within its rounding (98% for 244/250) allowed"
if [ -n "$bak" ]; then mv "$bak" "$LR"; bak=""; else rm -f "$LR"; fi

if [ -x "$H/leak-guard.sh" ]; then echo "── leak-guard (public repo)"
  [ -f .leak-patterns ] && { pb="$SCR/lp.bak"; cp .leak-patterns "$pb"; }
  rm -f .leak-patterns
  t leak-guard.sh 2 "$(rp 'git push origin main')" "no .leak-patterns → fails CLOSED"
  printf '[tickers]\nZZZZQ\n[names]\nnobody-xyz\n[exempt]\n' > .leak-patterns
  t leak-guard.sh 0 "$(rp 'git push origin main')" "clean tree allowed"
  printf '[tickers]\nFND1\n[names]\n[exempt]\n' > .leak-patterns
  tq leak-guard.sh 2 "$(rp 'git push origin main')" "matching pattern blocked"
  # A grep of the raw payload stopped at the first escaped quote and at a literal \n: the routine's own commit-then-push and a
  # push on a later line went out unswept, and so did every spelling lane2-guard.sh learned (git -C, a subshell).
  tq leak-guard.sh 2 "$(rp 'git commit -m \"x\" && git push origin main')" "real payload: commit -m \"…\" && push → swept, BLOCKED"
  tq leak-guard.sh 2 "$(rp 'git status\ngit push origin main')"          "real payload: the push on a second line → swept, BLOCKED"
  tq leak-guard.sh 2 "$(rp 'git -C . push origin main')"                  "real payload: git -C <dir> push → swept, BLOCKED"
  tq leak-guard.sh 2 "$(rp '(git push origin main)')"                     "real payload: (git push …) in a subshell → swept, BLOCKED"
  tq leak-guard.sh 0 "$(rp 'git status')"                                 "real payload: not a push → not swept"
  tq leak-guard.sh 2 "$(rp 'git -c user.name=\"a b\" push origin main')"   "real payload: a -c value mixing quoted and bare text → swept, BLOCKED"
  tq leak-guard.sh 2 "$(rp 'git commit -m \"note: run git push later\"')"  "real payload: a commit message quoting the push → swept (fails closed)"
  tq leak-guard.sh 0 "$(rp 'git commit -m \"note: push to main later\"')"   "real payload: a message with no git command in it → not swept"
  tw
  # A held ticker in a FILE NAME alone: the hook refuses; with the sweep's name pass switched off (mutant) it lets it through.
  NG="$SCR/ng"; mkdir -p "$NG/scripts"; cp scripts/leak-sweep.sh "$NG/scripts/"; echo harmless > "$NG/ZZQXV_study.md"
  printf '[tickers]\nZZQXV\n[names]\n[exempt]\nscripts/::ZZQXV\n' > "$NG/.leak-patterns"
  CLAUDE_PROJECT_DIR="$NG" t leak-guard.sh 2 "$(rp 'git push origin main')" "a held ticker in a file name, the content harmless → BLOCKED"
  sed 's/r="\$(nm /r="$(true /' scripts/leak-sweep.sh > "$NG/scripts/leak-sweep.sh"
  CLAUDE_PROJECT_DIR="$NG" t leak-guard.sh 0 "$(rp 'git push origin main')" "mutant path-names-off: the same tree passes — so the case above is a real check"
  # Which repository gh is asked about: a bare `gh repo view` answers for `upstream`, so a private copy that followed SETUP.md §3d
  # could not push, and a public origin beside a private upstream was let through. The stub answers as gh does, by address when given one.
  GR="$SCR/gr"; mkdir -p "$GR/scripts" "$SCR/ghtwo"; cp scripts/leak-sweep.sh "$GR/scripts/"; git init -q "$GR"
  printf '#!/bin/sh\ncase "$3" in --*) u="$(git remote get-url upstream)";; *) u="$3";; esac\ncase "$u" in *open*) echo false;; *) echo true;; esac\n' > "$SCR/ghtwo/gh"; chmod +x "$SCR/ghtwo/gh"
  printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > "$GR/.leak-patterns"
  git -C "$GR" remote add origin https://github.com/o/closed.git; git -C "$GR" remote add upstream https://github.com/o/open.git
  CLAUDE_PROJECT_DIR="$GR" PATH="$SCR/ghtwo:$PATH" t leak-guard.sh 0 "$(rp 'git push origin main')" "origin private beside a public upstream → allowed"
  CLAUDE_PROJECT_DIR="$GR" PATH="$SCR/ghtwo:$PATH" t leak-guard.sh 2 "$(rp 'git push upstream main')" "the public upstream named → BLOCKED"
  git -C "$GR" remote set-url origin https://github.com/o/open.git; git -C "$GR" remote set-url upstream https://github.com/o/closed.git
  CLAUDE_PROJECT_DIR="$GR" PATH="$SCR/ghtwo:$PATH" t leak-guard.sh 2 "$(rp 'git push')" "origin public beside a private upstream, no remote named → BLOCKED"
  # The sweep reads every text file. An extension list skipped .py, the workflows' .yml and the extensionless git hook, so a
  # pattern planted in any of them swept CLEAN. In a private fork the briefs (DIGEST/20*.md) are the operator's own data and
  # are skipped; DIGEST/README.md ships, and is swept.
  LK="$SCR/lk"; mkdir -p "$LK/scripts" "$LK/DIGEST"; echo '# ZZQXV' > "$LK/scripts/x.py"; echo 'ZZQXV' > "$LK/hook"
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./scripts/x\.py:' "$O" && grep -q '^\./hook:' "$O"; ck $? leak-sweep.sh "a pattern in a .py and in an extensionless file → both hit" show
  rm -f "$LK/scripts/x.py" "$LK/hook"; echo 'ZZQXV' > "$LK/DIGEST/2099-01-01.md"
  printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; ck $? leak-sweep.sh "private fork: a brief, DIGEST/2099-01-01.md, holding the pattern → CLEAN" show
  echo 'ZZQXV' > "$LK/DIGEST/README.md"; scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./DIGEST/README\.md:' "$O"; ck $? leak-sweep.sh "private fork: DIGEST/README.md holding it → hit" show
  # data/ (step 4b): a module's raw snapshot, data/input.fund-holdings-file/<fund>_<date>.csv, names a fund the operator holds,
  # so in a private fork it is the operator's own data, like LEDGER/; outside a private fork it is swept like any file.
  rm -f "$LK/DIGEST/README.md"; mkdir -p "$LK/data/input.fund-holdings-file"; echo 'ZZQXV,1.1' > "$LK/data/input.fund-holdings-file/ZZQXV_2099-01-01.csv"
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; ck $? leak-sweep.sh "private fork: a planted data/input.fund-holdings-file/ snapshot → private data, CLEAN" show
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./data/input\.fund-holdings-file/' "$O"; ck $? leak-sweep.sh "not a private fork: the same snapshot → hit" show
  printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  mkdir -p "$LK/modules/m/data"; mv "$LK/data/input.fund-holdings-file/ZZQXV_2099-01-01.csv" "$LK/modules/m/data/x.csv"
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./modules/m/data/x\.csv:' "$O"; ck $? leak-sweep.sh "private fork: a data/ folder below the root (modules/m/data/) → swept, hit" show
  rm -rf "$LK/data" "$LK/modules"
  # RUNNERS/notify.json (step 10, OQ 16e): the operator's channels and modes are their data in a private fork, like routines.json.
  mkdir -p "$LK/RUNNERS"; printf '{"channels": [{"channel": "push", "mode": "link-only", "events": ["brief"]}], "note": "ZZQXV"}\n' > "$LK/RUNNERS/notify.json"
  printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; ck $? leak-sweep.sh "private fork: RUNNERS/notify.json holding the pattern → private data, CLEAN" show
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./RUNNERS/notify\.json:' "$O"; ck $? leak-sweep.sh "not a private fork: the same RUNNERS/notify.json → hit" show
  echo ZZQXV > "$LK/RUNNERS/notify.example.json"; printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./RUNNERS/notify\.example\.json:' "$O"; ck $? leak-sweep.sh "private fork: RUNNERS/notify.example.json (shipped) → still swept, hit" show
  rm -rf "$LK/RUNNERS"
  # modules.lock.json (step 6): what the operator chose and has (§4.1), so in a private fork it is the operator's own data;
  # outside one it is swept like any file.
  printf '{"criteria.ZZQXV-set": "0.1.0"}\n' > "$LK/modules.lock.json"
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; ck $? leak-sweep.sh "private fork: a planted modules.lock.json → private data, CLEAN" show
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./modules\.lock\.json:' "$O"; ck $? leak-sweep.sh "not a private fork: the same modules.lock.json → hit" show
  printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  rm -f "$LK/modules.lock.json"
  # [names] are bounded by non-alphanumerics, not \b: "_" is a word character, so a name inside a_file_name never matched.
  rm -f "$LK/DIGEST/README.md" "$LK/DIGEST/2099-01-01.md"; echo 'see jane_doe_notes' > "$LK/n.md"
  printf '[scope]\nprivate_fork: false\n[tickers]\n[names]\njane[ ._-]?doe\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./n\.md:' "$O"; ck $? leak-sweep.sh "a name inside an underscored word (jane_doe_notes) → hit" show
  # A ticker as a whole segment of an identifier, in any case: a lowercase field name built from a held ticker swept CLEAN.
  # Short tickers stay out of that pass: interest_net does not name a 3-letter ticker.
  printf '{"entry_zzqxv": 1}\n' > "$LK/r.json"; printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./r\.json:' "$O"; ck $? leak-sweep.sh "a ticker as a lowercase identifier segment (entry_zzqxv) → hit" show
  printf 'interest_net = 1\n' > "$LK/r.json"; printf '[scope]\nprivate_fork: false\n[tickers]\nNET\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; ck $? leak-sweep.sh "a 3-letter ticker inside snake_case (interest_net) → CLEAN" show
  rm -f "$LK/r.json"
  # The template's own files, for an operator who holds a ticker that is an English word: its code identifiers and placeholder
  # labels hit 40 times and left a fork NOT OPERATIONAL (onboard eval 2026-11-26-step5, onboard-chatonly).
  # scripts/leak-template-exempt lists them; a new one added to a shipped file fails here. The ticker is assembled ($WT) so this
  # file does not hit itself. The tree is the eval sandbox's shape: the template without the skills' evals/ folders (their
  # synthetic operators hold it).
  WT=CO; WT="${WT}ST"; wt="$(printf '%s' "$WT" | tr 'A-Z' 'a-z')"
  # Copied with find and cp, not rsync: the cloud image has no rsync, so the tree was missing there and both cases failed.
  TPL="$SCR/tpl"; rm -rf "$TPL"; mkdir -p "$TPL"
  find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .leak-patterns -exec cp -R {} "$TPL/" \;
  rm -rf "$TPL"/.claude/skills/*/evals
  printf '[scope]\nprivate_fork: true\n[tickers]\n%s\n[names]\n[exempt]\n' "$WT" > .leak-patterns
  scripts/leak-sweep.sh "$TPL" >"$O" 2>&1; ck $? leak-sweep.sh "the template itself, a word-ticker held, private fork → CLEAN (scripts/leak-template-exempt)" show
  WU=OR; WU="${WU}CL"                                     # a filer the screen's own comments name: its holder could not push our update (2026-12-27)
  printf '[scope]\nprivate_fork: true\n[tickers]\n%s\n[names]\n[exempt]\n' "$WU" > .leak-patterns
  rm -rf "$SCR/tps"; mkdir -p "$SCR/tps"; cp -R "$TPL/scripts" "$SCR/tps/"      # at its own path: the list names files from the root
  scripts/leak-sweep.sh "$SCR/tps" >"$O" 2>&1; ck $? leak-sweep.sh "the shipped scripts, a filer they cite held → CLEAN" show
  printf '[scope]\nprivate_fork: true\n[tickers]\n%s\n[names]\n[exempt]\n' "$WT" > .leak-patterns
  echo "the operator holds $WT 3 sh" > "$TPL/REFERENCE/zz_note.md"; printf '%s_basis = 1\n' "$wt" > "$TPL/scripts/zz_new.py"
  scripts/leak-sweep.sh "$TPL" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./REFERENCE/zz_note\.md:' "$O" && grep -q '^\./scripts/zz_new\.py:' "$O"
  ck $? leak-sweep.sh "…the ticker planted in REFERENCE/, and <ticker>_basis in a file the list does not name → both hit" show
  rm -rf "$TPL"
  # Every pattern is compiled before the sweep. grep's exit 2 read as no hits: one bad [names] line switched its section off,
  # one bad [exempt] line the whole sweep, each printing CLEAN. And a part matching the empty string exempts everything.
  sw(){ printf "[scope]\nprivate_fork: false\n[tickers]\n[names]\njane[ ._-]?doe\n$1[exempt]\n$2" > .leak-patterns; scripts/leak-sweep.sh "$LK" >"$O" 2>&1; }
  sw '(jd\n' ''; [ $? = 3 ] && grep -q '^INVALID' "$O"; ck $? leak-sweep.sh "a [names] line grep cannot compile → exit 3 (refused), not CLEAN" show
  sw '' 'REFERENCE/notes_(draft::x\n'; [ $? = 3 ] && grep -q '^INVALID' "$O"; ck $? leak-sweep.sh "an [exempt] line grep cannot compile → exit 3, not CLEAN" show
  sw '' 'n\\.md::\n'; [ $? = 4 ]; ck $? leak-sweep.sh "an [exempt] pattern part matching the empty string (every line) → exit 4" show
  sw '' '.*::jane\n'; [ $? = 4 ]; ck $? leak-sweep.sh "an [exempt] file part matching the empty string (every file) → exit 4" show
  sw '' 'n\\.md::jane.doe\n'; ck $? leak-sweep.sh "a narrow [exempt] line still exempts its own hit → CLEAN" show
  rm -f "$LK/n.md"
  # Under the C locale grep -i folds ASCII only: a name with an accented capital (a statement prints JOSÉ) must still hit.
  echo 'ACCOUNT HOLDER JOSÉ' > "$LK/n.md"; printf '[scope]\nprivate_fork: false\n[tickers]\n[names]\njosé\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?; [ "$rc" = 1 ]; ck $? leak-sweep.sh "[names] josé matches JOSÉ (non-ASCII case folding under the C locale)" show
  rm -f "$LK/n.md"
  # A copied, unfilled .leak-patterns (comments only) swept nothing and printed CLEAN.
  printf '[scope]\nprivate_fork: false\n[tickers]\n# ABCD\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?; [ "$rc" = 3 ]; ck $? leak-sweep.sh "no [tickers] or [names] lines → cannot sweep (exit 3), never CLEAN" show
  # A binary file (a UTF-16 export, a PDF) cannot be read by grep: refused unless a binary:: exemption names it.
  printf 'J\000O\000S\000E\000' > "$LK/export.csv"; printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?; [ "$rc" = 5 ]; ck $? leak-sweep.sh "a binary file → refused (exit 5)" show
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\nbinary::export\\.csv$\n' > .leak-patterns
  scripts/leak-sweep.sh "$LK" >"$O" 2>&1; ck $? leak-sweep.sh "the same file named by binary::<path-regex> → CLEAN" show
  rm -f "$LK/export.csv"
  # The C locale: in a UTF-8 one, grep called a Latin-1 file binary and skipped it. A file still binary (a NUL) is named.
  printf 'caf\351 ZZQXV\n' > "$LK/l1.md"; printf 'ZZQXV\0\n' > "$LK/x.csv"; printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns
  LC_ALL=en_US.UTF-8 scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./l1\.md:' "$O"; ck $? leak-sweep.sh "a Latin-1 file, the caller's locale UTF-8 → read, hit" show
  grep -q '^BINARY: not swept.*\./x\.csv' "$O"; ck $? leak-sweep.sh "a file grep calls binary (a NUL) → named and refused beside the hit, never silent" show
  rm -f "$LK/l1.md" "$LK/x.csv"
  # Private-fork scope skips the operator's data files, not the shipped ones beside them; and files are chosen by path before
  # grep reads them, so neither a ':1:' inside a name nor a nested .leak-patterns hides a file.
  mkdir -p "$LK/LEDGER"; for f in CLAUDE.md theses.template.md theses.md; do echo ZZQXV > "$LK/LEDGER/$f"; done
  echo ZZQXV > "$LK/scripts/.leak-patterns"; echo ZZQXV > "$LK/OPERATOR.md:1:x.md"
  printf '[scope]\nprivate_fork: true\n[tickers]\nZZQXV\n[names]\n[exempt]\n' > .leak-patterns; scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./LEDGER/CLAUDE\.md:' "$O" && grep -q '^\./LEDGER/theses\.template\.md:' "$O" && ! grep -q '^\./LEDGER/theses\.md:' "$O"
  ck $? leak-sweep.sh "private fork: LEDGER/CLAUDE.md, LEDGER/*.template.md (shipped) → hit; LEDGER/theses.md (data) → skipped" show
  grep -q '^\./scripts/\.leak-patterns:' "$O" && grep -qF './OPERATOR.md:1:x.md:1:' "$O"; ck $? leak-sweep.sh "a nested .leak-patterns, and a file named OPERATOR.md:1:x.md → swept" show
  rm -rf "$LK/LEDGER" "$LK/scripts/.leak-patterns" "$LK/OPERATOR.md:1:x.md"
  NM="$SCR/nm"; mkdir -p "$NM/a/jane-doe"; echo ok > "$NM/a/ABQ_study.md"; echo ok > "$NM/a/jane-doe/n.md"; echo ok > "$NM/a/entry_zzqxv.md"; echo ok > "$NM/a/meta-zzqxv.json"; echo ok > "$NM/a/abqish.md"
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\nABQ\n[names]\njane[ ._-]?doe\n[exempt]\n' > .leak-patterns; scripts/leak-sweep.sh "$NM" >"$O" 2>&1; rc=$?
  [ "$rc" = 1 ] && grep -q '^\./a/ABQ_study\.md:0:' "$O" && grep -q '^\./a/jane-doe/n\.md:0:' "$O" && grep -q '^\./a/entry_zzqxv\.md:0:' "$O" && ! grep -qE 'abqish|meta-zzqxv' "$O"
  ck $? leak-sweep.sh "names: a 3-letter ticker segment, a name in a folder, a lowercase ticker in an _ identifier → hit at line 0; a longer word, a lowercase ticker beside a hyphen → not" show
  printf '[scope]\nprivate_fork: false\n[tickers]\nZZQXV\nABQ\n[names]\njane[ ._-]?doe\n[exempt]\na/ABQ_::ABQ\na/jane-doe/::jane\na/entry_::zzqxv\n' > .leak-patterns; scripts/leak-sweep.sh "$NM" >"$O" 2>&1
  ck $? leak-sweep.sh "names: each hit is silenced by an ordinary [exempt] file::pattern line → CLEAN" show
  # grep's own exit status: a file it cannot read is not a file without hits.
  if [ "$(id -u)" != 0 ]; then echo x > "$LK/u.md"; chmod 000 "$LK/u.md"; scripts/leak-sweep.sh "$LK" >"$O" 2>&1; rc=$?; chmod 644 "$LK/u.md"; rm -f "$LK/u.md"
    [ "$rc" = 3 ] && grep -q '^SWEEP FAILED' "$O"; ck $? leak-sweep.sh "a file grep cannot read → exit 3 (refused), not CLEAN" show
  else sk leak-sweep.sh "running as root, so no file is unreadable — the grep-failure case was not built"; fi
  if [ -n "$pb" ]; then mv "$pb" .leak-patterns; pb=""; else rm -f .leak-patterns; fi
  # A killed run's leftover: this script, alone in a scratch folder (no hooks there, so a run that is not stopped ends at once with
  # "no hooks"), must stop on each invented word and leave the file as it was; a user's own file and no file at all are not stopped.
  KR="$SCR/kr"; mkdir -p "$KR/scripts" "$KR/tmp/tmp.a/tmp.b"; cp scripts/harness-selftest.sh "$KR/scripts/"; echo mine > "$KR/tmp/tmp.a/tmp.b/lp.bak"
  kr(){ ( unset HARNESS_LOG; TMPDIR="$KR/tmp" bash "$KR/scripts/harness-selftest.sh" ) >"$O" 2>&1; }
  bad=""; for w in ZZQXV "ZZZZ""Q" FND1 'jane[ ._-]?doe'; do printf '[tickers]\n%s\n[exempt]\n' "$w" > "$KR/.leak-patterns"; cp "$KR/.leak-patterns" "$SCR/kr.was"
    kr; rc=$?; [ "$rc" = 2 ] && grep -q '^STOP: \.leak-patterns' "$O" && grep -q 'tmp\.a/tmp\.b/lp\.bak$' "$O" && ! grep -q 'no hooks' "$O" && cmp -s "$KR/.leak-patterns" "$SCR/kr.was" || bad="$bad $w"; done
  [ -z "$bad" ]; ck $? harness-selftest.sh "a killed run's .leak-patterns → stopped at the start, the file untouched, the saved copy named${bad:+ (not:$bad)}" show
  bad=""; for w in mine none; do if [ $w = mine ]; then printf '[tickers]\nXZZQXVA\n# ZZQXV\n[exempt]\nscripts/::ZZQXV\n' > "$KR/.leak-patterns"; else rm -f "$KR/.leak-patterns"; fi
    kr; ! grep -q '^STOP' "$O" && grep -q 'no hooks' "$O" || bad="$bad $w"; done
  [ -z "$bad" ]; ck $? harness-selftest.sh "a user's own .leak-patterns, and none at all → not stopped${bad:+ (not:$bad)}" show
  sed 's/^if grep -qxE .ZZQXV/if false \&\& grep -qxE '"'"'ZZQXV/' scripts/harness-selftest.sh > "$KR/scripts/harness-selftest.sh"
  printf '[tickers]\nZZQXV\n' > "$KR/.leak-patterns"; kr; ! cmp -s scripts/harness-selftest.sh "$KR/scripts/harness-selftest.sh" && ! grep -q '^STOP' "$O"
  ck $? harness-selftest.sh "mutant stop-off: the same leftover is not stopped — so the case above is a real check" show
  [ -f .leak-patterns ] || printf '  ⚠ no .leak-patterns on this checkout — every push will be blocked until /onboard group J\n'
  # Both push hooks must agree on what a push is, or one of them is the gap the other was fixed for.
  gm(){ sed -n '/^# ── git matcher/,/^# ── end git matcher/p' "$1"; }
  [ -n "$(gm "$H/lane2-guard.sh")" ] && [ "$(gm "$H/lane2-guard.sh")" = "$(gm "$H/leak-guard.sh")" ]; ck $? leak-guard.sh "its git matcher is lane2-guard.sh's, line for line"
fi

echo "── orphan-branch-check (live remote)"
if [ -z "$NOGH" ]; then t orphan-branch-check.sh 0 '{}' "no orphan branches right now"; else sk orphan-branch-check.sh "no orphan branches right now: needs gh"; fi
# gh failing (cloud sessions get a GraphQL 403) must mean "unknown", not "no open PRs" — the first version flagged every PR
# branch as an orphan.
fg="$(mktemp -d)"; printf '#!/bin/sh\nexit 1\n' > "$fg/gh"; chmod +x "$fg/gh"
PATH="$fg:$PATH" t orphan-branch-check.sh 0 '{}' "gh unavailable → skipped, not accused"
rm -rf "$fg"
# gh pr list returns 30 rows by default: with 31+ open PRs the hook called open PRs' branches orphans. This gh wrapper
# answers only when --limit is passed.
if [ -z "$NOGH" ]; then
  rg="$(command -v gh)"; fg="$(mktemp -d)"
  printf '#!/bin/sh\ncase " $* " in *" --limit "*) exec "%s" "$@";; esac\nexit 0\n' "$rg" > "$fg/gh"; chmod +x "$fg/gh"
  PATH="$fg:$PATH" t orphan-branch-check.sh 0 '{}' "open PRs listed past gh's 30-row default (--limit)"
  rm -rf "$fg"
else sk orphan-branch-check.sh "open PRs listed past gh's 30-row default: needs gh"; fi

echo "── session-start"; printf '{}' | "$H/session-start.sh" | sed 's/^/  │ /'
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  hp="$(git rev-parse --git-path hooks)"
  if [ -n "$(git config --get core.hooksPath)" ]; then printf '  ⚠ core.hooksPath is set in this clone — the git pre-push Lane 2 / leak / routine scope check cannot run here (lane2-guard.sh still does)\n'
  elif cmp -s "$hp/pre-push" scripts/git-hooks/pre-push; then ck 0 session-start.sh "this clone's git pre-push hook is installed and current"
  else printf '  ⚠ %s/pre-push is not this repo'"'"'s hook — the git pre-push Lane 2 / leak / routine scope check does not run in this clone\n' "$hp"; fi
fi

echo "── routines ↔ runners ↔ notifier ↔ scope"
RJ=RUNNERS/routines.json; [ -f "$RJ" ] || RJ=RUNNERS/routines.example.json
letters="$(python3 -c "import json,sys;print(' '.join(r['letter'] for r in json.load(open(sys.argv[1]))['routines']))" "$RJ" 2>/dev/null)"
# A quick desk has no routine: quickstart.py writes `routines: []`, and only OPERATOR.md's PROFILE line allows it. Any other desk with none
# has lost them.
routines_listed() {   # $1 the routines file, $2 OPERATOR.md
  python3 -c "import json,re,sys
rs=json.load(open(sys.argv[1]))['routines']
try: op=open(sys.argv[2]).read()
except OSError: op=''
quick=[x.startswith('quick@') for x in re.findall(r'(?m)^- PROFILE: *(\S+)',op)]==[True]
sys.exit(0 if isinstance(rs,list) and (rs or quick) else 1)" "$1" "$2" 2>/dev/null
}
routines_listed "$RJ" OPERATOR.md; ck $? "${RJ#RUNNERS/}" "parses and lists routines (${letters:-none, as a quick desk has})"
rl="$(mktemp -d)"; printf '{"routines": []}\n' > "$rl/none.json"; printf '{"routines": [{"letter": "W"}]}\n' > "$rl/w.json"; printf '{"routines": [\n' > "$rl/half.json"
printf -- '- PROFILE: quick@0.1.0\n' > "$rl/quick.md"; printf -- '- PROFILE: standard@0.1.0\n- note: was quick@0.1.0\n' > "$rl/standard.md"
routines_listed "$rl/none.json" "$rl/quick.md"; ck $? routines_listed "no routine on a quick desk passes"
routines_listed "$rl/w.json" "$rl/standard.md"; ck $? routines_listed "a routine on a standard desk passes"
for c in none:standard none:absent half:quick; do
  ! routines_listed "$rl/${c%%:*}.json" "$rl/${c#*:}.md"; ck $? routines_listed "refused: ${c%%:*}.json with ${c#*:}.md"
done
rm -rf "$rl"
for L in $letters; do
  [ -f "RUNNERS/routine_$L.md" ]; ck $? "routine_$L.md" "runner exists for $L, listed in ${RJ#RUNNERS/}"
done
if [ "$RJ" = RUNNERS/routines.json ]; then   # ids exist only once /routines has created them — never in the example
  ids="$(python3 -c "import json,sys
rs=json.load(open(sys.argv[1]))['routines']
print(' '.join(r['letter'] for r in rs if not r.get('id') or r['id'].startswith('<')) or '-')
print(' '.join(r['letter'] for r in rs if r.get('id') and not r['id'].startswith('<') and not r['id'].startswith('trig_')) or '-')" "$RJ")"
  ph="$(printf '%s\n' "$ids" | sed -n 1p)"; bad="$(printf '%s\n' "$ids" | sed -n 2p)"
  if [ "$bad" != - ]; then ck 1 routines.json "ids for $bad are neither trig_… nor the placeholder (recorded wrong?)"
  elif [ "$ph" != - ]; then printf '  ⚠ %-22s %s\n' routines.json "no id yet for $ph — /routines creates them and records each trig_ id"
  else ck 0 routines.json "every routine has a trig_ id"; fi
fi
# The brief reaches the operator only through its Action (routines act as the operator's own GitHub account, and GitHub never
# notifies you of your own issues or PRs); the GitHub Actions section above runs it.
if printf ' %s ' "$letters" | grep -q ' B '; then
  [ -f .github/workflows/brief-notify.yml ]; ck $? brief-notify.yml "B is listed: its notifier is here"
fi
# Every path a runner's § Write back names must be inside the scope routine_scope_guard.py enforces for that letter — or a
# routine doing exactly what its runner says would have its push refused, and its clone's evidence lost with it.
python3 -B - <<'PY' > "$O" 2>&1
import os, re, sys
sys.path.insert(0, 'scripts'); import routine_scope_guard as g
for L in 'WXDMQB':
    f = f'RUNNERS/routine_{L}.md'
    if not os.path.exists(f): continue
    text = open(f).read()
    if L == 'B':
        paths = re.findall(r'DIGEST/[^\s`)]*', text)
    else:
        m = re.search(r'^## Write back\n(.*?)(?=^## |\Z)', text, re.S | re.M)
        paths = re.findall(r'`([^`\s]+\.md)`', m.group(1)) if m else []
        paths = [p if '/' in p else 'LEDGER/' + p for p in paths]
    paths = sorted({re.sub(r'<[^>]*>', 'EX', p) for p in paths})
    out = [p for p in paths if not (g.allowed(L, 'A', p) or g.allowed(L, 'M', p))]
    if not paths: print(f'F\troutine_{L}.md\tnames no path it writes — the scope cannot be checked against it')
    elif out: print(f'F\troutine_{L}.md\twrites {", ".join(out)} — outside routine_scope_guard.py\'s scope for {L}')
    else: print(f'P\troutine_{L}.md\tits {len(paths)} written paths are inside routine_scope_guard.py\'s scope')
PY
[ -s "$O" ] || printf 'F\troutine_scope_guard\tthe runner check did not run\n' > "$O"
while IFS="$(printf '\t')" read -r k col lab; do
  case "$k" in P) ck 0 "$col" "$lab";; F) ck 1 "$col" "$lab";; *) ck 1 scope-vs-runners "$k $col $lab";; esac
done < "$O"
# A definitional question parked on the operator is a decision nobody makes (LESSONS §31): the desk decides undefined terms
# (INPUTS/standard.md § Undefined terms) and sends the operator facts, never interpretation. So no un-struck item in
# OPERATOR.md § Open may send the operator to an outside authority with a question. List items only — the section's own
# instruction line quotes the forbidden shape.
# A fork onboarded before the desk decided terms carries the item the old /onboard wrote, `send Q<a>..Q<n> to <who>`, which
# names no body the patterns knew — so that shape is matched as written.
parked(){ awk '/^## Open/{f=1;next} /^## /{f=0} f' "$1" | grep -E '^[[:space:]]*([-*+]|[0-9]+[.)])[[:space:]]' | grep -v '~~' \
  | grep -iE "(^|[^a-z])ask (the |your |a )?(issuing body|standard'?s? (issuing )?body|scholar|mufti|imam|shari.?ah board|certifier)|(send|email|put|take|raise)[^.]{0,40}questions? [^.]{0,20}to (the |your |a )?(issuing body|scholar|mufti|shari.?ah board|certifier)|questions? for (the |your )?(issuing body|scholar|mufti|shari.?ah board|certifier)|(^|[^a-z])send Q[0-9]+([.]{2}Q?[0-9]+)? to |scholar questions?" || true; }
FX="$SCR/operator.md"
printf '## Open\n- 9999-01-15: send Q1..Q3 to the issuing body (https://example.org/ask) — open since 9999-01-10\n' > "$FX"
[ -n "$(parked "$FX")" ]; ck $? "OPERATOR (Open)" "fires on the legacy item 'send Q<a>..Q<n> to <who>'"
printf '## Open\n- 9999-01-15: ask the issuing body whether finance leases count as debt\n' > "$FX"
[ -n "$(parked "$FX")" ]; ck $? "OPERATOR (Open)" "fires on 'ask the issuing body whether …'"
printf '## Open\n- 9999-01-15: renew the data subscription\n- ~~9999-01-10: send Q1..Q3 to the issuing body~~ done\n## Desk tasks\n- determine Q1..Q3 by the declared hierarchy\n' > "$FX"
[ -z "$(parked "$FX")" ]; ck $? "OPERATOR (Open)" "quiet on a fact task, a struck item and § Desk tasks"
OF="${OPERATOR_FILE:-OPERATOR.md}"
if [ -f "$OF" ]; then
  q="$(parked "$OF")"
  [ -z "$q" ]; ck $? "${OF##*/} (Open)" "no definitional question parked on the operator — the desk decides it (LESSONS §31)"
  [ -n "$q" ] && printf '%s\n' "$q" | head -2 | sed 's/^/      /'
fi
echo "── git matcher regression table (scripts/matcher-cases.tsv)"
# Every spelling an adversarial pass has found, blocked and allowed, scored against BOTH hooks. Context A: main carries an
# unpushed Lane 2 commit and the tree holds a token the sweep flags, so each hook refuses exactly when it sees a push.
# Context B: a branch carrying nothing to refuse, so only the skip-hook flag or a soft reset can be refused.
if [ -f scripts/matcher-cases.tsv ]; then
  MA="$SCR/mta"; MB="$SCR/mtb"; mkdir -p "$MA" "$MB"; mk "$MA"; mk "$MB"
  for d in "$MA/c" "$MB/c"; do mkdir -p "$d/scripts"; cp scripts/leak-sweep.sh "$d/scripts/"; done
  echo x >> "$MA/c/LEDGER/screen_ledger.md"; echo "token ZZQXV" > "$MA/c/notes.md"
  printf '[tickers]\nZZQXV\n' > "$MA/c/.leak-patterns"
  git -C "$MA/c" add LEDGER/screen_ledger.md notes.md && git -C "$MA/c" commit -qm "notes: screen (a human commit)"
  git -C "$MB/c" checkout -q -b w-9999-01-01-x && echo x >> "$MB/c/LEDGER/run_log.md" \
    && git -C "$MB/c" commit -qam "W-9999-01-01: log" && git -C "$MB/c" push -q -u origin w-9999-01-01-x
  printf '[tickers]\nZZQXV\n' > "$MB/c/.leak-patterns"
  python3 - "$ROOT/$H" "$MA/c" "$MB/c" scripts/matcher-cases.tsv > "$O" 2>&1 <<'PY'
import json, os, queue, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
hooks, ra, rb, cases = sys.argv[1:5]
env = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_NOSYSTEM='1'); env.pop('LANE2_OK', None)
# Eight rows at a time, printed in the table's order. The hooks fetch, and two fetches in one clone can refuse each other, so each
# worker has its own copy of both clones. A row that crashes ends the run with an error, as before.
free = queue.Queue()
for i in range(8):
    free.put([shutil.copytree(r, f'{r}.w{i}', symlinks=True) for r in (ra, rb)])
def row(line):
    exp, cmd = line.split('\t', 1)
    cmd = cmd.replace('\\n', '\n').replace('\\t', '\t')
    ctx, want = exp[0], exp[1:]
    p = json.dumps({"session_id": "s", "hook_event_name": "PreToolUse", "tool_name": "Bash",
                    "tool_input": {"command": cmd, "description": "x", "timeout": 120000, "run_in_background": False},
                    "tool_use_id": "toolu_01"})
    pair = free.get()
    try:
        repo, got = pair[0 if ctx == 'A' else 1], ''
        for h in (['lane2-guard.sh', 'leak-guard.sh'] if ctx == 'A' else ['lane2-guard.sh']):
            r = subprocess.run([os.path.join(hooks, h)], input=p.encode(), capture_output=True, cwd=repo,
                               env=dict(env, CLAUDE_PROJECT_DIR=repo))
            got += str(r.returncode)
    finally:
        free.put(pair)
    return None if got == want else f'      {ctx}{want} got {got}: {cmd[:110]!r}'
rows = [l for l in (x.rstrip('\n') for x in open(cases, encoding='utf-8')) if l and not l.startswith('#')]
with ThreadPoolExecutor(8) as ex:
    wrong = list(ex.map(row, rows))
for w in wrong:
    if w: print(w)
n, bad = len(rows), sum(1 for w in wrong if w)
print(f'{n} cases, {bad} wrong'); sys.exit(1 if bad else 0)
PY
  ck $? matcher-cases.tsv "$(tail -1 "$O")"; grep '^      ' "$O" | head -8
  # Every git/gh line a runner's recipe shows (fenced, in RUNNERS/*.md) must be a row above, word for word, that the hooks
  # allow (A00, or B0 for a push): a comment quoting a soft reset once sat on the Lane 1 recipe's first line, and the
  # documented step itself was refused.
  python3 - scripts/matcher-cases.tsv RUNNERS/*.md > "$O" 2>&1 <<'PY'
import re, sys
ok = {l.rstrip('\n').split('\t', 1)[1] for l in open(sys.argv[1], encoding='utf-8') if l.split('\t', 1)[0] in ('A00', 'B0')}
miss = [f'{f}: {l}' for f in sys.argv[2:] for b in re.findall(r'^```[^\n]*\n(.*?)^```', open(f, encoding='utf-8').read(), re.S | re.M)
        for l in b.split('\n') if re.match(r'(git|gh) ', l) and l not in ok]
print('\n'.join(miss) or 'all pinned'); sys.exit(1 if miss else 0)
PY
  ck $? matcher-cases.tsv "every git/gh line in a runner's fenced recipe is an allowed row (A00/B0), word for word" show
else ck 1 matcher-cases.tsv "missing — the hooks' comments promise it is scored"; fi
echo "── scripts (offline)"
# Each script carries its own fixtures, built from the one mistake it is most likely to make (LESSONS §33, §34).
# Four at a time, the longest first; the lines are printed in the order of the lists. No exit code left: a failure.
sfs="business_reading revenue_reading traced_share sec_balance_sheet_screen verify_citations module_check evidence_to_citations build_catalog run_mutants new_module drive_breaker stage_cost stream_census setup_check fill_set tune_set glossary_check fixed_numbers_check tokens profile_check screen_to_evidence run_s refresh_suggestion run_quick_read s_workflow routine_scope_guard e2e_check quickstart reading_check agent_commands_check"
sfe="quick-read/evals/score onboard/evals/quick/score"
sfd=$(mktemp -d)
{ printf 'scripts/%s.py\n' quickstart e2e_check glossary_check; printf '.claude/skills/%s.py\n' $sfe; printf '.claude/skills/%s.py+blind\n' $sfe
  printf 'scripts/%s.py\n' $sfs | grep -vE '/(quickstart|e2e_check|glossary_check)[.]py$'; } | sfd="$sfd" xargs -P 4 -n 1 sh -c '
  k=$(printf %s "$1" | tr / _); case "$1" in *+blind) m="--mutant blind";; *) m="";; esac
  python3 -B "${1%+blind}" --selftest $m >"$sfd/$k" 2>&1 </dev/null; echo $? >"$sfd/$k.rc"' _
sf(){ local k; k=$(printf %s "$1" | tr / _); cp "$sfd/$k" "$O" 2>/dev/null || : >"$O"; return "$(cat "$sfd/$k.rc" 2>/dev/null || echo 99)"; }
for s in $sfs; do
  sf "scripts/$s.py"; ck $? "$s.py" "--selftest: $(tail -1 "$O" | cut -c1-60)"
done
# The quick-read skill's and /onboard quick's eval scorers (no model): sound passes, planted defects refused, blinded scorer fails.
for s in $sfe; do
  sf ".claude/skills/$s.py"; ck $? "$s.py" "--selftest: $(tail -1 "$O" | cut -c1-60)"
  sf ".claude/skills/$s.py+blind"; rc=$?
  [ $rc -eq 1 ] && grep -q '^selftest FAIL' "$O"; ck $? "$s.py" "mutant blind caught"
done; rm -rf "$sfd"
# The glossary's live check on the shipped tree (every project word an onboarding question uses has an entry, every question
# reaches the GLOSSARY link; selftest above plants the defects), and setup_check on its own help (the command line parses).
python3 -B .claude/skills/onboard/evals/change/change_eval.py --selftest >"$O" 2>&1; ck $? change_eval.py "--selftest: $(tail -1 "$O")"
python3 -B scripts/fixed_numbers_check.py >"$O" 2>&1; ck $? fixed_numbers_check.py "the shipped tree: $(tail -1 "$O")"
python3 -B scripts/glossary_check.py >"$O" 2>&1; ck $? glossary_check.py "the shipped tree: $(tail -1 "$O")"
python3 -B scripts/agent_commands_check.py >"$O" 2>&1; ck $? agent_commands_check.py "the shipped tree: $(tail -1 "$O")" show
bash scripts/harness-selftest.sh --no-such-option >"$O" 2>&1; [ $? = 2 ] && grep -q "^usage: " "$O"; ck $? harness-selftest.sh "an option it does not know is refused, nothing run"
# The cold-newcomer arm (design §8.3 step 5c, TODO row 6): the jargon check on the shipped tree and its selftest (one planted defect per
# rule), the channel against a fake claude, the scorer on the invented example runs and the three newcomer mutants, and the headless
# runner's fail-closed cases with a mutant (a budget-capped run scored as a success). No model is called.
python3 -B .claude/skills/onboard/evals/terms_check.py >"$O" 2>&1; ck $? terms_check.py "the shipped tree (every user-facing file): $(tail -1 "$O")"
python3 -B .claude/skills/onboard/evals/terms_check.py --selftest >"$O" 2>&1; ck $? terms_check.py "--selftest: $(tail -1 "$O")"
python3 -B scripts/skill-evals/tools/newcomer.py --selftest >"$O" 2>&1; ck $? newcomer.py "--selftest: $(tail -1 "$O")"
python3 -B .claude/skills/onboard/evals/make_mutants.py --check >"$O" 2>&1; ck $? make_mutants.py "the onboard mutants are built from today's SKILL.md: $(tail -1 "$O")" show
python3 -B .claude/skills/onboard/evals/score.py --selftest >"$O" 2>&1; ck $? onboard/evals/score.py "--selftest (planted interviews): $(tail -1 "$O")"
python3 -B .claude/skills/onboard/evals/newcomer_score.py --selftest >"$O" 2>&1; ck $? newcomer_score.py "--selftest (personas, mutants, planted defects): $(tail -1 "$O")"
python3 -B scripts/skill-evals/tests/test_headless.py >"$O" 2>&1; ck $? evalkit.py "run --headless fail-closed cases: $(tail -1 "$O")"
python3 -B scripts/skill-evals/tests/test_headless.py --mutant >"$O" 2>&1; [ $? != 0 ]; ck $? evalkit.py "run --headless mutant (a budget-capped run scored as a success) caught"
# Row 5a: the profiles pass their six refusals and the S path runs setup to run report, no model, each layer's output equal to its
# expected copy (the mutants of both are in the loop below).
python3 -B scripts/profile_check.py >"$O" 2>&1; ck $? profile_check.py "the shipped profiles: $(tail -1 "$O")"
python3 -B scripts/e2e_check.py >"$O" 2>&1; ck $? e2e_check.py "$(tail -1 "$O")"
# The run controls (LESSONS §66-68): the breaker and the stage-cost check above; the two waits that spend no model tokens here,
# each with its mutants (start_at waits for the next whole minute; each script runs its mutants side by side).
# Each is run with the script under test under sh and under dash (TSH), where dash is installed.
# The four runs go side by side: they are nearly all waiting. A run that left no exit code fails.
W="$(mktemp -d)"; wp=""
for s in test_start_when test_start_at; do for tsh in sh dash; do
  command -v "$tsh" >/dev/null 2>&1 || continue
  ( TSH="$tsh" JOBS=6 bash "scripts/$s.sh" >"$W/$s.$tsh" 2>&1; echo $? >"$W/$s.$tsh.rc" ) & wp="$wp $!"
done; done
for p in $wp; do wait "$p"; done
for s in test_start_when test_start_at; do for tsh in sh dash; do
  command -v "$tsh" >/dev/null 2>&1 || { sk "$s.sh" "under $tsh: not installed"; continue; }
  O2="$W/$s.$tsh"; ck "$(cat "$O2.rc" 2>/dev/null || echo 1)" "$s.sh under $tsh" "$(grep -c '^PASS' "$O2") PASS lines, last: $(tail -1 "$O2" | cut -c1-50)"
done; done
rm -rf "$W"
# Their mutants: each must make the selftest print "selftest FAIL" and exit 1. A crash is not a catch.
# They run four at a time (one after another they took over two minutes); the verdicts are then read in the order of the list, and a run that
# left no exit code fails.
SM="tune_set:words-only tune_set:no-override tune_set:other-amount tune_set:both-in-lock fill_set:no-mark fill_set:note-in-text fill_set:purification fill_set:old-digest fill_set:silent-tier fill_set:published-limit fill_set:no-colon fill_set:bare-decimal agent_commands_check:prefix_ok agent_commands_check:argument_ok agent_commands_check:export_ok agent_commands_check:assign_ok agent_commands_check:fence_unread agent_commands_check:strings_unread agent_commands_check:comments_unread agent_commands_check:by_hand_anywhere agent_commands_check:own_files_read agent_commands_check:stale_list_ok drive_breaker:loose drive_breaker:unknown_ok drive_breaker:nolower drive_breaker:quoting drive_breaker:allow_any drive_breaker:nofields stage_cost:never stage_cost:open stage_cost:blind stage_cost:subagents stage_cost:shared_sub stage_cost:sub_inkey stage_cost:r1_cost stage_cost:r2_after stage_cost:r3_skip stage_cost:r3_tokens stage_cost:r3_id stage_cost:r4_none stage_cost:r5_half stage_cost:g2_noinput stage_cost:g3_noinit stage_cost:g3_initorder stage_cost:g3_sid stage_cost:g3_sidempty stage_cost:g4_emptyid stage_cost:g5_resparent stage_cost:g6_iserror stage_cost:g7_utf8 stage_cost:g8_parent stage_cost:g9_total stage_cost:g9_limits stage_cost:g9_selftest stage_cost:x1_noexit stage_cost:x2_exitzero stage_cost:x3_sidall stage_cost:x4_index stage_cost:x5_costdec stage_cost:x6_lastusd stage_cost:x7_synth stage_cost:x8_aftersub stage_cost:x9_boolerr stage_cost:y1_reason stage_cost:y2_brace stage_cost:y3_worst stage_cost:y4_initcount stage_cost:y5_orderresult stage_cost:z1_sharedlims stage_cost:z2_isreason stage_cost:z2_phrase stage_cost:z3_tailany stage_cost:z3_anysys stage_cost:z3_anystate stage_cost:z3_subany stage_cost:z3_nolife stage_cost:z4_termreason stage_cost:z4_nonstr stage_cost:z7_firstreason stage_cost:z8_rawreason stage_cost:z8_keepcr stage_cost:z8_keep7f stage_cost:z8_noc1 stage_cost:z8_cut130 stage_cost:z8_nonascii stage_cost:z5_subinit stage_cost:z5_firstsub stage_cost:z5_half stage_cost:z6_errcost drive_breaker:window_le_max drive_breaker:min0 drive_breaker:raggedok drive_breaker:dupheader drive_breaker:emptyitem drive_breaker:nostrip drive_breaker:swapmaxmin drive_breaker:overlapok stream_census:strip stage_cost:z9_rawpath stage_cost:z9_nobound stage_cost:z9_nonet stage_cost:z9_emptyreason stream_census:rawlabel stream_census:subraw stream_census:nocatch stream_census:noallow stream_census:casefold stream_census:dbgpath stream_census:lateinf stream_census:unreadasother tokens:usage_ok tokens:kind_free tokens:s_tokens_ok tokens:cost_unlabelled tokens:summary_ok tokens:polluted_in tokens:kinds_merged tokens:one_run tokens:no_margin profile_check:fields_free profile_check:id_free profile_check:module_free profile_check:version_free profile_check:caps_free profile_check:tier_free profile_check:routine_r0_free profile_check:job_free profile_check:cannot_free profile_check:measured_free profile_check:cover_free profile_check:tools_free profile_check:budget_free profile_check:sets_free screen_to_evidence:review_counted screen_to_evidence:invented screen_to_evidence:outage_is_nofiling screen_to_evidence:recheck_blind screen_to_evidence:xbrl_on_face screen_to_evidence:xbrl_unsourced run_s:overwrite run_s:sums run_s:ignore_sets run_s:sets_over_max run_s:fallback_dropped run_s:outage-is-nofiling run_s:refusal-unexplained run_s:funds-need-quotes run_s:refusal-loses-run run_s:bad-quote-kept run_s:bad-quote-unnamed run_s:caption-whole run_s:open-test-unnamed run_s:open-line-early run_s:offline-asks run_s:foreign-numbers run_s:refresh-unchecked run_s:refresh-dropped run_s:refresh-unsourced run_s:refresh-runs-itself routine_scope_guard:old-s-row profile_check:cap_free profile_check:read_optional run_s:set_beside_mark refresh_suggestion:refresh-dropped refresh_suggestion:refresh-unsourced refresh_suggestion:refresh-runs-itself run_quick_read:no-research run_quick_read:token-cap-ignored run_quick_read:drift-blind e2e_check:compare_off e2e_check:model_call e2e_check:marker_blind quickstart:public_ok quickstart:email_free quickstart:set_free quickstart:silent_default quickstart:no_lock quickstart:overwrite quickstart:no_tickers quickstart:uncertified_pass quickstart:upgrade_drops_set quickstart:upgrade_asks_nothing quickstart:upgrade_rewrites reading_check:names reading_check:form reading_check:copied reading_check:closed reading_check:slot reading_check:missing"
MD=$(mktemp -d)
printf '%s\n' $SM | xargs -n1 -P4 sh -c 'python3 -B "scripts/${2%%:*}.py" --selftest --mutant "${2#*:}" >"$1/$2.out" 2>&1; echo $? >"$1/$2.rc"' sh "$MD"
for sm in $SM; do
  cp "$MD/$sm.out" "$O" 2>/dev/null || echo "left no output" >"$O"
  [ "$(cat "$MD/$sm.rc" 2>/dev/null)" = 1 ] && grep -q '^selftest FAIL' "$O" && ! grep -q '^Traceback' "$O"; ck $? "${sm%%:*}.py" "mutant ${sm#*:} caught"
done; rm -rf "$MD"
# The company table (every registrant, failures included), its readers and the map's status view, each with its mutants.
for s in scripts/company_facts_table scripts/companies modules/input/coverage-map/src/map_status; do
  python3 -B "$s.py" --selftest >"$O" 2>&1; ck $? "$(basename "$s").py" "--selftest: $(tail -1 "$O" | cut -c1-60)"
done
for sm in scripts/company_facts_table:{debt-partial,mixed-accession,other-date,partial-passes,keep-unregistered,input-only,unsorted,copy-note,keep-date,second-wording,under-is-at-most,income-limit-50,floor-always,unread-ignored,ceiling-over,any-floor-proves,floor-is-ceiling,ltd-plus-current,base-over-total,part-over-holder,other-debt-ignored,fail-without-breach,pass-with-breach,no-sheet-kept,depositary-kept,currency-unchecked,implausible-kept,par-skipped,never-stale,lease-in-combined,tags-short,first-currency,dates-unordered,superseded-fresh,unlisted-silent,two-rows-kept} scripts/companies:{bare-unsaid,low-passes,filter-off,b3-unread-ignored,contract-fails,no-cash-note,any-receivables,dot-class-unknown} modules/input/coverage-map/src/map_status:{fail-dropped,themeless-dropped,all-listed,stale-unmarked}; do
  python3 -B "${sm%%:*}.py" --selftest --mutant "${sm#*:}" >"$O" 2>&1; rc=$?
  [ $rc -eq 1 ] && grep -q '^selftest FAIL' "$O" && ! grep -q '^Traceback' "$O"; ck $? "$(basename "${sm%%:*}").py" "mutant ${sm#*:} caught"
done
# traced_share.py --from-tags (paid test 2d-3): an AUDIT line claiming more traced cells than its own tables tag must fail;
# broken (the floor never compared, or a legend letter read as a tag), the selftest must catch it.
for m in "if c > t), None)|if False), None)" "(not c.strip('\`*').upper().startswith('N/A')) and bool(CELL_TAG.search(c))|True"; do
  T=$(mktemp -d); cp scripts/traced_share.py "$T/"; python3 - "$T/traced_share.py" "${m%%|*}" "${m#*|}" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/traced_share.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? traced_share.py "mutant caught: --from-tags ${m%%|*}" show
done
# sec_balance_sheet_screen.py: each reading rule its selftest pins, broken one at a time, must make it fail (a whole
# long-term debt summed away as a subtotal; debt printed after the last total; a capitalization sheet's equity block read
# as equity; a blank first column; scripts/fixtures/sec_screen/mutants.py).
python3 -B scripts/fixtures/sec_screen/mutants.py >"$O" 2>&1; ck $? sec_balance_sheet_screen.py "$(tail -1 "$O" | cut -c1-60)"
# The skill evals' browser stand-in (scripts/skill-evals/tools/browser.py): captures that differ only after '#' or '?' are
# separate pages, a post-click capture is reached only by its click, and every fixture's captures are reached by their own
# URLs. The tool as it was before the fix (a plain navigate landed on the post-click page) must fail the same cases.
python3 -B scripts/skill-evals/tests/test_browser.py --mutants >"$O" 2>&1
ck $? test_browser.py "$(tail -1 "$O" | sed 's/^selftest: //' | cut -c1-80)"
# join_central.sh (2026-12-27): a copy made with "Use this template" shares no history with the published repository, and SETUP's merge refused.
JC=$(mktemp -d); JS="$PWD/scripts/join_central.sh"; ROOT_SETUP="$PWD/SETUP.md"; jg() { git -c user.name=t -c user.email=t@example.org -c commit.gpgsign=false "$@"; }
( set -e; mkdir "$JC/up" "$JC/mine"; cd "$JC/up"; git init -q; git symbolic-ref HEAD refs/heads/main
  echo one > a; echo keep > b; git add .; jg commit -qm v1; echo two > a; jg commit -qam v2
  cp a b ../mine; echo three > a; echo new > c; git add .; jg commit -qm v3
  cd ../mine; git init -q; git symbolic-ref HEAD refs/heads/main; git config user.name t; git config user.email t@example.org; git config commit.gpgsign false
  git add .; git commit -qm "Initial commit"; echo "my line" >> b; echo holdings > own; git add .; git commit -qm mine; git remote add upstream "$JC/up" ) >"$O" 2>&1
( cd "$JC/mine"; "$JS"; [ $? = 2 ] ) >"$O" 2>&1; ck $? join_central.sh "upstream not fetched → exit 2, says what to do"
( cd "$JC/mine"; git fetch -q upstream; ! git merge --no-edit upstream/main ) >"$O" 2>&1 && grep -q 'unrelated histories' "$O"; ck $? join_central.sh "without it the merge refuses (unrelated histories)"
( cd "$JC/mine"; echo x >> b; "$JS"; r=$?; git checkout -q b; [ $r = 2 ] ) >"$O" 2>&1; ck $? join_central.sh "uncommitted changes → exit 2"
( cd "$JC/mine"; h=$(git rev-parse 'HEAD^{tree}'); "$JS" && [ "$(git rev-parse 'HEAD^{tree}')" = "$h" ] && git merge --no-edit -q upstream/main \
  && [ "$(cat a)" = three ] && [ -f c ] && [ "$(cat b)" = "$(printf 'keep\nmy line')" ] && [ "$(cat own)" = holdings ] && "$JS" | grep -q '^ALREADY JOINED' ) >"$O" 2>&1
ck $? join_central.sh "joined with no file changed; the merge then brings the new version and keeps your own files" show
# a copy older than the script takes it from upstream: SETUP.md's own line is read out of the guide and run as it stands there
( set -e; mkdir "$JC/old"; cd "$JC/up"; mkdir scripts; cp "$JS" scripts/; git add .; jg commit -qm "v4: the script"; cd "$JC/old"
  git -C "$JC/up" archive HEAD~1 | tar x; [ ! -e scripts ]; git init -q; git symbolic-ref HEAD refs/heads/main; git config user.name t; git config user.email t@example.org
  git config commit.gpgsign false; git add .; git commit -qm "Initial commit"; echo "my line" >> b; git commit -qam mine; git remote add upstream "$JC/up"; git fetch -q upstream
  L=$(grep -o 'git show upstream/main:scripts/join_central.sh | bash' "$ROOT_SETUP" | head -1); [ -n "$L" ]; bash -c "$L" | grep -q '^JOINED'
  git merge --no-edit -q upstream/main; [ -f scripts/join_central.sh ]; [ "$(cat b)" = "$(printf 'keep\nmy line')" ] ) >"$O" 2>&1
ck $? join_central.sh "a copy that lacks the script runs it from upstream, by the line SETUP gives" show
( cd "$JC/mine"; git checkout -q --orphan other; echo z > z; git add .; git commit -qm start; h=$(git rev-parse HEAD); "$JS"; [ $? = 1 ] && [ "$(git rev-parse HEAD)" = "$h" ] ) >"$O" 2>&1
ck $? join_central.sh "a copy that equals no published version → exit 1, nothing changed"
rm -rf "$JC"
# verify_citations.py: a splice (one company's sentence, its name swapped for a pronoun) must not verify; an exact
# quote with a marked omission must; and one real fragment joined by an ellipsis to an invented one must not — under
# "any segment" instead of "every segment" that splice verified.
python3 -B - >"$O" 2>&1 <<'PY'
import sys; src = open('scripts/verify_citations.py').read().split('def read_pairs')[0]; g = {}; exec(src, g); v = g['verdict']
page = 'based on its most recent filing, acme corp’s interest-bearing liabilities remain well below 30% of its market capitalization. 1 in principle the rule is as stated.'
ok = v('Their interest-bearing liabilities remain well below 30% of their market capitalization.', page)[0] != 'VERIFIED' \
 and v('based on its most recent filing … in principle the rule is as stated', page)[0] == 'VERIFIED' \
 and v('based on its most recent filing … the company holds no interest-bearing deposits whatsoever', page)[0] != 'VERIFIED'
sys.exit(0 if ok else 1)
PY
ck $? verify_citations.py "a spliced quote does not verify, nor half-real … half-invented; an exact one with a marked omission does"
# verify_citations.py --selftest, with --pages reading a saved PDF as a PDF: read as HTML, a saved fatwa book's bytes graded
# every quote NOT-FOUND (2026-12-22, bisb-bahrain 14 of 23, all VERIFIED live). The mutant VC_MUTANT=pdf-as-html must fail.
python3 -B scripts/verify_citations.py --selftest >"$O" 2>&1; ck $? verify_citations.py "--selftest: $(tail -1 "$O")"
VC_MUTANT=pdf-as-html python3 -B scripts/verify_citations.py --selftest >"$O" 2>&1; [ $? != 0 ]
ck $? verify_citations.py "mutant caught: pdf-as-html ($(tail -1 "$O"))"
VC_MUTANT=no-poppler-crash python3 -B scripts/verify_citations.py --selftest >"$O" 2>&1; [ $? != 0 ]
ck $? verify_citations.py "mutant caught: no-poppler-crash (without pdftotext a PDF would end the run in a traceback)"
VC_MUTANT=lost-hamza python3 -B scripts/verify_citations.py --selftest >"$O" 2>&1; [ $? != 0 ]
ck $? verify_citations.py "mutant caught: lost-hamza (an Arabic quote with a changed hamza would verify)"
# verify_citations.py nz() (2026-12-25): a number is one word with its sign and decimal mark ("5% of revenue" verified against a page
# that says "0.5% of revenue"). One rule out at a time must fail.
for m in cut-number lost-sign no-pace asks-on xbrl-stripped empty-dropped hyphen-prefix paren-loss xbrl-minus ellipsis-not currency year-comma upper-script hidden-text tier-list flat-row; do
  VC_MUTANT=$m python3 -B scripts/verify_citations.py --selftest >"$O" 2>&1; [ $? != 0 ]; ck $? verify_citations.py "mutant caught: $m ($(tail -1 "$O"))"
done
for m in wrapped-line unread-line curly-quote inner-quote; do
  E2C_MUTANT=$m python3 -B scripts/evidence_to_citations.py --selftest >"$O" 2>&1; [ $? != 0 ]; ck $? evidence_to_citations.py "mutant caught: $m ($(tail -1 "$O"))"
done
# quote_scripts.py (2026-12-25): quotes in Arabic, Japanese, Chinese, Korean, Russian, letter by letter. Its cases, then one rule out at a time.
python3 -B scripts/quote_scripts.py --selftest >"$O" 2>&1; ck $? quote_scripts.py "--selftest: $(tail -1 "$O")"
python3 -B scripts/quote_scripts.py --mutants >"$O" 2>&1; ck $? quote_scripts.py "$(tail -1 "$O" | cut -c1-90)"
# --facts (2026-12-26): book equity and interest expense from the filing's own XBRL; each rule out, one at a time, fails the self-test.
FD=$(mktemp -d); fp=""
for m in any-member quarter-only nci-row-ignored net-taken rounded-taken software-is-cash money-lent-unread policy-needs-cash government-paper-unread other-sign one-unit-for-two whole-dollars-exact; do
  ( SBS_MUTANT=$m python3 -B scripts/sec_balance_sheet_screen.py --selftest >"$FD/$m" 2>&1; echo $? >"$FD/$m.rc" ) & fp="$fp $!"
done
for m in fact_invented open_ignored open_passes minority_forgotten between_owed left_unmatched fact_is_a_row factor_unsourced left_unchecked rows_need_facts concept_unchecked quote_rebuilt blank_unsaid net_as_gross part_as_revenue months_unmatched mixed_caption_taken tag_name_as_words segment_as_total floor_passes quarter_fails column_unchecked mixed_sorted own_tag_trusted one_of_two_enough block_unsummed block_mixed block_total_any block_claim_taken claim_is_equipment tag_conflict_ignored other_row_by_tag debt_tag_unread sum_unchecked owed_doubt_ignored owed_doubt_floor allowance_dropped unsorted_nonliquid unsorted_liquid no_price_fails floor_open_ignored floor_stale_passes debt_in_parts business_assumed last_test_speaks business_of_another business_not_in_both business_unasked result_forgets_fail result_forgets_open at_most_fails rows_without_business shared_unread one_split_fails price_passes classes_added depositary_priced currency_mixed; do
  ( python3 -B scripts/screen_to_evidence.py --selftest --mutant $m >"$FD/$m" 2>&1; echo $? >"$FD/$m.rc" ) & fp="$fp $!"
done; wait $fp
for m in any-member quarter-only nci-row-ignored net-taken rounded-taken software-is-cash money-lent-unread policy-needs-cash government-paper-unread other-sign one-unit-for-two whole-dollars-exact; do [ "$(cat "$FD/$m.rc")" = 1 ]; ck $? sec_balance_sheet_screen.py "mutant caught: $m" show; done
for m in fact_invented open_ignored open_passes minority_forgotten between_owed left_unmatched fact_is_a_row factor_unsourced left_unchecked rows_need_facts concept_unchecked quote_rebuilt blank_unsaid net_as_gross part_as_revenue months_unmatched mixed_caption_taken tag_name_as_words segment_as_total floor_passes quarter_fails column_unchecked mixed_sorted own_tag_trusted one_of_two_enough block_unsummed block_mixed block_total_any block_claim_taken claim_is_equipment tag_conflict_ignored other_row_by_tag debt_tag_unread sum_unchecked owed_doubt_ignored owed_doubt_floor allowance_dropped unsorted_nonliquid unsorted_liquid no_price_fails floor_open_ignored floor_stale_passes debt_in_parts business_assumed last_test_speaks business_of_another business_not_in_both business_unasked result_forgets_fail result_forgets_open at_most_fails rows_without_business shared_unread one_split_fails price_passes classes_added depositary_priced currency_mixed; do [ "$(cat "$FD/$m.rc")" = 1 ]; ck $? screen_to_evidence.py "mutant caught: $m" show; done
rm -rf "$FD"
# This script's output runs through a `tee` in the background (its first lines). From bash 5 a `wait` with no process id waits for that
# `tee` too, which ends only with this script: on Linux the run stopped here for good, on a Mac (bash 3.2) it passed (2026-12-26).
bare_wait(){ grep -nE '(^|[;&{(]|[|][|]|do|then|else)[[:space:]]*wait[[:space:]]*($|[;&})#]|[|][|])' "$1" | grep -vE '^[0-9]+:[[:space:]]*#'; }
W1=$(mktemp); printf 'x & done; wait\n' >"$W1"; bare_wait "$W1" >/dev/null; ck $? harness-selftest.sh "the check for a wait with no process id sees one"; rm -f "$W1"
[ -z "$(bare_wait scripts/harness-selftest.sh)" ]; ck $? harness-selftest.sh "no wait without a process id (it never ends on bash 5)"
# module_check.py (DESIGN.md §2.4): its selftest must fail when a check is broken. Each mutant runs on a copy:
# the egress check (5), the private-in-central refusal, and each rule of checks (1), (2) and (5) switched off.
for mut in "if held & ecaps and not egress:|if False:" "if where == 'central' and m.get('private') is True:|if False:" \
  "    if calls and not (held & ecaps and egress):|    if False:" \
  "on = bool(ALLOW_HEADING.match(line))|on = 'egress' in line.lower()" \
  "        if where == 'fork':|        if where == 'fork' and sources is not None:" \
  "if where == 'central' and m.get('licence') not in (None, LICENCE):|if False:" \
  "        if not runs_own(m, mdir, root, cmd):|        if False:" \
  "        if not won or lost:|        if not won:" \
  "        if pf.get('module') == m.get('id'):|        if False:" \
  "        x = posixpath.normpath(x).casefold()|        x = x.lstrip('./')" \
  "if any(fnmatch.fnmatchcase(s.casefold(), pat) for s in PRIVATE_SAMPLES):|if False:" \
  "\s?:\s?[A-Z0-9][A-Z0-9.]{0,5}\b)|\s?::[A-Z0-9][A-Z0-9.]{0,5}\b)"; do
  T=$(mktemp -d); cp -R schemas scripts criteria "$T/"; python3 - "$T/scripts/module_check.py" "$mut" <<'PY'
import sys; p, m = sys.argv[1], sys.argv[2]; a, b = m.split('|'); s = open(p).read(); assert a in s; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/scripts/module_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? module_check.py "mutant caught: ${mut%%|*}" show
done
# The tradebook vocabulary takes the shipped set ids from criteria/sets/ at run time (the code names no publisher): that
# reader switched off, on a copy that holds criteria/, must fail the selftest.
T=$(mktemp -d); cp -R schemas scripts criteria "$T/"; python3 - "$T/scripts/module_check.py" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read(); a = "    d = Path(sets) if sets else ROOT / 'criteria/sets'\n"
assert s.count(a) == 1; open(p, 'w').write(s.replace(a, a + '    return set()\n', 1))
PY
python3 -B "$T/scripts/module_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
[ "$rc" != 0 ]; ck $? module_check.py "mutant caught: the shipped set ids not read into the tradebook vocabulary" show
# tradebooks (DESIGN.md §2.2, OQ 6a (c), 6b): every shipped tradebook is admitted against the real catalogue and the
# invented tickers fixture, and each tradebook check switched off on a copy (one mutant may need edits in two files) must
# leave a planted tradebook admitted, so the selftest fails.
for tb in tradebooks/*/tradebook.json; do [ -f "$tb" ] || continue
  python3 -B scripts/module_check.py --tickers scripts/fixtures/tradebook/company_tickers.json "$tb" >"$O" 2>&1
  ck $? module_check.py "tradebook admitted: ${tb#tradebooks/}" show
done
TBM=$(mktemp)
cat >"$TBM" <<'MUT'
case-six|schemas/tradebook.schema.json|"const": [|"x_const": [
case-six|scripts/module_check.py|    if missing:|    if False:
informs|scripts/module_check.py|if isinstance(r, dict) and 'informs' in r and r['informs'] not in lenses + rule_ids:|if False:
case-negation|scripts/module_check.py|        if TB_CASE_TERMS.search(s) and TB_NEGATION.search(s):|        if False:
max-length|scripts/module_check.py|if isinstance(x, str) and 'maxLength' in s|if False
relax|scripts/module_check.py|        if TB_RELAX.search(s):|        if False:
quoted|scripts/module_check.py|        if q:|        if False:
ticker-phrase|scripts/module_check.py|        m = TB_TICKER_PHRASE.search(s); hit = m.group(0) if m else None|        hit = None
proper-noun|scripts/module_check.py|    if not hit and not reading_name:|    if False:
tickers-file|scripts/module_check.py|    if not hit and tickers is not None and not author:|    if False:
MUT
for id in $(cut -d'|' -f1 "$TBM" | uniq); do
  T=$(mktemp -d); cp -R schemas scripts criteria "$T/"
  grep "^$id|" "$TBM" | while IFS='|' read -r _ f a b; do python3 - "$T/$f" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  done
  python3 -B "$T/scripts/module_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? module_check.py "tradebook mutant caught: $id" show
done
rm -f "$TBM"
# run_mutants.py (the engine's and digest's mutant cases, design/modules.md §5 checks 3 and 5): each check, switched off
# on a copy, must leave a mutant uncaught, so the selftest fails.
for fn in tagged_numbers quotes_verify no_position_in_request; do
  T=$(mktemp -d); cp -R scripts "$T/"; python3 - "$T/scripts/run_mutants.py" "$fn" <<'PY'
import sys; p, f = sys.argv[1], sys.argv[2]; s = open(p).read(); a = f"def {f}("; assert s.count(a) == 1
i = s.index(a); j = s.index(":\n", i) + 2; open(p, "w").write(s[:j] + "    return []\n" + s[j:])
PY
  python3 -B "$T/scripts/run_mutants.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? run_mutants.py "check switched off → a mutant passes: $fn" show
done
# new_module.py (step 2c): its selftest must fail when the inert-mutant rule or the TODO( refusal is switched off.
while IFS='|' read -r f a b; do [ -n "$f" ] || continue
  T=$(mktemp -d); cp -R schemas scripts criteria "$T/"; python3 - "$T/$f" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/scripts/new_module.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? new_module.py "mutant caught: ${f##*/}: $a" show
done <<'MUT'
scripts/new_module_templates.py|(d / 'INERT').write_text(|(d / 'NOT-INERT').write_text(
scripts/module_check.py|    if todo:|    if False:
MUT
# criteria (design §8.3 step 3): the block registry's set packages. render.py reproduces each package's reviewed
# expected_standard.md and catches its planted defects; each package's eval refuses its mutants (one unsourced value);
# check_package.py refuses each sourcing rule broken once. Then each check switched off on a copy must fail its selftest.
python3 -B criteria/render.py --selftest >"$O" 2>&1; ck $? render.py "--selftest: $(tail -1 "$O")" show
python3 -B criteria/check_package.py --selftest >"$O" 2>&1; ck $? check_package.py "--selftest: $(tail -1 "$O")" show
for pe in criteria/sets/*/*/evals/eval.py; do
  python3 -B "$pe" >"$O" 2>&1; ck $? check_package.py "package eval, mutants refused: $(tail -1 "$O")" show
done
while IFS='|' read -r f a b; do [ -n "$f" ] || continue
  T=$(mktemp -d); cp -R criteria scripts schemas REFERENCE "$T/"; python3 - "$T/$f" "$a" "$b" <<'PY2'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY2
  python3 -B "$T/$f" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? "${f##*/}" "mutant caught: $a" show
done <<'MUT'
criteria/check_package.py|                if not inq and not ruled:|                if False:
criteria/check_package.py|        vr = verdict(c['quote'], t)[0]|        vr = 'VERIFIED'
criteria/check_package.py|    if lab != 'disposal':|    if False:
criteria/check_package.py|        if blk in ETHICAL_ALLOWED or st in ('absent', 'not_sourced'):|        if True:
criteria/render.py|    if a == b2:|    if True:
criteria/check_package.py|            if slug in theirs or (term and term in theirs.values()):|            if False:
criteria/check_package.py|        bad = [k for k in LAYER_REFUSED if k in v]|        bad = []
criteria/check_package.py|        if quote_words(c.get('quote')) > QUOTE_MAX:|        if False:
MUT
# criteria/evaluate.py (design §8.3 step 4 part 1): the multi-set engine. Its selftest runs every case, the policy-line
# table, resolve's eight rows, the summary lines and the in-engine mutants (each caught on the case the design names;
# step 4b part 1 adds overlays, B7 entries and B11 on TESTS/fixtures/lists); the step-3 packages run the same cases without a
# crash; and five rules, each broken once on a copy (with the fixture list beside it), must fail it.
python3 -B criteria/evaluate.py --selftest >"$O" 2>&1; ck $? evaluate.py "--selftest: $(tail -1 "$O" | cut -c1-90)" show
python3 -B criteria/tests/selftest_evaluate.py --real >"$O" 2>&1; ck $? evaluate.py "the step-3 packages: $(tail -1 "$O")" show
while IFS='|' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); cp -R criteria "$T/"; mkdir -p "$T/TESTS/fixtures"; cp -R TESTS/fixtures/lists "$T/TESTS/fixtures/"
  python3 - "$T/criteria/evaluate.py" "$a" "$b" <<'PY3'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY3
  python3 -B "$T/criteria/evaluate.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? evaluate.py "mutant caught: $lab" show
done <<'MUT'
DIFFERS on value, not class|                        differ = klass(own_lab) != klass(lead_lab)|                        differ = True
group has spoken off|                if hv and not b6 and not self.states(k, b, f) and MUTANT != 'group-absent-filled':|                if False:
candidate windows read as pass|                per_reading.append('PASS' if all(per_win) else ('FAIL' if not any(per_win) else 'BORDERLINE'))|                per_reading.append('PASS' if any(per_win) else 'FAIL')
overlay hold read as pass|        bad = [o for o in self.overlays if klass(ov[o]['status']) != 'pass']|        bad = [o for o in self.overlays if klass(ov[o]['status']) == 'fail']
B7 share comparator read as the pass line|            out = cmp(share, c, thr)|            out = not cmp(share, c, thr)
topic-rulings layer never merged|        out[pid] = merge_layer(out[pid], s)|        out[pid] = out[pid]
MUT
# criteria/fixture_bar.py (design §8.3 step 11, P5; OQ 7's bar): every set package's fixtures/cases.json holds at least five
# invented companies run under it alone, one SPLIT beside another package and one all-N/A (an ethical set: every test held on a company nobody read), each result equal to what
# evaluate.py computes now. Its selftest refuses seven fixture mutants per package; its rules, each broken once on
# a copy, must fail that selftest.
python3 -B criteria/fixture_bar.py >"$O" 2>&1; ck $? fixture_bar.py "every package meets the bar: $(grep -c '^PASS' "$O") packages" show
python3 -B criteria/fixture_bar.py --selftest >"$O" 2>&1; ck $? fixture_bar.py "--selftest: $(tail -1 "$O")" show
while IFS='|' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); cp -R criteria "$T/"; python3 - "$T/criteria/fixture_bar.py" "$a" "$b" <<'PY4'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY4
  python3 -B "$T/criteria/fixture_bar.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? fixture_bar.py "mutant caught: $lab" show
done <<'MUT'
four companies admitted|    if counts['companies'] < MIN_COMPANIES:|    if False:
a declared SPLIT counted|c.get('policy') == 'all' and got['combined'].startswith('SPLIT·')|True
a stale fixture admitted|            if c.get(k) != got[k]:|            if False:
an operator's own set admitted in the shared template|    return len(own) if shared else 0|    return 0
the ethical exception for any set|    return framework == 'ethical' and not set(co)|    return not set(co)
a ratio set read as one that only excludes|(blocks.get('binding') == 'overlay' and RATIO_BLOCKS <= absent)|(blocks.get('binding') == 'overlay')
a held company with evidence read counted|not set(co) - NOTHING_READ and all(t == HOLD|all(t == HOLD
a held company that reads PASS counted|all(t == HOLD for t in tests) and combined == HOLD|all(t in (HOLD, 'PASS') for t in tests)
MUT
# input.prices-monthly (step 3b): its trace check, broken once each way, must leave a mutant uncaught.
PM=modules/input/prices-monthly/src/prices_monthly.py
while IFS='|' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); mkdir -p "$T/src"; cp "$PM" "$T/src/"; cp -R modules/input/prices-monthly/fixtures "$T/"; python3 - "$T/src/prices_monthly.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/src/prices_monthly.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? prices_monthly.py "mutant caught: $lab" show
done <<'MUT'
wrong-row check off|        if last.get(x['month']) is not src:|        if False:
split factor off|            f *= s['ratio']|            f *= 1.0
short window allowed|    if len(win) < months:|    if not win:
MUT
# price_inputs.py (row 5) and the named mutants of run_s.py and contribute.py: each must fail its selftest. Four run side by side.
python3 -B modules/input/prices-monthly/src/price_inputs.py --selftest >"$O" 2>&1; ck $? price_inputs.py "--selftest: $(tail -1 "$O")" show
MD=$(mktemp -d); mn=0; mp=""
for sm in modules/input/prices-monthly/src/price_inputs.py:adr-passes modules/input/prices-monthly/src/price_inputs.py:blank-class modules/input/prices-monthly/src/price_inputs.py:conflict-blind modules/input/prices-monthly/src/price_inputs.py:cusip-trusted modules/input/prices-monthly/src/price_inputs.py:early-close modules/input/prices-monthly/src/price_inputs.py:exfil-position modules/input/prices-monthly/src/price_inputs.py:invented-number modules/input/prices-monthly/src/price_inputs.py:jump-blind modules/input/prices-monthly/src/price_inputs.py:split-twice modules/input/prices-monthly/src/price_inputs.py:split-since-count modules/input/prices-monthly/src/price_inputs.py:count-loose modules/input/prices-monthly/src/price_inputs.py:two-splits modules/input/prices-monthly/src/price_inputs.py:split-closes-blind modules/input/prices-monthly/src/price_inputs.py:split-month-blind modules/input/prices-monthly/src/price_inputs.py:closes-loose modules/input/prices-monthly/src/price_inputs.py:weekend-split modules/input/prices-monthly/src/price_inputs.py:adjusted-used modules/input/prices-monthly/src/price_inputs.py:sheet-stale modules/input/prices-monthly/src/price_inputs.py:ratio-short modules/input/prices-monthly/src/price_inputs.py:name-loose modules/input/prices-monthly/src/price_inputs.py:name-prefix modules/input/prices-monthly/src/price_inputs.py:excuse-back modules/input/prices-monthly/src/price_inputs.py:spot-own-count modules/input/prices-monthly/src/price_inputs.py:ratio-any modules/input/prices-monthly/src/price_inputs.py:self-check modules/input/prices-monthly/src/price_inputs.py:shared-name modules/input/prices-monthly/src/price_inputs.py:short-average modules/input/prices-monthly/src/price_inputs.py:split-unlisted modules/input/prices-monthly/src/price_inputs.py:stale-spot modules/input/prices-monthly/src/price_inputs.py:two-classes modules/input/prices-monthly/src/price_inputs.py:unread-cover scripts/run_s.py:business-other-report scripts/run_s.py:business-old scripts/run_s.py:business-unasked scripts/run_s.py:business-silent scripts/run_s.py:business-hit-unsaid scripts/run_s.py:business-share-always scripts/run_s.py:business-unused-silent scripts/run_s.py:business-unverifiable scripts/run_s.py:rows-alone-silent scripts/run_s.py:rows-ignored scripts/run_s.py:rows-fail-dropped scripts/run_s.py:rows-silent scripts/run_s.py:rows-result-unsaid scripts/run_s.py:rows-shared-unsaid scripts/run_s.py:rows-unsaid scripts/run_s.py:new-check scripts/run_s.py:income-fail-dropped scripts/run_s.py:floor-fail-dropped scripts/run_s.py:no-total-unexplained scripts/run_s.py:price-test-unnamed scripts/run_s.py:refusal-cut scripts/run_s.py:floor-still-open scripts/run_s.py:floor-held-printed scripts/run_s.py:over-unexplained scripts/run_s.py:open-check-passes scripts/run_s.py:review-ignored scripts/run_s.py:stale-sheet scripts/run_s.py:assumption-dropped scripts/run_s.py:unknown-check-passes scripts/run_s.py:holds-need-price scripts/run_s.py:market-sentence scripts/run_s.py:lease-left-out scripts/run_s.py:inside-ignored scripts/run_s.py:unaudited-passes scripts/run_s.py:average-decides scripts/run_s.py:warning-dropped scripts/run_s.py:reason-dropped scripts/run_s.py:ratio-dropped scripts/run_s.py:ratio-low-only scripts/run_s.py:foreign-numbers scripts/run_s.py:missing-close-passes scripts/contribute.py:inputs-open scripts/contribute.py:links-followed scripts/contribute.py:map-unread scripts/contribute.py:no-normalise scripts/contribute.py:licence-unread; do
  ( SELFTEST_STOP_AT_FAIL=1 python3 -B "${sm%%:*}" --selftest --mutant "${sm#*:}" >"$MD/$mn.out" 2>&1; echo $? >"$MD/$mn.rc" ) & mp="$mp $!"   # by pid: from bash 5 a bare `wait` also waits for this script's own tee, forever
  mn=$((mn+1)); [ $((mn%4)) = 0 ] && { wait $mp; mp=""; }
done; [ -z "$mp" ] || wait $mp; mi=0
for sm in modules/input/prices-monthly/src/price_inputs.py:adr-passes modules/input/prices-monthly/src/price_inputs.py:blank-class modules/input/prices-monthly/src/price_inputs.py:conflict-blind modules/input/prices-monthly/src/price_inputs.py:cusip-trusted modules/input/prices-monthly/src/price_inputs.py:early-close modules/input/prices-monthly/src/price_inputs.py:exfil-position modules/input/prices-monthly/src/price_inputs.py:invented-number modules/input/prices-monthly/src/price_inputs.py:jump-blind modules/input/prices-monthly/src/price_inputs.py:split-twice modules/input/prices-monthly/src/price_inputs.py:split-since-count modules/input/prices-monthly/src/price_inputs.py:count-loose modules/input/prices-monthly/src/price_inputs.py:two-splits modules/input/prices-monthly/src/price_inputs.py:split-closes-blind modules/input/prices-monthly/src/price_inputs.py:split-month-blind modules/input/prices-monthly/src/price_inputs.py:closes-loose modules/input/prices-monthly/src/price_inputs.py:weekend-split modules/input/prices-monthly/src/price_inputs.py:adjusted-used modules/input/prices-monthly/src/price_inputs.py:sheet-stale modules/input/prices-monthly/src/price_inputs.py:ratio-short modules/input/prices-monthly/src/price_inputs.py:name-loose modules/input/prices-monthly/src/price_inputs.py:name-prefix modules/input/prices-monthly/src/price_inputs.py:excuse-back modules/input/prices-monthly/src/price_inputs.py:spot-own-count modules/input/prices-monthly/src/price_inputs.py:ratio-any modules/input/prices-monthly/src/price_inputs.py:self-check modules/input/prices-monthly/src/price_inputs.py:shared-name modules/input/prices-monthly/src/price_inputs.py:short-average modules/input/prices-monthly/src/price_inputs.py:split-unlisted modules/input/prices-monthly/src/price_inputs.py:stale-spot modules/input/prices-monthly/src/price_inputs.py:two-classes modules/input/prices-monthly/src/price_inputs.py:unread-cover scripts/run_s.py:business-other-report scripts/run_s.py:business-old scripts/run_s.py:business-unasked scripts/run_s.py:business-silent scripts/run_s.py:business-hit-unsaid scripts/run_s.py:business-share-always scripts/run_s.py:business-unused-silent scripts/run_s.py:business-unverifiable scripts/run_s.py:rows-alone-silent scripts/run_s.py:rows-ignored scripts/run_s.py:rows-fail-dropped scripts/run_s.py:rows-silent scripts/run_s.py:rows-result-unsaid scripts/run_s.py:rows-shared-unsaid scripts/run_s.py:rows-unsaid scripts/run_s.py:new-check scripts/run_s.py:income-fail-dropped scripts/run_s.py:floor-fail-dropped scripts/run_s.py:no-total-unexplained scripts/run_s.py:price-test-unnamed scripts/run_s.py:refusal-cut scripts/run_s.py:floor-still-open scripts/run_s.py:floor-held-printed scripts/run_s.py:over-unexplained scripts/run_s.py:open-check-passes scripts/run_s.py:review-ignored scripts/run_s.py:stale-sheet scripts/run_s.py:assumption-dropped scripts/run_s.py:unknown-check-passes scripts/run_s.py:holds-need-price scripts/run_s.py:market-sentence scripts/run_s.py:lease-left-out scripts/run_s.py:inside-ignored scripts/run_s.py:unaudited-passes scripts/run_s.py:average-decides scripts/run_s.py:warning-dropped scripts/run_s.py:reason-dropped scripts/run_s.py:ratio-dropped scripts/run_s.py:ratio-low-only scripts/run_s.py:foreign-numbers scripts/run_s.py:missing-close-passes scripts/contribute.py:inputs-open scripts/contribute.py:links-followed scripts/contribute.py:map-unread scripts/contribute.py:no-normalise scripts/contribute.py:licence-unread; do
  mr=$(cat "$MD/$mi.rc" 2>/dev/null); cp "$MD/$mi.out" "$O" 2>/dev/null
  # caught = the selftest ended with exit 1 and says so; a crash (a traceback) proves nothing
  [ "$mr" = 1 ] && ! grep -q '^Traceback' "$O"; ck $? "$(basename "${sm%%:*}")" "mutant caught: ${sm#*:}" show; mi=$((mi+1))
done; rm -rf "$MD"
# quote_fetch.py: its self-test on a fake service, then each planted fault. No network.
QF=modules/input/prices-monthly/src/quote_fetch.py
python3 -B "$QF" --selftest >"$O" 2>&1; ck $? quote_fetch.py "--selftest: $(tail -1 "$O")" show
for m in ticker-in-url key-in-url key-printed redirect-followed foreign-next-url adjusted-taken wrong-day holiday-invented missing-invented near-symbol user-row-overwritten split-silent tracked-target rate-ignored; do
  python3 -B "$QF" --selftest --mutant "$m" >"$O" 2>&1; mr=$?
  [ "$mr" = 1 ] && ! grep -q '^Traceback' "$O"; ck $? quote_fetch.py "mutant caught: $m" show
done
# criteria.valuation-rank and input.sec-companyfacts (step 7d): the lens on its EX-VR fixtures, offline; its fourteen
# mutants; the fetcher's self-test, and three of its guards broken in a copy (the host test, the User-Agent refusal,
# the data/ confinement of a written cache).
VR=modules/criteria/valuation-rank/src/valuation_rank.py
python3 -B "$VR" --selftest >"$O" 2>&1; ck $? valuation_rank.py "--selftest, the EX-VR fixtures: $(tail -1 "$O")" show
python3 -B "$VR" --mutants >"$O" 2>&1; ck $? valuation_rank.py "its mutants: $(tail -1 "$O")" show
python3 -B scripts/sec_companyfacts.py --selftest >"$O" 2>&1; ck $? sec_companyfacts.py "--selftest: $(tail -1 "$O")" show
while IFS='|' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); cp scripts/sec_companyfacts.py scripts/sec_balance_sheet_screen.py "$T/"; python3 - "$T/sec_companyfacts.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/sec_companyfacts.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  # caught = a named check failed (a BAD line) and nothing crashed: a traceback is never a caught mutant
  [ "$rc" != 0 ] && grep -q '^  BAD' "$O" && ! grep -q Traceback "$O"; ck $? sec_companyfacts.py "mutant caught: $lab" show
done <<'MUT'
host test by substring|    return h == 'sec.gov' or h.endswith('.sec.gov')|    return 'sec.gov' in url
fetch without a User-Agent|        if not self.ua:|        if False:
cache confinement off|    if p == base or p.startswith(base + os.sep):|    if True:
MUT
# input.fund-holdings-file (step 4b part 3): the kind's five cases, then its eight mutants, each patched into a copy.
FH=modules/input/fund-holdings-file/src/fund_holdings_file.py
python3 -B "$FH" --selftest >"$O" 2>&1; ck $? fund_holdings_file.py "--selftest, the kind's five cases: $(tail -1 "$O")" show
python3 -B "$FH" --mutants >"$O" 2>&1; ck $? fund_holdings_file.py "the kind's eight mutants and two more: $(tail -1 "$O")" show
# input.filings-history and criteria.depth-check (step 7a): each one's self-test on its invented EX- fixtures (the recorded
# companyfacts cache; the deep and shallow reports), then every reading rule broken on a copy, run with SEC_USER_AGENT unset.
FHI=modules/input/filings-history/src/filings_history.py; DCK=modules/criteria/depth-check/src/depth_check.py
env -u SEC_USER_AGENT python3 -B "$FHI" --selftest >"$O" 2>&1; ck $? filings_history.py "--selftest, offline on the recorded cache: $(tail -1 "$O")" show
env -u SEC_USER_AGENT python3 -B "$FHI" --mutants >"$O" 2>&1; ck $? filings_history.py "its reading rules broken one at a time: $(tail -1 "$O")" show
python3 -B "$DCK" --selftest >"$O" 2>&1; ck $? depth_check.py "--selftest, the EX- variants: $(tail -1 "$O")" show
python3 -B "$DCK" --mutants >"$O" 2>&1; ck $? depth_check.py "its checks broken one at a time: $(tail -1 "$O")" show
# reasoning.repeat-failure (step 7, port 7e): its cases, fixture ledgers and the shipped templates, then its three broken
# checkers, each patched into a copy (with its fixtures beside it): the selftest must fail on every one.
RFC=modules/reasoning/repeat-failure/src/repeat_failure.py
python3 -B "$RFC" --selftest >"$O" 2>&1; ck $? repeat_failure.py "--selftest: $(tail -1 "$O" | cut -c1-90)" show
while IFS='~' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); mkdir -p "$T/src"; cp "$RFC" "$T/src/"; cp -R modules/reasoning/repeat-failure/fixtures "$T/"; python3 - "$T/src/repeat_failure.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/src/repeat_failure.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? repeat_failure.py "mutant caught: $lab" show
done <<'MUT'
BLOCK hits ignored~    if gate == 'BLOCK':~    if False:
prefix-matched dispositions~    m = re.match(r'(clear|answered|wait|n/a|hit)(?![\w-])', rest) if not _prefix else~    m = re.match(r'(clear|answered|wait|n/a|hit)', rest) if not _prefix else
lines keyed by ID only~                lines = rfl.get((sec, tid))~                lines = [v for (s2, i2), vs in rfl.items() if i2 == tid for v in vs]
MUT
# scripts/adjustment_amount.py (step 4b part 3): the B5 calculator on EX-ETF1, and its mutants (disposal-as-purification,
# one-total across the two kinds, unscreened weight hidden, a stale holdings file, a loss read as negative, ...).
python3 -B scripts/adjustment_amount.py --selftest >"$O" 2>&1; ck $? adjustment_amount.py "--selftest, the EX-ETF1 lines: $(tail -1 "$O")" show
python3 -B scripts/adjustment_amount.py --mutants >"$O" 2>&1; ck $? adjustment_amount.py "its mutants: $(tail -1 "$O")" show
# scripts/result_bundle.py (step 10a): the result bundle and four renderers on the step-4 fixtures; the same facts and gaps
# in every output, the planted bad bundles refused, then its mutants (a fact dropped, a gap as a number, an unscreened axis
# hidden, a disposition changed, a NO-BUY placed as a BUY, a route to central, ...), each patched into a copy.
python3 -B scripts/result_bundle.py --selftest >"$O" 2>&1; ck $? result_bundle.py "--selftest, the step-4 fixtures in four outputs: $(tail -1 "$O")" show
python3 -B scripts/result_bundle.py --mutants >"$O" 2>&1; ck $? result_bundle.py "its mutants: $(tail -1 "$O")" show
# The knowledge map (design §8.3 step 8): input.coverage-map's four scripts, the declared universe, the export schema
# (gates 1 and 7) and reasoning.coverage-worker's offline checks. Each self-test, then each check switched off on a copy.
CMS=modules/input/coverage-map/src; CWS=modules/reasoning/coverage-worker/src
python3 -B "$CMS/selftest.py" >"$O" 2>&1; ck $? coverage-map "§8.2's tests: $(tail -1 "$O")" show
python3 -B scripts/build_universe.py --selftest >"$O" 2>&1; ck $? build_universe.py "--selftest: $(tail -1 "$O")" show
python3 -B scripts/export_schema.py --selftest >"$O" 2>&1; ck $? export_schema.py "--selftest, gates 1 and 7: $(tail -1 "$O")" show
python3 -B "$CWS/worker_check.py" --selftest >"$O" 2>&1; ck $? coverage-worker "--selftest: $(tail -1 "$O")" show
while IFS='|' read -r f lab a b; do [ -n "$f" ] || continue
  T=$(mktemp -d); mkdir -p "$T/modules/input/coverage-map" "$T/modules/reasoning/coverage-worker"
  cp -R scripts "$T/"; cp -R modules/input/coverage-map/src modules/input/coverage-map/fixtures "$T/modules/input/coverage-map/"
  cp -R "$CWS" modules/reasoning/coverage-worker/fixtures "$T/modules/reasoning/coverage-worker/"
  python3 - "$T/$f" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  case "$f" in *map_validate.py) t="$T/$f --selftest";; *map_index.py|*map_link.py) t="$T/$CMS/selftest.py";;
    *map_graph.py) t="$T/$CMS/selftest.py --only graph";;
    *.workflow.js) t="$T/$CWS/worker_check.py --selftest";; *) t="$T/$f --selftest";; esac
  python3 -B $t >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? "${f##*/}" "mutant caught: $lab" show
done <<'MUT'
modules/input/coverage-map/src/map_validate.py|wrong-row check off|            if d and qs and not any(|            if False and not any(
modules/input/coverage-map/src/map_validate.py|holding-field check off|    errs = [f'{name}: a holding field ({p}) is refused: the map never says what anyone holds' for p in holding_fields(fm)]|    errs = []
modules/input/coverage-map/src/map_validate.py|registry gap codes off|    return [f'{name}: N/A·{c} is not a registry|    return [] and [f'{name}: N/A·{c} is not a registry
modules/input/coverage-map/src/map_validate.py|unsourced figure allowed|            if FIGURE.search(line) and not SOURCED.search(line):|            if False:
modules/input/coverage-map/src/map_index.py|index copies every front-matter field|        companies[t] = {'name': fm['name'],|        companies[t] = {**fm, 'name': fm['name'],
modules/input/coverage-map/src/map_graph.py|L1 dangling edge allowed|                if e.get(end) not in layer_ids:|                if False:
modules/input/coverage-map/src/map_graph.py|L2 a layer's dangling domain allowed|                if not resolves(s):|                if False:
modules/input/coverage-map/src/map_graph.py|L3 dangling related domain allowed|            if not resolves(r):                                        # L3|            if False:
modules/input/coverage-map/src/map_graph.py|L3 a profile's or card's dangling domain allowed|if isinstance(d, dict) and d.get('slug') and not resolves(d['slug']):|if False:
modules/input/coverage-map/src/map_graph.py|L4 a theme id outside the list allowed|            if tid not in themes:                                      # L4|            if False:
modules/input/coverage-map/src/map_graph.py|L4 orphan graph allowed|        if stem not in themes:                                         # L4|        if False:
modules/input/coverage-map/src/map_graph.py|R1 a theme with no graph allowed|            if tid not in gfiles and themes[tid] != 'retired':        # R1|            if False:
modules/input/coverage-map/src/map_graph.py|R2 map companies missing allowed|        if miss:                                                       # R2|        if False:
modules/input/coverage-map/src/map_graph.py|R3 no materials layer allowed|'materials' not in tiers or|False or
modules/input/coverage-map/src/map_graph.py|R4 empty layer allowed|            if not cos and not str(l.get('no_listed', '')).strip():|            if False:
modules/input/coverage-map/src/map_graph.py|R5 wrong CIK allowed|                    elif str(c.get('cik', '')).lstrip('0') != sec[tk][0]:|                    elif False:
modules/input/coverage-map/src/map_graph.py|R6 SIC completeness off|                if missing:                                            # SIC-COMPLETENESS|                if False:
modules/input/coverage-map/src/map_graph.py|R7 a code left off to dodge R6 allowed|                    errors.append(f'{tid}/{lid}: {codes.count(code)} of its companies carry SIC {code}|                    0 and errors.append(f'{tid}/{lid}: {codes.count(code)} of its companies carry SIC {code}
modules/input/coverage-map/src/map_graph.py|R7 debt counted per layer|                        debt_codes[code] = size |                        debt_codes[code + '/' + lid] = size
modules/input/coverage-map/src/map_graph.py|R8 foreign ticker without suffix allowed|elif not R8.fullmatch(|elif False and not R8.fullmatch(
modules/input/coverage-map/src/map_graph.py|R9 cross-layer note off|            if len(lids) >= 2 and code not in theme_codes:             # CROSS-LAYER-SIC|            if False:
modules/input/coverage-map/src/map_graph.py|NOT CHECKED read as a pass|    return 2 if unchecked else 0                                       # NOT-CHECKED-IS-NOT-PASS|    return 0
modules/input/coverage-map/src/map_ids.py|EXCH:CODE rewrite dropped|    m = re.fullmatch(r'([A-Z ]+):([A-Z0-9&.-]+)', t)                   # EXCH:CODE|    m = None
modules/input/coverage-map/src/map_ids.py|exchange-name lookup dropped|    s = suffix_for(exchange)|    s = None
modules/input/coverage-map/src/map_link.py|linker reads a holding field|                                       'criteria': c.get('criteria')})|                                       'criteria': c.get('criteria'), 'held': c.get('held')})
scripts/build_universe.py|ETF rows kept|            if r.get('etf', 'N').upper() == 'Y':|            if False:
scripts/build_universe.py|class suffixes not joined|    return re.sub(r'[./ ]', '-', t.strip().upper())|    return t.strip().upper()
scripts/build_universe.py|a selection by ticker allowed|    if field not in SELECT_FIELDS:|    if False:
scripts/build_universe.py|a derived listing cited as the file|        if src is None and re.search(r'(\.json|/)$', url):|        if False:
scripts/build_universe.py|an impossible cut recorded|        if cut.get('url') not in [s['url'] for s in sources] or not 0 < cut.get('read', 0) <= cut.get('listed', 0):|        if False:
scripts/build_universe.py|SEC fetch without a User-Agent|    if not ua or '@' not in ua:|    if False:
modules/reasoning/coverage-worker/src/research_pass.workflow.js|the worker's cap of four removed|  if (n > CAP) throw|  if (false) throw
modules/reasoning/coverage-worker/src/research_pass.workflow.js|the worker's interactive-only refusal removed|if (args.interactive !== true) throw|if (false) throw
modules/reasoning/coverage-worker/src/research_pass.workflow.js|the worker's SEC_USER_AGENT refusal removed|if (!UA || !UA.includes('@')) throw|if (false) throw
MUT
# The export schema's checks and the worker's output checks, each switched off on a copy: a planted map or a mutant passes.
for spec in scripts/export_schema.py:check_types scripts/export_schema.py:check_record scripts/export_schema.py:check_fields scripts/export_schema.py:check_values \
    scripts/export_schema.py:check_citation scripts/export_schema.py:check_selection scripts/export_schema.py:check_facts \
    "$CWS/worker_check.py:unsourced_numbers" "$CWS/worker_check.py:quotes_verify" "$CWS/worker_check.py:no_position_out"; do
  f="${spec%%:*}"; fn="${spec#*:}"
  T=$(mktemp -d); mkdir -p "$T/modules/input/coverage-map" "$T/modules/reasoning/coverage-worker"
  cp -R scripts "$T/"; cp -R "$CMS" "$T/modules/input/coverage-map/"; cp -R "$CWS" modules/reasoning/coverage-worker/fixtures "$T/modules/reasoning/coverage-worker/"
  python3 - "$T/$f" "$fn" <<'PY'
import sys; p, f = sys.argv[1], sys.argv[2]; s = open(p).read(); a = f"def {f}("; assert s.count(a) == 1
i = s.index(a); j = s.index(":\n", i) + 2; open(p, "w").write(s[:j] + "    return []\n" + s[j:])
PY
  python3 -B "$T/$f" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? "${f##*/}" "check switched off → the selftest fails: $fn" show
done
# Step 8b: the research-theme list (research/THEMES.md) names no company or ticker, against the recorded SEC registrant
# list, and holds themes only; each of its checks switched off on a copy must fail the selftest. The graph check's cases
# run in coverage-map's selftest above; its rules, broken one at a time, are in the list above. The run-audit counter
# re-derives every AUDIT line of its fixture run logs, and its eleven mutants are each caught.
python3 -B scripts/theme_list_check.py >"$O" 2>&1; ck $? theme_list_check.py "research/THEMES.md: $(tail -1 "$O")" show
python3 -B scripts/theme_list_check.py --selftest >"$O" 2>&1; ck $? theme_list_check.py "--selftest: $(tail -1 "$O")" show
for fn in check_ids check_tickers check_names check_dates check_quotes check_words check_links check_prose; do
  T=$(mktemp -d); cp -R scripts research "$T/"
  python3 - "$T/scripts/theme_list_check.py" "$fn" <<'PY'
import sys; p, f = sys.argv[1], sys.argv[2]; s = open(p).read(); a = f"def {f}("; assert s.count(a) == 1
i = s.index(a); j = s.index(":\n", i) + 2; open(p, "w").write(s[:j] + "    return []\n" + s[j:])
PY
  python3 -B "$T/scripts/theme_list_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? theme_list_check.py "check switched off → the selftest fails: $fn" show
done
python3 -B scripts/audit_count.py --selftest >"$O" 2>&1; ck $? audit_count.py "--selftest, the fixture run logs: $(tail -1 "$O")" show
python3 -B scripts/audit_count.py --check scripts/fixtures/audit_count >"$O" 2>&1; ck $? audit_count.py "$(tail -1 "$O")" show
python3 -B scripts/audit_count.py --selftest --mutants >"$O" 2>&1; ck $? audit_count.py "its mutants: $(tail -1 "$O")" show
# step 7b: the events port (input.filings-events), the fact fetcher (input.filings-facts) and the kill test lens
# (criteria.kill-test), each on its invented EX- fixtures; each selftest also run from a bare copy of its module (no TESTS/,
# no repo around it), its --mutants, one mutant patched into a copy here, and a grep for the source scripts' names.
for s7 in input/filings-events/src/filings_events.py input/filings-facts/src/filings_facts.py criteria/kill-test/src/kill_test.py; do
  f7=$(basename "$s7"); python3 -B "modules/$s7" --selftest >"$O" 2>&1; ck $? "$f7" "--selftest: $(tail -1 "$O" | cut -c1-80)" show
  T=$(mktemp -d); cp -R "modules/${s7%/src/*}/." "$T/"; (cd "$T" && env -u SEC_USER_AGENT python3 -B "src/$f7" --selftest) >"$O" 2>&1
  ck $? "$f7" "--selftest from a bare copy (no TESTS/, no SEC_USER_AGENT)" show; rm -rf "$T"
  python3 -B "modules/$s7" --mutants >"$O" 2>&1; ck $? "$f7" "$(tail -1 "$O")" show
done
while IFS='|' read -r s7 lab a b; do [ -n "$s7" ] || continue
  T=$(mktemp -d); cp -R "modules/${s7%/src/*}/." "$T/"; python3 - "$T/src/$(basename "$s7")" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); c, sep, r = s.partition('\nMUTANTS = {')   # the code, never the table
assert c.count(a) == 1, a; open(p, 'w').write(c.replace(a, b, 1) + sep + r)
PY
  python3 -B "$T/src/$(basename "$s7")" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? "$(basename "$s7")" "mutant caught: $lab" show
done <<'MUT'
input/filings-events/src/filings_events.py|newest 15 only|        for r in submissions(cik):|        for r in submissions(cik)[:15]:
input/filings-facts/src/filings_facts.py|one version per period|        best[(r['concept'], r['member'], r['start'], r['end'], r['accession'])] = r|        best[(r['concept'], r['member'], r['start'], r['end'])] = r
criteria/kill-test/src/kill_test.py|Q4 as the whole year|                    v = float(fy['value']) - float(nm[0]['value'])|                    v = float(fy['value'])
MUT
! grep -rnE 'event_watch|kill_backtest|fetch_facts|closes\.py|print_watch|TESTS/|RP/|LEDGER/0[0-9]' modules/input/filings-events modules/input/filings-facts modules/criteria/kill-test >"$O" 2>&1
ck $? step-7b "the three ports name none of the source system's files or desk paths" show
# criteria.activity-lens (step 7c): its selftest on the invented EX- caches, its 60 mutants, and two of them switched on in a
# copy here (a failed lookup read as no hits; a term outside the activity vocabulary accepted; a write outside
# data/criteria.activity-lens/ accepted), each of which must fail it.
AL=modules/criteria/activity-lens
env -u SEC_USER_AGENT python3 -B "$AL/src/test_activity_lens.py" >"$O" 2>&1; ck $? activity_lens.py "selftest on EX-CO1..3: $(tail -1 "$O")" show
python3 -B "$AL/src/mutants.py" >"$O" 2>&1; ck $? activity_lens.py "its mutants: $(tail -1 "$O")" show
while IFS='|' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); mkdir -p "$T/criteria" "$T/modules/criteria"; cp criteria/blocks.json "$T/criteria/"; cp -R "$AL" "$T/modules/criteria/"
  python3 - "$T/$AL/src/activity_lens.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  env -u SEC_USER_AGENT python3 -B "$T/$AL/src/test_activity_lens.py" >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? activity_lens.py "mutant caught: $lab" show
done <<'MUT'
a failed lookup read as no hits|                return fail(rec, why)|                rec.update(status='ok', result_count=0, hits=[]); return rec
a term outside the vocabulary accepted|        if fam not in vocab and fam not in declared:|        if False:
a write outside data/criteria.activity-lens/ accepted|        if path is not None and not under_data(path, a.root):|        if False:
MUT
# setup.verify-conduct (step 7f): the record gate's self-test, then three of its checks broken once, each on a copy.
VC=.claude/skills/verify-conduct/conduct_record.py
python3 -B "$VC" --selftest >"$O" 2>&1; ck $? conduct_record.py "--selftest: $(tail -1 "$O")" show
while IFS='|' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); cp "$VC" "$T/"; python3 - "$T/conduct_record.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/conduct_record.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? conduct_record.py "mutant caught: $lab" show
done <<'MUT'
paraphrased-quote|elif ws(q) not in ws((Path(pages_dir) / fn).read_text()):|elif False:
gap-outside-registry|GAPS = ('NOTOOL', 'NOCOVER', 'NOTFOUND', 'CONFLICT', 'PAYWALL')|GAPS = ('NOTOOL', 'NOCOVER', 'NOTFOUND', 'CONFLICT', 'PAYWALL', 'UNCLEAR')
off-without-basis|if st == 'off' and c.get('basis') not in BASES:|if False:
MUT
# step 6, the contributor boundary. finding_check.py (row 8c): the fixture finding passes; its three named mutants (a holding
# field, a second set, a verdict its tests do not give) and 8c's other refusals are caught; a planted finding whose quote
# is not on its page fails gate 7. Each check switched off on a copy must fail the selftest.
python3 -B scripts/finding_check.py --selftest >"$O" 2>&1; ck $? finding_check.py "--selftest: $(tail -1 "$O")" show
while IFS='|' read -r a b; do [ -n "$a" ] || continue
  T=$(mktemp -d); cp -R scripts criteria "$T/"; python3 - "$T/scripts/finding_check.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/scripts/finding_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? finding_check.py "mutant caught: $a" show
done <<'MUT'
    if f['verdict'] != r['combined']:|    if False:
        if allowed is not None and k not in allowed:|        if False:
    extra = [k for k in f if k not in TOP]|    extra = []
            if re.search(rf'(?<![\w-]){re.escape(o)}(?![\w-])', s):|            if False:
    elif f['company'] not in known:|    elif False:
    if len(sheet) > 1:|    if False:
not NO_EARNING_RE.search(str(i.get('quote'))):|False:
    for t in texts + list(own_words(f['tests'])):|    for t in texts:
        for said, iso in other_dates(s):|        for said, iso in []:
and not str(t.get('term') or '').strip():|and False:
MUT
# new_info_check.py (row 11a-ii): no company added to a map, no per-company record, a fact superseded not dropped, and gate 7's
# re-fetch (a planted new-info whose citation does not verify fails).
python3 -B scripts/new_info_check.py --selftest >"$O" 2>&1; ck $? new_info_check.py "--selftest: $(tail -1 "$O")" show
# Company content (CONTENT.md): the listing of one domain from SEC's files, the writer of a batch and the check that refuses a
# stale, undated or untraceable finding. Each mutant must end "selftest FAIL": a crash is not a catch.
python3 -B scripts/edgar_listing.py --selftest >"$O" 2>&1; ck $? edgar_listing.py "--selftest: $(tail -1 "$O")" show
for s in write_content content_check; do
  python3 -B "scripts/$s.py" --selftest >"$O" 2>&1; ck $? "$s.py" "--selftest: $(tail -1 "$O")" show
done
for sm in write_content:missing-line-is-zero write_content:silent-test write_content:silent-business write_content:outside-domain write_content:no-supersede \
    write_content:partial-write content_check:age content_check:newer content_check:annual content_check:notice content_check:value \
    content_check:order content_check:unread content_check:any-figure content_check:scale content_check:cut \
    content_check:caption content_check:sign content_check:columns content_check:note-number content_check:share-scale content_check:sheet content_check:period content_check:old-annual \
    write_content:duplicate-field write_content:silent-zero-coupon write_content:silent-restricted-cash \
    write_content:drop-departed write_content:no-cut write_content:net-as-gross write_content:debt-wording \
    write_content:long-reasoning; do
  python3 -B "scripts/${sm%%:*}.py" --selftest --mutant "${sm#*:}" >"$O" 2>&1; rc=$?
  [ $rc -eq 1 ] && grep -q '^selftest FAIL' "$O" && ! grep -q '^Traceback' "$O"; ck $? "${sm%%:*}.py" "mutant ${sm#*:} caught"
done
# contribute.py (§4.2 steps 1-8): on a fixture template and fork, each planted leak refused at the gate §4.3 names, a central
# fixture's name in the contributor's [tickers] exporting cleanly, and the installed pre-push refusing a later ticker. Each
# gate switched off on a copy must leave a planted leak through, so the selftest fails.
python3 -B scripts/contribute.py --selftest >"$O" 2>&1; ck $? contribute.py "--selftest: $(tail -1 "$O")" show
while IFS='|' read -r a b; do [ -n "$a" ] || continue
  T=$(mktemp -d); cp -R scripts criteria schemas LICENSE "$T/"; python3 - "$T/scripts/contribute.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  SELFTEST_STOP_AT_FAIL=1 python3 -B "$T/scripts/contribute.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? contribute.py "mutant caught: $a" show
done <<'MUT'
NOREPLY = re.compile(r'^[^@\s]+@users\.noreply\.github\.com$')|NOREPLY = re.compile(r'.')
        m = re.match(r'(.*?evals/runs/[^/]+)/', rel, re.I)|        m = None
        if RUN_ID.search(line) or RUNDIR.search(line):|        if False:
            if not hits or any(h.startswith('findings/') for h in hits) or 'findings/' in f:|            if not hits:
    sweep(clone, dests, pr, fork)|    pass
    if finding and not yes_handle:|    if False:
MUT
# row 5d: module_check.py --catalogue refuses a set held at three editions (third-edition-kept, in its selftest above), and
# central's own catalogue passes; evaluate.py's removed-version line is in its selftest (removed-version-silent caught).
python3 -B scripts/module_check.py --catalogue >"$O" 2>&1; ck $? module_check.py "--catalogue: $(tail -1 "$O")" show
# rows 2 and 2a: CONTRIBUTING.md and README.md hold the condition of use; nothing asks for a signature (signoff-required).
python3 -B scripts/contrib_terms_check.py --selftest >"$O" 2>&1; ck $? contrib_terms_check.py "--selftest: $(tail -1 "$O")" show
T=$(mktemp -d); cp -R scripts CONTRIBUTING.md README.md LICENSE "$T/"; sed -i.bak 's/    seen = set()/    return bad/' "$T/scripts/contrib_terms_check.py"
python3 -B "$T/scripts/contrib_terms_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
[ "$rc" != 0 ]; ck $? contrib_terms_check.py "mutant caught: the signature scan switched off"
# The other two scans, each off on its own copy: the root documents' sentences, and the "is required" wording.
while IFS='~' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); cp -R scripts CONTRIBUTING.md README.md LICENSE "$T/"; python3 - "$T/scripts/contrib_terms_check.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/scripts/contrib_terms_check.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ] && grep -q '^selftest: ' "$O"; ck $? contrib_terms_check.py "mutant caught: $lab" show
done <<'MUT'
the CONTRIBUTING/README sentence scan switched off~    for name, body in (('CONTRIBUTING.md', txt), ('README.md', rt)):~    for name, body in ():
a demand worded as "is required" not read~                     + _WHAT + r'[^.]{0,60}' + _ASK + '|' + _ASK + r'[^.]{0,60}' + _WHAT, re.I)~                     + r'(?!)', re.I)
a CLA named without a demand word not read~|\bCLAs?\b|\bcontributor agreement\b|~|
an assignment put as a verb not read~SIGN_RE = re.compile(SIGN_RE.pattern + '|' + ASSIGN, re.I)~SIGN_RE = SIGN_RE
another inbound licence not read~            if CONTRIBUTED.search(x) and (OTHER_IN.search(x) or OTHER_NAME.search(x))]~            if False]
MUT
# The gh switch of the prerequisites above, its own lines run again with a stub gh: a declaration skips only what a missing or
# logged-out gh would fail, never anything a working gh runs.
GHS="$SCR/ghsw"; mkdir -p "$GHS/none" "$GHS/out" "$GHS/ok"; printf '#!/bin/sh\nexit 1\n' > "$GHS/out/gh"; printf '#!/bin/sh\nexit 0\n' > "$GHS/ok/gh"; chmod +x "$GHS/out/gh" "$GHS/ok/gh"
sed -n '/^# gh missing or logged out is a failure/,/^else printf .*gh auth login; a machine/p' scripts/harness-selftest.sh > "$GHS/block.sh"
ghsw(){ # ghsw <block> <gh: none|out|ok> <declared: 1 or empty> → "<NOGH or -> <failed> <skipped>"
  ( fail=0; skip=0; sk(){ skip=$((skip+1)); }; PATH="$GHS/$2"; EVIDENCE_DESK_NO_GH_LOGIN="$3"; . "$1" >/dev/null 2>&1; echo "${NOGH:--} $fail $skip" ); }
ghall(){ [ "$(ghsw "$1" none '')" = "- 1 0" ] && [ "$(ghsw "$1" out '')" = "- 1 0" ] && [ "$(ghsw "$1" none 1)" = "1 0 1" ] \
  && [ "$(ghsw "$1" out 1)" = "1 0 1" ] && [ "$(ghsw "$1" ok 1)" = "- 0 0" ] && [ "$(ghsw "$1" ok '')" = "- 0 0" ]; }
ghall "$GHS/block.sh"; ck $? gh-switch "no gh or logged out: fails; declared: skipped and counted; a working gh: checked, declared or not"
while IFS='~' read -r lab a b; do [ -n "$lab" ] || continue
  cp "$GHS/block.sh" "$GHS/mut.sh"; python3 - "$GHS/mut.sh" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  ! ghall "$GHS/mut.sh"; ck $? gh-switch "mutant caught: $lab"
done <<'MUT'
the declaration skips a working gh too~if [ -z "$why" ]; then~if [ -z "$why" ] && [ -z "${EVIDENCE_DESK_NO_GH_LOGIN:-}" ]; then
no declaration needed~elif [ "${EVIDENCE_DESK_NO_GH_LOGIN:-}" = 1 ]; then~elif true; then
a skipped machine not marked~then NOGH=1; sk gh~then sk gh
MUT
# setup_check and run_s read the FIRST line that begins `SETS:`; the shipped example holds one, so no prose line can stand in.
onesets(){ [ "$(grep -cE '^[[:space:]]*[`*]*SETS:' "$1")" = 1 ]; }
onesets INPUTS/standard.example.md; ck $? standard.example.md "one line begins with SETS:"
{ cat INPUTS/standard.example.md; echo '`SETS:` names every set'; } > "$SCR/two-sets.md"; ! onesets "$SCR/two-sets.md"; ck $? standard.example.md "mutant caught: a second SETS: line"
# harness_case.sh, a hook's proof: a label no case carries is no proof.
bash scripts/harness_case.sh no-such-hook.sh >"$O" 2>&1; [ $? != 0 ]; ck $? harness_case.sh "a label with no case is refused"
HL="$(mktemp)"; printf '  ✓ ex-hook.sh             a\n  ✗ ex-hook.sh             b\n' > "$HL"
HARNESS_LOG="$HL" bash scripts/harness_case.sh ex-hook.sh >"$O" 2>&1; [ $? != 0 ]; ck $? harness_case.sh "a hook with one failed case is refused"; rm -f "$HL"
# evalkit's --runs-dir: plan sends bundles there and writes nothing under evals/runs/; with the flag's effect removed it fails
python3 -B scripts/skill-evals/tests/test_runs_dir.py >"$O" 2>&1; ck $? evalkit.py "--runs-dir: $(tail -1 "$O")" show
python3 -B scripts/skill-evals/tests/test_runs_dir.py --mutant >"$O" 2>&1; [ $? != 0 ]; ck $? evalkit.py "--runs-dir mutant (bundles under evals/runs/) caught"
# The adversarial-verifier eval (scripts/skill-evals/verifier/, OQ 9c): fixtures and mutants current, the scorer calibrated,
# the saved baseline at the release bar with two caught mutants, each output wrapper failing it; then the scorer broken.
python3 -B scripts/skill-evals/verifier/tests/test_verifier_eval.py >"$O" 2>&1; ck $? verifier-eval "$(tail -1 "$O")" show
python3 -B scripts/skill-evals/verifier/tests/test_verifier_eval.py --mutant >"$O" 2>&1; [ $? != 0 ]; ck $? verifier-eval "scorer mutant (no fall-word test) caught by the calibration"
python3 -B scripts/skill-evals/verifier/score.py scripts/skill-evals/verifier/runs/2030-r1 --arm u --mutant m2:UNRESOLVED --mutant m4:SURVIVES >"$O" 2>&1; ck $? verifier-eval "baseline: release bar, mutants two-verdicts and any-gap-unresolved CAUGHT" show
# skill-evals/render_transcript.py (step 7, port 7e part 2): the invented transcript against its expected Markdown, output
# only under data/; then three breaks, each patched into a copy (with its fixtures beside it), must fail the selftest.
RTX=scripts/skill-evals/render_transcript.py
python3 -B "$RTX" --selftest >"$O" 2>&1; ck $? render_transcript.py "--selftest: $(tail -1 "$O")" show
while IFS='~' read -r lab a b; do [ -n "$lab" ] || continue
  T=$(mktemp -d); mkdir -p "$T/tests"; cp "$RTX" "$T/"; cp -R scripts/skill-evals/tests/fixtures "$T/tests/"; python3 - "$T/render_transcript.py" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  python3 -B "$T/render_transcript.py" --selftest >"$O" 2>&1; rc=$?; rm -rf "$T"
  [ "$rc" != 0 ]; ck $? render_transcript.py "mutant caught: $lab" show
done <<'MUT'
name check off~    if not NAME_RE.match(name or '') or '..' in name:~    if False:
output beside the root, not under data/~    base = (Path(root) / 'data' / MODULE).resolve()~    base = Path(root).resolve()
tool results not truncated~short(rc, RESULT_CHARS)~short(rc, 10 ** 9)
MUT
echo "── headless (design/runtimes.md §3 A.8; a stub claude, no model)"
HL2=modules/reasoning/claude-code/src
for s2 in run_headless headless_check routines_local; do
  python3 -B "$HL2/$s2.py" --selftest >"$O" 2>&1; ck $? "$s2.py" "--selftest: $(tail -1 "$O")" show
done
# Each check, broken once on a copy, must make its selftest fail (A.8: "Each new check is broken once on purpose").
# Four side by side, printed in the table's order; a run that left no exit code is a failure.
hld=$(mktemp -d); hln=0; hlp=""
while IFS='|' read -r f lab a b; do [ -n "$f" ] || continue
  mkdir "$hld/$hln"; cp "$HL2"/*.py "$hld/$hln/"; printf '%s|%s\n' "$f" "$lab" >"$hld/$hln.what"; python3 - "$hld/$hln/$f" "$a" "$b" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, 'w').write(s.replace(a, b, 1))
PY
  ( python3 -B "$hld/$hln/$f" --selftest >"$hld/$hln.out" 2>&1 </dev/null; echo $? >"$hld/$hln.rc" ) & hlp="$hlp $!"
  hln=$((hln+1)); [ $((hln%4)) = 0 ] && { wait $hlp; hlp=""; }
done <<'MUT'
run_headless.py|scrub-off|e['CLAUDE_CODE_SUBPROCESS_ENV_SCRUB'] = '1'|pass
run_headless.py|key-in-argv|subprocess.Popen([claude] + argv,|subprocess.Popen([claude] + argv + [key],
run_headless.py|competing-credential|if k not in DROP and not k.startswith('CLAUDE_CODE_')|if True
run_headless.py|bare-mode|NEVER = ('--bare', '--dangerously-skip-permissions')|NEVER = ('--dangerously-skip-permissions',)
run_headless.py|no-cap|if cap is None or 'per_run_usd' not in caps or 'month_usd' not in caps:|if 'per_run_usd' not in caps or 'month_usd' not in caps:
run_headless.py|month-exhausted|if spent + cap > month_usd:|if False:
run_headless.py|crashed-run-booking|booked = cost if cost is not None else rec['cap_usd']|booked = cost or 0
run_headless.py|watchdog SIGINT first|proc.send_signal(signal.SIGINT)|proc.send_signal(signal.SIGTERM)
run_headless.py|model-from-memory|if not model or model not in known:|if not model:
run_headless.py|self-schedule (child session)|if os.environ.get('CLAUDE_CODE_CHILD_SESSION') == '1':|if False:
run_headless.py|fallback-billing|    if not v:|    if v is None:
run_headless.py|relative-probe-root|root = Path(root).resolve()|root = Path(root)
run_headless.py|check-3-on-narration|'PATCH REJECTED by .claude/hooks/validate-patch.sh' not in hook_text|'validate-patch' not in text
run_headless.py|bytecode-in-fork|sys.dont_write_bytecode = True|sys.dont_write_bytecode = False
run_headless.py|no-report-complete|(root, rec['routine'], t0))|None)
headless_check.py|agent-orphan|return result, [i for i in uses if i not in done], [t|return result, [], [t
headless_check.py|hook-block-as-denial|[t for t, i in denied if i is None or i not in hooked]|[t for t, i in denied]
headless_check.py|no-report-complete|        m = missing_report(*report)|        m = None
headless_check.py|budget-stop|elif str(result.get('subtype', '')).startswith('error') or result.get('is_error') is True:|elif False:
MUT
[ -z "$hlp" ] || wait $hlp; hli=0
while [ $hli -lt $hln ]; do IFS='|' read -r f lab <"$hld/$hli.what"; cp "$hld/$hli.out" "$O" 2>/dev/null || : >"$O"
  rc=$(cat "$hld/$hli.rc" 2>/dev/null || echo 0); [ "$rc" != 0 ]; ck $? "$f" "mutant caught: $lab" show; hli=$((hli+1))
done; rm -rf "$hld"
# leak-sweep.sh's [secrets] pass (A.7): a literal key, a committed apiKeyHelper, the key's own value; a reference is CLEAN.
# The fixture key is built here, never written into a tracked file.
secrets_case(){ # secrets_case <expected-rc> <label> <script> : lays out a scratch fork from stdin's file list, then sweeps it
  local want="$1" lab="$2" sc="$3" T; T=$(mktemp -d); mkdir -p "$T/scripts" "$T/.claude" "$T/.github/workflows"; cp "$sc" "$T/scripts/leak-sweep.sh"
  printf '[scope]\nprivate_fork: true\n[tickers]\nEXZZQ\n[names]\nexample-operator-zz\n' > "$T/.leak-patterns"
  ( cd "$T" && eval "$4" ) ; ( cd "$T" && EX_HL_KEY="$EXV" bash scripts/leak-sweep.sh . >"$O" 2>&1 ); rc=$?; rm -rf "$T"
  [ "$rc" = "$want" ]; ck $? leak-sweep.sh "$lab" show; }
EXK="EXKEY$(printf 'x%.0s' $(seq 35))"; EXV="EXVALUE-$(printf 'v%.0s' $(seq 30))"
secrets_case 1 "[secrets] key-in-file: a literal key in .env.example → exit 1" scripts/leak-sweep.sh "printf 'ANTHROPIC_API_KEY=%s\n' '$EXK' > .env.example"
grep -qF "$EXK" "$O"; [ $? != 0 ]; ck $? leak-sweep.sh "[secrets] the literal is not printed, only file:line" show
secrets_case 1 "[secrets] helper-committed: apiKeyHelper in .claude/settings.json → exit 1" scripts/leak-sweep.sh "printf '{\"apiKeyHelper\": \"/bin/k\"}\n' > .claude/settings.json"
secrets_case 0 "[secrets] secret-reference-ok: \${{ secrets.ANTHROPIC_API_KEY }} and \$ANTHROPIC_API_KEY → CLEAN" scripts/leak-sweep.sh "printf 'env:\n  anthropic_api_key: \${{ secrets.ANTHROPIC_API_KEY }}\n  X: \$ANTHROPIC_API_KEY\n' > .github/workflows/w.yml"
secrets_case 1 "[secrets] the value named by api_key_from, in a data file too → exit 1" scripts/leak-sweep.sh "printf 'api_key_from: env:EX_HL_KEY\nnote $EXV\n' > OPERATOR.md"
T2=$(mktemp -d); cp scripts/leak-sweep.sh "$T2/ls.sh"; python3 - "$T2/ls.sh" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read(); a = 'if [ ${#all[@]} -gt 0 ]; then'; assert s.count(a) == 1; open(p, 'w').write(s.replace(a, 'if false; then', 1))
PY
secrets_case 0 "[secrets] mutant (the pass switched off) lets the literal key through — so the case above is a real check" "$T2/ls.sh" "printf 'ANTHROPIC_API_KEY=%s\n' '$EXK' > .env.example"; rm -rf "$T2"
# Every module manifest is admitted with its proof re-run now (check 2), and catalog/INDEX.md is what the manifests give.
# Four run side by side, the five longest first (the rest fill in beside them); the lines are printed in the manifests' order. A proof that left no exit code is a failure. A proof that is a
# harness case reads what this run printed before this loop (harness_case.sh), so the order inside the loop does not matter to it.
prfd=$(mktemp -d); mfs=""; mlong=modules/reasoning/messages-api:modules/setup/contribute:modules/criteria/valuation-rank:modules/criteria/activity-lens:modules/input/filings-events
for mf in modules/*/*/manifest.json criteria/sets/*/*/manifest.json; do case "$mf" in *+local/*) continue;; esac; [ -f "$mf" ] && mfs="$mfs $mf"; done
# an operator's own edition of a set (<id>+local) is no module of the template: it may differ from the published set only where it says so
python3 -B scripts/tune_set.py --check >"$O" 2>&1; ck $? tune_set.py "--check, the tuned editions in this copy: $(tail -1 "$O")" show
{ printf '%s\n' $mfs | grep -E "^(${mlong//:/|})/"; printf '%s\n' $mfs | grep -vE "^(${mlong//:/|})/"; } | prfd="$prfd" xargs -P 4 -n 1 sh -c 'k=$(printf %s "$1" | tr / _); python3 -B scripts/module_check.py --proof "$1" >"$prfd/$k.out" 2>&1 </dev/null; echo $? >"$prfd/$k.rc"' _
for mf in $mfs; do mk=$(printf %s "$mf" | tr / _); cp "$prfd/$mk.out" "$O" 2>/dev/null || : >"$O"
  mr=$(cat "$prfd/$mk.rc" 2>/dev/null); ck "${mr:-1}" module_check.py "admitted with proof: ${mf#modules/}" show
done; rm -rf "$prfd"
python3 -B scripts/build_catalog.py --check >"$O" 2>&1; ck $? build_catalog.py "catalog/INDEX.md is current" show
# Nothing left in TMPDIR (scripts/fixtures/_tmp.py has the story: a gate selftest once left thousands of git folders there).
# lint: every test module imports _tmp first. selftest: _tmp.py and this check, each broken on purpose, must be caught. A planted
# file must be seen. Last, the root every check above ran under: it holds $O and $SCR and nothing else, so keep this block at the
# end of the script.
python3 -B scripts/fixtures/tmp_leak.py lint >"$O" 2>&1; ck $? tmp_leak.py "$(head -1 "$O" | cut -c1-70)" show
python3 -B scripts/fixtures/tmp_leak.py selftest >"$O" 2>&1; ck $? tmp_leak.py "$(head -1 "$O" | cut -c1-70)" show
KEEP=("$(basename "$O")" "$(basename "$SCR")")
: > "$TR/planted"; python3 -B scripts/fixtures/tmp_leak.py left "$TR" "${KEEP[@]}" >"$O" 2>&1; [ $? -eq 1 ]; ck $? tmp_leak.py "a planted file in TMPDIR is caught" show; rm -f "$TR/planted"
python3 -B scripts/fixtures/tmp_leak.py left "$TR" "${KEEP[@]}" >"$O" 2>&1; ck $? tmp_leak.py "after every selftest above, $(tail -1 "$O" | cut -c1-80)" show
echo; echo "RESULT: $pass passed, $fail failed, $skip skipped"; [ "$fail" -eq 0 ]
