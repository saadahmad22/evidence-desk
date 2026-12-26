#!/usr/bin/env bash
# SessionStart: surface what is waiting on a human, so no session starts blind. Before that, and before any command runs,
# repair the two git states a scheduled run can be handed: stale refs in a cloud clone, and no git pre-push hook.
SRC="$(cd "$(dirname "$0")/../.." 2>/dev/null && pwd)"   # this hook's own repo — resolved before the cd, $0 may be relative
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  # Stale refs. A cloud run can start on a DETACHED HEAD at the newest main, beside a local `main` and an `origin/main` cached
  # when the environment was built, days or weeks earlier. A weekly-brief run checked that `main` out, soft-reset it onto
  # today's, and committed a week-old tree on top of current main — dozens of files deleted. Move both refs to the real tip
  # before any command runs. Only when detached, and only forward: a local main with commits origin lacks is left alone.
  if ! git symbolic-ref -q HEAD >/dev/null && git fetch -q origin main 2>/dev/null; then
    up="$(git rev-parse FETCH_HEAD)"; m="$(git rev-parse -q --verify refs/heads/main)"
    git update-ref refs/remotes/origin/main "$up"
    if [ -z "$m" ] || git merge-base --is-ancestor "$m" "$up"; then
      [ "$m" = "$up" ] || { git branch -f main "$up" >/dev/null 2>&1 && echo "stale refs  → local main ${m:0:7} → ${up:0:7} (origin/main too)"; }
    else echo "stale refs  → local main ${m:0:7} has commits origin/main lacks — left alone; do not check it out"; fi
  fi
  # Git's own pre-push hook: the Lane 2, leak and routine-scope checks at the real push, where a commit made inside the same
  # Bash call exists (scripts/git-hooks/pre-push says why lane2-guard.sh alone is not enough). Copied from this hook's own repo
  # ($SRC), never over a pre-push hook something else installed, and not at all when core.hooksPath sends git elsewhere — that
  # directory may serve every repository on the machine (a global core.hooksPath counts: git config reads every scope).
  if [ -f "$SRC/scripts/git-hooks/pre-push" ] && [ -f "$SRC/scripts/routine_scope_guard.py" ]; then
    hp="$(git rev-parse --git-path hooks 2>/dev/null)"; hpath="$(git config --get core.hooksPath 2>/dev/null)"
    if [ -n "$hpath" ]; then echo "⚠ pre-push  → core.hooksPath is set ($hpath) — the git Lane 2 / leak / routine scope check is NOT installed: pushes from this clone are not walled"
    elif [ -n "$hp" ] && { [ ! -e "$hp/pre-push" ] || grep -q 'evidence-desk routine scope' "$hp/pre-push"; }; then
      mkdir -p "$hp" && cp "$SRC/scripts/git-hooks/pre-push" "$hp/pre-push" && chmod +x "$hp/pre-push" && cp "$SRC/scripts/routine_scope_guard.py" "$hp/routine_scope_guard.py"
    elif [ -n "$hp" ]; then
      # git-lfs writes its own pre-push into every repository it is set up in (git lfs install), and so do hook managers.
      own="git-lfs, husky or pre-commit are the usual owners"; grep -qi 'git[- ]lfs' "$hp/pre-push" 2>/dev/null && own="it is git-lfs's"
      echo "⚠ pre-push  → another pre-push hook is installed at $hp/pre-push ($own) — the git Lane 2 / leak / routine scope check is NOT installed there: pushes from this clone are not walled. Make that hook also run this repo's scripts/git-hooks/pre-push (same arguments, same stdin)."; fi
  fi
fi
# LANE2_OK exported in the shell that started this session turns the git hook's Lane 2 check off for every push, and
# lane2-guard.sh then refuses every push until a command starts with `unset LANE2_OK;`. Say it before the first command.
[ -n "${LANE2_OK:-}" ] && echo "⚠ LANE2_OK is set in this session's environment — the git pre-push hook lets Lane 2 (decision) files onto main for every push from here, and lane2-guard.sh refuses each push until a command starts with 'unset LANE2_OK;'. Start the next session from a shell without it."
if [ ! -f INPUTS/portfolio.md ] || [ ! -f INPUTS/standard.md ]; then
  echo "── evidence-desk: NOT SET UP — run /onboard (INPUTS/portfolio.md or INPUTS/standard.md missing) ──"; exit 0; fi
echo "── evidence-desk: what needs a human ──"
p="$(grep -m1 -E '^pending_prs:' LEDGER/last_run.md 2>/dev/null)"; echo "pending_prs → ${p:-'(no last_run yet)'}"
n=$(grep -cE '\| *QUEUED *\|' LEDGER/x_queue.md 2>/dev/null); echo "x_queue     → ${n:-0} QUEUED"
n=$(grep -cE '\| *QUEUED *\|' LEDGER/browser_queue.md 2>/dev/null); echo "browser_q   → ${n:-0} QUEUED  (drain: /drain-browser-queue)"
as="$(grep -m1 -E '^AS_OF:' INPUTS/portfolio.md 2>/dev/null | sed -E -e 's/^AS_OF: *<([^>]*)>.*/\1/' -e t -e 's/^AS_OF: *//' -e 's/ .*//')"
[ -n "$as" ] && echo "portfolio   → AS_OF $as  (refresh: /harvest-portfolio)"
[ -f .leak-patterns ] || echo "⚠ .leak-patterns missing — the push guard cannot protect you. Run /onboard Group J."
# The local mail channel (email-connector, modules/output/notify-email-connector): what is waiting to be mailed, only when
# RUNNERS/notify.json turns it on. The hook sends nothing; a session with a mail connector runs `plan` and follows its steps.
# Silent in a cloud session and where no recipient resolves.
grep -q '"email-connector"' RUNNERS/notify.json 2>/dev/null && [ -f scripts/notify_local.py ] && python3 -B scripts/notify_local.py status 2>/dev/null
exit 0
