# The fixed numbers in the runs, and why each is what it is

Setup does not ask about these. They are choices, not findings: most are the habit of the desk this template comes from, and
none was tuned on a measured result. To change one, edit every file on its row and run `/ab-test`, as for any prompt change.
Your screen's own limits (debt, cash, income) are not here: they belong to the set you chose, in `criteria/sets/`.

`python3 scripts/fixed_numbers_check.py` fails when a file on a row no longer holds the words in its third column.

| Number | What it does | Words in the file | Files | Reason |
|---|---|---|---|---|
| 4 companies a pass | A run works on at most four companies at a time | `four instruments` | `RUNNERS/routine_W.md` | A model asked for 176 cells in one go wrote a long evidence log behind two real page reads |
| 45 days | Older holdings are called stale in the first line of a report | `45 days` | `RUNNERS/_SHARED.md`, `LEDGER/last_run.template.md` | The original desk's habit |
| 70% | A run with fewer of its numbers sourced is stamped `LOW CONFIDENCE` and proposes nothing | `70%` | `PROMPTS/_CORE.md`, `PROMPTS/W_weekly.md`, `RUNNERS/_SHARED.md` | The original desk's habit |
| 25% price move | Screens a company again, since a ratio over market value moves with the price | `>25% price move` | `PROMPTS/_CORE.md`, `PROMPTS/W_weekly.md` | The original desk's habit |
| 90 days | The monthly run screens a company again when its last screen is older | `>90 days old` | `PROMPTS/M_monthly.md` | The original desk's habit; close to one quarter, the pace of US filings |
| 5% in a week | A larger move makes a holding a "mover" that needs a cause; a `HOLD` signal counts as right inside it | `±5%` | `PROMPTS/W_weekly.md` | The original desk's habit |
| 15% in a week, 100% in a year, 30% from the last price | The number is read again at a second vendor | `>\|15%\|` | `PROMPTS/_CORE.md` | The original desk's habit |
| 2% between two vendors | Both prices are printed and marked `SUSPECT` | `disagree by >2%` | `PROMPTS/_CORE.md` | The original desk's habit |
| 20% deposit | A deposit larger than this share of the portfolio is a reason to run the quarterly plan early | `deposit >20%` | `PROMPTS/Q_allocation.md`, `RUNNERS/routine_Q.md` | The original desk's habit |
| 5 percentage points | A company sold for failing the screen comes back only with this much room under the limit | `≥5pp headroom` | `RUNNERS/_SHARED.md` | The original desk's habit; it stops a sale and a rebuy each time a ratio crosses its line |
