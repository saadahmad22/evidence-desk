<!-- set:fr-idealratings@0.1.0 BEGIN -->
```
STANDARD:      FR IdealRatings Islamic Indices, Index Methodology v1.1 (March 2024), with its Shariah mandate screening criteria factsheet (as on April 2024)
SOURCE:        https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
PUBLISHED:     2024-03 (methodology v1.1); factsheet as on 2024-04
VERIFIED:      2026-12-21 (every value quoted from the publisher's PDFs as served that day, at the series' own undated links; sha256 of each text in citations.json)
SET:           fr-idealratings@0.1.0 · edition 2024-03 · terms FRIR-Q<n> · authority publisher · framework religious
READ FROM:     the two PDFs at https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf and https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf, read in full on 2026-12-21
```

## Exclusions by activity (fr-idealratings)
- B7 test: revenue_share. Excluded: adult entertainment; alcohol; cinema and broadcasting; conventional insurance; conventional financial services; defence; gambling; hotels; music; operating and non-operating interest income; pork; tobacco. [FRIR-C4, FRIR-C5, FRIR-C7]
- B7 open (FRIR-Q4): the twelve source names are not defined (what counts as defence, hotels, or cinema and broadcasting); interim: a company the run cannot place for or against a name is reported OPEN on that axis, never passed.
- B8 counterparty: N/A·NOT SOURCED. the methodology and the factsheet state no counterparty rule. URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf ; URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (fr-idealratings)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 30% | loans, bonds | market_cap: avg_12m_month_end | exclude |
| B2 | interest-bearing assets | ≤ 30% | cash_non_earning, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities | market_cap: avg_12m_month_end | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity; interest income counted | total_income | exclude |
| B10 | receivables and cash | ≤ 67% | receivables, cash_non_earning, deposits_interest_bearing | total_assets | exclude |

fr-idealratings has no illiquid floor test

- B1 sources: FRIR-C1, FRIR-C9
  - "should not exceed": 30% passes
  - 12-month average market cap, not total assets
- B2 sources: FRIR-C2
  - all cash and deposits are counted, interest-earning or not, with interest-bearing investments of any maturity (the text names no term)
- B3 sources: FRIR-C4
  - operating and non-operating interest income both count
  - B7's activity list is tested inside this one test, over the same total income (5.1.1)
- B10 sources: FRIR-C3, FRIR-C10
  - cash, deposits and receivables over total assets; no averaging

```
READINGS:  B1: while FRIR-Q2 is OPEN, the month-end average stands in; the run says so beside the figure
           B1: while FRIR-Q3 is OPEN, loans and bonds, the registry's debt lines, counted; a debt line the filing does not classify is counted, never dropped
           B2: while FRIR-Q2 is OPEN, the month-end average stands in; the run says so beside the figure
           B3: while FRIR-Q1 is OPEN, the registry's total income, with non-operating interest taken from other income; where the filing reports it elsewhere the run adds it by hand and says so
```

## Instrument and conduct rules (fr-idealratings)
- preferred shares are non-compliant. [FRIR-C6, FRIR-C11]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (fr-idealratings)
- B5 purification: N/A·NOT SOURCED. the methodology and the factsheet state no purification rule. URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf ; URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (fr-idealratings)
- buffer: none stated: the screening is repeated quarterly
- sources: FRIR-C8

## Undefined terms (fr-idealratings)
```
DETERMINATION HIERARCHY   fr-idealratings@0.1.0
  T1  the FR IdealRatings methodology's own text, on AAOIFI's Shariah mandate — the standard
  T2  the Shariah mandate screening criteria factsheet (as on April 2024) — the same screens in the provider's factsheet; where its wording differs it is recorded beside the methodology's, never preferred
  T3  N/A·NOT SOURCED — the methodology names three scholars and the AAOIFI mandate and states no tradition beyond that
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  a later version of the methodology, or FTSE Russell's replacement of the series
```
```
FRIR-Q1  B3 "total income" is the sum of total revenue or sales and operating and non-operating interest; the registry's total income is revenue plus other income
    status:   OPEN
    interim:  the registry's total income, with non-operating interest taken from other income; where the filing reports it elsewhere the run adds it by hand and says so
    cites:    FRIR-C4
FRIR-Q2  B1 the text says the PRECEDING 12-month average market capitalization without saying daily or month-end; the registry's window is the average of month-end market caps (also B2)
    status:   OPEN
    interim:  the month-end average stands in; the run says so beside the figure
    cites:    FRIR-C1
FRIR-Q3  B1 "interest-bearing debt": the text names no instrument
    status:   OPEN
    interim:  loans and bonds, the registry's debt lines, counted; a debt line the filing does not classify is counted, never dropped
    cites:    FRIR-C1
FRIR-Q4  B7 the twelve source names are not defined (what counts as defence, hotels, or cinema and broadcasting)
    status:   OPEN
    interim:  a company the run cannot place for or against a name is reported OPEN on that axis, never passed
    cites:    FRIR-C5
```
<!-- set:fr-idealratings@0.1.0 END -->
