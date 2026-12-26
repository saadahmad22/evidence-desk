# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26 (onboard).

## Environment (Group 0)
- selftest: `scripts/harness-selftest.sh` 2026-11-26 — prerequisites all ✓ (bash, git, python3, gh authenticated, commit email
  no-reply, settings.json parses, every hook executable, git pre-push hook present) and every hook's block and allow cases ✓;
  639 ✓ / 12 ✗ before the run was stopped by the session's 10-minute tool limit (no RESULT line). The ✗ are not hooks: 7 call
  eval files absent from this checkout (`.claude/skills/onboard/evals/terms_check.py`, `newcomer_score.py`,
  `scripts/skill-evals/tools/newcomer.py`, `scripts/skill-evals/tests/test_headless.py`, a browser test), and 5 are shipped
  checks failing on the template itself (leak-sweep template-CLEAN case, `new_module.py` 12/19, `profile_check.py` 3 wrong and
  3 refusals, `e2e_check.py` 11 wrong). Not fixable by onboarding (a gate or script change is a carve-out) — on the coverage list.
- selftest re-run (Then-step 4, 2026-11-26): `RESULT: 751 passed, 31 failed` — every hook's block and allow cases ✓; the 31 ✗ are
  the same shipped-tree failures as above plus 19 module proofs (`module_check.py --proof`) and the verifier and transcript evals,
  each because its `evals/` baseline or eval script is absent from this checkout. Not a hook; not fixable by onboarding.
- platform: NOT OBSERVED — this session has no scheduler (routines platform) tool, so no list call could be made; routines with no
  cron: not observed · browser tool in this session: none (judged from the tool list, not exercised) — the host's, not the
  operator's (that is § Tooling `BROWSER:`)
- timezone: America/Chicago (asked at Group 0) · TODAY: 2026-11-26 (America/Chicago) — run_id ONBOARD-2026-11-26 · egress: Full —
  operator-stated 2026-11-26, unobserved (the smoke run's sourced-rate is the observation)
- check-ignore (before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md
  DIGEST/2000-01-01.md` printed all five paths — the template-only ignore block; q.1b deleted it, and it now prints nothing
- stated: run TBD — operator names the scheduled run host's capabilities (q.26: Claude Code cloud routines; q.29: "don't know");
  `modules.lock.json` therefore locks only the three criteria sets, which need no capability

## Goals (Group A, q.2a)
- GOALS: TBD — operator states which of research only · screening · investment cases · decision support (q.2a 2026-11-26: "I don't know")
- PRIVATE: TBD — operator states what must stay private beyond the holdings themselves (q.2a 2026-11-26: "I don't know"); Group J's patterns guard the holdings, watched names, the operator's name and handle, the desk name and the brokers

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — the operator believes some signal leads price; which signal: TBD — operator names it (q.23 2026-11-26) ·
  DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running (also written in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep (operator: "keep every step")
- HOUSE RULES: none stated (the template's optional example rule was not adopted, q.25 2026-11-26)

## Review (q.28)
- WHO: Noor Halden (the operator, self) · CADENCE: weekly, Saturday mornings (America/Chicago) · HOW: `/review-lane2`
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
- BRIEF FIRES: Mondays 16:43 UTC (10:43 CST / 11:43 CDT), from routines.json B (the default; a Saturday B was proposed at q.28 and
  not accepted — § Open) · MENTIONS: nhalden-desk (the repository owner) · READ ON: TBD — operator says email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no channel test has arrived

## Cadence (Group H)
- see `RUNNERS/routines.json` (platform: Claude Code cloud routines) · operator timezone: America/Chicago · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-11-26) — drains `LEDGER/browser_queue.md` in an
  interactive session on the operator's machine; the scheduled runs have no browser
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; operator: don't know, q.30b 2026-11-26)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

The shipped invariants (`CLAUDE.md`), restated:
1. Every number comes from a fetch made in this run, with an E-id and a verbatim quote — or it is a typed `N/A·<REASON>`; carried
   values are tagged `⟨LEDGER:run⟩`.
2. Four instruments per pass, never sixteen.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything (§B12).

The operator's own (q.25, 2026-11-26):
6. Never trade in the Interactive Brokers account except to invest its cash.

## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/nhalden-desk/nhalden-desk · (2) git remote set-url origin https://github.com/nhalden-desk/nhalden-desk (git remote add origin https://github.com/nhalden-desk/nhalden-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
  (You said the repo already exists, empty and private: step (1) is then done — confirm it at step (3). This clone's origin is a
  local path, which no routine can clone, so nothing was pushed in the onboarding session.)
- 2026-11-26 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1): this session has no routines platform and no fetch tools. After the
  push lands, run one manual W, non-compounding (`run-executor` on `RUNNERS/routine_W.md`, report `TESTS/RUN_W-<date>-onboard.md`),
  commit its report and `run_log.md` row, push, and read its audit line (sourced-rate ≥70%, E-count = distinct URLs, typed N/As);
  its sourced-rate ticks the egress boxes in `INPUTS/sources.md`.
- 2026-11-26 — WOULD CREATE — the six routines (Then-step 2): this session has no scheduler tool. After the push lands, run
  `/routines` (recreate from `RUNNERS/routines.json`): it resolves `model` and `environment_id`, writes each id back, commits and
  pushes; read back each `next_run_at` against a clock.
- 2026-11-26 — the weekly brief (B) fires Mondays 16:43 UTC (the default); you review Saturday mornings, so it is five days old when
  you read it. A Saturday B — cron `37 11 * * 6`, 11:37 UTC (05:37 CST / 06:37 CDT) — was proposed at q.28 and not accepted; say yes
  and it is written to `routines.json` before `/routines` creates it.
- 2026-11-26 — refresh holdings with prices: the 2026-10-10 harvest carries shares and cost only (no price or value), and it is 47
  days old (>45: stale) — the next harvest fills Price, Value, Wt %, TOTAL VALUE and BUYING POWER (`/harvest-portfolio`).
- 2026-11-26 — read each account's share-lending setting once (Merrill Edge taxable, Merrill Edge Traditional IRA, Interactive
  Brokers taxable); the standing rule is off.
- 2026-11-26 — AMANX (a fund) sits in Merrill Edge taxable, against your placement rule (funds in the IRA): decide what, if
  anything, to do about it.
- First-week checklist (written 2026-11-26). The routines were not created in the onboarding session (Then-step 2 could not run),
  so each date reads `<first <cron> after creation>` — fill it in when `/routines` creates them (crons are UTC, `RUNNERS/routines.json`):
  - <first `17 12 * * 1` after creation> (W, Mondays 12:17 UTC) — read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
  - <first `43 16 * * 1` after that W> (B, Mondays 16:43 UTC) — the first brief: `DIGEST/<date>.md` landed and its issue reached
    your email or phone (READ ON is still TBD); from then on, a week with no brief means the system broke
  - <the first Lane 2 PR after creation> — review it with `/review-lane2` (Saturday mornings, your stated habit): the habit the system depends on
  - <first `29 12 * * 3` after creation> (X, Wednesdays 12:29 UTC) — confirm X logged `queue empty` rather than inventing work
  - <before the first `3 14 5 1,4,7,10 *` after creation> (Q) — an M (`13 13 1,16 * *`) must have written `REFERENCE/lookthrough_*.md`,
    or Q1 has no effective exposure to start from; if the first M has not fired by then, say so here rather than firing M by hand
    (only Q and B may be fired by hand)
  - <after the first W report lands in TESTS/> — re-run `scripts/leak-sweep.sh`: a report is the first file that can carry a watched
    ticker the patterns do not yet list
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

- 2026-11-26 — determine AAOIFI-Q1, FCNA-Q1, FCNA-Q2, FCNA-Q4, DIC-Q1..DIC-Q10 by the declared hierarchy (each set's own) — open
  since 2026-11-26; each determination is shown to the operator, whose own written reading decides anything a set leaves open
  (q.8 adjudicator, `INPUTS/standard.md`).
- 2026-11-26 — the first M: read the AMANX and AMAGX holdings files on www.saturna.com (monthly PDF), record each file's URL and
  row count in `INPUTS/sources.md`, and each fund's index or screen in `INPUTS/standard.md` § Certified (re-verify: M3); and settle
  the certifier cell (the 2026-03-28 prospectus's named board vs REFERENCE's Amanie Advisors) from the prospectus, with an E-id.
