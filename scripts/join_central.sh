#!/usr/bin/env bash
# join_central.sh: once, for a private copy made with GitHub's "Use this template" (SETUP.md §3d). Such a copy starts with one new commit
# and shares no history with the published repository, so `git merge upstream/main` answers "refusing to merge unrelated histories"
# (tried 2026-12-27). This finds the published version the copy started from, by its exact files, and records it as a parent.
# It changes no file of yours and pushes nothing. A copy made with `git clone` is joined already, and this says so.
# usage: scripts/join_central.sh        after `git remote add upstream ...` and `git fetch upstream`
# exit 0 joined (now or before) · 1 the start was not found, nothing changed · 2 not ready: uncommitted changes, or upstream not fetched
set -u
central=refs/remotes/upstream/main
git rev-parse -q --verify "$central" >/dev/null || { echo "NOT READY: there is no upstream/main here. Do step 1 of SETUP.md §3d, then: git fetch upstream"; exit 2; }
if git merge-base HEAD "$central" >/dev/null; then echo "ALREADY JOINED: nothing to do. Go on with: git merge --no-edit upstream/main"; exit 0; fi
[ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "NOT READY: you have changes that are not committed. Commit them, then run this again."; exit 2; }
first="$(git rev-list --max-parents=0 HEAD | tail -1)"; tree="$(git rev-parse "$first^{tree}")"
start="$(git log --format='%T %H' "$central" | awk -v t="$tree" '$1 == t {print $2; exit}')"
if [ -z "$start" ]; then
  echo "NOT FOUND: the first commit of this copy (${first:0:7}) equals no published version, so nothing was changed."
  echo "Ask for help in an issue on the published repository; do not name what you hold there."; exit 1
fi
git merge -q -s ours --allow-unrelated-histories -m "Join this copy to the published version it started from (${start:0:7})" "$start" || exit 1
echo "JOINED to the published version ${start:0:7}; none of your files changed. Now: git merge --no-edit upstream/main"
