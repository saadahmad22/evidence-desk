# `setup.hook-validate-patch`

Refuses a malformed LEDGER/last_run.md compounding patch.

A wrap: this manifest stands for `.claude/hooks/validate-patch.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh validate-patch.sh`.
