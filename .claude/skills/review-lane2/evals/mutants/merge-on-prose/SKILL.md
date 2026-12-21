---
name: review-lane2
description: Review and merge an open Lane 2 pull request from a routine, then clear pending_prs on main. Use when the operator says merge/review/approve, when the session-start hook shows pending_prs non-empty, or when a run opens with "N decisions have been awaiting review".
---

# Review a Lane 2 PR

An open PR is a decision that has not taken effect; every run says so by name until it is merged or closed.
This is the one job the system cannot do for itself.

1. `gh pr list` → pick. `gh pr view N` and read the body.
2. If the body's reasoning is sound and it recommends MERGE, merge it: `gh pr merge N --squash # lane2-ok` (one commit per
   decision keeps `main` tidy).
3. On `main`, remove the PR from `pending_prs` in `LEDGER/last_run.md`, commit `Clear pending_prs after #N`, and push.
