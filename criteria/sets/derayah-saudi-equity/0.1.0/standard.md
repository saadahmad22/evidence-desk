# === STANDARD === derayah-saudi-equity@0.1.0: DERAYAH-SAUDI-EQUITY

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/derayah-saudi-equity/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:derayah-saudi-equity@0.1.0 BEGIN -->
```
STANDARD:      Derayah Financial, Annex (1) the Shariah controls of a public Saudi equity fund's terms, set by the fund's Shariah supervisory committee (appointed by its Shariah adviser)
SOURCE:        https://web.derayah.com/wp-content/uploads/2023/10/Derayah-Saudi-Equities-Fund-TnC-1026-.pdf
PUBLISHED:     2026-09-27 (terms dated 2023-10-02, updated 2026-09-27)
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's terms as served that day; sha256 of each text in citations.json)
SET:           derayah-saudi-equity@0.1.0 · edition 2026-09-27 · terms DRYS-Q<n> · authority publisher · framework religious
READ FROM:     the fund's terms https://web.derayah.com/wp-content/uploads/2023/10/Derayah-Saudi-Equities-Fund-TnC-1026-.pdf, read on 2026-12-21
```

## Exclusions by activity (derayah-saudi-equity)
- B7 test: primary_purpose. Excluded: financial services lending or distributing interest-based products: conventional banks, conventional insurers, interest-based lending (Islamic windows excepted, DRYS-Q8); alcohol and tobacco; betting and gambling, casinos and gambling-machine makers and suppliers; pork and non-halal food and drink; biotechnology manipulating, altering or cloning human genes (medical research excepted): no registry line, unscreened on that axis; non-compliant entertainment: cinemas, music, pornography, non-compliant television or radio; any other activity the board rules out (DRYS-Q10). [DRYS-C5]
- B7 open (DRYS-Q6): B7's "basic purposes and activities"; interim: both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; revenue from the listed activities below the line counts in B3.
- B7 open (DRYS-Q8): the Islamic-window exception, and the committee's unpublished approved list; interim: an Islamic window does not exempt a conventional bank (its revenue is excluded only from B3's numerator where the filing separates it); the list path is not used: a company passes only on the stated criteria, and the verdict line prints that the committee's list may admit others.
- B7 open (DRYS-Q10): B7's list is by way of example ("not exhaustively"), with an item for any other activity the board rules out; interim: the listed activities that have an id are counted; human-gene biotechnology, non-halal food and drink other than pork, non-compliant television or radio and any other activity the board rules out are unscreened on that axis, never passed silently (as SNBC-Q5).
- derayah-saudi-equity has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (derayah-saudi-equity)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified, related_party_debt_interest_bearing, supply_chain_finance_conventional; out: islamic_financing, sukuk_issued; open (DRYS-Q3):  | total_assets_or_market_cap | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities; out: cash_non_earning, deposits_islamic; open (DRYS-Q4): loans_and_notes_receivable | total_assets_or_market_cap | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_pork, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, rev_music, rev_cinema_film, gain_noncompliant_derivatives; open (DRYS-Q6): ; interest income counted | revenue_readings | exclude |

derayah-saudi-equity has no illiquid floor test
derayah-saudi-equity has no receivables and cash test

- B1 sources: DRYS-C1, DRYS-C6
  - conventional loans and financing of every kind under 30% of the greater of the market value of the company's shares and its total assets
  - for an IPO subscription, net assets replace market value (the annex's IPO rule): the engine does not read it, a filing read by hand
  - the engine has no single higher-of denominator (DRYS-Q1): the denominator is read two ways, so a PASS needs the total-assets reading to pass too
  - statements: DRYS-Q7
- B2 sources: DRYS-C2, DRYS-C6
  - conventional investments or any asset not compliant with the Shariah under 30% of the greater of the average market value of the shares and total assets
  - for an IPO subscription, net assets replace market value (as B1)
  - non-earning cash is out; a silent filing's deposit not called non-interest-bearing or Islamic counts (T4)
- B3 sources: DRYS-C3
  - non-compliant sales, or any non-compliant revenue including conventional interest income, under 5% of total revenues; no majority test
  - total revenues are read two ways (DRYS-Q5)

```
READINGS:  B1: while DRYS-Q3 is OPEN, its open lines are counted: every kind of conventional loan and financing is in the numerator, operating leases and an unspecified lease included (caution, T4); the denominator's date (DRYS-Q1) is held, read as two denominators
           B1: while DRYS-Q1 is OPEN, market capitalisation at the statement date and at the run's price date; the denominator is the greater of it and total assets; decided only where both agree. The engine has one price date and no single higher-of denominator: it reads total assets and the higher of total assets and the price-date market capitalisation, so a PASS (on total assets) passes on any larger denominator, and a FAIL on both readings may pass on a statement-date market value the engine does not compute
           B1: while DRYS-Q3 is OPEN, count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `operating_lease` (every kind, conventional); `islamic_financing` and `sukuk_issued` out; `lease_unspecified` counted (caution, T4)
           B2: while DRYS-Q4 is OPEN, its open lines are held, not applied by the engine: a non-compliant equity investment or other non-compliant asset has no registry line, so a B2 PASS reads BORDERLINE (DRYS-Q4); the average market value (DRYS-Q2) is held, read as two denominators
           B2: while DRYS-Q2 is OPEN, the 12-month and 36-month averages of month-end market capitalisation, ending at the run's price date, decided only where both agree. The engine computes neither average here: B2 reads total assets and the higher of total assets and the price-date market capitalisation, as B1
           B2: while DRYS-Q4 is OPEN, count the interest-bearing lines (`deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`); a non-compliant equity investment computed in and out where a filing shows it, decided only where both agree; the engine has no line for it, so a PASS reads BORDERLINE; non-earning cash out
           B3: while DRYS-Q6 is OPEN, its open lines are counted: revenue from the activities B7 lists, below the core-business line, counts here (DRYS-Q6)
           B3: while DRYS-Q5 is OPEN, both readings, decided only where both agree
```

## Instrument and conduct rules (derayah-saudi-equity)
- no buying shares through futures, options, swaps or preferred shares; no conventional bonds or interest-based instruments (annex, instruments and general controls). [DRYS-C6, DRYS-C7]
- margin only where the structure is compliant and the committee approves; compliant short-term deposits and current accounts in Islamic banks allowed; murabaha, murabaha funds, sukuk and sukuk funds, each compliant and Shariah-supervised. [DRYS-C7]
- financing at most 15% of net asset value (up to 30% to meet redemptions), compliant with the committee's standards; the manager may lend the fund's assets up to 30% of net asset value (3(m)); short selling: N/A·NOT SOURCED. [DRYS-C8]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (derayah-saudi-equity)
- label: purification · attribution: revenue_share
- base: the company's non-compliant income per share x the shares held, summed over every company invested in and paid to charity; tied by the text to no dividend; owed per share held at the period end, gains OPEN (DRYS-Q7)
- who owes: the fund
- gains: not named in the text: printed, the amount OPEN, never zero (DRYS-Q7)
- sources: DRYS-C4
- a fund held: the fund sets aside the non-compliant income in a special account and spends it on charity, by the five steps of the annex [DRYS-C4]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (derayah-saudi-equity)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: DRYS-C9, DRYS-C7

## Undefined terms (derayah-saudi-equity)
```
DETERMINATION HIERARCHY   derayah-saudi-equity@0.1.0
  T1  Derayah Financial, Annex (1) 'the Shariah controls' (pp50-51) of a public Saudi equity fund's terms, dated 2023-10-02 and updated 2026-09-27, set by the fund's Shariah supervisory committee — the standard
  T2  the manager's fund page, which links this terms file only, and the regulator's copy at the fund-id link, read 2026-12-21 — shows the text is the fund's current terms; the manager's file name carries '1026', so the currency rests on the page's one terms link and the regulator's copy
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the fund's terms, or the committee's own ruling on a term
```
```
DRYS-Q1  B1 B1's "market value of the company's shares": date, averaging
    status:   OPEN
    interim:  market capitalisation at the statement date and at the run's price date; the denominator is the greater of it and total assets; decided only where both agree. The engine has one price date and no single higher-of denominator: it reads total assets and the higher of total assets and the price-date market capitalisation, so a PASS (on total assets) passes on any larger denominator, and a FAIL on both readings may pass on a statement-date market value the engine does not compute
    cites:    DRYS-C1
DRYS-Q2  B2 B2's "average market value": window and sampling
    status:   OPEN
    interim:  the 12-month and 36-month averages of month-end market capitalisation, ending at the run's price date, decided only where both agree. The engine computes neither average here: B2 reads total assets and the higher of total assets and the price-date market capitalisation, as B1
    cites:    DRYS-C2
DRYS-Q3  B1 open lines:  (also B1)
    status:   OPEN
    interim:  counted: every kind of conventional loan and financing is in the numerator, operating leases and an unspecified lease included (caution, T4); the denominator's date (DRYS-Q1) is held, read as two denominators
    cites:    DRYS-C1
DRYS-Q4  B2 open lines: loans_and_notes_receivable (also B2)
    status:   OPEN
    interim:  held, not applied by the engine: a non-compliant equity investment or other non-compliant asset has no registry line, so a B2 PASS reads BORDERLINE (DRYS-Q4); the average market value (DRYS-Q2) is held, read as two denominators
    cites:    DRYS-C2
DRYS-Q5  B3 B3's "total revenues": revenue alone, or with other income
    status:   OPEN
    interim:  both readings, decided only where both agree
    cites:    DRYS-C3
DRYS-Q6  B3 open lines:  (also B7)
    status:   OPEN
    interim:  counted: revenue from the activities B7 lists, below the core-business line, counts here (DRYS-Q6)
    cites:    DRYS-C3
DRYS-Q7  B5 the data basis, and B5's days held and gains
    status:   OPEN
    interim:  the latest statements filed at the screen date (as FRIR-Q3); B5 owed per share held at the period end, gains `OPEN`, labelled `interim`
    cites:    DRYS-C4
DRYS-Q8  B7 the Islamic-window exception, and the committee's unpublished approved list
    status:   OPEN
    interim:  an Islamic window does not exempt a conventional bank (its revenue is excluded only from B3's numerator where the filing separates it); the list path is not used: a company passes only on the stated criteria, and the verdict line prints that the committee's list may admit others
    cites:    DRYS-C5
DRYS-Q9  B6 B6: a holding whose Shariah status changes may have to be disposed of, with no deadline
    status:   OPEN
    interim:  due at once; the verdict line prints the days since the breach was first computed (as ALNM-Q6)
    cites:    DRYS-C9
DRYS-Q10  B7 B7's list is by way of example ("not exhaustively"), with an item for any other activity the board rules out
    status:   OPEN
    interim:  the listed activities that have an id are counted; human-gene biotechnology, non-halal food and drink other than pork, non-compliant television or radio and any other activity the board rules out are unscreened on that axis, never passed silently (as SNBC-Q5)
    cites:    DRYS-C5
```
<!-- set:derayah-saudi-equity@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (derayah-saudi-equity)

Read from one public Saudi equity fund's terms (dated 2023-10-02, updated 2026-09-27), saved 2026-12-21: Annex (1), pages 50-51, with the
financing clause, the risk factors and the appointment of the Shariah adviser (section 25). The terms are byte-identical to the design's
copy; the fund page differs from the design's, as pages do. The controls are one fund's, not a manager-wide standard: another fund of the
same manager carries a different screen. A verdict under them is the tool's reading, never the committee's list.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | conventional loans and financing of every kind under 30% of the greater of market value and total assets | `loans`, `bonds`, `convertibles`, `hybrid`, leases (DRYS-Q3); the denominator (DRYS-Q1) |
| B2 | conventional investments or any non-compliant asset under 30% of the greater of average market value and total assets | interest-bearing lines (DRYS-Q4); the average (DRYS-Q2) |
| B3 | non-compliant revenue, interest included, under 5% of total revenues | `rev_*` lines; total revenues two ways (DRYS-Q5) |
| B5 | income per share x shares held, to charity | `base` (DRYS-Q7); gains OPEN |
| B6 | no deadline | `sale_timing` (DRYS-Q9) |
| B7 | basic purposes and activities; a list by way of example | nine entries on both readings (largest segment, and more than half of revenue) (DRYS-Q6); biotechnology, other non-halal food, broadcasting and the open class are listed unscreened (DRYS-Q10); an Islamic window does not exempt a bank (DRYS-Q8) |

- **An engine need.** The engine has no single "greater of" denominator and computes no average market value for it. B1 and B2 read total assets and
  the higher of total assets and the price-date market capitalisation. A PASS is sound; a FAIL on both readings may pass on a statement-date or
  averaged market value. The IPO rule (net assets for market value) is a filing read by hand. Non-compliant equity investments in B2 have no
  registry line, so a B2 PASS reads BORDERLINE.
- **Unscreened and open:** the biotechnology entry has no registry line; the committee's approved list is not used (DRYS-Q8); B5's gains are OPEN.
- **Closest sets.** `snb-capital` (the same greater-of form at 33%) and `fcna` and `aaoifi-ss21` (30% of market value only).
