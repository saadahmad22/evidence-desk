# Editing a prompt

Six files. `_CORE.md` is the contract every run loads first; the other five are the runs.

| File | Cadence | One job |
|---|---|---|
| `_CORE.md` | every run | the contract: role, **§B data integrity**, §C the screen pointer, §D compounding, §E output |
| `W_weekly.md` | weekly | monitor what you hold; grade last week's signals |
| `X_deepdive.md` | on demand | one instrument, deeply, to a verdict at a size |
| `D_discovery.md` | monthly | find instruments you do **not** hold |
| `M_monthly.md` | fortnightly (1st and 16th) | review across the month; backtest the theme ledger |
| `Q_allocation.md` | quarterly | turn concentration and verdicts into an allocation |

## Before you change anything

**§B is load-bearing. Read it before editing any prompt, and do not weaken it.** It is the evidence log,
the E-id tagging, the reconciliation step and the typed-`N/A` vocabulary. Every anti-fabrication property of
this system lives there. An earlier version of §B was rewritten to be "clearer" and a cold reviewer found it
had made fabrication *better dressed* — the log looked more authoritative while citing less.

**Read `LESSONS.md` if a rule looks like superstition.** The four-per-pass chunk rule, the floor on candidate
counts, the requirement that period returns come from a performance page — each is a recorded failure, and two
were confirmed by A/B test.

## The rules of editing

1. **A/B test any change you believe in.** `TESTS/CLAUDE.md` has the method. A confident, well-argued change
   to this prompt set once lost its A/B 3–0. Reasoning alone ships regressions.
2. **Never inline the screen.** §C points at `INPUTS/standard.md` on purpose. A threshold pasted into a prompt
   is a threshold that will not be updated when the standard changes. The same holds for a **determination**
   (§C5): it lives in `standard.md` § Undefined terms, where it can be struck the day the issuing body rules — a
   copy in a prompt would outlive the ruling that retired it.
3. **Never inline the portfolio.** Prompts read `INPUTS/portfolio.md`. A ticker list hard-coded into a prompt
   is the single worst failure mode this repo has recorded: the original prompts monitored **ten tickers the
   operator did not own**, for weeks, and produced confident weekly reports about them.
4. **Every table gets a chunk size.** If you add a table, state how many instruments per pass. Four.
5. **Keep the `N/A` vocabulary closed.** `N/A·NOCOVER` · `NOFILING` · `NOTFOUND` · `PAYWALL` · `NOSOURCE`.
   A free-text reason cannot be counted, and the audit line counts them.
6. **Each prompt ends in a LEDGER PATCH** in the schema at its own bottom. That patch is the next run's input;
   changing its shape is changing an interface. If you change it, say so in the patch itself.
7. **Placeholders:** `FND1`–`FND5` are funds, `AAA`–`PPP` operating companies — **several of which are also
   real tickers** (AAA, DDD, GGG, MMM are listed). Fine inside a prompt, which never fetches them; in the
   `LEDGER/` templates they are written `EX-AAA` so a scaffolded ledger can be swept for them and a run can
   never fetch one. No real ticker belongs in a prompt.

## What a good prompt edit looks like
Small, testable, and stated as a hypothesis: *"I think X causes Y; here is the A/B that would show it."*
The prompts are long because each paragraph is load-bearing, not because length is a virtue — if you can cut
something and the A/B holds, cut it.
