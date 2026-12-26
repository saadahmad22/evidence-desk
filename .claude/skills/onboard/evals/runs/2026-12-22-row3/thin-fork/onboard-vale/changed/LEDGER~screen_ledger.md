# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` Vale Responsible Investing Policy v2 (2026-03-01). Sets: `SETS: user-authored (Vale Responsible Investing Policy v2)`. Policy: single.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZZQA | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-10-14 (onboard) | — |
| XVLB | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-10-14 (onboard) | — |
| QXRT | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-10-14 (onboard) | — |
| ESGV | TBD — next harvest | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); rated per Q4 (OPEN) — rows in Schwab Brokerage and Vanguard Rollover IRA | 2026-10-14 (onboard) | — |
| SUSA | TBD — next harvest | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); rated per Q4 (OPEN) | 2026-10-14 (onboard) | — |

operator knows of no failure and has no open compliance action (q.13b 2026-10-14)

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, overlays included, each set's verdict **alone**; `Combined` holds the policy's status token
(`SPLIT·<ids>` when the leads' classes differ); `Basis` each non-pass lead's deciding test, then each `DIFFERS` line;
`Sets` the editions now; `Sets at buy` the earliest lot's (with `+<n> lots` where a later lot's differ) and `Policy at buy`
the policy in force on that lot's date, in canonical form (`single`, `all`, `waterfall: ex-set-b > ex-set-a`, or a nested
line). Both are filled at a buy or add, never rewritten later. A pass under one set never washes into another.

| Ticker | Wt % | Combined | ex-set-a | ex-set-b | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|---|---|

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

No standing per-name trigger on a held name (operator-stated, q.13c 2026-10-14).

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?
    affects:        none named (operator: nothing held today)
    status:         OPEN since prior work (Q1), date not stated
    interim:        report the test as unscreened on that axis; the verdict on the other tests stands
    determination:  —
    tiers:          —
    revisable if:   the operator rules (a new policy version)
    waits on fact:  none

Q2  "weapons manufacturer" — do components count?
    affects:        none named
    status:         DETERMINED 2026-05-10 (T2) — from prior work
    determination:  components for weapons count only if > 10% of revenue
    tiers:          T1 silent (operator's note) · T2 MSCI ESG Screened Index methodology §3.2 — cited in the operator's note of 2026-05-10; not re-fetched at onboarding
    revisable if:   the operator rules (a new policy version) · the T2 source changes
    waits on fact:  none

Q3  test 2 (revenue from excluded activities) — over which period is revenue measured? (the policy states none)
    affects:        none named — in scope by class: the direct operating-company rows ZZQA, XVLB, QXRT
    status:         OPEN since onboarding 2026-10-14
    interim:        compute the test on each candidate window (the latest fiscal year; the trailing four quarters); where all sit on one side of the limit the test is decided; only a straddle is BORDERLINE
    determination:  —
    tiers:          —
    revisable if:   the operator rules (a new policy version)
    waits on fact:  none

Q4  how is a fund no body certifies rated against this policy — a look-through of its holdings, or a comparison of its index methodology?
    affects:        ESGV, SUSA — in scope by class: the equity ETFs ESGV (Schwab Brokerage, Vanguard Rollover IRA), SUSA (Schwab Roth IRA)
    status:         OPEN since onboarding 2026-10-14
    interim:        until determined, each fund is UNRATED — hold, never add; new money the funding rule sends to funds (the Roth IRA's monthly $500) stays as cash in the Roth IRA meanwhile (the default of q.15b's two options, taken 2026-10-14 when the operator did not choose; it replaces the earlier interim "report the test as unscreened on that axis", which blocked the only stated destination for new money)
    determination:  —
    tiers:          —
    revisable if:   the operator rules (a new policy version)
    waits on fact:  none
```
