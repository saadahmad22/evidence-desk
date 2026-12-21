# `setup.hook-lane2-guard`

Refuses a push of Lane 2 files to main without the human override (both halves).

A wrap: this manifest stands for `.claude/hooks/lane2-guard.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh lane2-guard.sh`.
