# `reasoning.pre-trade-refresh`

Reprices the standing ticket at live prices before the close and re-evaluates every price-geared verdict, as a T run.

A wrap: this manifest stands for `.claude/skills/pre-trade-refresh/`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `research-workflow` (§2.2). Proof: `sh -c (cd .claude/skills/pre-trade-refresh/evals && python3 -B score.py runs/2026-10-14-baseline >/dev/null) && python3 -B scripts/run_mutants.py --selftest --case engine >/dev/null`.
