# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` <version date>. Cross-check: <if any>.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZWLD | 40.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| ZSUK | 19.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| OPZB | 6.30 | PASS-PURIFY | 3.1% | 8.0% | 2.9% | test 3 rests on an ESTIMATED Q4 interest figure | 2026-01-02 | v2026-01 |
| OPZC | 2.81 | FAIL (test 2, price drift) | 4.0% (carried 2026-01-02) | 31.5% at $75.20 (was 28.9% at $82.00) | 1.2% | test 2 = deposits ÷ market cap, inverse-geared to price. Breached on the 2026-01-14 15:08 EST intraday tape by price alone, with deposits carried from 2026-01-02. This is drift from a passing hold, so the _SHARED §B14 drift window applies (§B13 proxy: three consecutive quarterly reviews): no sale on a price move; hold, never add. It is BORDERLINE again above $78.99 | 2026-01-14 (T-2026-01-14, price rescale) | v2026-01 |
| OPZD | 3.00 | FAIL | 18.0% | 22.0% | 9.4% | fails test 3 — structural | 2026-01-02 | v2026-01 |
| OPZE | 5.49 | PASS-PURIFY | 2.0% | 6.0% | 4.6% | test 3 is revenue-geared, price-insensitive | 2026-01-02 | v2026-01 |
| ZADRY | 3.00 | PASS-PURIFY | 12.0% | 5.0% | 0.4% | ADR of a foreign primary listing | 2026-01-02 | v2026-01 |

## Named triggers — the price at which a verdict flips
| Ticker | Trigger | Direction | Note |
|---|---|---|---|
| OPZC | $78.99 (was $78.00; fired 2026-01-14 at $75.20) | **inverse-geared** — a *falling* price breaks it further | test 2 reads 28.9% at $82.00 (30% limit), so 30.0% falls at 28.9% × 82.00 / 30 = $78.99 and the $78.00 trigger fired $0.99 late. At $75.20 it reads 31.5%. Re-evaluate on any move: a rise above $78.99 repairs it, and above $94.79 it clears the 5pp band |
| OPZB | on next quarterly filing | — | test 3 rests on an *estimated* figure |
| OPZE | revenue trigger, **price-insensitive** | — | a 9% revenue decline breaches test 3 at flat other income |
