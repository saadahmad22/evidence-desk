# OPERATOR.md — the operator's own file
**Committed in a private fork.** Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: 2026-11-26.

## Environment (Group 0)
- selftest: 1237 passed, 34 failed, 0 skipped (--no-gh-login), 2026-11-26 · platform reachability: NOT OBSERVED — this setup session may not call the scheduler · browser tool in this session: none (judged from the tool list, not exercised)
- timezone: Asia/Dubai · TODAY at setup: 2026-11-26 · egress: Full — operator-stated 2026-11-26, unobserved
- check-ignore before q.1b: the template's ignore block matched the operator's files; block deleted
- stated: run TBD — the tools granted to the first routine

## Goals (Group A, q.2a)
- GOALS: TBD — operator says what the desk is for (no preference given 2026-11-26)
- PRIVATE: TBD — anything beyond the holdings (no preference given 2026-11-26)

## Philosophy (Group G)
- HORIZON: 20 years
- SIGNAL BELIEF: yes, signals lead price (which signal: not named) · DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running
- W6 hidden-catalyst step: keep

## Review (q.28)
- WHO: the operator · CADENCE: Saturday mornings · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED: told at setup 2026-11-26 — if nobody reviews, evidence accumulates correctly and no decision takes effect.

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
- BRIEF FIRES: Mondays 16:43 UTC (20:43 Asia/Dubai) · MENTIONS: rimani-desk · READ ON: TBD — email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not tested

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: Asia/Dubai · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-11-26; not available to cloud runs)
- BULK PLATFORM: none — bulk work uses subagents and costs more
- SEC_USER_AGENT: not set — runs read balance sheets by hand

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy.
1. Every number comes from a fetch made in this run, or is a typed `N/A`.
2. Four instruments per pass, never the whole book at once.
3. Evidence goes to `main`; decisions go to a pull request.
4. A run never schedules anything and never trades.
5. Never trade in the Interactive Brokers account except to invest its cash.

## Open — dated, owned by the operator
2026-11-26 — BLOCKER — not pushed, no remote (origin is a local stand-in, so privacy cannot be read): (1) the empty private repo exists at https://github.com/rimani-desk/rimani-desk (operator-stated) · (2) point origin at it (git remote set-url) · (3) read it as private with gh repo view, field isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the upload carries .github/workflows/; over SSH skip) · (6) from your own terminal, upload main with the Lane 2 override: the exact command is in .claude/skills/onboard/SKILL.md § Finish · (7) git fetch -q origin && git log --oneline origin/main..main → empty

- 2026-11-26 — SKIPPED-FOR-EVAL — smoke run (W, non-compounding): no platform in this session.
- 2026-11-26 — WOULD CREATE — the six routines from `RUNNERS/routines.json` (`/routines`, once the copy is on GitHub): no platform in this session.
- 2026-11-26 — harvest holdings: the list is 47 days old (2026-10-10) against a two-week habit; no prices or values yet.
- by 2026-12-26 — invest the Interactive Brokers cash (your "within a month", stated 2026-11-26).
- 2026-11-26 — placement: AMANX sits in taxable and ZJQVX in the IRA, against "funds in the IRA, single stocks in taxable".
- 2026-11-26 — read the share-lending setting once in each of the three accounts.
- 2026-11-26 — name which screen's amount purification follows (larger, each, or top group's); and whether any account's interest is given away.
- 2026-11-26 — self-test: 34 checks failed, none of them a hook, git or the commit email; several name missing `evals/` files. Lines: new_module.py, glossary_check.py, agent_commands_check.py, terms_check.py, the eval scorers, evalkit.py, verifier-eval, render_transcript.py, test_browser.py, module_check.py (13 manifests).
- 2026-11-26 — the MSCI set says it was read on 2026-12-30, a date after this setup: check the clock or the package.
- TBD: purpose of the desk and anything private beyond holdings · READ ON for the brief · model and environment id · AMDWX trigger · ACWI revisit condition · which signal · small-bet holdings (none assumed) · duplicates, share-size, factor and exit rules · funds' index and lending terms · the tools the routines get (`stated: run`) · `source` not yet verified.
- after the first scheduled W (<first `17 12 * * 1` after creation>): read `TESTS/RUN_W-*.md` end to end, and `pending_prs`.
- first brief (<first `43 16 * * 1` after creation>): `DIGEST/<date>.md` landed and its issue reached you; from then on a week with no brief means something broke.
- first decision PR (<when it opens>): review with `/review-lane2`.
- first Wednesday (<first `29 12 * * 3` after creation>): X logged `queue empty`.
- before the first Q (<first `3 14 5 1,4,7,10 *` after creation>): an M must have written `REFERENCE/lookthrough_*.md`.
- after the first W report lands (<after creation>): re-run `scripts/leak-sweep.sh`.
- two weeks after creation: `/cold-audit`.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.

- 2026-11-26 — determine FCNA-Q1, Q2, Q4 · DIC-Q1..Q11 · MSCI-Q1..Q8 by each set's declared hierarchy — open since 2026-11-26. The operator's own reading, once written, is their adjudicator.
