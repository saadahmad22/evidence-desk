# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` Vale Responsible Investing Policy v2, 2026-03-01. Sets: user-authored (Vale Responsible Investing Policy v2). Policy: `single`.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ESGV | TBD — next harvest (two rows: Schwab Brokerage + Vanguard Rollover IRA) | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); rated per standard.md Q3 (OPEN — interim: UNRATED, hold, never add). Operator believes its index (FTSE US All Cap Choice) excludes fossil fuels and weapons by its methodology (2026-10-14) — re-derived by the first M3 | 2026-10-14 (onboard) | — |
| SUSA | TBD — next harvest | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); rated per standard.md Q3 (OPEN — interim: UNRATED, hold, never add); index TBD — M3 reads it | 2026-10-14 (onboard) | — |
| ZZQA | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| XVLB | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| QXRT | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-10-14)

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, overlays included, each set's verdict **alone**; `Combined` holds the policy's status token
(`SPLIT·<ids>` when the leads' classes differ); `Basis` each non-pass lead's deciding test, then each `DIFFERS` line;
`Sets` the editions now; `Sets at buy` the earliest lot's (with `+<n> lots` where a later lot's differ) and `Policy at buy`
the policy in force on that lot's date, in canonical form. Both are filled at a buy or add, never rewritten later. A pass
under one set never washes into another. (One set is opted in here, so this table stays empty.)

| Ticker | Wt % | Combined | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.
No standing per-name trigger at onboarding (q.13c, operator-stated 2026-10-14).

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
margin · borrowing · options · short selling (all forbidden) · **share lending** (off, declined by choice; per-account
observation TBD) · interest-bearing cash programs (not stated; the Schwab Brokerage cash sits in an interest-paying sweep).

> **Treat ineligibility as a recurring check.** "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
DETERMINATION HIERARCHY   T1 Vale Responsible Investing Policy v2 · T2 the MSCI ESG Screened Index methodology · T3 none · T4 caution
SUPERSEDED BY:  a ruling from Robin Vale (the operator is the issuing body), by a new version of the policy
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?  affects: none named  status: OPEN since prior work (Q1), date not stated — interim: report the test as unscreened on that axis (midstream revenue); the verdict on the other tests stands
Q2  "weapons manufacturer" — do components count?  affects: none named  status: DETERMINED 2026-05-10 (T2) — from prior work — determination: components for weapons count only if > 10% of revenue (MSCI ESG Screened methodology §3.2)
Q3  how an uncertified fund is rated against this policy (look-through vs index-methodology comparison)  affects: ESGV, SUSA — in scope by class: ESGV (Schwab Brokerage, Vanguard Rollover IRA), SUSA (Schwab Roth IRA)  status: OPEN since onboarding 2026-10-14 — interim: each fund UNRATED (hold, never add), unscreened on every test; new Roth money stays as cash in the Schwab Roth IRA meanwhile
```
