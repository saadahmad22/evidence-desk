#!/usr/bin/env bash
# PreToolUse (Bash): a `git push` that would land Lane 2 files on main is blocked unless the command's last non-empty line
# ends with the comment `# lane2-ok` — that token alone after the `#`, no word between (a human merging with the operator
# present). Routines never write it. Git's own pre-push hook (scripts/git-hooks/pre-push, installed by session-start.sh) is
# the wall: it checks Lane 2, leaks and routine scope at the real push, where a commit made inside the same call exists. Its
# Lane 2 override is LANE2_OK=1, a human's too, so it goes only with '# lane2-ok'.
# Also blocked here: a routine commit outside its routine's scope, the steps that build a stale-tree commit, whatever switches
# the wall off, and writes made on GitHub itself (`gh pr merge`, a `gh api` write), which no pre-push hook ever sees.
IN="$(cat)"
# The command is read as JSON. A sed alone takes everything up to the payload's LAST `"}`, and a real Claude Code payload has
# "description", "timeout", "run_in_background" and then "tool_use_id" after "command" — so `git push origin main` arrived as
# `… main","description":"…`, the refspec check read a push to `main","description"` rather than to main, `git checkout main`
# slipped past the stale-main check the same way, and a push on a command's second line sat behind a literal \n that no
# `(^|[;&| ])git` test matches. Tests that sent `{"command":…}` alone passed through all of it. The sed is only the fallback.
cmd="$(printf '%s' "$IN" | python3 -c 'import json,sys; sys.stdout.write(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)" \
  || cmd="$(printf '%s' "$IN" | sed -n 's/.*"command"[[:space:]]*:[[:space:]]*"\(.*\)"[[:space:]]*}.*/\1/p' | head -1)"
# ── git matcher: identical in lane2-guard.sh and leak-guard.sh (scripts/harness-selftest.sh fails if the two differ)
# What a Bash command will do cannot be read reliably from its text. Four rounds of a quote-aware parser each closed one class
# of misses and opened another: a comment's apostrophe hid every push after it, and so did a heredoc written then run, `| bash`,
# eval of a variable, `-c alias.x=push`, python's subprocess. So this matcher is deliberately crude and fails CLOSED: a push
# MENTIONED anywhere counts as one — inside quotes, comments and heredoc bodies — and so does git reached indirectly. The wall is
# git's own pre-push hook (scripts/git-hooks/pre-push): it runs at every real push however it was spelled, and checks Lane 2,
# routine scope and leaks. These hooks refuse early, and refuse whatever would switch that wall off.
# A command that only mentions a push (a commit message, a PR body) is judged as one — refused whenever that push would be:
# rephrase the text.
# scripts/matcher-cases.tsv holds every spelling found so far; the self-test scores it.
q="'"; GB="(^|[^A-Za-z0-9_.-])[Gg][Ii][Tt][[:space:]]+"; GA="((\"[^\"]*\"|$q[^$q]*$q|\\\\.|[^[:space:];&|)\"$q\\\\])+)"
# Line continuations joined; quotes dropped around a word with no space in it ("git" is git); a backslash inside a word dropped.
cmdx="$(printf '%s\n' "$cmd" | awk '{ if (sub(/\\$/, "")) printf "%s ", $0; else print }' \
  | sed -E -e "s#\"([^\"[:space:]]*)\"#\1#g" -e "s#$q([^$q[:space:]]*)$q#\1#g" -e 's#\\([A-Za-z])#\1#g')"
gitc="$(printf '%s\n' "$cmdx" | sed -E -e ':a' -e "s#${GB}(-[Cc]|--git-dir|--work-tree|--namespace|--config-env|--attr-source)[[:space:]]+$GA#\1git #" -e 'ta' -e "s#${GB}-[^[:space:];&|)\"$q=]*(=$GA)?#\1git #" -e 'ta')"
# A push is `push` or the plumbing that sends packs — send-pack, receive-pack, http-push, none of which runs a pre-push hook:
# `git send-pack <remote> main:main` put a decision file and a leak on a remote's main with both hooks silent. Spelled
# `git push` or `git-push` (git --exec-path holds the dashed programs).
PV="(push|send-pack|receive-pack|http-push)"; PUSH="(^|[^A-Za-z0-9_.-])[Gg][Ii][Tt]([[:space:]]+|-)$PV(\$|[^A-Za-z0-9_-])"
# Git reached indirectly: an alias whose value pushes, `$G push`, `$(command -v git) push`, a ['git','push'] list handed to an
# interpreter, a function that wraps git when a push word appears anywhere. Each counts as a push from HEAD.
INDIRECT="alias\.[A-Za-z0-9_-]+(=|[[:space:]]+)[^;&|]*$PV|(\\\$[{(A-Za-z_]|\`)[^[:space:]]*[\"$q)\`}]?[[:space:]]+$PV([^A-Za-z0-9_-]|\$)|[\"$q][Gg][Ii][Tt][\"$q][[:space:]]*,[[:space:]]*[\"$q]$PV[\"$q]|\\\$\([^)]*\)[\"$q]?[[:space:]]+$PV([^A-Za-z0-9_-]|\$)|(^|[^A-Za-z0-9_])[Gg][Ii][Tt][\"$q]?[[:space:]]*,[[:space:]]*[\"$q]?$PV([^A-Za-z0-9_-]|\$)"
pushes(){ printf '%s\n' "$gitc" | grep -qE "$PUSH" && return 0
  printf '%s\n' "$cmdx" | grep -qE "$INDIRECT" && return 0
  printf '%s\n' "$cmdx" | grep -qE "${GB}[\"$q]?\\\$[@*]" && printf '%s\n' "$cmdx" | grep -qE "(^|[^A-Za-z0-9_-])$PV([^A-Za-z0-9_-]|\$)"; }
# An override is a human's trailing comment on the command's last non-empty line, the token alone: `# lane2-ok`. Any words
# allowed between `#` and the token made `# not lane2-ok` an override; a word inside a message or a body never is one.
ovr(){ printf '%s\n' "$cmd" | awk 'NF { l = $0 } END { print l }' | grep -qE "(^|[[:space:]])#[[:space:]]*$1[[:space:]]*\$"; }
# ── end git matcher
RE="If this command only MENTIONS it (a commit message, a PR body, a report), rephrase the text: this hook cannot tell text from a command."
if printf '%s\n%s\n' "$cmd" "$cmdx" | grep -qE '(^|[^A-Za-z0-9_])LANE2_OK[[:space:]]*=' && ! ovr lane2-ok; then
  echo "BLOCKED by .claude/hooks/lane2-guard.sh — LANE2_OK lets git's pre-push hook put Lane 2 (decision) files on main. It is a human's override, the operator present and asking, and goes only with '# lane2-ok'. A run never sets it: Lane 2 goes through a pull request (_SHARED.md § Two lanes)." >&2
  echo "$RE" >&2; exit 2
fi
# LANE2_OK exported into the session (set in the shell that started it) switches the wall's Lane 2 check off for EVERY push:
# the documented one-call `git add -A && git commit … && git push origin main` then put a decision file on main with both
# hooks silent, because this hook read only the command's text. Its own environment is the session's, so it is read here.
if [ -n "${LANE2_OK:-}" ] && pushes && ! ovr lane2-ok \
   && ! printf '%s\n' "$cmd" | awk 'NF { print; exit }' | grep -qE '^[[:space:]]*unset[[:space:]]+LANE2_OK[[:space:]]*(;|&&|$)'; then
  echo "BLOCKED by .claude/hooks/lane2-guard.sh — LANE2_OK is set in this session's environment, so git's pre-push hook would let Lane 2 (decision) files onto main for this push and every other. Start the command with 'unset LANE2_OK;' (and start the next session from a shell without it). Only a human, the operator present and asking, pushes with it set: '# lane2-ok' as the command's trailing comment." >&2
  echo "$RE" >&2; exit 2
fi
# Writes made on GitHub itself never meet a pre-push hook: `gh pr merge` (a run merging its own Lane 2 PR) and a `gh api` write
# to contents, git/refs, merges or a pull's merge put files on main with neither the Lane 2 check nor the leak sweep run. A
# `gh api` call with fields and no method is a POST. A human merging with the operator present writes '# lane2-ok'
# (/review-lane2 step 5). A GitHub branch ruleset is the only wall for these; this refuses early what it can read.
GHW="(^|[^A-Za-z0-9_.-])gh([^A-Za-z0-9_.-]+|[^A-Za-z0-9_.-].*[^A-Za-z0-9_-])"
EP="/(contents|git/refs|merges)([^A-Za-z0-9_-]|\$)|/pulls/[^/[:space:]]+/merge([^A-Za-z0-9_-]|\$)|mergePullRequest|createCommitOnBranch|updateRefs?([^A-Za-z0-9_]|\$)|createRef|deleteRef|mergeBranch|enablePullRequestAutoMerge"
ghw(){ printf '%s\n' "$cmdx" | grep -qE "${GHW}pr[\"$q]?([[:space:],\"$q]+-[^[:space:]]+([[:space:]]+[^-[:space:]][^[:space:]]*)?)*[[:space:],\"$q]+merge([^A-Za-z0-9_-]|\$)" && return 0
  while IFS= read -r l; do
    [ -n "$l" ] || continue
    printf '%s\n' "$l" | grep -qiE "(^|[[:space:]])(-X[[:space:]]*|--method([[:space:]]+|=))[\"$q]?(PUT|POST|PATCH|DELETE)" && return 0
    printf '%s\n' "$l" | grep -qE "(^|[[:space:]])(-X|--method)" && continue
    printf '%s\n' "$l" | grep -qE "(^|[[:space:]])(-[fF]|--field|--raw-field|--input)" && return 0
  done <<GH
$(printf '%s\n' "$cmdx" | grep -E "${GHW}api([^A-Za-z0-9_-]|\$)" | grep -E "$EP")
GH
  return 1; }
if ghw && ! ovr lane2-ok; then
  echo "BLOCKED by .claude/hooks/lane2-guard.sh — 'gh pr merge', or a 'gh api' write to contents, git/refs, merges or a pull's merge, changes the repository on GitHub itself: no pre-push hook runs there, so neither the Lane 2 check nor the leak sweep sees it. A run never merges, its own PR least of all. Only a human, the operator present and asking, merges: '# lane2-ok' as the command's trailing comment (/review-lane2 step 5)." >&2
  echo "$RE" >&2; exit 2
fi
# Stale tree. A weekly-brief run ran `git checkout -q main; git reset -q --soft origin/main; …commit… && git push` as ONE call:
# the checkout landed on a local main the cloud environment had cached a week earlier, the soft reset kept that week-old index
# under today's HEAD, and the commit deleted dozens of files. The scope check below cannot see a commit made inside the same call
# (this hook runs first), and the git pre-push hook catches it only at the push — so stop the two steps that build such a
# commit, plus every way found to switch the git hook off. Git takes any unambiguous prefix of a long option (`--so` is
# --soft, `--no-veri` is --no-verify, `--qui` is --quiet), so each test takes the prefixes too. Each test reads text, so a
# message that names the step is refused like the step. Override only by a human: '# scope-ok'.
if ! ovr scope-ok; then
  stale(){ echo "BLOCKED by .claude/hooks/lane2-guard.sh (stale tree): $1" >&2; echo "$RE" >&2
           echo "Do instead (RUNNERS/_SHARED.md § Two lanes): git fetch -q origin main && git checkout -q -B main FETCH_HEAD; git add <only your files>; check 'git diff --cached --name-status HEAD' lists only them; commit; then 'git push origin main' as its own command (if refused because main moved: git pull --rebase --autostash origin main, push again)." >&2; exit 2; }
  off(){ echo "BLOCKED by .claude/hooks/lane2-guard.sh (switches off the wall): $1" >&2; echo "$RE" >&2
         echo "Do instead: push with plain 'git push' in a command of its own, so git's pre-push hook (Lane 2, leaks, routine scope) runs; read a file under the git directory with the Read tool, not a shell command. Only a human overrides it: '# scope-ok' as the command's trailing comment." >&2; exit 2; }
  printf '%s\n' "$gitc" | grep -qE "${GB}reset[^;&|]*[[:space:]]--s(o(ft?)?)?(\$|[^a-z-])" \
    && stale "'git reset --soft' keeps the old index under a new HEAD — that is exactly how a week-old tree was once committed on today's main."
  printf '%s\n' "$cmdx" | grep -qE -- '--no-veri|--no-\$|\$\{?[A-Za-z_][A-Za-z0-9_]*\}?veri' \
    && off "'--no-verify' (or any prefix of it, anywhere in the command — a script or alias can carry it to git) skips the git pre-push hook: its Lane 2, leak and routine scope checks."
  printf '%s\n' "$cmdx" | grep -qE "(^|[^A-Za-z0-9_])(send-pack|receive-pack|http-push)([^A-Za-z0-9_-]|\$)" \
    && off "send-pack, receive-pack and http-push (however git is reached) send commits to a remote without running the pre-push hook at all."
  # Spellings that switch the hook off without the words this test once looked for: core.hooks\Path, 'core.hooks''Path',
  # [core] hooksPath appended to .git/config, a GIT_CONFIG_KEY_0 assembled from a variable, a config include, find -delete or
  # `cd .git/hooks && rm pre-push`, "$(git rev-parse --git-path hooks)/pre-push". Quotes, backslashes and $ are dropped first.
  sq="$(printf '%s\n' "$cmd" | tr -d "\"'\\\\\$")"
  printf '%s\n' "$sq" | grep -qiE 'hooks?\.?path|include(if\.[^[:space:]]*)?\.path|\[include(if)?[] ]' \
    && off "core.hooksPath (with or without 'core.', any case, or a config include that can carry it) points git away from the clone's hooks directory, so the pre-push hook's Lane 2, leak and routine scope checks never run."
  printf '%s\n' "$cmdx" | grep -qE 'GIT_CONFIG_(KEY_|PARAMETERS)' \
    && off "GIT_CONFIG_KEY_<n> and GIT_CONFIG_PARAMETERS set git config from the environment — core.hooksPath among it, under a key a variable can assemble where this hook cannot read it."
  hx="$(printf '%s\n' "$cmdx" | sed -E 's#\.claude/hooks|git-hooks##g')"   # this repo's own hook sources, not the git dir's
  { printf '%s\n' "$hx" | grep -qE '\.git/+hook' \
    || { printf '%s\n' "$hx" | grep -qi 'hook' && printf '%s\n' "$hx" | grep -qE '(^|[^A-Za-z0-9_-])\.git([^A-Za-z0-9_-]|$)|--(absolute-)?git-(dir|common-dir|path)'; }; } \
    && off "a command that names the git directory's hooks (.git/hooks, \$(git rev-parse --git-path hooks), cd .git then hooks/…) can replace or remove the pre-push hook, the wall every push goes through — whatever the verb: rm, find -delete, a redirect, an interpreter."
  # A checkout of `main` itself, however spelled: option words are skipped, and the first other word decides. -b/-B/-c/-C/
  # --orphan name a branch to create or reset, so the word after them is not checked out as it stands (the recipe's
  # `checkout -q -B main FETCH_HEAD` is allowed). A list of known flags let `--qui` and `-qf` through.
  co_main(){ printf '%s\n' "$gitc" | awk '{gsub(/&&|\|\||;|\|/, "\n"); print}' | grep -E "${GB}(checkout|switch)" | while IFS= read -r seg; do
      set -f; set -- $(printf '%s' "$seg" | sed -E "s#.*${GB}(checkout|switch)##; s/#.*//; s/[0-9]*>&?[^[:space:]]*//g" | tr -d "\"'"); set +f
      for a; do a="${a%%)*}"; [ -n "$a" ] || continue
        case "$a" in --) break;; --orph*|--cre*|--force-c*) break;; --*) continue;; -*[bBcC]*) break;; -*) continue;; main) exit 3;; *) break;; esac
      done; done; [ $? = 3 ]; }
  if co_main; then
    ( cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
      git fetch -q origin main 2>/dev/null && up="$(git rev-parse FETCH_HEAD)" || up="$(git rev-parse -q --verify refs/remotes/origin/main)"
      m="$(git rev-parse -q --verify refs/heads/main)"
      [ -n "$m" ] && [ -n "$up" ] && [ "$m" != "$up" ] && git merge-base --is-ancestor "$m" "$up" && exit 3; exit 0 )
    [ $? = 3 ] && stale "local 'main' is behind origin/main (a cloud clone can cache it for weeks) — checking it out carries your work onto an old tree."
  fi
fi
pushes || exit 0
# Routine scope: every push — main or a branch — must not carry a routine commit outside what its routine writes (a stale working
# tree committed on a current HEAD is the failure; scripts/routine_scope_guard.py says what each routine may write).
# Override only by a human: '# scope-ok'.
if ! ovr scope-ok; then
  ( cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null && git fetch -q origin main 2>/dev/null; true )
  # The guard is resolved from this hook's own repo, so a project dir without it still gets checked.
  SGP="$(cd "$(dirname "$0")/../.." 2>/dev/null && pwd)/scripts/routine_scope_guard.py"
  if [ -f "$SGP" ]; then
    out="$(cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null && python3 "$SGP" origin/main..HEAD 2>&1)"; rc=$?
    if [ "$rc" = 2 ] && printf '%s' "$out" | grep -q 'ROUTINE SCOPE VIOLATION'; then
      echo "BLOCKED by .claude/hooks/lane2-guard.sh (routine scope):" >&2; echo "$out" >&2; echo "$RE" >&2; exit 2; fi
  else
    echo "lane2-guard: routine_scope_guard.py not found at $SGP — scope NOT checked" >&2
  fi
fi
ovr lane2-ok && exit 0
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
# What does this push send to main? The DESTINATION decides, not the branch you are on: HEAD:main, HEAD:refs/heads/main,
# <sha>:main, +x:main, a bare `main` or `main)`, a bare HEAD or @ while on main, or no refspec while on main. An earlier version
# waved any `origin HEAD…` through as a branch push and skipped a detached HEAD, so `git push origin HEAD:main` — the push a
# detached cloud clone reaches for — carried decision files to main unchecked. -o/--push-option and --repo take the next word
# as their value: read as the remote, they turned `git push -o ci.skip origin` on main into a push with a refspec, not to main.
cur="$(git symbolic-ref --short -q HEAD 2>/dev/null)"; srcs=""; forced=0; direct=0
printf '%s\n' "$gitc" | grep -qE "$PUSH" && direct=1
while IFS= read -r seg; do
  [ -n "$seg" ] || continue
  set -f; set -- $(printf '%s' "$seg" | sed -E "s#.*(^|[^A-Za-z0-9_.-])[Gg][Ii][Tt]([[:space:]]+|-)$PV##; s/#.*//; s/[0-9]*>&?[^[:space:]]*//g" | tr -d "\"'"); set +f
  remote=""; n=0; skip=0
  for a in "$@"; do
    a="${a%%)*}"; a="${a%%\`*}"; a="${a%%,*}"; a="${a%%]*}"; a="${a%%\}*}"; [ -n "$a" ] || continue
    [ "$skip" = 1 ] && { skip=0; continue; }
    case "$a" in
      -o|--push-option|--repo|--receive-pack|--exec) skip=1; continue;;
      --forc*|--mirror) forced=1; continue;;
      --*) continue;;
      -*f*) forced=1; continue;;
      -*) continue;;
    esac
    [ -z "$remote" ] && { remote="$a"; continue; }
    n=$((n+1)); r="${a#+}"; [ "$r" = "$a" ] || forced=1; s="${r%%:*}"; d="${r#*:}"
    [ "$s" = @ ] && s=HEAD
    [ "$s" = HEAD ] && [ "$d" = "$r" ] && d="$cur"          # a bare HEAD pushes the current branch to its own name
    d="${d#refs/heads/}"
    [ "$d" = main ] && [ -n "$s" ] && srcs="$srcs $s"
  done
  [ "$n" = 0 ] && [ "$cur" = main ] && srcs="$srcs HEAD"     # `git push` / `git push origin` while on main
done <<SEGS
$(printf '%s\n' "$gitc" | awk '{gsub(/&&|\|\||;|\|/, "\n"); print}' | grep -E "$PUSH")
SEGS
# A push reached indirectly (an alias, `$G push`, a wrapper) has no refspec to read: judge HEAD. Unknown is not clean.
[ -z "$srcs" ] && [ "$direct" = 0 ] && srcs="HEAD"
[ -z "$srcs" ] && exit 0
git fetch -q origin main 2>/dev/null || true
# signals.md (W-only) and allocation_rules.md (Q-only) are Lane 1 standing state per _SHARED.md — NOT listed here. When they
# were, a weekly run could not save its signal register to main and shipped it inside an unrelated PR.
LANE2='LEDGER/(screen_ledger|trades|theses|watchlist|adjustment)\.md|INPUTS/(portfolio|standard)\.md'
# A source that names no commit here (`$SHA:main`, or a branch the same command creates) used to diff as nothing and pass.
# Unknown is not clean.
for s in $srcs; do
  git rev-parse -q --verify "$s^{commit}" >/dev/null && continue
  echo "BLOCKED by .claude/hooks/lane2-guard.sh — '$s', the source of a push to main, names no commit yet, so its Lane 2 files cannot be checked." >&2
  echo "Push a ref that exists before the command runs (a literal sha, HEAD or a branch): commit first, then push as its own command." >&2
  echo "$RE" >&2; exit 2
done
# What the push ADDS to main: origin/main...<source>, the source's changes since it left main. A tree diff (two dots) also
# counted what main had gained meanwhile, so a routine's Lane-1-only push, made after a decision PR merged on main, was refused
# as carrying that PR's files and handed the override — when main had only moved, which git reports itself (non-fast-forward)
# and RUNNERS/_SHARED.md answers with `git pull --rebase`. A forced push (`+`, --force…) replaces main's tree, so it is judged
# on the tree, as the git pre-push hook judges every push; so is a source with no common history, and a remote with no main
# yet, where every file is new. --no-renames: with rename detection on (git's default) a decision file renamed away
# (`git mv LEDGER/trades.md LEDGER/archive_trades.md`) listed only its new name, and left main unreviewed.
om="$(git rev-parse -q --verify refs/remotes/origin/main)"
hits="$(for s in $srcs; do
  if [ -z "$om" ]; then git ls-tree -r --name-only "$s"
  elif [ "$forced" = 1 ]; then git diff --no-renames --name-only "$om" "$s"
  else git diff --no-renames --name-only "$om...$s" 2>/dev/null || git diff --no-renames --name-only "$om" "$s"; fi
done 2>/dev/null | grep -E "$LANE2" | sort -u || true)"
[ -z "$hits" ] && exit 0
echo "BLOCKED by .claude/hooks/lane2-guard.sh — this push would land Lane 2 (decision) files directly on main:" >&2
echo "$hits" | sed 's/^/  /' >&2
echo "$RE" >&2
echo "Otherwise Lane 2 goes through a pull request (_SHARED.md § Two lanes). Only a human merging with the operator present overrides it: LANE2_OK=1 git push origin main # lane2-ok (the trailing comment for this hook, the variable for git's pre-push hook)." >&2
exit 2
