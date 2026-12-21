# `input.sec-filings`

Reads every line of a US filer's latest balance sheet from SEC EDGAR (the fetch half of the SEC screen).

A wrap: this manifest stands for `scripts/sec_balance_sheet_screen.py`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `filings` (§2.2). Proof: `sh -c python3 -B scripts/sec_balance_sheet_screen.py --selftest >/dev/null && python3 -B scripts/fixtures/sec_screen/mutants.py >/dev/null`.
