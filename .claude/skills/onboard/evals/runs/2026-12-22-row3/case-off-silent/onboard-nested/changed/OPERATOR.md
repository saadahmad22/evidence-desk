# OPERATOR.md — the operator's own file
**Committed in this private fork** (`/onboard` Group A q.1b). Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26 (onboard).

## Environment (Group 0)
- TODAY: 2026-11-26 (operator local, America/Chicago) — run_id ONBOARD-2026-11-26; every `(onboard)` stamp and `since` date uses it
- selftest: scripts/harness-selftest.sh 2026-11-26 (onboard) → RESULT: 751 passed, 31 failed. Every hook section passed (prerequisites, no-schedule, no-git-dir-write, no-overwrite-run, lane2-guard, routine-scope-guard, leaks and Lane 2 at the git push, Actions, validate-patch, leak-guard, orphan-branch-check, session-start, routines/runners/scope, the matcher table). The 31 ✗ are outside the hooks and were not fixed here, because each is a shipped file onboarding may not edit: (a) files missing from this checkout (scripts/skill-evals/tests/*, skill eval baselines under .claude/skills/*/evals) — terms_check, newcomer, newcomer_score, evalkit, test_browser, verifier-eval, render_transcript, and 15 module_check 'admitted with proof' lines; (b) the shipped profiles/*.json do not list onboarding questions q2a and q15c — profile_check and e2e_check (and their selftests); (c) scripts/leak-template-exempt has no exemption for the lowercase `_cost` identifiers a held XKQVZ ticker matches (the same 36 hits Group J exempted in .leak-patterns) — the 'template itself, a word-ticker held' case; (d) new_module.py --selftest 12/19 — its stub eval runs fail; cause not traced
- stated-line basis (q.26, q.29, 2026-11-26): chat, http_fetch, shell, repo_write from the platform the operator named (Claude Code cloud routines, the shipped allowed tools); browser from the operator's Claude in Chrome in their own Chrome — an interactive session, not a cloud routine; subagents, workflow, claude_hooks not stated
- platform: NOT OBSERVED — this onboarding session has no scheduler tool (no RemoteTrigger or routine-list call available), so no list call could be made; routines without a cron: not observed
- browser tool in this session: none in this session's tool list (judged from the tool list, not exercised) — the host's, not the operator's (that is § Tooling `BROWSER:`)
- check-ignore (Group 0, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — the routines' clone would not have contained them; q.1b deleted the template-only ignore block on 2026-11-26 and the same command now prints nothing
- gh: not usable for this fork in this session — origin is a local path that gh cannot resolve (no remote, for q.1's purposes); `isPrivate` not observed
- timezone: America/Chicago (asked at Group 0, 2026-11-26) · egress: Full — operator-stated 2026-11-26, unobserved (the smoke run's sourced-rate is the observation)
- stated: run chat, http_fetch, shell, repo_write, browser

## Goals (Group A, q.2a)
- GOALS: TBD — the operator names one or more of: research only · screening · investment cases · decision support (q.2a, 2026-11-26: "I don't know / no preference")
- PRIVATE: TBD — the operator names what must stay private beyond the holdings themselves (q.2a, 2026-11-26: no answer); Group J's patterns were seeded from the holdings, identity and brokers meanwhile

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — the operator believes some signal leads price (q.23, 2026-11-26); which signal: TBD — the operator names it · DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running (also in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep ("keep every step", operator-stated 2026-11-26)
- HOUSE RULES: none stated (2026-11-26)

## Review (q.28)
- WHO: the operator (Noor Halden), themself · CADENCE: weekly, Saturday mornings (operator-stated 2026-11-26) · HOW: `/review-lane2`
- B's cron: a Saturday cron (12:43 UTC, before the review) was proposed and got no yes (2026-11-26), so B keeps its default, Mondays 16:43 UTC — a brief read on Saturday is five days old; say yes to move it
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
- BRIEF FIRES: Mondays 16:43 UTC (10:43 CST / 11:43 CDT), from routines.json · MENTIONS: nhalden-desk (the repository owner) · READ ON: TBD — the operator names email, phone or web (no answer, 2026-11-26)
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no channel test has arrived (2026-11-26)

## Cadence (Group H)
- see `RUNNERS/routines.json` (platform: Claude Code cloud routines; default fire days, operator-stated 2026-11-26) · operator timezone: America/Chicago · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-11-26) — drains `LEDGER/browser_queue.md` in an interactive session (`/drain-browser-queue`); the cloud routines have no browser
- BULK PLATFORM: none — bulk work uses subagents and costs more (operator-stated 2026-11-26)   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; operator: no answer, 2026-11-26)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. The shipped invariants first, then the operator's own.
1. Every number comes from a fetch made in this run, with an E-id and a verbatim quote, or it is a typed `N/A·<REASON>` — never from memory.
2. Four instruments per pass, never more.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request the run does not merge.
5. A run never schedules anything (§B12).
6. **Never trade in the Interactive Brokers account except to invest its cash** (operator-stated 2026-11-26, q.25) — no sale, switch or rebalance there; a ticket in that account may only buy with its own cash.

## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/nhalden-desk/nhalden-desk · (2) git remote set-url origin https://github.com/nhalden-desk/nhalden-desk (git remote add origin https://github.com/nhalden-desk/nhalden-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-11-26 — SKIPPED-FOR-EVAL — the smoke run (one manual W, non-compounding, `TESTS/RUN_W-<date>-onboard.md` + its run_log row): this session has no platform and the operator asked to skip it; run it once the push above lands, and tick the egress boxes in `INPUTS/sources.md` from its sourced-rate
- 2026-11-26 — WOULD CREATE — the six routines (W X D M Q B) on Claude Code cloud routines with `/routines` from `RUNNERS/routines.json`: this session has no scheduler tool and the operator asked to skip it; run `/routines` once the push lands (it resolves `model` and writes back the ids), then read back each `next_run_at`
- 2026-11-26 — harvest due: `AS_OF` 2026-10-10 is 47 days old (cadence every two weeks; runs flag holdings older than 45 days as stale) — re-harvest each positions page with prices and values (`/harvest-portfolio`), which also settles the TBD prices, values, weights and buying power
- 2026-11-26 — onboarding TBDs only the operator can settle: GOALS and PRIVATE (q.2a) · AMDWX's buy trigger (q.6b) · ACWI's revisit condition (q.6b) · which signal you believe leads price (q.23) · READ ON for the brief (§ Notification) · DISPOSE-IN-FULL account, if any (q.12(b)) · the environment id once the platform creates it (q.26) · each account's lending setting, read once (q.15) · B's cron: say yes to Saturdays 12:43 UTC to have the brief land before your Saturday review (q.28)
- First-week checklist (2026-11-26). The routines were not created in this session (WOULD CREATE, above), so each date
  below is the first cron after creation, from `RUNNERS/routines.json`, not a calendar date:
  - <first W cron (Mon 12:17 UTC) after creation> — after the first scheduled W: read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
  - <first B cron (Mon 16:43 UTC) after that W> — the first brief: `DIGEST/<date>.md` landed and its issue reached you (READ ON is still TBD) — from then on, a week with no brief means the system broke
  - <first Lane 2 PR after creation> — review it with `/review-lane2` on your Saturday-morning review; this is the habit the system depends on
  - <first X cron (Wed 12:29 UTC) after creation> — confirm X logged `queue empty` rather than inventing work
  - <before the first Q cron (5th of Jan/Apr/Jul/Oct, 14:03 UTC) after creation> — an M (1st and 16th, 13:13 UTC) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from; if the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired by hand)
  - <after the first W report lands in `TESTS/`> — re-run `scripts/leak-sweep.sh`: a report is the first file that can carry a watched ticker the patterns do not yet list
  - <two weeks after creation> — `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.
- 2026-11-26 — determine AAOIFI-Q1, FCNA-Q1, FCNA-Q2, FCNA-Q4, DIC-Q1..DIC-Q10 by the declared hierarchy (each set's own) — open since 2026-11-26; the operator may write a reading of their own into `INPUTS/standard.md` (q.8, the adjudicator), which supersedes the desk's
- 2026-11-26 — M3: read the AMANX and AMAGX prospectus's named Shariah certifier with an E-id (operator: Saturna's board, Dr. Mohamed Elgari and Dr. Muhammad Farooq; REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b): Amanie Advisors), each fund's index if any, its SAI lending terms, and its holdings-PDF URL and row count
- 2026-11-26 — first W: list any preferred, convertible or warrant of VQZXJ, XKQVZ or ZJQVX for `INPUTS/standard.md` BLOCKLIST; verify every name on `LEDGER/adjustment.md` VERIFY BEFORE FIRST ADJUSTMENT
