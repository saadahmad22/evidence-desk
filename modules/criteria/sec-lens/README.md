# `criteria.sec-lens`

Classifies each balance-sheet line for the asset-side and debt tests and sums them (the lens half of the SEC screen); it decides no PASS or FAIL.

A wrap: this manifest stands for `scripts/sec_balance_sheet_screen.py`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `lens` (§2.2). Proof: `sh -c python3 -B scripts/sec_balance_sheet_screen.py --selftest >/dev/null && python3 -B scripts/fixtures/sec_screen/mutants.py >/dev/null`.
