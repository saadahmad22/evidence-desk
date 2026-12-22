<!-- set:snb-capital@0.1.0 BEGIN -->
```
STANDARD:      SNB Capital, Shariah committee's investment controls, section 25(d), part 1 (equity funds and equity ETFs) with parts 3 to 5, of its public funds' terms
SOURCE:        https://snbcapital.com/documents/529288/0/SNB+Capital+Saudi+Dividend+Equity+Fund+T%26Cs.pdf/e5344927-502c-d516-ab9e-760df3261864?t=1788436238422
PUBLISHED:     2026-08-20 (a Saudi equity fund's terms; the same text in terms of 2025-06-24 and 2026-07-16)
VERIFIED:      2026-12-21 (every quote from the saved copies of the publisher's terms as served that day; sha256 of each text in citations.json)
SET:           snb-capital@0.1.0 · edition 2026-08-20 · terms SNBC-Q<n> · authority publisher · framework religious
READ FROM:     a Saudi equity fund's terms https://snbcapital.com/documents/529288/0/SNB+Capital+Saudi+Dividend+Equity+Fund+T%26Cs.pdf/e5344927-502c-d516-ab9e-760df3261864?t=1788436238422 and a sector equity fund's terms https://snbcapital.com/documents/529288/0/MSEF-Ar.pdf/8b1b9e6d-8b13-255a-b425-ef0fee5c9557?t=1753354374470, read on 2026-12-21
```

## Exclusions by activity (snb-capital)
- B7 test: primary_purpose. Excluded: conventional banks; alcohol; tobacco; pork; gambling; "and the like" (SNBC-Q5): adult entertainment, conventional insurance subject to SNBC-Q6. [SNBC-C4]
- B7 open (SNBC-Q5): B7's test and its open list ("and the like"); interim: `primary_purpose` on core section 3.1's two readings (largest segment; more than half of revenue), decided only where both agree, over the named activities plus those every held religious set with a list names (adult entertainment; conventional insurance subject to SNBC-Q6); revenue from them below the line counts in B3.
- B7 open (SNBC-Q6): the insurer condition: what shows that "a Shariah committee supervises its business"; interim: an insurer passes this test only where its own annual report carries a Shariah committee's or board's report on its operations (as FTSEIR-Q2's interim); otherwise it fails as conventional insurance. A filing read by hand: the engine does not read it, so it is unscreened on that axis, never a PASS.
- snb-capital has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (snb-capital)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (SNBC-Q1): operating_lease, lease_unspecified | total_assets_or_market_cap | exclude |
| B2 | interest-bearing assets | ≤ 33% | deposits_interest_bearing; out: cash_non_earning, deposits_islamic, equity_securities; open (SNBC-Q3): money_market_funds, government_securities, commercial_paper, debt_securities | total_assets_or_market_cap | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_pork, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, gain_noncompliant_derivatives; open (SNBC-Q5): rev_cinema_film; interest income counted | revenue_readings | exclude |

snb-capital has no illiquid floor test
snb-capital has no receivables and cash test

- B1 sources: SNBC-C1, SNBC-C12
  - the company's total borrowing at riba at most 33% of the greater of total assets and total market value; applies to a company whose activity is permissible and which sometimes deals in the prohibited
  - the engine has no single higher-of denominator: the denominator is read two ways (SNBC-Q2), so a PASS needs the total-assets reading to pass too; islamic financing and sukuk issued are out
  - statements: SNBC-Q9
- B2 sources: SNBC-C2, SNBC-C12
  - the company's total interest-bearing deposits at most 33% of the same denominator; non-earning cash is out; a silent filing's deposit not called non-interest-bearing or Islamic counts (T4)
  - the denominator is read two ways (SNBC-Q2)
- B3 sources: SNBC-C3, SNBC-C13
  - income not compliant with the controls, from any source, interest included, at most 5% of the company's total income; no majority test
  - the ratios do not make the prohibited permissible
  - total income is read two ways (SNBC-Q4)

```
READINGS:  B1: while SNBC-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; the denominator's date (SNBC-Q2) is held, read two ways
           B1: while SNBC-Q2 is OPEN, the denominator is read two ways, total assets and the higher of total assets and market capitalisation at the run's price date, decided only where both agree. The statement-date market value of the design's interim is not computed (the engine has one price date): a company within the line on the higher reading and over it on total assets is BORDERLINE, never PASS
           B1: while SNBC-Q1 is OPEN, count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; `islamic_financing` and `sukuk_issued` are out; `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree (as ALBC-Q1)
           B2: while SNBC-Q3 is OPEN, its open lines are both readings: money_market_funds, government_securities, commercial_paper and debt_securities counted and not counted, decided only where both agree; the denominator's date (SNBC-Q2) is held, read two ways
           B2: while SNBC-Q2 is OPEN, the denominator is read two ways, total assets and the higher of total assets and market capitalisation at the run's price date, decided only where both agree. The statement-date market value of the design's interim is not computed (the engine has one price date): a company within the line on the higher reading and over it on total assets is BORDERLINE, never PASS
           B2: while SNBC-Q3 is OPEN, `deposits_interest_bearing` counted; `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities` computed in and out, decided only where both agree; a silent filing's deposits presumed interest-earning (T4)
           B3: while SNBC-Q5 is OPEN, its open lines are counted: the lines of every activity B7 bars (SNBC-Q5), so revenue from them below the core-business line counts here
           B3: while SNBC-Q4 is OPEN, total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1)
```

## Instrument and conduct rules (snb-capital)
- no guarantee of the investment or its returns by the manager, except for the manager's own negligence or breach; a benchmark only if compliant; the fund's surplus cash is never put in options, swaps, futures, preferred shares or conventional bonds (part 3). [SNBC-C7]
- the fund borrows only in Shariah-approved forms (tawarruq, murabaha, ijara ending in ownership, diminishing musharaka), never a conventional interest loan, at most 15% of net asset value for at most a year, with no pledge, and may lend its assets up to 30% of net asset value under the committee's standards (3(k)). [SNBC-C10]
- derivatives only to hedge, after the committee's approval, at most 15% of net asset value (3(s)). [SNBC-C11]
- share class: common only (by the preferred-share bar, for the fund's cash); for an investor, N/A·NOT SOURCED; short selling: N/A·NOT SOURCED. [SNBC-C7]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (snb-capital)
- label: purification · attribution: revenue_share
- base: dividends received x (the company's non-compliant revenue / its total revenues), the text's own formula (seventh), for the fund; the non-compliant income is set aside yearly for charity; gains OPEN (SNBC-Q8)
- who owes: the fund
- gains: not named in the text: printed, the amount OPEN, never zero (SNBC-Q8)
- sources: SNBC-C5, SNBC-C8
- a fund held: the manager identifies the non-compliant income, pays it into a special account and spends it on charity, every year (part 4) [SNBC-C8]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (snb-capital)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: the prohibited revenue is purified where a share is kept under the hold exception; a drift sale owes N/A·NOT SOURCED beyond B5. [SNBC-C6]
- sources: SNBC-C6, SNBC-C9

## Undefined terms (snb-capital)
```
DETERMINATION HIERARCHY   snb-capital@0.1.0
  T1  SNB Capital, Shariah committee's investment controls, section 25(d) of a Saudi equity fund's terms (notified 2026-08-20), part 1 with parts 3 to 5 — the standard
  T2  a sector equity fund's terms (notified 2025-06-24), the same clauses; the manager's fund pages link each fund's terms and the regulator's copies agree with them, read 2026-12-21 — shows the text is the manager's common text and current; the 2025 edition says 'standards' where the 2026 says 'controls', the substance the same
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the funds' terms, or the committee's own ruling on a term
```
```
SNBC-Q1  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; the denominator's date (SNBC-Q2) is held, read two ways
    cites:    SNBC-C1
SNBC-Q2  B1 B1's and B2's "total market value": on what date, averaged or not (also B2)
    status:   OPEN
    interim:  the denominator is read two ways, total assets and the higher of total assets and market capitalisation at the run's price date, decided only where both agree. The statement-date market value of the design's interim is not computed (the engine has one price date): a company within the line on the higher reading and over it on total assets is BORDERLINE, never PASS
    cites:    SNBC-C1
SNBC-Q3  B2 open lines: money_market_funds, government_securities, commercial_paper, debt_securities (also B2)
    status:   OPEN
    interim:  both readings: money_market_funds, government_securities, commercial_paper and debt_securities counted and not counted, decided only where both agree; the denominator's date (SNBC-Q2) is held, read two ways
    cites:    SNBC-C2
SNBC-Q4  B3 B3's "total income": undefined
    status:   OPEN
    interim:  total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1)
    cites:    SNBC-C3
SNBC-Q5  B3 open lines: rev_cinema_film (also B7)
    status:   OPEN
    interim:  counted: the lines of every activity B7 bars (SNBC-Q5), so revenue from them below the core-business line counts here
    cites:    SNBC-C4
SNBC-Q6  B7 the insurer condition: what shows that "a Shariah committee supervises its business"
    status:   OPEN
    interim:  an insurer passes this test only where its own annual report carries a Shariah committee's or board's report on its operations (as FTSEIR-Q2's interim); otherwise it fails as conventional insurance. A filing read by hand: the engine does not read it, so it is unscreened on that axis, never a PASS
    cites:    SNBC-C4
SNBC-Q7  B6 the hold exception: how much is "a small amount", measured against market value alone
    status:   OPEN
    interim:  not applied: a holding over 33% is due for sale as any other breach; the verdict line prints that the committee may approve a hold for a slight overshoot (eighth), never assumed
    cites:    SNBC-C6
SNBC-Q8  B5 B5 for a holder of the shares: gains, and the revenue ratio's lines
    status:   OPEN
    interim:  dividends received x (the company's non-compliant revenue / its total revenues, the text's own denominator), labelled `interim`; gains `OPEN`
    cites:    SNBC-C5
SNBC-Q10  B6 B6's clock: from the change, or from the yearly study
    status:   OPEN
    interim:  from the first run that computes the breach; the sale due within 90 days, its days printed
    cites:    SNBC-C6, SNBC-C9
```
<!-- set:snb-capital@0.1.0 END -->
