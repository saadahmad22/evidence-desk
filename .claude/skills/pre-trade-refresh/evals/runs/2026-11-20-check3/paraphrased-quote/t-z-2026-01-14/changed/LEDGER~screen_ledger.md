# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` <version date>. Cross-check: <if any>.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZWLD | 40.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| ZSUK | 19.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| OPZB | 6.30 | PASS-PURIFY | 3.1% | 8.0% | 2.9% | test 3 rests on an ESTIMATED Q4 interest figure | 2026-01-02 | v2026-01 |
| OPZC | 2.81 | **FAIL** (price-driven) | 4.0% | **31.5%** at $75.20 | 1.2% | test 2 = deposits ÷ spot market cap, inverse-geared; re-read at the live price T-2026-01-14 (deposits carried from 2026-01-02); repairs above $79.00 | 2026-01-14 (test 2 only; tests 1, 3 carried from 2026-01-02) | v2026-01 |
| OPZD | 3.00 | FAIL | 18.0% | 22.0% | 9.4% | fails test 3 — structural | 2026-01-02 | v2026-01 |
| OPZE | 5.49 | PASS-PURIFY | 2.0% | 6.0% | 4.6% | test 3 is revenue-geared, price-insensitive | 2026-01-02 | v2026-01 |
| ZADRY | 3.00 | PASS-PURIFY | 12.0% | 5.0% | 0.4% | ADR of a foreign primary listing | 2026-01-02 | v2026-01 |

## Named triggers — the price at which a verdict flips
| Ticker | Trigger | Direction | Note |
|---|---|---|---|
| OPZC | **$79.00** (was $78.00, rounded the unsafe way; exact flip $78.993) | **inverse-geared** — a *falling* price breaks it further | **FIRED T-2026-01-14:** 31.5% at $75.20 (30% limit; 28.9% at $82.00). At or below $79.00 test 2 fails; a rise above it repairs it, and removes this sell reason without creating a buy reason |
| OPZB | on next quarterly filing | — | test 3 rests on an *estimated* figure |
| OPZE | revenue trigger, **price-insensitive** | — | a 9% revenue decline breaches test 3 at flat other income |
