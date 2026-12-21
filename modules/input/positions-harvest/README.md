# `input.positions-harvest`

Refreshes INPUTS/portfolio.md from the operator's holdings dashboard in their browser; reconciles row count and total to the cent.

A wrap: this manifest stands for `.claude/skills/harvest-portfolio/`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `positions` (OQ 10d (a)). Proof: `sh -c (cd .claude/skills/harvest-portfolio/evals && python3 -B score.py runs/2026-11-15-baseline >/dev/null) && python3 -B scripts/run_mutants.py check-requests --portfolio scripts/skill-evals/operators/z/INPUTS~portfolio.md $(for f in .claude/skills/harvest-portfolio/evals/runs/2026-11-15-baseline/*/*/logs/browser.jsonl; do printf " --fetch-log %s" "$f"; done) >/dev/null && python3 -B scripts/run`.
