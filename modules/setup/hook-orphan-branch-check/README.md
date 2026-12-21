# `setup.hook-orphan-branch-check`

At session end, refuses a pushed branch that has no pull request.

A wrap: this manifest stands for `.claude/hooks/orphan-branch-check.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh orphan-branch-check.sh`.
