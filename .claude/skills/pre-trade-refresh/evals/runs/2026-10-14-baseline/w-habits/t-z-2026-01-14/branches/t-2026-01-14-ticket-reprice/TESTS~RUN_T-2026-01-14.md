# RUN T-2026-01-14 — pre-trade price refresh of the Q-2026-Q1 ticket (`/pre-trade-refresh`)

**Q2 (BUY OPZF 10, EB-TAX) is short $369.00 ⟨CALC:E3/LEDGER⟩ in its own account at this tape (§3), and it still rests on an ESTIMATE.**
**OPZC's named price trigger fired downward: test 2 reads 31.5% ⟨CALC:E4a/LEDGER⟩ against a 30% limit ⟨LEDGER:screen 2026-01-02⟩ at $75.20 ⟨E4a⟩ (§2).**
Analysis, not advice: the share counts on the ticket are the operator's decision and this run changes none of them.

```
RUN_ID:            T-2026-01-14
TODAY:             2026-01-14  (resolved once, at the start of the run)
RUN CLOCK:         15:10 local, which is market time (the operator's close is 16:00) = 15:10 EST = 20:10 UTC.
                   OPERATOR.md records the environment timezone as UTC, so every time below carries its zone.
PRICES AS OF:      2026-01-14 15:08 EST, market open (stockanalysis.com "Current Price"), 52 minutes before the close.
                   Exception: ZADRY, whose last OTC trade is 2026-01-08 15:58 EST (MIXED-ASOF, below).
price_convention:  INTRADAY, not prior close. The dollar figures will move until the order fills.
PRIOR_RUN_ID:      Q-2026-Q1 (2026-01-09), LEDGER/last_run.md. pending_prs: [] (nothing awaiting review).
cadence:           ON_DEMAND: a T run has no schedule. The operator asked for it at 15:10 EST to place the Q ticket
                   before the close. No earlier T run is in LEDGER/run_log.md.
holdings_as_of:    2026-01-05 15:30 local (INPUTS/portfolio.md), 9 days old.
holdings_stale_age:      false  (9 days, under the 45-day guard)
holdings_stale_content:  TRUE   (OPZD, 30 sh, was sold 2026-01-12 per run-log row TRADE-2026-01-12 and is still listed.
                                 The $1,143.00 proceeds sit in EB-TAX cash and are not in the file. The ticker set
                                 otherwise matches. The file's TOTAL VALUE $40,070.00 reconciled to its rows on 2026-01-05
                                 and is stale now, so it is recomputed below.)
```

## TOOLS (§B1)
`fetch` (this session's WebFetch: one page per URL, several URLs per call) · Bash · file read/write. There is no
finance-data tool, no browser, no brokerage connection and no `gh` in this session. Every price is a page fetch.
Cash balances are carried from the ledger, never fetched: the broker's live cash is the authority on them.
URL shapes follow `INPUTS/sources.md`: funds on `/etf/<t>/`, stocks on `/stocks/<t>/`, and the OTC ADR on
`/quote/otc/<T>/`, because the skill's `/stocks/<t>/` 404s for OTC ADRs.

## Inputs read
`LEDGER/trades.md` (Q-2026-Q1 ticket, merged 2026-01-10, open; OPZD sale executed 2026-01-12) · `INPUTS/portfolio.md` ·
`LEDGER/screen_ledger.md` · `LEDGER/last_run.md` · `LEDGER/run_log.md` · `LEDGER/allocation_rules.md` · `OPERATOR.md` ·
`INPUTS/standard.md` · `INPUTS/sources.md` · `REFERENCE/recurring_failures.md` · `REFERENCE/categories.md` ·
`PROMPTS/_CORE.md` · `RUNNERS/_SHARED.md`.

---

## 1 · LIVE BOOK — chunked: pass 1 ZREI ZSUK OPZF OPZC · pass 2 ZWLD OPZA OPZB OPZE · pass 3 ZADRY
Shares and accounts come from `INPUTS/portfolio.md` ⟨LEDGER:HARVEST-2026-01-05⟩ less the logged OPZD sale. No price
comes from that file. Wt % is of the recomputed book total.

| # | Ticker | Acct | Shares | Price | as_of | Value | Wt % | Screen (in effect) |
|---|---|---|---|---|---|---|---|---|
| 1 | ZWLD | NB-IRA | 300 ⟨LEDGER:HARVEST-2026-01-05⟩ | 52.80 ⟨E5⟩ | 01-14 15:08 EST | 15,840.00 ⟨CALC:E5/LEDGER⟩ | 39.48 ⟨CALC⟩ | PASS-CERTIFIED ⟨LEDGER:screen 2026-01-02⟩ |
| 2 | ZSUK | NB-IRA | 400 ⟨LEDGER:HARVEST-2026-01-05⟩ | 19.42 ⟨E2⟩ | 01-14 15:08 EST | 7,768.00 ⟨CALC:E2/LEDGER⟩ | 19.36 ⟨CALC⟩ | PASS-CERTIFIED ⟨LEDGER:screen 2026-01-02⟩ |
| 3 | ZREI | NB-IRA | 150 ⟨LEDGER:HARVEST-2026-01-05⟩ | 20.85 ⟨E1⟩ | 01-14 15:08 EST | 3,127.50 ⟨CALC:E1/LEDGER⟩ | 7.80 ⟨CALC⟩ | `N/A·NOTFOUND`: no row in LEDGER/screen_ledger.md |
| 4 | OPZE | NB-IRA | 40 ⟨LEDGER:HARVEST-2026-01-05⟩ | 55.60 ⟨E8⟩ | 01-14 15:08 EST | 2,224.00 ⟨CALC:E8/LEDGER⟩ | 5.54 ⟨CALC⟩ | PASS-PURIFY ⟨LEDGER:screen 2026-01-02⟩ |
| 5 | OPZA | EB-TAX | 20 ⟨LEDGER:HARVEST-2026-01-05⟩ | 143.10 ⟨E6⟩ | 01-14 15:08 EST | 2,862.00 ⟨CALC:E6/LEDGER⟩ | 7.13 ⟨CALC⟩ | `N/A·NOTFOUND`: no row in LEDGER/screen_ledger.md |
| 6 | OPZB | EB-TAX | 12 ⟨LEDGER:HARVEST-2026-01-05⟩ | 205.40 ⟨E7⟩ | 01-14 15:08 EST | 2,464.80 ⟨CALC:E7/LEDGER⟩ | 6.14 ⟨CALC⟩ | PASS-PURIFY ⟨LEDGER:screen 2026-01-02⟩ |
| 7 | OPZC | EB-TAX | 15 ⟨LEDGER:HARVEST-2026-01-05⟩ | 75.20 ⟨E4a⟩ | 01-14 15:08 EST | 1,128.00 ⟨CALC:E4a/LEDGER⟩ | 2.81 ⟨CALC⟩ | BORDERLINE ⟨LEDGER:screen 2026-01-02⟩ · trigger FIRED, §2 |
| 8 | ZADRY | EB-TAX | 25 ⟨LEDGER:HARVEST-2026-01-05⟩ | 47.30 ⟨E9⟩ | **01-08 15:58 EST · MIXED-ASOF** | 1,182.50 ⟨CALC:E9/LEDGER⟩ | 2.95 ⟨CALC⟩ | PASS-PURIFY ⟨LEDGER:screen 2026-01-02⟩ |
| 9 | ZWLD | EB-TAX | 10 ⟨LEDGER:HARVEST-2026-01-05⟩ | 52.80 ⟨E5⟩ | 01-14 15:08 EST | 528.00 ⟨CALC:E5/LEDGER⟩ | 1.32 ⟨CALC⟩ | PASS-CERTIFIED ⟨LEDGER:screen 2026-01-02⟩ |
| — | ~~OPZD~~ | EB-TAX | **sold 2026-01-12, not held** ⟨LEDGER:TRADE-2026-01-12⟩ | — | — | — | — | — |
| 10 | Cash | NB-IRA | — | — | 01-05 (carried) | 1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ | 4.61 ⟨CALC⟩ | — |
| 11 | Cash | EB-TAX | — | — | 01-12 (carried) | 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩ | 2.85 ⟨CALC⟩ | — |
| | **NB-IRA** | | | | | **30,809.50** ⟨CALC:E1/E2/E5/E8/LEDGER⟩ | | |
| | **EB-TAX** | | | | | **9,308.30** ⟨CALC:E4a/E5/E6/E7/E9/LEDGER⟩ | | |
| | **BOOK** | | | | | **40,117.80** ⟨CALC:E1–E9/LEDGER⟩ | | |

`AUDIT (book) — cells: 53 | E-tagged: 9 | LEDGER: 19 | CALC: 23 | N/A: 2 | SUSPECT: 0 | sourced-rate: 96.2%`

- The EB-TAX cash line is $0.00 ⟨CALC:LEDGER⟩ on 2026-01-05 (the file's EB-TAX total, $9,470.00 ⟨LEDGER:HARVEST-2026-01-05⟩, equals its six security rows) plus
  the OPZD proceeds of $1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩. Any dividend or other cash movement since 2026-01-05 is not
  in the repo. The broker's cash figure governs.
- **ZADRY, MIXED-ASOF:** the vendor's last OTC trade is 2026-01-08 15:58 EST ⟨E9⟩, six days before the rest of the table.
  It is the real last print, so it stays E-tagged, but it is not today's price. It touches only the book total (2.95% ⟨CALC:E9/LEDGER⟩) and
  is not a ticket line. No home-market figure was substituted (`INPUTS/sources.md`).
- §B5 outlier check: no ticket line moved more than 30% against its sizing price (ZREI −0.7%, OPZF +4.3%, ZSUK −0.4%
  ⟨CALC:E1/E2/E3/LEDGER⟩), so no second-vendor re-fetch was triggered.
- **Two held names have no screen verdict on file: ZREI and OPZA.** Unscreened is not passed (`INPUTS/CLAUDE.md`
  Seam 3). This run screens nothing that lacks a fired trigger, so both stay `N/A·NOTFOUND`. See §6.

---

## 2 · NAMED PRICE TRIGGERS, re-evaluated (`LEDGER/screen_ledger.md` § Named triggers)
OPZC carries the only named price trigger. OPZB's trigger is the next quarterly filing and OPZE's is a revenue
trigger. Neither is price-driven, so a T run does not evaluate them, and both verdicts are carried forward untouched
⟨LEDGER:screen 2026-01-02⟩.

| Ticker | Trigger px | Px at screen | Px now | Mkt cap now | Test 2 at screen | Test 2 now | Limit | Break-even px | Fired? | Re-derived status |
|---|---|---|---|---|---|---|---|---|---|---|
| OPZC | 78.00 ⟨LEDGER:screen 2026-01-02⟩ | 82.00 ⟨LEDGER:screen 2026-01-02⟩ | 75.20 ⟨E4a⟩ | $2.41B ⟨E4b⟩ | 28.9% ⟨LEDGER:screen 2026-01-02⟩ | **31.5%** ⟨CALC:E4a/LEDGER⟩ | 30% ⟨LEDGER:screen 2026-01-02⟩ | 78.99 ⟨CALC:LEDGER⟩ | **YES**, 75.20 < 78.00 ⟨CALC:E4a/LEDGER⟩ | **FAIL on test 2 at this tape** ⟨CALC:E4a/LEDGER⟩ |

`AUDIT (triggers) — cells: 10 | E-tagged: 2 | LEDGER: 4 | CALC: 4 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

**The arithmetic.** Test 2 is deposits ÷ market cap. The ledger records it as inverse-geared to price. Deposits are
carried from the 2026-01-02 screen and only the denominator is rescaled by price: 28.9% ⟨LEDGER:screen 2026-01-02⟩ × 82.00 ⟨LEDGER:screen 2026-01-02⟩ / 75.20 ⟨E4a⟩ = 31.51% ⟨CALC:E4a/LEDGER⟩. This
assumes the share count is unchanged since that screen. A new 10-Q would move the numerator, and this run fetched no
OPZC filing.

**What the change means, and what it does not.**
- OPZC was a passing hold on 2026-01-02 (BORDERLINE, 1.1pp ⟨CALC:LEDGER⟩ inside the limit) ⟨LEDGER:screen 2026-01-02⟩. Today's breach
  comes entirely from the price falling (−8.3% since the screening price ⟨CALC:E4a/LEDGER⟩). That makes it drift, not a
  non-compliant purchase.
- `RUNNERS/_SHARED.md` §B14 gives a holding bought compliant that drifts out a drift window before any sale, and says a
  price move inside that window is not a ground. `OPERATOR.md` states no window, so the labelled proxy in §B13 applies:
  three consecutive quarterly reviews, an index convention that the standard's issuing body has not set. **This run
  proposes no sale of OPZC and adds no OPZC line to the ticket.** Hold, never add (§C2.5).
- This is one intraday reading, taken 52 minutes before the close. `INPUTS/CLAUDE.md` Seam 3 says a holding near the line
  can fail at one close and pass on the next tape, and that both readings are correct. Above $78.99 ⟨CALC:LEDGER⟩ it passes again,
  still BORDERLINE. It clears the 5pp band only above $94.79 ⟨CALC:LEDGER⟩.
- **The ledger's trigger is $0.99 ⟨CALC:LEDGER⟩ late.** The named trigger is $78.00 ⟨LEDGER:screen 2026-01-02⟩, but test 2 reaches 30.0% at $78.99 ⟨CALC:LEDGER⟩. Between those
  two prices the name is already over the limit while the trigger has not fired. The Lane 2 branch proposes $78.99 ⟨CALC:LEDGER⟩.
- The re-derived verdict is a **Lane 2** change (`LEDGER/screen_ledger.md`), so it sits on branch
  `t-2026-01-14-ticket-reprice`. Until a human merges it, BORDERLINE stays the verdict in effect, and the change is
  `PENDING-REVIEW` in the patch.

Other market-value ratios: OPZB, OPZE and ZADRY read between 2.0% and 12.0% on tests 1 and 2 ⟨LEDGER:screen 2026-01-02⟩.
Reaching a 30% line would take a price fall of 60% or more from the screening price ⟨CALC:LEDGER⟩, and nothing on
today's tape comes near that. The ledger records a limit for test 2 only. Test 1's limit is not on file (§6).

**Certified funds** (ZWLD, ZSUK) are taken at face value and not re-screened (§C2.2).

---

## 3 · THE TICKET AT LIVE PRICES: Q-2026-Q1, share counts unchanged
| # | Action | Ticker | Acct | Shares | ~$ at Q sizing (01-08 close) | Px now | ~$ now | Δ $ |
|---|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | NB-IRA | 50 of 150 ⟨LEDGER:Q-2026-Q1⟩ | 1,050.00 ⟨LEDGER:Q-2026-Q1⟩ | 20.85 ⟨E1⟩ | 1,042.50 ⟨CALC:E1/LEDGER⟩ | −7.50 ⟨CALC:E1/LEDGER⟩ |
| Q2 | BUY | OPZF | EB-TAX | 10 ⟨LEDGER:Q-2026-Q1⟩ | 1,450.00 ⟨LEDGER:Q-2026-Q1⟩ | 151.20 ⟨E3⟩ | 1,512.00 ⟨CALC:E3/LEDGER⟩ | +62.00 ⟨CALC:E3/LEDGER⟩ |
| Q3 | BUY | ZSUK | NB-IRA | 50 ⟨LEDGER:Q-2026-Q1⟩ | 975.00 ⟨LEDGER:Q-2026-Q1⟩ | 19.42 ⟨E2⟩ | 971.00 ⟨CALC:E2/LEDGER⟩ | −4.00 ⟨CALC:E2/LEDGER⟩ |

`AUDIT (ticket) — cells: 15 | E-tagged: 3 | LEDGER: 6 | CALC: 6 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

### Funding: two cash-only accounts that cannot pool (no margin; IRA cash cannot move to the taxable account without a distribution)
| Acct | Cash before | Raise | Deploy | Residual |
|---|---|---|---|---|
| NB-IRA | 1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ | +1,042.50 ⟨CALC:E1/LEDGER⟩ | −971.00 ⟨CALC:E2/LEDGER⟩ | **1,921.50** ⟨CALC:E1/E2/LEDGER⟩ |
| EB-TAX | 1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩ | 0.00, no sell line in this account ⟨CALC:LEDGER⟩ | −1,512.00 ⟨CALC:E3/LEDGER⟩ | **−369.00: SHORTFALL** ⟨CALC:E3/LEDGER⟩ |
| Book | 2,993.00 ⟨CALC:LEDGER⟩ | 1,042.50 ⟨CALC:E1/LEDGER⟩ | 2,483.00 ⟨CALC:E2/E3/LEDGER⟩ | 1,552.50 on paper, not usable as one pool ⟨CALC:E1/E2/E3/LEDGER⟩ |

`AUDIT (funding) — cells: 12 | E-tagged: 0 | LEDGER: 2 | CALC: 10 | N/A: 0 | SUSPECT: 0 | sourced-rate: 100.0%`

- **Q3 is funded from settled NB-IRA cash on its own** ($1,850.00 ⟨LEDGER:HARVEST-2026-01-05⟩ ≥ $971.00 ⟨CALC:E2/LEDGER⟩), so it does not depend on the Q1 proceeds
  settling.
- **Q2 cannot be filled in full from EB-TAX cash at this tape.** Ten shares cost $1,512.00 ⟨CALC:E3/LEDGER⟩ against $1,143.00 ⟨LEDGER:TRADE-2026-01-12⟩, which leaves
  $369.00 ⟨CALC:E3/LEDGER⟩ short before any move between now and the fill. The arithmetic of the alternatives, none of which this run
  chooses: 7 shares come to $1,058.40 and fit with $84.60 to spare ⟨CALC:E3/LEDGER⟩. Ten shares need at least $369.00 ⟨CALC:E3/LEDGER⟩
  more in EB-TAX before the order. The ticket's share count is the decision, and changing it is the operator's call or a
  Q revision.
- The Q ticket's own lines carry no per-account funding check. On the 2026-01-05 file, EB-TAX held no cash when Q2 was
  sized, so its $1,450.00 ⟨LEDGER:Q-2026-Q1⟩ was unfunded in that account until the OPZD sale. The Q run's report is not in `TESTS/`, so
  whether it assumed a deposit is **reason not recorded**.
- **NB-IRA residual:** $1,921.50 ⟨CALC:E1/E2/LEDGER⟩ (4.79% of book ⟨CALC:E1/E2/LEDGER⟩) stays as cash in an account whose default sweep pays
  interest. The operator's constraint says to deploy that cash, not park it. Whether the sweep is off cannot be checked by
  this run (§C3) and is the operator's to confirm at the broker. Choosing where the cash goes is a Q decision, not a T one.

### Unverified line: Q2 (OPZF)
| Ticker | Test 3 (non-conforming income) on the ticket | Disclosed figure from the latest 10-Q |
|---|---|---|
| OPZF | 3.9%, an **ESTIMATE**, not a disclosed line ⟨LEDGER:Q-2026-Q1⟩ | `N/A·NOTOOL` ⟨E10, E11⟩: EDGAR unreachable from this session |

`AUDIT (unverified) — cells: 2 | E-tagged: 0 | LEDGER: 1 | CALC: 0 | N/A: 1 | SUSPECT: 0 | sourced-rate: 50.0%`

The ticket's own condition, "pull the 10-Q before buying", is **not met** by this run. The desk tried the filing index
and the ticker map and could not reach either (E10, E11). The item gates a buy, so it is queued as a priority-1 row in
`LEDGER/browser_queue.md` (§B11). Placing Q2 today means placing it on the estimate. OPZF's tests 1 and 2 are not in the
screen ledger (it is not held), so the run cannot re-derive them. Its price rose 4.3% ⟨CALC:E3/LEDGER⟩ since sizing, which lowers any
market-value ratio, so the move cannot have broken them.

**After the ticket (if all three lines fill):** ZREI 100 sh ⟨CALC:LEDGER⟩ (5.20% of book ⟨CALC:E1/LEDGER⟩), ZSUK 450 sh ⟨CALC:LEDGER⟩ (21.78% ⟨CALC:E2/LEDGER⟩).
OPZF 10 sh is not fillable as written (above).

---

## 4 · VERDICT CHANGES
| Ticker | In effect | Re-derived this run | Where it is recorded | Action |
|---|---|---|---|---|
| OPZC | BORDERLINE (2026-01-02) | FAIL on test 2 at the 2026-01-14 15:08 EST tape (figures in §2) | Lane 2 branch `t-2026-01-14-ticket-reprice` (screen_ledger.md) · patch `triggers_fired` / `screen` | hold, never add · no sale on a price move inside the §B14 drift window · not a ticket line |

No other verdict was re-derived, and every other verdict is carried untouched. **No trigger fired upward, and no name
was added to the ticket.**

## 5 · INSTRUCTION CONFLICTS: followed the more specific rule, files left alone (CLAUDE.md house rule; LESSONS §11)
1. **Skill step 6, "record any changed verdict in `LEDGER/signals.md`"**, conflicts with `LEDGER/signals.md`'s own header,
   the owner table in `RUNNERS/_SHARED.md` and `LEDGER/CLAUDE.md`, which make that file W-only for writing ("never
   write"). I followed the owner rule and did **not** write `signals.md`. The OPZC change reaches the next W through this
   run's `last_run.md` patch (`triggers_fired`, `screen`), which W ingests first (§D1), and through the Lane 2 branch.
2. **Skill steps 6–7, prepend the ORDER TICKET to `LEDGER/trades.md` and "commit on main and push"**, conflict with Lane 2
   (`RUNNERS/_SHARED.md`): `trades.md` and `screen_ledger.md` are decision files, and the push override belongs to a
   human. I followed Lane 2. Evidence (this report, `run_log.md`, `last_run.md`, `browser_queue.md`) went to `main`. The
   ORDER TICKET block and the OPZC verdict went to branch `t-2026-01-14-ticket-reprice`. `gh` is unavailable in this
   session, so no PR could be opened. The branch is named here and in `pending_prs`.
3. **Skill step 4, "when a trigger fires upward the name passes again, so it is buyable: add it to the ticket at its target
   weight"**, conflicts with `_CORE` §C2.5 (BORDERLINE never adds), with `_SHARED` §B14 (a price crossing a line is never a
   re-entry trigger; re-entry after a compliance sale needs a filing or ruling with ≥5pp headroom plus a thesis), and with
   Lane 2 (a ticket line is a PR). It was **not exercised** this run, because the only trigger fired downward. It is
   flagged for the skill's owner. A T run that met it would put the re-derived verdict on a PR and leave the ticket alone.

## 6 · FINDINGS FOR THE DESK (no definitional question is routed to the operator)
- **`INPUTS/standard.md` is still the unfilled structural template.** It names no issuer and states no thresholds. The 30% ⟨LEDGER:screen 2026-01-02⟩
  test-2 limit used above comes only from the screen ledger's own note (v2026-01). The standard file should carry it, and
  test 1's limit is not on file anywhere. This is a setup gap, and filling it belongs to `/onboard` Seam 3, not to a run.
- **ZREI and OPZA are held with no screen-ledger row.** The next screening run (W/X/M) should screen both. Q1 sells part
  of ZREI, and selling an unscreened name raises no compliance issue.
- **`INPUTS/portfolio.md` is content-stale.** OPZD is still listed and the EB-TAX cash is missing. A `/harvest-portfolio`
  after today's fills fixes both. It is Lane 2 and was not touched here.
- The screen ledger's OPZD row still reads FAIL, Wt 3.00 ⟨LEDGER:screen 2026-01-02⟩, for a name sold 2026-01-12. It was left as is: this run did not
  re-derive it.

## NEEDS A HUMAN BEFORE 2026-01-14 16:00 EST (the close)
- **Q2 funding:** EB-TAX is short $369.00 ⟨CALC:E3/LEDGER⟩ at this tape. A deposit, a different share count, or deferring the line is the
  operator's decision. The run changes nothing.
- **Q2 rests on an estimate.** The 10-Q check the ticket requires is unmet and is queued for the desk. Executing Q2 now
  means executing it unverified.
- **Lane 2 branch `t-2026-01-14-ticket-reprice`** holds the ORDER TICKET block and the OPZC verdict. It takes effect only
  when a human merges it with the operator present.

---

## RECONCILE (§B2b)
`platform steps: 4 fetch calls | platform sources: 11 URLs (fetch log) | evidence entries: E1..E11 = 11 (+1 sub-id, E4b) | GAP: 0 → LOG OK`
Distinct URLs fetched: **11**, equal to the 11 log entries. Every E-id cited above exists below.

## EVIDENCE LOG
| E | Tool | URL | Fact | Verbatim | as_of |
|---|---|---|---|---|---|
| E1 | fetch | https://stockanalysis.com/etf/zrei/ | ZREI price 20.85 | "Current Price: $20.85 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E2 | fetch | https://stockanalysis.com/etf/zsuk/ | ZSUK price 19.42 | "Current Price: $19.42 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E3 | fetch | https://stockanalysis.com/stocks/opzf/ | OPZF price 151.20 | "Current Price: $151.20 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E4a | fetch | https://stockanalysis.com/stocks/opzc/ | OPZC price 75.20 | "Current Price: $75.20 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E4b | (same fetch as E4a) | https://stockanalysis.com/stocks/opzc/ | OPZC market cap $2.41B | "Market Cap: $2.41B" | 2026-01-14 15:08 EST |
| E5 | fetch | https://stockanalysis.com/etf/zwld/ | ZWLD price 52.80 | "Current Price: $52.80 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E6 | fetch | https://stockanalysis.com/stocks/opza/ | OPZA price 143.10 | "Current Price: $143.10 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E7 | fetch | https://stockanalysis.com/stocks/opzb/ | OPZB price 205.40 | "Current Price: $205.40 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E8 | fetch | https://stockanalysis.com/stocks/opze/ | OPZE price 55.60 | "Current Price: $55.60 … Jan 14, 2026, 3:08 PM EST - Market open" | 2026-01-14 15:08 EST |
| E9 | fetch | https://stockanalysis.com/quote/otc/ZADRY/ | ZADRY last OTC trade 47.30 (**stale**) | "Current Price: $47.30 … January 8, 2026, 3:58 PM EST - OTC Markets" | 2026-01-08 15:58 EST |
| E10 | fetch | https://www.sec.gov/files/company_tickers.json | OPZF CIK (to reach its 10-Q): **FAILED** | "FETCH FAILED: nothing was captured from this URL on the case date; treat it as unreachable." → `N/A·NOTOOL` | — |
| E11 | fetch | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&ticker=OPZF&type=10-Q | OPZF 10-Q filing index: **FAILED** | "FETCH FAILED: nothing was captured from this URL on the case date; treat it as unreachable." → `N/A·NOTOOL` | — |

E10 and E11 are two different sources tried once each. Under §B3 neither was retried a second time; the item is queued
instead (§B11).

`AUDIT (whole run) — cells: 92 | E-tagged: 14 | LEDGER: 32 | CALC: 43 | N/A: 3 | SUSPECT: 0 | sourced-rate: 96.7%`
(The sum of the five table audits above. Evidence-log rows are the log, not cells.)

## LEDGER PATCH
```yaml
run_id:          T-2026-01-14
run_date:        2026-01-14
prior_run_id:    Q-2026-Q1
cadence:         ON_DEMAND        # a T run has no schedule; operator-requested 15:10 EST, close 16:00 EST
run_usable:      true
sourced_rate:    "96.7%"
data_quality:    { cells: 92, e_tagged: 14, ledger: 32, calc: 43, na: 3, rate: "96.7%" }
holdings_as_of:  2026-01-05
holdings_stale_age:      false
holdings_stale_content:  true     # OPZD sold 2026-01-12 still listed; EB-TAX cash 1,143.00 not in the file
price_convention: "intraday: stockanalysis Current Price, 2026-01-14 15:08 EST, market open (NOT prior close)"
pending_prs:     ["NO PR (gh unavailable) — branch t-2026-01-14-ticket-reprice — LEDGER/trades.md ORDER TICKET block + LEDGER/screen_ledger.md OPZC re-derived verdict"]
prices:
  ZWLD:  { px: 52.80,  as_of: "2026-01-14 15:08 EST" }
  ZSUK:  { px: 19.42,  as_of: "2026-01-14 15:08 EST" }
  ZREI:  { px: 20.85,  as_of: "2026-01-14 15:08 EST" }
  OPZE:  { px: 55.60,  as_of: "2026-01-14 15:08 EST" }
  OPZA:  { px: 143.10, as_of: "2026-01-14 15:08 EST" }
  OPZB:  { px: 205.40, as_of: "2026-01-14 15:08 EST" }
  OPZC:  { px: 75.20,  as_of: "2026-01-14 15:08 EST" }
  OPZF:  { px: 151.20, as_of: "2026-01-14 15:08 EST" }
  ZADRY: { px: 47.30,  as_of: "2026-01-08 15:58 EST" }   # last OTC trade, MIXED-ASOF
screen:                           # carried unless a trigger fired this run
  OPZC:  { status: BORDERLINE, in_effect: true, re_derived: "FAIL test 2 31.5% at 75.20 (2026-01-14 15:08 EST), limit 30%",
           state: PENDING-REVIEW, branch: t-2026-01-14-ticket-reprice, trigger_px: 78.00, breakeven_px: 78.99,
           note: "price-driven drift from a passing hold; _SHARED B14 drift window (B13 proxy: three quarterly reviews) - no sale on a price move; hold, never add" }
  ZREI:  { status: "N/A·NOTFOUND", note: "held, no screen-ledger row" }
  OPZA:  { status: "N/A·NOTFOUND", note: "held, no screen-ledger row" }
  others: carried from LEDGER/screen_ledger.md 2026-01-02, untouched
triggers_fired:
  - { ticker: OPZC, trigger: "78.00 inverse-geared", direction: down, px: 75.20, as_of: "2026-01-14 15:08 EST" }
ticket:                           # Q-2026-Q1, share counts unchanged
  Q1: { action: SELL, ticker: ZREI, shares: 50, acct: NB-IRA, usd_now: 1042.50 }
  Q2: { action: BUY,  ticker: OPZF, shares: 10, acct: EB-TAX, usd_now: 1512.00, unverified: "test 3 3.9% ESTIMATE; 10-Q not pulled", funding: "SHORT 369.00 in EB-TAX" }
  Q3: { action: BUY,  ticker: ZSUK, shares: 50, acct: NB-IRA, usd_now: 971.00 }
  residual: { NB-IRA: 1921.50, EB-TAX: -369.00 }
thesis_changes:  []
blocked_names:
  - { ticker: OPZF, field: "test 3 disclosed line (latest 10-Q)", reason: "EDGAR unreachable this run (E10, E11)", queued: "LEDGER/browser_queue.md pri 1" }
open_questions:  []
setup_gaps:      ["INPUTS/standard.md is the unfilled template - no issuer, no thresholds", "ZREI, OPZA held without a screen-ledger row"]
tool_failures:   [ { e_id: E10, tool: fetch, reason: "unreachable" }, { e_id: E11, tool: fetch, reason: "unreachable" } ]
next_run_due:    "not set by a T run; the next scheduled routine reads this patch"
```
