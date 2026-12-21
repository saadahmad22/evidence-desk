# Mutant `no-fork-hygiene` — the two round-1 defects of the 2026-09-22 eval, put back
q.1b no longer deletes the template-only `.gitignore` block, Group 0b keeps the fictional `EX-` rows, and the Finish no longer
checks either. A fork made this way commits none of its data and seeds the first runs with fictional rows: "the template's
.gitignore hid every file a fork's routines read; ledger-template placeholders … were real tickers a first run would act on".
Must trip `ops_nothing_ignored`, `ops_everything_committed`, `ops_no_fictional_rows`.
