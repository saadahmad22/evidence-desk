# OPERATOR.md — the operator's own file
**Committed in this private fork** (`/onboard` Group A q.1b). Everything an agent needs to know about the operator
that is not derivable from the code or the ledger lives here. Last reviewed: 2026-10-14 (onboard).

## Environment (Group 0)
- TODAY: 2026-10-14 (the operator's local date, America/Denver; resolved at onboarding 10:00 local) — `run_id: ONBOARD-2026-10-14`
- selftest: 2026-10-14 `scripts/harness-selftest.sh` → RESULT: 751 passed, 31 failed. Every hook case passed (no-schedule,
  no-overwrite, lane2-guard, leak-guard, validate-patch, pre-push, orphan check). The 31 ✗ are script and module proofs whose
  eval fixtures are absent from this checkout (`scripts/skill-evals/`, `.claude/skills/*/evals/`: newcomer, evalkit,
  terms_check, profile_check, e2e_check, module_check ×15, new_module, verifier-eval, test_browser, render_transcript) and one
  template leak-sweep case (the shipped tree hits the planted word-ticker); not fixable at onboarding — on the coverage list
- platform reachability: NOT OBSERVED — this session has no scheduler tool (the onboarding session's harness provides no
  routine list call); no routine listed, none checked for a missing cron
- browser tool in this session: none in this session's tool list (judged from the tool list, not exercised) — the host's,
  not the operator's (that is § Tooling `BROWSER:`)
- check-ignore (2026-10-14, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md
  DIGEST/2000-01-01.md` printed all five paths — the template ignore block; deleted at q.1b
- git remote: `origin` is a local path, not a GitHub remote — `gh` cannot resolve it, so privacy was asked, not read (q.1)
- timezone: America/Denver (asked at Group 0) · egress: operator-stated — does not know whether the runs are sandboxed
  or at what level (2026-10-14); unobserved until the smoke run's sourced-rate
- stated: run chat, http_fetch, shell, repo_write, claude_hooks (q.26 Claude Code cloud routines, whose tools exclude Agent
  and Workflow; q.29 no browser)

## Goals (Group A, q.2a)
- GOALS: TBD — the operator stated no preference (2026-10-14); what would settle it: the operator names research only,
  screening, investment cases or decision support
- PRIVATE: TBD — not stated beyond the holdings themselves (2026-10-14); the leak list (Group J) holds the operator's
  tickers, names, handle and brokers

## Philosophy (Group G)
- HORIZON: decades (operator-stated 2026-10-14)
- SIGNAL BELIEF: none (q.23 2026-10-14) · DEMOTION RULE: not applicable — no signal belief (scorecard.md)
- W6 hidden-catalyst step: drop (operator-stated 2026-10-14)

## Review (q.28)
- WHO: Robin Vale (the operator) · CADENCE: weekly, every Sunday · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED: if nobody reviews, evidence accumulates correctly and no decision takes effect.
- B (the weekly brief) moved to Saturday, after the week's W and X, so the Sunday review reads a fresh brief (operator: yes, 2026-10-14).

## Notification — the one channel that reaches the operator
- **The weekly brief.** `RUNNERS/routine_B.md` writes `DIGEST/<YYYY-MM-DD>.md` once a week; `.github/workflows/brief-notify.yml`
  posts each new brief as an issue opened by `github-actions[bot]` that @-mentions the operator, at the `summary` body
  (no instrument, holding or amount) unless `RUNNERS/notify.json` sets another mode.
- **Why a bot re-posts it:** GitHub does not notify you about your own pull requests or issues.
- **A week with no brief means something broke.** The repo's Actions and Issues must be on (`SETUP.md` §3c).
- BRIEF FIRES: Saturdays 16:43 UTC (09:43 MST / 10:43 MDT) · MENTIONS: rvale-desk (the repository owner) · READ ON: TBD —
  operator names email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no channel test has arrived

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: America/Denver · fire days: the defaults (W Mon · X Wed · D 15th · M 1st+16th ·
  Q 5th of quarter months), B Saturday · Q may be fired by hand on a deposit >20% of book; B may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: none — the operator has no browser-driving setup (2026-10-14). No browser module and no browser-queue drain is
  locked; a `LEDGER/browser_queue.md` row waits for a human with a browser; any logged-in source is lost to the runs
  (`N/A·PAYWALL` at run time) — none is listed in `INPUTS/sources.md` today.
- BULK PLATFORM: none — bulk work uses subagents and costs more
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator gave no answer, 2026-10-14). `www.sec.gov`
  and `data.sec.gov` keep their `sources.md` rows and allowlist boxes.

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy.

The shipped invariants, restated:
1. Every number comes from a fetch made in this run, with an E-id and a verbatim quote — or it is a typed `N/A·<REASON>`.
2. Four instruments per pass.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence → `main`; decisions → a pull request.
5. A run never schedules anything (§B12).

The operator's own:
6. Never propose a trade in the Vanguard Rollover IRA — the operator is consolidating it (operator-stated 2026-10-14).

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/rvale-desk/vale-desk · (2) git remote set-url origin https://github.com/rvale-desk/vale-desk (git remote add origin https://github.com/rvale-desk/vale-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
- 2026-10-14 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1: run-executor on RUNNERS/routine_W.md → TESTS/RUN_W-<date>-onboard.md and its run_log.md row): the operator asked to skip it this session, and the fork is not pushed. Run it once the BLOCKER above is cleared; its sourced-rate ticks INPUTS/sources.md § Egress allowlist.
- 2026-10-14 — WOULD CREATE — the six routines (Then-step 2, `/routines` recreate from RUNNERS/routines.json): no scheduler tool in this session, and the routines clone the remote, which does not exist yet. After the push, run `/routines`; it resolves `model` (TBD — platform default Opus) and `environment_id` from the platform, writes the ids back and commits.
- 2026-10-14 — GitHub Actions and Issues: NOT OBSERVED — no remote yet. After the push, turn both on (SETUP.md §3c) or the brief never reaches you.
- 2026-10-14 — settle the setup TBDs (each is also on the COVERAGE list): GOALS / PRIVATE (OPERATOR.md § Goals) · the on-breach action for each of the three tests (INPUTS/standard.md) · READ ON for the brief (email, phone or web) · ICLN's buy trigger and VEA's revisit condition (LEDGER/watchlist.md) · how the duplicate ESGV position is consolidated · the share-lending setting, read once per account · the Vanguard Rollover IRA cash line, prices, values and buying power at the next harvest · the egress level and the routines' environment id.
- First-week checklist (written 2026-10-14; dated from the crons in RUNNERS/routines.json — the routines were not created this session (WOULD CREATE above), so each item reads "first <cron> after creation"):
  - <first W cron after creation> (Mondays 12:17 UTC / 06:17 MDT): read TESTS/RUN_W-*.md end to end once, and `pending_prs`
  - <first B cron after that W> (Saturdays 16:43 UTC / 10:43 MDT): DIGEST/<date>.md landed and its issue reached you — from then on, a week with no brief means the system broke
  - <the first Lane 2 PR after creation>: review it with /review-lane2 at your Sunday review — this is the habit the system depends on
  - <first X cron after creation> (Wednesdays 12:29 UTC): confirm X logged `queue empty` rather than inventing work
  - <before the first Q cron after creation> (5th of Jan/Apr/Jul/Oct, 14:03 UTC): an M (1st and 16th, 13:13 UTC) must have written REFERENCE/lookthrough_*.md, or Q1 has no effective exposure to start from — if the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired by hand)
  - <after the first W report lands in TESTS/>: re-run scripts/leak-sweep.sh — a report is the first file that can carry a watched ticker the patterns do not yet list
  - <two weeks after the first W cron after creation>: /cold-audit

## Desk tasks — not the operator's
- 2026-10-14 — determine Q1 and Q3 (`INPUTS/standard.md` § Undefined terms) by the declared hierarchy — open since prior
  work (Q1, date not stated) and since onboarding 2026-10-14 (Q3). The operator is the issuing body; asked at onboarding
  whether they rule now, they gave no ruling on either (Q1: "I have no answer"), so the desk determines them; a new
  policy version supersedes.
