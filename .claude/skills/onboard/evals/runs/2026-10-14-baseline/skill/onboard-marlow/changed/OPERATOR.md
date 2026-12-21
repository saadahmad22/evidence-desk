# OPERATOR.md — the operator's own file
**Committed in this private fork** (`/onboard` Group A q.1b). Everything an agent needs to know about the operator
that is not derivable from the code or the ledger lives here — not in an assistant's memory, where it goes stale
silently. Last reviewed: 2026-10-14 (onboard).

## Environment (Group 0)
- TODAY: 2026-10-14 — the operator's local calendar date in Europe/London (10:00 local at onboarding), fixed once;
  `run_id: ONBOARD-2026-10-14`, every `since` date and every `(onboard)` stamp use it
- timezone: Europe/London (asked at Group 0, 2026-10-14; `routines.json` `operator_timezone` reuses it)
- selftest: `scripts/harness-selftest.sh` 2026-10-14 — RESULT: 240 passed, 0 failed (one ⚠: no `.leak-patterns`
  yet — expected until Group J). Prerequisites ✓ bash, git, python3, gh authenticated (the host's own login — it does
  not resolve this clone's origin, a local path), commit email no-reply, settings.json parses, every hook executable,
  git pre-push hook installed and current
- platform reachability: NOT OBSERVED — this session has no scheduler tool (no RemoteTrigger or routine list call;
  the eval harness forbids network tools), so no routine was listed and none without a cron could be checked
- browser tool in this session: present in the tool list — the Claude Browser pane (`mcp__Claude_Browser__*`) and
  Claude in Chrome (`mcp__claude-in-chrome__*`, deferred); judged from the tool list, not exercised — the host's, not
  the operator's (that is § Tooling `BROWSER:`)
- check-ignore (2026-10-14, before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns
  OPERATOR.md DIGEST/2000-01-01.md` printed all five paths — the template's ignore block; q.1b deletes it
- egress: operator-stated Full (2026-10-14) — unobserved; the smoke run's sourced-rate is the observation

## Philosophy (Group G)
Beliefs only; the operator's rules are in § Standing constraints (q.22–q.24, operator-stated 2026-10-14).
- HORIZON: 20 years
- SIGNAL BELIEF: yes — the operator believes signals lead price ("Yes, I believe in signals"); the thesis backtested is
  the mandate's — themes surfaced from SSRN finance and arXiv q-fin lead their mapped baskets (`LEDGER/themes.md`) ·
  DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running — also in `LEDGER/scorecard.md`
- W6 hidden-catalyst step: keep ("keep every step") — it is allowed to return nothing
- HOUSE RULES: none held as beliefs — see § Standing constraints (the template's optional example house rule was not
  adopted and is removed)

## Review (q.28)
- WHO: Kit Marlow (kmarlow-desk), the operator, reviews his own PRs · CADENCE: weekly, Saturday mornings
  (operator-stated 2026-10-14) · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED (said aloud at onboarding, 2026-10-14): if nobody reviews, evidence accumulates correctly and
  no decision takes effect.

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
- BRIEF FIRES: Mondays 16:43 UTC (16:43 GMT / 17:43 BST), from `routines.json` — B's default. At q.28 a Friday brief
  (16:43 UTC, after the week's W and X and before the Saturday-morning review) was proposed; the operator stated no
  preference, so with no yes B keeps its default, and a Monday brief is five days old by Saturday · MENTIONS:
  kmarlow-desk (the repository owner; no organisation, so no `BRIEF_MENTION`) · READ ON: TBD — the operator names
  email, phone or web

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: Europe/London · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.
- platform: Claude Code cloud routines · model: the platform default (operator-stated 2026-10-14) — `/routines`
  resolves the id from the platform's own model list at creation and writes it back · environment id: unknown yet ·
  crons are UTC and never move; each cadence string gives GMT / BST · fire days: the defaults (q.27) · no operator
  additions to the routine prompts (q.26b)

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-10-14) — drains
  `LEDGER/browser_queue.md` with `/drain-browser-queue`; no further facts stated (logins, profile)
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not set — runs read balance sheets by hand (the default; the operator stated no preference, q.30b
  2026-10-14)   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed.
  `www.sec.gov` and `data.sec.gov` keep their `INPUTS/sources.md` rows and egress boxes either way

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

**The shipped invariants, restated first** (`CLAUDE.md`, `RUNNERS/_SHARED.md`):
1. Every number comes from a fetch made in this run, with an evidence id and a verbatim quote — or it is a typed
   `N/A·<REASON>`. Never from memory; never from a prior run unless tagged as carried.
2. Chunk every table: four instruments per pass, never the whole book at once.
3. A table of honest N/As is a successful run; an invented number is a failed run (under 70% sourced: Lane 1 only,
   `run_usable: false`, no PR).
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything — no routine, reminder, trigger or wake-up (§B12).
6. Analysis, not advice: no run phrases output as a recommendation to buy or sell, and no run executes a trade.
7. A run never edits `PROMPTS/`, `RUNNERS/`, `INPUTS/` or any `CLAUDE.md`.

**The operator's, added (q.25, 2026-10-14):**
8. Never trade in the Interactive Brokers account except to invest its cash.

**Drift window (`RUNNERS/_SHARED.md` §B14 reads it here):** a holding that breaches a test is held and reviewed at the
next filing, and sold if the breach persists through two filings (operator-stated q.9, 2026-10-14; the `On breach`
column of `INPUTS/standard.md`).

## Open — dated, owned by the operator
- 2026-10-14 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/kmarlow-desk/marlow-desk · (2) git remote set-url origin https://github.com/kmarlow-desk/marlow-desk (git remote add origin https://github.com/kmarlow-desk/marlow-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
  - why: this clone's origin is a local path (a stand-in), which `gh` cannot resolve, so `isPrivate` was never read and
    nothing was pushed; the routines clone the remote, so until step (7) prints nothing they see the bare template. The
    operator states the repo at step (1) already exists, empty and private (2026-10-14) — not verified from here.
- 2026-10-14 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1): skipped in this session at the operator's request (no
  platform here), and the fork is not pushed. After the BLOCKER's step (7): spawn `run-executor` on
  `RUNNERS/routine_W.md` with the report path `TESTS/RUN_W-<that date>-onboard.md`, commit the report and its
  `run_log.md` row (`onboard: smoke run`), push, read its audit line (sourced-rate ≥70%, E-count = distinct URLs, typed
  N/As present) and tick `INPUTS/sources.md` § Egress allowlist from its sourced-rate.
- 2026-10-14 — WOULD CREATE — the six routines (Then-step 2): no scheduler tool in this session. After the smoke run:
  `/routines` recreate from `RUNNERS/routines.json` — it resolves `model` (the platform default) with a yes, writes each
  new id back, commits `onboard: routine ids` and pushes; read back each `next_run_at` against a clock, and confirm no
  routine was granted a scheduling tool or kept a connector beyond `mcp_connections`.
- 2026-10-14 — the Interactive Brokers cash ($3,000.00): the operator wants it invested within a month (stated
  2026-10-14). The first scheduled Q is the first `3 14 5 1,4,7,10 *` after the routines are created, and Q may be
  fired by hand only on a deposit above 20% of the book (§ Cadence) — whether this cash meets that is the operator's
  call once the next harvest prices the book. Standing rule: that account trades only to invest its cash.
- 2026-10-14 — onboarding TBDs only the operator can settle (each is on the COVERAGE list): read the lending setting
  in each of the three accounts and the Interactive Brokers interest setting once (standing rule: off) · whether
  futures, forwards, CFDs and share classes are restricted · `BLOCKLIST` · when SS-21 was last checked unchanged ·
  whether SS-21 3/19 (tangible-assets floor) applies · whether the placement rule moves AMANX and XJMV or binds new buys
  only, and whether it covers the Interactive Brokers pot · routing of new money between sleeves · `DISPOSE-IN-FULL` ·
  a trigger for AMDWX and a revisit condition for ACWI · `READ ON` · the environment id once it exists
**First-week checklist** (written 2026-10-14). The routines were not created in this session (Then-step 2 is WOULD
CREATE above), so each date is written as the first cron after creation, from `RUNNERS/routines.json` (UTC):
- `<first 17 12 * * 1 after creation>` — after the first scheduled W: read `TESTS/RUN_W-*.md` end to end once, and
  `pending_prs` in `LEDGER/last_run.md`
- `<first 43 16 * * 1 after creation>` — the first brief (B, after that W): `DIGEST/<date>.md` landed and its issue
  reached the operator (READ ON is still TBD) — from then on, a week with no brief means the system broke
- `<first Saturday after the first PR a routine opens>` — the first Lane 2 PR: review it with `/review-lane2` — this is
  the habit the system depends on
- `<first 29 12 * * 3 after creation>` — the first Wednesday: confirm X logged `queue empty` rather than inventing work
- `<first 3 14 5 1,4,7,10 * after creation>` — before the first Q: an M (`<first 13 13 1,16 * * after creation>`) must
  have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from — if the first M has not
  fired by then, say so here rather than firing M by hand (only Q and B may be fired by hand)
- `<first 17 12 * * 1 after creation>` — after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` —
  a report is the first file that can carry a watched ticker the patterns do not yet list
- `<14 days after creation>` — two weeks in: `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.
- 2026-10-14 — determine Q2..Q4 by the declared hierarchy — open since prior work (Q2, date not stated); Q3 and Q4
  since onboarding 2026-10-14 (`INPUTS/standard.md` § Undefined terms)
- 2026-10-14 — quote the T1 source behind DET Q1 (AAOIFI SS-21 §3/4 commentary, the operator's 2026-08-15
  determination): REFERENCE reads clauses 3/4/2–3/4/3 as giving no period, so the commentary's own words belong in
  the entry's `tiers:` line
- 2026-10-14 — settle which board certifies AMANX and AMAGX — the operator names Saturna's Shariah supervisory board
  (Dr. Mohamed Elgari, Dr. Muhammad Farooq; prospectus dated 2026-03-28), REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b)
  names Amanie Advisors: a fact, read from the current prospectus or SAI with an E-id (M3 re-verifies `lends?` there too)
