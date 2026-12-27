# === STANDARD === islamicly@0.1.0: Islamicly

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/islamicly/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:islamicly@0.1.0 BEGIN -->
```
STANDARD:      Islamicly, Shariah Control Committee, Annexure to Master Certificate I-EF12M190 (2026-07-28), with its main screening page, its board update and its 90-day ruling
SOURCE:        https://pic.islamicly.com/certificate/islamicly/Islamicly_Shariah_Stock_Screening_Certification_English.pdf
PUBLISHED:     2026-07-28 (the Annexure); the board update 2026-09-09; the 90-day ruling 2021-02-26
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's page as served that day; sha256 of each text in citations.json; the Annexure scan holds no text layer)
SET:           islamicly@0.1.0 · edition 2026-07-28-annexure · terms ISL-Q<n> · authority publisher · framework religious
READ FROM:     the Annexure https://pic.islamicly.com/certificate/islamicly/Islamicly_Shariah_Stock_Screening_Certification_English.pdf, the main page https://www.islamicly.com/home/screeningProcess, the update https://blog.islamicly.com/guide-to-halal-investing/important-update-enhancement-to-the-shariah-screening-criteria/ and the ruling https://blog.islamicly.com/guide-to-halal-investing/stock-changes-shariah-compliance/, read on 2026-12-21
```

## Exclusions by activity (islamicly)
- B7 test: revenue_share. Excluded: alcohol (pubs, bars and restaurants included); conventional financial services (Islamic banks, financial institutions and insurers excepted: ISL-Q7); gambling; pork (swine feed included); music, pornography and adult entertainment (news, newspapers, sports, children's and educational channels excepted); tobacco and e-cigarettes or vaping, alternatives included; recreational cannabis (medical supervision excepted); advertising of the named, and 'all other non-Islamic activities' (ISL-Q6); trading gold and silver as cash on a deferred basis. [ISL-C16, ISL-C14, ISL-C15]
- B7 open (ISL-Q6): the retail pages' rules that the Annexure does not state: the weapons entry (arms manufacturing and defense systems), the alcohol sub-rules (sales to the alcohol industry; a landlord apportioned by tenants' floor area), the media rule, the gold and silver one-third hedging rule; and the Annexure's own 'all other non-Islamic activities' and advertising that contravenes Islam; interim: B7 computed on the nine entries; a company that passes them but would fail on a retail rule, where its filing shows the line, is BORDERLINE with the rule printed, never a FAIL alone; activities in 'all other non-Islamic activities' are unscreened on that axis (as SPSH-Q6).
- B7 open (ISL-Q7): B7's Islamic-institution factors: a mechanism having Shariah scholars, and the board's statement of fully Islamic operation; interim: excepted from the financial-services entry only where the company's own annual report carries a Shariah supervisory board's report and a board statement of fully Islamic operation (as FTSEIR-Q2); B1-B3 run on it as on any company.
- B7 open (ISL-Q8): the fully Shariah-compliant exemption from the accounting screens, on the retail criteria page, not in the Annexure; interim: not taken: B1-B2 run on every company, and one that would pass only through the exemption is BORDERLINE (as SPSH-Q4).
- islamicly has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (islamicly)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (ISL-Q4): operating_lease, lease_unspecified | market_cap: avg_36m_month_end | exclude |
| B2 | interest-bearing assets | < 30% | cash_non_earning, deposits_interest_bearing, deposits_islamic, cash_islamic_account, government_securities, commercial_paper, money_market_funds; out: sukuk_held; open (ISL-Q5): equity_securities, debt_securities | market_cap: avg_36m_month_end | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_impermissible_activity; interest income counted | revenue_readings | exclude |

islamicly has no illiquid floor test
islamicly has no receivables and cash test

- B1 sources: ISL-C1, ISL-C2, ISL-C3, ISL-C4, ISL-C7, ISL-C8, ISL-C11
  - debt over the 36-month average market value of equity, below 30% since the board meeting of 2026-07-28 (33% before); no spot test
  - lines in: long-term, short-term and current-portion interest-bearing debt as the management discloses it, and overdrafts and bridge loans; lines out: non-interest-bearing operating liabilities, Islamic debt, non-interest-bearing debt, a sovereign body's non-interest loans
- B2 sources: ISL-C5, ISL-C6, ISL-C9, ISL-C11
  - (cash and deposits + interest-bearing securities) over the 36-month average market value of equity, below 30%; reinstated on 2026-07-28 (removed in June 2024)
  - the main page's nine lines: cash in hand, cash in current accounts, cash deposits, term deposits, short-term interest-based securities, marketable securities, short-term investments held for sale or trading, government bonds held as short-term investments, mutual and other equity funds held for sale or trading
- B3 sources: ISL-C14, ISL-C15, ISL-C17
  - operating-business non-permissible income including all interest income, over total income, below 5%; cumulative, one test with B7; no majority test
  - 'Total Income' is read two ways (ISL-Q1): (a) total revenue and (b) total revenue plus other income, decided only where both agree

```
READINGS:  B1: while ISL-Q4 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1); finance_lease, convertibles and hybrid counted; islamic_financing and sukuk_issued out
           B1: while ISL-Q3 is OPEN, daily closes over the 36 months ending at the last close before the screen date, times shares outstanding from the latest filing's cover, each with its E-id; the multi-class and short-history rules apply as written
           B1: while ISL-Q4 is OPEN, operating_lease and lease_unspecified computed in and out, decided only where both agree (as SPSH-Q1); finance_lease, convertibles and hybrid counted; islamic_financing, sukuk_issued and non-interest-bearing debt out, as the main page says
           B2: while ISL-Q5 is OPEN, its open lines are both readings: all cash and every deposit counted, Islamic ones included; sukuk held out; equity_securities (marketable securities) and debt_securities (long-term interest-bearing securities) each computed in and out, decided only where both agree
           B2: while ISL-Q5 is OPEN, all cash and every deposit counted, Islamic ones included; sukuk held out (not interest-bearing); marketable securities and long-term debt securities each on two readings (in; out), decided only where both agree
           B3: while ISL-Q1 is OPEN, B3 on two readings, (a) total revenue and (b) total revenue plus all interest income plus other income, decided only where both agree; B5 computed on both, the larger owed (as SPSH-Q3)
           B3: while ISL-Q2 is OPEN, not taken: B3's main test runs on every company, and one that would pass only through the IPO tolerance is BORDERLINE (as SPSH-Q4's exemption)
```

## Instrument and conduct rules (islamicly)
- islamicly has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (islamicly)
- label: purification · attribution: revenue_share
- base: dividends x (operating non-permissible income + all interest income + non-permissible investment income + non-permissible non-operating income) / Total Income; owed on dividends received; trading gains are out
- who owes: the holder who receives the dividend
- gains: trading gains out of the base
- sources: ISL-C17, ISL-C18, ISL-C19, ISL-C20
- a fund held: N/A·NOT SOURCED. the main page states no rule for a fund held. URL tried: https://www.islamicly.com/home/screeningProcess
- B5 is this set's own: it is never filled from another set.

## Drift and grace (islamicly)
- buffer: none: no band; a breach fails at the next screen
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: exit within 90 days of turning non-compliant; gains after day 90 purified until the sale. []
- sources: ISL-C21, ISL-C22

## Undefined terms (islamicly)
```
DETERMINATION HIERARCHY   islamicly@0.1.0
  T1  Islamicly Shariah Control Committee, Annexure to Master Certificate I-EF12M190 (London, 2026-07-28), read through the publisher's own text pages: the board update of the 2026-07-28 meeting and the main screening page — the standard; the Annexure governs and the retail pages lag or add to it; the Annexure is an image-only PDF, so no quote of it is cited (sha256 in standard_notes.md)
  T2  the board's ruling on a holding that turns non-compliant (2021-02-26) — B6 and the gains purified after day 90
  T3  N/A·NOT SOURCED — no tradition is named
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later Annexure, a definition of Total Income, or the board's statement on the retail-only rules
```
```
ISL-Q1  B3 'Total Income', the denominator of B3 and B5: the Annexure does not define it; the retail pages divide by total revenue, and one retail page by total operating income (also B5)
    status:   OPEN
    interim:  B3 on two readings, (a) total revenue and (b) total revenue plus all interest income plus other income, decided only where both agree; B5 computed on both, the larger owed (as SPSH-Q3)
    cites:    ISL-C17, ISL-C18
ISL-Q2  B3 'IPO company' (B3's tolerance for non-operating interest), with no period after listing stated
    status:   OPEN
    interim:  not taken: B3's main test runs on every company, and one that would pass only through the IPO tolerance is BORDERLINE (as SPSH-Q4's exemption)
    cites:    ISL-C13
ISL-Q3  B1 the 36-month window's end date, and as of when the total number of shares outstanding is taken
    status:   OPEN
    interim:  daily closes over the 36 months ending at the last close before the screen date, times shares outstanding from the latest filing's cover, each with its E-id; the multi-class and short-history rules apply as written
    cites:    ISL-C11, ISL-C12, ISL-C13
ISL-Q4  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1); finance_lease, convertibles and hybrid counted; islamic_financing and sukuk_issued out
    cites:    ISL-C3
ISL-Q5  B2 open lines: equity_securities, debt_securities (also B2)
    status:   OPEN
    interim:  both readings: all cash and every deposit counted, Islamic ones included; sukuk held out; equity_securities (marketable securities) and debt_securities (long-term interest-bearing securities) each computed in and out, decided only where both agree
    cites:    ISL-C9
ISL-Q6  B7 the retail pages' rules that the Annexure does not state: the weapons entry (arms manufacturing and defense systems), the alcohol sub-rules (sales to the alcohol industry; a landlord apportioned by tenants' floor area), the media rule, the gold and silver one-third hedging rule; and the Annexure's own 'all other non-Islamic activities' and advertising that contravenes Islam
    status:   OPEN
    interim:  B7 computed on the nine entries; a company that passes them but would fail on a retail rule, where its filing shows the line, is BORDERLINE with the rule printed, never a FAIL alone; activities in 'all other non-Islamic activities' are unscreened on that axis (as SPSH-Q6)
    cites:    ISL-C24, ISL-C16
ISL-Q7  B7 B7's Islamic-institution factors: a mechanism having Shariah scholars, and the board's statement of fully Islamic operation
    status:   OPEN
    interim:  excepted from the financial-services entry only where the company's own annual report carries a Shariah supervisory board's report and a board statement of fully Islamic operation (as FTSEIR-Q2); B1-B3 run on it as on any company
    cites:    ISL-C16
ISL-Q8  B7 the fully Shariah-compliant exemption from the accounting screens, on the retail criteria page, not in the Annexure
    status:   OPEN
    interim:  not taken: B1-B2 run on every company, and one that would pass only through the exemption is BORDERLINE (as SPSH-Q4)
    cites:    ISL-C23
ISL-Q9  B6 the date a holding 'turns non-compliant' (the platform's status date, which a fork cannot read) and how the 90 days are counted
    status:   OPEN
    interim:  day 0 is the first screen date on which this tool's own computation fails a holding that passed at purchase, and 90 calendar days run from it (the ruling's example runs 1 April to 1 July); after day 90, gains on the holding are purified until the sale, each with its E-id
    cites:    ISL-C21, ISL-C22
```
<!-- set:islamicly@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (islamicly)

Read from the main screening page, the 2026-07-28 board update, the 90-day ruling, the retail criteria page and the certificate page, saved
2026-12-21. **The Annexure is an image-only scan** (`isl-annex`, sha256 9166596c...2a4, byte-identical to the design's): pdftotext returns no text,
so the quote gate cannot check a quote of it and none is cited. Each Annexure value this package uses is quoted from a text page that
states it (the update page for B1 and B2, the main page for the lines, the averaging, B3, B5 and B7, the ruling for B6). Where a retail
page differs from the Annexure, the Annexure governs; the main page still carries the pre-June-2024 33% cash box and 49% receivables line beside
the current 30% lines, which the update page states have replaced them. Changed since the design: the ruling, update, certificate, criteria
and 2022 pages (their quotes were re-read before use; the design's sha256 sits beside each in citations.json).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | debt over the 36-month average market value of equity, below 30% | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (ISL-Q4); window (ISL-Q3) |
| B2 | cash and deposits plus interest-bearing securities over the same, below 30% | cash, deposits (Islamic included), government securities, commercial paper, funds; open equity and long-term securities (ISL-Q5) |
| B3 | non-permissible income including all interest, below 5% of Total Income | `rev_interest`, `rev_impermissible_activity` (ISL-Q1, Q2) |
| B5 | dividends x the purification ratio | `base` (ISL-Q1) |
| B6 | 90 days to exit; gains after day 90 purified | `sale_timing` (ISL-Q9) |
| B7 | nine entries; below 5% | `sectors` (ISL-Q6, Q7, Q8). All listed activities are added up against the limit with all interest (`act_all_listed`; the weapons lines, which only the retail page names, are read both ways: ISL-C24); an unread line holds the result, and what has no revenue line is listed unscreened |

- **A configuration of the S&P Shariah text.** It differs by: no band, a holder's 90-day exit, an IPO tolerance (not taken), an undefined Total
  Income, and a purification that excludes trading gains. The Annexure's Islamic-institution exception has two factors where S&P's has four.
- **Engine reading of the window.** The engine's `avg_36m_month_end` window stands for the 36-month average; the page's daily-close average is
  ISL-Q3's interim.
- **Annexure-only entries** (e-cigarettes and vaping, recreational cannabis) are named in B7's sectors from the design; the text pages do not
  state them and no quote supports them, so they are unscreened on that axis (ISL-Q6).
- **Spot test.** None: B1 and B2 read the average alone.
