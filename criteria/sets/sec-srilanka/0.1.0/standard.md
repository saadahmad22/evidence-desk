# === STANDARD === sec-srilanka@0.1.0: SEC Sri Lanka (Standard Shariah Compliant Securities Screening Methodology)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/sec-srilanka/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:sec-srilanka@0.1.0 BEGIN -->
```
STANDARD:      Securities and Exchange Commission of Sri Lanka, The Standard Shariah Compliant Securities Screening Methodology, developed by the SEC's accredited Shariah scholars, enclosed with directive SEC/DDG/2026/02/50 (2026-02-26; first issued with SEC/DG/2024/09/194, 2024-09-05, same values)
SOURCE:        https://www.sec.gov.lk/wp-content/uploads/2026/02/Directive-on-Whitelist-Indices-dated-26th-February-2026.pdf
PUBLISHED:     2026-02-26 (first approved 2024-09-03)
VERIFIED:      2026-12-21 (every quote from the SEC's 2024 issue, a PDF with a text layer, as served that day; the 2026-02 enclosure is a scan, its values read by OCR the same day and found identical; sha256 of the text in citations.json)
SET:           sec-srilanka@0.1.0 · edition 2026-02 · terms SECLK-Q<n> · authority publisher · framework religious
READ FROM:     the 2024 issue at https://www.sec.gov.lk/wp-content/uploads/2024/09/Directive-on-Whitelist-Indices.pdf (4 pages, quoted) and the 2026 enclosure at https://www.sec.gov.lk/wp-content/uploads/2026/02/Directive-on-Whitelist-Indices-dated-26th-February-2026.pdf (4 pages, a scan, OCR), read in full on 2026-12-21
```

## Exclusions by activity (sec-srilanka)
- B7 test: primary_purpose. Excluded: financial services based on riba (interest); conventional insurance; manufacture or sale of non-halal products or related products; gaming and gambling; entertainment that is non-permissible according to Shari'ah; manufacture or sale of tobacco-based products or related products; arms and ammunition (no defence exception; non-weapon defence not named); stock broking or share trading on Shari'ah non-compliant securities; other activities deemed non-permissible by the SEC's accredited scholars. [SECLK-C4, SECLK-C5, SECLK-C6, SECLK-C7, SECLK-C8, SECLK-C9, SECLK-C10, SECLK-C11, SECLK-C12, SECLK-C13, SECLK-C14, SECLK-C15]
- B7 open (SECLK-Q9): B7's test, "mainly involved in ... core business", and A(b)'s discretion over non-core activity; interim: §3.1's rule for an undefined primary_purpose: compute both readings (the largest revenue segment; more than half of revenue), decided only where both agree. Revenue from an activity below that line counts in B3.
- B7 open (SECLK-Q10): the open lists and undefined scopes: "non-halal products or related products"; "Gaming"; non-permissible "Entertainment"; tobacco "related products"; "Other activities deemed non-permissible"; and B3's closing "etc."; interim: pork, alcohol and non-halal meat (NEW, proposed act_food_non_halal, the gap the lists of psx-meezan, sc-malaysia-sac and ftse-idealratings already have) are counted; e-cigarettes and other nicotine products are counted as tobacco. Gaming is counted as gambling only. act_adult_entertainment is counted; act_music and act_cinema_film are computed in and out, decided only where both agree. Anything else is treated per §C5, as ftse-yasaar's non-exhaustive list is.
- B7 open (SECLK-Q11): A(a)'s public-perception test, applied by the scholars at sign-off; interim: per §C5, as SCMY-Q2: a note, never a value; not tested from filings.
- sec-srilanka has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (sec-srilanka)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 33% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (SECLK-Q12): operating_lease, lease_unspecified | total_assets_or_market_cap | exclude |
| B2 | interest-bearing assets | < 33% | deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, derivative_assets; out: cash_non_earning, deposits_islamic, sukuk_held, equity_securities | total_assets | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_gambling, rev_alcohol, rev_late_charges, rev_insurance_conventional, rev_impermissible_activity, gain_noncompliant_derivatives; interest income counted | revenue_readings | exclude |
| B4 | illiquid floor | < 70% | liquid assets ÷ total assets (SECLK-Q1's interim reading; the body's illiquid ÷ total assets < 70% is printed beside it as information); liquid: deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, equity_securities, receivables | total_assets | exclude |

sec-srilanka has no receivables and cash test

- B1 sources: SECLK-C22, SECLK-C23, SECLK-C24, SECLK-C25
  - interest-bearing borrowings < 33% of total assets or market capitalization, whichever is higher (the body, B(ii)), or of total assets alone (the document's own reference table): PASS needs debt < 33% of total assets; FAIL needs debt >= 33% of the higher of total assets and market cap; anything between is BORDERLINE (SECLK-Q14)
  - no averaging; hire purchase counts as a finance lease; preference shares issued are hybrid
- B2 sources: SECLK-C26, SECLK-C27
  - conventional mutual funds and money-market instruments, commercial paper, interest-bearing bank deposits, bonds, T-bills, certificates of investment and deposit, derivatives and other interest-bearing securities count; non-earning cash, Islamic deposits, sukuk held and shares held directly are out
- B3 sources: SECLK-C16, SECLK-C17
  - gambling and casinos, interest, gharar-based transactions (derivatives), conventional-insurance claim reimbursements, late-payment penalties, addictive drugs, alcohol, and dividends from such businesses or non-compliant companies; no majority test
  - "Total Income" is read on total revenue and on total revenue plus other income (SECLK-Q4): PASS or FAIL only where both agree, BORDERLINE where they split
- B4 sources: SECLK-C28, SECLK-C29, SECLK-C30, SECLK-C31
  - the body reads "Illiquid Asset/Total Asset < 70%"; the reference table reads "Liquid Asset/Total Asset < 70%" (citing AAOIFI); the bullets define liquid assets; the stated purpose is avoiding trading in debt
  - no par rule; an industry exception at the scholars' discretion is not taken (SECLK-Q3)

```
READINGS:  B1: while SECLK-Q12 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
           B1: while SECLK-Q5 is OPEN, market cap at the balance-sheet date of the accounts used, and at the run's price date. Each is set against total assets (the higher is the denominator), decided only where both agree
           B1: while SECLK-Q14 is OPEN, both readings, decided only where both agree: PASS needs debt < 33% of total assets; FAIL needs debt >= 33% of the higher of total assets and market cap (SECLK-Q5's readings of the market cap); anything between is BORDERLINE. Unlike SECLK-Q1, both readings here are computable, so neither is preferred. Worked: EX-SL1 (debt 35% of total assets, market cap twice total assets) is 17.5% on the body's reading and 35% on the table's: BORDERLINE
           B2: while SECLK-Q13 is OPEN, count every non-Islamic fund unit, of any asset class, by caution, and derivative assets at their balance-sheet fair value. Equities held directly are not counted (the list, unlike PSX's, names none), nor are sukuk held
           B3: while SECLK-Q4 is OPEN, total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1)
           B4: while SECLK-Q1 is OPEN, liquid assets ÷ total assets < 70%, the reading the clause's own bullets and table support. The body's literal reading is printed beside it as information, as plain text, never as the verdict (as OJK-Q1's scheduled 33% is). "Decided only where both agree" is not usable here: the two readings are complements (one passes when illiquid < 70%, the other when illiquid > 30%), so they agree only between 30% and 70%, and every other company would be BORDERLINE
           B4: while SECLK-Q2 is OPEN, liquid = cash and equivalents in conventional accounts, short-term deposits, current financial assets of every kind (equities held included, by caution), and receivables (trade, tax, other). Cash and deposits in Islamic accounts leave the numerator only and stay in total assets. A balance the filing does not call Islamic is counted as conventional (T4)
           B4: while SECLK-Q3 is OPEN, not taken: B4 runs on every company. A company that fails on B4 alone, and whose largest reported segment is services, is BORDERLINE, never PASS
```

## Instrument and conduct rules (sec-srilanka)
- the screen addresses ordinary shares: each security (Ordinary Share) undergoes the two-tier screening; any other class is N/A·NOT SOURCED. [SECLK-C2]
- no investor-conduct rule is stated: N/A·NOT SOURCED. [SECLK-C2]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (sec-srilanka)
- label: purification · attribution: revenue_share
- base: dividends: total dividend received ÷ shares owned × the impermissible share (SECLK-Q7: owed as total dividends × the company's B3 share); the publisher advises the ratio twice a year, endorsed by the scholars
- who owes: the holder who receives the dividend
- gains: required; no formula stated, "consult their equity brokers" (SECLK-Q8)
- sources: SECLK-C18, SECLK-C19, SECLK-C20, SECLK-C21
- a fund held: N/A·NOT SOURCED. the methodology states no rule for a fund held. URL tried: https://www.sec.gov.lk/wp-content/uploads/2024/09/Directive-on-Whitelist-Indices.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (sec-srilanka)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: SECLK-C35, SECLK-C36

## Undefined terms (sec-srilanka)
```
DETERMINATION HIERARCHY   sec-srilanka@0.1.0
  T1  the SEC's own Standard Shariah Compliant Securities Screening Methodology, as issued 2024-09-05 (text layer); its enclosure of directive SEC/DDG/2026/02/50 of 2026-02-26 is a scan with the same values — the standard
  T2  directive SEC/DDG/2026/02/50 of 2026-02-26, whose enclosure is the current edition (a scan, read by OCR; its clause 1.1-1.2 names two scholars) — the later dated text governs where it differs; its values are the same
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later SEC directive or an amended methodology
```
```
SECLK-Q1  B4 B4's ratio: the body says illiquid ÷ total assets < 70%; the bullets list liquid assets, and the stated purpose is avoiding trading in debt; the reference table (p4, citing AAOIFI) states the liquid ratio, liquid ÷ total assets < 70%
    status:   OPEN
    interim:  liquid assets ÷ total assets < 70%, the reading the clause's own bullets and table support. The body's literal reading is printed beside it as information, as plain text, never as the verdict (as OJK-Q1's scheduled 33% is). "Decided only where both agree" is not usable here: the two readings are complements (one passes when illiquid < 70%, the other when illiquid > 30%), so they agree only between 30% and 70%, and every other company would be BORDERLINE
    cites:    SECLK-C28, SECLK-C29, SECLK-C30
SECLK-Q2  B4 B4's liquid lines: "Other financial assets" (equities held?), the closing "etc.", "current assets ... taken into consideration", and whether Islamic cash leaves the numerator only or total assets too
    status:   OPEN
    interim:  liquid = cash and equivalents in conventional accounts, short-term deposits, current financial assets of every kind (equities held included, by caution), and receivables (trade, tax, other). Cash and deposits in Islamic accounts leave the numerator only and stay in total assets. A balance the filing does not call Islamic is counted as conventional (T4)
    cites:    SECLK-C31, SECLK-C32
SECLK-Q3  B4 B4's industry exception, at the scholars' discretion, the service industry named
    status:   OPEN
    interim:  not taken: B4 runs on every company. A company that fails on B4 alone, and whose largest reported segment is services, is BORDERLINE, never PASS
    cites:    SECLK-C33
SECLK-Q4  B3 B3's "Total Income"
    status:   OPEN
    interim:  total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1)
    cites:    SECLK-C16
SECLK-Q5  B1 B1's market capitalization: the date, and whether it is averaged
    status:   OPEN
    interim:  market cap at the balance-sheet date of the accounts used, and at the run's price date. Each is set against total assets (the higher is the denominator), decided only where both agree
    cites:    SECLK-C22
SECLK-Q6  B6 the data basis, "cumulative accounts", and which statements each twice-yearly list uses
    status:   OPEN
    interim:  income lines on the latest filing's year-to-date (cumulative) figures and on the latest fiscal year's, decided only where both agree. The balance sheet at the same date as each. Consolidated, with E-ids
    cites:    SECLK-C34
SECLK-Q7  B5 B5's formula reads as a per-share figure, and "Percentage of Impermissible Income" is unnamed
    status:   OPEN
    interim:  owe total dividends received × the company's own B3 share (the larger reading, as FTSEY-Q1 owes the larger); print the per-share figure beside it. A publisher's endorsed ratio, where one is published, is the certified-figure path (q.12(a))
    cites:    SECLK-C18, SECLK-C21
SECLK-Q8  B5 B5 on capital gains: required, with no base or formula
    status:   OPEN
    interim:  print "purification of gains required (SEC Sri Lanka standard); no formula stated", with the amount OPEN, never zero
    cites:    SECLK-C20
SECLK-Q9  B7 B7's test, "mainly involved in ... core business", and A(b)'s discretion over non-core activity
    status:   OPEN
    interim:  §3.1's rule for an undefined primary_purpose: compute both readings (the largest revenue segment; more than half of revenue), decided only where both agree. Revenue from an activity below that line counts in B3
    cites:    SECLK-C4, SECLK-C15
SECLK-Q10  B7 the open lists and undefined scopes: "non-halal products or related products"; "Gaming"; non-permissible "Entertainment"; tobacco "related products"; "Other activities deemed non-permissible"; and B3's closing "etc."
    status:   OPEN
    interim:  pork, alcohol and non-halal meat (NEW, proposed act_food_non_halal, the gap the lists of psx-meezan, sc-malaysia-sac and ftse-idealratings already have) are counted; e-cigarettes and other nicotine products are counted as tobacco. Gaming is counted as gambling only. act_adult_entertainment is counted; act_music and act_cinema_film are computed in and out, decided only where both agree. Anything else is treated per §C5, as ftse-yasaar's non-exhaustive list is
    cites:    SECLK-C7, SECLK-C13, SECLK-C9
SECLK-Q11  B7 A(a)'s public-perception test, applied by the scholars at sign-off
    status:   OPEN
    interim:  per §C5, as SCMY-Q2: a note, never a value; not tested from filings
    cites:    SECLK-C14
SECLK-Q12  B1 open lines: operating_lease, lease_unspecified
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
    cites:    SECLK-C24
SECLK-Q13  B2 B2's lines beyond those named ("etc."); "conventional mutual funds" (any asset class?); derivatives (at what value)
    status:   OPEN
    interim:  count every non-Islamic fund unit, of any asset class, by caution, and derivative assets at their balance-sheet fair value. Equities held directly are not counted (the list, unlike PSX's, names none), nor are sukuk held
    cites:    SECLK-C27
SECLK-Q14  B1 B1's denominator: the body (p3, B(ii)) says total assets or market capitalization, whichever is higher; the document's own reference table (p4) says total assets alone, citing FTSE-Russell and SC Malaysia, which both screen on total assets
    status:   OPEN
    interim:  both readings, decided only where both agree: PASS needs debt < 33% of total assets; FAIL needs debt >= 33% of the higher of total assets and market cap (SECLK-Q5's readings of the market cap); anything between is BORDERLINE. Unlike SECLK-Q1, both readings here are computable, so neither is preferred. Worked: EX-SL1 (debt 35% of total assets, market cap twice total assets) is 17.5% on the body's reading and 35% on the table's: BORDERLINE
    cites:    SECLK-C22, SECLK-C23
```
<!-- set:sec-srilanka@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (sec-srilanka)

Read from the SEC's methodology (2024 issue, text layer; the 2026-02 enclosure is a scan with the same values, read by OCR on
2026-12-21). A component with no registry line is an open term, never a silent drop. A verdict under this set is the tool's reading of
the published method, never a certified whitelist: the scholars' sign-off and the public-perception test are not reproduced.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | Bonds; TFCs; Commercial Paper; Conventional Bank Loans; Finance Lease; Hire Purchase; issuing preference shares; "etc." | `bonds`, `convertibles`; `loans`; `finance_lease`; `hybrid`; open lines `operating_lease`, `lease_unspecified` (SECLK-Q12) |
| B1 out | Islamic financing; sukuk | `islamic_financing`, `sukuk_issued` |
| B1 denominator | total assets or market capitalization, whichever is higher (body); total assets (table) | `total_assets_or_market_cap`, both readings (SECLK-Q5, Q14) |
| B2 numerator | conventional mutual funds and money-market instruments; Commercial Paper; interest bearing bank deposits; Bonds; PIBs; FIB; T-Bills; CoIs; CoDs; TFCs; DSCs; NSS; derivatives; "etc." | `money_market_funds`; `commercial_paper`; `deposits_interest_bearing`; `debt_securities`; `government_securities`; `derivative_assets` (SECLK-Q13) |
| B2 denominator | total assets | `total_assets` |
| B3 numerator | gambling; interest; Gharar based (derivatives); conventional insurance claim reimbursement; late-payment penalty; casinos, addictive drugs, alcohol; dividends from such businesses | `rev_gambling`; `rev_interest`; `gain_noncompliant_derivatives`; `rev_insurance_conventional`; `rev_late_charges`; `rev_impermissible_activity`, `rev_alcohol` |
| B3 denominator | "Total Income" | `revenue_readings` (SECLK-Q4) |
| B4 | liquid assets: cash and equivalents, short-term deposits, other financial assets, receivables, trade receivables, tax receivables | `liquid_lines`; the operator's non-liquid figure (SECLK-Q1, Q2, Q3) |
| B7 | the nine core-business activities | `sectors` (primary purpose, SECLK-Q9, Q10) |

- **B4 runs on SECLK-Q1's interim.** The engine reads the liquid share (1 - non-liquid ÷ total assets) against 70%; the body's literal
  reading (illiquid ÷ total assets < 70%) is printed beside it as information, never as the verdict. The industry exception (SECLK-Q3)
  is not taken.
- **Directive.** Every market institution or intermediary publishing a whitelist equity index in Sri Lanka must adopt the method and
  have the index approved by two accredited Shariah scholars (directive SEC/DDG/2026/02/50, 1.1-1.2; three under the 2024
  directive and in the 2026 enclosure's own Conclusion (a): neither is reproduced).
- **Closest set.** `psx-meezan`: the B1 and B3 line lists follow PSX's brochure word for word, and B2 too, less PSX's shares of
  non-compliant companies. Its own are the debt denominator (the higher of total assets and market cap on the body's reading), the
  70% liquid-asset ceiling and the activity list: one company can pass `psx-meezan` and fail this set.
