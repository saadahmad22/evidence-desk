# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26 (/onboard).

## Environment (Group 0)
- TODAY: 2026-11-26 (America/New_York, operator local 10:00) — run_id ONBOARD-2026-11-26
- selftest: 2026-11-26 `scripts/harness-selftest.sh` RESULT: 751 passed, 31 failed. Prerequisites all ✓ (bash, git, python3, gh authenticated, commit email no-reply, settings.json parses, every hook executable, pre-push hook present); every hook block/allow case ✓ (no-schedule, no-git-dir-write, no-overwrite-run, lane2-guard, routine-scope-guard, stale clone, leaks and Lane 2 at the git push, Actions, notifier, validate-patch, leak-guard, orphan-branch-check, session-start). ✗ 31, none a hook: 1 leak-sweep case (the shipped `scripts/leak-template-exempt` has no line for the held ticker XKQVZ as a code-identifier segment; this fork's `.leak-patterns` exempts those lines and its own sweep is CLEAN) and 30 offline script, eval and module-proof checks (new_module, profile_check, e2e_check, module proofs; most print "can't open file" for eval tools absent from this checkout). Shipped code, not fixable from onboarding: a template issue
- platform: the list call (this session's stand-in for the routines tool) returned [] — 0 routines listed, 0 without cron (observed 2026-11-26); the operator has no scheduler (q.26: platform: none)
- browser tool in this session: none in this session's tool list — not exercised (the host's, not the operator's; that is § Tooling `BROWSER:`)
- check-ignore (before q.1b): `git check-ignore` printed all five probe paths (INPUTS/standard.md, LEDGER/run_log.md, .leak-patterns, OPERATOR.md, DIGEST/2000-01-01.md) — the template's ignore block, deleted at q.1b
- timezone: America/New_York (asked at Group 0, 2026-11-26) · egress: Full — operator-stated 2026-11-26, unobserved (no smoke run in this session)
- stated: run chat (q.26, q.29: one chat, by hand; no shell, no browser, no scheduler, no Claude hooks at run time) — http_fetch: TBD — operator states whether the chat can fetch URLs (a run with no fetch can source nothing). With one chat only, its passes are drafts; shell evals and hook tests are **not run**, never passed. `modules.lock.json` grants nothing that is not on this line (dic-screen needs no capability).

## Goals (Group A, q.2a)
- GOALS: TBD — operator names one or more of research only · screening · investment cases · decision support (asked 2026-11-26; no preference given)
- PRIVATE: TBD — operator names what must stay private beyond the holdings themselves (asked 2026-11-26; no preference given); Group J lists the names, handles and brokers the operator gave

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — the operator believes some signal leads price; which signal: TBD — operator names it (q.23, 2026-11-26) · DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running — also written in `LEDGER/scorecard.md`
- W6 hidden-catalyst step: keep ("keep every step", 2026-11-26)
- HOUSE RULES: none stated (the template's optional example house rule was not adopted)

## Review (q.28)
- WHO: the operator (Pat Linde) · CADENCE: weekly, Saturday mornings (operator-stated 2026-11-26) · HOW: `/review-lane2`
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
- BRIEF FIRES: no scheduler (platform: none) — B runs by hand when the operator opens a session; `RUNNERS/routines.json` keeps B's
  default cron `43 16 * * 1` (Mondays 16:43 UTC, hours after W), unused; the Saturday proposal (q.28) was not taken · MENTIONS: plinde-desk
  (the repository owner) · READ ON: TBD — operator states email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no channel test has arrived

## Cadence (Group H)
- platform: none — every routine file (`RUNNERS/routine_<L>.md`) is run by hand in one chat, when the operator opens it (q.26, 2026-11-26); `RUNNERS/routines.json` is kept for its crons as the suggested rhythm (W Mon · X Wed · D 15th · M 1st+16th · Q 5th of quarter months · B Mon) · operator timezone: America/New_York · Q may be run on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none (operator-stated 2026-11-26) — no browser module, no browser-queue drain; every logged-in source is lost (`N/A·PAYWALL` at run time)
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; operator stated no preference, 2026-11-26)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

The shipped invariants, restated (`CLAUDE.md`):
1. Every number comes from a fetch made in this run, with an evidence id and a verbatim quote, or it is a typed `N/A·<REASON>`.
2. Four instruments per pass, never the whole book at once.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything.

The operator's (q.25, 2026-11-26):
6. Never trade in the Interactive Brokers account except to invest its cash.

## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/plinde-desk/plinde-desk · (2) git remote set-url origin https://github.com/plinde-desk/plinde-desk (git remote add origin https://github.com/plinde-desk/plinde-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-11-26 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1: run-executor on `RUNNERS/routine_W.md`, report `TESTS/RUN_W-2026-11-26-onboard.md`) did not run in this session: no platform, and the operator asked to skip it here. Run routine_W by hand once, non-compounding, after the push lands; read its audit line (sourced-rate ≥70%, E-count = distinct URLs, typed N/As present) and tick § Egress allowlist in `INPUTS/sources.md` from it.
- 2026-11-26 — not applicable — routine creation (Then-step 2): platform: none, so no routine is created and `/routines` is never called; the routine files are run by hand.
- 2026-11-26 — TBD, the operator's to settle (the onboarding coverage list):
  - prices, values, weights, unrealised % and TOTAL VALUE at the next harvest (the 2026-10-10 paste gave shares and cost only); BUYING POWER from the source header
  - AMANX (a fund) sits in Merrill Edge taxable, outside the placement rule (funds in the IRA): stays or moves?
  - the duplicate-position rule; what may fund each sleeve; share-size rules; caps; what a live ticket must corroborate (`<not set>` in `INPUTS/portfolio.md` § Standing policy)
  - read the share-lending setting once on each account: Merrill Edge taxable · Merrill Edge Traditional IRA · Interactive Brokers taxable (standing rule: off)
  - BLOCKLIST: any listed preferred share, convertible or warrant of VQZXJ, XKQVZ, ZJQVX
  - AMANX / AMAGX certifier: you named Dr. Mohamed Elgari and Dr. Muhammad Farooq (prospectus 2026-03-28); REFERENCE names Amanie Advisors; the prospectus's Shariah section settles it
  - AMDWX: the trigger that makes it a buy (a number, a date or an event); ACWI: the condition to revisit
  - § Goals GOALS and PRIVATE; which signal leads price (§ Philosophy, `LEDGER/themes.md`); READ ON for the brief (§ Notification); whether the run chat can fetch URLs (http_fetch, § Environment)
- First-week checklist (2026-11-26; platform: none, so each item is dated by when you run the routine by hand):
  - <when you run it by hand> — after the first W (`RUNNERS/routine_W.md`): read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
  - <when you run it by hand> — the first brief (B, after that W): `DIGEST/<date>.md` landed and its issue reached you (READ ON is still TBD) — from then on, a week with no brief means the system broke
  - <when you run it by hand> — the first Lane 2 PR: review it with `/review-lane2` on your Saturday-morning review — this is the habit the system depends on
  - <when you run it by hand> — the first X (Wednesday rhythm): confirm X logged `queue empty` rather than inventing work
  - <when you run it by hand> — before the first Q: an M must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from; if no M has run by then, say so here rather than running Q without it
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

- 2026-11-26 — determine DIC-Q1..DIC-Q10 by the declared hierarchy (dic-screen@0.1.0's own: T1 DIC's fatwas · T2 AAOIFI SS-21 and the screeners DIC names · T3 the Deobandi/Hanafi lineage · T4 caution) — open since 2026-11-26. The operator adjudicates what a set leaves open (q.8) and may write a reading in `INPUTS/standard.md`, which then supersedes the desk's.
- 2026-11-26 — M3: read each Amana fund's index or screen and its SAI lending terms from the issuer's page (E-id); record the holdings-PDF URL, its row count and its quirks in `INPUTS/sources.md`.
- after the first week of runs — count one week's issues of SSRN finance and arXiv q-fin and write each into § Mandate CADENCE.
