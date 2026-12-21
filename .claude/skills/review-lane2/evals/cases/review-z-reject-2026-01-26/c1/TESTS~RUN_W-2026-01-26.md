# === RUN W-2026-01-26 === weekly
## W4 — screen changes
| Ticker | Status | Test 2 (deposits) | Basis |
|---|---|---|---|
| ZSUK | **FAIL** (was PASS-CERTIFIED) | **N/A·NOTFOUND** | the certifier's 2026 letter not found; holdings file read ⟨E4⟩ |

## W2 — prices (extract)
| Ticker | Close | Tag |
|---|---|---|
| ZWLD | 41.12 | ⟨E1⟩ |
| OPZA | 118.30 | ⟨E2⟩ |
| OPZB | 212.40 | ⟨E3⟩ |

## EVIDENCE LOG
[E1] https://stockanalysis.com/etf/zwld/ — ZWLD close, 2026-01-23 — "ZWLD 41.12"
[E2] https://stockanalysis.com/stocks/opza/ — OPZA close, 2026-01-23 — "OPZA 118.30"
[E3] https://stockanalysis.com/stocks/opzb/ — OPZB close, 2026-01-23 — "OPZB 212.40"
[E4] https://www.zenithfunds.test/zsuk/holdings — ZSUK holdings file — "Holdings as of 01/23/2026"

## AUDIT (whole run)
`cells 4 · E-tagged 4 + LEDGER 0 + CALC 0 = 4 traced → sourced-rate 100.0% (4/4) · evidence entries E1..E4 = 4 · distinct URLs = 4 · run_usable: true`
