# === STANDARD === msx-shariah@0.1.0: Muscat Stock Exchange (MSX) Shariah screen

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/msx-shariah/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:msx-shariah@0.1.0 BEGIN -->
```
STANDARD:      Muscat Stock Exchange (MSX), MSX Shariah Services Guide: Shariah Index, Shares Purification & Zakat Services (undated; file created 2026-09-15), screening by IdealRatings on AAOIFI Shariah Standard No. 21
SOURCE:        https://www.msx.om/MSMDOCS/downloads/en_1701852937802_MSX%20Shariah%20%20Index%20rulebook%20E%20Updated.pdf
PUBLISHED:     undated; the file was created 2026-09-15
VERIFIED:      2026-12-30 (every quote from the saved copies as served that day; sha256 of each in citations.json)
SET:           msx-shariah@0.1.0 · edition 2026-09 · terms MSX-Q<n> · authority publisher · framework religious
READ FROM:     the English guide https://www.msx.om/MSMDOCS/downloads/en_1701852937802_MSX%20Shariah%20%20Index%20rulebook%20E%20Updated.pdf and the Arabic guide https://www.msx.om/MSMDOCS/downloads/ar_1701852937820_MSX%20Shariah%20%20Index%20rulebook%20A%20Updated.pdf; on 2026-12-30 the Shariah Index page still offered the rulebook and the list page stated the quarterly data basis; no later edition was seen, and the Exchange states none
```

## Exclusions by activity (msx-shariah)
- B7 test: revenue_share. Excluded: forbidden financial services such as non-takaful insurance, mortgages and traditional banking services; investments bearing operating or non-operating interest (read by B3); cinema; adult entertainment; arms and defense; gambling; hotels proven to be in violation of Shariah (MSX-Q5); music; alcohol and tobacco; pork. [MSX-C23, MSX-C24, MSX-C25, MSX-C26, MSX-C12, MSX-C3]
- B7 open (MSX-Q4): p3 excludes "dealing" with no threshold; p2 tolerates incidental income under 5%; the FAQ's articles condition cannot be settled from a charter; interim: revenue share cumulative with B3 (under 5%), and two readings of an excluded line of business, decided only where both agree.
- B7 open (MSX-Q5): the scope of the names: financial services "such as", "arms and defense", "hotels proven to be in violation of Shariah", "alcohol and tobacco", "cinema"; interim: financial services: banking, mortgages, conventional insurance and interest-based lending; arms and defence with civilian firearms; alcohol, tobacco and cinema on every link of the chain; hotels where proven, and another activity the text does not name, are unscreened on that axis, never passed silently.
- msx-shariah has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (msx-shariah)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, convertibles, hybrid, finance_lease, related_party_debt_interest_bearing, supply_chain_finance_conventional; out: islamic_financing, sukuk_issued; open (MSX-Q2): operating_lease, lease_unspecified | market_cap: avg_12m_month_end and spot, all must pass | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities; out: cash_islamic_account, deposits_islamic; open (MSX-Q2): cash_non_earning, loans_and_notes_receivable, captive_finance_loans, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables | market_cap: avg_12m_month_end and spot, all must pass | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_late_charges, rev_impermissible_activity, rev_weapons, rev_weapons_controversial, rev_weapons_nuclear, rev_defence_non_weapon, rev_firearms_civilian, rev_insurance_conventional, rev_lending_high_cost, rev_alcohol, rev_tobacco, rev_tobacco_retail, rev_gambling, rev_adult_entertainment, rev_cinema_film, rev_music, rev_pork, gain_noncompliant_derivatives, income_other_unexplained; interest income counted | revenue_readings | exclude |

msx-shariah has no illiquid floor test
msx-shariah has no receivables and cash test

- B1 sources: MSX-C1, MSX-C3, MSX-C6, MSX-C7, MSX-C13
  - interest-bearing loans, over the market value (12-month average, p2), must be under 30%
  - related-party interest-bearing debt and conventional supply-chain finance are loans at interest by the general words, so counted
- B2 sources: MSX-C2, MSX-C3, MSX-C8, MSX-C5
  - investments bearing long or short-term interest, over the market value (12-month average, p2), must be under 30%
  - non-earning cash is not an investment bearing interest: a company the filing shows holding only non-earning cash is still computed both ways, because the registry has one line for stated non-earning cash and cash of unstated status
  - the FAQ's deposits-only numerator over the spot value is a narrower reading: where p2's lines fail and the FAQ's pass, the design reads BORDERLINE; the engine reads p2's lines (never a pass)
  - every pass on this test is held as BORDERLINE (MSX-Q6): the engine cannot test whether the company itself holds interest-bearing bonds or financially preferred shares
- B3 sources: MSX-C4, MSX-C3, MSX-C25, MSX-C14, MSX-C9, MSX-C10, MSX-C11, MSX-C24, MSX-C26
  - incidental non-compliant income, interest included (operating and non-operating), under 5% of the total income achieved
  - income from owning a prohibited item (dividends and equity-method profit from companies this set excludes) is written by the run under rev_impermissible_activity
  - a revenue line the filing does not disclose is counted by caution (the FAQ's own rule), under income_other_unexplained; B7 activity revenue counts here, cumulatively
  - the design reads exactly 5.00% as BORDERLINE; the engine applies <, so it reads FAIL there, never a pass

```
READINGS:  B1: every window must pass (avg_12m_month_end, spot)
           B1: while MSX-Q2 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree
           B1: while MSX-Q1 is OPEN, the 12-month average on month-end values and the spot market value at the run's price date are computed, and a pass needs both (the design reads a disagreement BORDERLINE; the engine reads FAIL where either is over: never a pass); the 12-month average on daily values is the third reading of the design: the engine has no daily window, so the run computes it beside the verdict and holds the name BORDERLINE where it disagrees
           B1: while MSX-Q1 is OPEN, < is applied: a ratio of exactly 30% is never a pass
           B1: while MSX-Q2 is OPEN, both readings: loans, bonds, convertibles, hybrid (where interest-bearing), finance_lease, related_party_debt_interest_bearing and supply_chain_finance_conventional counted; operating_lease and lease_unspecified computed in and out, decided only where both agree; islamic_financing and sukuk_issued out
           B2: every window must pass (avg_12m_month_end, spot)
           B2: while MSX-Q2 is OPEN, its open lines are both readings: cash_non_earning (the line a run writes cash to when the filing does not say whether it earns), loans_and_notes_receivable, captive_finance_loans and the lessor lines counted and not counted, decided only where both agree
           B2: while MSX-Q1 is OPEN, the 12-month average on month-end values and the spot market value at the run's price date are computed, and a pass needs both (the design reads a disagreement BORDERLINE; the engine reads FAIL where either is over: never a pass); the 12-month average on daily values is the third reading of the design: the engine has no daily window, so the run computes it beside the verdict and holds the name BORDERLINE where it disagrees
           B2: while MSX-Q1 is OPEN, < is applied: a ratio of exactly 30% is never a pass
           B2: while MSX-Q2 is OPEN, both readings: deposits_interest_bearing of any term, money_market_funds, government_securities, commercial_paper and debt_securities counted; cash whose interest status the filing does not give, loans_and_notes_receivable and the lessor lines computed in and out, decided only where both agree; cash_islamic_account and deposits_islamic out; the FAQ's deposits-only numerator cannot turn a pass
           B2: while MSX-Q6 is OPEN, two readings: (a) the company's interest-bearing bonds count in B2, tolerated below 30%, and its preferred shares of others are not tested; (b) any interest-bearing bond or financially preferred share it holds fails it. A pass on (a) with a fail on (b) is BORDERLINE. Reading (b) is unscreened by the engine, so a pass on this test is held as BORDERLINE
           B3: while MSX-Q3 is OPEN, both readings: total revenue, and total revenue plus other income (interest included), decided only where both agree
           B3: while MSX-Q3 is OPEN, < is applied, so a share of exactly 5.00% reads FAIL: never a pass
           B3: while MSX-Q3 is OPEN, counted: B7's activity revenue, rev_interest, rev_late_charges (by caution), income from owning a prohibited item, and undisclosed or unexplained revenue (by caution)
```

## Instrument and conduct rules (msx-shariah)
- no financially preferred share (priority in profit or liquidation); a voting preference is allowed. [MSX-C27, MSX-C28]
- no preferred shares or interest-bearing bonds (read as the investor's: MSX-Q6). [MSX-C5]
- no short selling, margin trading or forwards; same-day trading allowed; share lending: —. [MSX-C29, MSX-C30]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (msx-shariah)
- label: purification · attribution: revenue_share
- base: the company's non-compliant revenue, interest included, divided by its number of shares, times the shares held
- who owes: the shareholder at the end of the financial period, paid on the final statements; a holder who sold before owes nothing
- gains: not in the base
- sources: MSX-C15, MSX-C16, MSX-C17, MSX-C18, MSX-C19, MSX-C20, MSX-C14, MSX-C22
- a fund held: the institution that engages in the activities or manages them disposes; for any other fund held: N/A·NOT SOURCED [MSX-C20]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (msx-shariah)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: exit the investment and dispose of the prohibited income on the closest financial statements. [MSX-C22]
- sources: MSX-C21, MSX-C22

## Undefined terms (msx-shariah)
```
DETERMINATION HIERARCHY   msx-shariah@0.1.0
  T1  the MSX Shariah Services Guide, p2's standards table and p3's activities (English and Arabic) — the standard
  T2  the guide's FAQ (pp6-10), which restates AAOIFI's conditions — where it differs from p2 the two readings are an open term
  T2  MSX's Shariah Index page and List of Shariah Compliant Companies page — currency and data basis only
  T3  N/A·NOT SOURCED — the guide declares no tradition beyond AAOIFI Standard 21
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the MSX Shariah Services Guide, or the Exchange naming another provider or standard
```
```
MSX-Q1  B1 B1-B2's measure: p2 has the 12-month average market value, the FAQ the market value of the company's total shares with no window; the average's sampling and end date are not stated (also B1, B2, B2)
    status:   OPEN
    interim:  the 12-month average on month-end values and the spot market value at the run's price date are computed, and a pass needs both (the design reads a disagreement BORDERLINE; the engine reads FAIL where either is over: never a pass); the 12-month average on daily values is the third reading of the design: the engine has no daily window, so the run computes it beside the verdict and holds the name BORDERLINE where it disagrees
    cites:    MSX-C3, MSX-C6
MSX-Q2  B1 open lines: operating_lease, lease_unspecified (also B1, B2, B2)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree
    cites:    MSX-C1
MSX-Q3  B3 "total income achieved" (p2) against "total revenues" (p9), neither defined (also B3, B3)
    status:   OPEN
    interim:  both readings: total revenue, and total revenue plus other income (interest included), decided only where both agree
    cites:    MSX-C3, MSX-C9
MSX-Q4  B7 p3 excludes "dealing" with no threshold; p2 tolerates incidental income under 5%; the FAQ's articles condition cannot be settled from a charter
    status:   OPEN
    interim:  revenue share cumulative with B3 (under 5%), and two readings of an excluded line of business, decided only where both agree
    cites:    MSX-C23, MSX-C4, MSX-C12
MSX-Q5  B7 the scope of the names: financial services "such as", "arms and defense", "hotels proven to be in violation of Shariah", "alcohol and tobacco", "cinema"
    status:   OPEN
    interim:  financial services: banking, mortgages, conventional insurance and interest-based lending; arms and defence with civilian firearms; alcohol, tobacco and cinema on every link of the chain; hotels where proven, and another activity the text does not name, are unscreened on that axis, never passed silently
    cites:    MSX-C24, MSX-C26
MSX-Q6  B2 p2's fourth standard, "Investments in preferred shares and interest-bearing bonds: Not allowed": the investor's investments or the company's
    status:   OPEN
    interim:  two readings: (a) the company's interest-bearing bonds count in B2, tolerated below 30%, and its preferred shares of others are not tested; (b) any interest-bearing bond or financially preferred share it holds fails it. A pass on (a) with a fail on (b) is BORDERLINE. Reading (b) is unscreened by the engine, so a pass on this test is held as BORDERLINE
    cites:    MSX-C5
MSX-Q7  B5 p8 has the year-end holder pay on the final statements; p5 and example 1 publish a quarterly per-share figure
    status:   OPEN
    interim:  owed by the holder at each fiscal year-end on that year's 10-K; the quarterly figure from each 10-Q printed as information; on an exit after removal, owed on the latest 10-Q
    cites:    MSX-C16, MSX-C19, MSX-C22
```
<!-- set:msx-shariah@0.1.0 END -->

## Readings and open terms (msx-shariah)

Edition 2026-09 is the guide file's creation month (the guide prints no date). Scope: the publisher applies the screen to
MSX-listed securities. Who screens: IdealRatings, on AAOIFI Shariah Standard No. 21. MSX lets a listed company appoint another
qualified provider (p1); that route does not reach a company listed elsewhere.
The undisclosed and unexplained income line, civilian firearms and interest-based lending are counted by caution. No Islamic-institution or REIT exemption.

| Term | The design's reading | What this package does |
|---|---|---|
| MSX-Q1 | 12-month average on daily values, on month-end values, and spot; decided only where all agree; `<` | month-end average and spot: a pass needs both, and either one over reads FAIL (stricter than the design); the daily reading is computed by the run |
| MSX-Q2 | leases, cash of unstated status and receivables computed in and out | held by two-reading lines on B1 and B2; stated non-earning cash is computed in and out too, the registry having one line for both |
| MSX-Q3 | total revenue, and with other income; exactly 5.00% BORDERLINE | both denominators; exactly 5.00% reads FAIL (stricter) |
| MSX-Q4 | 5% cumulative with B3; a largest segment or described line of an excluded activity | B3 carries the share; each activity is read on the two readings |
| MSX-Q5 | scope of the named activities; hotels only where proven | hotels have no activity id: unscreened on that axis |
| MSX-Q6 | a preferred share or interest-bearing bond the investor buys is barred; for the company's own holdings, two readings, BORDERLINE where they differ | B9 for the investor; the engine cannot test the company's own holdings, so every B2 pass is held as BORDERLINE |
| MSX-Q7 | owed at each fiscal year-end on the 10-K; quarterly figure as information | B5 |

Because of MSX-Q6 this package prints no combined PASS: a company that clears every test reads BORDERLINE.
