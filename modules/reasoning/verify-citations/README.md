# `reasoning.verify-citations`

Re-fetches each cited page and checks its quote is verbatim.

A wrap: this manifest stands for `scripts/verify_citations.py`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `audit` (OQ 10d (a)). Proof: `python3 -B scripts/verify_citations.py --selftest`.
