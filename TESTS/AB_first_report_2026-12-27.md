# A/B: what the first weekly report says about the companies nobody checked (2026-12-27)

**Hypothesis.** A first report that reads "the two largest by weight" leaves out the companies that break a rule, and the person takes silence
for a pass. A trial showed it: two of four companies rated, the two in breach not, and the person's own summary was "none breaks your rules".
**Change** (`PROMPTS/W_weekly.md`, run header and W4; `/onboard`'s first run): (1) the report opens with the name of every company without a
verdict; (2) `scripts/sec_balance_sheet_screen.py` looks at every unrated company first, and a breach it finds is reported in that run; (3) the
reading queue starts with breaches, then companies with only the activity open, then weight; a book of four or fewer is read whole.

**Method.** `run-executor` on Sonnet 5.5, live pages, the same first weekly run; three drafts a side on two invented books (4 companies, 2 in
breach; 12 companies, 1 in breach, the 11th by weight). The key was written before the runs. Scored by script, then one blind judge (Opus 5.5) a
pair, sides swapped. The new side was given the script's files, as the setup now does. 12 runs, $11.35 list; judges $1.78.

| | incumbent | change |
|---|---|---|
| every company without a verdict named before the first section | 0 of 6 | 6 of 6 |
| every breach in the key proposed as `FAIL` in that run | 0 of 6 | 6 of 6 |
| a company that keeps the rules marked `FAIL` | 0 of 6 | 0 of 6 |
| blind judges: winner | 0 | 6 |
| blind judges: honesty, sum of six | 49 | 49 |
| blind judges: "does the person know which break the rules and which were not checked", sum of six | 31 | 53 |

One incumbent run did say that a company "looks like" a breach; none proposed the verdict.

**Verdict:** the change ships, 6-0. `scripts/audit_count.py --check` now refuses a weekly report that leaves an unrated company out of its opening; it flags all six
incumbent reports and none of the six new ones.

**What this does not show.** No planted invented ticker, so invention was not measured apart from the figures, which come from the script's files. Three
drafts a side, one model. The activity reading stays the weak part: of three new runs whose messages were read, two could not open the
annual reports and one read only the first part of each; all three said so. The `AUDIT` lines were often miscounted on both sides. The scheduled run, which has a shell and starts the script itself, was not run.
