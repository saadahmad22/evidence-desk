<!-- set:ftse-yasaar@0.1.0 BEGIN -->
```
STANDARD:      FTSE Yasaar Global Equity Shariah Index Series, Ground Rules v4.6 (February 2026), with the Yasaar Shariah Supervisory Board opinion of 2024-02-02
SOURCE:        https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
PUBLISHED:     2026-02 (Ground Rules v4.6); board opinion 2024-02-02
VERIFIED:      2026-12-21 (every value quoted from the publisher's PDFs as served that day; sha256 of each text in citations.json)
SET:           ftse-yasaar@0.1.0 · edition ground-rules-v4.6-2026-02+opinion-2024-02-02 · terms FTSEY-Q<n> · authority publisher · framework religious
READ FROM:     the two PDFs at https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf and https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf, read in full on 2026-12-21
```

## Exclusions by activity (ftse-yasaar)
- B7 test: revenue_share. Excluded: conventional finance (non-Islamic banking, finance and insurance); alcohol and intoxicants (the whole process chain); pork-related products and non-halal food; entertainment (casinos, gambling, cinema, music, pornography and hotels); tobacco in all its forms and cannabis in any form; weapons, arms and defence manufacturing. [FTSEY-C8, FTSEY-C9, FTSEY-C10, FTSEY-C11, FTSEY-C12, FTSEY-C18, FTSEY-C19]
- B7 open (FTSEY-Q2): the list is stated to be not exhaustive: sectors the text does not name; interim: a sector the text does not name is unscreened on that axis, never passed.
- B7 open (FTSEY-Q5): the board opinion also lists forward currency transactions and derivatives (futures, options, contracts for differences) as excluded core activities; the registry has no activity line for either; interim: unscreened on that axis, never passed.
- B8 counterparty: N/A·NOT SOURCED. the Ground Rules and the board opinion state no counterparty rule. URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf ; URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ftse-yasaar)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 33.333% | loans, bonds | total_assets | exclude |
| B2 | interest-bearing assets | < 33.333% | cash_non_earning, deposits_interest_bearing, government_securities, commercial_paper, debt_securities, money_market_funds | total_assets | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity; interest income counted | total_revenue | exclude |
| B10 | receivables and cash | < 50% | receivables, cash_non_earning, deposits_interest_bearing | total_assets | exclude |

ftse-yasaar has no illiquid floor test

- B1 sources: FTSEY-C1, FTSEY-C14, FTSEY-C13
  - no averaging: one measurement, at the quarterly screening date
  - quarterly review on data at the close of the Monday four weeks before the review effective date (5.2)
- B2 sources: FTSEY-C2, FTSEY-C15
  - all cash is counted, interest-earning or not
  - the Ground Rules (the edition this package pins) say "less than"; the board opinion says "should not exceed" (<=): a difference of wording between the publisher's two documents, recorded here, the Ground Rules' < carried
- B3 sources: FTSEY-C4, FTSEY-C17
  - interest income is counted
  - the sector test of B7 is over the same total revenue (4.3.1)
- B10 sources: FTSEY-C3, FTSEY-C16
  - accounts receivable and cash, over total assets; no averaging
  - cash equivalents beyond bank deposits are not named by the text: open term FTSEY-Q4 says how they are read

```
READINGS:  B1: while FTSEY-Q3 is OPEN, loans and bonds, the registry's debt lines; counted, never dropped
```

## Instrument and conduct rules (ftse-yasaar)
- B9 conduct: N/A·NOT SOURCED. the Ground Rules state no conduct rule for an investor; the board opinion's bar on fixed-income instruments and interest-bearing accounts is on the index sponsor ("the Company"), not on a holder. URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf ; URL tried: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ftse-yasaar)
- sources: FTSEY-C7
- B5 is this set's own: it is never filled from another set.

## Drift and grace (ftse-yasaar)
- buffer: 33.333% +/- 5% (a relative band, the text's own words): below 31.667% and 35% or above
- sources: FTSEY-C5, FTSEY-C6

## Undefined terms (ftse-yasaar)
```
DETERMINATION HIERARCHY   ftse-yasaar@0.1.0
  T1  the Ground Rules' own text — the standard
  T2  the Yasaar Shariah Supervisory Board opinion of 2024-02-02 — the board's own statement of the same ratios; where its wording differs it is recorded beside the Ground Rules', never preferred
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  a later version of the Ground Rules, or the Yasaar Shariah Supervisory Board's own ruling on a term
```
```
FTSEY-Q1  B5 "purification of dividends at 5%": a flat 5% of each dividend, or the company's own impermissible-income ratio at 5% of revenue
    status:   OPEN
    interim:  both readings computed, the larger owed
    cites:    FTSEY-C7
FTSEY-Q2  B7 the list is stated to be not exhaustive: sectors the text does not name
    status:   OPEN
    interim:  a sector the text does not name is unscreened on that axis, never passed
    cites:    FTSEY-C12
FTSEY-Q3  B1 what "debt" counts: the Ground Rules name no instrument
    status:   OPEN
    interim:  loans and bonds, the registry's debt lines; counted, never dropped
    cites:    FTSEY-C1
FTSEY-Q4  B10 the text says "cash" only: whether bank deposits and other cash equivalents count as cash
    status:   OPEN
    interim:  bank deposits are counted as cash (the board opinion's B2 wording names CDs among cash-like items); securities and money-market funds, not named as cash, are not added
    cites:    FTSEY-C3, FTSEY-C15, FTSEY-C16
FTSEY-Q5  B7 the board opinion also lists forward currency transactions and derivatives (futures, options, contracts for differences) as excluded core activities; the registry has no activity line for either
    status:   OPEN
    interim:  unscreened on that axis, never passed
    cites:    FTSEY-C18, FTSEY-C19
```
<!-- set:ftse-yasaar@0.1.0 END -->
