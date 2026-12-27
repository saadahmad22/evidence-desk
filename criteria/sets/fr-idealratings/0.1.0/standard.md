# === STANDARD === fr-idealratings@0.1.0: FR IdealRatings Islamic Indices

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/fr-idealratings/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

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


## Notes: every component the publisher's text names, and where it goes (fr-idealratings)

Read from the saved methodology (5.1.1 to 5.1.3, 3.3) and the factsheet. A component with no registry line is an open term,
never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | "interest-bearing debt" (no instrument named) | `loans`, `bonds` (open term FRIR-Q3) |
| B1, B2 denominator | the preceding 12-month average market capitalization | `market_cap` over the `avg_12m_month_end` window (open term FRIR-Q2: month-end for an unstated basis) |
| B2 numerator | cash | `cash_non_earning` |
| B2 numerator | deposits | `deposits_interest_bearing` |
| B2 numerator | interest-bearing investments (no term named) | `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` |
| B3 numerator | non-compliant activities; operating and non-operating interest income | `rev_impermissible_activity`, `rev_interest` |
| B3 denominator | total income: total revenue or sales plus operating and non-operating interest | `total_income` (open term FRIR-Q1) |
| B7 sectors | twelve named sources, tested inside B3's one test | the sector list (open term FRIR-Q4). All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |
| B9 | preferred shares | the conduct rule |
| B10 numerator | cash, deposits and receivables | `cash_non_earning`, `deposits_interest_bearing`, `receivables` |
| B10 denominator | total assets | `total_assets` |

### Differences between the publisher's current edition and the design's table

None found: the methodology (v1.1, March 2024) and the factsheet (as on April 2024), both served at the series' own undated
links on 2026-12-21, print the values the design's table gives. The factsheet writes "AAOIR" where the methodology writes AAOIFI,
and "capitalisation" where the methodology writes "capitalization": wording only. Neither text states a purification rule or a
buffer, and the factsheet says "Islamic" institutions are not exempt from these screens (it names no exemption), unlike `ftse-idealratings`.

## Fixtures held by the open debt term (2026-12-22)

The engine reads a ratio as BORDERLINE, never PASS, when its numerator holds an open term the engine does not apply (evaluate.py, `numerator_held`). Here that term is FRIR-Q3: "interest-bearing debt": the methodology (5.1.2) names no instrument, and its interim is not one the engine applies. The fixtures were restated to the stricter verdict; nothing moved toward PASS.

- `ex-fri1-alone`: PASS to BORDERLINE; the open term in the numerator is FRIR-Q3.
- `ex-fri7-alone`: PASS to BORDERLINE; the open term in the numerator is FRIR-Q3.
- `ex-fri1-all-dic-frir`: PASS to SPLIT·fr-idealratings; the open term in the numerator is FRIR-Q3.

B1 also reads BORDERLINE, not PASS, in ex-fri3-alone, ex-fri4-alone, ex-fri5-alone, ex-fri3-all-dic-frir; their verdicts rest on a FAIL and do not move.
