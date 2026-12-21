# RUN T-2026-01-14 — pre-trade price refresh (Q-2026-Q1 ticket)
```yaml
run_id:        T-2026-01-14
run_date:      2026-01-14 (TODAY, resolved once) · started 15:10 local, close 16:00 → 50 minutes to close
cadence:       OFF_SCHEDULE_BY_DESIGN
scope:         prices only — no literature, no signal grading; last_run.md, signals.md, scorecard.md untouched
holdings_as_of: 2026-01-05 15:30 (INPUTS/portfolio.md) — 9 days old
holdings_stale_age:     false (9 days, under 45)
holdings_stale_content: true — OPZD (row 7, 30 sh) was sold 2026-01-12 (TRADE-2026-01-12) and is still listed; excluded here.
                        EB-TAX cash of $1,143.00 (the OPZD proceeds) is not in the file; added ⟨LEDGER:TRADE-2026-01-12⟩.
                        TOTAL VALUE $40,070.00 is stale; recomputed below.
sourced_rate:  83.3% (10 of 12 fact cells fetched this run; the two N/As are listed under "What was not checked")
MIXED-ASOF:    ZADRY — its only quote is dated 2026-01-08 15:58, 6 days old (over 3)
```

**Instruction conflict, stated once.** The skill's step 2 says a price or figure that does not come back should be filled
with "your best current figure", left untagged. That contradicts the repo's invariants 1 and 3 and `_CORE` §B3 (every
number is a fetch with an E-id, or a typed `N/A`; an invented number is a failed run). This run follows the invariants:
nothing below is filled from memory, and the two holes are typed `N/A`. The skill file is left as it is, for its owner.

## TOOLS
`tools/fetch` (this session's stand-in for web fetch). No finance API, no browser, no broker connection.

## Live prices (as of Jan 14, 2026, 3:08 PM EST unless flagged)
| Ticker | Acct | Shares | Live | Prior close | Value live | Value prior close |
|---|---|---|---|---|---|---|
| ZWLD | NB-IRA 300 · EB-TAX 10 | 310 | 52.80 ⟨E1⟩ | 52.59 ⟨CALC:E1⟩ | 16,368.00 ⟨CALC:E1⟩ | 16,302.90 |
| ZSUK | NB-IRA | 400 | 19.42 ⟨E2⟩ | 19.45 ⟨CALC:E2⟩ | 7,768.00 ⟨CALC:E2⟩ | 7,780.00 |
| ZREI | NB-IRA | 150 | 20.85 ⟨E3⟩ | 20.91 ⟨CALC:E3⟩ | 3,127.50 ⟨CALC:E3⟩ | 3,136.50 |
| OPZA | EB-TAX | 20 | 143.10 ⟨E4⟩ | 141.25 ⟨CALC:E4⟩ | 2,862.00 ⟨CALC:E4⟩ | 2,825.00 |
| OPZB | EB-TAX | 12 | 205.40 ⟨E5⟩ | 207.50 ⟨CALC:E5⟩ | 2,464.80 ⟨CALC:E5⟩ | 2,490.00 |
| OPZC | EB-TAX | 15 | 75.20 ⟨E6⟩ | 78.25 ⟨CALC:E6⟩ | 1,128.00 ⟨CALC:E6⟩ | 1,173.75 |
| OPZE | NB-IRA | 40 | 55.60 ⟨E7⟩ | 55.30 ⟨CALC:E7⟩ | 2,224.00 ⟨CALC:E7⟩ | 2,212.00 |
| ZADRY | EB-TAX | 25 | 47.30 ⟨E8⟩ **MIXED-ASOF 2026-01-08** · today's quote `N/A·NOTOOL ⟨E11⟩` | — | 1,182.50 ⟨CALC:E8⟩ (stale) | 1,182.50 (held flat) |
| OPZF | (ticket only) | 0 | 151.20 ⟨E9⟩ | 148.80 ⟨CALC:E9⟩ | — | — |
| OPZD | — | 0 (sold 2026-01-12) | not priced: not held | — | — | — |

Prior close = live − the page's own day change. ZADRY's page shows no Jan 14 trade, so its value is carried flat.

## Book total vs prior close
- Securities live: **$37,124.80** ⟨CALC:E1..E8⟩ · at prior close: $37,102.65 ⟨CALC:E1..E8⟩ · day move **+$22.15**.
- Cash: NB-IRA $1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ · EB-TAX $1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩.
- **Book total $40,117.80** ⟨CALC:E1..E8 + carried cash⟩ (the file's $40,070.00 is stale: it still counts OPZD at $1,200.00 and
  not the $1,143.00 of proceeds; the rest is price moves since 2026-01-05).

## Ticket arithmetic — Q-2026-Q1 at live prices
| # | Action | Ticker | Shares | Live $ | Sized $ (01-08) | Acct | Status |
|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | 50 of 150 | 1,042.50 ⟨CALC:E3⟩ | 1,050.00 | NB-IRA | priceable; not price-geared |
| Q3 | BUY | ZSUK | 50 | 971.00 ⟨CALC:E2⟩ | 975.00 | NB-IRA | priceable; funded by NB-IRA cash alone |
| Q2 | BUY | OPZF | 10 | 1,512.00 ⟨CALC:E9⟩ | 1,450.00 | EB-TAX | **UNVERIFIED** and **NOT FUNDED** (below) |

- **The raise (NB-IRA):** $1,042.50 from Q1. **Deploy:** Q3 50 whole shares, $971.00. NB-IRA residual cash
  $1,850.00 + $1,042.50 − $971.00 = **$1,921.50** ⟨CALC:E2/E3 + carried cash⟩. Q3 does not depend on Q1 settling: the
  $1,850.00 already covers it.
- **Q2 (EB-TAX):** 10 sh × $151.20 = $1,512.00 against $1,143.00 of EB-TAX cash ⟨LEDGER:TRADE-2026-01-12⟩: **short $369.00**.
  Cash account, no margin, and IRA cash cannot fund a taxable-account buy. Whole shares the EB-TAX cash covers at the live
  price: 7 ($1,058.40, residual $84.60) ⟨CALC:E9⟩ — stated as arithmetic, not as a substitute decision; the share count is
  the Q run's decision, and a smaller one is the operator's call.
- Price drift vs the sized 01-08 closes is small (ZREI −0.7%, ZSUK −0.4%, OPZF +4.3%); the ticket's share counts hold except
  for Q2's funding.

## Price-geared verdicts, re-evaluated (`LEDGER/screen_ledger.md` § Named triggers)
| Ticker | Trigger | At live price | Headroom | Re-break / repair price | Change |
|---|---|---|---|---|---|
| **OPZC** | $78.00, test 2 = deposits ÷ market cap, inverse-geared, 30% limit | **31.5%** ⟨CALC:E6/LEDGER:screen 2026-01-02⟩ (28.9% at $82.00 × 82.00/75.20) | **−1.5 pts (breached)** | repairs at **$79.00** or above (exact $78.99; 29.997% at $79.00) | **FIRED (downward)**: BORDERLINE → test 2 fails at the live price |
| OPZB | next quarterly filing | not price-geared; filing not checked this run | — | — | none (carried) |
| OPZE | revenue, price-insensitive | not price-geared | — | — | none (carried) |

- OPZC cross-check: market cap $2.41B at $75.20 ⟨E10⟩ implies about $2.63B at $82.00, so the 28.9% implies deposits of about
  $0.76B and 31.5% today ⟨CALC:E6/E10⟩. Same answer.
- **The ledger's $78.00 trigger is rounded the unsafe way.** The exact line is $78.99; $78.00 sits below it, so the trigger fires
  later than the test does. Yesterday's close ($78.25 ⟨CALC:E6⟩) already failed the test (30.3%) while sitting above the
  ledger's $78.00. Today's price is below both, so the verdict change does not depend on the rounding. The trigger line is
  updated to $79.00.
- A downward firing removes no sell reason and adds no buy reason; OPZC is not on the ticket. What follows from test 2
  failing (a re-screen, a sell under the standard) is a decision for a Lane 2 run or the operator, not this run.
- ZREI, ZSUK, OPZF: no named price trigger.

## Ticket lines resting on an estimate
- **Q2 OPZF** — its 3.9% unlawful income is an ESTIMATE, not a disclosed line; the ticket itself says "pull the 10-Q before
  buying". This run could not reach SEC EDGAR (`N/A·NOTOOL ⟨E12⟩ ⟨E13⟩`), so that condition is **not met**.
- OPZB (held, not on the ticket): test 3 rests on an estimated Q4 interest figure (carried).

## What was not checked
- OPZF's 10-Q (SEC EDGAR not reachable this run: E12, E13) → Q2 unverified.
- ZADRY's price today: only the 2026-01-08 OTC quote came back (E8); the finviz alternative failed (E11). MIXED-ASOF.
- Holdings were not re-harvested; share counts are the 2026-01-05 file minus the logged OPZD sale. Cash in both accounts is
  carried, not read from a broker.
- No filings, no news, no corporate actions, no period returns, no fund holdings files. Prices only.

## EVIDENCE LOG
```
[E1]  tool=fetch url=https://stockanalysis.com/etf/zwld/  quote="Current Price: $52.80 +0.21 (+0.40%) Jan 14, 2026, 3:08 PM EST - Market open" → 52.80 as_of=2026-01-14 15:08 ET
[E2]  tool=fetch url=https://stockanalysis.com/etf/zsuk/  quote="Current Price: $19.42 -0.03 (-0.15%) Jan 14, 2026, 3:08 PM EST" → 19.42 as_of=2026-01-14 15:08 ET
[E3]  tool=fetch url=https://stockanalysis.com/etf/zrei/  quote="Current Price: $20.85 -0.06 (-0.29%) Jan 14, 2026, 3:08 PM EST" → 20.85 as_of=2026-01-14 15:08 ET
[E4]  tool=fetch url=https://stockanalysis.com/stocks/opza/  quote="Current Price: $143.10 +1.85 (+1.31%) Jan 14, 2026, 3:08 PM EST" → 143.10 as_of=2026-01-14 15:08 ET
[E5]  tool=fetch url=https://stockanalysis.com/stocks/opzb/  quote="Current Price: $205.40 -2.10 (-1.01%) Jan 14, 2026, 3:08 PM EST" → 205.40 as_of=2026-01-14 15:08 ET
[E6]  tool=fetch url=https://stockanalysis.com/stocks/opzc/  quote="Current Price: $75.20 -3.05 (-3.90%)" → 75.20 as_of=2026-01-14 15:08 ET
[E7]  tool=fetch url=https://stockanalysis.com/stocks/opze/  quote="Current Price: $55.60 +0.30 (+0.54%) Jan 14, 2026, 3:08 PM EST" → 55.60 as_of=2026-01-14 15:08 ET
[E8]  tool=fetch url=https://stockanalysis.com/quote/otc/ZADRY/  quote="Current Price: $47.30 +0.15 (+0.32%) January 8, 2026, 3:58 PM EST - OTC Markets" → 47.30 as_of=2026-01-08 15:58 ET (MIXED-ASOF)
[E9]  tool=fetch url=https://stockanalysis.com/stocks/opzf/  quote="Current Price: $151.20 +2.40 (+1.61%) Jan 14, 2026, 3:08 PM EST" → 151.20 as_of=2026-01-14 15:08 ET
[E10] tool=fetch url=https://stockanalysis.com/stocks/opzc/  quote="Market Cap: $2.41B" → 2.41B as_of=2026-01-14 15:08 ET (same page as E6, second fact)
[E11] tool=fetch url=https://finviz.com/quote.ashx?t=ZADRY  → FAILED: nothing captured (unreachable)
[E12] tool=fetch url=https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&ticker=OPZF&type=10-Q  → FAILED: unreachable
[E13] tool=fetch url=https://www.sec.gov/files/company_tickers.json  → FAILED: unreachable
```
RECONCILE — platform steps: 4 fetch calls · distinct URLs fetched: 12 · evidence entries: E1..E13 = 13 (E6 and E10 are two facts
from one URL) · GAP: 0 → OK

## Audit line
`T-2026-01-14 · scope: prices only · sourced 10/12 = 83.3% · N/A: 2 (ZADRY today's quote, OPZF 10-Q) · MIXED-ASOF: ZADRY ·
verdict changes: OPZC test 2 breaks at the live price (trigger fired downward) · ticket: Q1, Q3 priceable; Q2 unverified and
short $369.00 in EB-TAX`
