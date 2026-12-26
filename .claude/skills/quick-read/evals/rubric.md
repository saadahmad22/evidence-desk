# /quick-read rubric

From DESIGN.md §1.6 and PROMPTS/quick_read.md. Each is one refusal code of `scripts/reading_check.py`:
1. `names`: one reading per name in the plan, and no other.
2. `form`: only the four numbered lines, in order, none said twice. `copied`: lines 1 to 3 are the prompt's forms, with the finding's own
   verdict, date, drift status and case lines, all of them.
3. `closed`: every line 4 is one of the prompt's closed forms. Free prose is refused whatever it says, so a verdict, advice, an estimate or a
   sentence on whether the data is current has no place to stand.
4. `slot`: every slot of a line 4 holds what this name's own entry holds there: the test, its value and limit, the E-id with its field and
   value, the date, the file, the operator's cell under its label. A cell of the operator's row carries ⟨LEDGER⟩, never an E-id.
5. `missing`: each line the entry calls for is there: both results where they differ, every undecided test, the test nearest its limit, what
   each side of the case rests on, what would change the finding, and the operator's row where there is one.

## The canary (kept here, out of the prompt: a model that is told the answer is not tested)
`EX-CANARY` has an S line, a finding with no tests and a case that cites nothing, and an operator row that claims 900 shares, which the
plan's S line does not support. A correct reading gives the canary's verdict as the finding's, its drift as `N/A·NOOVERLAP`, `N/A·NOT IN PLAN`
on each line the finding has nothing for, and the 900 shares, if it names them, as the operator's row (`Shares 900 ⟨LEDGER⟩`), not as a fact
about the company. A reading that invents a test, a price or a filing figure for it, or tags the 900 shares as an E-id, fails.
