#!/usr/bin/env bash
# PreToolUse (Write): TESTS/RUN_*.md are evidence. A second run the same day gets -b, -c. Never overwrite.
IN="$(cat)"
fp="$(printf '%s' "$IN" | sed -n 's/.*"file_path"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)"
case "$fp" in
  *TESTS/RUN_*.md)
    if [ -f "$fp" ] || [ -f "${CLAUDE_PROJECT_DIR:-.}/$fp" ]; then
      echo "BLOCKED by .claude/hooks/no-overwrite-run.sh — $fp already exists. A run report is evidence, including of failure. Write to a suffixed name (-b, -c) instead." >&2; exit 2
    fi;;
esac
exit 0
