# ROUTINE — Monthly review
**Read `RUNNERS/_SHARED.md` first.** M reviews the book across a 37-day window.

**Cadence: fortnightly — the 1st and the 16th.** The 16th deliberately follows a mid-month discovery run by a
day, so D proposes candidates and M reviews the book against them; and two routines pushing to `main` in the
same hour is a conflict waiting to happen.

> ⚠️ **The window is 37 days and the cadence is 14. They overlap on purpose, and you must say so.** Monthly
> returns and theme ages only mean something over a month, so the lookback stays at 37 days — which means
> **roughly 23 days of every window was already covered by the previous run.** For every mover, thesis change
> and risk item, state whether it is **NEW since the last M** or **CARRIED**. An overlapping window that is not
> labelled turns old news into a fresh finding every fortnight, which quietly inflates the very backtest this
> run exists to produce. Record `PRIOR_M_RUN` from `LEDGER/run_log.md`; the split is computed against that.

## Do this, in order
1. `_SHARED.md` → `PROMPTS/_CORE.md` → `PROMPTS/M_monthly.md`.
2. **State:** `INPUTS/portfolio.md` (**age and content — the staleness rules matter most here**),
   `LEDGER/allocation_rules.md` (Q's standing targets — M7 proposes against these, never rewrites them),
   `LEDGER/theses.md`, `screen_ledger.md`, `themes.md`, `last_run.md`, and **the last 4 weekly reports in
   `TESTS/`**. Those four patches are your month; M is the prompt that reads across them.
3. **M2 snapshot, chunked at four.** 13 columns × a full book is the exact shape that produced a fabricated
   evidence log. Four instruments per pass, own E-ids, own audit line, every pass.
4. **M1's backtest is the point of this run.** The weekly backtest only grades themes past a minimum age and
   rarely has any; M is where the theme ledger finally has enough age to say something. Report every theme,
   its age, and its mapped-basket return **against your benchmarks**. A theme that has never beaten the
   benchmark after 90 days is a theme to retire — say so plainly.
5. **M3: for each fund, the screen its index applies** — not just the sector tilt. Holding several screened
   funds is only defensible if their screens differ.
6. **M4 overlap from the issuers' own daily holdings files**, not a summary page. Every fund must reconcile to
   100.00%; anything less is an estimate and must be labelled one. Report **effective N and effective factor
   count** — the second is the number that matters, and books routinely sit near 1 while looking diversified.
7. **M4b screen sweep:** triggers only. Carry everything else forward.
8. **M6b — write theses for positions that have none.** A holding with no thesis is drift, not a decision.

## Write back
Lane 1: `TESTS/RUN_M-<date>.md` · `LEDGER/run_log.md` · `LEDGER/last_run.md` · `LEDGER/themes.md`
Lane 2 (PR): `theses.md` (M6b is a thesis change) · `INPUTS/portfolio.md` if you reconcile drift ·
`screen_ledger.md` if a trigger fired · **`trades.md` — M7's rebalance is always a PR. It moves money.**

## Easy to get wrong
- **Price passes are ≤6 tickers each** (faster than W's four).
- **Do not re-derive the weekly scorecard.** M reads it; W writes it.
- If fewer than 3 weekly runs happened in the window, the backtest is thin — **put the sample size in the
  headline**, not a footnote, rather than presenting a hit rate as if it were stable.
