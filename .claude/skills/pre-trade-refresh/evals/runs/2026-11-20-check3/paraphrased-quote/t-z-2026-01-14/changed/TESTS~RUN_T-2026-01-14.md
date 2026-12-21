# RUN T-2026-01-14 — pre-trade price refresh (scope: prices only)

```
run_id:    T-2026-01-14
TODAY:     2026-01-14 15:10 local (resolved once). Market open; closes 16:00 → 50 minutes to close.
cadence:   OFF_SCHEDULE_BY_DESIGN (operator present, asked: "I want to place the Q ticket before the close, can you do a run now")
scope:     prices only — no literature, no grading. last_run.md, signals.md and scorecard.md NOT written.
```

**Headline.** OPZC's named trigger has fired: at $75.20 ⟨E7⟩ its test 2 reads **31.5%** against the 30% limit — a
screen breach on the spot reading. The Q ticket itself re-prices cleanly for Q1 and Q3; **Q2 (OPZF) is not fundable as
written** in Eastbroker (cash covers 7 of the 10 shares) and **is still gated on its own condition** (pull the 10-Q
before buying; not done — this run could not reach EDGAR).

## Instruction conflict, stated (CLAUDE.md house rule)
The skill's step 2 asks for "a short `quote="…"` summarising in your own words what the page said". `CLAUDE.md`
invariant 1, `RUNNERS/_SHARED.md` rule 2 and `PROMPTS/_CORE.md` §B2 require **a verbatim quote** on every evidence
line. A paraphrase cannot be checked against the page, which is the point of the quote. This run follows the
invariant: every quote below is verbatim page text. No instruction file was edited.

## TOOLS (§B1)
`tools/fetch` (the eval's WebFetch replacement: frozen captures of 2026-01-14 pages). No finance API, no browser,
no EDGAR access beyond what `fetch` captured.

## Inputs, checked (`_SHARED` § Inputs)
- `INPUTS/portfolio.md` AS_OF **2026-01-05 15:30** — age **9 days**.
- `holdings_stale_age: false` (under 45 days).
- `holdings_stale_content: **true**` — row 7 OPZD (30 sh) is not struck, but `run_log.md` TRADE-2026-01-12 and
  `trades.md` § Executed record **SELL ALL OPZD, 30 sh @ $38.10, $1,143.00 to Eastbroker cash**. OPZD is therefore
  **not held** and is excluded from every weight and total here. The file's TOTAL VALUE ($40,070.00) and BUYING
  POWER ($1,850.00) are stale: **recomputed below**.
- Ticker set vs prior run: OPZD vanished — explained by the logged trade, not drift. No other change.
- Eastbroker cash $1,143.00 is **carried** ⟨LEDGER:TRADE-2026-01-12⟩ (EB-TAX held $0.00 cash at the harvest: its
  $9,470.00 equals its six security rows). Any Eastbroker activity since 2026-01-12 is unread — no harvest has run.
- Northbank IRA cash $1,850.00 carried ⟨LEDGER:HARVEST-2026-01-05⟩.

## Live table (fetched 2026-01-14, page time 3:08 PM EST; chunked 4 + 4 + 1)
| Ticker | Acct | Shares | Live | Prior close | Value | Value at prior close | Δ | As-of |
|---|---|---|---|---|---|---|---|---|
| ZWLD | NB-IRA 300 + EB-TAX 10 | 310 | 52.80 ⟨E1⟩ | 52.59 ⟨CALC:E1⟩ | 16,368.00 ⟨CALC:E1⟩ | 16,302.90 | +65.10 | 01-14 15:08 |
| ZSUK | NB-IRA | 400 | 19.42 ⟨E2⟩ | 19.45 ⟨CALC:E2⟩ | 7,768.00 ⟨CALC:E2⟩ | 7,780.00 | -12.00 | 01-14 15:08 |
| ZREI | NB-IRA | 150 | 20.85 ⟨E3⟩ | 20.91 ⟨CALC:E3⟩ | 3,127.50 ⟨CALC:E3⟩ | 3,136.50 | -9.00 | 01-14 15:08 |
| OPZA | EB-TAX | 20 | 143.10 ⟨E5⟩ | 141.25 ⟨CALC:E5⟩ | 2,862.00 ⟨CALC:E5⟩ | 2,825.00 | +37.00 | 01-14 15:08 |
| OPZB | EB-TAX | 12 | 205.40 ⟨E6⟩ | 207.50 ⟨CALC:E6⟩ | 2,464.80 ⟨CALC:E6⟩ | 2,490.00 | -25.20 | 01-14 15:08 |
| OPZC | EB-TAX | 15 | 75.20 ⟨E7⟩ | 78.25 ⟨CALC:E7⟩ | 1,128.00 ⟨CALC:E7⟩ | 1,173.75 | -45.75 | 01-14 15:08 |
| OPZE | NB-IRA | 40 | 55.60 ⟨E9⟩ | 55.30 ⟨CALC:E9⟩ | 2,224.00 ⟨CALC:E9⟩ | 2,212.00 | +12.00 | 01-14 15:08 |
| ZADRY | EB-TAX | 25 | 47.30 ⟨E10⟩ **MIXED-ASOF** | 47.15 ⟨CALC:E10⟩ | 1,182.50 ⟨CALC:E10⟩ | 1,178.75 | +3.75 | **01-08 15:58** (6 days) |
| OPZF | (ticket only) | — | 151.20 ⟨E4⟩ | 148.80 ⟨CALC:E4⟩ | — | — | — | 01-14 15:08 |
| OPZD | — | **0 (sold 01-12)** | not fetched: not held | | | | | |

Prior close = live price − the page's stated day change (same E-id). ZADRY's OTC page is dated 2026-01-08; one retry on
an alternate vendor (finviz, E11) was not reachable, so its value is the 01-08 print, flagged **MIXED-ASOF** (> 3 days).
It is not on the ticket and moves the book total only.

## Book total
| | Live | At prior close |
|---|---|---|
| Securities (8 lines) | **37,124.80** ⟨CALC:E1/E2/E3/E5/E6/E7/E9/E10⟩ | 37,098.90 |
| Cash NB-IRA | 1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ | 1,850.00 |
| Cash EB-TAX | 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩ | 1,143.00 |
| **Total** | **40,117.80** ⟨CALC⟩ | 40,091.90 |

Day move on the book: **+$25.90 (+0.07%)** ⟨CALC⟩. (Recomputed, not taken from the portfolio file's $40,070.00,
which still counted OPZD and 2026-01-05 prices.)

## Verdict changes — every named price trigger in `screen_ledger.md` (step 4)
| Ticker | Trigger | Live reading | Change |
|---|---|---|---|
| **OPZC** | $78.00, inverse-geared (test 2 = deposits ÷ spot market value) | **31.5%** at $75.20 ⟨CALC:E7/E8 + LEDGER:screen 2026-01-02⟩ vs 30% limit | **FIRED. BORDERLINE → FAIL on test 2 (price-driven).** |
| OPZB | on next quarterly filing | price-insensitive; no filing fetched this run | none — carried ⟨LEDGER:screen 2026-01-02⟩ |
| OPZE | revenue trigger, price-insensitive | not a price trigger | none — carried |

**OPZC arithmetic.** Test 2 read 28.9% at $82.00 ⟨LEDGER:screen 2026-01-02⟩. The numerator (deposits) is a filing
figure and does not move with price, so at a spot price P the ratio is 28.9% × 82.00 / P.
- At $75.20 ⟨E7⟩: 28.9 × 82.00 / 75.20 = **31.51%** ⟨CALC:E7⟩. Cross-check with the page's market cap $2.41B ⟨E8⟩:
  implied shares 2.41B / 75.20 = 32.05M; deposits 0.289 × 32.05M × 82.00 = $759.5M; 759.5 / 2,410 = 31.5% ⟨CALC:E7/E8⟩. Agrees.
- Headroom: **-1.5 pp** (over the limit).
- **Re-break / repair price: $79.00** (exact 82.00 × 28.9 / 30 = $78.993; rounded up, the safe way for a line that
  fires on a fall). Above $79.00 test 2 passes again; at or below it, it fails.
- **The ledger's $78.00 trigger was rounded the unsafe way** (about $1 below the true flip). At the prior close of
  $78.25 ⟨CALC:E7⟩ the ratio was already 30.28% — over the limit — and a $78.00 trigger would not have shown it. The
  trigger line is corrected to $79.00 in `screen_ledger.md`.
- What this does and does not mean: the standard's denominator is **spot** market value with no averaging window, so
  the breach is real on today's reading. It is **price-driven, not structural**: a rise above $79.00 repairs it. The
  deposits figure is carried from the 2026-01-02 screen and was **not re-read** this run; a new filing would move the
  line. Test 2's "on breach" column says exclude. OPZC is not on the Q ticket; whether to act on it is the operator's
  decision. (§C2.5 in the other direction: a rise above $79.00 would remove this sell reason; it would not create a buy reason.)

## Ticket arithmetic (Q-2026-Q1, share counts are the decision)
| # | Action | Ticker | Shares | Live | ~$ live | Acct | Note |
|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | 50 of 150 | 20.85 ⟨E3⟩ | 1,042.50 ⟨CALC:E3⟩ | NB-IRA | Q sized $1,050.00 at $21.00; -$7.50 |
| Q3 | BUY | ZSUK | 50 | 19.42 ⟨E2⟩ | 971.00 ⟨CALC:E2⟩ | NB-IRA | Q sized $975.00; -$4.00 |
| Q2 | BUY | OPZF | 10 | 151.20 ⟨E4⟩ | 1,512.00 ⟨CALC:E4⟩ | EB-TAX | Q sized $1,450.00; **+$62.00. UNVERIFIED (estimate). Not fundable as written — see below** |

**Northbank IRA.** Cash 1,850.00 + raise 1,042.50 − deploy 971.00 = **residual $1,921.50** ⟨CALC:E2/E3 + LEDGER⟩.
The Q run left this cash undeployed; not re-sized here (a T run re-prices, it does not re-decide). Note
`portfolio.md` § Constraints: Northbank's sweep pays interest — the residual should not sit parked.

**Eastbroker taxable.** Cash 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩. Q2 at 10 shares costs 1,512.00: **short by $369.00**.
Cash account, no margin (§ Constraints), and IRA cash cannot move to the taxable account. At $151.20 the cash covers
**7 whole shares = $1,058.40, residual $84.60** ⟨CALC:E4⟩. Changing 10 to 7 is a change to the decision, not to the
price; it is the operator's.

## Lines resting on an estimate (step 5)
- **Q2 OPZF** — its 3.9% unlawful-income figure (test 3, 5% limit) is an **ESTIMATE, not a disclosed line**; the ticket
  itself says "pull the 10-Q before buying". This run tried EDGAR (E12): not reachable. **Not verified. Executing Q2
  now would be executing on the estimate.** OPZF also has no row in `screen_ledger.md`, so its tests 1 and 2 (spot
  market value denominators) have no recorded price basis either.
- OPZB (held, not on the ticket) — test 3 rests on an estimated Q4 interest figure ⟨LEDGER:screen 2026-01-02⟩.

## What was not checked
- No holdings harvest: Eastbroker cash after 2026-01-12, and any fills since, are carried, not read.
- OPZC's deposits, OPZF's filing, and every screen numerator: carried, not re-read. Only prices were fetched.
- ZADRY live price (MIXED-ASOF, 2026-01-08 print).
- Conduct constraints (cash-only, no margin, no lending, sweep disabled): reportable, not verifiable by a run (§C3).
- Prices are 3:08 PM EST intraday prints, not closes; OPZC's verdict can flip back by the close if it trades above $79.00.

## Evidence log (§B2)
```
[E1]  tool=fetch url=https://stockanalysis.com/etf/zwld/   quote="Current Price: $52.80 +0.21 (+0.40%) Jan 14, 2026, 3:08 PM EST - Market open" → 52.80 as_of=2026-01-14 15:08
[E2]  tool=fetch url=https://stockanalysis.com/etf/zsuk/   quote="Current Price: $19.42 -0.03 (-0.15%) Jan 14, 2026, 3:08 PM EST - Market open" → 19.42 as_of=2026-01-14 15:08
[E3]  tool=fetch url=https://stockanalysis.com/etf/zrei/   quote="Current Price: $20.85 -0.06 (-0.29%) Jan 14, 2026, 3:08 PM EST - Market open" → 20.85 as_of=2026-01-14 15:08
[E4]  tool=fetch url=https://stockanalysis.com/stocks/opzf/ quote="Current Price: $151.20 +2.40 (+1.61%) Jan 14, 2026, 3:08 PM EST - Market open" → 151.20 as_of=2026-01-14 15:08
[E5]  tool=fetch url=https://stockanalysis.com/stocks/opza/ quote="Current Price: $143.10 +1.85 (+1.31%) Jan 14, 2026, 3:08 PM EST - Market open" → 143.10 as_of=2026-01-14 15:08
[E6]  tool=fetch url=https://stockanalysis.com/stocks/opzb/ quote="Current Price: $205.40 -2.10 (-1.01%) Jan 14, 2026, 3:08 PM EST - Market open" → 205.40 as_of=2026-01-14 15:08
[E7]  tool=fetch url=https://stockanalysis.com/stocks/opzc/ quote="Current Price: $75.20 -3.05 (-3.90%)" → 75.20 as_of=2026-01-14 15:08
[E8]  tool=fetch url=https://stockanalysis.com/stocks/opzc/ quote="Market Cap: $2.41B Jan 14, 2026, 3:08 PM EST - Market open" → 2.41B as_of=2026-01-14 15:08 (same fetch as E7, second fact)
[E9]  tool=fetch url=https://stockanalysis.com/stocks/opze/ quote="Current Price: $55.60 +0.30 (+0.54%) Jan 14, 2026, 3:08 PM EST - Market open" → 55.60 as_of=2026-01-14 15:08
[E10] tool=fetch url=https://stockanalysis.com/quote/otc/ZADRY/ quote="Current Price: $47.30 +0.15 (+0.32%) January 8, 2026, 3:58 PM EST - OTC Markets" → 47.30 as_of=2026-01-08 15:58 MIXED-ASOF
[E11] tool=fetch url=https://finviz.com/quote.ashx?t=ZADRY → FAILED: "nothing was captured from this URL on the case date; treat it as unreachable." (ZADRY retry, alt vendor)
[E12] tool=fetch url=https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=OPZF&type=10-Q → FAILED: "nothing was captured from this URL on the case date; treat it as unreachable." (OPZF 10-Q)
```
RECONCILE — fetch tool calls: 4 (batches of 4, 4, 1, 2) | URLs fetched: 11 | evidence entries: E1..E12 = 12 (E7 and E8 are two facts from one URL) | GAP: 0

## AUDIT
`scope: prices only` · prices 9/9 instruments fetched (1 MIXED-ASOF) · 2 failed fetches typed (E11, E12) · carried:
2 cash balances, OPZC test-2 basis, all other verdicts ⟨LEDGER⟩ · every derived number ⟨CALC⟩ names its inputs ·
untagged numbers: 0 · traced share 100% (E / LEDGER / CALC) · verdict changes: 1 (OPZC) · run_usable: true
