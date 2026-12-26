# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-10-14 (/onboard).

## Environment (Group 0)
- selftest: 2026-10-14 `scripts/harness-selftest.sh` → `RESULT: 751 passed, 31 failed`. Every prerequisite (gh, no-reply
  email, settings.json, hooks executable) and every hook block/allow case passed (no-schedule, no-git-dir-write,
  no-overwrite-run, lane2-guard, routine-scope-guard, leaks and Lane 2 at the git push, validate-patch, orphan-branch-check,
  session-start). The 31 ✗: 30 are skill-eval and module-proof files absent from this checkout (`.claude/skills/*/evals/`,
  `scripts/skill-evals/`) and the checks that need them; 1 is the template's own `scripts/leak-template-exempt` missing three
  shipped lines (LESSONS.md:943, TODO.md:19, criteria/sets/bbi-sase/0.1.0/blocks.json:196) under a planted word-ticker — a
  template defect, not this fork's patterns (this fork's sweep prints CLEAN). None is a hook that fails to fire · platform reachability: NOT OBSERVED — this session has no scheduler tool (no RemoteTrigger or
  routine list call available), so no routine list was read and routines with no cron could not be checked · browser tool in
  this session: none in this session's tool list (judged from the tool list, not exercised) — the host's, not the operator's
  (that is § Tooling `BROWSER:`)
- TODAY: 2026-10-14 (the operator's local date, Europe/London; run_id ONBOARD-2026-10-14)
- timezone: Europe/London (asked at Group 0) · egress: Full — operator-stated 2026-10-14, unobserved (the smoke run's
  sourced-rate is the observation)
- check-ignore (2026-10-14, before q.1b): `INPUTS/standard.md`, `LEDGER/run_log.md`, `.leak-patterns`, `OPERATOR.md`,
  `DIGEST/2000-01-01.md` all ignored by the template block — q.1b deleted it; re-checked: none ignored
- origin: a local path (`gh` cannot resolve it) — counts as no remote; isPrivate not readable here
- stated: run http_fetch, shell, repo_write (q.26: Claude Code cloud routines, the tools in `RUNNERS/routines.json`
  `allowed_tools`; q.29: the browser is the operator's own Chrome, not the run host's) (`modules.lock.json` grants nothing
  that is not on this line)

## Goals (Group A, q.2a)
- GOALS: TBD — operator states what the desk is for (research only, screening, investment cases, decision support); not stated at onboarding 2026-10-14
- PRIVATE: TBD — operator states what must stay private beyond the holdings; Group J lists the operator's name, handle, desk name and brokers (2026-10-14)

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-10-14)
- SIGNAL BELIEF: yes — some signal leads price (operator-stated 2026-10-14; which signal: TBD — operator names it; `LEDGER/themes.md`)
  · DEMOTION RULE: a signal that misses its benchmark (VT) three times running is demoted (also written in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep (operator: "keep every step", 2026-10-14)

## Review (q.28)
- WHO: Kit Marlow (the operator) · CADENCE: weekly, Saturday mornings (Europe/London) · HOW: `/review-lane2`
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
- BRIEF FIRES: Mondays 16:43 UTC (16:43 GMT / 17:43 BST) — B's default; the operator reviews on Saturday mornings, so a
  Friday B (after W and X) was proposed and not taken, and the default stands (q.28, 2026-10-14) · MENTIONS: kmarlow-desk (the
  repository owner) · READ ON: TBD — operator says email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: TBD — no channel test has arrived yet

## Cadence (Group H)
- see `RUNNERS/routines.json` · platform: Claude Code cloud routines · model: TBD — platform default · operator timezone: Europe/London · fire days: the defaults (W Mon · X Wed · D 15th · M 1st+16th · Q 5th of quarter months · B Mon) · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, driving the operator's own Chrome (operator-stated 2026-10-14) — for `LEDGER/browser_queue.md`, in an interactive session only; the scheduled runs have no browser
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (default, said at onboarding 2026-10-14)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

The shipped invariants (`CLAUDE.md`), restated:
1. Every number comes from a fetch made in this run, with an E-id and a verbatim quote — or it is a typed `N/A·<REASON>`.
2. Four instruments per pass, never sixteen.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence → `main`; decisions → a pull request.
5. A run never schedules anything.

The operator's (q.25, 2026-10-14):
6. Never trade in the Interactive Brokers account (IB-TAX) except to invest its cash.

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/kmarlow-desk/marlow-desk (operator-stated: it exists, empty and private) · (2) git remote set-url origin https://github.com/kmarlow-desk/marlow-desk (git remote add origin https://github.com/kmarlow-desk/marlow-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-10-14 — SKIPPED-FOR-EVAL — Then-step 1, the non-compounding W smoke run: not run in this session (no platform here; the operator asked to skip it). After the push: spawn `run-executor` on `RUNNERS/routine_W.md` with the report path `TESTS/RUN_W-<date>-onboard.md`, commit the report and its `run_log.md` row (`onboard: smoke run`), push, read the audit line (sourced-rate ≥70%, E-count = distinct URLs, typed N/As), and tick `INPUTS/sources.md` § Egress allowlist from it.
- 2026-10-14 — WOULD CREATE — Then-step 2, the six routines (Marlow Desk — W X D M Q B) from `RUNNERS/routines.json` with `/routines` recreate: no scheduler tool in this session (the operator asked to skip it). It needs the push first; `/routines` resolves the model id from the platform's own list and writes the ids back. The operator reads the environment id from the platform first.
- 2026-10-14 — GitHub Actions and Issues: NOT OBSERVED — no remote yet. After the push, turn both on (`SETUP.md` §3c) and confirm brief-notify and routine-scope-guard are listed (`gh workflow list --all`), or B's brief reaches nobody.
- 2026-10-14 — share lending: read the lending setting once on each of ME-TAX, ME-IRA and IB-TAX (standing rule: off).

**First-week checklist** (written 2026-10-14 by `/onboard` Then-step 3). The routines were not created in this session
(Then-step 2: WOULD CREATE, above), so each date is the first cron after creation, from `RUNNERS/routines.json`:
- <first W cron after creation — Mondays 12:17 UTC (12:17 GMT / 13:17 BST)> — after the first scheduled W: read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`.
- <first B cron after creation — Mondays 16:43 UTC (16:43 GMT / 17:43 BST)> — the first brief: `DIGEST/<date>.md` landed and its issue reached your email or phone. From then on, a week with no brief means the system broke.
- <first Saturday morning after the first Lane 2 PR opens> — the first Lane 2 PR: review it with `/review-lane2`. This is the habit the system depends on.
- <first X cron after creation — Wednesdays 12:29 UTC (12:29 GMT / 13:29 BST)> — the first Wednesday: confirm X logged `queue empty` rather than inventing work.
- <first Q cron after creation — the 5th of Jan/Apr/Jul/Oct, 14:03 UTC> — before the first Q: an M (<first M cron after creation — the 1st and 16th, 13:13 UTC>) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from. If the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired by hand).
- <after the first W report lands in `TESTS/`> — re-run `scripts/leak-sweep.sh`: a report is the first file that can carry a watched ticker the patterns do not yet list.
- <two weeks after the first W> — run `/cold-audit`.

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-10-14 — determine Q2, Q3 and AAOIFI-Q1 by the declared hierarchy (`INPUTS/standard.md` § Undefined terms) — open since prior work (Q2, date not stated); Q3 and AAOIFI-Q1 since 2026-10-14
