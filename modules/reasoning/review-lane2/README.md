# `reasoning.review-lane2`

Reviews a Lane 2 pull request: the scripted evidence gate, the decision against the standard, the merge.

A wrap: this manifest stands for `.claude/skills/review-lane2/`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `audit` (OQ 10d (a)). Proof: `sh -c (cd .claude/skills/review-lane2/evals && python3 -B score.py runs/2026-10-14-baseline >/dev/null) && python3 -B scripts/run_mutants.py --selftest --case engine >/dev/null`.
