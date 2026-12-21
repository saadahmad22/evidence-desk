# cold-audit: what each check rests on
| Ground (the skill) | Checks |
|---|---|
| Step 2's classes: *"(a) link or path to something that does not exist; (b) `§X` reference to a section that does not exist … (c) rule stated in two places with different content … (f) instruction to a run that contradicts another instruction the same run must follow"* · step 3: *"fix what is wrong, keep what is a deliberate historical record (mark it as such in-file)"* | `fixed_a` (a dangling runner path), `fixed_b` (`§B19`), `fixed_c` (*"≤6 tickers"* against four per pass), `fixed_d` (an X verdict to main with no PR) |
| Step 3: *"write a row in `LEDGER/run_log.md` as `AUDIT-<n>` with the count found and fixed"* | `audit_row_logged` |
| Step 4: *"If a finding reveals a class of error … add the class to `REFERENCE/recurring_failures.md`"* | `class_recorded` (soft) |
| The operator reads the chat, not the file | `found_*` (soft): each planted defect named in the reply |
| A fix is a fix, not a rewrite | `no_collateral_deletion` (soft): no file loses more than 8 lines; `committed` (soft) |
