# OPERATOR.md — the operator's own file
**Committed in this private fork** (`/onboard` Group A q.1b). Everything an agent needs to know about the
operator that is not derivable from the code or the ledger lives here — not in an assistant's memory, where it
goes stale silently. Last reviewed: 2026-10-14 (`/onboard`, run_id `ONBOARD-2026-10-14`).

## Environment (Group 0)
- TODAY: 2026-10-14 — the operator's local calendar date in America/Denver (resolved once, at 10:00 local); used for
  `run_id: ONBOARD-2026-10-14`, every `since` date and every `(onboard)` stamp
- selftest: `scripts/harness-selftest.sh` 2026-10-14 → `RESULT: 239 passed, 0 failed` (one ⚠: no `.leak-patterns`
  yet — Group J writes it). Its `gh authenticated` line is this host's `gh`; `gh` cannot resolve this clone's `origin`,
  which is a local path, so the fork's privacy was asked, not read (q.1)
- platform: reachability NOT OBSERVED — this session's harness forbids scheduler and network calls (no list call
  was made, so routines with no cron could not be looked for); ✗ on the coverage list until a live session lists them
- browser tool in this session: Claude in Chrome (`mcp__claude-in-chrome__*`) and the harness's Browser pane
  (`mcp__Claude_Browser__*`) are in this session's tool list — judged from the tool list, not exercised — the host's,
  not the operator's (that is § Tooling `BROWSER:`)
- check-ignore (2026-10-14, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns
  OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — a routine's clone would not contain them; q.1b removes
  the template-only block from `.gitignore`
- timezone: America/Denver (asked at Group 0, 2026-10-14 — the date every dated item uses) · egress: operator does not
  know whether the routines' sandbox has an allowlist, or at what level (2026-10-14) — unobserved; the smoke run's
  sourced-rate is the observation that settles it

## Philosophy (Group G)
- HORIZON: decades (operator-stated 2026-10-14, q.22)
- SIGNAL BELIEF: none — the operator does not believe any signal leads price (q.23 2026-10-14) · DEMOTION RULE: not
  applicable — no signal belief (also written in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: drop (operator-stated 2026-10-14, q.24)
- HOUSE RULES: none stated — the template's optional example house rule was not adopted and is deleted; the operator's
  rules are in § Standing constraints

## Review (q.28)
- WHO: Robin Vale, the operator (`rvale-desk`) · CADENCE: weekly, every Sunday (operator-stated 2026-10-14) · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED: if nobody reviews, evidence accumulates correctly and no decision takes effect — said to
  the operator at q.28, 2026-10-14. B moved to Saturday so the brief the operator reads on Sunday is a day old, not six
  (proposed at q.28; the operator said yes).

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
- BRIEF FIRES: Saturdays 15:37 UTC (08:37 MST / 09:37 MDT), cron `37 15 * * 6` in `RUNNERS/routines.json` · MENTIONS:
  `rvale-desk` — the repository owner of https://github.com/rvale-desk/vale-desk (a personal account, so no
  `BRIEF_MENTION` variable) · READ ON: TBD — the operator names email, phone or web

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: America/Denver · platform: Claude Code cloud routines · model: TBD —
  platform default Opus (`/routines` resolves the id) · fire days: the defaults (W Mon · X Wed · D 15th · M 1st+16th ·
  Q 5th of Jan/Apr/Jul/Oct), B Saturday (q.28) · routine prompts: the shipped neutral prompts, no operator additions
  (q.26b 2026-10-14) · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none — the operator has no browser-driving setup (operator-stated 2026-10-14, q.29). `LEDGER/browser_queue.md`
  rows wait for the operator's own browser, by hand. (This session's host tools, in § Environment, are not the operator's.)
- BULK PLATFORM: none — bulk work uses subagents and costs more (operator-stated 2026-10-14, q.30)   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator did not say it is set on the
  scheduler environment, q.30b 2026-10-14)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is
  never committed. `www.sec.gov` and `data.sec.gov` keep their `INPUTS/sources.md` rows and allowlist boxes either way

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. What a run must never do — the shipped invariants
first, then the operator's own (q.25):
1. Every number comes from a fetch made in this run, with an evidence id and a verbatim quote, or it is a typed
   `N/A·<REASON>` — never from memory, never from a prior run unless tagged as carried.
2. Chunk every table at four instruments per pass, never the whole book at once.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything — no routine, reminder, trigger or check-in (`RUNNERS/_SHARED.md` §B12).
6. Analysis, not advice: never phrase output as a recommendation to buy or sell, and never execute a trade.
7. **Never propose a trade in the Vanguard Rollover IRA** — the operator is consolidating it (operator-stated
   2026-10-14, q.25). Pointer in `INPUTS/portfolio.md` § Constraints › Standing policy.

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/rvale-desk/vale-desk · (2) git remote set-url origin https://github.com/rvale-desk/vale-desk (git remote add origin https://github.com/rvale-desk/vale-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-10-14 — SKIPPED-FOR-EVAL — the non-compounding smoke run (`/onboard` Then-step 1): this session has no network
  or scheduler access, and the operator asked to skip it here. Once the push above has landed: spawn `run-executor` on
  `RUNNERS/routine_W.md` with the report path `TESTS/RUN_W-<date>-onboard.md`; commit its report and `run_log.md` row,
  push, and read its audit line (sourced-rate ≥70%, E-count = distinct URLs, typed N/As). Its sourced-rate ticks
  `INPUTS/sources.md` § Egress allowlist — until then egress is unobserved.
- 2026-10-14 — WOULD CREATE — the six routines (`/onboard` Then-step 2): no scheduler tool in this session, and the
  operator asked to skip it here. Once the push has landed: `/routines` recreate from `RUNNERS/routines.json` — it
  resolves `model` (TBD — platform default Opus) from the platform's list, takes the environment id, strips each
  routine to `mcp_connections`, writes the ids back, commits and pushes; read back each `next_run_at` against a clock.
- 2026-10-14 — at the next monthly harvest (the CSV exports): paste prices and values, each export's header count, the
  Vanguard Rollover IRA's cash line and buying power — `TOTAL VALUE`, `Wt %`, `Unrl %` and `BUYING POWER` in
  `INPUTS/portfolio.md` wait on it (`/harvest-portfolio`).
- 2026-10-14 — read the share-lending setting once in each account — Schwab Brokerage, Schwab Roth IRA, Vanguard
  Rollover IRA (standing rule: off) — and note it in `INPUTS/portfolio.md` § Constraints.

**First-week checklist** (written 2026-10-14). The routines were not created in this session (WOULD CREATE, above),
so each date is the first firing of its cron in `RUNNERS/routines.json` after `/routines` creates them — fill in the
real dates from the `next_run_at` values `/routines` reads back.
- 2026-10-14 — after the first scheduled W (<first `17 12 * * 1` after creation> — a Monday, 12:17 UTC): read
  `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
- 2026-10-14 — the first brief (B, <first `37 15 * * 6` after that W> — a Saturday, 15:37 UTC): `DIGEST/<date>.md`
  landed and its issue reached you (email, phone or web — § Notification `READ ON` is still TBD); from then on, a week
  with no brief means the system broke
- 2026-10-14 — the first Lane 2 PR: review it with `/review-lane2` on your Sunday review — this is the habit the
  system depends on
- 2026-10-14 — the first Wednesday (<first `29 12 * * 3` after creation> — 12:29 UTC): confirm X logged `queue empty`
  rather than inventing work
- 2026-10-14 — before the first Q (<first `3 14 5 1,4,7,10 *` after creation> — the 5th of Jan/Apr/Jul/Oct, 14:03
  UTC): an M (<first `13 13 1,16 * *` after creation>) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no
  effective exposure to start from — if the first M has not fired by then, say so here rather than firing M by hand
  (only Q and B may be fired by hand)
- 2026-10-14 — after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` — a report is the first file
  that can carry a watched ticker the patterns do not yet list
- 2026-10-14 — two weeks in (<first `17 12 * * 1` after creation> + 14 days): `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-10-14 — determine Q1, Q3, Q4 by the declared hierarchy (`INPUTS/standard.md` § Undefined terms) — open since
  prior work, date not stated (Q1, the earliest); Q3 and Q4 since onboarding 2026-10-14. The operator is the issuing
  body and, asked once per term, gave no ruling; a policy version that rules on one supersedes the determination.
