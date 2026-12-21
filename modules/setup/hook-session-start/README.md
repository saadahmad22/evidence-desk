# `setup.hook-session-start`

At session start, installs the git pre-push hook and prints what needs a human.

A wrap: this manifest stands for `.claude/hooks/session-start.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh session-start.sh`.
