# W — WEEKLY MONITOR
**Cadence:** weekly, pre-open. **Runtime:** ~15 min.
**Inputs, in order:** `PROMPTS/_CORE.md` → this file → `INPUTS/portfolio.md` → `LEDGER/last_run.md`.
Run it wherever the contract in `_CORE.md` can be honoured — the only hard requirement is real fetch access.

---

## RUN HEADER — fill this in first, before any analysis

```
RUN_ID:        W-YYYY-MM-DD
TODAY:         <resolved absolute date, e.g. 2026-01-15>
WINDOW_START:  <TODAY minus 7 days, absolute>
WINDOW_END:    <TODAY, absolute>
PRIOR_RUN_ID:  <from LAST_RUN, or NONE if first run>
```
Resolve these to **absolute dates before Step 1.** Never carry the phrase "last week" into a search query — it silently means different things to different tools and is a top source of wrong-window data.

**What was not checked is said first, by name, at any size of book.** The report's first line under its title, and the first line of
any message about it, once W4 is done:
`Not checked yet: <every held company whose status after this run is UNRATED, ACTIVITY-UNRESOLVED or N/A>. Nothing below says they are allowed.`
None → `Every company held has been checked.` The next line names every breach found. While a name stands in the first line, never write
that the book, or "all", passed or broke no rule: give the count (`2 of 12 checked`). `python3 scripts/audit_count.py --check <report>` refuses
a report that leaves one out.

---

## W0 — SCORECARD (grade last week before you predict this week)

For every signal in **`LEDGER/signals.md`** (the W-only register — *not* `last_run.md`, which other letters
overwrite), pull the price then vs. now and score it. Skip this only if the register is empty.

| Ticker | Signal given | Price then | Price now | Move | Correct? | What the miss teaches |
|---|---|---|---|---|---|---|

**Grade only signals whose `issued` date is ≥7 days old, and grade each signal once.**
A `HOLD` re-graded 52 times a year would dominate the denominator, and the running hit rate would measure how
many HOLDs you carry rather than whether you are any good at this.

Scoring — all six tokens, no gaps:
| Signal | Correct when |
|---|---|
| `BUY`, `ADD ON DIP`, `DOUBLE DOWN` | up, or flat within −2% |
| `SELL` | down |
| `TRIM` | down, **or** up less than your benchmark — trimming into a rip is a miss |
| `HOLD` | move within ±5% |

Output `HIT RATE: n/N (xx%) | RUNNING HIT RATE: n/N (xx%)`, carrying the running total from `LAST_RUN`, and
**re-derive the running total from the scorecard rather than incrementing blindly** — an arithmetic slip in a
carried string is permanent and invisible.

> One line of honesty required: if the running hit rate is under 50% after 8+ graded signals, say plainly that the weekly signal is not adding value and should be treated as commentary, not instruction.

---

## W1 — LITERATURE SCAN

**Read the mandate from `INPUTS/sources.md` § Mandate** — it names the source, its publication cadence, and its
known failure mode. Do not hardcode a source here.

**Get the cadence right, and check it.** An earlier version of this step assumed twice as many issues per week
as the source actually publishes, so every window looked like it was missing half its input. State the expected
count from the mandate, then state how many you actually opened.

**Cross the month boundary** when the window spans two months — fetch both index pages.
**Many publishers 403 plain fetchers.** If your fetch fails, say `N/A·PAYWALL — <source> blocked fetch`, then
fall back to searching for the issue headlines and cite what you actually find. **Do not invent themes.** A
hallucinated theme is worse than an absent one, because it launders a guess as a signal.

List every issue you actually opened, then:

| Theme | Status | Mapped holdings | Mapped non-holdings | Issues citing it |
|---|---|---|---|---|

`Status` = `NEW` (first seen this run) or `CONTINUING` (already in `LAST_RUN.themes`, carry its `first_seen` date).

**W1b — SIGNAL BACKTEST.** *This is the step that turns the mandate's hypothesis into knowledge.*
For every theme in `LAST_RUN.themes` with `first_seen` ≥30 days ago, compute the equal-weighted return of its
mapped tickers since `first_seen`, versus **your benchmarks** over the identical window.

| Theme | First seen | Days | Basket return | Benchmark 1 | Benchmark 2 | Excess |
|---|---|---|---|---|---|---|

If no theme is yet 30 days old, emit **`BACKTEST: not yet due — oldest theme is n days old`** and move on.
Do not silently omit this step; five weeks of quiet omission is how it never gets run at all.

Then state, in one sentence, whether the signal is currently earning its place. **The mandate encodes a belief
that some literature leads price. That belief is testable, and until it is tested it is a hunch that feels like
an edge.** `LEDGER/scorecard.md` carries a pre-committed rule for when to demote it.

---

## W2 — PULSE TABLE

One row per instrument in `INPUTS/portfolio.md`. **Do not use a hardcoded ticker list** — read the file.

> **CHUNK THIS STEP. Four tickers per query, then continue.**
> Live-tested failure: asked for a full-book table of well over a hundred cells in a single turn, the model made
> 2 real tool calls and then wrote a 38-entry evidence log describing research it had not done. It did not
> refuse the impossible task — **it imitated the shape of having completed it.** An unfollowable instruction
> produces imitation, not refusal, and that is true of every step in this system, not just this one.
> Four tickers is roughly 44 cells, which one turn can genuinely source.
Skip any cash line (no ticker, no price action) but keep it in the weight denominator.
**Never monitor a hardcoded list** — a fixed list silently drifts away from the actual book, and then the report
is confidently about a portfolio nobody holds.

| Ticker | Price | as_of | Wk % | YTD % | 52wH | 52wL | Next earnings | Target (n, date) | % to target | Wt % | Screen | 1 key news |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Source discipline per column** — a spot-quote page does not carry every field, and asking it for one
produces a guess:
- `Price`, `52wH/L`, `Target`, `n` → a quote/summary page (marketbeat, stockanalysis, company IR)
- `Wk %`, `YTD %` → **the 5-day / YTD history page specifically.** Live-tested: all four tickers returned
  `N/A·NOTFOUND` for `Wk %` because the run queried spot quotes. That N/A was honest and correct — but the
  fix is to query the right page, not to accept the gap. Never derive `Wk %` from a remembered prior price.
- `Next earnings` → company IR or an earnings-calendar page, never memory
- `as_of` → the widest spread in the row; flag `MIXED-ASOF` above 3 days (§B4c)

Rules: §B tagging applies to every cell. ETF target = `N/A·NOCOVER`. `Wt %` = position ÷ total portfolio value. `Screen` = carry from `LAST_RUN.screen` unless W4 changed it.
`1 key news` is prose and still needs an E-id (§B7) — an unsourced news blurb is the original failure mode
wearing a different column heading.
Close with the §B8 audit line.

---

## W3 — MOVERS

Flag every row with `Wk %` ≥ +5% or ≤ −5%. For each:
1. **Cause** — the specific event, with date and source. Not "profit-taking" or "risk-off"; those are descriptions of the price, not causes of it.
2. **Mechanism check** — does this change *how the company makes money*, or only what people will pay for the same cash flows? Only the first can break a thesis.
3. **Thesis impact** — `INTACT` / `WEAKENED` / `BROKEN` / `STRENGTHENED`, and which stated kill-condition it moves toward.
4. **Signal** — `BUY` / `HOLD` / `SELL` / `ADD ON DIP` / `TRIM`.
5. **Falsifier** — what would have to happen for this signal to be wrong.

> **Three outcomes, not two.** If nothing moved ±5% *and* you have weekly-% for every row, write "no movers".
> If any row's weekly-% is N/A, write **"movers undetermined — n rows unpriced"** and name them. Never let a
> hollow week render as a calm one; that is the single place where missing data reads as reassurance.

---

## W4 — SCREEN DELTA

Triggers: **status is `UNRATED`** (never screened, or the screen changed: `_CORE` §C2.3), earnings released, major acquisition, large debt raise,
or a >25% price move since the last screen (if market value is the denominator, price alone can flip a ratio).

**Bootstrap rule — needed on first setup, and again for every new position:** while any holding is `UNRATED`,
do both steps each week until none remain. **A trigger-only design never starts**, because "never screened" is not an event that fires.
1. **A script looks at every unrated operating company, before you read about any**, whatever the size of the book. It uses no model and takes
   seconds: `python3 scripts/sec_balance_sheet_screen.py <every UNRATED ticker> --out-dir <a folder outside the project>`. No shell → read the
   files in the folder you were given; none given → say so under the first line. **The company is the one the file names** (the SEC's own
   ticker list), never the one a news search suggests. One row each, four a pass: company, form and date of the sheet, each figure the
   standard limits, its share, the limit. A share over the limit on every reading → **a breach, reported in this run as found**, with its
   figure and page: propose `FAIL`. All under → that test alone is met; the company stays `UNRATED` until its activity is read.
2. **Then the reading, in this order:** companies with a breach in step 1; then those with every figure met and only the activity open; then
   the rest; each group by weight. Read **two** a week; a book of four companies or fewer is read whole in its first run.

Where leases are read both ways, write it in words: `debt 44.8% without rent contracts (leases), 48.8% with them`.

**Two different procedures — do not confuse them:**
- **Certified instruments** → record the certification (§C2.2). One pass, no ratios, `PASS-CERTIFIED`.
  Recomputing a debt ratio on a fund is a category error: the fund has no operating debt.
- **Operating companies** → the full ratio screen from `INPUTS/standard.md`, its determinations included
  (`_CORE` §C5 — a verdict resting on one names it).

So the bootstrap queue is **the individual companies**, not the whole book — the certified sleeve is
one documentation pass, done once.

| Ticker | Trigger | Ratio that moved | Old → New | Status change | Action |
|---|---|---|---|---|---|

Then **update `LEDGER/adjustment.md`** — **strictly by the rule in `INPUTS/standard.md`, and no other.** If a
second standard is kept as a cross-check, record its figure *alongside*, clearly not as the operative number.
Emit: `ADJUSTMENT — period: $X.XX | running total: $Y.YY | blocked names: n`.
If statuses are still `UNRATED`, write **`NOT YET COMPUTABLE — n names unscreened`**, never `$0.00`.
Zero reads as "nothing owed"; the truth is "not yet known", and for an obligation those are very different.
If no triggers fired: "No screen triggers this week; last full screen <date>."

---

## W5 — CATALYSTS (next 14 days)

| Date | Event | Type | Names touched | Direction if surprise |
|---|---|---|---|---|
Types: earnings / macro / geopolitical / regulatory / product / lockup-or-insider.
Confirm every earnings date from the company IR page or a finance tool — **never from memory.** Wrong earnings dates are the most common silent error in this report.

---

## W6 — HIDDEN CATALYST (1–3 names)

Not a vibe — run the method. Every step must be **checkable with sources you can actually reach**:
1. Pick a holding whose price move this week is poorly explained by its headline narrative.
2. Break out revenue by segment (latest 10-Q/10-K) ⟨E⟩.
3. Identify which segment drives **incremental** revenue or margin YoY ⟨CALC⟩.
4. **Attention test** — count mentions of that segment in reachable sources: the last 2 earnings-call
   transcripts (management prepared remarks vs. the analyst Q&A — the gap between what management pushes
   and what analysts ask about *is* the signal), plus the last 5 news headlines about the company.
   Report the counts. `management_mentions: 14 | analyst_questions: 1 | headlines_mentioning: 0/5` ⟨E⟩
5. Underpricing candidate = segment is >10% of incremental growth **and** analyst_questions ≤1
   **and** headlines_mentioning ≤1. All three, with the counts shown.
6. If the method finds nothing, **say it found nothing.** A forced hidden catalyst is just a story.

> Paywalled analyst notes were the previous step-4 test. They are unreachable on this stack, so the number
> would have been invented — and it was the one fabricated number that directly authorized a trade.
> Earnings-call Q&A is public, countable, and measures the same thing: what the sell side is not asking about.

---

## W7 — VERDICT (3–5 sentences)

Backdrop · biggest risk (name it and size it) · biggest opportunity and the single ticker that best expresses
it · **one thing you would do this week with a small amount of new cash, or "nothing, hold cash" if that is the
honest answer.** The last clause matters: a prompt that always demands an action will always produce one.

---

## LEDGER PATCH (emit verbatim in this schema)

```yaml
run_id: W-YYYY-MM-DD
prior_run_id: <id or NONE>
run_usable: true              # false when sourced-rate <70%; next run must NOT use these prices as a baseline
price_convention: "prior close"    # keep constant; a silent change flips scorecard grades
hit_rate_this_run: "n/N"
running_hit_rate: "n/N"
data_quality: { cells: N, e_tagged: N, ledger: N, calc: N, na: N, rate: "xx%" }
suspect_cells: [ "TICKER.field: v1 ⟨E4⟩ vs v2 ⟨E9⟩" ]   # a LIST, not a count — next run re-checks these
prices: { TICKER: { px: 000.00, as_of: YYYY-MM-DD } }
# signals: — NOT in this file. Write them to LEDGER/signals.md (the W-only register) in the same run;
#           put `signals_written_to: LEDGER/signals.md` here so the reconciler can check it happened.
signals_written_to: LEDGER/signals.md
analyst_targets: { TICKER: { target: 000.00, n: 00, as_of: YYYY-MM-DD } }   # not `targets:` — that key is Q's allocation, and validate-patch.sh refuses it here
themes:
  theme_slug: { status: NEW|CONTINUING, first_seen: YYYY-MM-DD, tickers: [..],
                entry_basket: 000.00, entry_bench1: 000.00, entry_bench2: 000.00 }
                # store entry levels ONCE so W1b is two fetches a week, not a full history re-pull
screen:
  TICKER: { status: PASS|PASS-ADJUST|PASS-CERTIFIED|BORDERLINE|ACTIVITY-UNRESOLVED|FAIL|CONFLICT|UNRATED,
            debt_mc: "x%", cash_mc: "x%", nonconforming_rev: "x%", screened: YYYY-MM-DD,
            note: "on DET Q1 (T4)" }   # note: only when the verdict rests on a determination (_CORE §C5)
            # same shape as X's patch — one schema, so the two chains merge
adjustment: { period: 0.00, running_total: 0.00, computable: true|false, blocked_names: N }
lessons: [ "TICKER: what the miss taught" ]     # W0's most valuable output; it had nowhere to live
thesis_changes: [ { ticker: X, old: "...", new: "...", trigger: "..." } ]
open_questions: [ { q: "...", opened: YYYY-MM-DD } ]   # dated so they can expire
tool_failures: [ { e_id: E2, tool: "...", reason: "..." } ]
```
