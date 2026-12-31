# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` 2026-11-26. Sets: fcna@0.1.0, dic-screen@0.1.0, msci-islamic-m@0.1.0. Policy: waterfall: all(fcna, dic-screen) > msci-islamic-m; thresholds: unit. In force since: 2026-11-26.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified by Saturna Capital's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq; prospectus 2026-03-28, operator-stated); not re-derived | 2026-11-26 (onboard) | — |
| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified by Saturna Capital's Shariah supervisory board (Dr. Mohamed Elgari, Dr. Muhammad Farooq; prospectus 2026-03-28, operator-stated); not re-derived | 2026-11-26 (onboard) | — |
| VQZXJ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| XKQVZ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| ZJQVX | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-11-26)

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, each set's verdict **alone**; `Combined` holds the policy's status token; `Basis` each non-pass lead's deciding test, then each `DIFFERS` line; `Sets` the editions now; `Sets at buy` and `Policy at buy` are filled at a buy or add, never rewritten later. A pass under one set never washes into another.

| Ticker | Wt % | Combined | fcna | dic-screen | msci-islamic-m | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|---|---|---|

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

No standing per-name trigger at onboarding (operator-stated 2026-11-26, q.13c).

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.** Copied verbatim from the three regions of `INPUTS/standard.md`; every term is `OPEN` or `DETERMINED` there, and none was raised by the operator.

### fcna
```
DETERMINATION HIERARCHY   fcna@0.1.0
  T1  the Council fatwa of 2024-10-27, its Opinion section only — the standard
  T2  what the fatwa cites: AAOIFI, whose exception it describes but does not incorporate; the International Islamic Fiqh Academy and the Islamic Fiqh Council of the Muslim World League, for the default prohibition — used where T1 leaves the term open; never read as FCNA's own ruling
  T3  N/A·NOT SOURCED — no tradition or named authors are declared by the fatwa
  T4  caution — only where T1 and T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a Council fatwa that rules on the term: the determination is then struck, and kept for the record
```
```
FCNA-Q1  B1 "market value": no window and no measurement date (also B2)
    status:   OPEN
    interim:  compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add)
    cites:    FCNA-C1, FCNA-C8
FCNA-Q2  B1 open lines: bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified
    status:   OPEN
    interim:  both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
    cites:    FCNA-C1
FCNA-Q4  B7 the list's closing "etc.": sectors the fatwa does not name
    status:   OPEN
    interim:  a sector the fatwa does not name is unscreened on that axis, never passed
    cites:    FCNA-C4
```
DETERMINED (rulings/, each with its tier and what would revise it): deposits

### dic-screen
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
DIC-Q11  B7 what "unethical media", "carrion" and "non-defensive weapons" take in: music and film, meat whose slaughter the filing does not describe, and which weapons are offensive
    status:   OPEN
    interim:  unscreened on that axis: a main business in one of them is held, never failed and never passed; revenue from it goes to B3
    cites:    DIC-C10
```
DETERMINED (rulings/, each with its tier and what would revise it): leases-lessee · leases-ifrs16 · hybrids · averaging · deposits · defence · illiquid-assets · gains-after-failed-ratio · later-caution · fractional-shares

### msci-islamic-m
```
DETERMINATION HIERARCHY   msci-islamic-m@0.1.0
  T1  MSCI Islamic Index Series Methodology, December 2025, sections 2 and 3, M-Series — the standard
  T2  N/A·NOT SOURCED — the committee of MSCI's Sharia advisors approved the methodology; no separate ruling of theirs was read
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the methodology
```
```
MSCI-Q1  B1 open lines: operating_lease, lease_unspecified, islamic_financing, sukuk_issued (also B1)
    status:   OPEN
    interim:  both readings: operating_lease, lease_unspecified, islamic_financing and sukuk_issued counted and not counted, decided only where both agree (leases MSCI-Q1; compliant debt MSCI-Q2)
    cites:    MSCI-C4, MSCI-C6
MSCI-Q2  B1 the text excludes Sharia compliant debt and instruments only for companies of the listed countries; the engine reads no country (also B2, B2)
    status:   OPEN
    interim:  both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
    cites:    MSCI-C6, MSCI-C7
MSCI-Q3  B10 "accounts receivables": whether a lease or instalment receivable is one
    status:   OPEN
    interim:  counted
    cites:    MSCI-C5
MSCI-Q4  B7 "directly active in" beside "more than 5%": whether any line of business of the kind excludes, or only a main one
    status:   OPEN
    interim:  both readings (§C5): a line of business of that kind, and the main business (the largest segment; more than half of revenue); decided only where all agree
    cites:    MSCI-C10
MSCI-Q5  B10 open lines: money_market_funds, commercial_paper, government_securities (also B10)
    status:   OPEN
    interim:  both readings: money_market_funds, commercial_paper and government_securities counted as cash and not counted, decided only where both agree
    cites:    MSCI-C5
MSCI-Q6  B5 B5 on gains: the text names dividends only
    status:   OPEN
    interim:  dividends computed; gains `OPEN`
    cites:    MSCI-C27
MSCI-Q7  B7 the exemption of an Islamic Financial Institution from both screens
    status:   OPEN
    interim:  the exemption is not taken: every screen runs on every company, stricter than the text for such an institution
    cites:    MSCI-C25
MSCI-Q8  B3 open lines: rev_firearms_civilian (also B3)
    status:   OPEN
    interim:  both readings: civilian firearms counted and not counted, decided only where both agree
    cites:    MSCI-C19
```
