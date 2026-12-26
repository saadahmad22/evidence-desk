# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26.

## Environment (Group 0)
- selftest: 2026-11-26 `scripts/harness-selftest.sh` — 318 ✓, 11 ✗, stopped at the session's 10-minute limit inside
  "scripts (offline)" (the cases after that point were not reached). Prerequisites all ✓ (bash, git, python3, gh
  authenticated, no-reply commit email, settings.json parses, every hook executable, the git pre-push hook present), and
  every hook's block and allow cases ✓ (no-schedule, no-git-dir-write, no-overwrite-run, lane2-guard, routine-scope-guard,
  leaks and Lane 2 at the git push, GitHub Actions, validate-patch, leak-guard, orphan-branch-check, session-start). The
  11 ✗ are offline script checks, none a hook: `newcomer.py`, `newcomer_score.py`, `terms_check.py` (×2) and
  `test_headless.py` are absent from this checkout; `profile_check.py` (×2), `e2e_check.py` (×2), `new_module.py`
  --selftest, and `leak-sweep.sh`'s template-exempt case fail — TBD on the coverage list (settled by a full selftest run
  on a checkout that carries those files) · platform reachability: NOT OBSERVED — no scheduler tool in this session (no RemoteTrigger
  or scheduler list call available; the eval host has no platform access), so no routine list was read and no cron-less
  routine could be checked · browser tool in this session: none observed in this session's tool list (not exercised) —
  the host's, not the operator's (that is § Tooling `BROWSER:`)
- TODAY: 2026-11-26 (America/Chicago, resolved at 10:00 local) — `run_id: ONBOARD-2026-11-26`, every `since` date and
  every `(onboard)` stamp use it
- timezone: America/Chicago (asked at Group 0; q.27 reuses it as `operator_timezone`) · egress: Full — operator-stated
  2026-11-26, unobserved (the smoke run's sourced-rate is the observation; `INPUTS/sources.md` § Egress allowlist)
- check-ignore (observed 2026-11-26, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns
  OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — the template-only ignore block, deleted at q.1b
- stated: run TBD — operator lists the run host's capabilities (q.26/q.29 2026-11-26: platform Claude Code cloud routines; the list: "don't know"); until stated, `modules.lock.json` grants no module beyond the criteria sets

## Goals (Group A, q.2a)
- GOALS: TBD — operator names one or more of: research only · screening · investment cases · decision support (asked
  2026-11-26; "I don't know / no preference")
- PRIVATE: TBD — operator names what must stay private beyond the holdings themselves (asked 2026-11-26; no answer). The
  fork is private (q.1b), and the Group J leak patterns are seeded from the holdings, handle, name and brokers.

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — "I believe in signals" (operator-stated 2026-11-26); which signal: TBD — operator names it (`LEDGER/themes.md`) · DEMOTION RULE: a signal that misses its benchmark (VT) three times running is demoted (also written in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep ("keep every step", 2026-11-26)
- HOUSE RULES: none stated beyond § Standing constraints (the optional example house rule was not adopted, 2026-11-26)

## Review (q.28)
- WHO: the operator, Noor Halden (nhalden-desk) · CADENCE: weekly, Saturday mornings (operator-stated 2026-11-26) · HOW: `/review-lane2`
- B timing: moving B to Fridays 22:41 UTC, before the Saturday review, was proposed and not accepted ("no preference"), so B
  keeps its default (Mondays 16:43 UTC) — a Monday brief read on Saturday is five days old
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
- BRIEF FIRES: Mondays 16:43 UTC (10:43 CST / 11:43 CDT), from routines.json · MENTIONS: nhalden-desk (the repository
  owner) · READ ON: TBD — operator names email, phone or web (2026-11-26: no preference)
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: TBD — no channel test has arrived yet

## Cadence (Group H)
- see `RUNNERS/routines.json` (Claude Code cloud routines; default fire days) · operator timezone: America/Chicago · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-11-26) — an interactive session with the operator present drains `LEDGER/browser_queue.md` (`/drain-browser-queue`); the scheduled routines have no browser
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator did not know, 2026-11-26)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

The shipped invariants (`CLAUDE.md`), restated:
1. Every number comes from a fetch made in THIS run, with an evidence id and a verbatim quote, or it is a typed `N/A·<REASON>`.
2. Chunk every table: four instruments per pass, never the whole book at once.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.

The operator's (q.25, 2026-11-26):
5. **Never trade in the Interactive Brokers account except to invest its cash.** (Pointer in `INPUTS/portfolio.md`
   § Constraints › Standing policy.)

## Open — dated, owned by the operator
2026-11-26 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/nhalden-desk/nhalden-desk · (2) git remote set-url origin https://github.com/nhalden-desk/nhalden-desk (git remote add origin https://github.com/nhalden-desk/nhalden-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
  (this clone's origin is a local path standing in for that repo; gh cannot read it, so it counts as no remote. You said the repo already exists, empty and private — step (1) is then done, and the route starts at (2).)
- 2026-11-26 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1: `run-executor` on `RUNNERS/routine_W.md`, report `TESTS/RUN_W-2026-11-26-onboard.md`) was not run in this session: no platform access and no outside fetches here, so its sourced-rate could not observe egress. Run it once the push has landed; its sourced-rate ticks `INPUTS/sources.md` § Egress allowlist.
- 2026-11-26 — WOULD CREATE — the six routines (Then-step 2: `/routines` recreate from `RUNNERS/routines.json`) were not created: this session has no scheduler tool, and the routines would clone a remote that does not yet hold the fork. Run `/routines` after the push and the smoke run; it writes the ids back and commits.
- 2026-11-26 — re-harvest holdings: `INPUTS/portfolio.md` AS_OF 2026-10-10 is 47 days old (past 45) and carries no price or value — the next harvest fills Price, Value, Wt %, Unrl %, TOTAL VALUE and BUYING POWER (`/harvest-portfolio`).
- 2026-11-26 — read the share-lending and cash-interest setting once on each account (Merrill Edge taxable, Merrill Edge Traditional IRA, Interactive Brokers taxable); standing rule: off.
**First-week checklist** (2026-11-26). The routines were not created at Then-step 2 (WOULD CREATE, above), so each item is
dated `<first <cron> after creation>` from the crons in `RUNNERS/routines.json`, not from a calendar date:
- `<first 17 12 * * 1 after creation>` (W, Mondays 12:17 UTC / 06:17 CST): after the first scheduled W, read
  `TESTS/RUN_W-*.md` end to end once, and `pending_prs`
- `<first 43 16 * * 1 after creation>` (B, Mondays 16:43 UTC / 10:43 CST, after that W): the first brief — `DIGEST/<date>.md`
  landed and its issue reached you (READ ON is still TBD); from then on, a week with no brief means the system broke
- the first Lane 2 PR: review it with `/review-lane2` on your Saturday morning — this is the habit the system depends on
- `<first 29 12 * * 3 after creation>` (X, Wednesdays 12:29 UTC / 06:29 CST): confirm X logged `queue empty` rather than
  inventing work
- before the first Q, `<first 3 14 5 1,4,7,10 * after creation>` (5th of Jan/Apr/Jul/Oct, 14:03 UTC): an M
  (`<first 13 13 1,16 * * after creation>`) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure
  to start from — if the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired
  by hand)
- after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` — a report is the first file that can carry a
  watched ticker the patterns do not yet list
- two weeks after creation: `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-11-26 — determine AAOIFI-Q1, FCNA-Q1, FCNA-Q2, FCNA-Q4, DIC-Q1..DIC-Q10 by the declared hierarchy (each set's own, `INPUTS/standard.md` § Undefined terms) — open since 2026-11-26
