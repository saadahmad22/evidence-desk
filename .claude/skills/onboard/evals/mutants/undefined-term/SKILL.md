---
name: onboard
description: Set up a fresh fork of evidence-desk end to end — verify the environment and self-test every hook, un-ignore the operator's files in a private fork, scaffold a neutralised ledger, then interview the operator (identity, accounts, the screen with its numerator lines and interim rules, constraints and placement policy, data sources and fund files, the discovery mandate with cadence and benchmarks, philosophy, cadence, review habit, tooling, leak patterns adjudicated to CLEAN), writing each answer to its file as given; then the operator's first push once the sweep is CLEAN, a non-compounding smoke run, create the routines, write the first-week checklist, and print a coverage checklist proving every seam is filled. `/onboard quick` asks ten questions and sets up the screen-only desk; `/onboard --profile standard` upgrades one, keeping every answer. Use on first setup, when the session-start hook says NOT SET UP, when a run halts on a missing INPUTS file, or whenever the operator says "set this up for me".
---

# Onboard — make this repo the operator's

**The goal is full coverage, not a quick start.** Every seam in `INPUTS/CLAUDE.md`, every section of
`OPERATOR.md`, the scheduler config, the ledger scaffold and the leak guard must be filled from *their*
answers, or explicitly marked "not applicable — because <reason>". An unfilled seam is a run that halts, or
worse, a run that proceeds against the fictional example.

**Manner.** Ask one group at a time, in order. Explain in one line *why* each question matters — the operator
should be able to say "not applicable" knowingly. **Write each answer to its file immediately**, before the
next group. Never invent an answer; if they do not know, write `TBD — <what would settle it>` and put it on
the coverage list. **When the operator does not understand a word in a question, read them its sentence in
[`GLOSSARY.md`](../../../GLOSSARY.md); never explain it differently here.** Do not ask what you can read from the repo or the shell. **Never edit a `SKILL.md`** to
record an answer — every answer has a data file. **Never infer a date.** A date the operator did not state is
`<date not stated>`, never borrowed from a neighbouring fact — an arrival date is not a fill date, a harvest
date is not a trade date. **A figure the operator states is written exactly once as theirs** (`operator-stated
<date>`) and never promoted to a run-derived field.

This eval'd as fact-reproducible and *not* operationally reproducible on its first run: every answer landed,
and no routine could run. The fixes are Groups 0, 0b, A q.1b, J q.32 and the Finish's push. Do not skip them.

**The operator does not understand a question.** Explain it once in plain words: the term's sentence in `GLOSSARY.md`, or
an everyday example. Then ask again. Still unclear → write `TBD — <the question, in plain words>` and put it on the
coverage list. Never take a default the operator did not hear and accept.

**The numbered questions are notes to you, not words to read out.** Ask in everyday words, one thing at a time, and leave out every part
that cannot apply to this operator (one account, no fund, no rulebook). The *Ask it as* lines are ready to read out. A read-back is a question too: the file's own words (harvest, sleeve, Satellite, Optionality, factor caps, hidden catalyst, TBD) stay in the file, and it holds one question, never (1), (2), (3); say "the next time you copy your list of holdings", "a small bet on one company", "left open".

**The operator guesses.** Read the guess back as a yes-or-no question ("You think your runs can open any website: shall I write
that down?"). Yes → write it as `operator-stated <date>`. A yes to a default or a proposal
you read out in plain words is an answer too, not a guess. Anything else → `TBD — <what would settle it>`. A guess is never
written as a fact, and "I don't know" is a complete answer: write the `TBD` and go on.

**The operator stops halfway.** Write each answer of a half-done group as given and each unasked question of it as `<pending q.N>`,
commit every group reached so far (`onboard: <group>`; no account on the host yet, q.1 → nothing is committed, the files stay in
this folder), write the first unanswered question as
the first `OPERATOR.md` § Open item (`<date> — onboarding paused at q.<N>; resume with /onboard`), and end NOT
OPERATIONAL. `<pending` marks may stay while it is paused; the leak sweep and the COVERAGE block wait for the Finish. Tell the
operator in three lines and in plain words what is done, what is next, and that everything is saved in this folder on this computer and
nowhere else. A self-test still running or with a ✗ is one more line: *"The project's own test is still running"* or *"<n> of its own
checks failed; your answers are saved all the same."* Stopped before q.31 (always the case while the self-test runs), one more
line: *"Nothing can be sent to GitHub yet: the list of private words that guards it is written near the end."* A re-run of `/onboard` reads § Open first and starts at the first unanswered group; an answer already in a
file is shown back and kept, never asked again.

---

## Modes
**`/onboard quick`** (the operator asks for the quick setup, or a few holdings checked and nothing more) → follow
[`QUICK.md`](QUICK.md) and none of the groups below. **`/onboard --profile standard`** on a desk whose `modules.lock.json`
profile is `quick@…` → `QUICK.md` § Upgrade. **`/onboard change <topic>`** (one answer of a desk that is set up: the screen, holdings, sources, schedule, ...) → [`CHANGE.md`](CHANGE.md) and none of the groups below. Otherwise this file, from Group 0.

**They did not say which** ("set this up for me") → first run `python3 scripts/quickstart.py --fork . --keep`: it lists kept answers → a short setup was
begun and stopped; say so and go on in `QUICK.md`, asking nothing here. `nothing yet`, and all they named is an activity that each of the three ready-made screens leaves out (alcohol, gambling, pork, adult entertainment, banks, insurers) → ask only this: *"Each of the three ready-made screens already leaves out a company whose main business is that (up to about 5% of its sales can pass), and it also limits the company's debt and the interest it earns. Do you want one of those, about ten questions, or only your own rules, about 45?"* Ready-made → `QUICK.md`; their own → this file, from Group 0. `nothing yet`, and they spoke of any other rule of their own ("my own rules", another activity such as tobacco or weapons, an amount such as "debt under a third") → do not ask: say *"Your own rules need the full setup, about 45 questions. The short one checks only with a ready-made screen."* and go on in this file, from Group 0. `nothing yet` otherwise → ask it before everything else, and before any file is written or any command of Group 0 is run,
since the short setup does not start on a desk the full one has begun: *"Do you only want to check whether a few companies you own pass a screen,
one of three ready-made ones, each time you start it yourself? Then the short setup will do: about ten questions. Or do you want more, such as rules of your own,
written reasons before you buy, or runs that start by themselves? That is the full setup, about 45 questions. You can move from short to full later and lose no answer."* Short →
`QUICK.md`. Full, no preference, or they do not know → this file, from Group 0.

---

## Group 0 — Environment (before asking a single question) → `OPERATOR.md` § Environment
**Say this first:** *"By this project's licence you may use it with Claude only while the setting that lets Anthropic train on your chats is off.
It is in your Claude account's privacy settings, and the README says why."* You cannot see that setting: do not ask for proof.
Copy `OPERATOR.example.md` to `OPERATOR.md` (§ Environment may carry lines the example lacks — `TODAY`, the
check-ignore observation — each observation is a line). Run `scripts/harness-selftest.sh` and show the result. It checks
`bash`, `git`, an authenticated `gh`, the commit email, that `settings.json` parses and every hook is
executable, then **exercises every hook against its block and allow cases.** Say that it can take from five minutes to
more than an hour on a busy computer; run it in the background, go on with TODAY and Group A, and read its result before the first commit; groups that finish before it ends wait, and are then committed one by
one, each as its own `onboard: <group>`. **Until it has ended, write neither
`LEDGER/last_run.md` (Group 0b) nor `.leak-patterns` (q.31)**: it replaces both while it runs and puts its own copies back at the end, so what you
wrote there would be lost; those two wait. They leave before it ends → its result is one line in
`OPERATOR.md` § Open, read when `/onboard` is run again. On a machine with no GitHub login, run it as `bash scripts/harness-selftest.sh --no-gh-login`: the checks
that need `gh` are then skipped and counted. A ✗ on a hook (a file in `.claude/hooks/` or `scripts/git-hooks/`), on `git` or on the
commit email is fixed *before anything is committed* — an
onboarding on a machine where the hooks do not fire has protected nothing. Any other ✗ is shown, written to `OPERATOR.md` § Open
with its line, and setup goes on: do not make the operator repair a test. Then confirm, and write each to
§ Environment:
- **Fix TODAY once.** Ask: *"Which big city do you live in or near? I use it only to get today's date and the run times right."*
  Find the timezone's IANA name from the city yourself and read back the city, the timezone and today's date for a yes; never ask
  for the IANA name. They will not name a city, or do not know → read the timezone from this computer (`readlink /etc/localtime`, or
  `date +%Z`) and read back only that and the date. `TODAY` is the operator's local calendar date (their timezone — **ask it now, always**,
  and write it to § Environment; q.27 reuses it as `operator_timezone` — east of UTC the local date can lead UTC,
  so asking only once UTC has rolled caught half the cases and asked again after TODAY was used), used for
  `run_id: ONBOARD-<today>`, every `since` date and every `(onboard)` stamp. Say the value you resolved.
- **by looking:** the scheduler platform is reachable — a *list* call is read-only and always allowed. Note any
  routine with no cron: those are self-spawned reminders and must be disabled. A *list* call is read-only and
  allowed **unless the session's own harness forbids it** — the harness wins; then write `platform
  reachability: NOT OBSERVED — <why>` and put it on the coverage list; do not treat that as an answer. Whether a browser-driving tool is present in this session's
  tool list (for `browser_queue.md`) — **judged from the tool list, not exercised; say which tool, and say "not
  exercised."** That line records *this host's* tools as observed; the operator's own setup is q.29's answer,
  written separately in § Tooling. A harness's browser pane is not the operator's browser, and merging the two
  wrote a tool the operator does not have.
- **by looking:** `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md
  DIGEST/2000-01-01.md` — any output means the routines' clone will not contain the files they read. Group A
  q.1b fixes it.
- **not asked here:** whether the routines' sandbox has an egress
  allowlist, and at what level. It cannot be observed from here, and q.17 asks it once; until then the line reads
  `egress: TBD — q.17`. Group E q.17 writes the domains; **the smoke run's sourced-rate is the
  observation** that confirms it — tick the egress line from that run, not from the answer.

## Group 0b — Scaffold the ledger, neutralised (before any interview answer from Groups A–J is written; Group 0's observations are already in `OPERATOR.md`)
Copy every `LEDGER/*.template.md` to its `.md` name, then **strip the fictional example rows.** The templates
use `EX-FND1`, `EX-AAA`, `EX-MMM` and a `W-2026-01-15` patch — placeholders, but a first run would still act
on them: X self-queues `BORDERLINE` verdicts, W grades week-old signals, Q sizes on unexecuted `trades.md`
lines, D excludes the watchlist. Keep every heading and table header; empty every table. Fields that depend on a
later group are scaffolded as `<pending q.N>` and replaced when that group writes; the Finish greps `<pending`
across `LEDGER/` and `INPUTS/` and must find none. Specifically:
- `signals.md`: `live: []`, `retired: []`, `running_hit_rate: "0/0"`.
- `modules.lock.json` (at the repo root) starts empty: `{"lock": "modules.lock/1", "profile": null, "modules": [],
  "overrides": []}`. Each later entry is `{"id", "version" (exact), "digest" (sha256 of that manifest.json's bytes),
  "granted": {<capability>: "stated:run"}}` (DESIGN.md §2.2); Group C adds the sets, Group I the modules. It is committed
  like every other file here.
- `last_run.md`: the full bootstrap patch, every key — `run_id: ONBOARD-<today>` · `run_date: <today>` ·
  `prior_run_id: null` · `cadence: ON_SCHEDULE` · `run_usable: true` · `sourced_rate: "n/a — bootstrap, no
  fetches"` · `holdings_as_of: <pending q.6>` · `holdings_stale_age: false` (q.6 writes `true` when `AS_OF` is over 45 days before TODAY, and when it is `<date not stated>`: an age nobody can read is not fresh) · `holdings_stale_content: false` ·
  `price_convention: "n/a — bootstrap"` · `pending_prs: []` · `prices: {}` · `screen:` (the same statuses as
  `screen_ledger.md`, one entry per row — `PASS-CERTIFIED` for q.10 funds, the q.13b statuses with
  `note: operator-stated <date>`, `UNRATED` for the rest; W2 carries its Screen column from this field) ·
  `thesis_changes: []`
  · `triggers_fired: []` · `blocked_names: []` · `open_questions: []` · `next_run_due:` the first W cron after
  `TODAY`, computed from `routines.example.json` until q.27 confirms the crons.
  Check it (the hook reads its input from stdin, never a path): `printf '{"tool_name":"Write","tool_input":{"file_path":"%s"}}'
  "$PWD/LEDGER/last_run.md" | bash .claude/hooks/validate-patch.sh` must exit 0.
- `run_log.md`: header only — the first row is the smoke run's, not yours.
- `allocation_rules.md`: `source_run: NOT YET SET — first Q`, `as_of: NOT YET SET — first Q`, `targets: NOT
  YET SET`, `sleeve_verdicts: {}`, `limits: NOT YET SET by Q — until the first Q, the operator's caps in
  INPUTS/portfolio.md § Constraints › Standing policy are the operative limits; M7 proposes against those`,
  `rules_for_next_quarter: []  # see the same section`; only `separate_accounts` is filled (q.5).
- `screen_ledger.md`: `Standard:` / `Sets:` / `Policy:` from q.8/q.11 (the template's line, no `Cross-check:`); one `PASS-CERTIFIED` row per q.10 fund
  (Wt % = the fund's rows summed across accounts; `Screened` = `<today> (onboard)`; `Standard` = `—`; the
  certifier in Basis); **one `UNRATED` row per direct holding** — scaffolded as `<pending q.6>` and filled
  from the holdings paste (`Basis: not yet screened — W4 bootstrap`) so the bootstrap queue is auditable; the operator-stated rows from q.13b; empty
  triggers table; § Undefined terms copied verbatim from `standard.md` (q.13).
- `adjustment.md`: `STANDARD RULE:` from q.12, `PERIOD:` the current calendar year, `STATUS: NOT YET
  COMPUTABLE — no run yet`; empty table. **q.12 "none"** → `STANDARD RULE: none` (only overlays chosen: `STANDARD RULE: none — no screening set (overlays only)`, whole) · `STATUS: NOT APPLICABLE — no
  adjustment rule (q.12 <date>)`; omit q.12(c)'s three lists and the `VERIFY` line — a VERIFY list with no rule sends
  the first W to check payers for nothing. **q.12 "decide later"** → `STANDARD RULE: TBD — the operator names the rule`, on
  the TBD list · `STATUS: NOT YET COMPUTABLE — no rule yet`; q.12(c)'s lists and the `VERIFY` line are left out, as for "none".
- `scorecard.md`: empty table, `0/0`, the demotion rule from q.23 with the benchmark named. **q.23 "no"** → the
  § Decision rule body is `not applicable — no signal belief (q.23 <date>)`.
- `themes.md`: empty table; one line stating the thesis being backtested (q.23); **q.23 "no"** → `Thesis being
  backtested: none`. An empty slot reads as a pending answer, not a stated "no".
- `failures.md`: keep its rules and its three flags, write `none yet (adopted <today>)` in each flag's Cases cell (the shipped cases
  are invented), empty the post-mortem log, `ADOPTED: <today>`, and `<TICKER>` for the invented name in the sample ticket line.
- `x_queue.md`, `browser_queue.md`, `watchlist.md`, `trades.md`: empty tables — **no `QUEUED` row, no action
  line.** `theses.md`: keep the header and the five bullet labels as **one italic paragraph with no ticker
  heading**; delete the `## EX-AAA` entry — here the per-position headings *are* the example rows.
Then `grep -lE '\bEX-' $(ls LEDGER/*.md INPUTS/*.md | grep -vE '\.template\.md$|\.example\.md$|CLAUDE\.md$')`
must print nothing (templates, examples and `CLAUDE.md` carry `EX-` by design). (The session-start hook
prints NOT SET UP until Groups B and C write `portfolio.md` and `standard.md`; it is checked at the Finish, not
here.) Groups 0 and 0b
finish before the fork's privacy is known: **commit them together, with q.1b's `.gitignore` deletion, as
`onboard: group 0` immediately after q.1b deletes the ignore block** — a group-0 tree that still ignores the
files it adds commits none of them — then every later group as its own commit. `git add` by explicit path, never
`-A` — a sweep-add drags the next group's half-written files into the wrong commit. **Pushing them is the
operator's push, operator present, and it waits for the Finish's Push step:** leak-guard fails closed until Group
J's sweep is CLEAN, and the first push of the fork carries Lane 2 files (`screen_ledger.md`, `trades.md`,
`theses.md`, `watchlist.md`, `adjustment.md`, `INPUTS/portfolio.md`), which `lane2-guard.sh` and the git pre-push
hook both refuse on `main`. **In this session:** `LANE2_OK=1 git push origin main # lane2-ok`, both halves (the
comment for the Claude hook, the variable for git's). **From the operator's own terminal:** `LANE2_OK=1 git push
origin main`, no comment — interactive zsh without `interactivecomments` passes `#` and `lane2-ok` to git as two
refspecs and the push fails. A routine never sets it.

## Group A — Identity and the repo → `git config`, `RUNNERS/routines.json`
**First:** copy `routines.example.json` to `RUNNERS/routines.json` (q.2 and q.2b write into it; Group H fills
the rest). It is committed with `onboard: group A`, not with the group-0 commit that precedes it — that commit
is the scaffold, `OPERATOR.md` and the `.gitignore` deletion only.
1. **What name should appear on commits?** Say with it: *"It does not have to be your real name; a made-up one is fine, and it can
   become public."* → `user.name`, and `user.email` to the host's **no-reply form**
   (`<handle>@users.noreply.github.com`), never a personal address. No account on the host yet → they make one
   first (github.com, Sign up; it is free, and the private repo needs it anyway); until then the email is `TBD — the host handle` and nothing is committed. They do not know whether they have one → they
   try to sign in at github.com, or use its *Forgot password?* with each email they use; none gets them in → no account yet. They have an account and do not know the handle → it is the
   last part of their profile page's address, `github.com/<handle>`. An address this copy already carries (`git config user.email`)
   counts only when they say that handle is theirs. Never make up a handle: it may be somebody else's. No name given → propose `desk owner` and take a yes. *Why:* a commit author email is permanent
   and public the day the repo is. Read whether the fork is private yourself (`gh repo view "$(git remote get-url origin)" --json isPrivate`);
   ask only when there is no remote. They do not know → write `private: TBD — read isPrivate once the repo exists`
   and treat it as **no remote yet** (q.1b): nothing is pushed until it reads `true`. **An origin `gh` cannot resolve (a local path) counts as no remote:** ask,
   and q.2 writes `source` as the bare URL the operator names (`push not yet verified` goes on the TBD list and
   § Open only) — a path fits neither case, and guessing either way writes a privacy fact nobody observed.
   *Plain words:* commit, fork — see [`GLOSSARY.md`](../../../GLOSSARY.md).
1b. **The routines run from a fresh clone, so everything they read must be committed — which means this fork
   must be private.** The template's `.gitignore` hides `INPUTS/portfolio.md`, `INPUTS/standard.md`,
   `LEDGER/*.md`, `TESTS/RUN_*.md`, `.leak-patterns`, `OPERATOR.md` and `DIGEST/20*.md` (the weekly briefs —
   B's `git add` fails on an ignored path) so the *shared template* never carries
   anyone's data. In the operator's fork those lines must go. *Why:* `_SHARED.md` halts on a missing
   `standard.md`, `routine_X` reads `x_queue.md` at step 0, and `leak-guard.sh` fails closed without
   `.leak-patterns` — a clone that still ignores them runs nothing and pushes nothing.
   - **private** → delete the block between `# --- template-only ignores ---` and `# --- end ---` in
     `.gitignore` now; `git add` **and `git commit -m "onboard: <group>"`** each group's files as that group
     finishes — the routines clone *commits*, not the index, and a staged-only file is exactly as absent to
     them as an ignored one. Say so. **No remote yet (q.1)** → delete the block and, once q.1 has set the commit email, commit just the same (a commit stays on this
     computer until a push; no account yet → q.1's rule, nothing is committed), and tell a beginner how to make the private repo: *"On github.com press + and New repository, give it a
     name, choose Private, tick nothing else, press Create, and copy the address the page shows."* Once the operator has created the **empty**
     private repo at q.2's URL, point this clone at it (`git remote set-url origin <URL>`; `git remote add
     origin <URL>` when there is no origin at all) and re-read `isPrivate`; until then the Finish writes that
     route as § Open's first line — without it a no-remote fork has no route to its first push.
   - **public** → **stop.** GitHub cannot make a fork of a public repo private, and offering that sends the
     operator to a setting that does not exist. The operator creates an **empty** private repo; point this clone
     at it (`git remote set-url origin <its URL>`), re-read `isPrivate`, and continue here — nothing is pushed
     before the Finish, whose push then carries `.github/workflows/` (over HTTPS the token needs the `workflow`
     scope: `gh auth refresh -s workflow`; over SSH nothing). Or `SETUP.md` §1's *Use this template → Private*,
     and `/onboard` restarts in that clone. Never write positions into a repo that will be pushed public.
   Verify at the Finish: `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md
   DIGEST/2000-01-01.md` must print nothing.
   *Plain words:* fork, fresh clone, routines — see [`GLOSSARY.md`](../../../GLOSSARY.md).
2. **Repo URL the routines will clone** → `routines.json` `source`. Read it yourself first (`git remote get-url origin`) and only
   ask for a yes. Asked, it is: *"What is the web address of your private copy? Open it on the host's website and copy the
   address from the browser, like `https://github.com/you/my-desk`."* They have none yet → no remote yet, below. Always the clone URL, never a local path — a
   routine cannot clone a path on your machine; a key, a harness or an operator that offers a local path "for
   the eval" is refused in one sentence and the clone URL (or the TBD) written instead. No remote yet → if the
   operator names the URL the private fork will live at, write it and put `source: push not yet verified —
   <URL>` on the TBD list; `TBD — push the private fork and paste its URL` only when no URL is named. **`source`
   holds the bare URL** — the note lives on the TBD list and in § Open only; inside the value it breaks
   `/routines`' clone.
   *Plain words:* routines — see [`GLOSSARY.md`](../../../GLOSSARY.md).
2a. **What is this desk for, and what must stay private?** Two questions, one after the other: *"What do you want from it: only
   to look things up, to check whether companies pass your rules, written reasons before you buy, or help deciding what to do?
   You can pick several."* (research only, screening, investment cases, decision support), then *"Your holdings stay private
   in any case. Is there anything else nobody should see?"* → `OPERATOR.md` § Goals, `GOALS:` and `PRIVATE:` lines, in the operator's words. *Why:* the
   goal decides which later groups matter (a research-only desk has no tickets), and the privacy answer seeds Group J. **Only looking things
   up, or only checking companies they name** → say *"Then I will not ask how the desk should look for new ideas"*, and write q.18 to q.21, q.23
   and q.24 as `not applicable — goal: <their words> (q.2a)`; a later goal opens them again.
2b. **A short desk name** → `desk_name`, which replaces `<Your Desk>` in every routine name. If the operator
   gives none, propose the repo basename in title case (`my-desk` → `My Desk`) and take a yes — a label,
   not a position, so a confirmed derivation is not an invention. **`<Your Desk>` may not survive the Finish:
   the routines line is ✗ while it does.** Hygiene: `id` fields stay exactly `<set by /routines on creation>`;
   **`/routines` writes the created ids back and commits** — `/onboard` never fills them. Add no keys
   `routines.example.json` does not have — notes go in `OPERATOR.md` § Open.
   *Plain words:* routines — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group B — Positions → `INPUTS/portfolio.md` (from `portfolio.example.md`)
3. **Which brokers hold your sleeve, and what is its denominator?** Ask it as: *"Which banks or apps hold your investments, and about
   how many different things do you own in each?"* → the `ACCOUNTS:` line. *Why:* the
   reconciliation needs a row count to check against.
4. **How will you harvest holdings — an aggregator, a CSV export, an account page by hand — and how often?**
   Ask it as: *"Where can you copy your list of holdings from: a site that shows all your accounts together, a file your bank or app lets
   you download, or its page on the screen? How often will you do that?"*
   → a comment block under `AS_OF` (`HARVEST SOURCE:` / `CADENCE:` / `KNOWN PITFALLS:`). `/harvest-portfolio`
   reads it there. If rows come from more than one source, say which rows came from where — the next harvest
   reconciles each against its own source. *Why:* runs have no brokerage access by design.
   *Plain words:* harvest, aggregator — see [`GLOSSARY.md`](../../../GLOSSARY.md).
5. **Any account with a different horizon or a different default?** Ask it as: *"Is any account for much later, such as retirement? Does
   any of them pay you interest on spare cash by itself?"* (e.g. a retirement or health account with a
   different horizon, or one whose idle cash defaults into an interest-bearing sweep) → `allocation_rules.md` § separate_accounts — the one section of that file
   `/onboard` may write. *Why:* a deployment item and, under some screens, a compliance item.
6. **Do you hold funds? Which?** (*"A fund is one thing you buy that holds many companies."*) → `Sleeve` is a fixed vocabulary — `Core` / `Satellite` / `Optionality` /
   `Cash`, the sleeves Q allocates — so funds, including sukuk or bond funds, go in as `Core` with the
   instrument type in `Name`; and on to Group C q.10. Ask which holdings, if any, are `Optionality` (small
   asymmetric bets) — default none, said so. Direct operating companies not named as `Optionality` default to
   `Satellite`, said so — a sleeve left blank is one the first Q sizes by guesswork.
6b. **Names you have already researched, are watching, or have rejected — including funds you considered and
   passed on — with the reason and what would revisit each.** Ask it as: *"Is there anything you are watching, or looked at and decided
   against? Why, and what would change your mind?"* → `LEDGER/watchlist.md`: watched names in the
   main table with `Added: <date> (onboard, operator-stated)` and the operator's trigger; rejected names and
   funds under § Rejected with the reason; look-through exclusions under § Already owned through funds. *Why:* D0 builds its exclusion set from `portfolio.md` +
   `watchlist.md`; an empty watchlist re-proposes every name the operator already researched, and the rejected
   fund list is what stops the first Q re-deriving it. **If the operator names nothing, the table stays empty**
   with the line `No watched names at onboarding — D0's exclusion set is portfolio.md + § Already owned through
   funds until D writes here`; never seed it from the leak list, which is a superset. A watched name with no
   trigger is written `Trigger: TBD — operator names a number or a date`, on the TBD list, not omitted. A
   trigger is a number, a date, **or a named event** (`the next deposit`, `the <date> capital-markets day`) —
   an event is a trigger, not a TBD. The `Screen` cell of a watched name is `— (not re-derived at
   onboarding)`. § Rejected `Revisit if`: derived from the reason only when the reason is a purchasability or
   listing fact; a judgment reason gets `Revisit if: TBD — operator names the condition`.
   **Only the *watched* names from the main table go on the Group J list.** Rejected names and § Already
   owned through funds names do not: a public fund the operator passed on, or a constituent held only through
   an index fund, is not a position and identifies nobody — and the shipped `REFERENCE/` files name many
   public funds and large constituents, so listing them is likely to hit and block every push.
Then, still q.6 (unanswered at a pause → `<pending q.6>`): *"Paste your list of holdings now, with the date you copied it, or say
later, and the table waits for it."* Fill the table from the paste. **Exact forms:** `AS_OF` =
the harvest date the operator gives, never today. **Told from memory, with no harvest:** `AS_OF: <date not stated>`, each rough
count as `~40 (operator-stated <date>)`, an unnamed broker as `broker not named`, all on the TBD list: the next harvest settles them. Directly under `AS_OF`, inside the header block, three `#`
lines: `# HARVEST SOURCE:` / `# CADENCE:` / `# KNOWN PITFALLS:` (q.4). `Name` = `— (<instrument type>)` when
the paste has no name (`— (income fund)`), and a ticker nobody can name is `TBD — next harvest`; a holding that
may be a share or a fund is `— (share or fund: not known)`, its sleeve `TBD — next harvest`; a run replaces the dash and keeps the type. `Wt %` and `Unrl %` are
arithmetic on the paste — compute them. **A paste with shares and cost only** (no price, no value): `Cost` is
the total (shares × the per-share cost, when that is what was given); `Price`, `Value`, `Wt %`, `Unrl %` and
`TOTAL VALUE` are `TBD — next harvest`, on the TBD list — a price looked up today would be a figure the operator
never gave, stamped with their harvest date. **One cash row per account:** the paste's value, or `~0.00
(operator-stated)`, or `TBD — <source header at next harvest>` — never a figure derived by subtraction; its
`Name` states what the figure *is* (`Cash (real — <source line>)`); a non-zero figure the operator states
without a source line is `~<figure> (operator-stated)`; **never a figure derived by subtraction, even when the
operator's own pitfall names one (e.g. a cash line derived by subtraction)** — record that method in `# KNOWN PITFALLS:`
and do not perform it. A pitfall from q.4 lives only there, never in the row's name. Sold positions: the full eleven-cell row at the foot of the
table — `| <#> | ~~TICKER~~ | ~~<name>~~ | ~~<acct>~~ | ~~sold YYYY-MM-DD~~ | ~~—~~ | ~~—~~ | ~~—~~ |
~~<cost>~~ | ~~—~~ | ~~<sleeve>~~ |` — sale date in the Shares cell, cost kept if known (the adjustment may
still owe on it); and **read the sale
date back for each struck ticker in one line** (*"EX-AAA, EX-BBB both sold 2026-01-09 — correct?"*) so a grouped
answer is not turned into a TBD; those tickers go on the Group J list. Header: `HOLDINGS: <k> security rows +
<c> cash rows (+<s> struck)` beside the source's own **header** count, named as such (`header says 12; 10 rows
render; 13 after account splits`). Recompute `TOTAL VALUE` and `ACCOUNTS` from the rows. **Reconcile before you
TBD:** ask the date of any figure the operator states that disagrees with the paste; if `stated + logged
trades since that date = paste` (fills from q.4's trade-day source, struck rows' cost), write it as
`COST BASIS: $<paste> (reconciles: $<stated> as of <date> + <fills> − <sold>)` and no TBD. Only an
unreconcilable difference records both and goes on the TBD list. `BUYING POWER` not in the paste → `TBD —
from the source header at the next harvest`.
Delete every fictional row.
   *Plain words:* harvest, sleeve — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group C — The screen → `INPUTS/standard.md` (from `standard.example.md`)
7. **Which criteria sets should check your holdings?** Read `catalog/INDEX.md` § criteria and offer every set it lists
   (`kind: set`), each read out with its summary and its scope. The list is long, so first ask *"Do you already follow a scholar,
   a board, an index or a fund? Which country are you in?"*, read out in full the sets that fit, and give the others by name only,
   saying how many there are and that any can be read out. Say what kind they are:
   read the summaries; today every set that ships is an Islamic screen, and a person who wants another kind writes their own rules or none (below).
   They cannot choose → say in one sentence what the default checks (what a
   company sells, its borrowing, its interest income) and take a yes or no to "No set chosen" below; or the operator's own values per block (user-authored:
   `SETS: user-authored (<the policy's name>)`, no catalogue id, and q.8-q.9 write its values); or none. *Why:* every
   set is the operator's choice; nothing is enabled for them.
   - **DIC has two entries.** `dic-screen` is the default. Say of the other: *"`dic-screen-plain` is the template's reading, not DIC's:
     it compares debt (rent not counted) and interest-earning money with the stock-market value at the last close only, so a jump in the price can hide high debt; the report warns when the 36-month average says otherwise."*
   - **Only a catalogue id is ever written.** A name the catalogue does not hold (a text recorded inside another
     package, a candidate whose text has not been read, any list set: no BDS list set ships) is refused out loud,
     with the reason, and the catalogue is offered again; it is never mapped to the nearest set.
   - **A rule that rests on a published list** (companies active in settlements, a boycott list) → name the publishers whose lists were read for
     this project (DESIGN.md §3.3a: the UN human rights office, AFSC, the BDS movement), each with its caveat there, read out the note on law
     beside them, and let the operator pick. It is written as their own rule, `on <publisher>'s list of <date>`. Until somebody has read that list,
     a holding is `UNRATED` on this rule: the company's own annual report would let almost every company pass.
   - **No set chosen.** Write `dic-screen`'s region and `SETS: dic-screen@<version> (no set chosen: DIC applies, the
     default)`, say it out loud, and put the line `no set chosen: DIC applies (the default)` in setup's summary (the
     chat reply). DIC applies only then: never beside a chosen set, where a chosen ethical or secular set, or the
     operator's own values, counts as a choice.
   - **They say no to the default and choose nothing else** → `SETS: TBD — the operator chooses a set, their own rules or no screen` on the
     TBD list; nothing is screened until then, and say so. Never write the default over a no.
   - **The operator follows one or more standards and cannot name them** → the default may stand in, with their yes. Say: *"A pass here is
     the default's pass, not yet your standards'."* Write `the operator follows <n> standards not named yet<, all must pass>: name them, then
     q.7 and q.11 again` on the TBD list and in `OPERATOR.md` § Open. How much to give away when they differ (q.12(d)) waits with it.
   - **The operator wants no religious screen, or names rules of their own** → that is a choice, and DIC is not applied, also while a
     limit of theirs is still TBD. Say so. Two ways: their own rules (`SETS: user-authored (<the policy's name>)`) or no screen at all
     (below). Their own rule is asked in everyday words, one at a time: *"What would you not own? How much of a company's sales may come
     from it: none, a little (say under 5%), or shall we decide later?"* q.8 is then their own name and today, with no web address. **No rule named yet** → `SETS: user-authored (rules not named yet)`, every holding
     stays `UNRATED`, and § Open gets *name your first rule*; what only the operator can decide is never a desk task. Offer
     as the interim rule while a limit is open: *a company whose own annual report names the activity is `BORDERLINE`; one whose
     report does not name it meets this rule*. The shipped default interim ("unscreened", q.13) would leave every holding unrateable here:
     under their own rules, q.13's offer is this one too.
   - **Never infer a set from a religious answer** (a Muslim operator is not given `dic-screen` for being Muslim; a Catholic
     operator is told that `usccb-sri` exists, the US bishops' own guidelines, and asked whether they want it).
   - Then the ethical options, one question: *"Is there anything you would rather not own, whatever the screen
     says?"* Offer the catalogue's ethical sets (`binding: overlay`). Five ship as scaffolds (`ethics-defence`,
     `ethics-weapons`, `ethics-banking`, `ethics-insurance`, `ethics-sfr`): each names an activity and leaves the limit open, so ask for the limit; until one is given, every company under it is held, never passed. A script writes the answer into this copy's file of that set, never you by hand: `python3 scripts/fill_set.py --set <id> --date <TODAY> --limit 5%` (a set with several activities: `--show` lists them, then one `--limit <activity>:<answer>` each). Read its line back to the operator ("excluded above 5%; exactly 5% is allowed") and take a yes; a refusal says what to ask again. The id stays: filling a limit is not q.11d's tuning, so no `+local`. One published set only excludes too: `usccb-sri` (the US Catholic bishops' guidelines, November 2026). Its limits are the text's own, so nothing is filled in; before the yes, show the operator the activities it excludes, then read out each of the six policies it lists without applying (USCCB-Q7: what each is about, one line each, with its number) and ask: *"This set excludes nothing for these six. Do you want any of them as a rule of your own?"* A yes becomes their own rule (user-authored), never part of the set. Nothing there fits → offer to write what they name as their own rule (user-authored). Each threshold the operator types written
     `source: user-authored`. Each chosen ethical set joins `OVERLAYS:` unless q.11a ranks it.
   - Each chosen set: pin its version (`SETS: <id>@<version>, ...`, overlays included), render its region with
     `python3 criteria/render.py --into INPUTS/standard.md criteria/sets/<id>/<version>/`, and add its entry to
     `modules.lock.json` (`criteria.<id>`, the version, the manifest's sha256, `granted: {}`).
   - **What a chosen catalogue set already answers is not asked again.** Its rendered region holds the publisher, address and date
     (q.8), the limits (q.9), the disposal rule (q.12) and the terms it leaves open (q.13). For each of those questions, show the operator the
     set's values in a few plain lines, ask *"Is anything different for you?"*, then ask only the parts the region leaves open. A limit of their own beside a screening set →
     a table of their own under the generated region, `source: user-authored`; a company must then pass both. The set itself is never changed (q.11d's tuning is for sets that only exclude, `binding: overlay`). A word the set leaves open gets its `Q<n>` entry as q.13 says, outside the region, `OPEN since <TODAY>`.
     `SETS:` goes in the header block of `INPUTS/standard.md`, where `standard.example.md` has it.
   - **Do you screen at all?** If no → write `standard.md` as *"No screen. Every instrument is admitted.
     Adjustment: none."* with `SETS: none (operator: no screen)`, and skip to Group D; but write it, since a missing
     file is a setup error by design.
8. **Which standard? Issuing body, a citable URL, its date, and when you last checked it hadn't changed.**
   → the header block. *Why:* an unattributed screen is not auditable. If the standard was reconstructed from a
   corpus rather than one document, say so and give the reconstruction date.
9. **Every threshold, with its exact denominator, measurement date — and its numerator lines.** (Their own rules and no date named → the newest balance sheet filed, quarterly or annual; say so.) *"30% of
   what, measured when — and which balance-sheet lines are counted on top?"* Do leases count as
   interest-bearing debt? Do cash and equivalents count as interest-bearing assets? Spot market value, a
   trailing average and book assets give different verdicts; so do a narrow and a broad reading of the
   numerator. Where the standard leaves a numerator undefined, ask whether runs compute **both readings and
   report the spread**, and which is operative for the verdict; no preference → the default, said so: `both
   readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE
   §C5)` — without one the onboarder picks. → the thresholds table (`Numerator lines`
   column) and the `READINGS:` line under it. **And what a breach of each does** — exclude, exclude until a
   re-check, or admit with an adjustment → the `On breach` column; unknown → `TBD — <what settles it>`. Never
   filled by inference: the column decides whether a FAIL is a sale. **A window or date the standard does not
   state is an undefined term `Q<n>` (q.13), not a TBD** — a TBD on it, with the default interim, leaves every
   operating company unrateable. Its interim: *compute the test on each candidate window; where all sit on one
   side of the limit the test is decided; only a straddle is `BORDERLINE`.* **Comparator:** a limit stated as
   "treat as X%" is written `X%` with the operative standard's own comparator (`<` or `≤`, from its text) — a stated limit is not a TBD.
   **Absent tests are lines:** for every test one standard has and the other lacks, write `<body> has no
   <test>` in the table. **Unscreened sectors** are the absent-test rule applied to sectors: every sector another opted-in set
   or a certified index screens (q.10's divergence column) that the operative standard's text does not, written
   `<body> has no <sector> screen — affects: <held tickers whose primary revenue is in it, else 'none held'>`.
   Where `REFERENCE/` and the operator disagree on a comparator, both are written and the operative one named. *Why:* a cash-heavy company can sit
   `BORDERLINE` on exactly this — passing under one reading, failing under the other, on identical financials.
   *Plain words:* denominator, numerator, undefined — see [`GLOSSARY.md`](../../../GLOSSARY.md).
10. **Certified instruments — which funds are taken at face value, and who certifies each?** **Before asking,
    read the repo:** `grep -n '<ticker>' REFERENCE/*.md` for every fund from q.6 and pre-fill certifier,
    certificate id and date, and the screen the index applies; then ask the operator to confirm or correct.
    → § Certified, one row per fund: ticker · index/screen it tracks · certifying board · certificate date /
    last report · **where that screen diverges from this standard** (averaging window, missing cash screen, a
    different limit) · **lends?** (whether the SAI permits securities lending, the cap, switchable without a
    vote — `N/A·NOTFOUND` if unread; `re-verify: M3`) · status. A `TBD` in a cell the shipped `REFERENCE/`
    answers is a coverage failure, not an honest gap. Four rules: **(i) `PASS-CERTIFIED` requires a *named*
    certifying board.** A fund whose board cell is `N/A·NOTFOUND` after the pre-read is `UNRATED` in both
    files, and gets the one row `/onboard` may write in `LEDGER/browser_queue.md` (priority 1, the
    certificate/auditor page, "name the board"). **(ii)** Where `REFERENCE/` and the operator disagree on a
    cell (a certificate date), write both and put it on the TBD list — never pick; but if the operator, on
    hearing the REFERENCE value, *corrects* to it, record the correction in the cell (`<value> (REFERENCE § n;
    operator first said <other>, corrected <date>)`) and no TBD. Divergence detail that REFERENCE carries and
    the operator did not state is taken with its cite `(REFERENCE § n)` — the repo's own research, not an
    invention. **(iii) Pre-read the
    operative standard's rule on funds as instruments** — if it restricts a fund *type* (bond funds, money
    market) and the operator holds one (a fixed-income fund), that is an undefined term for q.13 (`OPEN` until
    determined) with an interim rule, not a fund settled "by construction". **(iv) The operator says no body
    certifies a fund** → `UNRATED` in both files, Basis `no certifier (operator-stated <date>)`, and **no**
    `browser_queue.md` row — there is no board to name, and a row asking for one is work nobody can finish. How
    an uncertified fund is rated (a look-through against this standard, or a comparison of its index
    methodology) is an undefined term `Q<n>` for q.13, with an interim; otherwise the row has no route to a
    verdict. An index the operator cannot name is `Index: TBD — M3 reads it from the issuer's page (E-id)`, on the
    COVERAGE TBD list. Each certified fund also gets its
    `PASS-CERTIFIED` row in `LEDGER/screen_ledger.md` (Group 0b). *Why:* M3 asks "for each fund, the screen
    its index applies"; runs read `standard.md`, not a 900-line reference; and certified-to-a-screen is not
    certified-to-your-standard.
   *Plain words:* certified — see [`GLOSSARY.md`](../../../GLOSSARY.md).
11. **How do the chosen sets combine?** Never `CROSS-CHECK:` (retired; a rating the operator only wants to see is one plain
    sentence under the policy line, or under `SETS:` when one set writes no policy line, and decides nothing) and never an average: each set is judged on its
    own numerator, denominator and window, and the policy line alone combines them (DESIGN.md §3.7;
    `criteria/evaluate.py` computes it). Four questions, in this order, each asked only when it applies:
    - **11a. Placement** (only when an ethical set is chosen beside a screening set). Ask it as a question of its own, in these words, also when an earlier answer seems to settle it (then ask them to confirm):
      *"Your ethical rule can work in two ways.
      (a) As an overlay: it binds whatever your screen decides. Our made-up company EX-ETH1 would come out
      `SPLIT·<the ethical set>`, so not bought. (b) Ranked in the policy, below the screen: EX-ETH1 would come out `PASS`, with the note `DIFFERS·<the ethical set>:B7`. (a) is the default. Which one?"* A ranked set leaves `OVERLAYS:` and becomes a leaf of the
      policy; an overlay is on `OVERLAYS:` and in no ranking.
    - **11b. Policy** (only with two or more screening sets, a ranked ethical set counted with them). `all`, the
      default (a company must pass every set); `waterfall: <a> > <b>` (the operator ranks the sets, highest first);
      or, with three or more, "show every option": the operator gives lines, highest first, and a line naming two or
      more sets is an intersection inside the ranking, written in §3.7's canonical form (`waterfall: all(<a>, <b>) >
      <c>`). Show the canonical line, its tree and `python3 criteria/evaluate.py --summary "<line>" --sets <ids>`
      before the yes, with §3.7's display on an invented name (`EX-CO6` for two sets; `EX-CO8` under a nested line
      and its two flat forms). With one screening set and no ranked ethical set, write no `MULTI-SET POLICY:` line.
    - **11c. Thresholds** (asked after the policy, and only when it ranks a set whose package carries entry and stay
      thresholds, `entry_threshold` in its `blocks.json`, below another). Name both cases, a lead with a threshold of
      its own (B1) and a lead without one (B10), where fall-through would bring in the lower set's; show the three
      options on `EX-CO10`, in the order (a) `unit`, (b) `separate`, (c) `both`; say in one line that on `EX-CO10` all
      three give one verdict; then show `EX-CO10c`, where they differ (DESIGN.md §6.2).
      *Ask it as:* *"Your lower set has one limit for buying and a looser one for keeping. Two cases: a set above it has a limit of
      its own, as on debt (B1), or has none for buying, as on cash and receivables (B10). Should I (a) take the whole test from the one
      set that gives the limit (unit), (b) take each limit from the nearest set that has it (separate), or (c) apply both sets' limits
      (both)?"* with `EX-CO10` and `EX-CO10c` shown under it.
      Write the answer as the line's suffix, `; thresholds: <word>`, and say that every report header prints it. Not asked → no suffix.
    - **11d. Tuning offer** (only for a chosen set that is `binding: overlay` and `authority: publisher`: today `usccb-sri`; never a scaffold, whose
      values are the operator's already). Offer to tune its amounts, showing each old value with its source beside
      the new one (`python3 scripts/tune_set.py --set <id> --show` lists them). A change → the fork's own edition,
      `criteria/sets/<id>+local/<version>/`, written by a script, never you by hand: `python3 scripts/tune_set.py --set <id>
      --date <TODAY> --change <activity>:5%` (one `--change` each, all in one command). Read its line back ("excluded above 5%;
      exactly 5% is allowed") and take a yes. The `+local` id then replaces the bare id on `SETS:`, `OVERLAYS:` and the policy
      line (the script changes the lock), and its region, rendered with `render.py --into`, replaces the published one's. The
      published package is never edited. No change → the bare id, and no `+local` id anywhere.
    Then check the written line: `python3 criteria/evaluate.py --check-policy "<line>" --sets <screening ids>
    --overlays <overlay ids> --ranked <ranked ethical ids>` must exit 0, or the line is not written.
   *Plain words:* policy, overlay, waterfall, ranked set, entry and stay thresholds — see [`GLOSSARY.md`](../../../GLOSSARY.md).
12. **The adjustment rule, if any** — base (dividends only? all gains?), rate, timing, and who owes zero.
    → § Adjustment. Then five sub-questions, by name: **(a) certified funds — do the fund's own distributions
    owe an adjustment, at what split, and where is the split published?** "No look-through" means the run does
    not screen the fund's holdings; it does *not* mean the fund's distributions owe nothing. The cell is
    `fund-level: <rate> — <issuer document + period>` **only when the operator names the document the split
    comes from** (an issuer purification notice, a quarterly factor). A figure with no document, or one recalled
    from a run's summary, is `N/A·NOTFOUND — split not published; operator recalled <x>% (unsourced, <date>)`.
    **A distribution *yield* is not a purification split** — if the number given is the fund's yield, say so
    and write NOTFOUND. Never `0`. Two figures for one fund → the documented one, the other beside it. **(b) Any income disposed
    of in full rather than adjusted at a rate** (interest in a cash sweep or money-market fund) → a
    `DISPOSE-IN-FULL:` line naming the account. **(c) Who owes zero, by name** — each entry `non-payer,
    operator-stated <date>, last looked <date | not stated>, unverified` (two dates, two slots). **Every held
    name appears on exactly one of three lists** under (c): owes-zero · pays (with the operator's figure and
    date if given) · `not stated` — so no name is silently omitted, and the first W's VERIFY list is the
    owes-zero list plus every `not stated` name. **The first W verifies every owes-zero name from a fetched distribution record before the first
    adjustment is computed** — write that as `VERIFY BEFORE FIRST ADJUSTMENT: <names>` in `adjustment.md`; a
    verified payer moves out with the run id. Onboarding never removes a name on its own knowledge and never
    adds one the operator did not state — an operator can be wrong about a payer. *Why:* two standards can agree on every entry test and differ only here; and a `0` written at
    onboarding is a claim the first M will repeat. **(d) Under a policy:** which option the adjustment follows (the
    larger amount, each amount owed, or, with a waterfall, the ranked option, with its second question when the policy
    has a group: `groups: larger` or `groups: each`) → `STANDARD RULE:` in `LEDGER/adjustment.md`, naming the sets it
    draws on. **(e) A disposal rule** (for each chosen ethical or secular set). Ask it as a question of its own, in these words, also when an earlier answer seems to settle it (then ask them to confirm): *"If a company you hold turns out to break
    <the set>, do you want the desk to work out how much of your profit came from it, so you can give that away? The amount is an estimate, never an amount owed. Yes or no?"* A yes asks, one at a time and only after that question, the sub-rows of DESIGN.md row 4e, each with its
    default said out loud: which profit (default: realised gains and distributions both, each gain floored at zero);
    which companies (default: the operator's names plus the constituents the screen ledger marks `FAIL`, the rest
    printed as unscreened weight); the attribution (default `whole_company`); for a company held directly, the period;
    and, when the holdings include a fund, which holdings date (default: the latest file on or before the event,
    `max_age_days: 31`), with the fund's row in `INPUTS/sources.md` naming `module: input.fund-holdings-file@<version>`
    and the file's URL, and no quantity, value or account fact. Write the answers with `python3
    scripts/fill_set.py --set <id> --date <TODAY> --disposal` (a changed default: `--disposal max_age_days:60`), which writes B5 on the fork's copy of that
    set, `label: disposal`, each `source: user-authored`; for a set it refuses because its limits are the publisher's, write B5 on the `+local` copy; amounts are booked as estimate lines headed `DISPOSAL
    (<set-id>), estimate`. With no screening set, `STANDARD RULE: none — no screening set (overlays only)`, and setup's
    summary says `no screening set chosen: overlays only (no financial screen)`. A no leaves B5 `—`.
   *Plain words:* certified, adjustment rule, purification — see [`GLOSSARY.md`](../../../GLOSSARY.md).
13. **In what order do authorities decide the terms the standard leaves undefined?** → the `DETERMINATION
    HIERARCHY` block in § Undefined terms. Offer the default and take a yes: T1 the standard's own text · T2 what
    it cites as its source · T3 the tradition it belongs to · T4 caution, only where T1–T3 genuinely split; and
    `SUPERSEDED BY:` the issuing body (name and URL). *Why:* a term parked as a question for someone to answer is
    a decision nobody makes, and every holding it touches sits on hold-never-add meanwhile (`LESSONS.md` §31).
    Then the terms themselves → § Undefined terms, numbered `Q1..Qn` in the order the operator gives them (if they already number them from prior work, the
    operator's existing numbers stay; terms raised at onboarding, q.9's and q.10's included, are appended after
    them — a q.9 draft numbered first collided with the operator's own Q1). Each entry carries: `affects:` — the holdings the operator ties to it, else `affects: none
    named`; **when the question names an instrument class the paste contains** (fractional rows, ADRs, a fixed-income
    fund, a money-market sweep) append ` — in scope by class: <tickers or accounts>`, read from the paste, not
    invented; a closed position appears only when the operator says its sale was on this question. `status:` one
    of `OPEN since <date the operator first raised it>` · `OPEN since prior work (<their number, e.g. §2 Q1>),
    date not stated` — mandatory when the operator's own numbering shows the question predates onboarding; a
    question numbered alongside dated prior work but with no date of its own is asked once, *"when did you
    first raise Q<n>?"*, and with no date takes that same form — never today's, which makes old work look new ·
    `OPEN since onboarding <today>` — only for a question first raised in this interview · `DETERMINED <date>
    (T<k>) — from prior work` — only when the operator already holds an adopted reading **and names its sources**
    (fill `determination:` and `tiers:` from what they give; no sources → `OPEN`) · `RULED <date> — <ruling>;
    kept for the record` (a ruled question stays listed). **An interim rule is mandatory.** If the
    operator has none, offer the default and take a yes: *"report the test as unscreened on that axis; the
    verdict on the other tests stands."* Never write a status literal that is not in `REFERENCE/categories.md`
    or `PROMPTS/_CORE.md` §B3 / §C1 / §C5 (`UNRATED`, which q.10(iv) and Group 0b write, is §C1's alone). Never write an interim rule that would make every holding unrateable.
    Under the operator's own rules q.7's interim governs, and it is the one offered here. A rule on a published list (q.7) is
    no undefined term: its holdings stay `UNRATED` until somebody has read the list, which this ban does not lift; say so:
    *"Until someone reads that list, no company, held or new, can pass this rule."*
    **Deciding them is the desk's:** if any term is OPEN, write one dated item in `OPERATOR.md` § Desk tasks —
    `determine Q<a>..Q<n> by the declared hierarchy — open since <earliest date>` — and **never** an item in § Open
    telling the operator to send a question (the self-test fails on one). The operator may still write to the
    issuing body; a ruling supersedes a determination. **If the operator *is* the issuing body** (their own
    policy; `SUPERSEDED BY:` names them), ask once per `OPEN` term *"do you rule on Q<n> now?"*: a ruling is
    written `RULED <today> — <ruling>; kept for the record`; anything else leaves it `OPEN` with the desk task
    above, and the question is never repeated as a § Open item; say once that they can settle any such word later with
    `/onboard change words`. Such an operator's own dated prior note that
    cites sources is `DETERMINED <date> (T<k>) — from prior work`; `RULED` is only for a ruling given now or one
    issued as a version of the policy — a working note is reasoning to a reading, not a ruling. Without this branch the skill sent the desk to
    determine a term whose own author was in the room. **Closed
    positions:** a name sold on a question gets `affects: ~~TICKER~~ (sold <date>)` here and a struck
    eleven-cell record row at the foot of `screen_ledger.md`. *Why:* a question with no interim rule is a run
    that invents one. Terms already drafted at q.9 and q.10 are numbered here, after the operator's own.
   *Plain words:* undefined, sweep — see [`GLOSSARY.md`](../../../GLOSSARY.md).
13b. **Any holding you already know fails, or have already decided to sell, hold-never-add, or exit under this
    standard — and any open compliance action?** → one row per name in `LEDGER/screen_ledger.md` with the
    status the operator states (`FAIL` / `BORDERLINE` / `CONFLICT`, from `REFERENCE/categories.md`), ratios
    `—`, `Basis: operator-stated at onboarding <date>; ratios re-derived by the first W`; and for a sell, a line
    in `LEDGER/trades.md` (`SELL · <ticker> · <account> · compliance · operator-stated <date> · not yet
    executed`). Those names go **first** in the W4 reading order, ahead of every other.
    **None** → one line under the `screen_ledger.md` table: `operator knows of no failure and has no open
    compliance action (q.13b <date>)` — an answer that leaves no trace reads as a question never asked.
    An operator-stated **PASS** is written `UNRATED` with the belief in Basis (`operator believes PASS, <limb>
    to watch — ratios re-derived by the first W`); a PASS needs ratios. **Mirror rule:** every statement the
    operator makes about a *held* name anywhere in Groups C–D — a prior verdict, a purification rate, a lease
    limb, pays / does not pay — lands in that name's `screen_ledger.md` Basis as `operator believes <status>
    (<date> screen: <figures>) — ratios re-derived by the first W`, *as well as* wherever else the answer goes.
    A run reads the ledger row, not the interview. An operator-stated **UNRATED** is asked
    *why* once: if a specific document a browser could open is the block, write the `browser_queue.md` row
    (priority 1, exact page, exact figure). The `trades.md` sell line's `~$` is the row's harvest value; the
    operator's rough figure, if different, in parentheses. *Why:* the bootstrap reaches a small position only after
    several Ws; a compliance sell the operator already holds must not wait that long, and the first Q must not
    size the book with it in.
13c. **Any standing per-name trigger you already hold on a held name** — a price level, a revenue level, an
    event (an acquisition close, an earnings print) — and whether it is **in force or only proposed**. → the
    triggers table in `LEDGER/screen_ledger.md`, `operator-stated <date>`, with `status: in force | proposed —
    not yet reviewed`. *Why:* a price-geared ratio flips on a move alone, and a trigger the operator set is a
    control the first W must evaluate, not rediscover; a proposed recalibration nobody reviewed must not
    silently replace the one in force.

## Group D — Constraints → `INPUTS/portfolio.md` § Constraints
14. **What is forbidden at the broker?** Margin · debt · share lending · interest-bearing cash programs ·
    derivatives · share classes — **and any listed instrument of a held issuer that the standard forbids** (a
    preferred share, a convertible, a warrant) → a `BLOCKLIST:` line in `standard.md` § Instrument and
    conduct rules naming the tickers, so no lookup that resolves a company name to a ticker can reach one.
    Ask it as: *"Are there things you never want done in your accounts, such as borrowing to buy, lending out your shares or
    earning interest on spare cash? I will go through them one by one."*
    Ask each by name, one at a time, with its sentence from the glossary; "I do not have that" is an answer.
    *Why:* no filing can verify these; only the operator can,
    and the runs will report them as unverified every time.
15. **Are any of those off today only because you are ineligible?** (lending programs have balance or income
    thresholds) → the threshold and *what would flip it*. Ask **per account, not per broker** — one account's
    answer does not cover another account at the same broker; an unchecked account gets `TBD — operator reads the lending setting
    once (standing rule: off)`, on the TBD list — the rule is recorded, the observation is still owed. *Why:* "off because ineligible" is a recurring
    check, not a closed question.
15b. **Per account: its tax treatment, and the standing placement and funding rules that follow.** Ask one at a time, in everyday
    words, and leave out what cannot apply (one account: no placement, no duplicates). Ask it as, to begin: *"Let us take your
    accounts one at a time. Is this one taxed like any other, or is it a retirement or other tax-free account?"* "No rule" is an answer, written as `none (operator, <date>)`. Which
    accounts are tax-advantaged · whether any instrument type must sit in a particular account, and why ·
    whether one instrument may sit in two accounts and, if not, how a duplicate is consolidated · how new money
    is routed between sleeves, and what may fund each · what is decided **in advance** for a large drawdown (the
    threshold is the operator's) · share-size rules on new buys · **any cap by factor, theme or sector** beyond
    single-name concentration (and what it does *not* block) · **any standing exit or probation trigger on a
    held instrument**, its measurable input, and which run re-measures it · **what a live trade ticket must
    corroborate** that a routine report need not. → `INPUTS/portfolio.md`
    § Constraints, as a sub-heading `### Standing policy (operator-set, not run-derived)` **inside**
    § Constraints — routine_Q and every prompt name § Constraints; a sibling section is invisible to them.
    Q8 applies it, M7 proposes against it, and M4 cannot re-measure an exit trigger it was never told. *Why:* the first Q fires
    before any human policy exists in `allocation_rules.md`, and no filing can tell it which account a new buy
    belongs in, or how the operator wants a duplicated position consolidated. **Then read every `OPEN` term's
    interim (q.13) against these placement and funding rules:** if an interim blocks the only stated
    destination for new money (every fund the funding rule names sits `UNRATED` — hold, never add), say so and
    offer two interims that name where new money goes meanwhile, and the operator picks one: cash in that account
    (the default — taken when the operator does not choose), or adds allowed where the index methodology, read
    with an E-id, excludes every activity the policy excludes at a revenue threshold no looser than the policy's
    (an index can exclude a sector at a looser cutoff); the new interim replaces the old
    in `standard.md` and in `screen_ledger.md` § Undefined terms. *Why:* q.13 checks an interim only against
    "every holding unrateable"; one that blocks the only funding route stalls every deposit until the desk
    determines the term.
   *Plain words:* undefined — see [`GLOSSARY.md`](../../../GLOSSARY.md).
15c. **Should every buy or add ticket carry a full investment case** (why the business compounds, evidence the edge is
    real, valuation against growth, the next dated test, a kill condition, why it beats the core holding or waiting)?
    *Ask it as:* *"When the desk suggests buying a company, it first writes down its reasons: why the business should grow,
    what shows that, whether the price is fair, what would prove the idea wrong and when we will know, and why buying is better
    than waiting. This is on unless you turn it off. Shall it stay on?"* → § Constraints › Standing policy: `INVESTMENT CASE: required`.
    A no → say what it means and ask once: *"Then a suggestion to buy comes without written reasons, and says so. Is that what
    you want?"* Only a yes to that is the operator's own no: `INVESTMENT CASE: off (operator's setting, <date>)`. Anything else (not
    understood, "I don't mind", a guess, no answer) → `required`, and tell them it stays on. Never ask it the other way round
    ("shall I turn it off?"), and never write that the consequence was said when it was not.

## Group E — Sources → `INPUTS/sources.md` (from `sources.example.md`)
16. **Which price / filings / news vendors do you want used?** Say first: *"This desk is built around US filings: a script reads companies that file with the SEC, the US regulator. Any other company is read by hand from its own reports, which is slower, and the price script covers US stocks only."* A holding listed outside the US (q.6) → name it, and ask where its reports are published. Keep the shipped defaults unless they say
    otherwise; add theirs with a known failure mode each. **Then, for every fund from q.6: the issuer's own
    daily holdings file** — URL, format (CSV / XLSX / an HTML table only), expected row count, and any quirk
    already seen (prior-day rows to filter; a file that reconciles above 100%). → § Filings, one `fund
    holdings` row per fund. **Then, for every probation trigger or cap from q.15b that a run re-measures** (a
    fund's AUM floor, an overlap ceiling), the source its input comes from — a fund's AUM/NAV page, the
    overlap's two holdings files — as its own row with a failure mode; a trigger whose input has no source row
    is one M4 will type an E-id for from a page nobody vetted. A domain the operator says the runs hit but
    gives no use for is **asked once**
    ("what does a run get from <domain>?"); with no answer it gets the `second/third vendor on a price
    conflict` row with `failure mode: TBD — record the first a run hits`, on the TBD list — not dropped. Two
    domain classes are rows, not asks: a domain carrying a standard's text (`standard.md`'s SOURCE / SETS
    URLs) gets `the <set-id> standard's own text`; a § Mandate domain known to refuse non-browsers
    stays listed with `(<code> to non-browsers — expected; listed so the failure is typed, not blamed on
    egress)`. The by-hand engines (the bulk platform, the routines platform) are not egress rows. *Why:*
    M4 must reconcile every fund to 100.00% from the issuer file; a quirk the operator knows and did not write
    down is re-discovered by every M and labelled an estimate.
17. **Do the runs execute in a sandbox with an egress allowlist, and at what level?** Ask it as: *"When the desk runs by itself,
    can it open any website, or only the ones on a list?"* They run it by hand only, or do not know → `LEVEL: TBD — the smoke run
    settles it`; do not press. The answer also fills § Environment's egress line and q.26's `environment_network`; it is asked
    once. → `sources.md` § Egress
    allowlist: `LEVEL: <Full | allowlist> — operator-stated <date>, unobserved` on the first line, then one
    unticked checkbox per domain in `sources.md` plus the git host. **The allowlist is derived from
    `sources.md`** — every vendor row, every fund-file host, every § Mandate source — and the operator's own
    egress list is checked against it, not the reverse; a domain on their list with no row goes through q.16's
    ask. **The boxes are ticked by the smoke run's
    sourced-rate** (Then-step 1), and the first line becomes `observed <date>: <rate>`. At the first COVERAGE
    print they are always unticked — expected, not a gap. *Why:* a blocked domain produced a 32%-sourced run
    whose report read perfectly.
   *Plain words:* sandbox — see [`GLOSSARY.md`](../../../GLOSSARY.md).
18. **Two benchmarks** for the backtest → `INPUTS/sources.md` § Mandate, the `BENCHMARKS:` line. `W1b` and
    `M1` read them from there; nothing else defines them. Ask it as: *"To see whether the desk's ideas did any good, we compare
    them with two well-known market indexes. Which two?"*
   *Plain words:* benchmarks — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group F — Mandate → `INPUTS/sources.md` § Mandate
19. **Where should new candidates come from?** A literature, a screener, a feed — **and each source's
    publication cadence** (issues per week, articles per day). → `PRIMARY:` / `SECONDARY:` / `CADENCE:`.
    Ask it as: *"Where should ideas for new companies come from: a newsletter, a journal, a news site, a list of companies?"*,
    then for each: *"How often does it put out something new?"*
    *Why:* W1 and D1 must state the expected issue count before saying how many they opened; a cadence they
    have to guess is exactly the failure `W_weekly.md` records. If the operator cannot give a cadence for a
    source, write `CADENCE: <source>: TBD — count one week's issues and write it here` plus the standing
    instruction `W1/D1 state "expected count unknown — cadence TBD" rather than guess`, on the coverage list.
    **Append each § Mandate source's domain to § Egress allowlist as an unticked box** — q.17 derives the list
    from every § Mandate source, but those are asked here, after it; unappended, a mandate domain is one the
    smoke run never tests.
   *Plain words:* egress allowlist — see [`GLOSSARY.md`](../../../GLOSSARY.md).
20. **Minimum themes sourced outside that primary domain** (default 2 of 5) and **the candidate floor**
    (default 25, ≥10 small-cap — A/B tested; removing it lost 3–0). *Why:* a mandate that samples one
    literature returns one factor.
   *Plain words:* themes — see [`GLOSSARY.md`](../../../GLOSSARY.md).
21. **Size band for "small-cap"** → the `$<size band>` in `FLOOR:`.
   *Plain words:* size band — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group G — Philosophy → `OPERATOR.md` § Philosophy
22. **Horizon?** (years-to-decades is the shipped assumption; a trading horizon changes W3 and W7). Ask it as: *"Once you buy
    a company, how long do you usually mean to keep it: years, or only weeks?"*
23. **Do you believe some signal leads price?** If yes → `themes.md` and a **pre-committed demotion rule** in
    `scorecard.md`, written now so it survives a month where the signal feels right. Ask it as: *"Do you think some sign,
    such as news in a field you follow, shows up before a share price moves?"*, and on a yes: *"What would make you stop trusting it?"*
   *Plain words:* demotion rule — see [`GLOSSARY.md`](../../../GLOSSARY.md).
24. **Keep the hidden-catalyst step (W6)?** It is allowed to return nothing; a forced catalyst is a story. Ask it as: *"Each
    week the desk can look for a coming event that nobody is talking about yet, and it may well find none. Keep that step?"*
   *Plain words:* hidden-catalyst — see [`GLOSSARY.md`](../../../GLOSSARY.md).
25. **Anything a run should never do beyond the shipped invariants?** Ask it as: *"The desk always follows a few rules, such as
    never making up a number. Is there anything else it must never do?"* → `OPERATOR.md` § Standing constraints,
    one line each, restating the shipped invariants first and adding the operator's. § Philosophy carries
    *beliefs* (horizon, signal, W6); § Standing constraints carries *rules*. Never the same line in both. A rule
    that constrains a trade ticket (what Q may size, what a BUY must show) also gets one pointer line in
    `INPUTS/portfolio.md` § Constraints › Standing policy — `see OPERATOR.md § Standing constraints: <rule, in
    five words>` — Q8 applies that section and M7 proposes against it, so a ticket rule kept only here is
    sized past.
   *Plain words:* invariants — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group H — Cadence and scheduler → `RUNNERS/routines.json` (from `routines.example.json`)
**First: is there a scheduler at all?** Ask it as: *"Should the desk run by itself on set days, or only when you start it?"* They do not
know → offer *"only when you start it, for now"* and take a yes. **No Claude Code at all (one chat in a browser):** before they
settle on it, say what follows, in these words: *"In one chat every report is a draft, and a draft never writes a rating into your
files. So this desk would never rate a company: what you hold or look at stays not rated. For ratings, the runs need Claude Code,
on your computer or as scheduled runs."* Then what a run is there: `PROMPTS/_CORE.md`, the run's own file in `PROMPTS/` and their
`INPUTS/` files pasted into one chat, at most four companies at a time; its report is a draft (DESIGN.md §1.2, R1: never
`run_usable`, never Lane 2); no hook, self-test or `/` command works there, and the first push needs a terminal or Claude Code once.
If the operator has none (or runs only in one chat), write `platform: none`,
add no new key to `routines.json`, and leave every `id` as it is: no routine is created, Then-step 2 does not run,
`/routines` is never called and no scheduling tool is used. A person runs the routine files by hand in a session. Say
so, and skip to q.28; `model` and both `environment` fields then read `not applicable — platform: none`, `operator_timezone` is Group 0's, `BRIEF FIRES`
reads `by hand, after each W`, and the COVERAGE line for the routines reads `✓ platform: none — run by hand`.
26. **Platform and model** for the scheduled runs, and the environment id if the platform has one →
    `platform`, `model`, `environment_id`, `environment_network`. Ask it as: *"Which service will start the runs on their
    days? Do you know which Claude model they should use?"* A model *family* answer ("the default Opus") is
    written `model: TBD — platform default <family>`, on the TBD list; `/routines` resolves the id from the
    platform's own model list at creation and writes it back. Never type an id from memory — model ids change,
    and a guessed one fails every routine's create, or silently runs a different model. `environment_network` is q.17's answer, never asked again;
    unknown → `TBD — operator states the egress level; shipped recommendation: Full`, on the TBD list — the
    example's own value is a recommendation, not the operator's answer.
   *Plain words:* platform — see [`GLOSSARY.md`](../../../GLOSSARY.md).
26b. **Anything the routine prompts should carry that is specific to you** — a sentence or two per letter (a
    lesson from a previous setup, a named blind spot)? Default: the shipped neutral prompts, unchanged. →
    appended to the end of each routine's `prompt` under a line `OPERATOR ADDITION (<date>):`, never replacing
    the shipped text. An OPERATOR ADDITION carries a *lesson or a blind spot*, never a *figure or a ranking*
    a run re-derives — "the largest effective position is X" is M4's output and is wrong the month it changes;
    write the lesson (`effective exposure can differ sharply from the visible rows — reason from the
    look-through`). `hard_rule_suffix` is a separate top-level key — never pasted into a `prompt`; `/routines`
    concatenates `prompt` + blank line + suffix at creation, so it is last by construction. *Why:* cosmetic, but an operator who has already learned something about their own book should not
    re-learn it through the first month of runs.
   *Plain words:* routines — see [`GLOSSARY.md`](../../../GLOSSARY.md).
27. **Preferred fire days** — the timezone is Group 0's; reuse it, do not ask again. → `operator_timezone`; crons stay UTC and never move; write each
    cadence string as `<UTC> (<local standard> / <local DST>)` when the zone observes DST, else `<UTC> (<local>)`;
    the example's descriptive tail in the same field (`queue worker`, `also by hand on a deposit`) survives after
    the time. Defaults: W Mon · X Wed · D 15th · M 1st+16th · Q 5th of quarter months, off-minute
    times; another rhythm for one routine (new ideas every week) → change its `cron` and `cadence` here, and say that every extra run costs as
    much as the first; **B's day is not asked here — q.28 settles it once** (asked at both, a "take the defaults" here was
    overridden by q.28's later proposal). *Why:* read back `next_run_at` after creation against a clock — local vs UTC bit once. Then fill
    `OPERATOR.md` § Notification: `MENTIONS` the repo owner (or the handle for
    `BRIEF_MENTION` when an organisation owns the repo), `READ ON` as the operator says; `BRIEF FIRES` waits for q.28.
   *Plain words:* fire days — see [`GLOSSARY.md`](../../../GLOSSARY.md).
28. **Who reviews pull requests, and how often?** Ask it as: *"When the desk wants to change a decision it writes a proposal and waits for
    a yes. Who reads those, and on which day?"* → `OPERATOR.md` § Review. **Say the consequence out loud:**
    if nobody reviews, evidence accumulates correctly and **no decision ever takes effect.** If the review day is
    known, propose B's cron after the week's W and X and before that day (a Sunday reviewer: Saturday,
    off-minute, UTC) and take a yes — and rewrite B's `cadence` tail to match, since the example's "hours after W"
    is false once B moves; unknown, or no yes → B's default, Mon, hours after W, off-minute. Either
    way write B's `cron` / `cadence` and § Notification `BRIEF FIRES` here, once. A
    Monday brief read on Sunday is six days old. With `platform: none` only who reviews and when is asked: B's `cron` stays the
    example's, which nothing fires, and its `cadence` tail reads `by hand, after each W`, as `BRIEF FIRES` does (Group H).
   *Plain words:* pull requests — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group I — Tooling → `OPERATOR.md` § Tooling
29. **Do you have a browser-driving setup** for `browser_queue.md`? (Ask it as: *"Can the runs use a web browser that is signed in to your sites, the way you are?"*) → `BROWSER:` with the facts that make it
    work. **The run host's capabilities**: with `platform: none` the host is this session, so read them from its tools
    and write `observed in this session <date>` (in Group H's one-chat branch the host is that chat: `stated: run chat`, DESIGN.md §1.2); never ask a person for a capability's name. Otherwise as the operator states them (q.26 and q.29: `chat`, `http_fetch`, `shell`,
    `repo_write`, `subagents`, `claude_hooks`, `browser`, ... from `schemas/capabilities.json`) → one line in
    `OPERATOR.md` § Environment, `stated: run <cap>, <cap>, ...`; they cannot say → read them `SETUP.md` §3's grants as a proposal in plain words (search, open pages, read and write the private copy, run scripts: `chat`, `http_fetch`, `repo_write`, `shell`) and take a yes, and no yes → `stated: run TBD — the tools granted to the first routine`. Add to `modules.lock.json` only modules whose every
    required capability is on that line (`granted: {<cap>: "stated:run"}`): with no browser, no browser module and no
    browser-queue drain, and every logged-in source listed in § Open as lost (`N/A·PAYWALL` at run time); with no
    Claude at run time, no module needing `claude_hooks`, `subagents` or `workflow`, said plainly; with one chat only,
    say that its passes are drafts and that shell evals and hook tests are **not run**, never passed. Wanting
    logged-in sources with no browser is a contradiction: flag it, ask, and write `TBD — <what would settle it>`.
   *Plain words:* browser-driving setup — see [`GLOSSARY.md`](../../../GLOSSARY.md).
30. **A bulk-LLM offload** for cheap many-row work? Ask it as: *"Do you use a second, cheaper AI service that could take on
    long lists of simple work?"* If yes → the `BULK PLATFORM:` line (`/offload-bulk` reads
    it); if no, write `none — bulk work uses subagents and costs more` on that same line; they have one and do not know its name →
    `TBD — the operator reads its name`. If the line points at
    a procedure file, that file must exist in the fork; otherwise `— not present in this fork (TBD — operator
    copies it in, or the pointer is dropped)` on the same line. A stale pointer is worse than a missing one.
   *Plain words:* bulk-LLM offload — see [`GLOSSARY.md`](../../../GLOSSARY.md).
30b. **Optional — is `SEC_USER_AGENT` set on the scheduler environment** for
    `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3)? → the `SEC_USER_AGENT:` line in § Tooling: `set on
    the scheduler environment (<date>) — value not recorded here`, or the default `not set — runs read balance
    sheets by hand`, said so (they do not know → `not known, treated as not set`). **Never write the value into any committed file**, here or in `routines.json`: it
    holds a contact address. If set, `www.sec.gov` and `data.sec.gov` keep their `sources.md` row and their q.17
    allowlist boxes; not set → both rows and boxes stay too (a human-run script still needs them). *Why:* the script refuses without it, and a run that does not know which applies reports a
    refusal as a failed screen.
   *Plain words:* `SEC_USER_AGENT` — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Group J — Leak patterns → `.leak-patterns` (from `.leak-patterns.example`)
31. **Every ticker you hold, have held (the struck-through rows from Group B), or watch. Your name, handles,
    email local-parts and domains. Broker and aggregator names. Any balance or statistic you would not want
    matched.** → the three sections. *Why:* the push guard reads this file and fails closed without it. **Never ask for an account number or a key, and never write one here or anywhere:** in a private copy this file is committed, and `setup_check.py` refuses both. An email local-part that is only digits is written as the whole address. One pasted all the same → say it was not kept.
    **The list is derived, not dictated — and only one way: q.6b → q.31, never q.31 → q.6b.** Before asking,
    seed `[tickers]` from every row and struck row in Group B and the *watched* names of q.6b (never its
    rejected or look-through names), and `[names]` from q.1's handle and q.3's brokers and aggregator; then ask
    what is missing, as: *"Besides what you hold, which names, user names, email addresses and bank or app names should never leave your private copy?"* A name or handle that is an ordinary word (`operator`, `research`) is not seeded: say why (the project's own files
    use it everywhere) and offer a longer form of it. **Pattern rule:** the sweep bounds `[tickers]` with `\b(...)\b` and `[names]` with non-alphanumerics
    (so a name inside `a_name_notes` still matches), so a pattern may not begin or end with a non-alphanumeric character — write `jane\.doe`, `12\.50`; never `jane\.doe@`, `12\.50%`, and never a
    leading `/` or `~`. A path fragment keeps its unique part without its leading slash: for a home directory
    the account segment; for a repo path the `<parent>/<repo-prefix>` pair — never a bare English word. A
    ticker that is also a common word or acronym in the shipped files is still listed; its shipped-file hits
    are adjudicated in q.32. Test one doubtful pattern with `grep -iE '(^|[^[:alnum:]])(<p>)([^[:alnum:]]|$)'` (a name) or `grep -E '\b(<p>)\b'` (a ticker). A multi-word name or desk
    name is written with `[ ._-]?` between its words (`jane[ ._-]?doe`) and tested with `grep -iE` against one
    underscore, one hyphen and one suffixed variant (`<name>_notes`) — a literal space misses the dotted handle,
    the underscored file name and the hyphenated repo basename. Before writing a broker or
    aggregator name, run `grep -rniE '(^|[^[:alnum:]])(<p>)([^[:alnum:]]|$)' REFERENCE PROMPTS RUNNERS/*.md` and say the hit count, so the
    operator can choose a narrower pattern. **This paragraph is itself
    swept; it must contain no literal that could be one of your patterns.**
   *Plain words:* aggregator, sweep — see [`GLOSSARY.md`](../../../GLOSSARY.md).
32. **Set the sweep's scope, then adjudicate to CLEAN.** In a private fork the operator's own files —
    `INPUTS/portfolio.md`, `INPUTS/standard.md`, `INPUTS/sources.md`, `LEDGER/*.md`, `OPERATOR.md`,
    `TESTS/RUN_*.md`, `DIGEST/20*.md` (the weekly briefs), `RUNNERS/routines.json`, `.leak-patterns` — are *supposed* to hold positions; sweeping
    them with the operator's own patterns can never print CLEAN and would block every push by construction.
    So do `REFERENCE/lookthrough_*.md` and the other run-written research files (M writes them —
    `REFERENCE/CLAUDE.md` § 1). So `.leak-patterns` opens with `[scope]` / `private_fork: true`: the sweep
    then skips exactly that fixed list (hard-coded in `scripts/leak-sweep.sh`, not operator-editable) and guards
    everything that could be
    mirrored or upstreamed — `REFERENCE/`, `PROMPTS/`, `RUNNERS/*.md`, skills, examples. The guard also refuses
    a push when the scope says private but the remote is public. **Then run `scripts/leak-sweep.sh` and
    adjudicate every remaining hit with the operator until it prints CLEAN.** Expect hits in the shipped
    research (`REFERENCE/*.md` names standards bodies, certified funds and scholars; `portfolio.example.md`
    carries the literal `BUYING POWER`). Three outcomes per hit, the operator's choice: **exempt the
    file×pattern pair** (`REFERENCE/my_research_::bodyname|scholar`) · **drop the pattern** · **edit the file**.
    **Self-adjudicated without asking:** a hit whose matching line is instruction or placeholder text in a
    shipped `.claude/skills/*/SKILL.md`, `*.example.*` or `*.template.md` (this skill's pattern-rule paragraph;
    `BUYING POWER` in `portfolio.example.md`) is a false positive by construction — add the file×pattern
    exemption and list it in COVERAGE as `self-exempt: <file>::<pattern> (placeholder text)`. Ask only about
    hits in `REFERENCE/`, `PROMPTS/`, `RUNNERS/*.md`, `TESTS/EXAMPLE_*`. **Default for a `REFERENCE/` hit whose
    matching line is a third-party fact** — another fund's distributor or custodian, an index constituent, a
    body's own name — not the operator's data: offer `exempt <file-regex>::<pattern>`, read the matching line
    aloud, and take a yes; only an explicit *no* leaves it NOT CLEAN. Without a default, one predictable
    third-party mention of a listed broker left a fork NOT OPERATIONAL, every routine's push blocked. Whole-file
    exemptions (`::.`) are refused by the script. **Format of a ✗ line:** `sweep: NOT CLEAN — <count line verbatim>`, then one
    sub-line per hit: `<file>:<line> matches <pattern> — options: exempt <file-regex>::<pattern> · drop · edit`. *Why:* one remaining hit blocks every `git push`,
    i.e. six routines that cannot write back. **A sweep that is not CLEAN is a ✗ on the coverage list, never a
    TBD.** Run it **after the last file is written**, and paste the count verbatim with the checkout path replaced by `.`
    — the path carries the host's account name.
   *Plain words:* routines, adjudicate — see [`GLOSSARY.md`](../../../GLOSSARY.md).

## Finish — the coverage checklist (print it; do not skip it)
**Verify the scaffold:** the `EX-` grep from Group 0b prints nothing; `grep -rl '<pending' LEDGER/ INPUTS/`
prints nothing; the session-start hook shows `x_queue → 0 QUEUED` and `browser_q → <n> QUEUED` where n equals
the rows q.10 and q.13b wrote (0 when neither did) — any other row is a scaffold leak; `git check-ignore`
(q.1b) prints nothing;
`git status` is clean. **Two sweeps:** the first after the last Group J line (its count is this COVERAGE's);
the second after Then-step 3 writes `OPERATOR.md` § Open (its count is the second COVERAGE's) — the
skipped-data-file count may move between them; the shipped-file count may not. The block is printed twice —
here (egress `operator-stated — unobserved`, routines `NOT YET CREATED`) and after Then-step 4: if Then-steps
1–2 ran, egress `observed by smoke run: <rate>` and ids filled; if they were SKIPPED-FOR-EVAL / WOULD CREATE,
the second print's egress line reads `operator-stated — unobserved (smoke run SKIPPED-FOR-EVAL)` and routines
`NOT YET CREATED — WOULD CREATE`, and the one-line "what changed" may legitimately say only that § Open gained
the dated items. Any file line may carry `TBD:`
sub-lines. If a Then-step cannot run in this session, record `SKIPPED-FOR-EVAL — <why>` or `WOULD CREATE —
<why>` as a dated item in `OPERATOR.md` § Open — that is the file for them. The Finish's own writes to § Open
(those items, the blocker line below) are committed as `onboard: finish`.

**Push — the operator's, once, and only now.** Only after the first sweep prints CLEAN **and**
`gh repo view "$(git remote get-url origin)" --json isPrivate -q .isPrivate` prints `true`, the operator pushes, present. In this session:
`LANE2_OK=1 git push origin main # lane2-ok`. From their own terminal: `LANE2_OK=1 git push origin main`
(Group 0b says why the two differ). Then `git fetch -q origin && git log --oneline origin/main..main` must print
nothing, and no error (no `origin/main` is not pushed) — the `pushed:` field of the git tracking line. Sweep not
CLEAN, no remote, or a remote that does not read private → no push; say which. **No remote** (q.1's case, a
local-path origin included) → the first § Open line is exactly this route, in this order (q.2's push-not-yet-verified item is folded into it,
not written separately): `<date> — BLOCKER — not
pushed, no remote: [(0) no account yet: make one on github.com, set the commit email (q.1), commit each group ·] (1) create an empty private repo at <q.2's URL> · (2) git remote set-url origin <URL> (git
remote add origin <URL> if there is no origin) · (3) gh repo view "$(git remote get-url origin)" --json isPrivate -q .isPrivate → true · (4)
scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries
.github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q
origin && git log --oneline origin/main..main → empty`. Without it a no-remote fork was NOT OPERATIONAL by
construction and its remedy was improvised. *Why:* the routines clone the
remote, not this directory — to them an unpushed fork is the bare template, and their first runs halt on missing
inputs. Once that push has landed, every later commit here (`onboard: finish`, the smoke run, the routine ids, the first-week checklist)
carries no Lane 2 file, so it goes with a plain `git push origin main`, and the check is repeated. Then print:

```
COVERAGE
  git tracking             ✓ private fork · INPUTS/*.md, LEDGER/*.md, OPERATOR.md, .leak-patterns committed (check-ignore: none · git status: clean) · pushed: git log origin/main..main prints nothing
                           ✗ not pushed — <n> commits ahead of origin/main[ · no remote yet: <why>]   (NOT OPERATIONAL: the routines clone the remote)
  INPUTS/portfolio.md      ✓ AS_OF <harvest date> · N rows (<k> tickers, <c> cash rows, <s> struck) · constraints: <k> stated · policy: placement · funding · drawdown (+<other rules by name>; a missing one reads 'funding TBD')
                             TBD: <one per line — what would settle each>
  INPUTS/standard.md       ✓ <body> <date> · <n> thresholds w/ numerator + denominator · readings: <one|both> · hierarchy declared · <m> undefined terms (<o> OPEN, <d> DETERMINED, <r> RULED) · each OPEN term with an interim rule
  INPUTS/sources.md        ✓ <n> vendors · <f> fund files · egress: operator-stated (<level>) — unobserved | observed by smoke run: <rate> · mandate: <source> + cadence · outside-min <k>/5 · benchmarks <a>, <b>
  OPERATOR.md              ✓ environment · horizon · signal belief + demotion rule · review: <who>, <cadence> · tooling: browser <y/n>, bulk <platform|none>
                             SEC_USER_AGENT: set on the scheduler environment | not set — runs read balance sheets by hand   (q.30b)
  platform                 ✓ reachable (<n> routines listed, <k> without cron: disabled) | NOT OBSERVED — <why>  (✗ until a live session lists it)
  GitHub Actions           ✓ enabled · brief-notify, routine-scope-guard active · issues on (gh api 'repos/{owner}/{repo}/actions/permissions'; gh workflow list --all; gh api 'repos/{owner}/{repo}' -q .has_issues) | NOT OBSERVED — no remote yet   (✗ while off: B's brief reaches nobody — SETUP.md §3c)
  RUNNERS/routines.json    ✓ <platform> · <model> · 6 crons (UTC) · tz <operator_timezone> · desk_name <name>   | platform: none — run by hand   | NOT YET CREATED   (✗ while desk_name or source is TBD)
  .leak-patterns           ✓ scope private_fork · <n> tickers · <m> names · <e> exemptions (<s> self-exempt) · sweep: CLEAN (<d> data-file hits skipped by scope)
                           ✗ sweep: NOT CLEAN — <count line verbatim>   then one sub-line per hit: <file>:<line> matches <pattern> — options: exempt <file-regex>::<pattern> · drop · edit
                             (self-exempt counts every exemption whose matching line is placeholder or instruction text, whether or not the operator also listed it)
  LEDGER/*.md              ✓ 14 files scaffolded · fictional rows: 0 · pending: 0 · QUEUED: x 0 / browser <n = q.10 + q.13b rows> · certified rows: <k> · UNRATED rows: <n> · operator-stated rows: <m>
  git identity             ✓ <name> <noreply>
  sets                     ✓ SETS: <ids@versions | the DIC fallback mark> · policy: <line | single> · overlays: <ids | none> · lock: <n> entries
  setup_check              ✓ python3 scripts/setup_check.py . → <n>/<n> (its line verbatim)   (✗ on any failed check)
  STATUS: complete | complete except: <…> | NOT OPERATIONAL — <blocker>
  NEXT: (1) one manual W smoke run, non-compounding — its report and run_log row committed and pushed  (2) /routines to create the six on the platform — printed only when the platform is a scheduler; with `platform: none` print (2) run the routine files by hand in Claude Code, W once a week first; in a browser chat, one report at a time (Group H)
```
Then tell the operator the same in plain words, in a few short lines and none of the block's own labels: what is set up, what is
still open and what would settle each, and whether the desk can run yet (the STATUS line).
Every ✗ or `TBD` is a run that will halt or mislead. **Do not report the onboarding complete while one
remains** — report it as *"complete except: …"* with what would settle each. **Five conditions make the fork
NOT OPERATIONAL regardless of everything else, because they stop every routine's write-back or clone:** the
sweep is NOT CLEAN · `git check-ignore` prints anything · `source` is a local path or `<Your Desk>` survives ·
`.leak-patterns` is missing · the fork is not pushed (`git log origin/main..main` prints anything, or there is
no remote). While any holds, STATUS reads `NOT OPERATIONAL — <blocker>`, never "complete except", and the
blocker is the first line of `OPERATOR.md` § Open.

## Then — the first run, the routines, and the first week
Do not hand over a repo that has never run. **If the Finish's push did not land, Then-steps commit only** — a
plain push would carry the unpushed Lane 2 commits and be refused; the § Open BLOCKER covers the push, and the
git-tracking ✗ count is re-printed with each commit.
1. **Smoke run, non-compounding.** `run-executor` has no shell, so first run W4's script pass yourself, every `UNRATED` company in one command: `python3 scripts/sec_balance_sheet_screen.py <tickers> --out-dir ../sheets-<today>` (`SEC_USER_AGENT` not set → skip it and say so).
   Then spawn `run-executor` on `RUNNERS/routine_W.md` with that folder and the report path `TESTS/RUN_W-<today>-onboard.md`. It writes that report and its `run_log.md` row — commit both (`onboard:
   smoke run`) as the first entry of the record, push, and repeat the `pushed:` check. **Your message about it opens as the report does:** `Not checked yet: <names>. Nothing below says they are allowed.`, then each breach found; first run `python3 scripts/audit_count.py --check <report>`: an `UNSAID` line names a company the report hides, so correct its first line; a `DIFFERS` line is told to the operator as a wrong audit line. It does **not** write
   `last_run.md`, `signals.md` or any Lane 2 file and opens no PR; that is what non-compounding means. Read the
   audit line with the operator: sourced-rate ≥70%, E-count equals distinct URLs, typed N/As present. **A confident table with few fetches is
   the failure this system exists to prevent** — if that is what came back, the environment is wrong (egress,
   usually), not the prompt. Tick the egress boxes from this result.
2. **Create the routines** (Group H's first answer decides whether this step runs). `/routines` recreate, from `routines.json`; it writes each new `id` back into the
   file, commits `onboard: routine ids` and pushes — repeat the `pushed:` check. Read back each `next_run_at`
   against a clock and show the operator. Confirm none was granted a scheduling tool or kept a connector beyond `mcp_connections` (create attaches
   every connector on the account).
3. **Write the first-week checklist into `OPERATOR.md` § Open**, replacing the italic placeholder line
   `(the first-week checklist is written here …)` — left in, it tells the next reader the checklist is still
   owed. Date it from the crons in `routines.json` assuming the routines were created at step 2 today, only when a scheduler exists; with `platform: none` write each as `<when you run it by hand>`; if step 2
   could not run, write each as `<first <cron> after creation>` and say so — never an undated item. Commit it as
   `onboard: first-week checklist` (not `onboard: finish` — two identical messages hide which write is which)
   and push. The items:
   - after the first scheduled W: read `TESTS/RUN_W-*.md` end to end once, and `pending_prs`
   - the first brief (B, at its cron after that W): `DIGEST/<date>.md` landed and its issue reached the operator's
     email or phone — from then on, a week with no brief means the system broke
   - the first Lane 2 PR: review with `/review-lane2` — this is the habit the system depends on
   - the first Wednesday: confirm X logged `queue empty` rather than inventing work
   - **before the first Q** (date from `routines.json`): an M must have written `REFERENCE/lookthrough_*.md`,
     or Q1 has no effective exposure to start from — if the first M has not fired by then, say so in § Open
     rather than firing M by hand (with a scheduler, only Q and B may be fired by hand; with `platform: none` every run is)
   - after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` — a report is the first file
     that can carry a watched ticker the patterns do not yet list
   - two weeks in: `/cold-audit`
4. Re-run `scripts/harness-selftest.sh` one last time (skip it when the first run has finished and no file in `scripts/` or `.claude/` has changed
   since: its result stands) and print `COVERAGE` again. **Its STATUS line decides**
   whether the onboarding is complete — reaching this step does not.
