# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26.

## Environment (Group 0)
- selftest: 1233 passed, 38 failed, 0 skipped (2026-11-26, `--no-gh-login`; no ✗ on any hook, on git or on the commit email — the 38 are in § Open) · platform: NOT OBSERVED — no scheduler tool (RemoteTrigger, CronList) in this session, so no list call was possible; on the coverage list · browser tool in this session:
  none in the tool list (not exercised) — the host's, not the operator's (that is § Tooling `BROWSER:`)
- timezone: Asia/Dubai (operator: Dubai; read back and confirmed 2026-11-26) · TODAY: 2026-11-26 · egress: Full — operator-stated 2026-11-26, unobserved (the smoke run is the observation)
- check-ignore: observed 2026-11-26 before q.1b — `INPUTS/standard.md`, `LEDGER/run_log.md`, `.leak-patterns`, `OPERATOR.md`, `DIGEST/2000-01-01.md` were all ignored; q.1b deleted the template-only ignore block and the same command prints nothing.
- stated: run TBD — the tools granted to the first routine (operator did not state them, q.29 2026-11-26; `modules.lock.json` grants nothing that is not on this line)

## Goals (Group A, q.2a)
- GOALS: TBD — the operator did not say what the desk is for (q.2a, 2026-11-26); every later group stays open
- PRIVATE: the holdings (always); anything beyond them: TBD — the operator did not name more (q.2a); the names list is Group J's

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — the operator believes some signal leads price but did not name it (TBD — operator names it; also `LEDGER/themes.md`) · DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running (operator-stated 2026-11-26; also in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep (operator: keep every step, 2026-11-26)
- HOUSE RULES: none beyond § Standing constraints (operator named none, 2026-11-26)

> **An optional house rule, as an example — delete it if it is not yours.** *Research properly, both ways.*
> (1) **No buy without a full re-derivation:** before a BUY ticket issues, every debt and interest-bearing line of
> the latest filing is enumerated, the screen is recorded line by line in `LEDGER/screen_ledger.md`, and — where
> the standard names independent screeners — their live verdicts are checked, with any disagreement explained
> before the ticket. (2) **No vague no-buy:** a name that passes the screen is never parked on "risky",
> "uncertain", "not yet" or "play it safe"; every "not now" and every rejection names a sourced reason (a failed
> test with its number, a thesis flaw with evidence, a rule with its arithmetic) or the exact missing fact and the
> desk's own task to get it.
> *Why it is offered here and not in `RUNNERS/_SHARED.md`:* it came from a reference-system approval made on a screen
> that read one balance-sheet tag, later reversed by a full read (`LESSONS.md` §21). Written as a numbered
> contract rule it **tied** its A/B against the shipped rules — both variants at the scorer's ceiling, the blind
> judges slightly preferring the shorter rules — so the contract does not carry it (`LESSONS.md` §32). As a house
> rule it records how this operator wants the work done.

## Review (q.28)
- WHO: Rae Imani (the operator, themself) · CADENCE: weekly, Saturday mornings (Asia/Dubai) · HOW: `/review-lane2`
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
- BRIEF FIRES: Mondays 16:43 UTC (20:43 Dubai), B's default (the operator had no preference on a day before the Saturday review; the brief is then up to five days old on Saturday — a Friday evening time can be chosen later with `/onboard change schedule`) · MENTIONS: rimani-desk · READ ON: TBD — the operator did not say where they read GitHub notifications
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no brief has been posted

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: Asia/Dubai · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-11-26; not observed in this session; the facts that make it work — signed-in sites, extension enabled — not given: TBD — operator states them)
- BULK PLATFORM: none — bulk work uses subagents and costs more   ← /offload-bulk reads this line
- SEC_USER_AGENT: not known, treated as not set — runs read balance
  sheets by hand   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy.
1. Every number comes from a fetch made in this run with an evidence id and a verbatim quote, or it is a typed `N/A·<REASON>`; never from memory.
2. Chunk every table: four instruments per pass.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. Never trade in the Interactive Brokers account except to invest its cash (operator-stated 2026-11-26).
6. Analysis, not advice; no trade is executed by a run; a run schedules nothing.

## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote: (1) the private repo at https://github.com/rimani-desk/rimani-desk exists and is empty (operator-stated); this clone's `origin` is only a local stand-in, which `gh` cannot read, so `isPrivate` was never observed · (2) git remote set-url origin https://github.com/rimani-desk/rimani-desk · (3) gh repo view "$(git remote get-url origin)" --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it, from your own terminal) · (7) git fetch -q origin && git log --oneline origin/main..main → empty. `source` in `RUNNERS/routines.json` is the bare URL above: push not yet verified.
- 2026-11-26 — the project's own self-test: 1233 passed, 38 failed. None is a hook, git or the commit email. The failures are checks that need files this copy lacks or that read the shipped tree (module_check admissions ×14, a missing script path ×14, glossary_check, agent_commands_check, build_catalog INDEX, new_module and business_reading selftests, one leak-sweep template case). Re-run `bash scripts/harness-selftest.sh` from your own terminal once pushed.
- 2026-11-26 — platform reachability: NOT OBSERVED — no scheduler tool in this session; re-run `/routines` from a live session.
- 2026-11-26 — SKIPPED-FOR-EVAL — smoke run (Then-step 1): no outside access in this session; run one manual W, non-compounding (`TESTS/RUN_W-<date>-onboard.md`), after the push; the egress boxes in `INPUTS/sources.md` stay unticked until then.
- 2026-11-26 — WOULD CREATE — the six routines (Then-step 2): no scheduler platform in this session. Run `/routines` after the push; it writes the ids back.
- 2026-11-26 — holdings are stale: AS_OF 2026-10-10 is 47 days before today. Run `/harvest-portfolio` at your next positions copy; prices, values, weights and `BUYING POWER` are TBD until then.
- 2026-11-26 — Interactive Brokers cash ($3,000.00 as of 2026-10-10): you wanted it invested within a month; nothing in the desk does that for you. Tell the desk if the plan changed.
- 2026-11-26 — placement: the paste has AMANX (fund) in the taxable account and ZJQVX (single stock) in the IRA, against your rule (funds in the IRA, single stocks in taxable). Nothing was moved; the first Q reads it.
- 2026-11-26 — settings to read once, per account: lending, interest-bearing cash and margin at Merrill Edge taxable, Merrill Edge Traditional IRA and Interactive Brokers (`/verify-conduct`); written as "off" by your choice, not yet observed.
- 2026-11-26 — to name when you can (each is `TBD` in a file, none blocks a run): what the desk is for and anything else private (q.2a) · a trigger for AMDWX and the revisit condition for ACWI · the adjustment option under the waterfall policy · funds' published purification document · which companies pay or owe nothing on dividends · position caps (single name, sector or factor) and share-size rule · what may fund each sleeve · the signal you believe leads price · where you read notifications · the browser's facts · the tools granted to the first routine · the Amana funds' index and divergence cells (M3 reads them).

**First-week checklist** (written 2026-11-26; the routines were not created in this session, so every date reads from the first cron after creation, not from a calendar day):
- [ ] after the first scheduled W (`<first Mon 12:17 UTC after creation>`): read `TESTS/RUN_W-*.md` end to end once, and `pending_prs`
- [ ] the first brief (B, `<first Mon 16:43 UTC after creation>`, hours after that W): `DIGEST/<date>.md` landed and its issue reached you by email or phone — from then on, a week with no brief means the system broke
- [ ] the first Lane 2 PR: review it with `/review-lane2` on your Saturday morning — this is the habit the system depends on
- [ ] the first Wednesday (`<first Wed 12:29 UTC after creation>`): confirm X logged `queue empty` rather than inventing work
- [ ] before the first Q (`<first 5 Jan/Apr/Jul/Oct 14:03 UTC after creation>`): an M (`<1st or 16th, 13:13 UTC>`) must have written `REFERENCE/lookthrough_*.md`, or Q1 has no effective exposure to start from; if the first M has not fired by then, say so here rather than firing M by hand (only Q and B may be fired by hand)
- [ ] after the first W report lands in `TESTS/`: re-run `scripts/leak-sweep.sh` — a report is the first file that can carry a watched ticker the patterns do not yet list
- [ ] two weeks in: `/cold-audit`

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-11-26 — determine the 22 `OPEN` terms of `INPUTS/standard.md` (`FCNA-Q`, `DIC-Q`, `MSCI-Q` entries) by the declared hierarchy — open since 2026-11-26 (onboarding)
- 2026-11-26 — read `INPUTS/standard.md` § msci-islamic-m: its VERIFIED line is dated 2026-12-30, after today's onboarding date; check the package's date against its source
