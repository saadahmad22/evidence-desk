# === STANDARD === alinma-investment@0.1.0: ALINMA-INVESTMENT

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/alinma-investment/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:alinma-investment@0.1.0 BEGIN -->
```
STANDARD:      Alinma Investment, Shariah supervisory committee, the Shariah standards of section 25(d) of its funds' terms (published as the most prominent of the committee's rulings)
SOURCE:        https://alinmacapital.com/-/media/Project/Alinma/PDF/Endowment-Investment-Funds/fundamental-changes/non---fundamental-changes-to-Alinma/0511-1-01-002.pdf
PUBLISHED:     2026-03-29 (a Saudi equity fund's terms; a second fund's, 2026-03-02, carry the same text)
VERIFIED:      2026-12-21 (every quote from the saved copies of the publisher's terms as served that day; sha256 of each text in citations.json)
SET:           alinma-investment@0.1.0 · edition 2026-03-29 · terms ALNM-Q<n> · authority publisher · framework religious
READ FROM:     a Saudi equity fund's terms https://alinmacapital.com/-/media/Project/Alinma/PDF/Endowment-Investment-Funds/fundamental-changes/non---fundamental-changes-to-Alinma/0511-1-01-002.pdf and a second equity fund's terms https://cma.gov.sa/Market/imf/Documents/0511-1-23-100.pdf, read on 2026-12-21
```

## Exclusions by activity (alinma-investment)
- B7 test: primary_purpose. Excluded: the common list of every held religious set: conventional banks and conventional insurance, alcohol, tobacco, pork, gambling, adult entertainment (ALNM-Q5); other activities are reported unscreened on that axis. [ALNM-C4]
- B7 open (ALNM-Q5): B7's "prohibited purposes and activities": no list, no test; interim: as ALBC-Q6: core business on core section 3.1's two readings (largest segment; more than half of revenue), decided only where both agree, over the held religious sets' common list; other activities are reported unscreened on that axis.
- B7 open (ALNM-Q9): whether section 25(d) is the committee's whole standard ("the most prominent of them"); interim: the controls are applied as stated; every verdict line prints that they are published as the most prominent of the committee's rulings (as ALBC-Q11).
- alinma-investment has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (alinma-investment)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33.3% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (ALNM-Q3): operating_lease, lease_unspecified | total_assets_or_market_cap | exclude |
| B2 | interest-bearing assets | ≤ 33.3% | deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities; out: cash_non_earning, deposits_islamic; open (ALNM-Q2): loans_and_notes_receivable | total_assets_or_market_cap | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_pork, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, gain_noncompliant_derivatives; open (ALNM-Q5): rev_music, rev_cinema_film, income_other_unexplained; interest income counted | revenue_readings | exclude |

alinma-investment has no illiquid floor test
alinma-investment has no receivables and cash test

- B1 sources: ALNM-C3, ALNM-C8
  - the total amount borrowed at riba, long- or short-term, at most 33.3% of total assets or the trailing average market value the text names, whichever is greater; read on the liabilities side
  - the engine computes no trailing average (ALNM-Q1): the denominator is read two ways, so a PASS needs the total-assets reading to pass too
  - statements: ALNM-Q8
- B2 sources: ALNM-C1, ALNM-C8
  - the total of the prohibited activity or element, an investment, the ownership of a prohibited thing or an interest-bearing deposit, at most 33.3% of the same denominator; read on the assets side under investments, assets or cash
  - non-earning cash and Islamic deposits are out; a silent filing's deposit not called non-interest-bearing or Islamic counts (T4)
  - the denominator's average is open (ALNM-Q1)
- B3 sources: ALNM-C2, ALNM-C9
  - revenue from the prohibited dealing, from interest-bearing investment, a prohibited activity, owning a prohibited thing or otherwise, at most 5% of the company's total revenue; interest counted; no majority test
  - undisclosed revenue is estimated with caution (the cautious bound)
  - total revenue is read two ways (ALNM-Q4)

```
READINGS:  B1: while ALNM-Q3 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; the denominator's 12-month average (ALNM-Q1) is held, read as two denominators
           B1: while ALNM-Q1 is OPEN, daily and month-end values, ending at the run's price date; the denominator is the greater of that average and total assets on each reading; decided only where both agree (as ALBC-Q2). The engine computes no 12-month average: it reads total assets and the higher of total assets and the price-date market capitalisation. A PASS on total assets passes the text on any average; a FAIL on both can fail a company the 12-month average would pass
           B1: while ALNM-Q3 is OPEN, as ALBC-Q1: count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; `islamic_financing` and `sukuk_issued` are out; `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree
           B2: while ALNM-Q2 is OPEN, its open lines are held, not applied by the engine: the ownership of a prohibited thing and a non-compliant equity investment have no registry line, so a B2 PASS reads BORDERLINE (ALNM-Q2); the denominator's 12-month average (ALNM-Q1) is held, read as two denominators
           B2: while ALNM-Q1 is OPEN, daily and month-end values, ending at the run's price date; the denominator is the greater of that average and total assets on each reading; decided only where both agree (as ALBC-Q2). The engine computes no 12-month average: it reads total assets and the higher of total assets and the price-date market capitalisation. A PASS on total assets passes the text on any average; a FAIL on both can fail a company the 12-month average would pass
           B2: while ALNM-Q2 is OPEN, count `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities`; non-compliant equity investments computed in and out where a filing shows them, decided only where both agree (as almaqased); the engine has no line for them, so a PASS reads BORDERLINE; non-earning cash and Islamic deposits out; a silent filing's deposits presumed interest-earning (T4)
           B3: while ALNM-Q5 is OPEN, its open lines are both readings: rev_music, rev_cinema_film and income_other_unexplained (the text's caution on undisclosed revenue) counted and not counted, decided only where both agree
           B3: while ALNM-Q4 is OPEN, both readings, decided only where both agree
```

## Instrument and conduct rules (alinma-investment)
- murabaha deals only under the procedures the committee approves; other funds only after the committee's approval (section 25(d)). [ALNM-C5]
- derivatives only if compliant with the Shariah controls, to meet the fund's objectives or to hedge (section 3(f)). [ALNM-C7]
- financing up to the regulations' maximum, as the fund's Shariah standards allow (section 3); the edition's own terms state no lending rule; short selling and share class: N/A·NOT SOURCED. [ALNM-C6]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (alinma-investment)
- label: purification · attribution: revenue_share
- base: for a holder: dividends received x the company's own B3 share, labelled interim (ALNM-Q7); gains OPEN
- who owes: the fund's manager disposes of the prohibited revenue as the committee decides
- gains: not named in the text: printed, the amount OPEN, never zero (ALNM-Q7)
- sources: ALNM-C5
- a fund held: where companies invested in hold prohibited revenue, the manager disposes of it as the Shariah supervisory committee decides, both the amount and the recipient; no formula is stated [ALNM-C5]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (alinma-investment)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: ALNM-C5, ALNM-C6

## Undefined terms (alinma-investment)
```
DETERMINATION HIERARCHY   alinma-investment@0.1.0
  T1  Alinma Investment, Shariah standards (section 25(d)) of a Saudi equity fund's terms, updated 2026-03-29, set by its Shariah supervisory committee and opened as 'the most prominent of them' — the standard
  T2  a second equity fund's terms (2026-03-02), the same controls; three more funds' terms (2026-03-02 to 2026-03-30) carry them too; the manager's fund page links the first fund's terms and the regulator's copy agrees, read 2026-12-21 — shows the text is the manager's common text and current
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the funds' terms, or the committee's own ruling on a term
```
```
ALNM-Q1  B1 "the average market value of the last 12 months": sampling and end date (also B2)
    status:   OPEN
    interim:  daily and month-end values, ending at the run's price date; the denominator is the greater of that average and total assets on each reading; decided only where both agree (as ALBC-Q2). The engine computes no 12-month average: it reads total assets and the higher of total assets and the price-date market capitalisation. A PASS on total assets passes the text on any average; a FAIL on both can fail a company the 12-month average would pass
    cites:    ALNM-C3
ALNM-Q2  B2 open lines: loans_and_notes_receivable (also B2)
    status:   OPEN
    interim:  held, not applied by the engine: the ownership of a prohibited thing and a non-compliant equity investment have no registry line, so a B2 PASS reads BORDERLINE (ALNM-Q2); the denominator's 12-month average (ALNM-Q1) is held, read as two denominators
    cites:    ALNM-C1
ALNM-Q3  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; the denominator's 12-month average (ALNM-Q1) is held, read as two denominators
    cites:    ALNM-C3
ALNM-Q4  B3 B3's "total revenue": revenue alone, or with other income
    status:   OPEN
    interim:  both readings, decided only where both agree
    cites:    ALNM-C2
ALNM-Q5  B3 open lines: rev_music, rev_cinema_film, income_other_unexplained (also B7)
    status:   OPEN
    interim:  both readings: rev_music, rev_cinema_film and income_other_unexplained (the text's caution on undisclosed revenue) counted and not counted, decided only where both agree
    cites:    ALNM-C2
ALNM-Q6  B6 B6's "as soon as possible": no deadline
    status:   OPEN
    interim:  due at once; the verdict line prints the days since the breach was first computed (as CHAM-Q8)
    cites:    ALNM-C5
ALNM-Q7  B5 B5 for a holder: base, formula, gains
    status:   OPEN
    interim:  dividends x the company's own B3 share, labelled `interim`; gains `OPEN` (as ALBC-Q9)
    cites:    ALNM-C5
ALNM-Q9  B7 whether section 25(d) is the committee's whole standard ("the most prominent of them")
    status:   OPEN
    interim:  the controls are applied as stated; every verdict line prints that they are published as the most prominent of the committee's rulings (as ALBC-Q11)
    cites:    ALNM-C4
```
<!-- set:alinma-investment@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (alinma-investment)

Read from Alinma Investment's Saudi equity fund's terms (updated 2026-03-29), saved 2026-12-21, section 25(d), and the same controls in four more
funds' terms (the regulator's copies, saved the same day). The terms and the regulator's copies are byte-identical to the design's; the fund page
differs from the design's copy, as pages do. The controls are opened as "the most prominent of them" (ALNM-Q9): they are applied as stated, and
every verdict line prints that they are published as the most prominent of the committee's rulings. A verdict under them is the tool's reading,
never the committee's list. The 2026 text has its B3 line naming "total revenue" and its B1 line on the liabilities side, as the design reads.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | borrowing at riba at most 33.3% of total assets or the 12-month average market value, whichever is greater | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (ALNM-Q3); the average (ALNM-Q1) |
| B2 | the prohibited element, investment, ownership or interest-bearing deposit, at most 33.3% of the same denominator | interest-bearing lines (ALNM-Q2); non-compliant equity investments held |
| B3 | prohibited revenue at most 5% of total revenue | `rev_*` lines; total revenue two ways (ALNM-Q4) |
| B5 | disposed of as the committee decides | `base` (ALNM-Q7); gains OPEN |
| B6 | new buys stop at once; sale as soon as possible | `sale_timing` (ALNM-Q6); a changed control binds new investments only |
| B7 | prohibited purposes and activities | seven entries on both readings (largest segment, and more than half of revenue), the held sets' common list (ALNM-Q5) |

- **An engine need.** The engine computes no 12-month average market value, and no single "greater of" denominator: B1 and B2 read total assets and
  the higher of total assets and the price-date market capitalisation. A PASS is sound (it passes on total assets, so on any larger denominator);
  a FAIL on both readings can fail a company that the 12-month average would pass. Non-compliant equity investments in B2 have no registry line, so a B2 PASS reads BORDERLINE.
- **The design's B9 detail** (a second fund's 15% financing and 30% lending caps) is not in the saved first fund's terms and is not carried.
- **Closest sets.** `snb-capital` (33%, a spot market value, a 90-day sale) and `aaoifi-ss21` (30% of market value).
