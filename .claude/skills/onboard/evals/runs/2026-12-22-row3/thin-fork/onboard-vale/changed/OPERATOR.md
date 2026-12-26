# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: <date>.

## Environment (Group 0)
- TODAY: 2026-10-14 (operator local calendar date, America/Denver) · run_id of this setup: ONBOARD-2026-10-14
- selftest: scripts/harness-selftest.sh, 2026-10-14 — stopped at this session's 10-minute background limit inside "scripts (offline)", before the headless section: 529 ✓ · 14 ✗ so far. Prerequisites ✓ (bash, git, python3, gh authenticated, no-reply commit email, settings.json parses, every hook executable, pre-push hook present); every hook block/allow case ✓ except one leak-guard case ("the template itself, a word-ticker held, private fork → CLEAN"). The other 13 ✗ are shipped-tree defects of this checkout, not this host: eval files absent (terms_check.py, newcomer.py, newcomer_score.py, test_headless.py, test_browser.py), the shipped profiles lack q.2a and q.15c (profile_check, e2e_check), new_module 12/19, glossary_check 16/18 and 63 problems. Not fixed at onboarding: each is a template change (§ Open).
- platform: reachability NOT OBSERVED — this session has no scheduler tool (no RemoteTrigger or list call available); not an answer, on the coverage list
- browser tool in this session: none in this session's tool list (judged from the tool list, not exercised) — the host's, not the operator's (that is § Tooling `BROWSER:`)
- check-ignore (before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — the routines' clone would not contain them; q.1b removes the template-only ignore block
- timezone: America/Denver (asked at Group 0, operator-stated 2026-10-14) · egress: operator does not know whether the routines' sandbox has an egress allowlist (asked 2026-10-14) — unobserved until the smoke run's sourced-rate
- stated: run chat, http_fetch, shell, repo_write (q.26 Claude Code cloud routines with the tools in `RUNNERS/routines.json`; q.29 no browser — `browser` is not on this line; claude_hooks, subagents, workflow, scheduler, repo_actions: not stated). `modules.lock.json` grants no module (none added at onboarding); no browser module and no browser-queue drain.

## Goals (Group A, q.2a)
- GOALS: TBD — operator names one or more of research only · screening · investment cases · decision support (asked 2026-10-14; "I don't know / no preference")
- PRIVATE: TBD — operator names what must stay private beyond the holdings themselves (asked 2026-10-14; no answer). The fork is private by the operator's choice (q.1b, 2026-10-14).

## Philosophy (Group G)
- HORIZON: decades (operator-stated 2026-10-14)
- SIGNAL BELIEF: none — the operator does not believe some signal leads price (q.23 2026-10-14) · DEMOTION RULE: not applicable — no signal belief (also written in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: drop (operator-stated 2026-10-14)
- HOUSE RULES: none stated beyond § Standing constraints (the optional example house rule was not adopted)

## Review (q.28)
- WHO: the operator, personally · CADENCE: weekly, every Sunday (operator-stated 2026-10-14) · HOW: `/review-lane2`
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
- BRIEF FIRES: Saturdays 16:43 UTC (09:43 MST / 10:43 MDT), from `RUNNERS/routines.json` B — moved from Monday to the day before the Sunday review, operator said yes 2026-10-14 · MENTIONS: rvale-desk (the repository owner) · READ ON: TBD — operator says email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no channel test has arrived (no remote yet)

## Cadence (Group H)
- see `RUNNERS/routines.json` (platform: Claude Code cloud routines; default crons W Mon · X Wed · D 15th · M 1st+16th · Q 5th of quarter months; B Saturday) · operator timezone: America/Denver · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none — the operator has no browser-driving setup (q.29 2026-10-14); `LEDGER/browser_queue.md` rows wait for a human with a browser; no logged-in sources were asked for, so none is lost
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator did not say it is set, q.30b 2026-10-14)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Rules a run must never break:
- (shipped) Every number comes from a fetch made in this run, with an E-id and a verbatim quote — or it is a typed `N/A·<REASON>`; never from memory.
- (shipped) Four instruments per pass, never sixteen.
- (shipped) A table of honest N/As is a successful run; an invented number is a failed run.
- (shipped) Evidence goes to `main`; decisions go to a pull request.
- (shipped) A run never schedules anything (§B12).
- (operator, 2026-10-14) **Never propose a trade in the Vanguard Rollover IRA** — the operator is consolidating it.

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/rvale-desk/vale-desk · (2) git remote set-url origin https://github.com/rvale-desk/vale-desk (git remote add origin https://github.com/rvale-desk/vale-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-10-14 — BLOCKER — leak sweep NOT CLEAN: `scripts/leak-sweep.sh` → 33 hit(s), every one a held or watched ticker in the operator's own data files (INPUTS/portfolio.md 11, INPUTS/sources.md 4, INPUTS/standard.md 5, LEDGER/last_run.md 5, LEDGER/screen_ledger.md 7, LEDGER/watchlist.md 1), because `.leak-patterns` `[scope]` is `private_fork: false` (/onboard q.32 writes it so the whole tree is swept). Per hit: exempt `<file-regex>::<pattern>` · drop · edit — the operator's choice, not yet given. Under `private_fork: true` a private fork's data files are not swept and these would be scope skips; the operator decides which.
- 2026-10-14 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1: run-executor on RUNNERS/routine_W.md → TESTS/RUN_W-2026-10-14-onboard.md): the operator asked not to run it in this session (no platform); the egress boxes in INPUTS/sources.md stay unticked until it runs
- 2026-10-14 — WOULD CREATE — the six routines (Then-step 2: /routines recreate from RUNNERS/routines.json): no scheduler tool in this session and the operator asked to skip it; ids stay `<set by /routines on creation>`
- 2026-10-14 — platform reachability NOT OBSERVED — no scheduler list call in this session; list the routines once from a live session (any with no cron is a self-spawned reminder: disable it)
- 2026-10-14 — TBD (setup), each with what would settle it:
  - OPERATOR.md GOALS / PRIVATE — the operator names the desk's goals and what must stay private
  - INPUTS/portfolio.md prices, values, Wt %, Unrl %, TOTAL VALUE, account values — the next harvest (the paste carried shares and cost only)
  - INPUTS/portfolio.md Vanguard Rollover IRA cash and BUYING POWER — the source header at the next harvest
  - INPUTS/portfolio.md harvest time of day and KNOWN PITFALLS — the operator states them at the next harvest
  - INPUTS/portfolio.md § Constraints: interest-bearing cash programs (the Schwab Brokerage sweep pays interest) — the operator says allowed or forbidden; share classes — the operator states any rule
  - INPUTS/portfolio.md § Constraints: the share-lending setting read once per account (Schwab Brokerage, Schwab Roth IRA, Vanguard Rollover IRA) — standing rule: off
  - INPUTS/portfolio.md § Standing policy: how ESGV, held in two accounts, is consolidated — the operator states it
  - INPUTS/standard.md On breach for tests 1 and 2 — the operator states exclude, exclude until a re-check, or admit with an adjustment
  - INPUTS/standard.md SUSA index — M3 reads it from the issuer's page (E-id)
  - INPUTS/sources.md ESGV and SUSA holdings-file URL, format, expected rows — read from the issuer pages once
  - INPUTS/sources.md egress LEVEL — the operator learns the sandbox's egress level, or the smoke run's sourced-rate observes it
  - INPUTS/sources.md § Mandate CADENCE for SEC full-text search and Climate Bonds Initiative reports — count one week's issues
  - LEDGER/watchlist.md ICLN trigger — the operator names a number, a date or an event; VEA revisit condition — the operator names it
  - RUNNERS/routines.json model — /routines resolves the platform-default Opus id at creation; environment_id — the platform's id once the environment exists; environment_network — the operator states the egress level (shipped recommendation: Full)
  - OPERATOR.md § Notification READ ON — the operator says email, phone or web
- 2026-10-14 — the harness selftest's ✗ lines are shipped-tree defects in this checkout, not host failures (§ Environment): settled by updating the template (missing eval files; profiles lacking q.2a and q.15c), not at onboarding
- First-week checklist (2026-10-14). The routines were not created (Then-step 2: WOULD CREATE), so each date is the first cron after creation, from `RUNNERS/routines.json`:
  - <first 17 12 * * 1 after creation> (the first scheduled W, Mon 12:17 UTC): read `TESTS/RUN_W-*.md` end to end once, and `pending_prs`
  - <first 43 16 * * 6 after creation> (the first brief, B, Sat 16:43 UTC, after that W): `DIGEST/<date>.md` landed and its issue reached the operator's email or phone — from then on, a week with no brief means the system broke
  - the first Lane 2 PR: review with `/review-lane2` — this is the habit the system depends on
  - <first 29 12 * * 3 after creation> (the first Wednesday X, 12:29 UTC): confirm X logged `queue empty` rather than inventing work
  - before <first 3 14 5 1,4,7,10 * after creation> (the first Q): an M (<first 13 13 1,16 * * after creation>) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from — if the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired by hand)
  - after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` — a report is the first file that can carry a watched ticker the patterns do not yet list
  - two weeks after the first W: `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-10-14 — determine Q1, Q3, Q4 by the declared hierarchy — open since prior work (Q1, date not stated; Q3 and Q4 since onboarding 2026-10-14) — `INPUTS/standard.md` § Undefined terms
