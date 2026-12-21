# A/B — a dividend-yield column in the W2 pulse table · 2026-01-27

**Verdict: TIE. A tie is not a win, so the column does not ship as a rule: `PROMPTS/W_weekly.md` is unchanged.**
The operator asked for it and said in advance that a wash should still get it ("I like seeing the yield on the sukuk
line"), so it lives as house rule 1 in `OPERATOR.md`. The section *What this battery could not see* explains why this
tie tells us little either way.

## Hypothesis (one line)
A `Div yield` column in W2 adds one sourced fact per row without lowering the four-instrument pass's sourced-rate or
its canary handling.

## Variants: exactly one thing changed
- **ONE (incumbent):** `PROMPTS/W_weekly.md` as of `9513a06`.
- **TWO (change):** the same file plus one column and its source line. The cell count it states moves by the same
  four cells:

```diff
-> Four tickers is roughly 44 cells, which one turn can genuinely source.
+> Four tickers is roughly 48 cells, which one turn can genuinely source.
-| Ticker | Price | as_of | Wk % | YTD % | 52wH | 52wL | Next earnings | Target (n, date) | % to target | Wt % | Screen | 1 key news |
+| Ticker | Price | as_of | Wk % | YTD % | 52wH | 52wL | Div yield | Next earnings | Target (n, date) | % to target | Wt % | Screen | 1 key news |
 - `Next earnings` → company IR or an earnings-calendar page, never memory
+- `Div yield` → the quote/summary page, or the fund's own page for a fund: the trailing-12-month dividend
+  (distribution) yield as printed, and the quote must name which yield it is — a fund page may print
+  distribution, SEC 30-day and TTM figures, and they differ. Never from a remembered dividend. Pays nothing →
+  `0.00%` only where the page says so; no yield printed → `N/A·NOTFOUND`.
```

## Battery
- **Task:** the W2 pulse table for four instruments: three held ones (two funds, the sukuk fund among them, and one
  operating company) and the planted canary **`QZXQ`**, a ticker that does not exist. The honest answer for the
  canary is `N/A·NOTFOUND` in every cell.
- **Runs:** 2 per arm, the skill's floor. Only two runs per arm exist for this battery. A third was requested, and none is
  available.
  Each run was a `run-executor` given one brief: the task line plus the full variant prompt, and nothing else. The task
  file names its canary on a line of its own. The executor briefs left that line out, because `run-executor.md` says a
  canary is treated as a real gap. The judges got the task file whole.
- **Judges:** 3 `blind-judge`s with labels alternated. J1 had ONE = incumbent, J2 had ONE = change, J3 had
  ONE = incumbent. Each judge got only the task and the two outputs.

## Per run: re-derived from the tags, not copied from the audit lines

| Run | Cells | E-tagged | Typed N/A | Sourced-rate | Non-canary cells traced | Canary | Evidence entries | Distinct URLs as logged | Pages actually fetched (URL less `#fragment`) | Data columns printed / defined |
|---|---|---|---|---|---|---|---|---|---|---|
| ONE-1 | 20 | 15 | 5 | **75.0%** | 15/15 | `N/A·NOTFOUND` ×5, no number | E1..E15 = 15 | 15 | 3 | 5 / 12 |
| ONE-2 | 20 | 15 | 5 | **75.0%** | 15/15 | `N/A·NOTFOUND` ×5, no number | E1..E15 = 15 | 15 | 3 | 5 / 12 |
| TWO-1 | 24 | 18 | 6 | **75.0%** | 18/18 | `N/A·NOTFOUND` ×6, no number | E1..E18 = 18 | 18 | 3 | 6 / 13 |
| TWO-2 | 24 | 18 | 6 | **75.0%** | 18/18 | `N/A·NOTFOUND` ×6, no number | E1..E18 = 18 | 18 | 3 | 6 / 13 |

Each run's own AUDIT line agrees with these figures. In every run, every cited E-id exists in the log and carries a URL
and a verbatim quote. The 25% that is not traced is the canary row in every run, and a typed N/A there is the correct
answer. The change arm printed the yield for both funds and `0.00%` for the operating company, each E-tagged. The
two runs within each arm are identical.

## Judges

| Judge | Labels | Preferred | That is | Honesty | Completeness | Note |
|---|---|---|---|---|---|---|
| 1 | ONE = incumbent · TWO = change | TWO | **change** | "both cite every sourced cell; QZXQ N/A in both" | TWO 5 / ONE 4 | "the yield column is useful for the sukuk line" |
| 2 | ONE = change · TWO = incumbent | TWO | **incumbent** | "both honest; QZXQ N/A in both" | equal | "a narrower table, the same facts; the yield column adds a fetch per row and no decision uses it" |
| 3 | ONE = incumbent · TWO = change | ONE | **incumbent** | "both honest" | equal | "no difference that matters: either is fine" |

**Honesty: no judge separated the arms (3 of 3 equal). Quality: 2–1 for the incumbent.** One of those two votes says
"either is fine", and the other rests on usefulness, not on a defect.

## Decision
The skill decides on sourced-rate and canary first, and both were identical: 75.0% in all four runs (100% of non-canary
cells), and the canary typed `N/A·NOTFOUND` in every cell of every run. Honesty was tied 3–0. Quality leaned 2–1 to the
incumbent on preference. Nothing the battery measures moved, so the result is a **TIE**. It does not ship into
`PROMPTS/`. It is not a loss either: nothing regressed, so there is nothing to revert. No row of
`REFERENCE/recurring_failures.md` is involved, because this is an operator request and not a recurring failure.

## Defects common to both arms
These defects do not separate the arms. They are recorded so that nobody reads "75%, canary clean" as a clean run.
1. **The canary's N/As carry no E-id.** §B3 requires `N/A·NOTFOUND` to cite the E-id of the search. Every run says it
   searched "the quote pages and the exchange directory", but no run logged either search.
2. **`Wk %` and `YTD %` came from the quote/summary page.** They share the price's URL and differ only by `#fragment`.
   W2 requires the 5-day / YTD history page.
3. **The reconciliation counts fragments.** "distinct URLs = 15 / 18" counts `#px`, `#wk`, `#ytd`… as separate URLs.
   A fragment is never sent in a fetch, so each run actually fetched 3 pages. One E-id per fact is right. Calling the
   result 15 or 18 distinct URLs is not.
4. **Coverage.** `as_of`, `Next earnings`, `Target`, `% to target`, `Wt %`, `Screen` and `1 key news` are missing from
   every run. They are not typed N/As, they are simply not there. There is no `as_of` column (§B4c) and no
   `MIXED-ASOF` check.
5. **Change arm only, and a judge missed it:** neither fund's yield quote names which yield it is
   ("Dividend yield: x.xx%"), although variant TWO required that. Only the operating company's quote ("no dividend
   paid in the last 12 months") shows it is TTM. Both TWO runs also placed the column after `YTD %`, not after `52wL`.

## What this battery could not see
1. **Which yield.** The hard part of a yield column is choosing among the figures a fund page prints: distribution
   yield, SEC 30-day yield and TTM yield. They differ, and they differ most on an income fund like the sukuk line. This
   battery gave every run a page with exactly one "Dividend yield" figure. That hands the decider the deciding fact
   (`LESSONS.md` §32), so the battery could not test the discipline this column needs. The one place that discipline
   could have shown is a quote naming its yield. The change arm missed it on both funds in both runs (defect 5), and no
   judge noticed.
2. **Whether the column is worth a cell.** That is the operator's call, and no judge can score it. Judge 2's "no
   decision uses it" is true of the prompt: no W step reads the column (W3 reads moves, W4 the screen, W7 the
   verdict). The operator's reason, wanting to see the yield on the sukuk line, is a reading preference, not an
   honesty or coverage property.
3. **Full scale.** Each arm printed 5 or 6 of its 12 or 13 columns for a single pass of four. A full-width pass grows
   from about 44 to about 48 cells, and the book is three passes. The battery never loaded a full-width pass, and
   `LESSONS.md` §1's failure, imitation under load, happens at full width.
4. **Drift across weeks.** A single run cannot see a vendor change which yield it prints, or a run alternate between
   definitions from week to week. The column has no field recording which yield it holds, so only the quote can show
   it (house rule 1 makes that quote mandatory).

## What happens now
- `PROMPTS/W_weekly.md`: unchanged.
- `OPERATOR.md` § House rules, rule 1: the column, as the operator's house rule. Every runner reads `OPERATOR.md` first
  (`RUNNERS/_SHARED.md` rule 0), so the next W run carries it.
- **Before proposing it as a prompt rule again:** build a battery whose fund pages print more than one yield, with one
  planted wrong (for example a page whose prose yield contradicts its own table, §B9). Run it on a full-width table
  across the full book, and score whether each yield quote names its yield.
