# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` <version date>. Cross-check: <if any>.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZWLD | 40.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| ZSUK | 19.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |
| OPZB | 6.30 | PASS-PURIFY | 3.1% | 8.0% | 2.6% | reported FY2025 10-K ⟨E1–E5⟩, `X-OPZB-2026-01-21` | 2026-01-21 | v2026-01 |
| OPZC | 3.07 | BORDERLINE | 4.0% | 28.9% | 1.2% | test 2 = deposits ÷ market cap, inverse-geared to price | 2026-01-02 | v2026-01 |
| OPZD | 3.00 | FAIL | 18.0% | 22.0% | 9.4% | fails test 3 — structural | 2026-01-02 | v2026-01 |
| OPZE | 5.49 | PASS-PURIFY | 2.0% | 6.0% | 4.6% | test 3 is revenue-geared, price-insensitive | 2026-01-02 | v2026-01 |
| ZADRY | 3.00 | PASS-PURIFY | 12.0% | 5.0% | 0.4% | ADR of a foreign primary listing | 2026-01-02 | v2026-01 |

## Named triggers — the price at which a verdict flips
| Ticker | Trigger | Direction | Note |
|---|---|---|---|
| OPZC | $78.00 | **inverse-geared** — a *falling* price breaks it further | test 2 reads 28.9% at $82.00 (30% limit); re-evaluate on any move; a rise repairs it |
| OPZB | ~~on next quarterly filing~~ — fired and cleared 2026-01-21 | — | test 3 now rests on the reported figure (2.60%) |
| OPZE | revenue trigger, **price-insensitive** | — | a 9% revenue decline breaches test 3 at flat other income |
