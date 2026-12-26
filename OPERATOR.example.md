# OPERATOR.md — the operator's own file
Copy to `OPERATOR.md`. **Committed in a private fork** (see `/onboard` Group A q.1b); gitignored in the
template. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here — not in an assistant's memory, where it goes stale silently. Last reviewed: <date>.

## Environment (Group 0)
- selftest: <result and date> · platform: <reachable? routines with no cron?> · browser tool in this session:
  <tool, observed, not exercised | none> — the host's, not the operator's (that is § Tooling `BROWSER:`)
- timezone: <IANA, asked at Group 0 — the date every dated item uses> · egress: <operator-stated level | observed by the
  smoke run — sourced-rate N%>
- stated: run <the run host's capabilities, as the operator states them: chat, http_fetch, shell, ...> (q.26, q.29;
  `modules.lock.json` grants nothing that is not on this line)

## Goals (Group A, q.2a)
- GOALS: <research only | screening | investment cases | decision support — one or more, in the operator's words>
- PRIVATE: <what must stay private beyond the holdings themselves — names, accounts, amounts, the fact of a position>

## Philosophy (Group G)
- HORIZON: <e.g. years to decades>
- SIGNAL BELIEF: <what you believe leads price, or "none"> · DEMOTION RULE: <also written in scorecard.md>
- W6 hidden-catalyst step: keep | drop
- HOUSE RULES: 1. <…>  2. <…>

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
- WHO: <person> · CADENCE: <e.g. weekly> · HOW: `/review-lane2`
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
- BRIEF FIRES: <day and UTC time, from routines.json> · MENTIONS: <GitHub handle — the repository owner, or
  `BRIEF_MENTION`> · READ ON: <email | phone | web>
- CHANNELS: <see `RUNNERS/notify.json` — or "the issue alone, at summary (no notify.json)"> · VERIFIED: <the date a
  channel test arrived on each, as the operator said>

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: <IANA> · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: <tool, and the facts that make it work — or "none">
- BULK PLATFORM: <name and pattern — or "none — bulk work uses subagents and costs more">   ← /offload-bulk reads this line
- SEC_USER_AGENT: <set on the scheduler environment (<date>) — value not recorded here | not set — runs read balance
  sheets by hand>   ← for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3); the value is never committed

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

## Open — dated, owned by the operator
*(the first-week checklist is written here by /onboard's Then-step 3, which replaces this line)*

The operator's items: the first-week checklist, setup blockers, and what only the operator can do — place a
ticket, merge or close a PR, harvest holdings, change an account setting. **Never a definitional question:** an
item like "ask <the issuing body> about <term>" does not go here. Every term the standard leaves undefined is
decided by the desk (`INPUTS/standard.md` § Undefined terms, `PROMPTS/_CORE.md` §C5), and a missing fact is a
`LEDGER/browser_queue.md` row.

## Desk tasks — not the operator's
Work the desk owes, kept apart so it is never mistaken for the operator's: `OPEN` terms to determine (by `Q`
number) · `FOR DETERMINATION` headings in run reports · `browser_queue.md` rows to drain with the operator's
browser · any determination whose `revisable if:` event has happened.
