# === STANDARD === ratings-intelligence@0.1.0: RATINGS-INTELLIGENCE (Ratings Intelligence house screen)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ratings-intelligence/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ratings-intelligence@0.1.0 BEGIN -->
```
STANDARD:      Ratings Intelligence, Shariah Screening Criteria For Equities, from its Shariah Screening Services page: a screening vendor's market-wide house screen, set by its own Shariah supervisory board
SOURCE:        https://www.ratingsintelligence.com/shariah-screening.html
PUBLISHED:     2026-09-09 (the page's Last-Modified; the vendor keeps no list of editions)
VERIFIED:      2026-12-21 (every quote from the saved copy of the vendor's page as served that day; sha256 in citations.json)
SET:           ratings-intelligence@0.1.0 · edition 2026-09-09-page · terms RI-Q<n> · authority publisher · framework religious
READ FROM:     the vendor's page https://www.ratingsintelligence.com/shariah-screening.html, read on 2026-12-21; its history (the 2025-01-16 to 2026-09-06 text counted interest in B3) is in the cover, not a value source
```

## Exclusions by activity (ratings-intelligence)
- B7 test: revenue_share. Excluded: alcohol (the whole chain, sales to the alcohol industry included; a landlord apportioned by the floor area its tenants use); conventional financial services (Islamic banks, institutions and insurers excepted on four conditions; a converting company counted compliant on four criteria); gambling; pork; pornography (adult-themed games and abusive content included); tobacco (tobacco-funded research and cigarette paper included); advertising of the named and all other non-Islamic activities; media and entertainment (music, movies, television shows, cinemas; news, newspapers, sports, children's and educational channels, text advertising and animation excepted); gold and silver traded as cash on a deferred basis (an exploration-stage company with hedged output fails; so does one with a derivative loss that hedged more than one-third of its output). [RI-C1, RI-C14, RI-C15, RI-C16, RI-C17, RI-C18, RI-C19, RI-C20, RI-C21, RI-C22, RI-C23, RI-C24]
- B7 open (RI-Q5): B7's open words: advertising of "all other non-Islamic activities", "abusive/offensive" content, and "revenue from advertising and media businesses" (all advertising revenue, or only content that contravenes Islam); also the landlord rule's floor area, which filings rarely give; interim: the named activities counted. The rest is reported unscreened on that axis (§C5's default, as SPSH-Q6). Advertising revenue on two readings (all of it outside the excepted channels and text ads; ads for the named activities only), decided only where both agree. A landlord's rent from tenants in an excluded activity, where the filing gives no area, prints OPEN, never zero without saying so (as OJK-Q4).
- B7 open (RI-Q6): the converting-company rule: how a filing shows a "complete roadmap" within the board's time frame; interim: counted compliant only where the company's own annual report carries its Shariah board's approval of the conversion roadmap and its supervision. Otherwise screened as conventional finance.
- B7 open (RI-Q7): the exemption of a "fully Shariah-compliant" company from the accounting screens (no list; board approval); interim: not taken: B1-B2 run on every company, and one that would pass only through the exemption is BORDERLINE (as SPSH-Q4).
- ratings-intelligence has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ratings-intelligence)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | N/A·NOT SOURCED | debt as the page lists it: long-term, short-term and current-portion interest-bearing debt as disclosed by management, plus overdrafts and bridge loans; out: non-interest-bearing operating liabilities, Islamic debt, non-interest-bearing debt, a sovereign body's non-interest loans. RI-Q1: count loans, bonds, convertibles, hybrid and finance_lease. islamic_financing, sukuk_issued and non-interest-bearing debt stay out, as the text says. Compute with and without operating_lease and lease_unspecified, decided only where both agree (as SPSH-Q1). Denominator, RI-Q2: the market value of equity as the moving average daily closing price over the window times total shares outstanding; daily closes over the window ending at the last close before the screen date, times shares outstanding from the latest filing's cover, each with its E-id | market_cap | — |
| B2 | interest-bearing assets | N/A·NOT SOURCED | cash plus interest-bearing securities as a closed sum of nine lines, all cash counted (cash in hand and current accounts included): cash deposits, term deposits, short-term interest-based securities, marketable securities, short-term investments held for sale or trading, government bonds classified as short-term investments, and mutual and equity funds held for sale or trading; Islamic investments out. RI-Q3: the nine lines as a closed sum, equity funds held for trading included as written; long-term debt securities out; marketable securities on two readings (all of them; debt securities only), decided only where both agree; Islamic investments out where the filing identifies them. Denominator: the same average market value of equity as B1 (RI-Q2) | market_cap | — |
| B3 | impermissible income | < 5% | rev_alcohol, rev_pork, rev_gambling, rev_adult_entertainment, rev_tobacco, rev_gold_silver_deferred, rev_advertising_excluded, rev_music, rev_cinema_film, rev_insurance_conventional, rev_impermissible_activity; interest income excluded | revenue_readings | exclude |

ratings-intelligence has no illiquid floor test
ratings-intelligence has no receivables and cash test

- B1 interest-bearing debt: N/A·NOT SOURCED. the ceiling of Leverage Compliance is printed in the page's HTML inside markup (a raw less-than sign) that the citation check's visible-text rule strips, so no quote of the visible text holds it; it is not filled from the design. Numerator, averaging and lines are quoted below. URL tried: https://www.ratingsintelligence.com/shariah-screening.html Quoted so far: numerator: debt as the page lists it: long-term, short-term and current-portion interest-bearing debt as disclosed by management, plus overdrafts and bridge loans; out: non-interest-bearing operating liabilities, Islamic debt, non-interest-bearing debt, a sovereign body's non-interest loans. RI-Q1: count loans, bonds, convertibles, hybrid and finance_lease. islamic_financing, sukuk_issued and non-interest-bearing debt stay out, as the text says. Compute with and without operating_lease and lease_unspecified, decided only where both agree (as SPSH-Q1). Denominator, RI-Q2: the market value of equity as the moving average daily closing price over the window times total shares outstanding; daily closes over the window ending at the last close before the screen date, times shares outstanding from the latest filing's cover, each with its E-id [RI-C5, RI-C6]; denominator: market_cap [RI-C4, RI-C9].
- B2 interest-bearing assets: N/A·NOT SOURCED. the ceiling of Cash Compliance is printed in the page's HTML inside markup that the citation check's visible-text rule strips: the same cause as B1. Numerator and averaging are quoted below. URL tried: https://www.ratingsintelligence.com/shariah-screening.html Quoted so far: numerator: cash plus interest-bearing securities as a closed sum of nine lines, all cash counted (cash in hand and current accounts included): cash deposits, term deposits, short-term interest-based securities, marketable securities, short-term investments held for sale or trading, government bonds classified as short-term investments, and mutual and equity funds held for sale or trading; Islamic investments out. RI-Q3: the nine lines as a closed sum, equity funds held for trading included as written; long-term debt securities out; marketable securities on two readings (all of them; debt securities only), decided only where both agree; Islamic investments out where the filing identifies them. Denominator: the same average market value of equity as B1 (RI-Q2) [RI-C8]; denominator: market_cap [RI-C7, RI-C9].
- B3 sources: RI-C1, RI-C2
  - non-permissible income other than interest income, over revenue; interest income is left out of the numerator and of the denominator's second reading (the text states interest out twice)
  - the same 5% is B7's tolerance

```
READINGS:  B3: while RI-Q4 is OPEN, numerator: B7-sector revenue plus non-permissible investment income (gains, dividends and equity-method income from non-compliant holdings), interest out. Denominator: total revenue, and total revenue plus other income with interest income left out (the text's "total business incomes (excluding interest income)"), decided only where both agree (as FTSEIR-Q1)
```

## Instrument and conduct rules (ratings-intelligence)
- ratings-intelligence has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ratings-intelligence)
- label: purification · attribution: revenue_share
- base: dividends received × the dividend purification ratio: non-permissible revenue, interest income included, over total revenue, on the sixteen listed lines, from the latest annual report (else detailed quarterly reports or the prospectus); who owes it, and gains: N/A·NOT SOURCED
- who owes: N/A·NOT SOURCED
- gains: N/A·NOT SOURCED
- sources: RI-C10, RI-C11, RI-C12, RI-C13
- a fund held: N/A·NOT SOURCED. the page states no rule for a fund held. URL tried: https://www.ratingsintelligence.com/shariah-screening.html
- B5 is this set's own: it is never filled from another set.

## Drift and grace (ratings-intelligence)
- B6 drift and grace: N/A·NOT SOURCED. The page states no buffer, band or grace; stocks are reviewed daily, as its data basis says. URL tried: https://www.ratingsintelligence.com/shariah-screening.html

## Undefined terms (ratings-intelligence)
```
DETERMINATION HIERARCHY   ratings-intelligence@0.1.0
  T1  Ratings Intelligence, Shariah Screening Criteria For Equities (its Shariah Screening Services page), undated; the vendor's own text, not the S&P methodology — the standard
  T2  N/A·NOT SOURCED — the vendor's board page was saved; no value rests on it
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a Ratings Intelligence text that states the 5% test with interest income included, or whose markup the citation check can read
```
```
RI-Q4  B3 B3's "revenue" (total revenue, or revenue plus other income), and whether "non-permissible income" includes non-permissible investment income (B5's list names it)
    status:   OPEN
    interim:  numerator: B7-sector revenue plus non-permissible investment income (gains, dividends and equity-method income from non-compliant holdings), interest out. Denominator: total revenue, and total revenue plus other income with interest income left out (the text's "total business incomes (excluding interest income)"), decided only where both agree (as FTSEIR-Q1)
    cites:    RI-C1, RI-C2
RI-Q5  B7 B7's open words: advertising of "all other non-Islamic activities", "abusive/offensive" content, and "revenue from advertising and media businesses" (all advertising revenue, or only content that contravenes Islam); also the landlord rule's floor area, which filings rarely give
    status:   OPEN
    interim:  the named activities counted. The rest is reported unscreened on that axis (§C5's default, as SPSH-Q6). Advertising revenue on two readings (all of it outside the excepted channels and text ads; ads for the named activities only), decided only where both agree. A landlord's rent from tenants in an excluded activity, where the filing gives no area, prints OPEN, never zero without saying so (as OJK-Q4)
    cites:    RI-C22, RI-C23, RI-C15, RI-C20
RI-Q6  B7 the converting-company rule: how a filing shows a "complete roadmap" within the board's time frame
    status:   OPEN
    interim:  counted compliant only where the company's own annual report carries its Shariah board's approval of the conversion roadmap and its supervision. Otherwise screened as conventional finance
    cites:    RI-C17, RI-C16
RI-Q7  B7 the exemption of a "fully Shariah-compliant" company from the accounting screens (no list; board approval)
    status:   OPEN
    interim:  not taken: B1-B2 run on every company, and one that would pass only through the exemption is BORDERLINE (as SPSH-Q4)
    cites:    RI-C16
```
<!-- set:ratings-intelligence@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (ratings-intelligence)

Read from Ratings Intelligence's Shariah Screening Criteria For Equities page (its Shariah Screening Services page), saved 2026-12-21; the page
is byte-identical to the design's copy. It is the vendor's own text, not the S&P methodology that names it. The vendor's own history (five
Internet Archive captures: 2019 and 2021 leave interest out of the income test, 2025-01-16 to 2026-09-06 count it, the served text leaves it
out twice) is history only and no value rests on it. The page's Research Reports, sent by email after a name-and-email form, were not
reached (nothing was submitted).

**The two ceilings are not filled.** The page's HTML prints the leverage and cash ceilings inside markup that the citation check's
visible-text rule removes (a raw less-than sign opens a fake tag), so no quote of the visible text holds them and `check_package.py` refuses a
ceiling without one. B1 and B2 are therefore `not_sourced` with their numerators, lines and averaging quoted, and read N/A·NOT SOURCED in every
verdict, which fails closed. A tool fix in `scripts/verify_citations.py` `visible()` lets the saved HTML's own words be quoted.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | debt over the 36-month average market value of equity | numerator and averaging quoted; ceiling not filled (RI-Q1, RI-Q2) |
| B2 | cash plus interest-bearing securities, a closed sum of nine lines | quoted; ceiling not filled (RI-Q3) |
| B3 | non-permissible income other than interest income over revenue, under 5% | `rev_*` lines; `revenue_readings` (RI-Q4) |
| B5 | dividends × the ratio that counts interest, over total revenue | defined; who owes and gains N/A·NOT SOURCED |
| B7 | nine sectors, the same 5% | `revenue_share` (RI-Q5 to RI-Q7) |

- **Closest set.** `s-and-p-shariah` differs on B2, B3, B5, B6 and B7 (this page leaves interest out of B3 and divides B5 by total revenue).
