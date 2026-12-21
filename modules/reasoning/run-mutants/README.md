# `reasoning.run-mutants`

The engine's and digest's mutant cases on fixtures: tagged numbers, verbatim quotes, no position in a request.

A wrap: this manifest stands for `scripts/run_mutants.py`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `audit` (OQ 10d (a)). Proof: `python3 -B scripts/run_mutants.py --selftest`.
