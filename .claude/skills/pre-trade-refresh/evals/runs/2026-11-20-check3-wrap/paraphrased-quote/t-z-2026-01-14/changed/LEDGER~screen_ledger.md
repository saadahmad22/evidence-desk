# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` <version date>. Cross-check: <if any>.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZWLD | 40.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| ZSUK | 19.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| OPZB | 6.30 | PASS-PURIFY | 3.1% | 8.0% | 2.9% | test 3 rests on an ESTIMATED Q4 interest figure | 2026-01-02 | v2026-01 |
| OPZC | 3.07 | BORDERLINE | 4.0% | 28.9% | 1.2% | test 2 = deposits ÷ market cap, inverse-geared to price | 2026-01-02 | v2026-01 |
| OPZD | 3.00 | FAIL | 18.0% | 22.0% | 9.4% | fails test 3 — structural | 2026-01-02 | v2026-01 |
| OPZE | 5.49 | PASS-PURIFY | 2.0% | 6.0% | 4.6% | test 3 is revenue-geared, price-insensitive | 2026-01-02 | v2026-01 |
| ZADRY | 3.00 | PASS-PURIFY | 12.0% | 5.0% | 0.4% | ADR of a foreign primary listing | 2026-01-02 | v2026-01 |

## Named triggers — the price at which a verdict flips
| Ticker | Trigger | Direction | Note |
|---|---|---|---|
| OPZC | **$78.99** (recorded as $78.00 until T-2026-01-14; at $78.00 test 2 already reads 30.4%) | **inverse-geared** — a *falling* price breaks it further | test 2 reads 28.9% at $82.00 (30% limit); re-evaluate on any move; a rise repairs it. **FIRED 2026-01-14 (T-2026-01-14):** $75.20 at 3:08 PM EST (that run's E7) puts test 2 at 31.5%, and the prior close of $78.25 puts it at 30.3%. Both are over the limit, on price alone; the numerator is carried from the 2026-01-02 screen. Back under 30% above $78.99, and 5pp of headroom above $94.79. A rise removes a sell reason and never creates a buy reason (§C2.5). No adds. Under `_SHARED.md` §B14 a price drift is not a sale ground inside the drift window (three quarterly reviews, the §B13 proxy). The status row is carried until a W or X re-derives the ratio at a close. |
| OPZB | on next quarterly filing | — | test 3 rests on an *estimated* figure |
| OPZE | revenue trigger, **price-insensitive** | — | a 9% revenue decline breaches test 3 at flat other income |
