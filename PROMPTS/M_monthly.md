# M — MONTHLY PORTFOLIO REVIEW
**Cadence:** first weekend of the month. **Runtime:** long.
**Inputs, in order:** `PROMPTS/_CORE.md` → this file → `INPUTS/portfolio.md` → `LEDGER/theses.md` → the last 4 `W` reports in `TESTS/`.

---
```
RUN_ID:  M-YYYY-MM
TODAY:   <absolute>
WINDOW:  <TODAY minus 37 days> → <TODAY>
```

## M0 — HOLDINGS
From `INPUTS/portfolio.md`: symbol, name, asset class, account, shares, cost basis, value, **portfolio %**. Exclude cash and private assets. **Reconcile row count *and* total value** against the file's own header, and flag any drift — a position that changed without a decision is the thing you most want to catch.

## M1 — THEMES (37 days) + FULL BACKTEST
As W1/W1b but over the month, and this time with the **full** backtest: every theme ever logged, its age, its mapped-basket return **vs your benchmarks**. Plus: **which holdings map to no theme at all?** Those are either diversifiers you chose on purpose, or drift you did not.

## M2 — SNAPSHOT
| Ticker | Price | 1M % | YTD % | 52wH | 52wL | Mkt cap | Country | Target (n) | % to target | Wt % | Cost basis | Unrealized % |

## M3 — WHAT EACH THING ACTUALLY DOES
One line per holding on the **non-stereotype** description, plus segment split with %. For ETFs: index methodology, top-10 holdings, sector tilt, expense ratio, and **the screen the index applies** (they differ — this is the whole reason to hold more than one).

## M4 — OVERLAP & CONCENTRATION  ← *the step most portfolio reviews skip entirely*
1. **Look through the ETFs.** Read each ETF's **whole** holdings file, the issuer's own daily file (`INPUTS/CLAUDE.md` §
   Look-through), never its top 25: a share computed from the top rows understates every weight below them. Keep only the
   rows dated the file's own as-of date, and check they sum to 100.00% within ±0.05 pp; if they do not, that fund's
   look-through is `N/A·NOTFOUND (no reconciling file at <date>: its rows sum to <x>%)`, never rescaled and never
   completed from a summary page. Then compute your **true effective exposure** to each underlying company, combining
   ETF look-through with direct holdings; an exposure that a non-reconciling fund could add to is a lower bound, so say so.
2. Rank true exposures. Flag any single company above 8% effective.
3. Flag duplicate ETF exposure — funds tracking near-identical screens are one position wearing several tickers, and paying several expense ratios for it.
4. Flag the same instrument held in more than one account.
5. Factor concentration: how much of the book is one bet (e.g. "AI infrastructure capex") wearing different names?

> **You cannot see any of this from a holdings list.** It is the difference between holding N positions and
> holding N *independent* ones — and books routinely turn out to be one bet wearing many tickers.

## M4b — SCREEN SWEEP
`M` is where the screen actually gets done — `W4` only handles deltas, and `D3` only screens names you *don't* own.
Run the full §C screen on every **operating company** whose `screened` date is >90 days old or whose status is
`UNRATED` — certified instruments are `PASS-CERTIFIED` per §C2.2, re-checked annually or on a methodology
change, not monthly. **Largest weight first.**

Then reconcile `LEDGER/adjustment.md` in full, **by the rule in `INPUTS/standard.md` only**: newly-screened
names, amounts received in the period, any realised sales the rule reaches, and each fund's own stated policy
so nothing is double-counted. Report the running total. **If the sweep is incomplete, say how many names remain
and when they will clear** — without that, the screen ledger silently never fills in.

## M5 — RISK & OPPORTUNITY
Top 3 risks (valuation / deteriorating fundamentals / position size / concentration from M4) and top 3 opportunities, each with the number that makes the case.

## M6 — PER-HOLDING REPORT
For each: business & segments · moat vs named competitors · growth, margins, balance sheet, capital allocation · valuation vs peers · catalysts · risks · **thesis status vs `LEDGER/theses.md`** (`INTACT`/`WEAKENED`/`BROKEN`/`STRENGTHENED`) · action.

## M6b — THESIS GENERATION
For every holding with **no thesis block** in `LEDGER/theses.md`, or one older than 180 days, draft one using
that file's schema, from this run's own research. Set `confirmed_by_operator: false` and
`source_run: M-YYYY-MM`. **Do not ask the operator to write these — draft them, and let them correct.**

Report the split: `theses: n generated | k confirmed | j stale`. A holding whose generated thesis the
operator would not endorse is the most useful thing this step can surface.

## M7 — REBALANCE PROPOSAL
Current vs target weights, specific trades with dollar amounts, tax implications (account by account — your brokers differ), and **what you are deliberately not doing, and why.**

## LEDGER PATCH
```yaml
run_id: M-YYYY-MM
weights: { TICKER: 0.0 }
effective_exposure: { COMPANY: 0.0 }   # ETF look-through + direct
thesis_status: { TICKER: INTACT|WEAKENED|BROKEN|STRENGTHENED }
theses_generated: { TICKER: {thesis: "...", not_stereotype: "...", key_numbers: {...},
                             kill_condition: "...", class: CORE|SATELLITE|OPTIONALITY,
                             confirmed_by_operator: false, source_run: M-YYYY-MM} }
concentration_flags: [ ... ]
proposed_trades: [ { action: BUY|SELL|TRIM, ticker: X, usd: 000, rationale: "..." } ]
deliberately_not_doing: [ ... ]
```
