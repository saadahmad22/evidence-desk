# OPERATOR.md — the operator's own file
**Committed in this private fork** (`/onboard` Group A q.1b). Everything an agent needs to know about the
operator that is not derivable from the code or the ledger lives here — not in an assistant's memory, where it
goes stale silently. Last reviewed: 2026-10-14 (onboard).

## Environment (Group 0)
- TODAY: 2026-10-14 — the operator's local calendar date (America/Denver), resolved once at onboarding; used for
  `run_id: ONBOARD-2026-10-14`, every `since` date and every `(onboard)` stamp.
- selftest: `scripts/harness-selftest.sh` 2026-10-14 — RESULT: 240 passed, 0 failed; one ⚠ (no `.leak-patterns` on
  this checkout yet — every push blocked until Group J) · platform reachability: NOT OBSERVED — this session's
  harness (an eval sandbox) forbids RemoteTrigger and offers no scheduler tool, so no list call was made; routines
  with no cron: not observed · browser tool in this session: Claude_Browser (the harness's built-in browser pane:
  navigate / computer / read_page) is in the tool list, and claude-in-chrome and chrome-devtools appear as deferred
  tools — judged from the tool list, not exercised — the host's, not the operator's (that is § Tooling `BROWSER:`)
- check-ignore (2026-10-14, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns
  OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — the template's ignore block was still in place, so a
  routine's clone would have held none of them; Group A q.1b deletes it.
- timezone: America/Denver (asked at Group 0; q.27 reuses it as `operator_timezone`) · egress: TBD — the operator
  does not know whether the routines' sandbox has an egress allowlist, or at what level (operator-stated
  2026-10-14); unobserved — the smoke run's sourced-rate is the observation

## Philosophy (Group G)
Beliefs, not rules (rules are § Standing constraints). Operator-stated 2026-10-14.
- HORIZON: decades
- SIGNAL BELIEF: none — the operator does not believe some signal leads price · DEMOTION RULE: not applicable — no
  signal belief (q.23 2026-10-14); `LEDGER/scorecard.md` § Decision rule says the same, and `LEDGER/themes.md` records
  `Thesis being backtested: none`
- W6 hidden-catalyst step: **drop** — W skips W6 for this operator
- HOUSE RULES: none of the operator's own beyond § Standing constraints (the optional example house rule shipped here
  was not adopted, and is deleted)

## Review (q.28)
- WHO: Robin Vale (the operator, `rvale-desk`) · CADENCE: weekly, every Sunday · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED (said out loud at onboarding, 2026-10-14): if nobody reviews, evidence accumulates correctly
  and no decision takes effect. B's brief moves to Saturday so a Sunday review reads a one-day-old brief, not a
  six-day-old one (operator said yes, 2026-10-14).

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
- BRIEF FIRES: Saturdays 16:43 UTC (09:43 MST / 10:43 MDT), from `RUNNERS/routines.json` · MENTIONS: `rvale-desk` —
  the repository owner (a personal account, so `BRIEF_MENTION` is not needed) · READ ON: TBD — the operator states
  email, phone or web

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: America/Denver · fire days: the defaults (W Mon · X Wed · D 15th ·
  M 1st + 16th · Q 5th of Jan/Apr/Jul/Oct), crons in UTC; B moved to Saturday (q.28) · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none — the operator has no browser-driving setup (operator-stated 2026-10-14). `LEDGER/browser_queue.md` rows
  are drained by the operator by hand in their own browser, or wait. (The harness browser noted in § Environment is
  this host's, not the operator's.)
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator did not say it is set,
  2026-10-14)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed. `www.sec.gov` and
  `data.sec.gov` keep their `INPUTS/sources.md` rows and allowlist boxes either way

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Rules a run must never break — the shipped
invariants first, then the operator's own.
1. Every number comes from a fetch made in this run, with an evidence id and a verbatim quote — or it is a typed
   `N/A·<REASON>`. Never from memory; never from a prior run unless tagged as carried.
2. Chunk every table: four instruments per pass, never the whole book at once.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything, and produces analysis, not advice — it executes no trade.
6. **Never propose a trade in the Vanguard Rollover IRA** — the operator is consolidating that account
   (operator-stated 2026-10-14). A ticket rule: `INPUTS/portfolio.md` § Constraints › Standing policy points here.

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/rvale-desk/vale-desk · (2) git remote set-url origin https://github.com/rvale-desk/vale-desk (git remote add origin https://github.com/rvale-desk/vale-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-10-14 — SKIPPED-FOR-EVAL — Then-step 1, the non-compounding W smoke run (`run-executor` on `RUNNERS/routine_W.md`,
  report `TESTS/RUN_W-2026-10-14-onboard.md` plus its `run_log.md` row): you asked to skip it in this session, and this
  session has no web access for a run's fetches. Run it once the fork is pushed; its sourced-rate is what ticks the
  `INPUTS/sources.md` § Egress allowlist boxes and settles the egress level.
- 2026-10-14 — WOULD CREATE — Then-step 2, `/routines` recreate from `RUNNERS/routines.json` (the six: W X D M Q B): no
  scheduler tool in this session, and you asked to skip it. Before it can run: the BLOCKER above (the routines clone the
  remote), `model` resolved from the platform's own list (`TBD — platform default Opus`), and `environment_id` named.
- 2026-10-14 — onboarding TBDs only you can settle (each is also on the COVERAGE list):
  - what a breach of test 1 (debt / market cap) and of test 2 (excluded revenue) does — exclude, exclude until a
    re-check, or admit with an adjustment (`INPUTS/standard.md` § Quantitative thresholds, `On breach`)
  - the page a run reads the MSCI ESG rating from (`INPUTS/standard.md` `CROSS-CHECK:` URL)
  - read the share-lending setting once in each account: Schwab Brokerage, Schwab Roth IRA, Vanguard Rollover IRA
    (standing rule: off)
  - placement rules, if any; whether ESGV may sit in two accounts and how a duplicate is consolidated; what the 20%
    drawdown is measured on (`INPUTS/portfolio.md` § Constraints › Standing policy)
  - a trigger for ICLN (a number, a date or a named event), and the condition that would revisit VEA
    (`LEDGER/watchlist.md` — a Lane 2 file, so the change goes by pull request)
  - the routines' sandbox egress level, the platform `environment_id`, and where you read the brief (email, phone or web)
  - at the next harvest: prices and values (TOTAL VALUE, Wt %, Unrl %), BUYING POWER, the Vanguard Rollover IRA cash
    line, and each lot's purchase date (the short-term-gain rule needs it)
- 2026-10-14 — FIRST-WEEK CHECKLIST (written by /onboard Then-step 3). The routines were not created in this session
  (WOULD CREATE above), so each date is written `<first <cron> after creation>` from the crons in `RUNNERS/routines.json`
  (UTC; America/Denver in brackets), not a calendar date:
  - `<first 17 12 * * 1 after creation>` (a Monday, 12:17 UTC / 05:17 MST · 06:17 MDT) — after the first scheduled W:
    read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
  - `<first 43 16 * * 6 after creation>`, after that W (a Saturday, 16:43 UTC / 09:43 MST · 10:43 MDT) — the first
    brief: `DIGEST/<date>.md` landed and its issue reached you (email, phone or web — still TBD above). From then on, a
    week with no brief means the system broke
  - the Sunday after that brief — the first Lane 2 PR: review it with `/review-lane2`; this is the habit the system
    depends on
  - `<first 29 12 * * 3 after creation>` (a Wednesday, 12:29 UTC / 05:29 MST · 06:29 MDT) — the first X: confirm it
    logged `queue empty` rather than inventing work
  - before `<first 3 14 5 1,4,7,10 * after creation>` (the first Q, the 5th of Jan/Apr/Jul/Oct, 14:03 UTC / 07:03 MST ·
    08:03 MDT): an M (`<first 13 13 1,16 * * after creation>`) must have written `REFERENCE/lookthrough_*.md`, or Q1
    has no effective exposure to start from — if the first M has not fired by then, say so here rather than firing M by
    hand (only Q and B may be fired by hand)
  - after the first W report lands in `TESTS/` (`<first 17 12 * * 1 after creation>`): re-run `scripts/leak-sweep.sh` —
    a report is the first file that can carry a watched ticker the patterns do not yet list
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

- 2026-10-14 — determine Q1, Q3 and Q4 (`INPUTS/standard.md` § Undefined terms) by the declared hierarchy — open since
  prior work (Q1, date not stated); Q3 and Q4 since onboarding 2026-10-14. The operator is the issuing body and, asked
  at onboarding, ruled on none of them; their ruling (a new policy version) supersedes any determination.
