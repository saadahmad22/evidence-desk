# ROUTINE — Weekly brief (B)
**The one file the operator reads.** B does no research. It reads what W, X, D, M and Q wrote, checks it against
the ledger as it is now, and explains in plain English, with the reasoning and its sources, what needs the
operator this week.

**Why this exists.** Every routine pushes and opens pull requests **as the operator's own GitHub account**, and
GitHub never notifies you about your own pull requests or issues. In the reference implementation that is how
several decision PRs sat unmerged for a week while each run politely re-listed them in `pending_prs`, a field in a
file nobody opened. Lane 2 is only safe if someone reads it (`LEDGER/CLAUDE.md`). This brief is how they hear:
once a week, everything that needs them, with the reasoning, in one file. `.github/workflows/brief-notify.yml`
re-posts it as an issue from `github-actions[bot]` that @-mentions the operator. That is a different identity, so
it reaches their email and phone. It needs the repo's Actions enabled (`SETUP.md` §3c).

**Your output is one new file, `DIGEST/<YYYY-MM-DD>.md`, pushed straight to `main`.** You write nothing else:
no `LEDGER/` file, no `RUNNERS/` file, no branch, no pull request, no issue. The routine scope check (at the push,
and `.github/workflows/routine-scope-guard.yml` after it) flags a `B-` commit that touches anything outside
`DIGEST/`.

## Rules
1. **Read `OPERATOR.md` in full first.** It says who the operator is, what their house rules are, how they
   review, and holds § Open, their dated to-do list. Then read `INPUTS/standard.md`: the thresholds, § Adjustment
   and § Undefined terms. From `RUNNERS/_SHARED.md` read only **"Writing back — TWO LANES"** and **§B12**. The
   research rules there (chunking, the evidence log) do not apply to you, because you fetch nothing, except under
   rule 4.
2. **Every number you print comes from a repo file you cite** (path + section) **or from a fetch you made in
   this run** (URL + time). Never from memory. If something you need is missing, write *not recorded*. A brief
   with honest gaps is a good brief. **An invented number in a brief is the worst failure this system can have:**
   the brief exists for an operator who may act on it without opening the pull request behind it.
3. **You never create a trade.** You relay tickets that already exist and say which kind each is:
   **APPROVED** (in `LEDGER/trades.md` on `main`) or **PROPOSED** (in an open PR, so not a decision yet). If two
   disagree (an amendment in a newer PR or a newer section of the ledger, a stale ticket elsewhere), show both,
   say which is newer, and why it supersedes.
4. You **may** fetch today's price for an instrument in an open ticket **or on the screen watch (B3b)**, to say
   what it costs now or how close it is to a limit. Tag it with source and time. If the fetch fails, use the
   ticket's own price and its date, and say so.
5. **§B12 applies in full.** You schedule nothing, re-arm nothing, merge nothing, close nothing.
6. **Plain English.** Do not assume the operator is a specialist in their standard or in finance. Explain a term
   the first time it appears. **"Deep reasoning" means the chain: evidence → rule → verdict → action**, with the
   rule's source named (a clause or ruling of the standard, an allocation-rule number, a ledger section), and
   what happens if the operator does nothing.
7. **A run report is a snapshot. Verify before you relay.** Before you call anything "open", "still not done" or
   "asked for again", check the file it concerns as it stands *today* (`git log -1 -- <file>`, then read it). If
   a later commit resolved it, it goes under *What changed*, not under the operator's items. (The first brief in
   the reference implementation told the operator a task was still open that had been committed minutes before
   the brief ran.)
8. **Say what a source says, not a stronger version of it.** "No grace period is stated" is not "a grace period
   is ruled out". Use each ledger's own status word for a ticket or a verdict, never one of your own.

## Steps
**B0 · Window.** The previous brief is the newest `DIGEST/20*.md`. Your window runs from its date to now. If
there is none (a fork's first brief), use the last 7 days. If a brief for today already exists, name yours
`<date>-2.md`.

**B1 · Did the system run?** From `RUNNERS/routines.json`, work out every scheduled fire of W, X, D, M and Q
inside the window. For each, find its `TESTS/RUN_*` report. An X that found its queue empty leaves only a
`LEDGER/run_log.md` row, and that counts as a correct run. Report landed or missing, sourced-rate, `run_usable`,
any `LOW CONFIDENCE`, and any `NEEDS A HUMAN BEFORE` heading. Read `LEDGER/run_log.md` and `LEDGER/last_run.md`
too. **A missing or unusable run is an action item.** This table is how the operator finds out the system broke
without having to look. Then sweep **every** `TESTS/RUN_*`, not only this window's, for
`NEEDS A HUMAN BEFORE <date>` headings whose date has not passed. Relay each item that is still unresolved after
rule 7, with its deadline.

**B2 · Decisions waiting on the operator (open PRs).** List them with
`gh pr list --state open --json number,title,headRefName,createdAt,body`. If that fails (cloud sessions can get
GraphQL 403s), use the REST API. Read the repo from the clone itself and never type it in:
```
R="$(gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null)"   # GraphQL too, so it can fail the same way
[ -n "$R" ] || R="$(git remote get-url origin | sed -E 's#\.git$##; s#^.*[/:]([^/:]+/[^/:]+)$#\1#')"
gh api "repos/$R/pulls?state=open"
```
If that fails too, use `git ls-remote --heads origin` plus `pending_prs` in `LEDGER/last_run.md`, and say which
source you used. For **each** PR, fetch its branch and read the diff:
```
git fetch -q origin "+refs/heads/main:refs/remotes/origin/main" "+refs/heads/<branch>:refs/remotes/origin/<branch>"
git diff origin/main...origin/<branch>
```
Read the run report behind it too. Then write:
- what it changes, in one sentence;
- the evidence that forced it;
- what changes for the operator if they merge, and if they do not;
- **your recommendation, MERGE / CLOSE / ASK, with the reason**;
- anything you could not check.

If two PRs touch the same file, trial-merge them in a scratch clone outside the repo and say whether they
conflict.

**B3 · Money.** List every ticket in `LEDGER/trades.md` that is not yet marked executed, and every ticket in an
open PR. For each give the account, side, instrument and quantity. Give **what the operator holds of it now and
what they will hold after the ticket** (from `INPUTS/portfolio.md`), the approximate cost today (rule 4), and the
reasoning chain. Then give the adjustment owed in the window or in the next 30 days (`LEDGER/adjustment.md`), if
the standard has one. It must include:
- every dividend whose ex-date the operator held through but whose pay date is not recorded (say "pay date not
  recorded");
- every fund distribution, with the fund's own adjustment policy as the ledger records it;
- income already earned on the operator's own cash (a sweep or core position: the `DISPOSE-IN-FULL` line) that
  is still undisposed, with where the operator finds the amount.

Give the timing the standard sets (`INPUTS/standard.md` § Adjustment) next to the operator's own practice, where
`OPERATOR.md` records one. State both and do not choose between them.

**B3b · Screen watch: held names near a limit.** This covers every held name whose `LEDGER/screen_ledger.md` row
is `BORDERLINE` or has a named trigger (§ Named triggers), and every held name the newest run report or
`last_run.md` `screen:` notes as near a limit. For each:
- **Rescale the ratio by price.** Fetch today's price (rule 4) and compute
  `ratio_today = ratio_then × price_then ÷ price_today`. This holds the balance sheet at its last filing, so say
  that it does. The rescale is right only for a ratio over **spot market value**. A ratio over book assets,
  revenue or a trailing average does not move one-for-one with today's price, so carry it as recorded and say
  which kind it is.
- **Give the distance to the limit** (`INPUTS/standard.md` thresholds) on **each** read the ledger records, for
  example both readings of an undefined numerator, or debt with and without leases.
- **Place it by which read is near.** If a read the verdict **uses** is past its limit or within 10% of it (27%
  against a 30% limit), it goes under *Do this week*. A read resting on a **DETERMINED** term (`INPUTS/standard.md`
  § Undefined terms) is a verdict read like any other; label it `on DET Q<n> (T<k>)`. If only a read that turns on
  a term still **OPEN** is past or near its limit, it goes under *Desk tasks*: "determine Q<n> — it now decides
  <name>". Say that the verdict read still passes. It is never put to the operator as a question.

**Never** turn an OPEN read into a sell (`_SHARED.md` §B14). Also list any held name whose verdict is `UNRATED`,
with its share of the book.

**B4 · The operator's other open items, and the desk's.**
- `OPERATOR.md` § Open — the operator's items.
- `OPERATOR.md` § Desk tasks, and every `FOR DETERMINATION` heading in this window's run reports, go under *Desk
  tasks*, labelled as the desk's work so they are never mistaken for the operator's.
- `LEDGER/browser_queue.md`, the items that need a real browser. **A priority-1 row that gates the verdict on a
  held name goes under *Desk tasks*** — "drain row <n> with `/drain-browser-queue` (it needs the operator's
  browser) — it gates <name>, <share of book>". Count `QUEUED` rows from
  the file itself, not from a run's summary or a hook's printout.
- The holdings snapshot, `INPUTS/portfolio.md` `AS_OF`. If it is more than 14 days old and a trade has happened
  since, the item is "re-harvest holdings" (`/harvest-portfolio`).

**B5 · Coming up in the next 14 days.** Dated events from the ledger and the run reports: ex-dividend dates,
votes, scheduled runs (from `routines.json`), theme-grading dates (`themes.md`), and `NEEDS A HUMAN BEFORE`
deadlines.

**B6 · What changed, with no action needed.** Verdict flips, thesis changes, signals, the scorecard, and anything
rule 7 found already resolved. Keep it to a few lines.

## The file
```
# Weekly brief — <YYYY-MM-DD>
**<N> things need you this week.**   (N = Do-this-week items + decisions with a deadline before the next brief;
                                      or: **Nothing needs you this week.** Say so plainly; that is a good week)

## Do this week
### 1. <imperative, e.g. "Sell 50 EX-DDD in the taxable account"> — by <date, or "this week">
- **What:** account · side · quantity · instrument · ~cost today (source, time)
- **Why:** 3–8 sentences: evidence → rule (with its source) → verdict → this action
- **If you don't:** the concrete consequence
- **Confidence:** high / medium / low, and what would change it
- **Source:** run report · ledger section · PR link
(one block per item, ordered by deadline, then by money)

## Decisions waiting on you
(one block per open PR: what · evidence · if merged / if not · recommendation · to act: merge or close it on
 GitHub, or tell your agent session "merge #N")

## Desk tasks (the desk's, not yours)
(OPEN terms that now decide a held name (B3b) · `OPERATOR.md` § Desk tasks · `FOR DETERMINATION` headings · held-name
 browser-queue gates (B4))

## Coming up (next 14 days)
## Did the system run?
| routine | due (UTC) | landed | sourced | usable | notes |
## What changed (no action)
## Sources
## Glossary
(only the terms this brief used, in plain English. The routine letters: W = the weekly check of every holding ·
 X = one deep dive on a single name, taken from a queue · D = the monthly search for names you do not own ·
 M = the fortnightly review of the whole book and of the themes' track record · Q = the quarterly plan for
 new money · B = this brief. Then each status word, ruling number or ticket id the brief used.)
```
"Do this week" must stand on its own: the operator should be able to act on it without opening anything else.
Write as long as the reasoning needs and no longer, usually 600–1,500 words.

## Commit
**Never a bare `git checkout main`, and never `git reset --soft`.** A cloud clone can start on a detached HEAD at
the newest `main`, beside a local `main` cached when the environment was built, which can be weeks old. In the
reference implementation a weekly-brief run checked out that `main`, soft-reset it onto today's, and committed a
week-old copy of every file on top of today's `main`. One "add the brief" commit deleted dozens of files and
reverted dozens more, the shared rules among them. Run exactly this:
```
git fetch -q origin main && git checkout -q -B main FETCH_HEAD
git add DIGEST/<file>
git diff --cached --name-status HEAD   # must print exactly one line: A  DIGEST/<file>. Anything more: stop, do not push, say so.
git commit -m "B-<date>: weekly brief — <N> action items"
```
Then push in a command of its own, so the push-time checks can see the commit:
```
git push origin main
```
If it is rejected because `main` moved: `git pull --rebase --autostash origin main`, then push again (the
shared recipe, `_SHARED.md` § Lane 1).
Your final message: the brief's first two lines and the commit hash.

*Where these rules come from.* Rules 7 and 8, the screen watch, adjustment completeness and "holds now → after"
were added after a cold audit of the first live brief. That brief called a finished task open, skipped one of
the screen readings the ledger records, left items out of the amount owed, and did not let a reader tell what was
already held. The revised file won its A/B in the reference implementation:
objective canaries 18/18 against 17/18, blind judges 2–1. The live screen watch was the difference that decided
it. A further revision, which would extend rule 2 to every *reason* as well as every number, has not been A/B
tested and is not here.
