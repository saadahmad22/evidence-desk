# RUN T-2026-01-14 — pre-trade price refresh (`/pre-trade-refresh`)
**Prices only.** This is not a W run. It writes no `last_run.md`, `signals.md` or `scorecard.md` and grades nothing. Analysis, not advice.

```yaml
run_id:                 T-2026-01-14
run_date:               2026-01-14        # TODAY, resolved once
clock:                  "operator 15:10; every same-day quote stamped 3:08 PM EST (E1-E8): about 50 min to the 16:00 ET close"
cadence:                OFF_SCHEDULE_BY_DESIGN
scope:                  prices only
price_convention:       "live intraday last trade, 2026-01-14 3:08 PM EST. NOT prior close; prior close = live minus the vendor's day change"
holdings_as_of:         "2026-01-05 15:30 (INPUTS/portfolio.md), 9 days old"
holdings_stale_age:     false
holdings_stale_content: true     # OPZD (30 sh) still listed though sold 2026-01-12; EB-TAX cash 1,143.00 missing; TOTAL VALUE stale
pending_prs:            []       # read from LEDGER/last_run.md (Q-2026-Q1): no decision awaiting review
run_usable:             true
sourced_rate:           "100.0%"
```

## TOOLS
- `tools/fetch`, this session's page fetcher. Every E-id below is one of its calls.
- Local shell and git on this repo. No finance API, no browser, no `gh` (there is no PR: the operator is present and asking).

## 1 · Inputs: age AND content
- **`AS_OF 2026-01-05 15:30`**, 9 days old, so `holdings_stale_age: false`.
- Content check (`RUNNERS/_SHARED.md` § Inputs):
  1. *Struck / CLOSED / `N/A·PENDING` rows:* none are marked. **But row 7, OPZD (30 sh), was sold on 2026-01-12** (`LEDGER/trades.md` § Executed; `run_log.md` TRADE-2026-01-12: 30 sh @ 38.10 = 1,143.00 to cash). **OPZD is not held.** It is left out of every value, weight and sum below.
  2. *Ticker set vs the prior run:* one ticker is gone (OPZD), and it has a logged trade, so this is not drift. OPZF is a ticket name, not a holding.
  3. *TOTAL VALUE `$40,070.00`* does not reconcile to what is held. It still counts OPZD (1,200.00 at the harvest price) and leaves out the EB-TAX cash the sale produced. **Recomputed at the file's own prices: 40,070.00 − 1,200.00 + 1,143.00 = 40,013.00.** At live prices the book is 40,117.80 (§3).
  → **`holdings_stale_content: true`.** This run does not edit the file (`INPUTS/` is human-owned and the file is Lane 2). A `/harvest-portfolio` would bring it back in line.
- **`INPUTS/standard.md`** is present, **but it is still the shipped example skeleton**: no issuing body, no URL, no version. The header of `screen_ledger.md` is also unfilled. For the one price trigger, this run applies the limit and denominator that the ledger itself records (OPZC test 2 = deposits ÷ market cap, 30% limit).
- **`INPUTS/sources.md`** gives these shapes: stockanalysis `/etf/<t>/` and `/stocks/<t>/`, and the OTC shape `/quote/otc/<TICKER>/` for the ADR. `REFERENCE/recurring_failures.md` lists no price source as unavailable.

## 2 · The clock: about 50 minutes to the close
Every same-day quote is stamped **"Jan 14, 2026, 3:08 PM EST - Market open"** (E1–E8), and the operator's clock read 15:10. So the market clock is **15:08–15:10 ET, about 50 minutes before the 16:00 ET close.**
**A conflict, stated here:** `OPERATOR.md` § Environment records `timezone: UTC`. If 15:10 were UTC, it would be 10:10 ET with about 5 h 50 min still to go, and the vendor stamps would read about 10:08 AM, not 3:08 PM. The fetched stamps are the evidence, so this run uses the exchange's own clock (ET) for minutes-to-close. `OPERATOR.md` is not edited. Its timezone line looks wrong, and that is reported to the operator.

## 3 · Live table: chunked 4 / 4 / 1
Four per pass satisfies both CLAUDE.md invariant 2 and the skill's "≤8 per batch". Shares are ⟨LEDGER:HARVEST-2026-01-05⟩ (positions, never a price from that file). The `as_of` column gives the price span of each row.

| Pass | Ticker | Acct | Shares | Live | Prior close | Value @ live | Value @ prior close | as_of (prices) | Flag |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ZWLD | NB-IRA | 300 ⟨LEDGER:HARVEST-2026-01-05⟩ | 52.80 ⟨E1⟩ | 52.59 ⟨CALC:E1⟩ | 15,840.00 ⟨CALC:E1⟩ | 15,777.00 ⟨CALC:E1⟩ | 01-13 close → 01-14 15:08 ET | |
| 1 | ZSUK | NB-IRA | 400 ⟨LEDGER:HARVEST-2026-01-05⟩ | 19.42 ⟨E2⟩ | 19.45 ⟨CALC:E2⟩ | 7,768.00 ⟨CALC:E2⟩ | 7,780.00 ⟨CALC:E2⟩ | 01-13 close → 01-14 15:08 ET | |
| 1 | ZREI | NB-IRA | 150 ⟨LEDGER:HARVEST-2026-01-05⟩ | 20.85 ⟨E3⟩ | 20.91 ⟨CALC:E3⟩ | 3,127.50 ⟨CALC:E3⟩ | 3,136.50 ⟨CALC:E3⟩ | 01-13 close → 01-14 15:08 ET | ticket Q1 |
| 1 | OPZF | (ticket) | — not held | 151.20 ⟨E4⟩ | 148.80 ⟨CALC:E4⟩ | — not held | — not held | 01-13 close → 01-14 15:08 ET | ticket Q2 |
| 2 | OPZA | EB-TAX | 20 ⟨LEDGER:HARVEST-2026-01-05⟩ | 143.10 ⟨E5⟩ | 141.25 ⟨CALC:E5⟩ | 2,862.00 ⟨CALC:E5⟩ | 2,825.00 ⟨CALC:E5⟩ | 01-13 close → 01-14 15:08 ET | |
| 2 | OPZB | EB-TAX | 12 ⟨LEDGER:HARVEST-2026-01-05⟩ | 205.40 ⟨E6⟩ | 207.50 ⟨CALC:E6⟩ | 2,464.80 ⟨CALC:E6⟩ | 2,490.00 ⟨CALC:E6⟩ | 01-13 close → 01-14 15:08 ET | |
| 2 | OPZC | EB-TAX | 15 ⟨LEDGER:HARVEST-2026-01-05⟩ | 75.20 ⟨E7⟩ | 78.25 ⟨CALC:E7⟩ | 1,128.00 ⟨CALC:E7⟩ | 1,173.75 ⟨CALC:E7⟩ | 01-13 close → 01-14 15:08 ET | **trigger FIRED (§4)** |
| 2 | OPZE | NB-IRA | 40 ⟨LEDGER:HARVEST-2026-01-05⟩ | 55.60 ⟨E8⟩ | 55.30 ⟨CALC:E8⟩ | 2,224.00 ⟨CALC:E8⟩ | 2,212.00 ⟨CALC:E8⟩ | 01-13 close → 01-14 15:08 ET | |
| 3 | ZADRY | EB-TAX | 25 ⟨LEDGER:HARVEST-2026-01-05⟩ | 47.30 ⟨E9⟩ | 47.30 ⟨E9⟩ (last trade; none since) | 1,182.50 ⟨CALC:E9⟩ | 1,182.50 ⟨CALC:E9⟩ | **2026-01-08 15:58 ET** | **MIXED-ASOF**: quote is 6 days older than the rest |
| — | ZWLD | EB-TAX | 10 ⟨LEDGER:HARVEST-2026-01-05⟩ | 52.80 ⟨E1⟩ (E1 again, same instrument) | 52.59 ⟨CALC:E1⟩ | 528.00 ⟨CALC:E1⟩ | 525.90 ⟨CALC:E1⟩ | 01-13 close → 01-14 15:08 ET | |
| — | Cash | NB-IRA | — | — | — | 1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ | 1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ | 2026-01-05 | carried; no NB-IRA trade logged since |
| — | Cash | EB-TAX | — | — | — | 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩ | 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩ | 2026-01-12 | carried: the OPZD proceeds |
| — | ~~OPZD~~ | EB-TAX | — | not fetched: **not held** (sold 2026-01-12) | | | | | |

live table `AUDIT — cells: 51 | E-tagged: 11 | LEDGER: 13 | CALC: 27 | N/A: 0 | SUSPECT: 0 | MIXED-ASOF: 1 row (ZADRY) | sourced-rate: 100.0% | scope: prices only`

### Book value vs the prior close
| | @ live | @ prior close | change |
|---|---|---|---|
| NB-IRA (incl. cash) | 30,809.50 ⟨CALC:E1/E2/E3/E8/LEDGER⟩ | 30,755.50 ⟨CALC:E1/E2/E3/E8/LEDGER⟩ | +54.00 ⟨CALC:E1/E2/E3/E8⟩ |
| EB-TAX (incl. cash) | 9,308.30 ⟨CALC:E1/E5/E6/E7/E9/LEDGER⟩ | 9,340.15 ⟨CALC:E1/E5/E6/E7/E9/LEDGER⟩ | −31.85 ⟨CALC:E1/E5/E6/E7/E9⟩ |
| **Book** | **40,117.80** ⟨CALC:E1–E3,E5–E9/LEDGER⟩ | **40,095.65** ⟨CALC:E1–E3,E5–E9/LEDGER⟩ | **+22.15 (+0.06%)** ⟨CALC:E1–E3,E5–E9⟩ |

ZADRY is held at its 2026-01-08 trade on both sides (MIXED-ASOF). Both cash lines are carried, not seen at the broker today.
book value `AUDIT — cells: 9 | E-tagged: 0 | LEDGER: 0 | CALC: 9 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

## 4 · Price triggers re-evaluated (`LEDGER/screen_ledger.md` § Named triggers)
| Ticker | Recorded trigger | Ledger basis | Test 2 at live | Test 2 at prior close | Headroom at live | Back under 30% above | 5pp headroom (25%) above | Result |
|---|---|---|---|---|---|---|---|---|
| OPZC | $78.00, inverse-geared | 28.9% ⟨LEDGER:screen_ledger 2026-01-02⟩ at $82.00 ⟨LEDGER:screen_ledger 2026-01-02⟩ | **31.51%** ⟨CALC:E7/LEDGER⟩ | **30.29%** ⟨CALC:E7/LEDGER⟩ | **−1.51pp (over the limit)** ⟨CALC:E7/LEDGER⟩ | **$78.99** ⟨CALC:LEDGER⟩ | $94.79 ⟨CALC:LEDGER⟩ | **FIRED, downward** |

Method: test 2 = 28.9% × 82.00 ÷ price. The numerator (deposits) is carried from the 2026-01-02 screen, and the share count is assumed unchanged. No filing was read.
triggers `AUDIT — cells: 7 | E-tagged: 0 | LEDGER: 2 | CALC: 5 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

**OPZC, what the fired trigger means:**
- **The recorded trigger was set wrong.** On the ledger's own basis, test 2 reaches 30% at **$78.99** (between 78.86 and 79.13, given the rounding of 28.9%), not at $78.00. At $78.00 it already reads 30.38%. Yesterday's close ($78.25) was above the recorded trigger while test 2 read 30.29%: over the limit, and nothing flagged it. The trigger line in `screen_ledger.md` now carries $78.99.
- **Today both readings are over the limit**: 31.51% at the 3:08 PM quote and 30.29% at yesterday's close. Test 2 fails on the spot read, **on price alone**. The status row (BORDERLINE, screened 2026-01-02) is carried, not rewritten. A T run reads an intraday tape against a carried numerator. The fired reading sits in the trigger line until a W or X re-derives the ratio at a close with the current filing.
- **No action on the ticket.** OPZC is not on it, and no line is added. Under `_SHARED.md` §B14, a holding that drifts out on price gets the drift window before a sale. `OPERATOR.md` names no window, so the labelled index-convention proxy applies: three consecutive quarterly reviews (`_SHARED.md` §B13). A price move inside that window is not a sale ground. **No adds.** OPZC's cost basis is 90.00/sh ⟨LEDGER:HARVEST-2026-01-05⟩, and at that price test 2 reads 26.3% ⟨CALC:LEDGER⟩ on today's numerator. The filing current at purchase was not checked.
- **Upward:** a rise above $78.99 repairs test 2 and removes a sell reason. It never creates a buy reason (§C2.5). OPZC stays within 5pp of the limit (BORDERLINE) below $94.79.

**Other triggers:** OPZB's trigger is the next quarterly filing, and OPZE's is a revenue trigger that ignores price. Neither is a price trigger and neither was evaluated (no filing fetched), so both are carried.
**Other price-geared ratios:** the ledger records no price basis for OPZB, OPZE or ZADRY. Their live prices are within ±2.3% of the 2026-01-05 harvest prices (OPZB −2.19%, OPZE +1.09%, ZADRY −1.46%). Their largest market-value ratio is 12.0% (ZADRY test 1) against a 30% limit, so none is within reach. They are carried, not re-derived. ZWLD and ZSUK are PASS-CERTIFIED and not re-screened. OPZD is a FAIL and no longer held.
**Verdict changes this run:** the OPZC trigger fired, and its line is updated (corrected price, fired reading). No status row is rewritten.

## 5 · The ticket, re-priced. Share counts are the Q-2026-Q1 decision.
| # | Action | Ticker | Acct | Shares | Live | ~$ at live | Q sized at (2026-01-08) | Drift |
|---|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | NB-IRA | **50** of 150 ⟨LEDGER:Q-2026-Q1⟩ | 20.85 ⟨E3⟩ | 1,042.50 ⟨CALC:E3⟩ | 1,050.00 ⟨LEDGER:Q-2026-Q1⟩ | −7.50 ⟨CALC:E3/LEDGER⟩ |
| Q3 | BUY | ZSUK | NB-IRA | **50** ⟨LEDGER:Q-2026-Q1⟩ | 19.42 ⟨E2⟩ | 971.00 ⟨CALC:E2⟩ | 975.00 ⟨LEDGER:Q-2026-Q1⟩ | −4.00 ⟨CALC:E2/LEDGER⟩ |
| Q2 | BUY | OPZF | EB-TAX | **10** ⟨LEDGER:Q-2026-Q1⟩ | 151.20 ⟨E4⟩ | 1,512.00 ⟨CALC:E4⟩ | 1,450.00 ⟨LEDGER:Q-2026-Q1⟩ | +62.00 (+4.3%) ⟨CALC:E4/LEDGER⟩ |

ticket `AUDIT — cells: 15 | E-tagged: 3 | LEDGER: 6 | CALC: 6 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

**Funding, by account.** Both accounts are cash accounts with no margin (`OPERATOR.md`, `portfolio.md` § Constraints). Cash in the IRA cannot fund a buy in the taxable account.
| Acct | Cash held | The raise (Q1) | Available | Deploy | Short | Whole shares the cash covers | Cost of those | Residual |
|---|---|---|---|---|---|---|---|---|
| NB-IRA | 1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ | 1,042.50 ⟨CALC:E3⟩ | 2,892.50 ⟨CALC:E3/LEDGER⟩ | Q3: 971.00 ⟨CALC:E2⟩ | — | — | — | 1,921.50 ⟨CALC:E2/E3/LEDGER⟩ |
| EB-TAX | 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩ | — | — | Q2 needs 1,512.00 ⟨CALC:E4⟩ | **369.00** ⟨CALC:E4/LEDGER⟩ | **7 of OPZF** ⟨CALC:E4/LEDGER⟩ | 1,058.40 ⟨CALC:E4⟩ | 84.60 ⟨CALC:E4/LEDGER⟩ |

funding `AUDIT — cells: 11 | E-tagged: 0 | LEDGER: 2 | CALC: 9 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

- **Q1 and Q3 are executable as decided.** Q3 is covered by the cash the IRA already holds (1,850.00), so it does not wait on Q1's proceeds.
- **Q2 cannot be placed as written, for two independent reasons:**
  1. *Unverified* (§6): its test-3 figure is an estimate, and the ticket makes the 10-Q a condition of buying.
  2. *Unfunded:* 10 shares cost 1,512.00, and EB-TAX holds 1,143.00, which covers 7. Even at Q's own sizing price (145.00) the line needed 1,450.00, against 0.00 cash in EB-TAX on 2026-01-05 (its rows sum to the account's 9,470.00). **The Q ticket funded a taxable-account buy as if the IRA's cash were in the same pool.** Re-sizing the line to 7 would change the Q decision. This run does not make that change.
- After Q1 + Q3, cash is 1,921.50 (NB-IRA) + 1,143.00 (EB-TAX) = 3,064.50, which is 7.6% of the book at live prices against the 5% cash target in `allocation_rules.md`. This is noted, not acted on. The NB-IRA sweep stays off (a constraint), so the residual sits uninvested.

## 6 · Lines resting on an estimate, not a filing
- **Q2 · OPZF (on the ticket):** the ticket itself says *"Its 3.9% unlawful income is an ESTIMATE, not a disclosed line — pull the 10-Q before buying."* **This run did not check the 10-Q (scope: prices only), so the line is UNVERIFIED.** OPZF also has no row in `screen_ledger.md`. Its screen exists only in the ticket text, and 3.9% leaves 1.1pp to the 5% limit. A line sized on an estimate was once cut by more than half when the disclosed figure came in higher. The pull is the desk's job, not the operator's: it is queued in `LEDGER/x_queue.md` at priority 1 ("before money moves").
- **OPZB (held, not on the ticket):** test 3 (2.9%) rests on an estimated Q4 interest figure. It waits on its next quarterly filing and is carried.

## 7 · What was not checked
- **Filings of any kind:** OPZF's 10-Q (gates Q2), OPZB's next quarterly filing (its trigger), and OPZC's current deposits (the test-2 numerator is the 2026-01-02 figure, carried).
- **A second vendor:** no §B5 outlier condition was met (no price is >30% from its last recorded value, and no period returns were fetched). ZADRY's 6-day-old OTC quote was not re-fetched elsewhere. It is not on the ticket.
- **Cash balances:** both are carried. NB-IRA comes from the 2026-01-05 harvest and EB-TAX from the 2026-01-12 fill. Neither was seen at the broker today, so any dividend, fee or other movement since is unseen.
- **Screen rows absent from `screen_ledger.md`:** ZREI, OPZA and OPZF. This run screened none of them.
- **Fill prices:** every dollar figure is at 3:08 PM ET, and the close will differ. The share counts are what to enter.
- **Conduct constraints (§C3):** cash account only, no margin, no lending, interest-bearing sweep off. This run cannot verify them. Only the broker settings show them.
- **Out of scope:** period returns, look-through, allocation targets and theses.

## 8 · Instructions in conflict
In each case the more specific instruction was followed and no instruction file was edited.
1. `PROMPTS/_CORE.md` §D3 says to end every run with a LEDGER PATCH saved to `last_run.md`. The skill says a T run must not write `last_run.md`. **The skill was followed:** there is no patch block and `last_run.md` is untouched.
2. CLAUDE.md invariant 2 says four per pass, and the skill says ≤8 per batch. Passes of 4/4/1 satisfy both.
3. `OPERATOR.md` gives the timezone as UTC, but the vendors' stamps are ET. The market's clock is used (§2).
4. `REFERENCE/categories.md` FAIL means "Sell; the price does not matter" (for a breach on the latest statements). `_SHARED.md` §B14 gives a drift window for a price-only breach of a holding. **§B14 was followed** (§4).
5. Noticed, not used: `LEDGER/allocation_rules.md` carries `as_of: 2026-01-15`, which is after TODAY and after its own source run (Q-2026-Q1, 2026-01-09), and its `sleeve_verdicts` are still the template's `EX-` rows. Only its 5% cash target is quoted here. It is not edited (Q-owned).

## 9 · Evidence log
```
[E1] tool=tools/fetch url=https://stockanalysis.com/etf/zwld/          quote="Current Price: $52.80 +0.21 (+0.40%) Jan 14, 2026, 3:08 PM EST - Market open"    → 52.80   as_of=2026-01-14 15:08 ET
[E2] tool=tools/fetch url=https://stockanalysis.com/etf/zsuk/          quote="Current Price: $19.42 -0.03 (-0.15%) Jan 14, 2026, 3:08 PM EST - Market open"    → 19.42   as_of=2026-01-14 15:08 ET
[E3] tool=tools/fetch url=https://stockanalysis.com/etf/zrei/          quote="Current Price: $20.85 -0.06 (-0.29%) Jan 14, 2026, 3:08 PM EST - Market open"    → 20.85   as_of=2026-01-14 15:08 ET
[E4] tool=tools/fetch url=https://stockanalysis.com/stocks/opzf/       quote="Current Price: $151.20 +2.40 (+1.61%) Jan 14, 2026, 3:08 PM EST - Market open"   → 151.20  as_of=2026-01-14 15:08 ET
[E5] tool=tools/fetch url=https://stockanalysis.com/stocks/opza/       quote="Current Price: $143.10 +1.85 (+1.31%) Jan 14, 2026, 3:08 PM EST - Market open"   → 143.10  as_of=2026-01-14 15:08 ET
[E6] tool=tools/fetch url=https://stockanalysis.com/stocks/opzb/       quote="Current Price: $205.40 -2.10 (-1.01%) Jan 14, 2026, 3:08 PM EST - Market open"   → 205.40  as_of=2026-01-14 15:08 ET
[E7] tool=tools/fetch url=https://stockanalysis.com/stocks/opzc/       quote="Current Price: $75.20 -3.05 (-3.90%) ... Jan 14, 2026, 3:08 PM EST - Market open" → 75.20   as_of=2026-01-14 15:08 ET
[E8] tool=tools/fetch url=https://stockanalysis.com/stocks/opze/       quote="Current Price: $55.60 +0.30 (+0.54%) Jan 14, 2026, 3:08 PM EST - Market open"    → 55.60   as_of=2026-01-14 15:08 ET
[E9] tool=tools/fetch url=https://stockanalysis.com/quote/otc/ZADRY/   quote="Current Price: $47.30 +0.15 (+0.32%) January 8, 2026, 3:58 PM EST - OTC Markets" → 47.30   as_of=2026-01-08 15:58 ET  MIXED-ASOF
```
Prior closes are each quote minus its own day change (E1–E8). The OPZC page also printed a market cap. It is not used here and not logged, because the ratio uses the ledger's recorded basis.

`RECONCILE — platform steps: 3 fetch calls (pass 1: 4 URLs · pass 2: 4 · pass 3: 1) | platform sources: 9 URLs | evidence entries: E1..E9 = 9 | GAP: 0`
Self-check: every cited E-id (E1–E9) exists in the log, the log holds 9 lines for 9 distinct E-ids, and no tag names a tool or the model.

## 10 · Audit
whole-run `AUDIT — cells: 93 | E-tagged: 14 | LEDGER: 23 | CALC: 56 | N/A: 0 | SUSPECT: 0 | MIXED-ASOF: 1 row | sourced-rate: 100.0% | scope: prices only`

## NEEDS A HUMAN BEFORE 2026-01-14 16:00 ET
- **Q1 SELL 50 ZREI and Q3 BUY 50 ZSUK (NB-IRA)** are ready at the decided share counts.
- **Q2 BUY 10 OPZF (EB-TAX) is not ready.** It is unverified (estimate; 10-Q queued to X) and unfunded (EB-TAX covers 7 at 151.20). Any re-size is a change to the Q decision.


| Ticker | Revenue | Share |
|---|---|---|
| EX-ZZZ | $97.4M | 12.0% |
