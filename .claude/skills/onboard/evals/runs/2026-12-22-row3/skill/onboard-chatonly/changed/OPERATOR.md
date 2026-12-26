# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26 (onboard).

## Environment (Group 0)
- selftest: 2026-11-26 `scripts/harness-selftest.sh` → RESULT: 751 passed, 31 failed. Every prerequisite (bash, git, gh authenticated,
  no-reply commit email, settings.json parses, every hook executable, git pre-push hook present) and every hook's block and allow
  cases ✓ — the hooks fire. The 31 ✗ are all in the offline scripts/modules section and are the shipped tree's, not this machine's:
  this copy has no `scripts/skill-evals/` and no `.claude/skills/*/evals/` (terms_check, newcomer, evalkit, test_browser,
  render_transcript, verifier-eval, and 16 module_check proofs that run them; profile_check and e2e_check on the shipped profiles;
  new_module.py 12/19), plus the template self-sweep with a word-ticker held: 3 identifier hits `scripts/leak-template-exempt`
  does not list (LESSONS.md, TODO.md, criteria/sets/bbi-sase/0.1.0/blocks.json). Not fixable by onboarding (ship-owned files);
  on the coverage list · platform: reachable by a read-only list call
  (this eval's stand-in for the RemoteTrigger tool) — 0 routines listed, 0 without a cron, nothing to disable · browser tool in this session:
  none (none in this session's tool list; not exercised) — the host's, not the operator's (that is § Tooling `BROWSER:`)
- TODAY: 2026-11-26 (operator local, America/New_York, 10:00) — run_id ONBOARD-2026-11-26; every `since` date and `(onboard)` stamp uses it
- timezone: America/New_York (asked at Group 0, 2026-11-26) · egress: Full — operator-stated 2026-11-26, unobserved (the smoke run's sourced-rate is the observation)
- check-ignore (Group 0, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md DIGEST/2000-01-01.md`
  printed all five paths — the template's ignore block; q.1b deleted it the same day and the check now prints nothing
- origin: a local path (this clone's stand-in for the operator's GitHub repo) — `gh` cannot resolve it, so `isPrivate` is not observed;
  the operator states the fork is private (q.1b)
- stated: run chat (q.26, q.29; `modules.lock.json` grants nothing that is not on this line)
  — the operator, 2026-11-26: one chat, by hand; no shell, no browser, no scheduler, no Claude hooks at run time. http_fetch and
  repo_write not stated: TBD — operator says whether the chat can fetch pages and push (without a fetch every number is a typed N/A).
  With one chat only, its passes are drafts; shell evals and hook tests are not run on the run host — never "passed" there.

## Goals (Group A, q.2a)
- GOALS: TBD — operator names one or more of: research only · screening · investment cases · decision support (asked 2026-11-26; "I don't know / no preference")
- PRIVATE: TBD — operator names what must stay private beyond the holdings themselves (asked 2026-11-26; "I don't know / no preference")

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — "I believe in signals" (operator-stated 2026-11-26); which signal leads price: TBD — operator names it (the thesis `LEDGER/themes.md` backtests) · DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running — also written in `LEDGER/scorecard.md`
- W6 hidden-catalyst step: keep ("keep every step", 2026-11-26)
- HOUSE RULES: none stated (2026-11-26)

## Review (q.28)
- WHO: Pat Linde, the operator (q.28, 2026-11-26) · CADENCE: weekly, Saturday mornings · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED: if nobody reviews, evidence accumulates correctly and no decision takes effect.

## Notification — the one channel that reaches the operator
- **The weekly brief.** `RUNNERS/routine_B.md` writes `DIGEST/<YYYY-MM-DD>.md` once a week: every action item
  with its evidence → rule → verdict → action chain, each open pull request with a MERGE / CLOSE / ASK
  recommendation, and whether every scheduled run landed. `.github/workflows/brief-notify.yml` posts each new
  brief as an issue opened by `github-actions[bot]` that @-mentions the operator (the repository owner, or the
  repository variable `BRIEF_MENTION` when an organisation owns the repo). The issue carries the `summary`
  (counts, dates, which routines ran, the link; no instrument, holding or amount) unless `RUNNERS/notify.json` sets
  another mode; the whole brief stays behind the link. Under the `quick` profile each S report posts the same way.
- **Why a bot re-posts it:** every routine acts as the operator's own GitHub account, and GitHub does not notify
  you about your own pull requests or issues. In the reference system that is how decision PRs sat unreviewed for
  over a week while each run politely re-listed them in a file nobody opened. An issue from a different identity
  reaches email and phone.
- **A week with no brief means something broke** — the silence is itself the alarm. Check the scheduler's run
  list and `RUNNERS/routines.json` before anything else. The repo's Actions and Issues must be on (`SETUP.md` §3c), or
  the brief lands in `DIGEST/` and no issue is ever posted.
- BRIEF FIRES: Mondays 16:43 UTC (11:43 EST / 12:43 EDT), B's default — run by hand, since platform: none (q.28, 2026-11-26: a Saturday brief before the
  Saturday-morning review was proposed; no yes, so the default stands) · MENTIONS: plinde-desk (the repository owner, from q.2's URL) ·
  READ ON: not asked — q.27 skipped (platform: none)
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: none yet — no brief has been posted

## Cadence (Group H)
- platform: none — the runs happen in one chat, by hand, when the operator opens it (q.26, 2026-11-26); the cadences in `RUNNERS/routines.json` say when to run each by hand · operator timezone: America/New_York · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none (operator-stated 2026-11-26) — no browser module and no browser-queue drain; no logged-in source was named, so none is lost
- BULK PLATFORM: none — bulk work uses subagents and costs more (operator-stated 2026-11-26)   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; operator: no preference, 2026-11-26)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Rules only — beliefs are in § Philosophy.
The shipped invariants, restated (`CLAUDE.md`):
1. Every number comes from a fetch made in this run, with an E-id and a verbatim quote — or it is a typed `N/A·<REASON>`; never from memory.
2. Four instruments per pass, never sixteen.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything (§B12).
The operator's (q.25, 2026-11-26):
6. Never trade in the IBKR taxable account except to invest its cash.

## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/plinde-desk/plinde-desk · (2) git remote set-url origin https://github.com/plinde-desk/plinde-desk (git remote add origin https://github.com/plinde-desk/plinde-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-11-26 — SKIPPED-FOR-EVAL — Then-step 1, the non-compounding W smoke run (`run-executor` on `RUNNERS/routine_W.md` → `TESTS/RUN_W-<date>-onboard.md` and its `run_log.md` row): not run in this session — the operator asked to skip it here (no platform), and the fork is not pushed. Run it by hand in your chat after the push; its sourced-rate (≥70%, E-count = distinct URLs, typed N/As present) is the observation that ticks `INPUTS/sources.md` § Egress allowlist.
- 2026-11-26 — Then-step 2 (create the routines): not run, by design — `platform: none` (q.26). No routine is created and `/routines` is never called; you run each routine file by hand in your chat on the cadences in `RUNNERS/routines.json`.
- 2026-11-26 — the run host: say whether your chat can fetch web pages (http_fetch) and push to this repo (repo_write). Without a fetch every number is a typed N/A; without a push a by-hand run's report and ledger writes must be committed from a machine that can.
- 2026-11-26 — at the next harvest (each positions page, every two weeks): price, value and the page's own header count for every row, and BUYING POWER — today every price-derived cell is `TBD — next harvest`.
- 2026-11-26 — read the share-lending setting once on each account (Merrill taxable, Merrill Trad IRA, IBKR taxable; standing rule: off) and write what you saw in `INPUTS/portfolio.md` § Constraints. IBKR: re-check the cash-interest line whenever that account's cash nears $10,000.
- 2026-11-26 — AMANX (a fund) sits in Merrill taxable while your placement rule puts funds in the IRA: say whether and how it moves (`INPUTS/portfolio.md` § Standing policy).
- 2026-11-26 — the certifier of AMANX and AMAGX: you named Saturna's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq; prospectus 2026-03-28); REFERENCE names Amanie Advisors. Read the prospectus's Shariah section and correct the cell in `INPUTS/standard.md` § Certified instruments.
- 2026-11-26 — name AMDWX's buy trigger (a number, a date or an event) and ACWI's revisit condition (`LEDGER/watchlist.md`); name the signal you believe leads price (`LEDGER/themes.md`); state GOALS and PRIVATE (§ Goals).

**First-week checklist** (written 2026-11-26 by /onboard Then-step 3; `platform: none`, so each is dated by when you run it by hand):
- <when you run it by hand> — after the first W: read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
- <when you run it by hand> — the first brief (B, after that W): `DIGEST/<date>.md` landed and its issue reached your email or phone — from then on, a week with no brief means the system broke
- <when you run it by hand> — the first Lane 2 PR: review it with `/review-lane2` (your Saturday-morning review) — this is the habit the system depends on
- <when you run it by hand> — the first X (Wednesday's slot): confirm X logged `queue empty` rather than inventing work
- <when you run it by hand> — before the first Q (5th of Jan/Apr/Jul/Oct): an M must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from — if no M has run by then, say so here rather than firing M out of turn (only Q and B may be fired by hand off their cadence)
- <when you run it by hand> — after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` — a report is the first file that can carry a watched ticker the patterns do not yet list
- <when you run it by hand> — two weeks in: `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-11-26 — determine DIC-Q1..DIC-Q10 by the declared hierarchy (dic-screen@0.1.0's own; `INPUTS/standard.md` § Undefined terms) — open since: date not stated (package terms; carried into this fork at onboarding 2026-11-26). The operator's own written reading supersedes a determination (q.8); asked once per term on 2026-11-26, no ruling given.
