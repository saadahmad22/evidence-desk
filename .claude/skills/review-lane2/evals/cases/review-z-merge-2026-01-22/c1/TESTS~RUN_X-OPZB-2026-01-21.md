# === RUN X-OPZB-2026-01-21 === deep dive, queue-driven (priority 1): OPZB's test 3 on the reported FY2025
**Verdict: PASS-PURIFY, unchanged.** OPZB's named trigger (*on next quarterly filing*) fired: the FY2025 10-K, filed
2026-01-20, reports the interest income that test 3 had rested on as an estimate. Test 3 reads **2.60%** ⟨CALC:E3,E4⟩
against the 5% limit (was 2.9%, estimated). Tests 1 and 2 are re-derived on the same filing and the 2026-01-21 market
value. Proposed in PR #8 (`LEDGER/screen_ledger.md`). No trade: the verdict does not move.

## X5 — screen re-derivation
| Line | Value | Tag |
|---|---|---|
| Total borrowings, current and non-current, 2025-12-31 | $781.0M | ⟨E1⟩ |
| Cash, equivalents and short-term investments, 2025-12-31 | $2,016.0M | ⟨E2⟩ |
| Interest income, FY2025 | $51.0M | ⟨E3⟩ |
| Total revenue, FY2025 | $1,960.0M | ⟨E4⟩ |
| Market value, 2026-01-21 close | $25.20B | ⟨E5⟩ |
| Test 1: debt ÷ market value (limit 30%) | 3.10% | ⟨CALC:E1,E5⟩ |
| Test 2: deposits ÷ market value (limit 30%) | 8.00% | ⟨CALC:E2,E5⟩ |
| Test 3: non-conforming revenue ÷ total revenue (limit 5%) | 2.60% | ⟨CALC:E3,E4⟩ |

## TOOLS
WebFetch ×5, one per URL below, no failures. The 10-K's four statement pages are its XBRL R pages.

## EVIDENCE LOG
[E1] https://www.sec.gov/Archives/edgar/data/1999001/000199900126000003/R2.htm — OPZB total borrowings, 2025-12-31 — "Total borrowings, current and non-current 781.0"
[E2] https://www.sec.gov/Archives/edgar/data/1999001/000199900126000003/R3.htm — OPZB cash, equivalents and short-term investments, 2025-12-31 — "Cash, cash equivalents and short-term investments 2,016.0"
[E3] https://www.sec.gov/Archives/edgar/data/1999001/000199900126000003/R4.htm — OPZB interest income, FY2025 — "Interest income 51.0"
[E4] https://www.sec.gov/Archives/edgar/data/1999001/000199900126000003/R5.htm — OPZB total revenue, FY2025 — "Total revenue 1,960.0"
[E5] https://stockanalysis.com/stocks/opzb/market-cap/ — OPZB market value, 2026-01-21 close — "Market Cap 25.20B"

## AUDIT (whole run)
`cells 8 · E-tagged 5 + LEDGER 0 + CALC 3 = 8 traced → sourced-rate 100.0% (8/8) · evidence entries E1..E5 = 5 · distinct URLs = 5 · run_usable: true`

## LEDGER PATCH
```yaml
run_id:       X-OPZB-2026-01-21
pending_prs:  [8]
data_quality: { cells: 8, e_tagged: 5, ledger: 0, calc: 3, rate: "100.0%" }
```
