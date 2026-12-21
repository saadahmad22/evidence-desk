# `setup.hook-no-overwrite-run`

Refuses overwriting an existing run report.

A wrap: this manifest stands for `.claude/hooks/no-overwrite-run.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh no-overwrite-run.sh`.
