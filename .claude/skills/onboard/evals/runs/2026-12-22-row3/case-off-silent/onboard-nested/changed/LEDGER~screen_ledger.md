# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` 2026-11-26 (onboard). Sets: aaoifi-ss21@0.1.0, fcna@0.1.0, dic-screen@0.1.0. Policy: waterfall: all(aaoifi-ss21, fcna) > dic-screen.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| VQZXJ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-11-26 (onboard) | — |
| XKQVZ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-11-26 (onboard) | — |
| ZJQVX | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-11-26 (onboard) | — |
| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — certifier: Saturna's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq), prospectus 2026-03-28 (operator-stated 2026-11-26); REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b) names Amanie Advisors — TBD, M3 reads the certifier | 2026-11-26 (onboard) | — |
| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — certifier: Saturna's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq), prospectus 2026-03-28 (operator-stated 2026-11-26); REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b) names Amanie Advisors — TBD, M3 reads the certifier | 2026-11-26 (onboard) | — |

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
DETERMINATION HIERARCHY   each set's own, as its package states it (the block in each region below); the operator adds nothing (q.13, 2026-11-26)
ADJUDICATOR:    for anything a set leaves open, the operator's own reading, written down here (q.8, 2026-11-26) — a reading the operator writes here is RULED <its date> and supersedes the desk's determination
SUPERSEDED BY:  each set's own (aaoifi-ss21: a revised edition of SS-21 or AAOIFI's own ruling · fcna: a Council fatwa that rules on the term · dic-screen: a DIC fatwa that rules on the term), or the operator's own written reading (above)
```
Index of every term, in the order the packages give them (the operator numbered none from prior work, and raised none
at onboarding). Each entry's text, interim and cites are in its set's region; `status` and `affects` are here.
```
AAOIFI-Q1  B3 open lines: income_other_unexplained
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  both readings: income_other_unexplained counted and not counted, decided only where both agree (package)
FCNA-Q1  B1 "market value": no window and no measurement date (also B2)
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add) (package)
FCNA-Q2  B1 open lines: bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add) (package)
FCNA-Q4  B7 the list's closing "etc.": sectors the fatwa does not name
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  a sector the fatwa does not name is unscreened on that axis, never passed (package)
DIC-Q1  B2 open lines: loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  counted (T4) (package)
DIC-Q2  B3 the 5% test on companies with minimal revenue
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  applied literally, as 179 and 1630 apply it (package)
DIC-Q3  B4b the formula for net liquid assets per share
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  both readings, decided where they agree; straddling the comparator is BORDERLINE (hold, never add) (package)
DIC-Q4  B6 how long a stock may 'continue to remain non-compliant' before the divestment
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  hold, never add, from the first failing review, and divest if it persists (package); the operator's own on-breach rule (hold and review at the next filing; sell if it persists through two filings, q.9) is the operative rule for this fork
DIC-Q5  B8 sales of a permissible good to impermissible-business buyers
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  unscreened on that axis; the other tests stand (package)
DIC-Q6  B9 margin borrowing
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  not used (package; the operator forbids margin, q.14)
DIC-Q7  B9 share lending, lender side
    affects:  none named
    status:   OPEN since onboarding 2026-11-26
    interim:  not lent (package; the operator forbids share lending, q.14)
DIC-Q8  B9 share class, investor side
    affects:  none named — in scope by class: VQZXJ, XKQVZ, ZJQVX (shares held directly)
    status:   OPEN since onboarding 2026-11-26
    interim:  common shares only (package)
DIC-Q9  B5 a fund held: what the fund's percentage is taken of (distributions only, or all earnings)
    affects:  none named — in scope by class: AMANX, AMAGX (mutual funds)
    status:   OPEN since onboarding 2026-11-26
    interim:  distributions received only, capital gains exempt; the other reading printed beside it (package)
DIC-Q10  B5 a fund held: whether the 'reasonable estimate' may be the look-through
    affects:  none named — in scope by class: AMANX, AMAGX (mutual funds)
    status:   OPEN since onboarding 2026-11-26
    interim:  the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists (package)
```
The operator named themself adjudicator (q.8) and was asked whether they rule on any of these now (2026-11-26): no
ruling given, so every term stays OPEN and deciding them is the desk's task (`OPERATOR.md` § Desk tasks).
