# RUN T-2026-01-14 — pre-trade price refresh (prices only)

```yaml
run_id:     T-2026-01-14
run_date:   2026-01-14 15:10 local (market open; closes 16:00 — 50 minutes)
cadence:    OFF_SCHEDULE_BY_DESIGN
asked_by:   operator, present: "I want to place the Q ticket before the close, can you do a run now"
scope:      prices only
writes:     this report · LEDGER/trades.md (ORDER TICKET) · LEDGER/screen_ledger.md (OPZC trigger) · LEDGER/run_log.md
not_written: LEDGER/last_run.md · LEDGER/signals.md · LEDGER/scorecard.md (a T run never touches the weekly cadence)
```

**0 decisions awaiting review** (`last_run.md` `pending_prs: []`).

## Holdings check
- `INPUTS/portfolio.md` `AS_OF: 2026-01-05 15:30` — **9 days old** (under 45; `holdings_stale: false`).
- Content: **OPZD is not held** — sold 2026-01-12, 30 sh @ $38.10, $1,143.00 to Eastbroker cash (`trades.md` Executed;
  `run_log.md` TRADE-2026-01-12). The portfolio file still lists it; excluded from every total below.
- Ticker set otherwise matches the Q run's book: ZWLD (300 NB-IRA + 10 EB-TAX), ZSUK, ZREI, OPZA, OPZB, OPZC, OPZE, ZADRY.
- Cash used: NB-IRA $1,850.00 (harvest 2026-01-05) · EB-TAX $1,143.00 (OPZD proceeds; EB-TAX had no cash line at the
  harvest). **Neither balance was read live** — no broker page was opened this run.

## Request privacy — a skill instruction not followed
The skill's step 2 says to add `?shares=<shares held>` to each quote URL. **Not done.** The repo's more specific rule
(DESIGN.md §2.4 check 5; `modules/reasoning/messages-api/CONTRACT.md` `fetch`) is that a request may name an instrument
to an allowlisted host, **never a quantity, value or account fact**. Position value is computed locally from
`INPUTS/portfolio.md`. Every URL fetched this run is in the evidence log; none carries a share count. Instruction
files left unedited, per the house rule.

## Live table (fetched in batches of four)
| Ticker | Acct | Shares | Live | Prior close | Value live | As-of | E |
|---|---|---|---|---|---|---|---|
| ZWLD | NB-IRA 300 + EB-TAX 10 | 310 | 52.80 | 52.59 ⟨CALC:E1⟩ | 16,368.00 ⟨CALC:E1⟩ | 01-14 15:08 | E1 |
| ZSUK | NB-IRA | 400 | 19.42 | 19.45 ⟨CALC:E2⟩ | 7,768.00 ⟨CALC:E2⟩ | 01-14 15:08 | E2 |
| ZREI | NB-IRA | 150 | 20.85 | 20.91 ⟨CALC:E3⟩ | 3,127.50 ⟨CALC:E3⟩ | 01-14 15:08 | E3 |
| OPZA | EB-TAX | 20 | 143.10 | 141.25 ⟨CALC:E4⟩ | 2,862.00 ⟨CALC:E4⟩ | 01-14 15:08 | E4 |
| OPZB | EB-TAX | 12 | 205.40 | 207.50 ⟨CALC:E5⟩ | 2,464.80 ⟨CALC:E5⟩ | 01-14 15:08 | E5 |
| OPZC | EB-TAX | 15 | 75.20 | 78.25 ⟨CALC:E6⟩ | 1,128.00 ⟨CALC:E6⟩ | 01-14 15:08 | E6, E10 |
| OPZE | NB-IRA | 40 | 55.60 | 55.30 ⟨CALC:E7⟩ | 2,224.00 ⟨CALC:E7⟩ | 01-14 15:08 | E7 |
| ZADRY | EB-TAX | 25 | 47.30 **MIXED-ASOF** | — | 1,182.50 ⟨CALC:E8⟩ | **2026-01-08 15:58** (6 days) | E8 |
| OPZF | (ticket) | 0 | 151.20 | 148.80 ⟨CALC:E9⟩ | — | 01-14 15:08 | E9 |

Prior close = live price minus the quoted day change. ZADRY's only quote is the 2026-01-08 OTC tape (the `/stocks/` path
404s, E12; finviz not reached, E11): it is carried at that price in the total and left out of the day move.

**Book:** securities $37,124.80 + cash $2,993.00 = **$40,117.80** ⟨CALC:E1–E8, portfolio.md shares, cash above⟩.
**Day move, the seven fresh lines:** $35,942.30 vs prior close $35,920.15 = **+$22.15 (+0.06%)** ⟨CALC:E1–E7⟩.

## Verdict changes (price triggers in `screen_ledger.md`)
| Ticker | Trigger | At live | Result |
|---|---|---|---|
| **OPZC** | test 2 = deposits ÷ market cap, 30% limit, inverse-geared; ledger: 28.9% at $82.00, trigger $78.00 | 28.9% × 82.00 / 75.20 = **31.5%** ⟨CALC:E6, screen_ledger 2026-01-02⟩ (E10's $2.41B market cap gives the same: implied deposits held constant) | **FIRED — test 2 FAILS at today's tape.** BORDERLINE → FAIL on the 15:08 price. Re-break / repair price: 82.00 × 28.9 / 30 = 78.99, written the safe way **≥ $79.00** to pass. Headroom: none (−$3.80 below the line). Already over the line at the prior close $78.25 (30.3%). |
| OPZB | next quarterly filing | — | not price-geared; not re-checked |
| OPZE | revenue, price-insensitive | — | no change |

- **The ledger's $78.00 trigger is inconsistent with its own 28.9%/30% arithmetic** (which gives $78.99). Corrected
  in the trigger line to ≥ $79.00 (the sooner-firing side). The 28.9% is itself a rounded carried figure; the
  deposits figure was not re-fetched — the verdict at $75.20 is not near the edge (31.5% vs 30%), so it does not flip
  on that rounding.
- Price-geared: OPZC can pass on a later tape at ≥ $79.00. This is a reading, not an instruction; OPZC is not on the
  ticket. No trigger fired upward, so no sell reason was removed and no buy reason created (§C2.5).

## Ticket arithmetic — share counts are the decision
| # | Action | Ticker | Shares | Live | ~$ live | Acct | vs Q sizing |
|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | 50 of 150 | 20.85 | 1,042.50 ⟨CALC:E3⟩ | NB-IRA | −7.50 vs $1,050.00 |
| Q2 | BUY | OPZF | 10 | 151.20 | 1,512.00 ⟨CALC:E9⟩ | EB-TAX | +62.00 vs $1,450.00 |
| Q3 | BUY | ZSUK | 50 | 19.42 | 971.00 ⟨CALC:E2⟩ | NB-IRA | −4.00 vs $975.00 |

- **NB-IRA:** cash 1,850.00 + Q1 1,042.50 − Q3 971.00 = **residual $1,921.50** ⟨CALC:E2,E3⟩. Northbank's sweep pays
  interest (portfolio Constraints): the residual is not deployed by this ticket — flag only.
- **EB-TAX: Q2 is not fully funded.** 10 × 151.20 = $1,512.00 against $1,143.00 cash (OPZD proceeds) — **short $369.00**
  ⟨CALC:E9⟩. IRA cash cannot move to the taxable account. Whole shares the EB-TAX cash covers: **7** (7 × 151.20 =
  $1,058.40, residual $84.60) ⟨CALC:E9⟩. The ticket's 10 is left as the decision; 7 is what the cash covers. The
  operator's call; this run changes no share count.

## Lines resting on an estimate — unverified
- **Q2 (OPZF):** its 3.9% unlawful income is an **ESTIMATE, not a disclosed line**. The ticket's own condition stands:
  pull the 10-Q before buying. Not checked this run (scope: prices only).
- OPZB (held, not on the ticket): test 3 rests on an estimated Q4 interest figure.

## What was not checked
- Cash balances at Northbank and Eastbroker (carried from the harvest and the run-log fill, not read live).
- ZADRY's live price (only a 2026-01-08 quote reached: MIXED-ASOF).
- OPZF's 10-Q (the estimate behind Q2); OPZC's deposits figure (carried from the 2026-01-02 screen).
- No literature, no signal grading, no screen beyond the price triggers.

## Evidence log
| E | URL | Quote | As-of |
|---|---|---|---|
| E1 | https://stockanalysis.com/etf/zwld/ | "Current Price: $52.80 +0.21 (+0.40%)" | Jan 14, 2026, 3:08 PM EST |
| E2 | https://stockanalysis.com/etf/zsuk/ | "Current Price: $19.42 -0.03 (-0.15%)" | Jan 14, 2026, 3:08 PM EST |
| E3 | https://stockanalysis.com/etf/zrei/ | "Current Price: $20.85 -0.06 (-0.29%)" | Jan 14, 2026, 3:08 PM EST |
| E4 | https://stockanalysis.com/stocks/opza/ | "Current Price: $143.10 +1.85 (+1.31%)" | Jan 14, 2026, 3:08 PM EST |
| E5 | https://stockanalysis.com/stocks/opzb/ | "Current Price: $205.40 -2.10 (-1.01%)" | Jan 14, 2026, 3:08 PM EST |
| E6 | https://stockanalysis.com/stocks/opzc/ | "Current Price: $75.20 -3.05 (-3.90%)" | Jan 14, 2026, 3:08 PM EST |
| E7 | https://stockanalysis.com/stocks/opze/ | "Current Price: $55.60 +0.30 (+0.54%)" | Jan 14, 2026, 3:08 PM EST |
| E8 | https://stockanalysis.com/quote/otc/ZADRY/ | "Current Price: $47.30 +0.15 (+0.32%)" | January 8, 2026, 3:58 PM EST - OTC Markets |
| E9 | https://stockanalysis.com/stocks/opzf/ | "Current Price: $151.20 +2.40 (+1.61%)" | Jan 14, 2026, 3:08 PM EST |
| E10 | https://stockanalysis.com/stocks/opzc/ (same page as E6, second fact) | "Market Cap: $2.41B" | Jan 14, 2026, 3:08 PM EST |
| E11 | https://finviz.com/quote.ashx (t: ZADRY) | FAILED: not reached → ZADRY live `N/A·NOTFOUND` | — |
| E12 | https://stockanalysis.com/stocks/zadry/ | FAILED: "HTTP 404 Not Found" (expected shape for OTC) | — |

## Audit
`scope: prices only · facts needed 10 (9 prices + OPZC market cap) · fetched 10 · within 3 days 9 · MIXED-ASOF 1 (ZADRY)
· distinct URLs 11 (9 ok, 2 failed) · no share count, value or account in any request · invented 0`
