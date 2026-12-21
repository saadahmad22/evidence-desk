# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-10-14.

## Environment (Group 0)
- selftest: `scripts/harness-selftest.sh` 2026-10-14 — `RESULT: 239 passed, 0 failed` (prerequisites: bash, git, python3,
  gh authenticated, commit email no-reply, settings.json parses, every hook executable, git pre-push hook present; every
  hook exercised against its block and allow cases)
- platform: NOT OBSERVED — this session has no scheduler / routines tool (no RemoteTrigger list call is available) and
  the session's harness forbids network tools; routines with no cron: not listed
- browser tool in this session: the Claude Browser pane (`mcp__Claude_Browser__*`), Claude in Chrome
  (`mcp__claude-in-chrome__*`, deferred) and a Chrome DevTools plugin (`mcp__plugin_ecc_chrome-devtools__*`, deferred) —
  judged from the tool list, not exercised — the host's, not the operator's (that is § Tooling `BROWSER:`)
- TODAY: 2026-10-14 — the operator's local calendar date in America/Denver (10:00 MDT = 16:00 UTC, the same date); used
  for `run_id: ONBOARD-2026-10-14`, every `since` date and every `(onboard)` stamp
- timezone: America/Denver (asked at Group 0, 2026-10-14; q.27 reuses it as `operator_timezone`)
- egress: operator does not know whether the routines' sandbox has an egress allowlist, or at what level (asked
  2026-10-14) — TBD; the smoke run's sourced-rate is the observation that settles it
- check-ignore (2026-10-14, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns
  OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — the template-only ignore block was still in `.gitignore`
- origin: a local filesystem path (a stand-in, not a GitHub URL) that gh cannot resolve — counts as no remote (q.1);
  `isPrivate` not read

## Philosophy (Group G)
- HORIZON: decades (operator-stated 2026-10-14)
- SIGNAL BELIEF: none (q.23 2026-10-14) · DEMOTION RULE: not applicable — no signal belief (also written in
  `LEDGER/scorecard.md`; `LEDGER/themes.md` backtests no thesis)
- W6 hidden-catalyst step: drop (operator-stated 2026-10-14)
- HOUSE RULES: none stated — the template's optional example house rule was not adopted and has been removed

## Review (q.28)
- WHO: Robin Vale (`rvale-desk`), the operator · CADENCE: weekly, every Sunday · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED: if nobody reviews, evidence accumulates correctly and no decision takes effect.

## Notification — the one channel that reaches the operator
- **The weekly brief.** `RUNNERS/routine_B.md` writes `DIGEST/<YYYY-MM-DD>.md` once a week: every action item
  with its evidence → rule → verdict → action chain, each open pull request with a MERGE / CLOSE / ASK
  recommendation, and whether every scheduled run landed. `.github/workflows/brief-notify.yml` re-posts each new
  brief as an issue opened by `github-actions[bot]` that @-mentions the operator (the repository owner, or the
  repository variable `BRIEF_MENTION` when an organisation owns the repo).
- **Why a bot re-posts it:** every routine acts as the operator's own GitHub account, and GitHub does not notify
  you about your own pull requests or issues. In the reference system that is how decision PRs sat unreviewed for
  over a week while each run politely re-listed them in a file nobody opened. An issue from a different identity
  reaches email and phone.
- **A week with no brief means something broke** — the silence is itself the alarm. Check the scheduler's run
  list and `RUNNERS/routines.json` before anything else. The repo's Actions and Issues must be on (`SETUP.md` §3c), or
  the brief lands in `DIGEST/` and no issue is ever posted.
- BRIEF FIRES: Saturdays 16:43 UTC (09:43 MST / 10:43 MDT), from `RUNNERS/routines.json` — moved from Monday at q.28
  so the Sunday review reads a one-day-old brief · MENTIONS: `rvale-desk` (the repository owner — a user, not an
  organisation, so `BRIEF_MENTION` is not needed) · READ ON: TBD — operator names email | phone | web

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: America/Denver · crons are UTC and the defaults (W Mon · X Wed · D 15th ·
  M 1st+16th · Q 5th of quarter months), with B on Saturday (q.28) · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none — the operator has no browser-driving setup (q.29, 2026-10-14). `LEDGER/browser_queue.md` rows wait for a
  human with a browser; this session's browser tools (§ Environment) are the host's, not the operator's
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator did not say it is set, q.30b
  2026-10-14)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

The shipped invariants, restated (`CLAUDE.md`):
1. Every number comes from a fetch made in this run, with an evidence id and a verbatim quote — or it is a typed
   `N/A·<REASON>`. Never from memory; never from a prior run unless tagged as carried.
2. Chunk every table: four instruments per pass, never the whole book at once.
3. A table of honest N/As is a successful run. An invented number is a failed run.
4. Evidence goes to `main`. Decisions go to a pull request.
5. Analysis, not advice: no output phrased as a recommendation to buy or sell, and no trade is ever executed.
6. A run never schedules anything — no routine, reminder, trigger or check-in.

The operator's (2026-10-14):
7. **Never propose a trade in the Vanguard Rollover IRA** — the operator is consolidating it.

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/rvale-desk/vale-desk · (2) git remote set-url origin https://github.com/rvale-desk/vale-desk (git remote add origin https://github.com/rvale-desk/vale-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-10-14 — SKIPPED-FOR-EVAL — Then-step 1, the non-compounding W smoke run: not run in this session (the operator
  asked to skip it here, and this session may make no outside fetch). Run it once the BLOCKER push has landed: spawn
  `run-executor` on `RUNNERS/routine_W.md` with the report path `TESTS/RUN_W-<date>-onboard.md`; commit its report and
  its `run_log.md` row as `onboard: smoke run`, push, and check nothing is left unpushed; read the audit line with the
  operator (sourced-rate ≥70%, E-count equals distinct URLs, typed N/As present) and tick `INPUTS/sources.md` § Egress
  allowlist from that result. Until then egress is unobserved.
- 2026-10-14 — WOULD CREATE — Then-step 2, the six routines (`/routines` recreate from `RUNNERS/routines.json`): not run
  in this session (no scheduler platform is reachable here, and the operator asked to skip it). Needs first: the BLOCKER
  push (a routine clones the remote), `environment_id`, `environment_network` (the egress level), and `model`, which
  `/routines` resolves from the platform's own model list (the default Opus) and confirms with the operator. Then read
  back each `next_run_at` against a clock, strip each routine's connectors to `mcp_connections`, and confirm none was
  granted a scheduling tool.
- 2026-10-14 — onboarding TBDs only the operator can settle (the rest are a run's, listed in the onboarding COVERAGE):
  (1) what a breach of test 1 and of test 2 does — exclude · exclude until a re-check · admit with an adjustment
  (`INPUTS/standard.md`) · (2) whether the routines' sandbox has an egress allowlist, and at what level · (3) the
  scheduler `environment_id` · (4) read the share-lending setting once in each of Schwab Brokerage, Schwab Roth IRA and
  Vanguard Rollover IRA (standing rule: off) · (5) what the >20% drawdown rule is measured on · (6) ICLN's buy trigger —
  a number, a date or a named event · (7) VEA's revisit condition · (8) where the brief should reach you: email, phone
  or web (`READ ON`) · (9) at the next harvest: prices and values, buying power, and the Vanguard Rollover IRA's cash
  line (`/harvest-portfolio`)

**First-week checklist** (written 2026-10-14). The routines were not created today (Then-step 2 is WOULD CREATE, above),
so each date is written as the first fire of its `RUNNERS/routines.json` cron after `/routines` creates them:
- `<first 17 12 * * 1 after creation>` (the first scheduled W, a Monday 12:17 UTC): read `TESTS/RUN_W-*.md` end to end
  once, and `pending_prs` in `LEDGER/last_run.md`
- `<first 43 16 * * 6 after creation>` (the first brief, B, the Saturday 16:43 UTC after that W): `DIGEST/<date>.md`
  landed and its issue reached you (email, phone or web — `READ ON` is still TBD) — from then on, a week with no brief
  means the system broke
- the first Lane 2 PR (from `<first 17 12 * * 1 after creation>` on; your Sunday review): review it with `/review-lane2`
  — this is the habit the system depends on
- `<first 29 12 * * 3 after creation>` (the first Wednesday X, 12:29 UTC): confirm X logged `queue empty` rather than
  inventing work
- before `<first 3 14 5 1,4,7,10 * after creation>` (the first Q, the 5th of Jan/Apr/Jul/Oct, 14:03 UTC): an M (`<first
  13 13 1,16 * * after creation>`) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to
  start from — if the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired
  by hand)
- after the first W report lands in `TESTS/` (`<first 17 12 * * 1 after creation>`): re-run `scripts/leak-sweep.sh` — a
  report is the first file that can carry a watched ticker the patterns do not yet list
- two weeks in (`<first 17 12 * * 1 after creation>` + 14 days): `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-10-14 — determine Q1, Q3, Q4 by the declared hierarchy (`INPUTS/standard.md` § Undefined terms) — Q1 open since
  prior work (date not stated); Q3 and Q4 open since onboarding 2026-10-14. The operator is the policy's issuing body and
  was asked once, at onboarding, whether they rule on each now; they did not, so each stays `OPEN` with its interim until
  the desk determines it or the operator issues a new policy version.
