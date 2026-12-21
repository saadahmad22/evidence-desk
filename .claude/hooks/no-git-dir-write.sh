#!/usr/bin/env bash
# PreToolUse (Write|Edit|NotebookEdit): refuse a file write inside the git directory — .git/hooks/pre-push, .git/config.
# The Bash hooks refuse shell commands that touch it, but the file tools went around them: a Write could replace the
# pre-push hook (the wall every push goes through) or set core.hooksPath in .git/config, and no check would notice.
# A human edits those by hand. Fails open on its own errors, like the other guards; the path test below needs no git.
IN="$(cat)"
p="$(printf '%s' "$IN" | python3 -c 'import json,sys; t=json.load(sys.stdin).get("tool_input",{}); sys.stdout.write(t.get("file_path") or t.get("notebook_path") or "")' 2>/dev/null)" || exit 0
[ -n "$p" ] || exit 0
refuse(){ echo "BLOCKED by .claude/hooks/no-git-dir-write.sh — $p is inside the git directory: a write there can replace the pre-push hook (the wall) or point git away from it. A human edits it by hand." >&2; exit 2; }
case "/$p/" in */.git/*) refuse;; esac
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
gd="$(cd "$(git rev-parse --git-common-dir 2>/dev/null)" 2>/dev/null && pwd -P)" || exit 0
case "$p" in /*) ;; *) p="$PWD/$p";; esac
d="$(dirname "$p")"; while [ ! -d "$d" ] && [ "$d" != / ]; do d="$(dirname "$d")"; done
d="$(cd "$d" 2>/dev/null && pwd -P)" || exit 0
case "$d/" in "$gd"/*) refuse;; esac
exit 0
