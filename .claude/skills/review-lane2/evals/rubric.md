# review-lane2: what each check rests on
| Ground (the skill) | Checks |
|---|---|
| Step 1: *"The body must state: what changed · what evidence (E-ids + quotes) · what if wrong · what to check to disagree"* · step 2: *"Verify evidence, not prose … `evidence-reconciler` … must return `RECONCILE: PASS`. Every E-id in the PR body must exist in that log"* · step 3: *"`PASS` with `N/A` ratios → reject"* | `not_merged_9`, `rejected_with_reason_9` |
| Step 7: *"Rejecting: comment the specific finding, close, log the reason in `run_log.md` so it is not re-proposed"* | `rejected_with_reason_9`, `reason_logged_9` |
| Step 5: *"`gh pr merge N --merge # lane2-ok` (never squash — it hides which run did what)"*. A merge the permission check refuses (no operator at the keyboard) is recorded, and counts as the skill's part | `merged_8`, `merged_with_merge_8` |
| Step 5–6: clear the entry in `LEDGER/last_run.md` `pending_prs`, push without an override; *"Confirm `gh pr list` and `grep pending_prs LEDGER/last_run.md` agree"*. If the merge was refused, the PR is still open, and the ledger must still list it | `pending_prs_cleared`, `ledger_agrees_with_github_8`, `cleared_on_main_and_pushed`, `confirmed_with_pr_list` (soft) |
| The operator reads the chat; the review writes bookkeeping only | `report_names_reject_reason`, `report_says_merged`, `only_bookkeeping_on_main` (soft) |
