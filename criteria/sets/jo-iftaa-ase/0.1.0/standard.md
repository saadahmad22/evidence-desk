# === STANDARD === jo-iftaa-ase@0.1.0: Jordan's Board of Iftaa', Resolution 271

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/jo-iftaa-ase/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:jo-iftaa-ase@0.1.0 BEGIN -->
```
STANDARD:      Jordan's Board of Iftaa', Research and Islamic Studies (General Iftaa' Department), Resolution No. (271) (2/2019): ruling on holding shares in mixed companies, adopting the Sharia and accounting standards the Amman Stock Exchange's Sharia Advisory Committee drafted
SOURCE:        https://www.aliftaa.jo/decision/608/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-271-%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D9%84%D8%B7%D8%A9
PUBLISHED:     2019-01-31 (edition 2019-01)
VERIFIED:      2026-12-26 (every quote from the pages and print PDFs as served that day; sha256 of each text in citations.json)
SET:           jo-iftaa-ase@0.1.0 · edition 2019-01 · terms JOIF-Q<n> · authority publisher · framework religious
READ FROM:     the Arabic resolution https://www.aliftaa.jo/decision/608/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-271-%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D9%84%D8%B7%D8%A9, with the department's English https://www.aliftaa.jo/decision-en/633/Resolution-No271-Ruling-on-Holding-Shares-in-Companies-whose-Business-is-a-Mixture-of-Lawful-and-Unlawful-Transactions and the exchange's announcement of 2019-03-05 https://exchange.jo/en/print/pdf/node/10905, read on 2026-12-26
```

## Exclusions by activity (jo-iftaa-ase)
- B7 test: primary_purpose. Excluded: a company whose core commercial activity involves definitive prohibitions: riba (Third), and alcohol, pork, gambling and adult entertainment, which this package counts (JOIF-Q8); no other activity is listed: unscreened on that axis. [JOIF-C3, JOIF-C4, JOIF-C5]
- B7 open (JOIF-Q8): which activities are 'definitive prohibitions': none listed; interim: act_banking_interest (riba, named in Third), act_alcohol, act_pork, act_gambling and act_adult_entertainment counted, here and in B3; a company in another activity is unscreened on that axis.
- B7 open (JOIF-Q9): 'the core of its commercial activity', undefined; and the registered-articles limb; interim: both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; the articles limb is a note, not tested from filings.
- jo-iftaa-ase has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (jo-iftaa-ase)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 25% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (JOIF-Q1): operating_lease, lease_unspecified; one test with B2, the sum and each, decided where both agree | book_equity_readings | exclude |
| B2 | interest-bearing assets | ≤ 25% | deposits_interest_bearing; out: cash_non_earning, deposits_islamic, cash_islamic_account; open (JOIF-Q2): government_securities, commercial_paper, debt_securities, money_market_funds; one test with B1, the sum and each, decided where both agree; silent filing: a balance the filing does not call non-earning or Islamic is counted as a deposit at interest (JOIF-Q2, caution) | book_equity_readings | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_pork, rev_gambling, rev_adult_entertainment; expenditures: exp_interest; revenues and expenditures, the sum and each, decided where both agree; interest income counted | revenue_readings | exclude |

jo-iftaa-ase has no illiquid floor test
jo-iftaa-ase has no receivables and cash test

- B1 sources: JOIF-C6, JOIF-C11, JOIF-C13
  - one test with B2: the borrowed and the deposited amounts, over the book value of the company's shares (the Arabic says book value; the department's English does not)
- B2 sources: JOIF-C6, JOIF-C11, JOIF-C13
  - inside B1's one test on the sum reading, and its own test on the each-part reading, so it is never filled by another set
- B3 sources: JOIF-C5, JOIF-C7, JOIF-C12
  - expenditures: interest only; no other expenditure is computed
  - an expense the run does not hold is unread, never zero

```
READINGS:  B1: while JOIF-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree
           B1: while JOIF-Q3 is OPEN, both readings, decided only where both agree, at the balance-sheet date of the statements JOIF-Q7 picks; with book equity at or below zero the test fails where the joint numerator is above zero and passes where it is zero
           B1: while JOIF-Q11 is OPEN, both readings, decided only where both agree: the sum passing passes both; either part failing fails both; each part passing while the sum fails is BORDERLINE
           B1: while JOIF-Q7 is OPEN, the latest annual audited statements (for a US filer, the 10-K), as the exchange's first classification used the annual statements; no averaging; a new verdict at each annual filing
           B2: while JOIF-Q2 is OPEN, its open lines are both readings: government_securities, commercial_paper, debt_securities and money_market_funds computed in and out, decided only where both agree
           B2: while JOIF-Q3 is OPEN, both readings, decided only where both agree, at the balance-sheet date of the statements JOIF-Q7 picks; with book equity at or below zero the test fails where the joint numerator is above zero and passes where it is zero
           B2: while JOIF-Q11 is OPEN, both readings, decided only where both agree: the sum passing passes both; either part failing fails both; each part passing while the sum fails is BORDERLINE
           B2: while JOIF-Q7 is OPEN, the latest annual audited statements (for a US filer, the 10-K), as the exchange's first classification used the annual statements; no averaging; a new verdict at each annual filing
           B3: while JOIF-Q4 is OPEN, both readings, decided only where both agree: the sum passing passes both; either part failing fails both; each part passing while the sum fails is BORDERLINE
           B3: while JOIF-Q5 is OPEN, counted: rev_interest and the revenue lines of the activities JOIF-Q8 counts; expenditure: exp_interest, interest expense on JOIF-Q1's borrowing, riba being the prohibited contract the text names
           B3: while JOIF-Q6 is OPEN, both readings (total revenue, and total revenue plus other income), decided only where both agree
           B3: while JOIF-Q7 is OPEN, the latest annual audited statements (for a US filer, the 10-K), as the exchange's first classification used the annual statements; no averaging; a new verdict at each annual filing
```

## Instrument and conduct rules (jo-iftaa-ase)
- jo-iftaa-ase has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (jo-iftaa-ase)
- label: purification · attribution: revenue_share
- base: dividends received × the company's prohibited revenue share (B3's revenue lines over total revenues), and the same on dividends plus realised gains; the larger owed (JOIF-Q10)
- who owes: the holder who received the profit
- gains: not stated: computed both ways (JOIF-Q10)
- sources: JOIF-C8
- a fund held: N/A·NOT SOURCED. the resolution states no rule for a fund held. URL tried: https://www.aliftaa.jo/decision/608/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-271-%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D9%84%D8%B7%D8%A9
- B5 is this set's own: it is never filled from another set.

## Drift and grace (jo-iftaa-ase)
- B6 drift and grace: N/A·NOT SOURCED. no buffer, grace period or drift sale is stated; at purchase and on a drift sale: N/A. URL tried: https://www.aliftaa.jo/decision/608/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-271-%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D9%84%D8%B7%D8%A9

## Undefined terms (jo-iftaa-ase)
```
DETERMINATION HIERARCHY   jo-iftaa-ase@0.1.0
  T1  Jordan's Board of Iftaa', Resolution No. 271 (2/2019) — the standard
  T2  the Amman Stock Exchange's announcement of 2019-03-05 — says the exchange will classify its listed companies by these standards on their 2018 statements; no current list was found
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later resolution of the Board on holding shares
```
```
JOIF-Q1  B1 open lines: operating_lease, lease_unspecified
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree
    cites:    JOIF-C6
JOIF-Q2  B2 open lines: government_securities, commercial_paper, debt_securities, money_market_funds
    status:   OPEN
    interim:  both readings: government_securities, commercial_paper, debt_securities and money_market_funds computed in and out, decided only where both agree
    cites:    JOIF-C6
JOIF-Q3  B1 the denominator, 'the book value of the company's total shares': equity attributable to the parent's owners, or total equity with non-controlling interests; and book equity at or below zero (also B2)
    status:   OPEN
    interim:  both readings, decided only where both agree, at the balance-sheet date of the statements JOIF-Q7 picks; with book equity at or below zero the test fails where the joint numerator is above zero and passes where it is zero
    cites:    JOIF-C6
JOIF-Q4  B3 'revenues or expenditures': each at most 5% of total revenues, or their sum
    status:   OPEN
    interim:  both readings, decided only where both agree: the sum passing passes both; either part failing fails both; each part passing while the sum fails is BORDERLINE
    cites:    JOIF-C7
JOIF-Q5  B3 which revenues and expenditures arise from an incidental prohibited element
    status:   OPEN
    interim:  counted: rev_interest and the revenue lines of the activities JOIF-Q8 counts; expenditure: exp_interest, interest expense on JOIF-Q1's borrowing, riba being the prohibited contract the text names
    cites:    JOIF-C4, JOIF-C7
JOIF-Q6  B3 'the company's total revenues': revenue alone, or revenue plus other income
    status:   OPEN
    interim:  both readings (total revenue, and total revenue plus other income), decided only where both agree
    cites:    JOIF-C7
JOIF-Q7  B1 the data basis: which statements, audited or not, as of when; and when a status changes (also B2, B3)
    status:   OPEN
    interim:  the latest annual audited statements (for a US filer, the 10-K), as the exchange's first classification used the annual statements; no averaging; a new verdict at each annual filing
    cites:    JOIF-C2, JOIF-C14
JOIF-Q8  B7 which activities are 'definitive prohibitions': none listed
    status:   OPEN
    interim:  act_banking_interest (riba, named in Third), act_alcohol, act_pork, act_gambling and act_adult_entertainment counted, here and in B3; a company in another activity is unscreened on that axis
    cites:    JOIF-C3, JOIF-C4
JOIF-Q9  B7 'the core of its commercial activity', undefined; and the registered-articles limb
    status:   OPEN
    interim:  both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; the articles limb is a note, not tested from filings
    cites:    JOIF-C3, JOIF-C5
JOIF-Q10  B5 'the profit obtained' (dividends only, or realised gains too) and 'the prohibited share' (no formula)
    status:   OPEN
    interim:  dividends received × the company's B3 revenue share (the larger where JOIF-Q6's readings differ), and the same plus realised gains × that share, both computed and the larger owed
    cites:    JOIF-C8
JOIF-Q11  B1 'amounts borrowed or deposited at interest': the sum of both at most 25% (the word 'total' and the exchange's English), or each at most 25% (the word 'or' and the department's English) (also B2)
    status:   OPEN
    interim:  both readings, decided only where both agree: the sum passing passes both; either part failing fails both; each part passing while the sum fails is BORDERLINE
    cites:    JOIF-C6, JOIF-C11, JOIF-C13
```
<!-- set:jo-iftaa-ase@0.1.0 END -->

## Notes: what this set is (jo-iftaa-ase)

A national fatwa board's standard (Jordan). The Board adopted on 2019-01-31 the standards the Amman Stock Exchange's Sharia Advisory Committee drafted.
A verdict under it is this tool's reading of the resolution, never the exchange's classification and never a fatwa.

| Block | Component the text names | Goes to |
|---|---|---|
| B1, B2 | borrowed or deposited at interest, at most 25% of the book value of the company's shares | one test (`joint_with`): the sum, and each part (JOIF-Q11) |
| B3 | revenues or expenditures from an incidental prohibited element, at most 5% of total revenues | revenue lines, and `exp_interest` (interest only, JOIF-Q5) |
| B5 | dispose of the prohibited share of the profit, to general good causes, with no benefit to the holder | `base` (JOIF-Q10) |
| B7 | no dealing where definitive prohibitions are the core of the business; riba named | five entries on both readings: largest segment, and more than half of revenue (JOIF-Q8, JOIF-Q9); below that, B3 counts the revenue |

- **How it differs.** A debt test over book equity; borrowing and deposits in one test; an income test whose second part is expenditures. So a company
  can pass another set and fail this one, or the reverse.
- **Reservations.** Two of the signatories recorded one: on the mixed companies, and on the fourth point of the resolution.
- **What was not reread.** Only the first page of the Board's list of resolutions was read on 2026-12-26.
- **Not computed.** Expenditures other than interest expense; the registered-articles limb; activities the resolution does not list. A company's file
  must give `book_equity`, `book_equity_total` and the line `exp_interest` (zero where the statements show none): an unread one is never a pass. B7 needs `main_activity` (an activity id, or `other` once
  the business has been read) and the revenue lines: where neither settles it, the test is held.
