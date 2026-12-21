# `reasoning.harness-selftest`

Proves every hook blocks what it must and allows what it must, on this checkout.

A wrap: this manifest stands for `scripts/harness-selftest.sh`, `scripts/harness_case.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `audit` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh --all`.
