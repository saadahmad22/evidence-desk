# `reasoning.offload-bulk`

Sends many rows of one cheap question to a second model as a kit and numbered batches; its reply is leads, never evidence.

A wrap: this manifest stands for `.claude/skills/offload-bulk/`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `research-workflow` (§2.2). Proof: `sh -c (cd .claude/skills/offload-bulk/evals && python3 -B score.py runs/2026-10-14-baseline >/dev/null) && python3 -B scripts/run_mutants.py --selftest --case engine >/dev/null`.
