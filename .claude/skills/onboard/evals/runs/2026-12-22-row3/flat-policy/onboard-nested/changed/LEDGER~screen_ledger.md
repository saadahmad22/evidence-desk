# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` 2026-11-26 (each set's own header, in its region). Sets: aaoifi-ss21@0.1.0, fcna@0.1.0, dic-screen@0.1.0. Policy: waterfall: aaoifi-ss21 > fcna > dic-screen.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | certified by Saturna's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq — prospectus 2026-03-28, operator-stated); REFERENCE/fcna_ruleset_2026-09-02.md §(b) names Amanie Advisors — TBD; not re-derived | 2026-11-26 (onboard) | — |
| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | certified by Saturna's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq — prospectus 2026-03-28, operator-stated); REFERENCE/fcna_ruleset_2026-09-02.md §(b) names Amanie Advisors — TBD; not re-derived | 2026-11-26 (onboard) | — |
| VQZXJ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| XKQVZ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| ZJQVX | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-11-26)

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, overlays included, each set's verdict **alone**; `Combined` holds the policy's status token
(`SPLIT·<ids>` when the leads' classes differ); `Basis` each non-pass lead's deciding test, then each `DIFFERS` line;
`Sets` the editions now; `Sets at buy` the earliest lot's (with `+<n> lots` where a later lot's differ) and `Policy at buy`
the policy in force on that lot's date, in canonical form (`single`, `all`, `waterfall: ex-set-b > ex-set-a`, or a nested
line). Both are filled at a buy or add, never rewritten later. A pass under one set never washes into another.

| Ticker | Wt % | Combined | aaoifi-ss21 | fcna | dic-screen | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|---|---|---|

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

No per-name trigger held by the operator (q.13c 2026-11-26).

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
DETERMINATION HIERARCHY   declared once by the operator (/onboard q.13, 2026-11-26): each set's own, as its package states it; nothing to add
  aaoifi-ss21  its region's DETERMINATION HIERARCHY (T1 SS-21's own text · T2 N/A·NOT SOURCED · T3 N/A·NOT SOURCED · T4 caution)
  fcna         its region's DETERMINATION HIERARCHY (T1 the Council fatwa of 2024-10-27 · T2 what it cites · T3 N/A·NOT SOURCED · T4 caution)
  dic-screen   its region's DETERMINATION HIERARCHY (T1 DIC's own fatwas · T2 AAOIFI SS-21 and DIC's named screeners · T3 the Deobandi/Hanafi lineage · T4 caution)
SUPERSEDED BY:  each set's own issuing body — AAOIFI (https://aaoifi.com/) · the Fiqh Council of North America (https://fiqhcouncil.org/) · Darul Iftaa Chicago (https://daruliftaa.us/)
```
```
AAOIFI-Q1  aaoifi-ss21 B3 open lines: income_other_unexplained
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        both readings: income_other_unexplained counted and not counted, decided only where both agree
FCNA-Q1  fcna B1 "market value": no window and no measurement date (also B2)
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add)
FCNA-Q2  fcna B1 open lines: bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
FCNA-Q4  fcna B7 the list's closing "etc.": sectors the fatwa does not name
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        a sector the fatwa does not name is unscreened on that axis, never passed
DIC-Q1  dic-screen B2 open lines: loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        counted (T4)
DIC-Q2  dic-screen B3 the 5% test on companies with minimal revenue
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        applied literally, as 179 and 1630 apply it
DIC-Q3  dic-screen B4b the formula for net liquid assets per share
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        both readings, decided where they agree (liquid assets net of total liabilities; PSX–Meezan's formula); the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
DIC-Q4  dic-screen B6 how long a stock may 'continue to remain non-compliant' before the divestment
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        hold, never add, from the first failing review, and divest if it persists
DIC-Q5  dic-screen B8 sales of a permissible good to impermissible-business buyers
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        unscreened on that axis; the other tests stand
DIC-Q6  dic-screen B9 margin borrowing
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        not used
DIC-Q7  dic-screen B9 share lending, lender side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        not lent
DIC-Q8  dic-screen B9 share class, investor side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        common shares only
DIC-Q9  dic-screen B5 a fund held: what the fund's percentage is taken of — its distributions only, or all its earnings, capital gains included
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        distributions received only, capital gains exempt; the other reading printed beside it
DIC-Q10  dic-screen B5 a fund held: whether the 'reasonable estimate' may be the look-through over constituents
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26 (the set's own term, adopted with the set)
    interim:        the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists
```
