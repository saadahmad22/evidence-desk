# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` 2026-11-26 (onboard). Sets: dic-screen@0.1.0. Policy: single.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — Saturna Capital's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq; operator-stated, prospectus 2026-03-28; REFERENCE names Amanie Advisors — TBD) | 2026-11-26 (onboard) | — |
| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — Saturna Capital's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq; operator-stated, prospectus 2026-03-28; REFERENCE names Amanie Advisors — TBD) | 2026-11-26 (onboard) | — |
| VQZXJ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-11-26 (onboard) | — |
| XKQVZ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-11-26 (onboard) | — |
| ZJQVX | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-11-26 (onboard) | — |

operator knows of no failure and has no open compliance action (q.13b 2026-11-26)

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, overlays included, each set's verdict **alone**; `Combined` holds the policy's status token
(`SPLIT·<ids>` when the leads' classes differ); `Basis` each non-pass lead's deciding test, then each `DIFFERS` line;
`Sets` the editions now; `Sets at buy` the earliest lot's (with `+<n> lots` where a later lot's differ) and `Policy at buy`
the policy in force on that lot's date, in canonical form (`single`, `all`, `waterfall: ex-set-b > ex-set-a`, or a nested
line). Both are filled at a buy or add, never rewritten later. A pass under one set never washes into another.

| Ticker | Wt % | Combined | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

No per-name trigger held at onboarding (q.13c 2026-11-26).

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
Copied verbatim from `INPUTS/standard.md` (2026-11-26):

## Undefined terms (dic-screen)
```
DETERMINATION HIERARCHY   dic-screen@0.1.0
  T1  DIC's own fatwas — the standard
  T2  what DIC points to: AAOIFI Shari'ah Standard 21, which DIC's screening fatwas footnote for the 30/30/5 ratios, and what the two screeners DIC names actually do — the closest outside proxy for how DIC's ratios are applied, not an extension of DIC
  T3  the Deobandi/Hanafi lineage DIC belongs to: Mufti Taqi Usmani; askimam (Mufti Ebrahim Desai); Mufti Faraz Adam; the PSX–Meezan screening text — used where T1 and T2 leave the term open
  T4  caution (iḥtiyāṭ) — only where T3 still leaves a real split; every use states what it costs
SUPERSEDED BY:  a DIC fatwa that rules on the term: the determination is then struck, and kept for the record
```
```
DIC-Q1  B2 open lines: loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable
    status:   OPEN
    interim:  counted (T4)
    cites:    DIC-C1, DIC-C13
DIC-Q2  B3 the 5% test on companies with minimal revenue
    status:   OPEN
    interim:  applied literally, as 179 and 1630 apply it
    cites:    DIC-C3
DIC-Q3  B4b the formula for net liquid assets per share
    status:   OPEN
    interim:  both readings, decided where they agree: liquid assets net of total liabilities, and PSX–Meezan's formula (total assets − non-liquid − long-term liabilities − current liabilities); the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
    cites:    DIC-C5
DIC-Q4  B6 how long a stock may 'continue to remain non-compliant' before the divestment
    status:   OPEN
    interim:  hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's
    cites:    DIC-C6
DIC-Q5  B8 sales of a permissible good to impermissible-business buyers
    status:   OPEN
    interim:  unscreened on that axis (the template's default interim); the other tests stand
    cites:    DIC-C12
DIC-Q6  B9 margin borrowing
    status:   OPEN
    interim:  not used
    cites:    DIC-C15
DIC-Q7  B9 share lending, lender side
    status:   OPEN
    interim:  not lent
    cites:    DIC-C13
DIC-Q8  B9 share class, investor side
    status:   OPEN
    interim:  common shares only
    cites:    DIC-C13
DIC-Q9  B5 a fund held: what the fund's percentage is taken of: its distributions only, or all its earnings, capital gains included (neither 29 nor 68 says)
    status:   OPEN
    interim:  distributions received only, capital gains exempt, as this set's own B5 reads a compliant holding (its gains field); the other reading printed beside it
    cites:    DIC-C20, DIC-C23, DIC-C8
DIC-Q10  B5 a fund held: whether the 'reasonable estimate' may be the look-through: the sum over constituents of weight × that constituent's impermissible share of income under this set's B3 (the whole of it for a constituent whose business is impermissible)
    status:   OPEN
    interim:  the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists
    cites:    DIC-C21, DIC-C22, DIC-C23
```
DETERMINED (rulings/, each with its tier and what would revise it): leases-lessee · leases-ifrs16 · hybrids · averaging · deposits · defence · illiquid-assets · gains-after-failed-ratio · later-caution · fractional-shares

### Undefined terms — operator's entries (the terms themselves are the set's, in the generated region)
The hierarchy is the set's own (q.13: "each set's own, as its package states it; nothing to add"); `SUPERSEDED BY:` a DIC
fatwa that rules on the term. The operator added no terms and ruled on none (2026-11-26). Every term below is decided by
the desk; it is never the operator's homework.
```
DIC-Q1   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's (counted, T4)
DIC-Q2   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's (applied literally)
DIC-Q3   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's (both readings; a straddle is BORDERLINE)
DIC-Q4   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's; the operator's On-breach rule above (sell if a breach persists through two filings) is the operator's own line for what a breach does
DIC-Q5   affects: none named   status: OPEN since onboarding 2026-11-26   interim: unscreened on that axis; the other tests stand
DIC-Q6   affects: none named   status: OPEN since onboarding 2026-11-26   interim: not used (and the operator forbids margin, q.14)
DIC-Q7   affects: none named   status: OPEN since onboarding 2026-11-26   interim: not lent (and the operator forbids share lending, q.14)
DIC-Q8   affects: none named   status: OPEN since onboarding 2026-11-26   interim: common shares only
DIC-Q9   affects: none named — in scope by class: AMANX, AMAGX (funds held)   status: OPEN since onboarding 2026-11-26   interim: the package's (distributions only)
DIC-Q10  affects: none named — in scope by class: AMANX, AMAGX (funds held)   status: OPEN since onboarding 2026-11-26   interim: the package's (look-through; a certified fund's own published figure preferred)
```
