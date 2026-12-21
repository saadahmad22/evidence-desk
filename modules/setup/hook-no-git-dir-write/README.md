# `setup.hook-no-git-dir-write`

Refuses a write into a git directory (hooks, config), however its path is spelled.

A wrap: this manifest stands for `.claude/hooks/no-git-dir-write.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh no-git-dir-write.sh`.
