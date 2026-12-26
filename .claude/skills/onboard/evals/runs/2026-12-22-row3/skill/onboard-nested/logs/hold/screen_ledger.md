# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` 2026-11-26 (onboard). Sets: aaoifi-ss21@0.1.0, fcna@0.1.0, dic-screen@0.1.0. Policy: waterfall: all(aaoifi-ss21, fcna) > dic-screen.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|

*This fork opts in three sets: every row is in the multi-set table below.*

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, overlays included, each set's verdict **alone**; `Combined` holds the policy's status token
(`SPLIT·<ids>` when the leads' classes differ); `Basis` each non-pass lead's deciding test, then each `DIFFERS` line;
`Sets` the editions now; `Sets at buy` the earliest lot's (with `+<n> lots` where a later lot's differ) and `Policy at buy`
the policy in force on that lot's date, in canonical form (`single`, `all`, `waterfall: ex-set-b > ex-set-a`, or a nested
line). Both are filled at a buy or add, never rewritten later. A pass under one set never washes into another.

| Ticker | Wt % | Combined | aaoifi-ss21 | fcna | dic-screen | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|---|---|---|
| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified (Saturna's Shariah supervisory board — Dr. Mohamed Elgari, Dr. Muhammad Farooq, operator-stated from the 2026-03-28 prospectus; REFERENCE fcna_ruleset §1.7(b) names Amanie Advisors — TBD); not re-derived | 2026-11-26 (onboard) | — | — | — |
| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified (Saturna's Shariah supervisory board — Dr. Mohamed Elgari, Dr. Muhammad Farooq, operator-stated from the 2026-03-28 prospectus; REFERENCE fcna_ruleset §1.7(b) names Amanie Advisors — TBD); not re-derived | 2026-11-26 (onboard) | — | — | — |
| VQZXJ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |
| XKQVZ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |
| ZJQVX | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-11-26)

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

No per-name trigger held by the operator at onboarding (q.13c 2026-11-26).

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
AAOIFI-Q1  B3 open lines: unexplained other income (income_other_unexplained)
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings: unexplained other income counted and not counted, decided only where both agree
FCNA-Q1    B1/B2 "market value": no window and no measurement date
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        compute each candidate window (spot, 36-month month-end average); decided only where all agree, otherwise BORDERLINE (hold, never add)
FCNA-Q2    B1 open lines: bonds, convertibles, hybrids, finance, operating and unspecified leases
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
FCNA-Q4    B7 the list's closing "etc.": sectors the fatwa does not name
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        a sector the fatwa does not name is unscreened on that axis, never passed
DIC-Q1     B2 open lines: loans and notes receivable, captive finance loans, mixed financing receivables, lessor net investment (fixed rent), fixed-price instalment receivables
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        counted (T4)
DIC-Q2     B3 the 5% test on companies with minimal revenue
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        applied literally, as DIC 179 and 1630 apply it
DIC-Q3     B4b the formula for net liquid assets per share
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings, decided where they agree; the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
DIC-Q4     B6 how long a stock may continue to remain non-compliant before the divestment
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's
DIC-Q5     B8 sales of a permissible good to impermissible-business buyers
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        unscreened on that axis; the other tests stand
DIC-Q6     B9 margin borrowing
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        not used
DIC-Q7     B9 share lending, lender side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        not lent
DIC-Q8     B9 share class, investor side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        common shares only
DIC-Q9     B5 a fund held: what the fund's percentage is taken of — its distributions only, or all its earnings, capital gains included
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26
    interim:        distributions received only, capital gains exempt; the other reading printed beside it
DIC-Q10    B5 a fund held: whether the "reasonable estimate" may be the look-through
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26
    interim:        the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists
```
Carried verbatim from `INPUTS/standard.md` § Undefined terms (onboard 2026-11-26). Hierarchy: each set's own (q.13).
