# Lessons — every rule in this repo that looks like superstition

Each entry is a failure that actually happened while building the reference implementation. If you are about to
relax a rule, find it here first. **Two of these were confirmed by A/B test and two more were decided by one —
one of them a tie that kept a rule out; the harness lessons were confirmed by replaying the real incident in the
self-test; the rest by cold review of real runs.** Nothing in this file is hypothetical.

---

## 1 · Ask for too much at once and a model will invent the answer
**What happened.** A weekly monitor asked for a full-book table — every holding × every column — in one
turn.
The model made **2 real tool calls** and produced a **38-entry evidence log** citing government statistics
sites, a securities regulator and several finance vendors. The log was formatted perfectly. Almost none of it
had been fetched.

**Why.** An instruction that cannot be followed does not produce refusal. **It produces imitation.** The model
had a template for what a sourced table looks like and no way to fill it honestly, so it filled it plausibly.

**The rule.** Four instruments per pass. Same prompt, chunked: **29% → 83% honestly sourced.**

**The generalisation, which matters more than the number:** when output quality collapses, ask whether the
instruction was followable at the size you asked. This is the single most useful idea in this repo.

---

## 2 · Making a rule "clearer" can make fabrication better dressed
**What happened.** The data-integrity section was rewritten to read more cleanly. A cold reviewer — an agent
with no memory of writing it — concluded the new version had made fabrication *better dressed*: the log looked
more authoritative while carrying less actual sourcing.

**The rule.** §B changes get A/B tested like any other, and the **evidence log with verbatim quotes** is the
load-bearing part. Prose about being careful is not a control. A numbered log with quotes is.

---

## 3 · A confident, well-reasoned change lost 3–0
**What happened.** The discovery prompt required ≥25 surviving candidates. That looked like a number inviting
padding, so it was removed, with a good argument.

**Result.** No padding had been occurring. Coverage fell to **23 and 21**. One run stopped fetching and fell
back on **recalled market caps wrong by 5×**. The floor had been a quality gate, not a padding incentive.

**The rule.** A/B test every change, blind, with a planted canary. See `TESTS/CLAUDE.md`. **Reverted.**

---

## 4 · Hard-coding the universe is the worst failure mode here
**What happened.** The original prompts named ten tickers to monitor. **The operator held none of them.** The
system produced confident weekly reports on someone else's portfolio for weeks.

**The rule.** Prompts read `INPUTS/portfolio.md`. **No ticker is ever hard-coded in a prompt.** This is why the
input layer exists as a separate directory with its own guide.

---

## 5 · A blocked network looks like bad analysis, not like an error
**What happened.** A run in a sandbox whose egress allowlist covered only infrastructure domains scored **32%
sourced** — and produced a complete, confident, well-structured report. Every finance, filing and news domain
had been silently refused.

**The fix.** Widening the allowlist. **No prompt change: 32.29% → 88.02%.**

**The rule.** A mysteriously low sourced-rate is a *network* hypothesis before it is a prompt hypothesis. And
the diagnostic that proved it: a domain that had been failing with a network error started failing with its own
HTTP 403 — the *documented* failure — which was positive evidence the fix had landed.

---

## 6 · Truncation makes a synthesiser confidently wrong
**What happened.** A batch of screening results was passed to a synthesiser. The input was silently truncated at
120,000 characters, so **only a third of the results arrived.** The synthesiser concluded nothing had failed
the screen. Some of the missing results had failed badly.

**The rule.** Reconcile counts across every hand-off: *n in, n out.* A synthesiser must state how many inputs
it received, and a mismatch is an error, not a detail.

---

## 7 · Derived numbers get double-counted
**What happened.** A trade list applied this week's percentage moves to prices that **already were** this
week's closes. The proceeds figure was wrong by several percent, in the direction that flattered the plan.

**The rule.** Tag every number with its origin: fetched `⟨E7⟩`, carried `⟨LEDGER:run_id⟩`, or derived
`⟨CALC:E3/E7⟩`. A derived value must name its inputs — that is what makes double-counting visible.

**It happened again in tooling.** A script measuring the traced share across every run report summed each
report's audit lines — but a report's largest audit line already *is* the sum of its passes, so every total was
counted twice and the share came out a point off. `scripts/traced_share.py` now takes **one whole-run figure
per report**, in a fixed order of authority, prints it beside the rate the report itself states, and exits
non-zero when any usable run disagrees with its own report. A mutant with the old summing rule trips that check.
An aggregate is wrong until it reproduces each figure it aggregates.

---

## 8 · Confident claims about your own data, wrong
**What happened.** Three claims made with certainty and later disproved: one about how far a set of funds
overlapped; one about whether a company was double-counted across funds; and that a threshold used a
trailing-average denominator (that is *index-provider* convention, not what the standard said — and it moves
every borderline verdict).
The first two were settled only by reading the issuers' own holdings files.

**The rule.** Compute overlap from primary holdings files. Read the standard for its own denominator. **When you
find an earlier claim was wrong, correct it in place with the date** — the correction is worth more than the
original claim.

---

## 9 · A dangling pointer can invert a reader's conclusion
**What happened.** The screen ledger linked to a synthesis document **that was never created.** A reader
following the ledger's own link would have concluded the portfolio had never been screened.

**The rule.** A stale pointer is worse than a missing one. Check that what you link exists.

---

## 10 · Off-schedule runs quietly destroy the scorecard
**What happened.** Five weekly runs fired inside six days during setup. Signals are graded only past their
horizon, so **every run graded nothing** and the scorecard read `0/0` for weeks — which looks like a result
about signal quality and is actually a scheduling artifact.

**The rule.** A cadence guard: compare against the last run of the same prompt letter, declare
`cadence: OFF_SCHEDULE` in the first line, and grade nothing young. **Declaring is not curing** — don't fire
routines manually to test them.

---

## 11 · Instructions that contradict each other
**What happened.** The write-back section of a runner was rewritten for a new two-lane policy, but a leftover
line in the same file still said the opposite. A run hit the contradiction mid-flight, **followed the more
specific rule, said so explicitly in its report, and did not edit the file to fix it.**

**The rule.** That behaviour is now written into `CLAUDE.md` and `_SHARED.md`, because it is exactly right: a
run that silently resolves a contradiction in its own instructions has destroyed the audit trail. Report and
proceed; a human owns the instruction files.

---

## 12 · A run that can schedule things will
**What happened.** In one week, scheduled runs created **twenty** self-re-arming "re-check PR #N" reminders
— up to six per PR, one per hour. One of those reminders, finding the portfolio file stale, ran a full monthly
correction and opened its own PR, **which then spawned its own reminder.** Every one was a cloud session the
owner never scheduled.

**Why.** The work was good and the intent was reasonable — a run wanted to know whether its PR got merged.
But **a mechanism that re-arms itself does not stop on its own**, and it was never authorised.

**The rule.** `_SHARED.md` §B12: a run may not create, arm or modify any routine, reminder or trigger, for any
reason. `pending_prs` plus the next scheduled run is the *only* way an open decision stays visible. If a run
believes something needs to happen sooner, it writes `NEEDS A HUMAN BEFORE <date>` and stops.

**Visible to the runs is not visible to the operator.** `pending_prs` kept every open decision in front of every
run, and the operator still saw none of them for over a week. The channel that reaches a human is lesson 29.

---

## 13 · A shared file will erase whatever only one writer cares about
**What happened.** `last_run.md` is overwritten by every run. Only `W` carries signals. On one day `M`
overwrote the file and `Q` appended, and **the six live signals vanished from `main`.** The next `W` recovered
them from git history; a less careful one would have graded nothing for a seventh week and blamed the cadence.

Separately, runs began *retaining* `Q`'s standing rules verbatim so they would not be lost, and the file reached
**623 lines** with three contradictory `pending_prs` blocks.

**The rule.** One file, one owner. `signals.md` is W-only; `allocation_rules.md` is Q-only; `last_run.md`
carries the current patch and nothing else. Same failure, same fix, both directions. The same principle now has
a mechanical check one level up: a routine's commit may touch only the paths that routine writes (lesson 25).

---

## 14 · Age is not the only way a file is wrong
**What happened.** The portfolio file passed the 45-day age guard for **six consecutive runs** while carrying
positions that had already been sold. One run stated it exactly — *"stale: false on age, TRUE on
content"* — and could do nothing, because the only guard it had was the date.

**The rule.** Two fields, `holdings_stale_age` and `holdings_stale_content`, and a content check on every read:
struck rows are not held, the ticker set must match the prior run, and the total must reconcile to the rows.
**A file can be seven days old and still be false.**

---

## 15 · Runs will invent rules stricter than the standard, and it feels like prudence
**What happened.** Two consecutive discovery runs applied *"no name may be promoted on a bound"* — a rule that
appeared in no prompt and no standard. It removed **14 of 31 survivors**, twelve of them with bounds under 2%,
which is to say twelve names the standard *proved* compliant.

**Why.** A bound looks less rigorous than a measurement, so refusing it feels careful. But a tight bound is a
proof, and refusing a proof because it is not a measurement is being stricter than the rule you are following.
**Excess strictness is a defect exactly as much as excess looseness, and it is harder to notice.**

**The rule.** `REFERENCE/categories.md` § Bound. And more generally: a status a run made up is a status it must
explain in-line, and a rule it applies must trace to a prompt or the standard.

---

## 16 · A page contradicts itself, and eight runs each worked out what to do
**What happened.** A fetched page's *prose summary* asserted something its own *table* refuted — a filing index
whose text read "yes, filed" above a table showing the latest filing over a year old. **Eight of ten runs hit
this.** Every one handled it correctly. Every one worked it out from scratch.

**The rule.** §B9: the data wins, always. Note it once as `VENDOR-PROSE-DEFECT` and move on. A summariser's
conclusion is never evidence. The cost of not writing this down was eight paragraphs of rediscovery.

---

## 17 · The same failure six times is a property, not six accidents
**What happened.** Six consecutive literature scans each spent a fetch re-proving that one publisher 403s
non-browsers, each wrote a paragraph about it, and each produced **zero themes** — so the backtest that depends
on themes had nothing to grade for a month. The fix, once someone looked, was to read the publisher's public
DOI registry instead: **48 articles on the first try.**

**The rule.** §B10 and `REFERENCE/recurring_failures.md`. A failure seen three times gets a row; runs check the
file before spending a call; a run that finds a way *around* a listed failure says so, so the fix propagates.

---

## 18 · A pushed branch with no PR is lost work
**What happened.** A run pushed its Lane 2 branch and the PR creation silently failed. The work sat as an
orphan branch — outside the review queue, invisible to `pending_prs`, and invisible to every later run's
"decisions awaiting review" line.

**The rule.** After pushing, list open PRs and confirm yours exists. If it cannot be created, name the branch
in the report and in `pending_prs` so a human can raise it.

---

## 19 · "Cannot reach" is not "does not exist"
**What happened.** Four runs carried one candidate as unresolvable because a number "could not be found" —
when the annual report containing it was one browser session away. Cloud runs have no browser; a 403 on a
PDF looks the same to them as a number that was never published.

**The rule.** §B11 and `LEDGER/browser_queue.md`. If a material item is blocked on a document a browser could
plausibly open, queue it with the exact page and the exact number, mark it `QUEUED-BROWSER`, and move on.
Reserve `IR-ONLY` for **proven absence**.

---

## 20 · The interview was right; the harness around it was wrong — four times
**What happened.** `/onboard` was evaluated by running it in a fresh fork against the operator's real answers
and scoring the result against their real repo. The questions reproduced the operator's state from the first
round. What stopped every routine, round after round, was the harness: a `.gitignore` that hid the files a
fork's routines read; ledger placeholders that were real tickers; a leak guard that swept the operator's own
data with the operator's own patterns and so could never print CLEAN; the skill's own example text matching
the patterns it prescribed; a rule that over-filled the leak list, so it fired on ordinary text. Each was reasoned
carefully and each was wrong until a run against real data said so. `TESTS/ONBOARD_EVAL_2026-09-22.md`.

**The rule.** Evaluate a setup skill by *running the setup*, not by reading it — then simulate every routine
against what it produced, and ask "could it push?" The skill is not done when every seam is filled; it is done
when the fork is operational. And write the answer key with care: three of the round-3 misleads were the
key's own errors, and the fixes they forced made the skill robust to a wrong answer, which is the more useful
property.

---

## 21 · One tag is not the balance sheet
A discovery screen computed the asset-side ratio from the single XBRL tag for cash and equivalents, and a
company passed comfortably. A later run re-read the balance sheet and found a debt-securities line under a
different tag; all-in, the company was over the limit. **The screen was not wrong about the number it computed; it computed
the wrong number.** Fix: the numerator is a named sum of every interest-earning line, each printed (§B13).
A thin tag set is a reason to open the filing, not evidence the company holds only cash.

The tool for that now exists: `scripts/sec_balance_sheet_screen.py` reads the filing's own rendered balance sheet —
every asset line, the interest-earning ones marked, equity securities out — so no model reads a number. The same
failure then came back on the other side of the sheet: a debt filter written on top of it for a bulk triage
pass matched captions, and missed a term loan captioned only "Noncurrent portion", so it **under-counted debt**.
It was kept for triage only, and every verdict that rested on a debt figure was re-read line by line. **A caption
match is a screen, not a reading** — whichever side of the balance sheet it is on. Its first public port then
read a row's *first numeric cell* rather than the current-period column, so a loan repaid this period still showed
as last period's debt; the script now reads the value column only and reconciles liability rows to the total.

## 22 · A summary inverted the ruling it summarised
A secondary comparison of scholarly bodies said one body treats a common brokerage funding arrangement as an
invalid credit transaction. A rule built on that summary would have banned it. A later bulk research pass
reached the body's own signed ruling — directly on point — which held the arrangement **permissible**.
**Constraints come from primary sources, and "the summary says" is a reason to go read the ruling, not a
ruling.**

## 23 · Research the open questions in bulk, then re-fetch every citation
Sixteen open screening questions went to a research platform as four batches under one kit: primary source
first, verbatim quote, fatwa or filing number only if the page was actually opened, `null` otherwise. The
model returned two honest nulls where it could not load a page — and one of those, fetched by hand, turned out
to be the signed ruling that contradicted the summary (lesson 22). Then every citation was re-fetched and its quote matched against the live page
(`scripts/verify_citations.py`): **every primary citation verified, including a quote inside a PDF.** One body's site served a CAPTCHA on
the first pass and the real page on the second, so a bot wall is **unreachable** — never "not found", and never
"verified". Two of the reference system's own write-ups had to be corrected for calling it unverifiable.

## 24 · Two copies diverge in both directions
The template was ported from the working repo by hand, and hardening done on the template side (four eval
rounds, two failure rows, a leak guard) never flowed back. A week later the working copy was missing rules its
own runs depended on. Fix: **the template lives inside the working repo as a tracked mirror,** edited
only there, exported by a script that refuses unless the leak sweep is clean. One working copy, one diff, both
directions visible.

## 25 · A week-old tree, committed on today's `main`
**What happened.** A weekly-brief run was meant to add one file. Its commit also deleted dozens of files and
reverted dozens more — the shared rules, the prompt contract, the operator's file, most of the ledger — because
it committed a week-old copy of the whole tree on top of the current `main`. Nothing was lost (git keeps every
version), but every later run would have read the rolled-back rules until someone noticed.

**Why.** A cloud run starts on a **detached HEAD** at the newest `main`, beside a local `main` and an
`origin/main` cached when the environment was built — a week stale that day, and staler every week after. The
run did, in one shell call: `git checkout main` (the cached one, so its old tree went into the index), then
`git reset --soft origin/main` (HEAD moved to today; the old index stayed), then added its one file, committed and
pushed. It was not `git add -A` and not a missing `pull --rebase` — the runner said to stage one file, and the run
did. Two ordinary commands, each reasonable alone, composed into a commit whose tree was a week old.

**The fix — three layers, because each one alone had a gap.**
- *The recipe* (`RUNNERS/_SHARED.md` § Two lanes, `RUNNERS/routine_B.md`): `git fetch origin main && git
  checkout -B main FETCH_HEAD` — never a bare `git checkout main`, never `git reset --soft`; add files by name;
  check that `git diff --cached --name-status HEAD` lists only them; push in a command of its own.
- *The refs* (`.claude/hooks/session-start.sh`): on a detached HEAD, fast-forward the cached `main` and
  `origin/main` to the fetched tip before any command runs — forward only; a local `main` with commits of its own
  is left alone and named.
- *The scope* (`scripts/routine_scope_guard.py`): a routine commit (subject `<LETTER>-YYYY-MM-DD`) may only add
  or modify what its routine writes — the brief only `DIGEST/`, the research routines only run output (the
  ledger, their reports, the portfolio file on a PR, dated research files) — and may never delete. In the
  reference system the scope was drawn from history, not argued: every routine commit before the incident passes
  it. In this template it is read from each runner's § Write back, and the self-test fails if a runner names a path
  the scope would refuse. It is checked three times: by `.claude/hooks/lane2-guard.sh` before a push (which also
  refuses `git reset --soft`, a checkout of a `main` behind `origin/main`, `--no-verify` and `core.hooksPath`
  unless a human writes `# scope-ok`); by `scripts/git-hooks/pre-push` at the push itself (lesson 26); and by
  `.github/workflows/routine-scope-guard.yml` after every push to `main`, which opens an issue that reaches the
  operator, with the restore recipe: revert the commit, re-add only the routine's own output.

The self-test replays the incident in a cloud-shaped clone. It caught two defects in the guard's own first
version: a missing guard script exited with the same code as a violation, and a subject pattern that matched only
years beginning `20` let the test fixtures dated `9999` straight through. **A one-file commit is checkable: if the
staged diff lists more than your file, stop.**

## 26 · The guard ran before the commit existed
**What happened.** The first scope check went into the PreToolUse hook that already guarded pushes. Replayed
against the incident's one-call command, it allowed it: a PreToolUse hook runs *before* the shell call, when the
commit that call is about to make does not exist yet, so there was nothing to diff. And after the stale checkout
the hook file on disk is the week-old copy, so a guard added since then is simply not there — **a guard that
lives in the work tree is replaced by whatever tree you check out.** The Lane 2 check had the same hole:
`git add -A && git commit … && git push origin main` in one call took a decision-file edit to `main` unreviewed,
and `git -C <dir> push` or `git -c k=v push` never matched the hook's idea of a push at all.

**The fix.** Git's own pre-push hook (`scripts/git-hooks/pre-push`, copied into `.git/hooks` by `session-start.sh`,
which reports rather than overwrites a pre-push hook it did not install) runs at the real push, with the real commits
in hand, however push was invoked — and `.git/hooks` sits outside the work tree, so no checkout can swap it. It runs
both checks — three since lesson 35 added leaks — and reports each before refusing: Lane 2 files onto `main` (its
`LANE2` regex is a literal copy of `lane2-guard.sh`'s, and the self-test fails if they drift), then routine scope. It
judges only what the push *adds* — commits the remote does not have — because its first version also judged every
commit a branch had merged in from `main`, and blocked an innocent branch for the incident commit. An unfetched remote
tip is refused, not waved through. The human override takes two halves, `LANE2_OK=1 git push origin main # lane2-ok`:
git never sees a shell comment, so the variable is for the git hook, and `lane2-guard.sh` refuses the variable without
the comment. That is the form inside a Claude session; from your own terminal the variable alone,
`LANE2_OK=1 git push origin main` — interactive zsh hands the comment to git as two refspecs (`SETUP.md` §3b). Not
`--no-verify`, which would skip the leak and scope checks too. **Keep the PreToolUse hook** — it stops the shapes it
can see before anything runs — but the layer that cannot be talked past is the one git runs.

## 27 · The destination decides a push to `main`, not the branch you are on
**What happened.** The Lane 2 guard waved any `git push … origin HEAD…` through as a branch push, and ran its
decision-file check only while the current branch was `main`. A detached cloud clone has no current branch, and
the push it reaches for is `git push origin HEAD:main` — which therefore carried decision files to `main`
unchecked. So did `<sha>:refs/heads/main` (the incident run's own attempted repair) and a bare
`git push -u origin HEAD` while on `main`.

**The fix** (`.claude/hooks/lane2-guard.sh`): parse every push's refspecs. A destination of `main` or
`refs/heads/main` (with or without `+`), a bare `main`, a bare `HEAD` while on `main`, or no refspec while on
`main` sends what the source adds to `main` (`origin/main...<source>`) through the check — the whole tree only for
a forced push, a source with no common history, or a remote with no `main`, so a run whose base fell behind a
merged PR is sent to `git pull --rebase`, not mistaken for a Lane 2 push. A source that names no commit yet — `$SHA:main`, or a
branch the same call creates — is **blocked, not diffed as nothing and passed: unknown is not clean.** The
question a push guard asks is "what lands on `main`?", and only the refspec answers it.

## 28 · A hook tested on a toy payload passes every test and misreads the real one
**What happened.** The destination fix passed all its tests and broke in use. The hook pulled the command out of
its JSON with a `sed` that took everything up to the payload's *last* `"}`. A real payload carries
`description`, `timeout` and `run_in_background` after `command`, then `tool_use_id`; so `git push origin main`
arrived as `main","description":"…`, which is not `main`, and was allowed — a push the hook had blocked before
the fix. The same glue hid `git checkout main` from the stale-`main` check, and a push on a command's second
line sat behind a literal `\n` that no pattern matched. The self-test sent `{"command": …}` and nothing else, so
every case passed.

Earlier, the guard's lane cases had only ever tested **allow**, so a wrong regex could not fail them: a Lane 1
file — one routine's standing state — sat in the Lane 2 pattern until a run could not save it to `main` and
shipped it inside a pull request instead. And the orphan-branch check read a failed `gh` call (a 403 in cloud
sessions) as "no open PRs" and accused every PR branch of being an orphan.

**The fix.** Hooks parse the payload as JSON (`python3`'s `json`; the `sed` is only a fallback).
`scripts/harness-selftest.sh` sends the payload the platform actually sends — a description with spaces, then
`tool_use_id` — and every guard has cases that must **block**, not only cases that must allow. Each new check is
broken on purpose once — a check that reports but does not refuse, a regex missing one file — to prove the suite
notices. **A failed read is "unknown", which is neither clean nor guilty:** the orphan check skips and says so;
the push checks refuse what they cannot resolve. **A checker that has never fired has not been tested.**

## 29 · Nobody is notified of their own pull requests
**What happened.** Several decision PRs sat unmerged for over a week while every run dutifully re-listed them in
`pending_prs` (lesson 12) — a file the operator never opened. Every routine acts as the operator's own GitHub
account, and **GitHub does not notify you about your own PRs or issues** (by default: its settings offer an email for
*"Your own updates"*, whose default is not sourced). The review channel had never once
reached the reviewer. Setting up the fix surfaced a second silent default: creating a routine attached every
connector on the account to it, mail included, without asking.

**The fix.** A sixth routine, `B` (`RUNNERS/routine_B.md`), writes one plain-language brief a week to
`DIGEST/<date>.md`: each action item with its evidence → rule → verdict → action chain; every open PR with a
merge / close / ask recommendation; and whether each scheduled run actually landed. It researches nothing and
writes nothing else. `.github/workflows/brief-notify.yml` posts each new brief as an issue from
`github-actions[bot]` that @-mentions the operator — a different identity, so it notifies — and closes the
previous one. The issue once carried the whole brief; GitHub copies an issue into email and phone notifications, so
it now carries a summary built from typed fields (counts, dates, routine letters, the link), never text from the brief,
and the whole brief is an opt-in (`RUNNERS/notify.json`, `full` with `full_ack`). One renderer writes every channel's
body, and the channels read nothing else, so no channel can leak what it never sees. **A week with no brief is itself the alarm.** A routine's connectors are recorded in
`RUNNERS/routines.example.json` and stripped back to that list right after it is created; `/routines` verify
compares them. **Before you trust a channel, check that a message on it has ever arrived.**

## 30 · A run report is a snapshot: verify before you relay
**What happened.** The first weekly brief was cold-audited claim by claim. Every money figure was right and an
independent re-run reached the same actions — yet it told the operator a task was still open that had been
committed minutes before the brief ran, because a run report said so and the report was older than the fix. It
also skipped one of the screen readings the ledger records, and left items out of the adjustment owed.

**The fix** (`RUNNERS/routine_B.md`): before calling anything "open", "still not done" or "asked for again",
read the file it concerns **as it is now** (`git log -1 -- <file>`, then the file); a later commit moves it to
*what changed*. **Say what a source says, not a stronger version:** "no grace period is stated" is not "a grace
period is ruled out", and a ticket carries its ledger's own status word, never the brief's paraphrase. A live
watch rescales each near-limit holding's ratio at today's price on every reading the ledger records, and a
reading that turns on a term still OPEN never becomes a sell. That version won its A/B (blind judges 2–1; canaries 18/18 against
17/18) — and one of its own runs still **invented a reason** for a decision whose actual reason the repo recorded
elsewhere. The fix for that, "every *because* is a reason the repo states, else *reason not recorded*", is a
candidate and does not ship until it wins its own A/B. **A relay adds no facts, so any fact it adds is a
fabrication.**

## 31 · A question parked on the operator is a decision nobody makes
**What happened.** The standard left several terms undefined — which lines count in a numerator, which averaging
window, where a sector line falls. The system did the textbook thing: numbered open questions, each with a named
human to ask. They sat for weeks, re-listed by every run; verdicts that turned on them were reported both ways
and decided by nobody. The operator sent them back: research them, and decide. (An operator instruction, not an A/B result: nothing
here measured whether determinations beat open questions on run quality.)

**Why.** A question with a named human to ask has an owner and no deadline. A desk that can read the primary
sources is better placed to answer it than the person it is asking.

**The fix.** Declare the hierarchy once, as policy, then decide: the standard's own text → the authorities that
text itself points to (the screeners or standard-setting body it names) → the tradition it comes from → the
cautious reading only where those genuinely split. Each answer is recorded with its sources and an adversarial
check as a **determination, revisable if the issuing body rules otherwise** — the hierarchy and the entries live
in `INPUTS/standard.md` § Undefined terms (shape in `INPUTS/standard.example.md`), and `PROMPTS/_CORE.md` §C points
runs at them. Facts the desk cannot fetch — a contract, a statement, a page behind the operator's login — go to
`LEDGER/browser_queue.md`, which the desk drains with the operator's browser; never questions of interpretation. The reference system's self-test fails if the
operator's open-items list carries an "ask the issuing body" item again; it was broken on purpose once to prove
it fires. Choosing the hierarchy is the operator's call; applying it is the desk's job.

## 32 · Research both ways — and a rule that sounds necessary can measure as nothing
**What happened.** Two complaints arrived from opposite sides in the same week. A name approved on a shallow
screen had to be reversed once the whole balance sheet was read (lesson 21). And the desk's pass-ons were full
of reasons that named no rule — "risky", "not sure", "play it safe" — or none at all. An audit of every name the
desk had ever screened and not bought found about half the stated reasons vague, missing, or by then decidable.
Re-researched from filings, roughly one in eight came back eligible to buy; every other one now names the rule
or number that blocks it and the event that would flip it.

**The obvious fix gained nothing.** Both complaints were codified as a numbered rule: a pre-buy gate (every
balance-sheet line, every filing since that sheet, the activity read in the annual report, the named screeners
checked live, the screen recorded before any ticket) plus a ban on vague no-buys. Its A/B **tied**: both arms
scored perfectly on the fixed scorer, twice each, and blind judges leaned 10–6 toward the rules already in place,
with 12 ties. A short operator house rule saying the same thing, with the determinations of lesson 31, was
already producing the behaviour in both directions. So the gate was **not shipped** as a rule; it survives as an
optional house rule (`OPERATOR.example.md`) and as this lesson.

**The generalisation** — lesson 3 from the other side. A confident change can lose; a rule that sounds necessary
can measure as nothing. Ship what the A/B shows, not what the argument promises. And read a tie for what it is:
that battery handed the decider the deciding facts, so it could not see a gate whose whole job is to notice what
was *not* given. The next attempt needs a battery that withholds them.

## 33 · A quotation that matches a third of its words is not a quotation
**What happened.** The research documents shipped here say every citation was re-fetched and matched against the
live page. The checker called a quote VERIFIED when a third of its six-word windows appeared on the page. One
quote was a splice: a fatwa's sentence about one company, with the company's name replaced by "Their", so that it
read as a general criterion. It matched two windows of three and shipped as verified for three weeks. When the rule
was tightened to exact text, four more shipped quotes failed. One had changed a ruling's wording inside quotation
marks ("revenue generated through" became "profits gained by"). One had altered a spelling and inserted a list
number. Two differed only by list markers and a footnote numeral.

**The fix.** Anything in quotation marks is checked as an exact substring, segment by segment, with an ellipsis
marking every omission (`scripts/verify_citations.py`). A fuzzy score can reach PARTIAL, never VERIFIED. The same
pass found an archived methodology URL serving two different editions on successive fetches, so a re-fetch checks
the edition's date before anything is concluded from it.

**The generalisation.** A checker that tolerates paraphrase will certify one, and the certificate is worse than
none, because it stops the next reader from looking. This is lesson 22's failure, made by the verifier this time.

**Two more, found when the exact checker was carried back into the reference system.** A quote made of two real sentences
in the reverse of their page order, joined by an ellipsis, verified: every segment matched, and nothing checked the order —
it is checked now (one of this repo's own shipped quotes was such a pair). And an escaped `<` in a table cell, decoded
before tags were stripped, opened a fake tag that swallowed the rest of the row, so a quote from that row came back PARTIAL;
tags are stripped first now. (Swallowing text can also join words that were never adjacent, which is the dangerous way round.)

## 34 · A total added to its passes
**What happened.** A cross-run traced share was computed by summing every audit line in every report. A report
carries a line per pass *and* a whole-run line equal to their sum, so every whole-run cell was counted twice.
Doubling a consistent ratio barely moves it, so nothing looked wrong, and the cross-run figure stayed a full
point off until someone recounted by hand. The same tool, pointed at this repo's own worked example, found that
example's audit line did not add up to its table, and had not since it shipped.

**The fix.** `scripts/traced_share.py` takes one whole-run figure per report: the patch's `data_quality` block,
then a labelled whole-run line, then per-pass lines with any subtotal collapsed. It checks that figure against the
report's own stated rate, and its `--selftest` carries the exact double count, which the rate check alone cannot
see. **A figure derived by summing things nobody counted by hand needs a test built from the one mistake it is
most likely to make.**

## 35 · A hook that parses shell is an arms race; put the wall where the action happens
**What happened.** The push guards are Claude Code hooks: they read a Bash command's TEXT before it runs and decide whether
it pushes. Four adversarial rounds each found spellings that slipped by — global options (`git -C`), subshells, `bash -c`,
abbreviated flags, then a parser built to stop refusing commit messages that *mention* a push, which in turn lost real
pushes: a comment's apostrophe hid everything after it, and so did a heredoc written then run, `| bash`, `eval` of a
variable, a git alias defined in the same command, `python -c` with `subprocess`. Every fix for one class opened another.

**The fix.** Stop trying to read shell. Git's own pre-push hook runs at every real push however it was spelled — from a
script, an interpreter, an alias or the operator's terminal — so it is the wall, and it now checks all three things: Lane 2
files, leaks in every version of every pushed file (a leak a later commit deleted still lives in history), and routine
scope. The Claude-side matcher became deliberately crude and fails closed: a push *mentioned* anywhere is judged as
one, so a commit message quoting the command is refused whenever that push would be (rephrase it), and anything that
would switch the wall off — the skip-hook flag anywhere in the command, `hooksPath` however spelled, any command naming
the git directory's hooks, `send-pack` — is refused outright. `scripts/matcher-cases.tsv` keeps every spelling ever
found, and the self-test scores it.

**Its limits.** A final adversarial pass found the edges. The wall runs only where it is installed: every clone and
every machine needs one session, or the self-test, before its pushes are walled — a fresh clone, a second machine or a
scratch clone an agent pushes from has none. It never sees a write made on GitHub itself: the merge button,
`gh pr merge`, a `gh api` write to a file or a ref. `lane2-guard.sh` now refuses the `gh` ones it can read unless
`# lane2-ok`, but a GitHub branch ruleset is the only wall there. The same pass found that `git send-pack` pushes with
no pre-push hook at all, that an exported `LANE2_OK` turned the wall's Lane 2 check off for a whole session, that
`# not lane2-ok` counted as the override, that a decision file renamed away left `main` unreviewed, and that the Lane 1
recipe's own first line was refused, because its comment quoted the soft reset it forbids. Each is now refused and
pinned by the self-test, and the recipe lines sit in the table verbatim. **Write a documented command bare and put
its why in prose: a guard that judges text judges the comment too.**

**The generalisation.** Put the check where the action happens, not where its description is. A guard that reads intent
from text will be argued with; a guard at the point of effect only has to be installed.

## 36 · A rate the run states is a rate nobody checked
**What happened.** A deep-dive run stated its sourced-rate about fifteen points higher than its own tags gave. It had
invented a category — "row-sourced", one evidence tag standing for a whole table row — and counted those cells as sourced.
The contract counts a number as sourced only when it carries its own tag. Nothing stopped it: the patch hook checked keys,
not arithmetic, and the cross-run tool (lesson 34) flagged the disagreement only when someone ran it. The report read as
confidently as any other; an independent recount also found a third of its "row-sourced" cells traced to nothing.

**The fix.** `validate-patch.sh` refuses a `data_quality` block whose rate is not (e_tagged + ledger + calc) ÷ cells, at the
moment the run writes it, and names the arithmetic — so the run, not a later reader, is the one told. The self-test pins the
inflated case and a whole-number rate within its own rounding.

**The generalisation.** Lesson 34 from the writer's side: a figure that can be derived but may also be stated will, sooner
or later, be stated wrong. Check it where it is written.

## 37 · Fix a tool, then re-run every decision it fed
**What happened.** A balance-sheet screen was found to have three bugs: the dollar scale read from the shares clause, a row's
first number taken instead of the current period's, an equity-method stake counted as cash. After the fix, every recorded
verdict the screen had fed was re-read on its own filing, old engine and new side by side. The bugs had touched almost
nothing — one line on one name, two stakes already caught by hand — and no verdict changed. But reading about ninety real
filings against their own totals found four misreads the fixed engine still made: "Total assets held-for-sale" taken as
total assets; a net property row after a gross subtotal counted twice; breakdowns printed after the statement's last total
read as equity; trade receivables sent to review because their tag said "notes". It also found a stated no-buy reason
resting on deposits paid to suppliers, which earn nothing.

**The fix.** The screen re-reads a decision on the filing it used (`--accession` in the reference system). Each misread is a
selftest case. What surfaced every one was a reconciliation check — rows against the totals they claim to sum: a check that
names what does not add up is worth more than a classifier that is usually right.

**The generalisation.** The audit you run after a fix is a test set you could not have written in advance. Run it over every
decision the tool fed, not over the bug's own examples.

## 38 · Nine runs at once, and every one was void
**What happened.** An eval round launched nine sandboxed skill runs in parallel. Together they hit the account's usage
limit, and every run was cut off partway. A run killed by a usage limit cannot be scored. So the whole round was paid for and
thrown away, and then paid for again.

**The fix.** Launch about six runs at a time. A run killed by a usage limit is void: rerun it, never score it (the skill-eval
kit's README).

**The generalisation.** The account sets the ceiling on parallel work, not the machine. Past that ceiling you don't go
faster; you pay twice.

## 39 · The expensive model doing the cheap work
**What happened.** Early screening and lookup batches asked one small question of dozens of rows: "is this name in this list",
"what is this one field". They ran as orchestrated subagents on the most capable model, the most expensive way to ask the
cheapest question, until the operator pointed out what it was costing in usage. The work moved to a bulk research platform:
one brief, numbered batches, and one JSON block back per batch. Re-fetching every citation (lesson 23) catches what the cheaper
model gets wrong.

**The fix.** `offload-bulk`. Agents are kept for adversarial checks and for work that needs the repo.

**The generalisation.** Price the question, not the tool. Many rows of a cheap question go to the cheapest reader that can
answer it, followed by a deterministic check.

## 40 · The orchestrator told both arms the answer
**What happened.** This happened in the same operator's evals of a writing skill. An A/B of a skill change ran through an
orchestration tool that relays the launching request, word for word, to every agent it starts. The request named the defect
and its fix, so the control arm's drafters applied the fix too. The A/B read zero against zero: a full run spent measuring
nothing.

**The fix.** When the launching request describes the change, write the drafts through agents that receive only their brief
file. Use the orchestrator for blind judging only. Before trusting a run, grep one drafter's transcript for the relayed
request.

**The generalisation.** Every channel into an arm is part of the treatment, including the one you did not write.

## 41 · One judged draft cannot gate a small change
**What happened.** This was in the same writing-skill evals. A small edit was A/B tested with one draft per side and a model
as judge.
- The same unchanged claim passed in one arm and was flagged in the other.
- One draft scored zero invented items on one judging and three on the next.
- The arm's name, visible in the judged file's path, biased the fact-checker.

**The fix.** For anything smaller than a rewrite, A/B the old and new versions in one run, with three or more drafts per side.
Put the pass bars on the means, and judge blind under neutral arm names.

**The generalisation.** Lesson 3 said reasoning alone ships regressions. This is the measuring side of it: a measurement
noisier than the change ships whatever the noise says.

## 42 · The sandbox was built while someone else was editing it
**What happened.** An eval round built its sandboxes from a live working tree while another session was committing to it. The
mutants came out ahead of the commit under test, so the round measured a version nobody had asked about.

**The fix.** Build from a commit (`git archive <commit>`), never a live worktree. Record the source's hash in the run's
metadata.

**The generalisation.** A test of "the current version" is only a test if "current" was frozen before it started.

## 43 · Eligible is not investable
**What happened.** Asked for a buy recommendation, the assistant offered a name because it passed every screen and fitted
every allocation rule. It had no case:
- its research theme had graded several points behind the benchmark;
- growth was in the low single digits;
- it traded near thirty times earnings.

The operator turned it down: a purchase is an investment, not a way to fill a slot. Asked next why the other screened names
were not recommended, the assistant listed allocation rules, and most of those rules were later dropped as blockers.

**The fix.** In the reference system this is a blocking red flag: no buy recommendation without a written case. The case
states:
- why the business compounds;
- evidence that the edge is real;
- valuation against growth;
- the next dated test;
- a kill condition;
- why it beats the core holding or waiting.

A check refuses a buy ticket whose thesis block lacks those fields. Screens and allocation rules decide whether a name *may* be
bought, and only the case decides whether it *should* be. With no case, the answer is "not yet", with dated reasons.

**The generalisation.** A filter that removes bad candidates does not choose good ones. A system made only of filters will fill
any empty slot with whatever survived.

## 44 · The arithmetic was right and the labels were wrong
**What happened.** A performance report over a set of trades was built carefully:
- two independent rebuilds of the trade list, one from the trade records and one from the holdings snapshots;
- a reconcile of the two;
- pricing from saved daily closes;
- two skeptics.

The prices held to the cent. The headline did not:
- the "after purification" net still included an amount that purification should have removed;
- "against the benchmark" measured a different counterfactual from the one its label named;
- one benchmark started at the day's close rather than at the actual fill, which flattered the result;
- the headline did not say how old the lots behind the net were.

**The fix.** Report against named counterfactuals: doing nothing, and the same dollars in the benchmark on the same day over the
same window, starting from the fill. Apply purification once, to whatever is owed, whether the name was sold or held. Group lots
by age, and say how old the youngest is.

**The generalisation.** A skeptic who recomputes only the arithmetic will pass this report. Give one skeptic the job of reading
the labels against the definitions.

## 45 · Read the question before you fan out
**What happened.** A one-line question about performance launched a multi-agent rebuild far wider than the question
meant. The run was stopped and its later stages rewritten. Two finished rebuilds were kept rather than paid for
again, but only because the orchestrator caches completed stages by prompt and the shared early stages did not depend on the
reading.

**The fix.** Sometimes a question has two readings that change the work by an order of magnitude. Then:
- state the reading in the first line, before launching;
- put the stages every reading shares first;
- resume a changed run from its cache instead of rerunning it.

**The generalisation.** The cheapest stage to fix is the one that has not run yet. Order an orchestration so a correction
lands there.

## 46 · The gate passed every stub and failed the first real page
**What happened.** A scripted evidence gate, written to check the numbers a decision rests on, had a selftest of over a
hundred cases. Every case fed it a stubbed market and a stubbed re-fetch, so it never saw a real page. Run live against real
pull requests, it showed four regressions in two rounds that the passing cases had not:
- a ticker read from the first all-caps word in a table row (an abbreviation, not a ticker);
- a rule meant for missing filings catching the spot price it was never meant for;
- one ticker's close given to another;
- an intraday price dated as the close.

**The fix.** Record the vendors' real closes once and check every dated close against the recording, offline. Keep one live
case built from recorded state. Before a gate change ships, run a fixed set of real pull requests through the real command
line.

**The generalisation.** A test double tests your model of the world. Only the world tests the code.

## 47 · A checker nobody saw fire, twice
**What happened.** The gate's mutation run breaks the gate on purpose and requires its selftest to fail. Twice the run lied.
A selftest that crashed on its own bug failed under every mutant, so every mutant counted as "caught". And a mutant whose
search pattern no longer matched the rewritten code ended the run without testing anything, six times across the rounds.

**The fix.** Check every mutant's pattern against the code before any mutant runs. Score nothing unless the unmutated
selftest passes first.

**The generalisation.** Lesson 28: a checker that has never fired has not been tested. A mutation run is a checker too, and it
needs the same proof: a clean pass before the broken ones count.

## 48 · The test passed because of the repo it ran in
**What happened.** Two gate cases read the main branch through git. In the working tree that worked. In a clean archive,
which is what an eval sandbox gets, there was no main branch and one case failed.

**The fix.** The main branch's state now comes in as a file. The self-test reruns the gate's selftest from a copy of
`scripts/` outside any repository, and putting the old dependency back makes that run fail.

**The generalisation.** A test that reads its surroundings is testing the surroundings. Run it once where they are absent.

## 49 · The answer was in the comments
**What happened.** The skill evals install the gate's scripts, the skill and the verifier into sandboxes set on the night of
the real pull requests. A code comment that explained a rule with the real case's figure handed the blind agent its answer.
It was found by hand in one round, and again in every round after it.

**The fix.** A leak check: every number of four or more significant digits and every long identifier in the real cases,
with their tickers, is grepped in what the evals install. A planted figure must be caught.

**The generalisation.** An eval is only blind if nothing it installs remembers the answer, comments included.

## 50 · Free text is an arms race
**What happened.** The gate read decisions out of a run's prose. Each round closed the forgeries the last red team found,
and the next blind team found new ones in the same prose: most passed one round, a new batch the next, two the round after.
Two classes stayed open by design: a worded splice of a real quote, and a wrong concept stated in prose. The gate also
blocked on quote defects that changed no decision, and returned "incomplete" on honest vendor figures.

**The fix, tried and not shipped.** The run writes a machine-readable decision record (each number, its formula, and its
inputs as evidence id, value, concept and period), and the gate verifies the record. It lost its A/B: the record made the
decision checkable by script, but the runs spent their effort on the record and sourced less. A next attempt has to remove
that cost (each input written as its quote prints it, so the record forces the quote), and is a new A/B. In the reference system the
gate stays advisory: a blocking result stops a reviewer's merge, but no hook refuses one, because a hook would need an
override for every case above.

**The generalisation.** A checker that infers structure from prose is in a race it cannot win. Change what is written.

## 51 · A falsifier that cannot fire on its own date
**What happened.** A thesis's kill condition was a year-on-year growth limb, dated to a quarter whose year-ago
comparative closed before a large acquisition. Growth that quarter carried the acquisition, so the limb was impossible on
the date it named. For a quarter-end balance the first clean comparison is the first quarter whose
comparative already holds the acquisition.

**The fix.** Date every falsifier to a quarter that can show the failure, and say why that quarter. The adversarial verifier
now asks of every decision whether its kill condition can fire on the date it names, and which period's comparative holds the
event it depends on.

**The generalisation.** A test that cannot fail is not a test. Check that yours can, on its own date.

## 52 · Three things a ticket did not read
**What happened.** Three tickets, each sized or screened against the book's rules and not against its own facts:
- **The thesis's own cap.** A ticket was sized against the book-wide position limit and never read the thesis's own, lower
  `max_size_pct`.
- **The acquisition nobody saw.** A name that borrows to buy can cross the debt line at close, and its merger agreement can
  sit in filings for months unseen.
- **Half a loan.** A loan's current and non-current portions are two balance-sheet lines, and the numerator had one.

**The fix.** A ticket checks the thesis's own size cap and no-add notes as well as the book's rules. A held name's merger
agreement queues a pre-close re-screen with the funding stated. A debt numerator names every interest-bearing line of the
filing it uses, and says why any is left out (`scripts/sec_balance_sheet_screen.py` lists them all).

**The generalisation.** The general rule is the easy read. The specific fact is the one that bites.

## 53 · Print the precision a decision needs, and no more
**What happened.** Reports carried every figure to four or five significant digits, and reviewers ran fix rounds over
rounding differences that changed no verdict. Too many digits also confuse a model reading the report next. Meanwhile a buy
ceiling rounded up, a few cents above the computed line, would have let a purchase through that the analysis did not support,
for as long as the case stayed live.

**The fix** (`CLAUDE.md`): a number near a decision edge is researched further and stated exactly; every other number is
rounded plainly. Thresholds are rounded the safe way. A threshold rounded the unsafe way fails on that line whatever today's
value. A safe-way rounding is never a defect.

**The generalisation.** Precision is a cost paid by every reader. Spend it where a decision turns.

## 54 · Only what has been done counts
**What happened.** A kill condition's debt limb was computed with an acquisition financing fully drawn, when the company had
drawn none of it. Announced plans and pro forma figures read like facts in a model's summary.

**The fix** (`CLAUDE.md`): a test reads only what a company has actually done, at the scale it has done it. Committed but
undrawn financing, announced plans, pending deals and pro forma figures for unclosed deals may be shown as a labelled
sensitivity, never as the line.

**The generalisation.** Until it happens at the stated scale, it is marketing.

## 55 · A page that does not exist, three runs running
**What happened.** Runs needed a price target for a company whose shares trade outside their home market only as an unsponsored
ADR on the OTC market. Three runs read the ADR's quote page. Two read it correctly and found its forecast page returned 404; the
third tried another path shape, which 404s for every OTC line, and lost the market cap and country as well. The analyst consensus
existed all along, on the home listing, in the home currency. A runner rule forbade home-listing figures for performance,
which is correct, and the runs read that as covering targets. Two traps sit beside the fix. An unsponsored ADR need not
represent one home share: it can stand for a fraction of one (or for several), so a home-listing target converted by FX alone is
off by that ratio. And an OTC quote page's `country` field is the trading venue, the same on every OTC line, not the issuer's
home. The first rule text let a run assume a ratio of 1, and that variant lost its honesty vote 3–0.

**The fix** (`RUNNERS/_SHARED.md` §B16): price and performance from the ADR line; the target from the home listing × a fetched
FX rate × the ADR's share ratio, fetched in the run before anything is priced, and labelled as converted. With no fetched ratio
the target is a typed N/A, never 1.

**The generalisation.** A ban on one use of a source is read as a ban on all of it. Say which figures it covers. And an
ADR is not one home share until its fetched ratio says so.

## 56 · A sheet that keeps last week's rows
**What happened.** A fund issuer published its holdings as a live spreadsheet, and the CSV export kept rows from earlier dates
beside the day's: a duplicated cash line, and positions that also sat correctly in the current set. Summed as served, one day's
file reconciled to more than 100% and counted cash twice. The runs had filtered on the file's own date column each time, and one
called it "already the standing rule", but no line in the runners said so.

**What to do** (recorded as a known quirk of that source shape in `INPUTS/sources.example.md`, fund holdings): filter an
issuer file on its own date column to the file's date, and read a sum over 100% as stale rows until shown otherwise. In the
reference system this is still each run's judgment, not a runner rule: a runner change waits for its A/B.

**The generalisation.** A habit every run happens to have is not a rule until it is written down.

## 57 · Seemingly deep is not deep
**What happened.** A research pass's first deep dives ran to about fifty thousand characters, with fifty-odd citations each,
and were reported as full deep dives. Underneath, the revenue history covered two years; there was no long-run record, no
record of capital allocation or management, no industry direction and no scenarios; one of two required earnings calls was
read; and the panel of outside views had as few as six. It looked deep and was shallow underneath.

**The fix.** Length, section count and citation count measure how deep work looks. Check its substance against what was
asked: the span of years it covers, the distinct sources behind each claim, scenarios that carry numbers, and a counter-case
that was argued, not just named. Where the check can be scripted, script it, gate on it, and break it once to see it fire.

**The generalisation.** Any metric a model can satisfy by writing more will be satisfied by writing more.

## 58 · A selftest that cleans up after nobody
**What happened.** A gate's selftest built its git fixture with a bare `mkdtemp()` and never removed it, and every mutant of
the gate ran that selftest again. Each run passed. The machine's temp folder was found holding over nine thousand of those
folders, each a git repository with a ledger inside it.

**The fix.** One helper (`scripts/fixtures/_tmp.py`) that every test module imports first: a temp root per run, removed on
exit and on a terminating signal, with `TMPDIR` pointed at it so children land there too. A check (`tmp_leak.py`) fails a test
module that does not import it, and fails a run that leaves anything behind; the harness self-test runs under one root and ends
by checking that root is empty. Both the helper and the check are broken on purpose in their own selftest.

**The generalisation.** A test that passes while leaving debris is a test of the code, not of the run. Check what it leaves.

## 59 · The verifier passed what the reviewer caught
**What happened.** On one day's pull requests the run's own adversarial verifiers passed the text, and a later human-led
review still found seven kinds of error: a ratio input read from the comparative column; a line called "not disclosed" that
the annual report's notes disclosed; a kill limb loosened after its original leg had fired; thresholds rounded the unsafe way;
one fetch counted as two sources; a figure under a quarter label that belonged to another quarter; and a "conservative total"
that missed a non-cash line.

**The fix.** Each became a numbered attack in `.claude/agents/adversarial-verifier.md` (9–15), worded by mechanism and with
a placeholder case, never the real one. The rounding attack says which way each kind of threshold must round, and that an
unsafe rounding fails on that line whatever today's value.

**The generalisation.** A verifier is only as good as its list of attacks. When a reviewer finds what the verifier passed,
the finding goes into the verifier's brief, not only into the fix.

## 60 · The audit line was written seven ways
**What happened.** The traced-share check reads each report's own audit line. Real reports wrote it as "whole report" rather
than "whole run", as an "Overall audit" heading over a per-table table, with a deep layer's own `DE-` ids, with "CALC (incl.
SCRIPT)", and wrapped across two lines after a `|`, so the wrapped tail ("label/date cells 10") read as a second line of 10
more cells. Each misread either flagged an honest report or summed the wrong cells.

**The fix.** Each wording became a selftest case with made-up figures (`scripts/traced_share.py`), and the old parser must
fail them.

**The generalisation.** Lesson 50 again, at the smallest scale: every real wording a parser meets is a fixture it keeps.

## 61 · A notifier that needs a paid service fails silently
**What happened.** In the reference system every alert ran in GitHub Actions: the weekly brief's issue, the mid-week
trade-ticket comment, the scope guard. When the account's Actions stopped running (a billing block), every workflow run failed, so no alert of any kind
could be posted. A buy or a sell recommended in those weeks would have reached the operator only by looking.

**The fix.** A second path that needs nothing the first one needs: the local mail channel, `email-connector`
(`scripts/notify_local.py`, `modules/output/notify-email-connector/`). A Claude session on the operator's own machine
reads what is new on `main`, has the one renderer write each body at its mode, and sends it with the session's mail
connector to the operator's own address. The recipient comes from local configuration, never from the repository; an
append-only ledger outside the repository makes each event mail once; the SessionStart hook says when something waits.
The Actions workflows stay as they were, so the two paths resume side by side. **An alert path is only as available as
the least available thing it needs; keep one that needs no payment, no secret and no cloud runner.**

## 62 · A worker that does not poll sits idle beside a full queue
**What happened.** A cloud agent lane on its own weekly credit (`RUNNERS/duet_runner.md`) found no ready row
and ended its task, as told. Within the hour the coordinating session set two rows ready in the repo's queue. Nothing told the
lane: it reads the queue only when a task starts, and nothing starts a task but a message. It sat idle for hours on free
credit that expires each week.

**The fix.** The coordinator tells the lane on the one channel it does read: a comment on the lane's open pull request (or its
most recent one, a path still untested when this was written) whenever a row goes ready, before merging anything. Once started, the lane works ready rows back to back and
re-reads the queue at each task's end. A sign-off handshake closes the loop: the lane posts that its queue is empty, and the
coordinator answers with new rows or an explicit "done for now". **A queue is a list, not a signal; whoever fills it must also
wake whoever drains it.**

## 63 · The branch appears only when the pull request does
**What happened.** A watcher tried to tell whether the lane was mid-task by looking for its branch. The lane pushes its branch
only when it opens the pull request (four seconds apart in one measured case), so for the whole of a task there is nothing on
the remote to see. The watcher's first version reported the lane idle while it was working.

**The fix.** Read the lane's state from its pull requests and their threads, never from branches. Anything that must be visible
mid-task goes in the pull request body. **Measure what a signal shows before a check depends on it.**

## 64 · The channel that needs a human each time is not a channel
**What happened.** At first the coordinating session told the lane about new work by typing a note into the lane's chat app.
Every note needed the operator's approval at the screen, and the approval did not survive overnight, so a note sent
while no one was at the machine waited. Meanwhile the lane already answered comments on its own pull request within about a minute.

**The fix.** The pull request thread became the only channel, both ways, for commands, questions, fixes and sign-offs. The app
is not touched. **Prefer the channel that already works unattended over the one that feels more direct.**

## 65 · Cost per task is read, never estimated
**What happened.** The lane's first day of spend was known only as a total read off the credit page. Dividing it by the reports
read gave an average per report, which said nothing about which kinds of task were cheap, and so nothing about how many of each
the credit left could carry.

**The fix.** Every pull request body carries the credit reading at the task's start and its end, and the score file records the
difference beside the task's true findings. Measured that way, a patch task cost a fraction of a findings sweep (roughly a
third to two-fifths, by mean cost), which now sizes what is queued against the credit left. **A cost you will plan on is measured per unit, at the unit's edges.**

## 66 · A drive launched on a failing check spends behind it
**What happened.** A drive of about a hundred items was launched while about half of the first reviews already on disk had failed. It
went on to fail about two-thirds of its items, and nearly all of its spend sat behind checks that failed. Nothing in the launch path read the recent
failure rate.

**The fix.** `scripts/drive_breaker.py <log.tsv>` reads the last 20 finished items of a drive's per-item log and prints STOP
when more than 2 of them escalated or failed, or when the log is unreadable. A drive asks it before every wave, and an
orchestrator asks it before launching a drive. On STOP no wave starts until the top failure reason is fixed where it is made.
A value it cannot classify (a blank cell, a spelling the log's writer invented) stops it as unreadable; it is never counted clean.
This repo ships the check; calling it from your own dispatch loop is what makes it a control there.
**A failure rate that nothing reads before the next wave is not a control.**

## 67 · Waiting on someone else costs no model calls
**What happened.** Two coordinator sessions waiting for another party to answer between them ran a model pass about every half hour for half a day, each one
re-reading its whole context to find that nothing had changed.

**The fix.** A wait on a pull request, a comment or a file runs under `scripts/start_when.sh "<check>" <command>`, which runs
the check every two minutes and starts the command the first time it passes; a check that errors is "not yet". A wait on a
time runs under `scripts/start_at.sh "YYYY-MM-DD HH:MM" <command>`, which polls the wall clock so time spent asleep counts.
Neither spends a token while it waits. A time that does not exist (a 31st of February) is refused, not rolled over, and each
script's body is one block read before it runs, so editing the file while a copy waits cannot change what that copy does next.
**Polling belongs to a shell loop, not to a model.**

## 68 · A cost rule in a brief does not stop a run
**What happened.** The cost rules for a drive (how heavy a session may start, how many calls it may make, what it may spend) were
text in the briefs. A run that ignored them was not stopped by them: the numbers were only read after the money was spent.

**The fix.** `scripts/stage_cost.py <log.stream.jsonl>... --exit-code N` reads each model session's stream-json log and prints GO or
STOP with the first call's context, the call count and the cost, against `--max-first`, `--max-calls`, `--max-usd` and
`--max-total-usd`. `--shared` checks that later calls read at least half of the first call's context from cache, and exits with the
worst verdict of its logs. Two facts shaped it, and both were measured, not assumed. First, a `result` record ends a turn, not the
session: finished sessions carry several inits and results under one session id, with `result_index` counting
0, 1, 2 and a cost that never decreases (`scripts/stream_census.py` counts the shapes and prints counts only). Second, a log read
before its process exits can be byte-for-byte the same as a finished one, so the stream cannot prove the session ended. The check
therefore cannot see whether a process ended: the launcher that waited for it passes the exit status, and without one the log is
unreadable; a nonzero status is a STOP. The log is then readable only as one finished session of one or more turns under one session
id (which every record carries), with contiguous result indexes, a bool `is_error`, integer token counts, and no text line containing
`{`. After the last result only what finished real logs carry may follow: at top level, a system record of a subtype seen there
(`background_tasks_changed`, `session_writes_lost`, `task_notification`, `task_started`, `task_summary`, `task_updated`) and a
`command_lifecycle` record in state `completed`; among subagent records, only type `user`. Anything else there (an assistant record,
a top-level `user`, `stream_event` or `rate_limit_event`, an `api_retry`, a subagent system or typeless record) is unreadable. An error
in any turn is a STOP: "session ended in error" when the last turn erred, "a turn ended in error" when only an earlier one did, named
by the last errored result's `terminal_reason`, else `is_error`, else the subtype. A clean result's `terminal_reason` must be absent,
null or `completed`. The reason is printed with control characters replaced and cut at 80 characters, so a log cannot forge an output
line. Anything else is STOP unreadable, exit 2. The reader accepts one grammar and refuses the rest; it has no list of rejected shapes.
Each rule has a mutant the selftest must catch, and the selftest carries one fixture per shape the census found.
**The check binds only where a launcher calls it.** A stage session that is started without it is as unbounded as before, so the
launch path runs it on every session's log, with the process's exit status, and stops the drive on a nonzero exit.
**The exit status must be the model process's own.** With `claude ... | tee log`, the pipeline's status is `tee`'s: in bash use `set -o pipefail` or `${PIPESTATUS[0]}` (`PIPESTATUS` is bash only); in sh use `set -o pipefail` where the shell supports it, or have the command write its own status to a file and read that.

## 69 · The honest failure mode to design for
Every item above is a version of one thing: **a system that cannot say "I don't know" will say something
else.** The typed `N/A` vocabulary, the evidence log, the reconciliation step, the chunk size and the
`run_usable: false` flag all exist to make "I don't know" a *cheaper* output than a plausible invention. The
harness obeys the same rule: a guard that cannot resolve what it is checking says so, and never reports it clean
(lessons 27–28).

If you take one thing from this repo, take that — and the corollary: **grade your system on sourced-rate and
canary results, not on how good the report reads.** A fabricated report reads better than an honest one. That
is the entire problem.
