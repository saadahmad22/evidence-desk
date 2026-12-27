#!/usr/bin/env bash
# PreToolUse (Bash): block a `git push` (or the send-pack plumbing under it) while the tree matches your .leak-patterns (in
# scope), or while .leak-patterns says private_fork: true but gh reports the remote public. Fails CLOSED when it cannot sweep —
# no .leak-patterns, no sweep script. It runs only in a Claude session and refuses early; git's pre-push hook is the wall and
# sweeps every pushed commit at the real push.
IN="$(cat)"
# The command is read as JSON, as lane2-guard.sh reads it. A grep of the raw payload for `"command":"…git push` stopped at the
# first escaped quote and at a literal \n, so `git commit -m "x" && git push origin main` — a routine's own commit-then-push —
# and a push on a command's second line went out unswept. The sed is only the fallback.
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
pushes || exit 0
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
if [ -f .leak-patterns ] && grep -qE '^private_fork:[[:space:]]*true' .leak-patterns && command -v gh >/dev/null 2>&1; then
  # gh is asked about each remote the command names, else origin, by address. A bare `gh repo view` answers for `upstream`, the public
  # repository SETUP.md §3d adds: every push of a private copy was refused, and a public origin beside a private upstream read as private.
  vis=""; dest=""; for r in $(git remote 2>/dev/null); do
    printf '%s\n' "$cmdx" | grep -qwF -- "$r" && dest="$dest $(git remote get-url --push --all "$r" 2>/dev/null)"; done
  for u in ${dest:-$(git remote get-url --push --all origin 2>/dev/null)}; do
    [ "$(gh repo view "$u" --json isPrivate -q .isPrivate 2>/dev/null)" = "false" ] && vis=false; done
  if [ "$vis" = "false" ]; then
    echo "BLOCKED by .claude/hooks/leak-guard.sh — .leak-patterns says private_fork: true but the remote is PUBLIC. Your data files are in this tree and would be published. Make the repo private (a fork of a public repo cannot be: make a private copy, SETUP.md §1), or set private_fork: false and sweep the full tree first." >&2; exit 2; fi
fi
out="$(scripts/leak-sweep.sh 2>&1)"; rc=$?
[ $rc -eq 0 ] && exit 0
echo "BLOCKED by .claude/hooks/leak-guard.sh — the tree matches your .leak-patterns (or the file is missing):" >&2
echo "$out" | tail -25 >&2
echo "Nothing can be unpushed. Fix the hits, or add an [exempt] file::pattern line for a verified false positive, then push again." >&2
echo "If this command only MENTIONS a push (a commit message, a PR body, a report), rephrase the text: this hook cannot tell text from a command." >&2
exit 2
