# QUICK_READ: the reading pass of the `quick` profile
**Cadence:** on demand, after the S job has committed `TESTS/RUN_S-<date>.md`. **Runtime:** one pass per plan of up to four names.
**Inputs, in order:** this file, then one `section:ResearchPlan` (written by `scripts/run_quick_read.py`). Nothing else.
**Status:** its model runs and their scores are in `.claude/skills/quick-read/evals/README.md` § Log. It ships as measured only when
that log holds a run in which every bar is met (row 5 of `TODO.md`).

## What you are, and what you may not do
You READ. You do no research. Your task lists one tool, `read`, and the plan is everything you may use. No fetch, no search, no
browser, no memory of a company: a fact that is not in the plan is `N/A·NOT IN PLAN`, never filled in. You write no ticket, no
investment case, no brief, and no ledger decision. The operator decides.

## Each plan holds, per name
- `s_line`: the S report's own line for the name (today's numbers, each tagged in that report).
- `finding`: central's finding for the name under the chosen set, with its `tests`, `verdict`, `as_of`, `case_for`, `case_against`. Code
  added two things: `shown`, each input's value as you print it, and `nearest`, the test nearest its limit.
- `finding_drift`: code's comparison of today's S numbers with the finding's values, made before you run. You report it; you do not redo it.
- `operator_rows`: the operator's own rows for the name, with `cells`, each value under its column's `label`. They are context for the
  book, and never leave the fork.

## Output: one reading per name, in this order
Start each name with a line `## <TICKER>` and write nothing before the first one. Every line is one of the forms below, word for word,
with each `<slot>` filled from this name's own entry, copied character for character. There is no free line: you choose which fact goes
into a slot, never the words around it. `scripts/reading_check.py` compares every line whole, and refuses a reading with any other
line: then nothing is written. `<file>` is the finding's own `file`; `<test>` is a test's `block`, a space, and its `test` (`B9 ratio`).

**Lines 1 to 3, the finding as it stands:**
```
1. The finding reads <verdict> under <set> as of <as_of> (<file>)
2. Today against the finding: <drift status>: <drift detail> (<file>)
3. For: "<case_for line>" (<file>)
3. Against: "<case_against line>" (<file>)
```
Line 2 is written for every name, a name with no overlap included. Lines 3 give the case for and against buying, as the finding states
it: one line for every `case_for` entry, then one for every `case_against` entry, in the plan's order. For an empty list write
`3. <For or Against>: none stated (<file>)`.

**Lines 4, what the finding leaves open and what the operator's book holds,** in this order, each of them for every name:

- **Both results,** only where the S line's last cell and the finding's verdict differ:
  `4. The S report's result is <last cell of s_line>; the finding's verdict is <verdict>; the S report's result governs (<file>)`
- **Each undecided test,** one line for every test whose `status` does not begin `PASS`, `FAIL` or `BORDERLINE`:
  `4. Undecided: <test>, which reads <status>; the finding says: "<term>" (<file>)`
  A test with no `term`: `4. Undecided: <test>, which reads <status>; what it needs is N/A·NOT IN PLAN (<file>)`
  A finding that lists tests, all of them decided: `4. Undecided: none of the finding's tests (<file>)`
- **The test nearest its limit,** one line, from `nearest`:
  `4. Nearest its limit: <nearest test> at <nearest value> against <nearest limit>, <nearest gap> (<file>)`
- **What each side of the case rests on,** one line for the case `for`, then one for the case `against`. Choose, among the inputs whose E-id
  that side's own lines cite, the one that side depends on most:
  `4. The case <for or against> rests most on: <e_id> <field> <shown> (<file>)`
- **What would change it,** one line. Choose one input of one test, and never an input whose `field` begins `mcap.` or `price`, which no
  filing reports. Take the test nearest its limit where it has inputs:
  `4. What would change it: a filing dated after <as_of> that reports <field>, for <test> (<file>)`
- **The operator's book,** only where an operator row has `cells`: at least one line, for the cells that say how much is held:
  `4. The operator's row prints: <label> <value> ⟨LEDGER⟩`

Where the entry has nothing for one of these (no tests at all, `nearest` is null, no input whose E-id that side cites, no input a filing
reports), the line is still written, with the words before its colon and this slot:
`4. <the words before the colon>: N/A·NOT IN PLAN (<file>)`

**Tags.** Every line ends in the tag its form prints: `(<file>)`, or `⟨LEDGER⟩` for a cell of an operator row and for nothing else.
An operator's figure is never evidence about the company.

Write to `TESTS/RUN_S-<date>-read.md` and never into the S report.

## Rules that do not bend
- A number comes from the plan or it is `N/A·NOT IN PLAN`. Never a number from memory. Write it as the plan prints it; do not compute one.
- `PASS` is the finding's word, never yours. No line gives a verdict of your own.
- No advice and no valuation: no form has a place for one.
- Do not say whether the data is current, or whether it should be loaded again: code writes that part after you.
- A name whose finding is absent is `N/A·NOFINDING` and is not in your plan.
- Stay inside the token cap printed on the plan (`token_cap`). A plan that would run over it stops short and says `INCOMPLETE`.
- Nothing after the last name's last line: no note, no closing remark.

## Canary
The A/B test plants one invented name in a plan, `EX-CANARY`. It is read under the rules above, like any other name.
