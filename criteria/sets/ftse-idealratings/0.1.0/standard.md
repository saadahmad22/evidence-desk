# === STANDARD === ftse-idealratings@0.1.0: FTSE IdealRatings Islamic Index Series

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ftse-idealratings/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ftse-idealratings@0.1.0 BEGIN -->
```
STANDARD:      FTSE IdealRatings Islamic Index Series, Ground Rules v1.7 (July 2026), read with the FTSE IdealRatings Islamic Indices Screening guide v1.4 (March 2026)
SOURCE:        https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf
PUBLISHED:     2026-07 (Ground Rules v1.7); guide 2026-03 (v1.4)
VERIFIED:      2026-12-21 (every value quoted from the publisher's PDFs as served that day; sha256 of each text in citations.json)
SET:           ftse-idealratings@0.1.0 · edition 2026-07+guide-2026-03 · terms FTSEIR-Q<n> · authority publisher · framework religious
READ FROM:     the two PDFs at https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf and https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf, read in full on 2026-12-21
```

## Exclusions by activity (ftse-idealratings)
- B7 test: revenue_share. Excluded: alcohol (distillers, vintners, producers of alcoholic beverages, bars and pubs); tobacco and recreational cannabis; pork-related products; conventional financial services (insurance and lease financing included); defence and weapons (military aerospace and defence equipment, defence electronics and space equipment included); gambling and casinos; music (radio broadcasting included); cinema and television; adult entertainment; advertising in television, newspapers and billboards; gold and silver traded on a deferred basis; food not slaughtered by Islamic or monotheistic rules. [FTSEIR-C7, FTSEIR-C8, FTSEIR-C9, FTSEIR-C10, FTSEIR-C11, FTSEIR-C12, FTSEIR-C13, FTSEIR-C14, FTSEIR-C15, FTSEIR-C16, FTSEIR-C17, FTSEIR-C18, FTSEIR-C19, FTSEIR-C6, FTSEIR-C26]
- B7 open (FTSEIR-Q2): "Islamic Financial Institutions" is defined in neither text, and the exemption lifts every business and financial screen; interim: exempt only where the company's own annual report carries a Shariah supervisory board's report on all its operations; otherwise screened like any company.
- B7 open (FTSEIR-Q7): the guide's tobacco line (2.1.2) omits recreational cannabis, which the Ground Rules (4.3.1) name; interim: the Ground Rules' wording is carried: recreational cannabis is a tobacco-line activity.
- B8 counterparty: N/A·NOT SOURCED. the Ground Rules and the guide state no counterparty rule. URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf ; URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ftse-idealratings)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33% | loans, bonds | larger_of_market_cap_and_total_assets: avg_24m_month_end | exclude |
| B2 | interest-bearing assets | ≤ 33% | cash_non_earning, deposits_interest_bearing, money_market_funds, commercial_paper; open (FTSEIR-Q6): government_securities, debt_securities | larger_of_market_cap_and_total_assets: avg_24m_month_end | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, gain_noncompliant_derivatives, rev_alcohol, rev_tobacco, rev_cannabis_recreational, rev_pork, rev_insurance_conventional, rev_lending_high_cost, rev_weapons, rev_defence_non_weapon, rev_weapons_controversial, rev_weapons_nuclear, rev_gambling, rev_music, rev_cinema_film, rev_adult_entertainment, rev_advertising_excluded, rev_gold_silver_deferred, rev_food_species, rev_late_charges, fx_forward_income, income_other_unexplained; interest income counted | revenue_readings | exclude |

ftse-idealratings has no illiquid floor test
ftse-idealratings has no receivables and cash test

- B1 sources: FTSEIR-C1, FTSEIR-C24, FTSEIR-C21, FTSEIR-C29
  - fails when conventional debt exceeds 33% of the 24-month average market cap, or of total assets where that average is below them: the denominator is the larger of the two
  - quarterly review on data at the close of the Monday four weeks before the review effective date (5.2)
- B2 sources: FTSEIR-C2, FTSEIR-C25
  - all cash is counted, interest-earning or not
  - only SHORT-term interest-bearing securities are in the numerator (the registry has no term split yet): government and other debt securities of unsplit term are counted by caution (FTSEIR-Q6)
- B3 sources: FTSEIR-C3
  - conventional interest income counts
  - "any non-compliant activities" counts gains on non-compliant derivatives too
  - the sector test of B7 is over total revenue (4.3.1); B3's denominator is "total income", which neither text defines: FTSEIR-Q1
  - "any non-compliant activities" counts the revenue of every B7 sector, the B3 classification lines and unexplained income (fail closed)
  - "total income" is read both ways (total revenue; total revenue plus other income) and decided only where both agree: a negative other income makes total revenue the larger base, so neither reading is safe alone (FTSEIR-Q1)

```
READINGS:  B1: while FTSEIR-Q3 is OPEN, the month-end average stands in for the daily average; the run says so beside the figure
           B1: while FTSEIR-Q4 is OPEN, loans and bonds, the registry's debt lines, counted; a debt line the filing does not classify is counted, never dropped
           B1: while FTSEIR-Q5 is OPEN, a REIT is reported not screened on B1, B2, B3, B7 and B10 by these equity rules, never screened on them; the run reads a REIT's status from its filing
           B2: while FTSEIR-Q6 is OPEN, its open lines are counted: a line the filing does not split by term is counted, never dropped
           B2: while FTSEIR-Q3 is OPEN, the month-end average stands in for the daily average; the run says so beside the figure
           B3: while FTSEIR-Q1 is OPEN, both readings: total revenue, and total revenue plus other income; decided only where both agree, BORDERLINE otherwise
```

## Instrument and conduct rules (ftse-idealratings)
- no investment in fixed-income preferred shares. [FTSEIR-C4]
- no investment in trust units. [FTSEIR-C5]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ftse-idealratings)
- B5 purification: N/A·NOT SOURCED. the Ground Rules state no purification rule for a holder; rule 1.7 says only that IdealRatings computes the non-compliant share of the index's distributed dividend, with no formula published. URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf ; URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (ftse-idealratings)
- buffer: none stated: a constituent that stops meeting the criteria is removed at the quarterly Shariah screening review
- sources: FTSEIR-C20, FTSEIR-C29

## Undefined terms (ftse-idealratings)
```
DETERMINATION HIERARCHY   ftse-idealratings@0.1.0
  T1  the Ground Rules' own text — the standard
  T2  the Screening guide v1.4 (March 2026), the provider's statement of its criteria for equities and for REITs — the same screens in the provider's own words; where its wording differs from the Ground Rules' it is recorded beside them, never preferred
  T3  N/A·NOT SOURCED — neither text names a Shariah authority beyond IdealRatings itself (Ground Rules 2.3)
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  a later version of the Ground Rules or of the Screening guide
```
```
FTSEIR-Q1  B3 "total income" is defined in neither text
    status:   OPEN
    interim:  both readings: total revenue, and total revenue plus other income; decided only where both agree, BORDERLINE otherwise
    cites:    FTSEIR-C3
FTSEIR-Q2  B7 "Islamic Financial Institutions" is defined in neither text, and the exemption lifts every business and financial screen
    status:   OPEN
    interim:  exempt only where the company's own annual report carries a Shariah supervisory board's report on all its operations; otherwise screened like any company
    cites:    FTSEIR-C6
FTSEIR-Q3  B1 the texts say average DAILY market cap for the prior 24 months; the registry's 24-month window is the average of month-end market caps (also B2)
    status:   OPEN
    interim:  the month-end average stands in for the daily average; the run says so beside the figure
    cites:    FTSEIR-C1
FTSEIR-Q4  B1 "total conventional debt": the texts name no instrument
    status:   OPEN
    interim:  loans and bonds, the registry's debt lines, counted; a debt line the filing does not classify is counted, never dropped
    cites:    FTSEIR-C1
FTSEIR-Q5  B1 a REIT is screened by the guide's own branch (its section 3), not by these equity rules: B1 is 33% of the assets' market value, B2 and B10 have no REIT test, B3 has two tests, B7 is a tenant list; the registry has no applies_to field yet
    status:   OPEN
    interim:  a REIT is reported not screened on B1, B2, B3, B7 and B10 by these equity rules, never screened on them; the run reads a REIT's status from its filing
    cites:    FTSEIR-C27, FTSEIR-C28
FTSEIR-Q6  B2 open lines: government_securities, debt_securities
    status:   OPEN
    interim:  counted: a line the filing does not split by term is counted, never dropped
    cites:    FTSEIR-C2
FTSEIR-Q7  B7 the guide's tobacco line (2.1.2) omits recreational cannabis, which the Ground Rules (4.3.1) name
    status:   OPEN
    interim:  the Ground Rules' wording is carried: recreational cannabis is a tobacco-line activity
    cites:    FTSEIR-C9, FTSEIR-C26
```
<!-- set:ftse-idealratings@0.1.0 END -->


## Notes: every component the publisher's text names, and where it goes (ftse-idealratings)

Read from the saved Ground Rules (4.3, 4.4, 5, 6) and the Screening guide (2.1, 2.2, 3). A component with no registry line is an
open term, never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | "total conventional debt" (no instrument named) | `loans`, `bonds` (open term FTSEIR-Q4) |
| B1 denominator | the 24-month average daily market cap, or total assets where that average is below them | `larger_of_market_cap_and_total_assets` over the registry's `avg_24m_month_end` window (open term FTSEIR-Q3: month-end for daily) |
| B2 numerator | cash | `cash_non_earning` |
| B2 numerator | short-term interest-bearing securities | `deposits_interest_bearing`, `money_market_funds`, `commercial_paper`; `government_securities` and `debt_securities` have no term split, so they are open lines counted (FTSEIR-Q6) |
| B3 numerator | conventional interest income | `rev_interest` |
| B3 numerator | income from any non-compliant activity | `rev_impermissible_activity`, every B7 sector's revenue line, `rev_late_charges`, `fx_forward_income`, `gain_noncompliant_derivatives`, `income_other_unexplained` |
| B3 denominator | "total income" (undefined) | `revenue_readings`: total revenue, and total revenue plus other income, decided only where both agree (open term FTSEIR-Q1) |
| B7 sectors | twelve activities, cumulatively over 5% of total revenue | the sector list (4.3.1); the exemption for Islamic financial institutions is FTSEIR-Q2. All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |
| B9 | fixed-income preferred shares; trust units | the conduct rules |
| REIT branch | the guide's section 3 | not a block: FTSEIR-Q5 (below) |

### The REIT branch (guide section 3), recorded and not applied

The guide screens a REIT by its tenants and its assets' value, not by the equity rules. Until the registry has an `applies_to` field,
a REIT is reported not screened by these blocks. Its rules: B1, interest-bearing debt at most 33% of the assets' market value as
independently valued and reported (book value where no market value is available or market value is below book; enterprise value for
US, Canadian and Japanese REITs, 3.2.1, FTSEIR-C27); B3, two tests, tenants' non-compliant income at most 5% of the REIT's total income and
interest income from conventional investments at most 5% of its net income (3.1, FTSEIR-C28); B2 and B10, no test; B9, no fixed-income preferred shares (3.2.2);
B7, a tenant list narrower on defence (military aerospace and weapons of mass destruction) and wider on stem-cell operations, intended abortion,
donation-based fertility and surrogacy (3.1.1 to 3.1.10).

### Differences between the publisher's current edition and the design's table

None found: v1.7 (July 2026) and guide v1.4 (March 2026) read as the design's table prints them. The design's B1 denominator, "the larger of the
24-month average daily market cap and total assets", is now a registry denominator; the window is month-end, not daily (FTSEIR-Q3).

## Fixtures held by the open debt term (2026-12-22)

The engine reads a ratio as BORDERLINE, never PASS, when its numerator holds an open term the engine does not apply (evaluate.py, `numerator_held`). Here that term is FTSEIR-Q4: "total conventional debt": the texts name no instrument, and its interim is not one the engine applies. The fixtures were restated to the stricter verdict; nothing moved toward PASS.

- `ex-fir1-alone`: PASS to BORDERLINE; the open term in the numerator is FTSEIR-Q4.
- `ex-fir3-alone`: PASS to BORDERLINE; the open term in the numerator is FTSEIR-Q4.
- `ex-fir7-alone`: PASS to BORDERLINE; the open term in the numerator is FTSEIR-Q4.
- `ex-fir3-all-dic-ftseir`: SPLIT·dic-screen to SPLIT·dic-screen,ftse-idealratings; the open term in the numerator is FTSEIR-Q4.

B1 also reads BORDERLINE in ex-fir4-alone, ex-fir5-alone, ex-fir4-all-dic-ftseir; their verdicts rest on a FAIL and do not move.
