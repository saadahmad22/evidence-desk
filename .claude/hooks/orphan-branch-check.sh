#!/usr/bin/env bash
# Stop: before the session ends, any remote branch ahead of main with no open PR is an orphan — work outside
# the review queue, invisible to pending_prs. Exit 2 stops the stop and tells the model to fix it.
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0
command -v gh >/dev/null 2>&1 || exit 0
git fetch -q --prune origin 2>/dev/null || exit 0
# If gh cannot answer (no auth, or a 403 in a cloud session), we know nothing about open PRs — skip, never accuse.
# --limit: gh lists 30 rows by default, so with more open PRs than that the rest read as orphans.
if ! open="$(gh pr list --state open --limit 1000 --json headRefName -q '.[].headRefName' 2>/dev/null)"; then
  echo "orphan-branch-check: gh unavailable — check skipped, not passed" >&2; exit 0
fi
orphans=""
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin/ 2>/dev/null | sed 's#^origin/##' | grep -vE '^(main|HEAD)$'); do
  n="$(git rev-list --count "origin/main..origin/$b" 2>/dev/null || echo 0)"
  [ "$n" -gt 0 ] || continue
  printf '%s\n' "$open" | grep -qx "$b" || orphans="$orphans $b($n ahead)"
done
[ -z "$orphans" ] && exit 0
echo "STOP HELD by .claude/hooks/orphan-branch-check.sh — remote branches ahead of main with NO open PR:$orphans" >&2
echo "A pushed branch with no PR is lost work: invisible to pending_prs and to every later run. Open the PR now (gh pr create), or name the branch in your report under NEEDS A HUMAN and in pending_prs, then stop." >&2
exit 2
