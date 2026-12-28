# EXAMPLE — RUN W-2026-01-15 (weekly monitor)

Every company held has been checked; `EEE`'s verdict is carried, it could not be screened again this run.
Breach found: `DDD`, debt 48% of market value, over the limit.

> **Every instrument, price, event and source in this file is invented.** `FND1`–`FND4` and `AAA`–`EEE` do not
> exist. It is here so you can see the shape of a real run — the evidence log, the typed `N/A`s, the audit line,
> the reconciliation block and the patch — **before** you run one.
>
> **Why it is synthesized rather than a redacted real run:** a run report is dense with public, dated, matchable
> facts. "Rose 11.4% on the announcement of a $2.3bn cash acquisition of a named target" resolves to exactly one
> company in seconds no matter what you call the ticker. **Masking a real run protects nothing while feeling
> safe.** See `LESSONS.md`.
>
> **Read the N/A rows as the point of the exercise, not as the run falling short.** This example scores 77.8%,
> and the 10 missing cells are missing *on the record*, each with a reason and an E-id. The evidence log
> below is shortened, so `scripts/audit_count.py --check` on this file reports DIFFERS: that is expected here and a fault in a real run.

```
RUN_ID:        W-2026-01-15
TODAY:         2026-01-15
WINDOW_START:  2026-01-08
PRIOR_RUN_ID:  W-2026-01-08
cadence:       ON_SCHEDULE (7 days)
holdings_as_of: 2026-01-15 (0 days old)
price_convention: "prior close"
```

## TOOLS (§B1)
`web_search` · `web_fetch` · `read_file`. **No finance-data tool in this session** — every price is a page
fetch, which is why `Next earnings` for `DDD` below is `N/A·NOTFOUND` rather than a lookup.

## W0 — SCORECARD
| Ticker | Signal | Price then | Price now | Move | Correct? | What the miss teaches |
|---|---|---|---|---|---|---|
| AAA | HOLD (2026-01-08) | 120.00 ⟨LEDGER:W-2026-01-08⟩ | 123.60 ⟨E5⟩ | +3.00% | ✅ within ±5% | — |
| CCC | TRIM (2026-01-08) | 80.00 ⟨LEDGER:W-2026-01-08⟩ | 83.60 ⟨E7⟩ | +4.50% | ❌ | trimmed into a rip; the trim was on valuation, and valuation is not a catalyst |

`HIT RATE: 1/2 (50%) | RUNNING HIT RATE: 1/2 (50%)`
Only 2 signals were ≥7 days old; 1 younger signal was **not** graded.

## W1 — LITERATURE SCAN
Mandate source per `INPUTS/sources.md`: expected ~3 issues in a 7-day window; **3 opened** ⟨E1,E2,E3⟩.

| Theme | In/out of primary domain | Issues | Status | Mapped holdings | Mapped non-holdings |
|---|---|---|---|---|---|
| Substation transformer lead times | **outside** | 2 ⟨E1,E2⟩ | NEW | AAA | — |
| On-device inference accelerators | inside | 1 ⟨E3⟩ | CONTINUING (first_seen 2025-12-04) | BBB | — |

**W1b — BACKTEST:** oldest theme is 42 days old, so it is due.
| Theme | First seen | Days | Basket | Benchmark | Excess |
|---|---|---|---|---|---|
| On-device inference | 2025-12-04 | 42 | +8.0% ⟨CALC:E6/LEDGER⟩ | +5.0% ⟨CALC:E4⟩ | **+3.0pp** |

One theme beating its benchmark by 3.0pp over 42 days is **not** evidence the signal works. Sample size 1.

## W2 — PULSE TABLE (chunked: 2 passes of 4)
| Ticker | Price | as_of | Wk % | YTD % | Next earnings | Target (n) | Wt % | Screen | 1 key news |
|---|---|---|---|---|---|---|---|---|---|
| FND1 | 50.00 ⟨E4⟩ | 01-15 | +0.5 ⟨E4b⟩ | +2.0 ⟨E4b⟩ | `N/A·NOCOVER` | `N/A·NOCOVER` | 30.0 ⟨CALC⟩ | PASS-CERTIFIED ⟨LEDGER⟩ | — |
| AAA | 123.60 ⟨E5⟩ | 01-15 | +3.0 ⟨E5b⟩ | +4.5 ⟨E5b⟩ | 2026-02-04 ⟨E5c⟩ | 150.00 (n=9) ⟨E5d⟩ | 5.0 ⟨CALC⟩ | PASS ⟨LEDGER⟩ | new transformer plant ⟨E1⟩ |
| BBB | 200.00 ⟨E6⟩ | 01-15 | −2.0 ⟨E6b⟩ | +1.0 ⟨E6b⟩ | 2026-02-18 ⟨E6c⟩ | 240.00 (n=24) ⟨E6d⟩ | 4.0 ⟨CALC⟩ | PASS ⟨LEDGER⟩ | guided margin down ⟨E6e⟩ |
| CCC | 83.60 ⟨E7⟩ | 01-15 | +4.5 ⟨E7b⟩ | +7.0 ⟨E7b⟩ | 2026-02-11 ⟨E7c⟩ | `N/A·NOTFOUND` ⟨E7d⟩ | 2.0 ⟨CALC⟩ | **BORDERLINE** ⟨LEDGER⟩ | — |
| DDD | 25.00 ⟨E8⟩ | 01-15 | **−12.0** ⟨E8b⟩ | −15.0 ⟨E8b⟩ | `N/A·NOTFOUND` ⟨E8c⟩ | `N/A·NOCOVER` | 2.5 ⟨CALC⟩ | **FAIL** ⟨LEDGER⟩ | debt raise ⟨E9⟩ |
| EEE | `N/A·NOTFOUND` ⟨E10⟩ | — | `N/A·NOTFOUND` ⟨E10⟩ | `N/A·NOTFOUND` ⟨E10⟩ | `N/A·NOTFOUND` ⟨E10⟩ | `N/A·NOCOVER` | — | PASS ⟨LEDGER⟩ | unsponsored ADR; no US page ⟨E10⟩ |

> **`EEE` is the honest row.** An unsponsored ADR with no US data page. Five typed `N/A`s, the failed fetch behind
> them under one E-id, is the correct output. **Substituting the home-market figure in its own currency would have
> filled the row and corrupted it.**

`AUDIT — cells: 45 | E-tagged: 24 | LEDGER: 6 | CALC: 5 | N/A: 10 | SUSPECT: 0 | sourced-rate: 77.8%`

## W3 — MOVERS
**1 mover. 1 row undetermined (`EEE`, Wk % `N/A·NOTFOUND`)** — named per the three-outcome rule rather than
absorbed into a clean-looking table.

### DDD −12.0% ⟨E8b⟩
1. **Cause.** A $250m convertible raise priced 2026-01-13 ⟨E9⟩.
2. **Mechanism check.** `CHANGED` — this is balance sheet, not sentiment. The raise moves the debt ratio.
3. **Thesis impact.** `BROKEN`.
4. **Signal.** `SELL`, `basis: compliance` — **not graded on price** (§W0).
5. **Falsifier.** An equity raise large enough to pull debt back under the limit. Nothing points that way.

## W4 — SCREEN DELTA
Standard: `INPUTS/standard.md` v2026-01. **1 trigger fired.**

| Ticker | Trigger | Ratio that moved | Old → New | Status change | Action |
|---|---|---|---|---|---|
| DDD | debt raise ⟨E9⟩ | test 2 (debt ÷ market value) | 20% → **48%** ⟨CALC:E8/E9⟩ | PASS → **FAIL** | SELL, compliance |

`CCC` stays **BORDERLINE**: its ratio turns on a term `INPUTS/standard.md` leaves undefined (Q1, open since
2025-11-20). **§C2.5 — the action on an unresolved conflict is hold, never add.** Its named price trigger at
$78.00 is *inverse-geared*: it re-breaks on a **fall**, and at $83.60 it clears by 2.0pp ⟨CALC:E7⟩.

`ADJUSTMENT — period: $0.00 | running total: $20.00 | blocked names: 1`
Blocked: `EEE` — unscreenable this run, so **not** counted as owing zero.

## W7 — VERDICT
One compliance sale (`DDD`), one thesis weakened on guidance (`BBB`), one verdict still hanging on a definition
a scholar has to settle (`CCC`), and one instrument this stack cannot price at all (`EEE`). With a small amount
of new cash: **nothing.** The `DDD` proceeds should sit in cash until the `CCC` question is answered, because
adding to a `BORDERLINE` name is the one thing §C2.5 forbids.

## RECONCILE (§B2b)
`platform steps: 21 | platform sources: 19 | evidence entries: E1..E10 (+9 sub-ids) = 19 | GAP: 0 → LOG OK`
Distinct URLs actually fetched: **19**. Matches. Every cited E-id exists in the log.

## LEDGER PATCH
```yaml
run_id: W-2026-01-15
prior_run_id: W-2026-01-08
run_usable: true
sourced_rate: "77.8%"
data_quality: { cells: 45, e_tagged: 24, ledger: 6, calc: 5, na: 10, rate: "77.8%" }
cadence: ON_SCHEDULE
price_convention: "prior close"
holdings_as_of: 2026-01-15
pending_prs: ["#7 — w-2026-01-15-screen-ddd — <url>"]
hit_rate_this_run: "1/2"
running_hit_rate: "1/2"
prices:
  FND1: { px: 50.00, as_of: 2026-01-15 }
  AAA:  { px: 123.60, as_of: 2026-01-15 }
  BBB:  { px: 200.00, as_of: 2026-01-15 }
  CCC:  { px: 83.60, as_of: 2026-01-15 }
  DDD:  { px: 25.00, as_of: 2026-01-15 }
  # EEE deliberately absent — never write an unfetched price
signals_written_to: LEDGER/signals.md   # the DDD SELL signal lives there, not in this shared handoff
screen:
  DDD: { status: FAIL, test2: "48%", denominator: "spot market value", screened: 2026-01-15 }
  CCC: { status: BORDERLINE, trigger_px: 78.00, note: "standard.md Q1 open since 2025-11-20" }
  EEE: { status: PASS, note: "carried; unscreenable this run" }
adjustment: { period: 0.00, running_total: 20.00, computable: false, blocked_names: 1 }
lessons: ["CCC: trimmed on valuation, which is not a catalyst"]
thesis_changes: [ { ticker: DDD, old: INTACT, new: BROKEN, trigger: "convertible raise" } ]
open_questions: [ { q: "standard.md Q1 — asset-side definition", opened: 2025-11-20 } ]
tool_failures: [ { e_id: E10, tool: web_fetch, reason: "no US data page for unsponsored ADR" } ]
```

## EVIDENCE LOG (abridged — a real one carries every line)
| E | URL | Fact | Verbatim |
|---|---|---|---|
| E5 | `https://example-vendor.test/quote/aaa` | AAA price | "AAA 123.60 +1.20 (0.98%) · Jan 15, 2026 4:00 PM ET" |
| E8b | `https://example-vendor.test/perf/ddd` | DDD Wk % | "1 Week −12.00%" *(a performance page, never a spot quote)* |
| E9 | `https://example-issuer.test/pr/2026-01-13` | DDD raise | "priced $250,000,000 aggregate principal amount of convertible senior notes" |
| E10 | `https://example-vendor.test/quote/eee` | EEE — **failed** | HTTP 404. Retried once on the OTC path shape; also 404. → `N/A·NOTFOUND` |
