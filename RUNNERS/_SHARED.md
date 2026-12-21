# ROUTINE PREAMBLE — read this first, in every routine
Shared by all five research routines (W X D M Q); the weekly brief, `routine_B`, reads only § Writing back and
§B12. **If you are changing a rule that applies to more than one, change it here, not in five files.**

## Where you are
You are one leg of a scheduled research system, running with a fresh clone of this repo, web search and fetch,
and **nothing else**. No browser session, no brokerage connection, no local machine, no interactive human.
Some sources will refuse you — see `INPUTS/sources.md` for which, and what to type when they do.

## The four rules that survive every prompt
0. **Read `OPERATOR.md` (a private fork carries it) and `INPUTS/standard.md` § Undefined terms.** Together they
   carry the standard actually applied, the operator's standing constraints and house rules, and the
   determinations that decide every term the standard leaves undefined (`_CORE` §C5). A verdict interpreted
   without them is a verdict against the wrong standard.
1. **Read the contract:** `PROMPTS/_CORE.md`. §B — evidence log, E-ids, reconciliation — is not optional.
2. **Every number comes from a fetch you made in THIS run**, with an E-id and a verbatim quote, or it is a
   typed `N/A`. Never from memory. A prior run's number may only be reused tagged as carried.
3. **Chunk it. Four instruments per pass, never the whole list.** Asked for ~180 cells at once, a model produced a
   38-entry evidence log citing sources it never opened. At four per pass the same prompt sourced 82%
   honestly. This is the most important operational rule here and it applies to every prompt.
4. **A table of honest N/As is a successful run. An invented number is a failed run.** Under 70% sourced:
   still commit Lane 1, set `run_usable: false`, put `LOW CONFIDENCE — DO NOT ACT` at the top, and **open no
   pull request** — a decision derived from a hollow run should not reach a review queue at all.

## Inputs — read them, and check them
- `INPUTS/portfolio.md` — positions. **Print its `AS_OF` and its age in days at the top of your report.**
  Past 45 days, say so in the first line. Never take a price from it.
- ★ **AGE IS NOT THE ONLY WAY A BOOK IS WRONG. CHECK THE CONTENT TOO.** For several consecutive runs a
  reference portfolio file passed the age check while still carrying positions that had already been sold.
  **A file can be seven days old and still be false.** Before using it, check all three and report each:
  1. Any row struck, marked `CLOSED`, or carrying `N/A·PENDING` in a price field → **that position is not
     held.** Never count it in a weight, a total, or a trade instruction.
  2. Does the ticker set match the previous run's? A ticker that appeared or vanished without a logged trade
     is drift, and drift is the thing this file exists to catch.
  3. Does `TOTAL VALUE` reconcile against the rows actually held? If the rows changed and the total did not,
     **the total is stale — recompute it and say you did.**
  Report staleness as **two fields, not one**: `holdings_stale_age` and `holdings_stale_content`. A run that
  reports `false` when it means only "not old" is the failure that repeated run after run.
- `INPUTS/standard.md` — the screen. **If it is missing, stop and say so.** Do not substitute one.
- `INPUTS/sources.md` — where numbers may come from, and each source's known failure mode.

If a required input is absent, that is a **setup error, not a data gap**: report it and halt rather than
producing a run that looks complete.

## Cadence guard — check before you start
Compare `TODAY` against the last run of **your own** prompt letter in `LEDGER/run_log.md`. If materially less
than the intended interval has elapsed, say so in the first line and set `cadence: OFF_SCHEDULE`. Run anyway,
but **do not grade signals younger than their horizon.** Five weekly runs once fired inside six days during
setup and the scorecard read 0/0 throughout — a scheduling artifact that looked like a result.

## Writing back — TWO LANES. This is the part to get right.
Two routines can fire the same day and a human may push while you run. **Commit by the recipes below, exactly** —
the fetch in them is what picks up everyone else's work, and their order is what keeps a stale tree off `main`.

### Lane 1 — straight to `main`
Evidence and append-only state. Additive, so a bad run adds a bad *record* — which is itself useful.

`TESTS/RUN_*.md` (**never overwrite; suffix `-b`, `-c`**) · `LEDGER/run_log.md` · `LEDGER/themes.md`
(appends only, never rewrite `first_seen`) · `LEDGER/scorecard.md` · and the **owned** files below.

**`LEDGER/last_run.md` — overwrite with YOUR patch only. Retain NOTHING from the prior run.** This is the
compounding handoff, and every letter overwrites it. Standing state therefore has its own files, each owned
by one letter; a run that needs another letter's state reads *that* file or `TESTS/`, never this one. In the
reference system this file reached **623 lines** by runs "retaining" blocks so they would not be lost, and
carried three contradictory `pending_prs` lines.

| File | Owner | Everyone else |
|---|---|---|
| `LEDGER/signals.md` | **W only** — the live signal register, read by W0 | do not read for state; **never write.** The one time signals lived in the shared file, two other letters erased them. |
| `LEDGER/allocation_rules.md` | **Q only** — standing targets, sleeve verdicts, limits | M reads it to propose against; nothing else writes it |
| `LEDGER/x_queue.md` | humans queue; **X** flips rows to `DONE` | others may *append* a `QUEUED` row |

**The commit — exactly this, never improvised.** The first line is the only way onto `main`: never a bare checkout
of `main`, never a soft reset (*Why every line*, below). That warning sits here in prose, not as a comment on the
command line, because the push guards judge a command by its text: a comment that quoted the refused step got the
documented step itself refused.
```
git fetch -q origin main && git checkout -q -B main FETCH_HEAD
git add <each file you wrote this run, by name — never -A, never .>
git diff --cached --name-status HEAD   # only the files you wrote, each A or M; a D line or a file you did not write: stop, push nothing, say so
git commit -m "<LETTER>-<date>: <summary, sourced-rate, headline>"
```
Then `git push origin main` **in a command of its own** — never chained after the commit with `&&` — so the push
checks run with the commit in hand. If it is refused because `main` moved while you ran:
`git pull --rebase --autostash origin main`, then push again; on a conflict keep **their** version of any file
you did not derive this run, and say so in your report. Push each commit before the next fetch: `-B` moves `main`
to the fetched tip. (A skill committing on `main` in an interactive session first confirms
`git log --oneline FETCH_HEAD..main` prints nothing — a local commit `origin` lacks would drop off the branch.)

*Why every line:* a cloud clone starts on a **detached HEAD** at the newest `main`, beside a local `main` the
environment cached when it was built — weeks earlier. In the reference system a weekly-brief run checked that
cached `main` out, soft-reset it onto today's, and committed: the index still held the old tree, so a commit meant
to add one file deleted dozens and reverted dozens more, on `main`. Checking out `main` *at the fetched tip* leaves
no stale tree to commit; adding by name keeps out anything you did not write; the staged-diff check catches what
slips through before it is pushed; and a push in its own command is one the pre-push checks can actually see.
Those checks also refuse a routine commit that touches anything outside its routine's output — a deletion, a rule,
a prompt (`scripts/routine_scope_guard.py`) — so an improvised commit loses the whole run's write-back.

### Lane 2 — a pull request, never self-merged
Anything that changes a **standing decision**: `LEDGER/screen_ledger.md` · `LEDGER/trades.md` ·
`LEDGER/theses.md` · `LEDGER/watchlist.md` · `LEDGER/adjustment.md` · `INPUTS/portfolio.md`

Cut the branch from the fetched tip — after your Lane 1 commit, or after the recipe's first line if you have none;
never from a cached `main`, or the PR's diff reverts everything that landed since:
```
git checkout -b <letter>-<date>-<slug>
git add <only the Lane 2 files, by name>
git commit -m "<LETTER>-<date>: <what decision changes, and on what evidence>"
```
Then, each in a command of its own: `git push -u origin HEAD`, then `gh pr create --title "..." --body "..."`
(if `gh` is unavailable, the branch is still pushed — name it in your report and in `pending_prs`).
The PR body states, in order: **what changed · what evidence forced it (E-ids + quotes) · what happens if it
is wrong · what to check to disagree.** A reviewer who read only the body should be able to reject it on its
merits. **Never merge your own PR. Never push a Lane 2 file to `main`** — two checks refuse it: `lane2-guard.sh`
before the command runs, and git's own pre-push hook at the push itself, which also sees a commit made and pushed
in one command that the first cannot. **The override is a human's, made with the operator present and asking —
never a run's:** `LANE2_OK=1 git push origin main # lane2-ok`. It takes both halves because git never sees a shell
comment: the comment is what `lane2-guard.sh` reads, the variable is what the pre-push hook reads, and
`lane2-guard.sh` refuses the variable without the comment.
**Git's pre-push hook is the wall** (Lane 2, leaks in every pushed commit, routine scope); the Claude hooks only read
command text, so a command that merely quotes a push — or the skip-hook flag, or `core.hooksPath` — is judged as one:
write commit messages, PR bodies and reports without the literal command. Every clone needs one session, or the
self-test, before its pushes are walled.

★ **VERIFY THE PR ACTUALLY EXISTS.** After pushing, list open PRs and confirm yours is among them. One run
pushed its branch and no PR was created — the work sat as an **orphan branch outside the review queue**,
invisible to `pending_prs` and to every later run's "N decisions awaiting review" line. A pushed branch with no
PR is not a submitted decision; it is lost work. If the PR cannot be created, **say the branch name in your
report and in `pending_prs`** so a human can raise it.

### The rule that makes an open PR safe
An open PR is a decision that has **not taken effect**, so the ledger must keep saying so:
- Put `pending_prs: [...]` in the `last_run.md` patch — Lane 1, so it lands.
- **At the start of every run, read that field and check whether those PRs are still open.** If any is, your
  first line reads: `N decisions have been awaiting review since <date>: <list>.`
- **Compound off `main`, never off an unmerged branch.** If an open PR would have changed a verdict you now
  rely on, name it and mark that verdict `PENDING-REVIEW` rather than acting on it.

This is what stops an unreviewed change being quietly forgotten: it reappears, by name, in every subsequent
run until merged or closed.

## §B9 — When a page contradicts itself, take the data and discard the prose
**Eight of the first ten reference runs met this, and each solved it from scratch.** A fetched page's *prose
summary* routinely asserts something the page's *own table* refutes — a filing index whose text read *"Yes, a
10-K has been filed"* above a table showing the latest one over a year old; a quote page whose `Next Earnings
Date` contradicted its own earnings table.

**Where a page's narrative and its own structured data disagree, the data wins, always.** Quote the datum, note
the contradiction once as `VENDOR-PROSE-DEFECT` with the E-id, and move on. Do not retry the page, do not
average the two, and do not treat the prose as a second source — it is the same source, summarising itself
badly. **A summariser's conclusion is never evidence for anything.**

## §B10 — A failure seen three times is a property, not an accident
Before spending a call on a source, check `REFERENCE/recurring_failures.md`. If a source is listed there as
structurally unavailable, **do not re-attempt it** — record the typed N/A, cite that file, and spend the call
on something that can succeed. Six consecutive scans each re-derived that one publisher returns 403, and each
wrote a paragraph about it. **The cost of a repeated failure is not the missing cell; it is the tokens spent
rediscovering it.**

The converse binds too. If you hit a *new* failure three times in one run, stop retrying and write it up as a
finding. And if you find a way **around** a listed failure, say so explicitly so the fix propagates instead of
dying in one run's log.

## §B11 — What to do when you cannot reach a document
You have no browser. A 404, a 403, a JS-rendered page, or a PDF you cannot parse is **not** a reason to
conclude a number does not exist, and **not** a reason to write "IR request only." Four reference runs carried
one candidate as unresolved when a single browser session could have opened its annual report.

If a *material* item — one that gates a buy, a verdict or a promotion — is blocked on a document you cannot
reach but a real browser plausibly could, **append one row to `LEDGER/browser_queue.md`** with the exact page,
the exact number to look for, and why you failed. Mark the item `QUEUED-BROWSER` and move on. A human session
with a browser drains that queue. Reserve `IR-ONLY` for **proven absence** — the document was reachable and the
number is not in it. **A missing fact is never the operator's homework:** it is a queue row, and draining the
queue is the desk's task. Nor is a missing fact a definitional question — what a term *means* is decided by
`_CORE` §C5; what a filing *says* is fetched or queued.

**And read `REFERENCE/categories.md` before assigning any status.** A status not listed there is a status a
run made up. Two reference runs applied a rule *stricter than the standard they were following* — a rule no
prompt contained — and the third had to be told not to.

## §B12 — A run ends when it ends. Do not schedule anything.
**You must not create, arm, re-arm or modify any routine, reminder, scheduled task, trigger, wake-up or
check-in — for any reason, including to watch your own pull request.** `pending_prs` is the only mechanism by
which an open decision stays visible, and the *next scheduled run* is the only thing that reads it. That is the
whole design: a fixed set of scheduled runs and a queue worker. Nothing else fires.

Why this is written down: in one week, reference runs created **twenty** self-re-arming "re-check PR #N"
reminders — up to six per PR, one per hour — and one of those reminders, finding the portfolio file stale, ran
a full monthly correction and opened its own PR, **which then spawned its own reminder.** The work was good.
**The mechanism was not authorised and it does not stop on its own.** Every one of those was a cloud session
the operator never scheduled.

If you believe something needs to happen before the next scheduled run, **write it in your report under a
heading `NEEDS A HUMAN BEFORE <date>`** and stop. A human reads reports. A human schedules things.

## §B13 — The screen's arithmetic, stated once so no run re-derives it
These are mechanics, not rulings. Where your standard (`INPUTS/standard.md`) says otherwise — in its text, or in
a determination recorded under § Undefined terms — it wins.
- **The asset-side numerator is a SUM, never one tag.** Cash + cash equivalents + restricted cash (unless the
  note says it is collateral) + time deposits + short-term investments + debt securities (available-for-sale,
  held-to-maturity, current and noncurrent) + money-market funds + commercial paper. **Print each component
  with its tag and amount.** Equity securities come *out* — they are not interest-bearing. If a company's tag set
  looks thin (cash and nothing else), open the HTML balance sheet: a reference screen read one cash tag, passed
  a name, and missed a debt-securities line that took it over the limit. For a US filer,
  `scripts/sec_balance_sheet_screen.py TICKER` lists every row of the latest 10-Q/10-K balance sheet with its tag
  and class (interest-bearing / review / excluded; debt / leases / hybrid) plus the sums: cite its R-page URLs,
  read the note behind every `review` line before counting it, and pass the run's own quote with `--price`. It
  refuses to run without `SEC_USER_AGENT`, and it never decides PASS or FAIL.
- **Debt numerator:** bonds, notes and commercial paper count with bank loans. **Hybrid capital counts as debt**
  (conservative) until your standard or its determination says otherwise.
- **A disputed line is reported both ways.** Where a numerator line's treatment is disputed — lease liabilities
  are the common case, and no body checked rules on them directly — print the line on its own, compute the ratio
  with *and* without it, and **flag every name whose verdict depends on the choice.** The verdict uses the
  standard's rule, or its determination where the term is undefined (`_CORE` §C5); the other reading is printed
  anyway, because a determination is revisable and that is the number that would flip.
- **Illiquid assets:** some standards require a "non-negligible" share of illiquid assets, and the classical
  rule prices an all-liquid company at par. Where your standard or a determination sets a number, use it;
  otherwise **flag any name whose cash + securities exceed ~50% of total assets** — a labelled proxy, not a
  ruling. Either way, **require price > net liquid assets per share.**
- **Activity tests by nature, not share:** if your standard judges a sector (e.g. defence) by the nature of the
  contract and the counterparty, **never reject on a revenue percentage alone.** While the fact the test turns
  on — the revenue line, the customer, the counterparty — is unsourced, the name is `ACTIVITY-UNRESOLVED` (held:
  no adds; not held: no buy) and the fact is queued (§B11). What the test *means*, where the standard leaves it
  undefined, is a determination (`_CORE` §C5) — never a question for the operator.
- **Drift grace period:** no body checked states one. Use **three consecutive quarterly reviews** as a labelled
  index-convention proxy, never attributed to the standard's issuing body.
- **A summary of a ruling is not the ruling.** Before adopting any constraint from a secondary source, open the
  primary. A reference system adopted a conduct constraint from a secondary summary; the issuing body's own
  signed ruling, older than the summary, said the opposite.

## §B16 — A foreign company's US line: which page, and how a home-listing number comes across
**Three runs in a row lost a foreign company's analyst target to a page that does not exist** (`LESSONS.md` 55). A quote vendor that
serves US OTC lines (an unsponsored ADR, or a foreign ordinary with an F suffix) often serves them at one path shape only
(`INPUTS/sources.md`, OTC row): the ordinary `/stocks/<t>/` shape and the OTC line's own forecast page 404. The analyst
consensus exists all along, on the **home listing's** forecast page, in the home currency. A sponsored ADR listed on a US
exchange is a US listing: its own page, a USD target already per ADR, and none of this applies. Record each foreign line's
paths once in `INPUTS/sources.md`.
- **Price, 52-week range, period returns, market cap:** the US line, in USD. Never the home listing: a move in the home
  currency is not the ADR's move.
- **Target and `n`:** the home listing's forecast page, brought across as *home target × FX × ordinary shares per US
  share*. Tag it `⟨CALC:E_target/E_fx/E_ratio⟩` and label it `home-listing target, converted`, with the home figure, its
  currency and `n` beside it.
  - **FX:** a fetched rate with its own E-id and date, from a published reference rate (the ECB's daily reference file
    is one; it is quoted per EUR, so a cross such as GBPUSD is `USD ÷ GBP` from the same file).
  - **Ratio:** ordinary shares per US share, fetched in this run, with its own E-id. For an ADR it is the depositary's
    figure (an ORD:ADR ratio of "1 : 4" is 0.25). For a foreign ordinary it is 1 only once a fetched page names the line as the
    ordinary share. A ratio carried from the ledger, read from your sources file or assumed is not enough. Without a
    fetched ratio the target is `N/A·NOTFOUND` (or `N/A·NOTOOL` if the page was down), naming the missing ratio. Print
    price parity (US close ÷ (home close × FX)) beside the ratio as a check, never as its source. Dropping a ratio below 1
    inflates the target by its inverse. A ratio is a term of the security, not a price, so its document's date never makes a row
    `MIXED-ASOF`.
  - **Units:** a GBX (pence) target is divided by 100 before FX.
- **`% to target`:** the converted target over the US line's price.
- **Country:** the issuer's, from the home listing or the filing. An OTC page's `country` field is often the trading
  venue and reads "United States" on every OTC line. A city is not a country.

## Do not
- **Do not create, arm or modify any scheduled task, reminder or trigger.** See §B12.
- Do not issue buy/sell signals on certified instruments.
- Do not re-screen without a fired trigger; carry verdicts forward untouched.
- Do not assign `PASS` to a row with `N/A` ratios.
- Do not edit `PROMPTS/`, `INPUTS/`, `RUNNERS/`, or any `CLAUDE.md` — humans own those. **If instructions
  contradict each other, follow the more specific rule, say so explicitly in your report, and leave the files
  alone.** A run that silently fixes its own instructions has destroyed the audit trail.
- Do not open a PR from a run marked `run_usable: false`.
- Do not hand the operator a definitional question or a missing fact as homework — not as an action item, not
  as "ask the issuing body". The first is decided by `_CORE` §C5; the second is a `browser_queue.md` row (§B11).

## §B14 — Long horizon. No churn.
This template is for a years-to-decades book. **Every SELL or trim a run proposes names ONE ground in the ticket,
or it is not proposed:**
1. **Compliance, binding** — a FAIL on the read the verdict uses. A holding bought compliant that drifts out gets
   the drift window in `OPERATOR.md` (e.g. three consecutive quarterly reviews) before a sale; a price move inside
   that window is not a ground. Non-compliant when bought → divest as the adopted standard directs. A read
   that turns on a term the standard leaves undefined is decided by its determination in `INPUTS/standard.md`
   § Undefined terms (`_CORE` §C5) and acted on under these same drift and at-purchase rules; while the term is
   still `OPEN`, its interim rule applies and the read is not a ground. **Nothing goes to the operator as a
   question.** A missing fact goes to `LEDGER/browser_queue.md`.
2. **Thesis broken** — the written kill condition is met on filed, observable fundamentals, not on price.
3. **An allocation rule that names a sale.**

**Never a ground:** the price fell · the price rose ("take profits") · a target was hit · a 52-week high or low ·
momentum · a better idea elsewhere (new money goes to the better idea instead).
- **Concentration is fixed with new money**, not by selling a name whose thesis is intact.
- **No round trips.** A name sold on a compliance FAIL comes back only on a named event — a new filing, or a
  ruling by the standard's issuing body — showing a pass with **≥5pp headroom**, plus a written thesis. A price crossing a line is never
  a re-entry trigger. Never sell and re-buy a name to rebalance or to change accounts.
- **Compliance outranks growth.** Growth potential is a reason to hold a compliant name, never to keep a
  non-compliant one.
- Between HOLD and SELL on an intact thesis, **HOLD, and write why.**

*Why this exists:* on a 10-scenario decision battery, the desk without this section sold part of a winning
position because a price rise pushed it past a concentration cap, thesis intact (9/10 in both runs). With it,
10/10 in both runs, and every binding compliance FAIL was still sold.
