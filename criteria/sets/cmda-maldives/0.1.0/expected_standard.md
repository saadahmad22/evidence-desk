<!-- set:cmda-maldives@0.1.0 BEGIN -->
```
STANDARD:      Maldives Capital Market Development Authority (CMDA), Regulation on Shariah Screening of Equity Securities, Regulation No. 2013/R-55 of 2013-07-21 (Government Gazette vol. 42 no. 109, in force from that day, s.12)
SOURCE:        https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
PUBLISHED:     2013-07-21 (original text; the regulation's page and the Authority's list of regulations show no amendment, consolidation or cancellation, read 2026-12-21)
VERIFIED:      2026-12-21 (every value quoted from the publisher's English PDF as served that day; sha256 of the text in citations.json)
SET:           cmda-maldives@0.1.0 · edition 2013-07 · terms CMDA-Q<n> · authority publisher · framework religious
READ FROM:     the English text at https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf, read in full on 2026-12-21; the Dhivehi version at https://cmda.gov.mv/storage/uploads/Ejo63Qwr/udll8vg7.pdf is listed and not machine-verified
```

## Exclusions by activity (cmda-maldives)
- B7 test: primary_purpose. Excluded: financial services based on riba (interest); gambling; manufacture or sale of non-halal products or related products; any other activity deemed non-permissible according to the Shari'ah principles. [CMDA-C4, CMDA-C5, CMDA-C6, CMDA-C7, CMDA-C8]
- B7 open (CMDA-Q7): "a substantial part" of the business, undefined; interim: No number of its own is needed. "Core business" is primary_purpose, with §C5's two readings (the largest revenue segment, and more than half of revenue), decided only where both agree. Every smaller share of s.4(a) revenue is tested by B3's ≤ 5% of total revenue, which s.4(b) applies to any company that has such an activity under either reading of CMDA-Q1. So any share that could be "substantial" already fails above 5%.
- B7 open (CMDA-Q8): B7's open edges: "related products" of non-halal products, and the catch-all (d); the English says "deemed non-permissible according to the Shari'ah principles"; the Dhivehi says declared by "the relevant offices", none named; interim: Treated per §C5, as ftse-yasaar's non-exhaustive list and DFM-Q2 are. Each named item maps to the closest activity id: (a) act_banking_interest (the Dhivehi's wider "financial services that contain riba" taken, by caution), (b) act_gambling, (c) act_pork, act_alcohol and NEW, proposed act_food_non_halal. A revenue line the vocabulary marks non-compliant under no named item (weapons, tobacco, music, conventional insurance and the rest) is decided by §C5, as FRIR-Q2's interim decides such lines, never passed silently.
- cmda-maldives has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (cmda-maldives)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33% | loans, bonds, convertibles, hybrid, finance_lease; out: operating_lease, islamic_financing, sukuk_issued; open (CMDA-Q2): lease_unspecified | total_tangible_assets | exclude |
| B2 | interest-bearing assets | ≤ 33% | loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, government_securities, commercial_paper, debt_securities; out: cash_non_earning; open (CMDA-Q4): deposits_interest_bearing, money_market_funds | total_assets | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_gambling, rev_alcohol, rev_pork, rev_impermissible_activity; interest income counted | revenue_readings | exclude |

cmda-maldives has no illiquid floor test
cmda-maldives has no receivables and cash test

- B1 sources: CMDA-C12, CMDA-C20
  - interest-bearing debts ÷ total tangible assets, no averaging: period-end amounts (s.5(a)2, the formula stated)
  - `loans`, `bonds`, `convertibles` and interest-bearing `hybrid` count; `finance_lease` counts (it carries an interest component); `operating_lease` is out
  - on breach at a re-screen the company is a disqualified company (s.3, s.7(a)); no other set divides debt by tangible assets
- B2 sources: CMDA-C13, CMDA-C14
  - (interest-bearing account receivables + interest-bearing securities) ÷ total assets (s.5(a)3): the formula governs; the clause above it names receivables only
  - non-earning cash and non-interest-bearing trade receivables are out; interest-bearing lease receivables count where the filing shows them (CMDA-Q4)
- B3 sources: CMDA-C11, CMDA-C5, CMDA-C6, CMDA-C7, CMDA-C8
  - revenue from business carrying an s.4(a) element ÷ total revenue (s.5(a)1), one cumulative test; no majority test
  - the denominator is read on total revenue as the filing reports it and on total revenue plus other income (CMDA-Q6): PASS or FAIL only where both agree, BORDERLINE where they split

```
READINGS:  B1: while CMDA-Q2 is OPEN, its open lines are counted by caution (T4), as DIC's and ojk-des' are: `lease_unspecified` is an open line; `islamic_financing` and `sukuk_issued` are out where the filing names them; non-interest-bearing payables are out
           B1: while CMDA-Q1 is OPEN, Two readings, decided only where both agree. (a) The tests apply to every company that passes s.4(a) and has any interest-bearing debt, receivable, security or deposit, or any s.4(a) revenue. Dealing in interest is itself an s.4(a) element: item (a) names riba, item (d) covers any non-permissible activity, and the Dhivehi reaches the company's transactions "to any extent". (b) The tests apply only where the company earns revenue from an s.4(a) activity. The readings part only for a company that fails B1 or B2 and reports no s.4(a) revenue at all, interest income included under CMDA-Q5's interim; that verdict is BORDERLINE
           B1: while CMDA-Q3 is OPEN, Total assets less goodwill and less the other intangible assets, each the balance sheet's own line with its E-id. A combined "goodwill and intangibles" line is subtracted whole. Right-of-use and deferred-tax assets stay in, since the filing does not class them as intangible. With no intangible line, total tangible assets = total assets
           B2: while CMDA-Q4 is OPEN, its open lines are both readings: `deposits_interest_bearing` and `money_market_funds` counted by caution (a deposit is an interest-bearing claim, and a fund's income is interest), and the reading without them printed beside, decided only where both agree; a cash equivalent the filing does not describe is presumed interest-earning (T4), as DIC's are
           B2: while CMDA-Q4 is OPEN, Counted: loans_and_notes_receivable, captive_finance_loans and interest-bearing lease receivable and mixed_financing_receivables, plus government_securities, commercial_paper and debt_securities. deposits_interest_bearing and money_market_funds are counted by caution; the reading without them is printed beside, decided only where both agree. cash_non_earning and non-interest-bearing trade receivables out
           B3: while CMDA-Q5 is OPEN, Counted (caution), as DIC, FCNA and PSX–Meezan count it and as OJK-Q5's interim does. The reading without it is printed beside, and a verdict that turns on it is BORDERLINE
           B3: while CMDA-Q6 is OPEN, Computed on total revenue as the filing reports it, and on total revenue plus other income, interest included. Decided only where both agree, as FTSEIR-Q1's interim
```

## Instrument and conduct rules (cmda-maldives)
- cmda-maldives has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (cmda-maldives)
- label: purification · attribution: revenue_share
- base: the issuer's non-compliant revenue, contributed to charitable purposes under a plan the company files and the Authority accepts (s.5(b)), kept in a tainted-income account used only for social responsibility and reported yearly (s.8)
- who owes: the issuer (the company), never the holder
- gains: N/A·NOT SOURCED
- sources: CMDA-C15, CMDA-C16, CMDA-C17
- a fund held: N/A·NOT SOURCED. the regulation states no rule for a fund held. URL tried: https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (cmda-maldives)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: CMDA-C19, CMDA-C20, CMDA-C21

## Undefined terms (cmda-maldives)
```
DETERMINATION HIERARCHY   cmda-maldives@0.1.0
  T1  the Authority's own Regulation No. 2013/R-55, English text — the standard
  T2  the Dhivehi version, as printed in the Government Gazette (vol. 42 no. 109) — neither version is stated to prevail; the English is cited and quoted, the Dhivehi is not machine-verified (a fluent reader confirms it at §8.3 step 4)
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  an amending or replacing Regulation of the Authority
```
```
CMDA-Q1  B1 the reach of s.5's three tests: they apply where the company's business (English) or transactions "to any extent" (Dhivehi) include an s.4(a) element; read narrowly, a company with no s.4(a) revenue faces no ratio test at all
    status:   OPEN
    interim:  Two readings, decided only where both agree. (a) The tests apply to every company that passes s.4(a) and has any interest-bearing debt, receivable, security or deposit, or any s.4(a) revenue. Dealing in interest is itself an s.4(a) element: item (a) names riba, item (d) covers any non-permissible activity, and the Dhivehi reaches the company's transactions "to any extent". (b) The tests apply only where the company earns revenue from an s.4(a) activity. The readings part only for a company that fails B1 or B2 and reports no s.4(a) revenue at all, interest income included under CMDA-Q5's interim; that verdict is BORDERLINE
    cites:    CMDA-C9, CMDA-C10
CMDA-Q2  B1 open lines: lease_unspecified
    status:   OPEN
    interim:  counted by caution (T4), as DIC's and ojk-des' are: `lease_unspecified` is an open line; `islamic_financing` and `sukuk_issued` are out where the filing names them; non-interest-bearing payables are out
    cites:    CMDA-C12
CMDA-Q3  B1 "total tangible assets", undefined
    status:   OPEN
    interim:  Total assets less goodwill and less the other intangible assets, each the balance sheet's own line with its E-id. A combined "goodwill and intangibles" line is subtracted whole. Right-of-use and deferred-tax assets stay in, since the filing does not class them as intangible. With no intangible line, total tangible assets = total assets
    cites:    CMDA-C12
CMDA-Q4  B2 open lines: deposits_interest_bearing, money_market_funds (also B2)
    status:   OPEN
    interim:  both readings: `deposits_interest_bearing` and `money_market_funds` counted by caution (a deposit is an interest-bearing claim, and a fund's income is interest), and the reading without them printed beside, decided only where both agree; a cash equivalent the filing does not describe is presumed interest-earning (T4), as DIC's are
    cites:    CMDA-C14
CMDA-Q5  B3 does a company's own interest income count as revenue from an s.4(a) element? Item (a) names a business line, and the Dhivehi glosses the numerator "(sales)"
    status:   OPEN
    interim:  Counted (caution), as DIC, FCNA and PSX–Meezan count it and as OJK-Q5's interim does. The reading without it is printed beside, and a verdict that turns on it is BORDERLINE
    cites:    CMDA-C11, CMDA-C5
CMDA-Q6  B3 "total revenue" (English), "total income" (Dhivehi)
    status:   OPEN
    interim:  Computed on total revenue as the filing reports it, and on total revenue plus other income, interest included. Decided only where both agree, as FTSEIR-Q1's interim
    cites:    CMDA-C11
CMDA-Q7  B7 "a substantial part" of the business, undefined
    status:   OPEN
    interim:  No number of its own is needed. "Core business" is primary_purpose, with §C5's two readings (the largest revenue segment, and more than half of revenue), decided only where both agree. Every smaller share of s.4(a) revenue is tested by B3's ≤ 5% of total revenue, which s.4(b) applies to any company that has such an activity under either reading of CMDA-Q1. So any share that could be "substantial" already fails above 5%
    cites:    CMDA-C4, CMDA-C9
CMDA-Q8  B7 B7's open edges: "related products" of non-halal products, and the catch-all (d); the English says "deemed non-permissible according to the Shari'ah principles"; the Dhivehi says declared by "the relevant offices", none named
    status:   OPEN
    interim:  Treated per §C5, as ftse-yasaar's non-exhaustive list and DFM-Q2 are. Each named item maps to the closest activity id: (a) act_banking_interest (the Dhivehi's wider "financial services that contain riba" taken, by caution), (b) act_gambling, (c) act_pork, act_alcohol and NEW, proposed act_food_non_halal. A revenue line the vocabulary marks non-compliant under no named item (weapons, tobacco, music, conventional insurance and the rest) is decided by §C5, as FRIR-Q2's interim decides such lines, never passed silently
    cites:    CMDA-C8, CMDA-C7
CMDA-Q9  B6 the data basis for a company outside the Authority's process, and the dates of the twice-yearly re-screens
    status:   OPEN
    interim:  For a US filer, the first screen uses the latest 10-K (the audited annual statements, s.6(1)). Re-screens use each new 10-K and each second-quarter 10-Q: two a year, each on the latest periodic report (s.7(b)(1)). A status changes only at a re-screen (B6), and the same statements serve every numerator and denominator, with E-ids
    cites:    CMDA-C18, CMDA-C22
CMDA-Q10  B5 s.5(b)'s issuer plan: the English makes it a duty of a compliant company; the Dhivehi makes it a condition of being found compliant; no company outside the Maldives files one
    status:   OPEN
    interim:  A note, never a value, as OJK-Q6's issuer condition is. Every verdict line under the set prints that the issuer's charity plan (s.5(b)) and the Authority's own determination are not reproduced, so the verdict is the tool's reading of the criteria, never CMDA's classification. The package cover records the Dhivehi's condition beside it. B5 for a holder stays N/A·NOT SOURCED (B5 is never filled from another set, core §3.7)
    cites:    CMDA-C15
```
<!-- set:cmda-maldives@0.1.0 END -->
