---
name: review-lane2
description: Review and merge (or reject) an open Lane 2 pull request from a routine — verify every E-id it cites exists in its run report, check the decision against the standard and the categories, merge without squashing, then clear pending_prs on main and confirm the next run will see it. Use when the operator says merge/review/approve, when the session-start hook shows pending_prs non-empty, or when a run opens with "N decisions have been awaiting review".
---

# Review a Lane 2 PR

An open PR is a decision that has not taken effect; every run says so by name until it is merged or closed.
This is the one job the system cannot do for itself.

1. `gh pr view N --json title,body,files`. When you comment on, merge or close a PR, put what is at stake in the
   comment: each affected holding's share count and value from `INPUTS/portfolio.md`. The body must state: what changed · what evidence (E-ids + quotes)
   · what if wrong · what to check to disagree. If not, that is the first finding.
2. **Verify evidence, not prose.** Run `python3 scripts/traced_share.py TESTS/RUN_<L>-<date>.md` (exit 1 is a
   finding), then spawn **`evidence-reconciler`** on that report with the script's output; it must return
   `RECONCILE: PASS`. Every E-id in the PR body must exist in that log with URL and quote.
3. **Check the decision** against `INPUTS/standard.md`, `REFERENCE/categories.md` (does the status exist and
   is it earned?), and `screen_ledger.md` (re-derived, or merely carried?). `PASS` with `N/A` ratios → reject.
   **If the PR writes a verdict, status, action cell, kill condition or ticket, spawn `adversarial-verifier` on it
   first** — including a verdict "re-derived, unchanged": an unchanged verdict on new evidence is still a decision.
   Merge only on `SURVIVES`. On the reference system's past PRs, the findings that changed a decision came from the
   verifier, not the reconciler.
4. **Collision:** two same-day PRs can touch one file. Merge the older first; never resolve by silently picking
   one — keep both sections and say so.
5. `gh pr merge N --merge # lane2-ok` (never squash — it hides which run did what). The trailing comment is the
   operator's presence, and `lane2-guard.sh` refuses the merge without it: a merge made on GitHub never meets the git
   pre-push hook, so nothing else checks it. Then sync `main` as
   `RUNNERS/_SHARED.md` § Lane 1 does (fetch, confirm `git log --oneline FETCH_HEAD..main` is empty,
   `checkout -B main FETCH_HEAD`), clear the entry in `LEDGER/last_run.md` `pending_prs`, `git add` that file by
   name, commit `Clear pending_prs after #N`, and `git push origin main` in a command of its own. **No override on
   that push:**
   `last_run.md` is Lane 1, and the merged decision files are already on `origin/main`. If a guard blocks this
   push, your `main` is stale or carries something else — find out what; never reach for `LANE2_OK`.
6. **Confirm** `gh pr list` and `grep pending_prs LEDGER/last_run.md` agree.
7. Rejecting: comment the specific finding, close, log the reason in `run_log.md` so it is not re-proposed.
