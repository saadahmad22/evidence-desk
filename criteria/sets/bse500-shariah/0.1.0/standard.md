# === STANDARD === bse500-shariah@0.1.0: BSE500-SHARIAH

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/bse500-shariah/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:bse500-shariah@0.1.0 BEGIN -->
```
STANDARD:      BSE Index Services Pvt. Ltd., BSE 500 SHARIAH Index Methodology (August 2026): the Shariah screen supplied by ShariahCap LLP
SOURCE:        https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf
PUBLISHED:     2026-08 (edition named on the document's cover)
VERIFIED:      2026-12-22 (every quote from the saved copy of the publisher's methodology; sha256 of its text in citations.json, and of the file: f23c794144f9bb02, equal to the design's)
SET:           bse500-shariah@0.1.0 · edition 2026-08 · terms BSESH-Q<n> · authority publisher · framework religious
READ FROM:     the methodology https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf, read on 2026-12-22
```

## Exclusions by activity (bse500-shariah)
- B7 test: primary_purpose. Excluded: alcohol; conventional financial services; gambling; non-halal food; pork; tobacco; vulgar entertainment; narcotics. [BSESH-C7, BSESH-C8]
- B7 open (BSESH-Q5): B7's "core business"; interim: both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; revenue below that line counts in B3.
- B7 open (BSESH-Q6): B7's scope words: "conventional financial services" (Islamic providers out by the word "conventional"), "non-halal food", "vulgar entertainment" (music, cinema), "narcotics" (licensed medicines), and the chain link "consumption"; interim: each name mapped to the closest activity id: conventional financial services to act_banking_interest and act_insurance_conventional, vulgar entertainment to act_adult_entertainment; "consumption" read as selling for consumption on the premises (bars, casinos, restaurants serving the listed items). Non-halal food other than pork, music and cinema (in or out of "vulgar entertainment") and narcotics are unscreened on that axis, never passed silently; weapons and defence are not screened by this set, and the line says "not named by the set".
- bse500-shariah has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (bse500-shariah)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 25% | loans, bonds, convertibles, hybrid, finance_lease, islamic_financing, sukuk_issued, related_party_debt_interest_bearing, supply_chain_finance_conventional; open (BSESH-Q1): operating_lease, lease_unspecified | total_assets | exclude |
| B3 | impermissible income | < 3% | rev_interest, gain_noncompliant_derivatives, rev_impermissible_activity, rev_alcohol, rev_gambling, rev_tobacco, rev_pork, rev_adult_entertainment, rev_insurance_conventional, rev_cannabis_recreational, rev_tobacco_retail, rev_ads_impermissible_clients; open (BSESH-Q4): rev_late_charges, rev_music, rev_cinema_film, income_other_unexplained; interest income counted | revenue_readings | exclude |

bse500-shariah has no interest-bearing assets test
bse500-shariah has no illiquid floor test
bse500-shariah has no receivables and cash test

- B1 sources: BSESH-C1, BSESH-C5
  - Debt / Total Asset under 25%, so a ratio of exactly 25% fails; one threshold, no window or averaging
  - the text says Debt, without 'interest-bearing': islamic_financing and sukuk_issued are counted too (as SOLWESS-Q1 reads 'Total Debt')
  - statements: BSESH-Q2
- B3 sources: BSESH-C2, BSESH-C3, BSESH-C4
  - non-permissible revenue, all interest income included, over total revenue under 3% (4% until 2025-09-19, after close); one cumulative test; no majority test
  - total revenue is read two ways (BSESH-Q3)
  - revenue from every B7 activity, at every link from production to marketing, is counted here; revenue the filing does not split prints OPEN

```
READINGS:  B1: while BSESH-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; preference shares classed as borrowings are carried in `hybrid` where the filing so classes them (the registry has no preference_shares_issued line)
           B1: while BSESH-Q1 is OPEN, count `loans`, `bonds`, `convertibles`, `hybrid` (at principal), `finance_lease`, and also `islamic_financing` and `sukuk_issued`, because the text says "Debt" without "interest-bearing" (as SOLWESS-Q1); `operating_lease` and `lease_unspecified` counted and not counted, decided only where both agree
           B1: while BSESH-Q2 is OPEN, the latest audited annual consolidated statements available at the quarterly reference date (for a US filer, the latest 10-K, never a 10-Q): year-end balances for B1, the fiscal year's flows for B3, no averaging; labelled the template's reading (as TAUR-Q5)
           B3: while BSESH-Q4 is OPEN, its open lines are held, not applied by the engine: the proposed line rev_interest_bearing_investment_income (income on fixed-income holdings, computed in and out, decided only where both agree) has no registry line, so a B3 PASS reads BORDERLINE until the line is built; a FAIL stands; rev_late_charges, rev_music, rev_cinema_film and income_other_unexplained (revenue the filing does not split) counted and not counted, decided only where both agree
           B3: while BSESH-Q3 is OPEN, both readings: revenue alone, and revenue plus other income, decided only where both agree (as SOLWESS-Q4)
           B3: while BSESH-Q4 is OPEN, held, not applied by the engine: the proposed line `rev_interest_bearing_investment_income` (income on fixed-income holdings) has no registry line, so a B3 PASS reads BORDERLINE; `rev_interest` (operating and non-operating, gross) and revenue from every B7 activity at every link from production to marketing is always counted; `rev_late_charges`, `rev_music`, `rev_cinema_film` and `income_other_unexplained` (revenue the filing does not split) counted and not counted, decided only where both agree
```

## Instrument and conduct rules (bse500-shariah)
- common stocks only (Index Eligibility, p. 5); otherwise none, an index text. [BSESH-C10]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (bse500-shariah)
- label: purification · attribution: revenue_share
- base: dividends x (non-permissible revenue / total revenue), the text's Dividend Purification Ratio (p. 4); the holder, on each dividend received, at the ratio of the latest statements screened before the payment date; gains N/A·NOT SOURCED
- who owes: the holder (interim, BSESH-Q7)
- gains: N/A·NOT SOURCED
- sources: BSESH-C6
- a fund held: N/A·NOT SOURCED. the methodology states no purification duty of an index fund. URL tried: https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (bse500-shariah)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: BSESH-C11, BSESH-C12, BSESH-C13, BSESH-C5

## Undefined terms (bse500-shariah)
```
DETERMINATION HIERARCHY   bse500-shariah@0.1.0
  T1  BSE Index Services Pvt. Ltd. (formerly Asia Index Pvt. Ltd.), BSE 500 SHARIAH Index Methodology, August 2026, pp. 3-6 and the Appendix (p. 14) — the standard
  T2  the index's own page, whose 'Methodology' link names no edition and served this edition on 2026-11-15; the publisher's index list of 2026-11-12 still lists the index — shows the August 2026 edition is the current one (the link test); the page is script-rendered and holds no text of its own in the saved copy
  T3  N/A·NOT SOURCED — no tradition is declared in the text; the screens are supplied by ShariahCap LLP, whose scholars the text names
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the methodology, or the publisher's own ruling on a term
```
```
BSESH-Q1  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; preference shares classed as borrowings are carried in `hybrid` where the filing so classes them (the registry has no preference_shares_issued line)
    cites:    BSESH-C1
BSESH-Q2  B1 the accounting screen's data basis: which statements, as of when, any averaging (only the sector screen names "the latest audited financial statement")
    status:   OPEN
    interim:  the latest audited annual consolidated statements available at the quarterly reference date (for a US filer, the latest 10-K, never a 10-Q): year-end balances for B1, the fiscal year's flows for B3, no averaging; labelled the template's reading (as TAUR-Q5)
    cites:    BSESH-C1, BSESH-C8
BSESH-Q3  B3 B3's "Total Revenue": revenue alone, or revenue plus other income (interest included)
    status:   OPEN
    interim:  both readings: revenue alone, and revenue plus other income, decided only where both agree (as SOLWESS-Q4)
    cites:    BSESH-C2
BSESH-Q4  B3 open lines: rev_late_charges, rev_music, rev_cinema_film, income_other_unexplained (also B3)
    status:   OPEN
    interim:  held, not applied by the engine: the proposed line rev_interest_bearing_investment_income (income on fixed-income holdings, computed in and out, decided only where both agree) has no registry line, so a B3 PASS reads BORDERLINE until the line is built; a FAIL stands; rev_late_charges, rev_music, rev_cinema_film and income_other_unexplained (revenue the filing does not split) counted and not counted, decided only where both agree
    cites:    BSESH-C3
BSESH-Q5  B7 B7's "core business"
    status:   OPEN
    interim:  both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; revenue below that line counts in B3
    cites:    BSESH-C7
BSESH-Q6  B7 B7's scope words: "conventional financial services" (Islamic providers out by the word "conventional"), "non-halal food", "vulgar entertainment" (music, cinema), "narcotics" (licensed medicines), and the chain link "consumption"
    status:   OPEN
    interim:  each name mapped to the closest activity id: conventional financial services to act_banking_interest and act_insurance_conventional, vulgar entertainment to act_adult_entertainment; "consumption" read as selling for consumption on the premises (bars, casinos, restaurants serving the listed items). Non-halal food other than pork, music and cinema (in or out of "vulgar entertainment") and narcotics are unscreened on that axis, never passed silently; weapons and defence are not screened by this set, and the line says "not named by the set"
    cites:    BSESH-C7
BSESH-Q7  B5 B5: who owes, and which period's ratio applies to a dividend
    status:   OPEN
    interim:  each holder, on each dividend received, at the ratio of the latest statements screened before the payment date; gains `N/A·NOT SOURCED`; the line is labelled `interim`
    cites:    BSESH-C6
BSESH-Q8  B6 B6: the accounting screen applies "on an ongoing basis" while screening is quarterly and no mid-quarter Shariah exit is stated
    status:   OPEN
    interim:  the verdict is `FAIL` at the first failing screen of any statements, with no buffer; the line prints "the index acts at its quarterly review"; what a sale owes `N/A·NOT SOURCED`
    cites:    BSESH-C11, BSESH-C5
```
<!-- set:bse500-shariah@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (bse500-shariah)

Read from BSE Index Services' BSE 500 SHARIAH Index Methodology, August 2026, saved 2026-12-22 from the publisher's link (the file is byte-identical
to the design's copy). The index's own page is script-rendered and holds no text in the saved copy; the methodology link it serves is the document read.
The screens bind one index and are worded for the BSE 500's common stocks: a verdict under them is the tool's reading, never the publisher's list.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | Debt / Total Asset under 25% | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `islamic_financing`, `sukuk_issued`; open leases (BSESH-Q1) |
| B3 | Non-Permissible Revenue (all interest incomes) / Total Revenue under 3% (4% until 2025-09-19) | `rev_*` lines (cannabis, tobacco retail and impermissible-client advertising included); total revenue two ways (BSESH-Q3); classes (BSESH-Q4) |
| B5 | Dividends x (non-permissible revenue / total revenue) | `base` (BSESH-Q7); gains N/A |
| B6 | quarterly screen; no addition between rebalancings | `sale_timing` (BSESH-Q8) |
| B7 | eight activities as the core business | seven entries on both readings (largest segment, and more than half of revenue) (BSESH-Q5); non-halal food other than pork, music, film and narcotics are listed unscreened (BSESH-Q6) |

- **Strictest line.** 25% of total assets with `<` (a ratio of exactly 25% fails) and 3% of total revenue: no held set uses a 3% income test.
- **Not carried:** the BSE 500 universe, the 9% cap, quarterly rebalancing and surveillance rules are index construction.
- **Open:** interest-bearing investment income has no registry line, so a B3 PASS reads BORDERLINE (BSESH-Q4).
