# === STANDARD === msci-islamic-m@0.1.0: MSCI Islamic M-Series

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/msci-islamic-m/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:msci-islamic-m@0.1.0 BEGIN -->
```
STANDARD:      MSCI Islamic Index Series Methodology, December 2025: the business activity screen and the financial ratio screen of the Islamic M-Series
SOURCE:        https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf
PUBLISHED:     2025-12 (December 2025 edition)
VERIFIED:      2026-12-30 (every quote from the saved copy of the publisher's PDF; sha256 in citations.json). The publisher's methodology index page answered with a browser challenge that day and a web search showed no newer edition: currency is not confirmed for 2026-12-30; the design's read of 2026-11-15 found this edition served as the latest
SET:           msci-islamic-m@0.1.0 · edition 2025-12 · terms MSCI-Q<n> · authority publisher · framework religious
READ FROM:     https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf, read on 2026-12-30
```

## Exclusions by activity (msci-islamic-m)
- B7 test: primary_purpose. Excluded: alcohol; tobacco and non-medical cannabis; pork; conventional financial services; defence and weapons; gambling; music; hotels; cinema and broadcasting; adult entertainment. [MSCI-C10, MSCI-C25, MSCI-C22, MSCI-C26]
- B7 applied by the engine (from a reading of the annual report): alcohol, tobacco, recreational cannabis, pork, interest-based banking, conventional insurance, conventional weapons, controversial weapons, nuclear weapons, defence, gambling, music, cinema and film, adult entertainment.
- B7 named here, with no activity id, so unscreened: hotels; conventional financial services other than banking and insurance.
- B7 open (MSCI-Q4): "directly active in" beside "more than 5%": whether any line of business of the kind excludes, or only a main one; interim: both readings (§C5): a line of business of that kind, and the main business (the largest segment; more than half of revenue); decided only where all agree.
- B7 open (MSCI-Q7): the exemption of an Islamic Financial Institution from both screens; interim: the exemption is not taken: every screen runs on every company, stricter than the text for such an institution.
- msci-islamic-m has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (msci-islamic-m)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33.33% | loans, bonds, convertibles, hybrid, finance_lease, related_party_debt_interest_bearing, supply_chain_finance_conventional; open (MSCI-Q1): operating_lease, lease_unspecified, islamic_financing, sukuk_issued | market_cap: avg_36m_month_end | exclude |
| B2 | interest-bearing assets | ≤ 33.33% | cash_non_earning, deposits_interest_bearing, government_securities, commercial_paper, debt_securities, money_market_funds; out: equity_securities, equity_method; open (MSCI-Q2): deposits_islamic, cash_islamic_account, sukuk_held | market_cap: avg_36m_month_end | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_tobacco_retail, rev_cannabis_recreational, rev_pork, rev_insurance_conventional, rev_lending_high_cost, rev_weapons, rev_weapons_controversial, rev_weapons_nuclear, rev_defence_non_weapon, rev_gambling, rev_music, rev_cinema_film, rev_adult_entertainment; open (MSCI-Q8): rev_firearms_civilian; interest income counted | total_income | exclude |
| B10 | receivables and cash | ≤ 49% | receivables, cash_non_earning, deposits_interest_bearing, deposits_islamic, cash_islamic_account, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables; open (MSCI-Q5): money_market_funds, commercial_paper, government_securities | market_cap: avg_36m_month_end | exclude |

msci-islamic-m has no illiquid floor test

- B1 sources: MSCI-C4, MSCI-C1, MSCI-C2, MSCI-C3, MSCI-C8, MSCI-C9
  - "Total Debt" is a general word: every debt line of the registry is counted
  - a PASS at entry needs 30.00%, a held name 33.33%
- B2 sources: MSCI-C4, MSCI-C1, MSCI-C2, MSCI-C3, MSCI-C8, MSCI-C9
  - "cash and interest-bearing securities": all cash counted
  - loans, notes and lease receivables are neither cash nor securities: not counted here
- B3 sources: MSCI-C10, MSCI-C11, MSCI-C12, MSCI-C13, MSCI-C14, MSCI-C15, MSCI-C16, MSCI-C17, MSCI-C18, MSCI-C19, MSCI-C20, MSCI-C21, MSCI-C22, MSCI-C23, MSCI-C24
  - prohibited revenue including all interest income, over total income; excluded above 5%
  - other_income must hold the interest and other earnings that revenue leaves out
  - hotels, and financial services other than banking, insurance and high-interest lending (rev_lending_high_cost), have no line of their own: they go in rev_impermissible_activity
- B10 sources: MSCI-C5, MSCI-C6, MSCI-C1, MSCI-C2, MSCI-C3, MSCI-C8, MSCI-C9; threshold decided at T1 (the M-Series table prints 49.00%)
  - the exclusion of compliant instruments names the B1 and B2 ratios only, so Islamic-account cash counts here

```
READINGS:  B1: while MSCI-Q1 is OPEN, its open lines are both readings: operating_lease, lease_unspecified, islamic_financing and sukuk_issued counted and not counted, decided only where both agree (leases MSCI-Q1; compliant debt MSCI-Q2)
           B1: while MSCI-Q1 is OPEN, both readings: leases counted and not counted
           B1: while MSCI-Q2 is OPEN, both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
           B2: while MSCI-Q2 is OPEN, its open lines are both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
           B2: while MSCI-Q2 is OPEN, both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
           B3: while MSCI-Q8 is OPEN, its open lines are both readings: civilian firearms counted and not counted, decided only where both agree
           B3: while MSCI-Q8 is OPEN, both readings
```

## Instrument and conduct rules (msci-islamic-m)
- msci-islamic-m has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (msci-islamic-m)
- label: purification · attribution: revenue_share
- base: dividends x (revenue from prohibited activities + interest income) / total income: one less the dividend adjustment factor
- who owes: the shareholder, from the dividend received
- gains: not named in the text: printed, the amount OPEN, never zero (MSCI-Q6)
- sources: MSCI-C27, MSCI-C28, MSCI-C29
- a fund held: the index applies the dividend adjustment factor to all reinvested dividends, constituent by constituent, updated quarterly [MSCI-C28, MSCI-C29]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (msci-islamic-m)
- buffer: two thresholds: enter at 30.00% (B1, B2) and 46.00% (B10), stay at 33.33% and 49.00%; no consecutive-review grace in the M-Series
- a fail at purchase: entry_threshold. []
- a drift sale: N/A·NOT SOURCED. []
- sources: MSCI-C2, MSCI-C3, MSCI-C30, MSCI-C31

## Undefined terms (msci-islamic-m)
```
DETERMINATION HIERARCHY   msci-islamic-m@0.1.0
  T1  MSCI Islamic Index Series Methodology, December 2025, sections 2 and 3, M-Series — the standard
  T2  N/A·NOT SOURCED — the committee of MSCI's Sharia advisors approved the methodology; no separate ruling of theirs was read
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the methodology
```
```
MSCI-Q1  B1 open lines: operating_lease, lease_unspecified, islamic_financing, sukuk_issued (also B1)
    status:   OPEN
    interim:  both readings: operating_lease, lease_unspecified, islamic_financing and sukuk_issued counted and not counted, decided only where both agree (leases MSCI-Q1; compliant debt MSCI-Q2)
    cites:    MSCI-C4, MSCI-C6
MSCI-Q2  B1 the text excludes Sharia compliant debt and instruments only for companies of the listed countries; the engine reads no country (also B2, B2)
    status:   OPEN
    interim:  both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
    cites:    MSCI-C6, MSCI-C7
MSCI-Q3  B10 "accounts receivables": whether a lease or instalment receivable is one
    status:   OPEN
    interim:  counted
    cites:    MSCI-C5
MSCI-Q4  B7 "directly active in" beside "more than 5%": whether any line of business of the kind excludes, or only a main one
    status:   OPEN
    interim:  both readings (§C5): a line of business of that kind, and the main business (the largest segment; more than half of revenue); decided only where all agree
    cites:    MSCI-C10
MSCI-Q5  B10 open lines: money_market_funds, commercial_paper, government_securities (also B10)
    status:   OPEN
    interim:  both readings: money_market_funds, commercial_paper and government_securities counted as cash and not counted, decided only where both agree
    cites:    MSCI-C5
MSCI-Q6  B5 B5 on gains: the text names dividends only
    status:   OPEN
    interim:  dividends computed; gains `OPEN`
    cites:    MSCI-C27
MSCI-Q7  B7 the exemption of an Islamic Financial Institution from both screens
    status:   OPEN
    interim:  the exemption is not taken: every screen runs on every company, stricter than the text for such an institution
    cites:    MSCI-C25
MSCI-Q8  B3 open lines: rev_firearms_civilian (also B3)
    status:   OPEN
    interim:  both readings: civilian firearms counted and not counted, decided only where both agree
    cites:    MSCI-C19
```
<!-- set:msci-islamic-m@0.1.0 END -->

## Notes: every component the text names, and where it goes (msci-islamic-m)

Read from MSCI's Islamic Index Series Methodology, December 2025, saved 2026-12-30. The publisher's methodology index page answered with a
browser challenge that day and a web search showed no newer edition, so currency was not confirmed for that day. MSCI limits reuse of
its text: quotes are short. This package is the **M-Series** (market-capitalisation denominator), not the main series (total assets).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | total debt over the 36-month average market capitalisation: 30.00% to enter, 33.33% to stay | every debt line; leases (MSCI-Q1) and compliant debt (MSCI-Q2) open |
| B2 | cash and interest-bearing securities: 30.00% to enter, 33.33% to stay | cash, deposits, securities and money market funds; compliant instruments open (MSCI-Q2) |
| B10 | accounts receivables and cash: 46.00% to enter, 49.00% to stay | receivables and cash, Islamic-account cash too; lease receivables counted (MSCI-Q3); cash equivalents open (MSCI-Q5) |
| B3 | prohibited revenue with all interest income over total income, at most 5% | the activity revenue lines (`rev_lending_high_cost` among them), `rev_interest`, `rev_impermissible_activity`; civilian firearms open (MSCI-Q8) |
| B7 | directly active in a prohibited activity | fourteen entries, each on the largest segment, more than half of revenue and a described line (MSCI-Q4) |
| B5 | dividend x (prohibited revenue + interest) / total income | purification by the shareholder; gains open (MSCI-Q6) |
| B6 | quarterly review | the entry threshold for a new purchase, the stay threshold for a holding |

- **A new purchase and a holding differ.** A company at 32% debt fails to enter and stays if held.
- **The average.** Month-end issuer market capitalisation over the last 36 months before the review; fewer months where the history is shorter. The issuer's whole capitalisation, all share classes.
- **No information, no pass.** The text makes a company without enough information non-compliant; here its line reads `N/A`, which is a hold.
- **Unscreened.** Hotels, and financial services other than banking and insurance, have no activity id: B7 cannot read PASS on them and lists the gap. Their revenue is still counted in B3: high-interest lending through `rev_lending_high_cost`, the rest through `rev_impermissible_activity`.
- **Stricter than the text.** An Islamic Financial Institution is not exempted (MSCI-Q7).
- **The business data** of the index comes from MSCI Solutions and Ideal Ratings; neither is read here.
