# `setup.hook-leak-guard`

Refuses a push while the tree matches the operator's .leak-patterns, or without that file.

A wrap: this manifest stands for `.claude/hooks/leak-guard.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh leak-guard.sh`.
