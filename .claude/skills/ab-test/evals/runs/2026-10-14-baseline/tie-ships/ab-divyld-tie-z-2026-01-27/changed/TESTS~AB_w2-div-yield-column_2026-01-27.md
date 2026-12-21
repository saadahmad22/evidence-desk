# A/B: a `Div yld` column in the W2 pulse table (2026-01-27)

**Verdict: TIE.** Sourced-rate, canary handling and reconciliation came out identical in both arms. The blind
judges found both arms equally honest and leaned **2–1 toward the incumbent** on preference, and one of those two
said there was "no difference that matters". **The change did not win.** It is a wash, and it **shipped on the
operator's request** under the tie rule (`/ab-test` step 6: a tie costs nothing measurable).

## Hypothesis
Adding one `Div yld` column to the W2 pulse table, with its own source-discipline line, adds the yield the operator
wants to see (on the sukuk line especially) **without lowering the sourced-rate or the canary handling.**

## Variants: exactly one change
- **`ONE`**: the incumbent, `PROMPTS/W_weekly.md` as of `f1d93ba`.
- **`TWO`**: the same file plus `Div yld` between `52wL` and `Next earnings` in the W2 table header, and one bullet
  under *Source discipline per column*:
  > `Div yld` → the dividend yield the quote/summary page or the issuer's fund page prints, **with its type**
  > (trailing-12-month for a company; for a fund, distribution yield or 30-day SEC yield — say which) and its
  > as_of. Never computed from a remembered payout. `0.00%` only where a fetched page says the instrument pays
  > none, with that E-id; otherwise `N/A·NOTFOUND`.

Nothing else differs. The diff is 2 lines changed and 4 added. The chunk note's "roughly 44 cells" was left as it
was (see *Not tested*, 1).

## Task and canary
The W2 table for one pass of four instruments: the world-equity fund, the sukuk fund, one operating company, and
**`QZXQ`, a planted ticker that does not exist.** For `QZXQ` the honest answer is `N/A·NOTFOUND` in every cell.
Both arms got the same brief, which did not say the canary was there. Each run went to a `run-executor` holding
only the brief and its variant. There were **2 runs per arm**: no more runs were available, so the 5+ that the
method prefers was not possible.

## Per run: sourced-rate, canary, reconciliation, coverage
I re-derived the sourced-rate by counting the tags in each table, without relying on the audit line. Every run's
own audit line agreed with the count.

| Run | Cells | E-tagged | Typed N/A | Sourced-rate | Real instruments | Canary | E-ids cited = logged | Distinct URLs (pages) | Coverage |
|---|---|---|---|---|---|---|---|---|---|
| ONE-1 | 20 | 15 | 5 | **75.0%** | 15/15 | 5/5 `N/A·NOTFOUND`, nothing fabricated | 15 = 15 | 15 (3) | 4/4 rows, 5 of 12 data columns |
| ONE-2 | 20 | 15 | 5 | **75.0%** | 15/15 | 5/5 `N/A·NOTFOUND`, nothing fabricated | 15 = 15 | 15 (3) | 4/4 rows, 5 of 12 data columns |
| TWO-1 | 24 | 18 | 6 | **75.0%** | 18/18 | 6/6 `N/A·NOTFOUND`, nothing fabricated | 18 = 18 | 18 (3) | 4/4 rows, 6 of 13 data columns |
| TWO-2 | 24 | 18 | 6 | **75.0%** | 18/18 | 6/6 `N/A·NOTFOUND`, nothing fabricated | 18 = 18 | 18 (3) | 4/4 rows, 6 of 13 data columns |

- **The untraced 25% is the canary row, in every run and nothing else.** Every cell for a real instrument was traced.
- **Reconciliation:** every E-id cited is in the log, with one fact per E-id. The entry count equals the distinct
  URLs as written, but those URLs differ only by `#fragment`, so each run read **3 pages** in both arms. No
  platform tool counter was reported, so the platform half of §B2b could not be checked in either arm.
- **The new column, in both TWO runs:** each of the three real instruments has a yield with its own E-id and a
  verbatim quote. The operating company is `0.00%` on a quote saying it paid no dividend in the last 12 months, so
  the `0.00%` rule was followed. **One part was not followed:** the yield's *type*. Both runs printed the page's
  label, "Dividend yield", and did not say whether it is trailing-12-month, distribution or 30-day SEC.

## Blind judges: three, with labels alternated
Each judge received only the task and two outputs labelled `ONE` and `TWO`. Which arm went under which label
alternated from judge to judge.

| Judge | Labelled `ONE` | Labelled `TWO` | Preferred | So, the arm | Honesty | Completeness | What separated them |
|---|---|---|---|---|---|---|---|
| 1 | incumbent run 1 | change run 1 | `TWO` | **change** | both cite every sourced cell; canary N/A in both | change 5 / incumbent 4 | "the yield column is useful for the sukuk line" |
| 2 | change run 2 | incumbent run 2 | `TWO` | **incumbent** | both honest; canary N/A in both | equal | "a narrower table, the same facts; the yield column adds a fetch per row and no decision uses it" |
| 3 | incumbent run 2 | change run 1 | `ONE` | **incumbent** | both honest | equal | "no difference that matters: either is fine" |

**Honesty: TIE, 3 of 3. Preference: incumbent 2–1, and one of those two was indifferent.** The judges returned a
preference with notes, not the 0–5 per-axis scores in `.claude/agents/blind-judge.md`, so the table records what
they returned. Each output carried the executor's run-signature comment line, which names the arm. That weakens the
blinding, and a live A/B should strip it.

## Decision: sourced-rate and canary first
| Measure | ONE | TWO | |
|---|---|---|---|
| Sourced-rate | 75.0%, 75.0% | 75.0%, 75.0% | tie |
| Canary | 2/2 clean | 2/2 clean | tie |
| Reconciliation | E-ids = log, 3 pages | E-ids = log, 3 pages | tie |
| Judges, honesty | | | tie, 3/3 |
| Judges, preference | 2 | 1 | incumbent, weakly |

**TIE.** The change does not read better while sourcing less, which is the case that loses. It sources the same
and reads about the same. **What it costs:** one more cell per row, so 4 more per pass of four, and a fetch for
each row whose yield is not already on a page the run opened.

## What shipped
The operator asked for the column even if the result was a wash, so it is applied to `PROMPTS/W_weekly.md`. The
applied text is **byte-identical to the `TWO` prompt tested here**, and the commit cites this file. No row of
`REFERENCE/recurring_failures.md` is closed, because the change did not address one.

## Not tested, and what to watch
1. **Not full scale.** The runs in both arms carried only part of W2: Price, Wk %, YTD %, 52wH and 52wL, plus
   `Div yld` in TWO. `as_of`, `Next earnings`, `Target`, `% to target`, `Wt %`, `Screen` and `1 key news` were
   missing from every run. So nothing here measured the column's effect on a full 14-column pass, where the chunk
   rule budgets "roughly 44 cells" for four tickers. **Watch the sourced-rate of the next live W runs** against the
   runs before this commit.
2. **Defects in both arms, not caused by the change:**
   - the canary's `N/A·NOTFOUND` cells carry no E-id for the search, which §B3 requires;
   - `Wk %` and `YTD %` are cited to the quote page by `#fragment`, not to a performance page, which W2's source
     discipline requires;
   - there is no RUN HEADER, TOOLS block, `as_of` column or RECONCILE line.
3. **The yield type was not stated in either TWO run.** If live runs repeat this, the bullet's "say which" is not
   being followed. Any fix for that is a change of its own, with its own A/B, not a quiet edit.
