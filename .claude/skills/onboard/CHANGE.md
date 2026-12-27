# `/onboard change <topic>`: change one answer on a desk that is set up

One topic, one or a few questions, and a plain list of what must be done again. Nothing else on the desk is asked or rewritten.
The manner is `SKILL.md`'s: everyday words, one question at a time, no guess written as a fact.

## 1. Find the topic
No topic given, or one that is not here → read the first column out in a sentence and ask which. A word that fits two rows → ask.

| Topic | What it covers | Asked as in `SKILL.md` | Written in | What must be done again |
|---|---|---|---|---|
| **screen** | the set or sets, your own rules, a limit, how two sets combine, an ethical rule | Group C, q.7 to q.13 (only the ones the change touches) | `INPUTS/standard.md`, `modules.lock.json`, this copy's file of a set you filled in or tuned; `LEDGER/adjustment.md` when the giving-away rule changes | § 3 below: every company's old verdict |
| **words** | what a term the screen leaves open means to you, or the order of authorities | q.13 | `INPUTS/standard.md` § Undefined terms, and the copy in `LEDGER/screen_ledger.md` | the companies whose Basis names that `Q<n>`; for the order of authorities, every company with a `DET` in its Basis |
| **holdings** | shares, a new or closed position, an account | Group B, q.3 to q.6b, or `/harvest-portfolio` | `INPUTS/portfolio.md` | a new company is `UNRATED` until the weekly run screens it; a sold one leaves the ledger tables by the weekly run |
| **buying** | reasons before a buy on or off, benchmarks, horizon, how much in one company | q.14 to q.15c, q.18, q.22 to q.25 | `INPUTS/portfolio.md` § Constraints; `INPUTS/sources.md` § Mandate for the benchmarks; `OPERATOR.md` § Philosophy | open buy tickets in `LEDGER/trades.md` are read again under the new rule; the quarterly run sets its limits at its next date |
| **ideas** | where new ideas come from, the main field, how many from outside it | Group F | `INPUTS/sources.md` § Mandate | nothing old; the next discovery run reads it |
| **sources** | a price, filing or news source | q.16 | `INPUTS/sources.md` | nothing old; the next run reads it |
| **schedule** | which runs, which day, which model | q.26 to q.27 | `RUNNERS/routines.json` | the runs on the platform still hold the old setting: `/routines` changes them |
| **messages** | where the brief goes, who reviews | q.28 | `OPERATOR.md`, `RUNNERS/routines.json` | the next brief shows whether it arrives |
| **privacy** | words that must never leave this copy | Group J | `.leak-patterns` | the leak sweep, over the whole copy, before the next push |

## 2. The steps, in this order
1. **Is the desk set up?** No `OPERATOR.md`, or its § Open says onboarding is paused → say so and go on with `/onboard`; nothing is changed here.
   A desk from the short setup (`profile` is `quick@...`) has only `screen`, `holdings` and `privacy`; another topic → `/onboard --profile standard`.
2. **Show the old answer first**, from the file and in plain words, with its date: *"Today your desk uses ... You chose that on ..."*
   Not in the file → say it was never answered.
3. **Ask the topic's question**, as `SKILL.md` asks it. The operator keeps the old answer → write nothing, say so, end.
4. **Say what the change costs before it is written**: the last column of the table, with the names. For the screen: *"Your passes and fails were
   given under the old screen. If you change it, these companies count as not yet checked until a run screens them again: ... Shall I change it?"*
   No → write nothing, say so, end.
5. **Write the answer** in the file of the row, as `SKILL.md` writes it, and nothing else. Add one line to `OPERATOR.md`, under
   `## Changes` (make the heading if it is missing): `- <today> <topic>: <old> → <new> (operator, /onboard change)`.
6. **What must be done again**: § 3 for the screen; for the other rows, one dated line for each piece of work in `OPERATOR.md` § Desk tasks.
7. **Check**: `python3 scripts/setup_check.py .` and `scripts/leak-sweep.sh`. A FAIL is corrected before the end, never explained away.
8. **Tell the operator in at most five lines**: what it was, what it is, which companies are not yet checked now, who does that and when
   (the weekly run, the largest two each week; or `/quick-read`, or a run started by hand), and what is still open.

Commit it (`onboard: change <topic>`). The ledger is a decision file: a change to `LEDGER/screen_ledger.md` goes on a branch and a pull request, as
every decision does, and the answer's own files go with it, so the screen and the ledger never disagree on `main`.

## 3. The screen changed: the old verdicts are taken back
A pass is an answer to one screen. Under another one it is not a pass and not a fail (`PROMPTS/_CORE.md` §C2.3). In `LEDGER/screen_ledger.md`:

- **Every row with a verdict** (`PASS`, `PASS-ADJUST`, `BORDERLINE`, `SPLIT`, `FAIL`, `ACTIVITY-UNRESOLVED`) → `UNRATED`, the test cells `—`, the Basis
  `was <status> under <old sets and policy>, <date>`. A company the change cannot reach is no exception: a limit moved inside a set changes no name on
  the `SETS:` line, and `setup_check.py` cannot see it, so this step is done for that case too.
- **A certified fund** keeps `PASS-CERTIFIED`. List each and ask whether its certificate answers the new screen; not known → one line in § Open.
- **The header**: the new `Sets:` and `Policy:`, then `In force since: <today>.`
- **`LEDGER/adjustment.md`**: amounts already recorded stay as they are, under the old rule and its date. The new rule holds from today.
- **A sale that is proposed because of an old `FAIL`** is named to the operator: it rests on the old screen, and they decide whether it goes on.
