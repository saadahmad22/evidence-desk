# === STANDARD === nifty-tasis@0.1.0: NIFTY Shariah indices on TASIS's norms (India)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/nifty-tasis/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:nifty-tasis@0.1.0 BEGIN -->
```
STANDARD:      NSE Indices Limited, Methodology Document for Equity Indices, November 2026, section 34 Nifty Shariah Indices, on the norms of TASIS's Shariah Supervisory Board, with TASIS's FAQ answers (2022-2024)
SOURCE:        https://www.niftyindices.com/Methodology/Method_NIFTY_Equity_Indices.pdf
PUBLISHED:     2026-11 (NSE methodology); TASIS answers 2022-09 to 2024-10
VERIFIED:      2026-12-21 (every quote from the saved copies of the publishers' pages and PDFs as served that day; sha256 of each text in citations.json, the design's hash beside it where the file changed)
SET:           nifty-tasis@0.1.0 · edition 2026-11+tasis-faq-2022-10 · terms NTASIS-Q<n> · authority publisher · framework religious
READ FROM:     NSE's methodology https://www.niftyindices.com/Methodology/Method_NIFTY_Equity_Indices.pdf (section 34) and TASIS's answers at tasis.in/faqquestion/..., read on 2026-12-21; the January 2020 stand-alone text https://www.niftyindices.com/Methodology/Method_Nifty_Shariah_Indices.pdf is superseded
```

## Exclusions by activity (nifty-tasis)
- B7 test: primary_purpose. Excluded: conventional financial services: banks, insurance companies, finance and investment companies, stock broking; TASIS adds asset management, fund-based and other fee-based financial services; pork, alcohol and tobacco, and such other items; vulgar entertainment, film included; TASIS adds media broadcasting and content, film production and exhibition, animation, recreation, tourism; hotels and restaurants providing what is not permitted (TASIS lists hotels and restaurants outright); gambling and narcotic drugs, etc.; poultry and meat products (TASIS list, unqualified, NTASIS-Q8); businesses affecting the environment (NTASIS-Q8). [NTASIS-C11, NTASIS-C12, NTASIS-C13, NTASIS-C14, NTASIS-C15, NTASIS-C16, NTASIS-C17, NTASIS-C18, NTASIS-C19, NTASIS-C20, NTASIS-C21, NTASIS-C22]
- B7 open (NTASIS-Q5): B7's "primarily into"; interim: both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree.
- B7 open (NTASIS-Q6): B7's 3% secondary-business and strategic-investment test, against B3's 2.5%: whether the 3% is a separate tolerance or the older interest limit carried over; interim: (B3's numerator + non-compliant business income + attributable non-compliant income of strategic investees) ÷ total income, at both 3% and 2.5%; decided only where both agree (T4).
- B7 open (NTASIS-Q7): "strategic investment" in subsidiaries and associates: which holdings; interim: consolidated subsidiaries and equity-method investees, each one's non-compliant income counted pro rata to the holding; other investments are not looked through.
- B7 open (NTASIS-Q8): B7's "etc." and "such other items"; "businesses affecting the environment"; the scope of "vulgar entertainment"; whether the promiscuity, violence, vulgarity clause reaches weapons and defence; interim: the named activities that have an id are counted. Unqualified "poultry & meat products", broking, asset management, media, hotels and restaurants, narcotics, the weapons and defence ids and the rest are unscreened on that axis, never passed.
- B8: software sold to non-compliant businesses passes unless the company serves them exclusively; supply to oppressive regimes and political support: not stated. [NTASIS-C23]
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (nifty-tasis)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 25% | loans, bonds, convertibles, hybrid, finance_lease; open (NTASIS-Q1): operating_lease, lease_unspecified | total_assets | exclude |
| B3 | impermissible income | ≤ 2.5% | rev_interest; open (NTASIS-Q2): debt_securities, government_securities, commercial_paper, money_market_funds; interest income counted | revenue_readings | exclude |
| B10 | receivables and cash | ≤ 90% | receivables, loans_and_notes_receivable, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables, cash_non_earning, cash_islamic_account, deposits_islamic, deposits_interest_bearing | total_assets | exclude |

nifty-tasis has no interest-bearing assets test
nifty-tasis has no illiquid floor test

- B1 sources: NTASIS-C1, NTASIS-C2, NTASIS-C3, NTASIS-C4
  - interest-based debt over total assets, annual consolidated statements; no averaging
  - issued preference shares are counted as `hybrid` (the registry has no preference_shares_issued line yet)
- B3 sources: NTASIS-C5, NTASIS-C6, NTASIS-C7, NTASIS-C8
  - interest income plus returns from interest-based investments, over total income, <= 2.5% (earlier 3%)
  - the stated numerator is interest income alone: TASIS's imputed 7.5% return on interest-based investments (FAQ of 2022-09-16) is not computed by the engine (NTASIS-Q2), so a PASS here is qualified and listed as unapplied, never a clean PASS
  - interest only: other non-compliant income is B7's secondary test (3%)
  - the rate that would be printed on every B3 line: 7.5% (NTASIS-Q2)
- B10 sources: NTASIS-C9, NTASIS-C10
  - receivables plus cash and bank balances of any term, over total assets; interest-based investments are not added; TASIS's FAQ calls it "total liquid asset" (NTASIS-Q10)

```
READINGS:  B1: while NTASIS-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree
           B1: while NTASIS-Q1 is OPEN, loans, bonds, convertibles, hybrid (issued preference shares) and finance_lease counted; operating_lease and lease_unspecified computed in and out, decided only where both agree
           B3: while NTASIS-Q2 is OPEN, its open lines are unscreened on the imputed 7.5% return: the engine has no imputed-return numerator, so a result on interest income alone is never a bare PASS
           B3: while NTASIS-Q2 is OPEN, unscreened on the imputed return: interest income + 7.5% x the holdings of NTASIS-Q3 (debt_securities, government_securities, commercial_paper, money_market_funds, at the fiscal year-end balance of the same annual statements); the engine has no imputed-return numerator, so the imputed part is unscreened and listed: a result resting on it is never a bare PASS
           B3: while NTASIS-Q3 is OPEN, debt_securities, government_securities, commercial_paper, money_market_funds, debt funds held and preference shares held, at the fiscal year-end balance; deposits and cash are left out, their interest being in interest income
           B3: while NTASIS-Q4 is OPEN, revenue plus other income, interest included, and revenue alone, decided only where both agree
```

## Instrument and conduct rules (nifty-tasis)
- a fresh-issue IPO allotment is not sold on listing day: TASIS advises holding it through a full financial year, and calls subscribing only for listing gains speculation, which Shariah prohibits. [NTASIS-C32, NTASIS-C33]
- a fund's derivatives: allowed only in exceptional cases, for rebalancing where the stocks themselves are not available (a fund's rule, recorded; an investor's bar stands). [NTASIS-C34]
- open (NTASIS-Q12): B9's share lending and share class, which no text read rules on; interim: not lent; common shares only (caution, T4), as dic-screen's interims are.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (nifty-tasis)
- label: purification · attribution: revenue_share
- base: (total impure income ÷ shares outstanding) × shares held × days held ÷ days in the accounting period; total impure income = interest income + k% of interest-based investments (k = NTASIS-Q2's rate); owed whether or not a dividend is paid; capital gains out (NTASIS-Q9)
- who owes: the holder, pro rata over the days held
- gains: out of the base; on a non-compliant IPO holding all capital gains, dividends and other proceeds are purified at once (B6)
- sources: NTASIS-C27, NTASIS-C28, NTASIS-C29, NTASIS-C30, NTASIS-C39
- a fund held: the fund's own published per-unit-per-day purification ratio; else the same formula through look-through (the template's mechanism, not a TASIS rule) [NTASIS-C30]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (nifty-tasis)
- buffer: none stated
- a fail at purchase: an IPO may be bought on a projected post-IPO basis (NTASIS-Q11); otherwise N/A·NOT SOURCED. []
- a drift sale: if an IPO company then fails the debt promise of its offer document, the holder should consider selling immediately and purify all capital gains, dividends and other proceeds (TASIS 2024-10-09); otherwise N/A·NOT SOURCED. [NTASIS-C31]
- sources: NTASIS-C26, NTASIS-C31

## Undefined terms (nifty-tasis)
```
DETERMINATION HIERARCHY   nifty-tasis@0.1.0
  T1  NSE Indices, Methodology Document for Equity Indices, November 2026, section 34 'Nifty Shariah Indices', on 'TASIS norms' — the standard
  T2  TASIS's own FAQ answers (2022-2024) on its Shariah Board's norms — state the same norms and their reasons; where wording differs it is recorded beside NSE's, never preferred
  T2  NSE's January 2020 stand-alone text (superseded; the earlier 3%) — superseded by the November 2026 text; not preferred
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later NSE methodology or a TASIS answer that changes a norm
```
```
NTASIS-Q1  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree
    cites:    NTASIS-C4
NTASIS-Q2  B3 open lines: debt_securities, government_securities, commercial_paper, money_market_funds (also B3)
    status:   OPEN
    interim:  unscreened on the imputed 7.5% return: the engine has no imputed-return numerator, so a result on interest income alone is never a bare PASS
    cites:    NTASIS-C7, NTASIS-C8
NTASIS-Q3  B3 B3's "interest-based investments": which holdings, and at what date. The FAQ names money-market instruments and units of liquid or income oriented mutual funds
    status:   OPEN
    interim:  debt_securities, government_securities, commercial_paper, money_market_funds, debt funds held and preference shares held, at the fiscal year-end balance; deposits and cash are left out, their interest being in interest income
    cites:    NTASIS-C8
NTASIS-Q4  B3 "total income" (B3's denominator and B7's 3% test); in Indian accounts a statement line (revenue from operations plus other income)
    status:   OPEN
    interim:  revenue plus other income, interest included, and revenue alone, decided only where both agree
    cites:    NTASIS-C5
NTASIS-Q5  B7 B7's "primarily into"
    status:   OPEN
    interim:  both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree
    cites:    NTASIS-C11
NTASIS-Q6  B7 B7's 3% secondary-business and strategic-investment test, against B3's 2.5%: whether the 3% is a separate tolerance or the older interest limit carried over
    status:   OPEN
    interim:  (B3's numerator + non-compliant business income + attributable non-compliant income of strategic investees) ÷ total income, at both 3% and 2.5%; decided only where both agree (T4)
    cites:    NTASIS-C21, NTASIS-C22
NTASIS-Q7  B7 "strategic investment" in subsidiaries and associates: which holdings
    status:   OPEN
    interim:  consolidated subsidiaries and equity-method investees, each one's non-compliant income counted pro rata to the holding; other investments are not looked through
    cites:    NTASIS-C22
NTASIS-Q8  B7 B7's "etc." and "such other items"; "businesses affecting the environment"; the scope of "vulgar entertainment"; whether the promiscuity, violence, vulgarity clause reaches weapons and defence
    status:   OPEN
    interim:  the named activities that have an id are counted. Unqualified "poultry & meat products", broking, asset management, media, hotels and restaurants, narcotics, the weapons and defence ids and the rest are unscreened on that axis, never passed
    cites:    NTASIS-C17, NTASIS-C19
NTASIS-Q9  B5 B5's base: NSE says "interest income"; TASIS says impure income, including k% of interest-based investments
    status:   OPEN
    interim:  interest income + NTASIS-Q2's rate x NTASIS-Q3's holdings, plus any non-compliant business income the filing shows; per share, by days held; the line is labelled interim
    cites:    NTASIS-C39, NTASIS-C27
NTASIS-Q10  B10 B10's "receivables" (which ones), and the FAQ's word "liquid assets"
    status:   OPEN
    interim:  trade and other receivables, current and non-current, notes and lease receivables included, plus cash and bank balances of any term; interest-based investments are not added
    cites:    NTASIS-C9, NTASIS-C10
NTASIS-Q11  B6 an IPO screened "on a projected post-IPO basis"
    status:   OPEN
    interim:  the offering document's pro forma post-offering balance sheet where one is given; otherwise unscreened until the first audited annual report
    cites:    NTASIS-C31
NTASIS-Q12  B9 B9's share lending and share class, which no text read rules on
    status:   OPEN
    interim:  not lent; common shares only (caution, T4), as dic-screen's interims are
    cites:    NTASIS-C32
NTASIS-Q13  B6 a status from an audited annual report is valid for at most 3 years from the date of the report, or until the next report, whichever is earlier
    status:   OPEN
    interim:  not applied by the engine, which does not read the report's date: the reader treats a status as lapsed once the report is 3 years old or a later report is out
    cites:    NTASIS-C26
```
<!-- set:nifty-tasis@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (nifty-tasis)

Read from NSE Indices' Methodology Document (November 2026, section 34) and TASIS's FAQ answers, saved 2026-12-21. A component with no
registry line is an open term, never a silent drop. NSE's index rules (parent-index membership, NIFTY Shariah 25's 24 months of compliance,
dividend norms, weight caps) are index construction and are not carried. The January 2020 stand-alone text is superseded (it carries
the earlier 3%).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | interest based-debt <= 25% of total assets | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open `operating_lease`, `lease_unspecified` (NTASIS-Q1) |
| B3 | interest income plus an imputed 7.5% on interest-based investments <= 2.5% of total income | numerator held open (NTASIS-Q2, Q3), denominator `revenue_readings` (NTASIS-Q4) |
| B5 | pro rata impure income per share by days held | formula in `base` (NTASIS-Q9) |
| B7 | five NSE classes, and TASIS's wider list | eight entries on both readings (largest segment, and more than half of revenue) (NTASIS-Q5); the 3% secondary-business test and the activities without an id are listed unscreened (NTASIS-Q6 to Q8) |
| B10 | receivables plus cash and bank balances <= 90% | `receivables` and the cash lines (NTASIS-Q10) |

- **B3 is held open.** The imputed 7.5% return on interest-based investments is a number the engine cannot compute yet (no
  imputed-return numerator in the registry). The interim reads `unscreened`, so B3 never reads a bare PASS, and never as interest income alone.
- **TASIS trading answers.** Rules on intraday trading, derivatives, margin and short selling were in the design's reading but not in
  the saved sources, so they stay `N/A·NOT SOURCED` in B9.
- **Closest set.** None: no held set uses a 25% debt ceiling on total assets, an imputed investment return, or a 90% receivables ceiling.
