# === STANDARD === kib-shares@0.1.0: KIB-SHARES (Kuwait International Bank, Resolution 2011/05)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/kib-shares/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:kib-shares@0.1.0 BEGIN -->
```
STANDARD:      Kuwait International Bank (KIB), Fatwa and Shariah Supervisory Board, Resolution 2011/05, Controls for investing in compliant shares, with Resolution 2014/15 (the index route), in the board's fatwa book, second edition (June 2024)
SOURCE:        https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf
PUBLISHED:     2024-06 (the book's second edition; Resolution 2011/05)
VERIFIED:      2026-12-21 (every quote from the saved copies of the publisher's book and pages as served that day; sha256 of each text in citations.json)
SET:           kib-shares@0.1.0 · edition 2024-06 · terms KIB-Q<n> · authority publisher · framework religious
READ FROM:     the fatwa book https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf and KIB's home, About, Corporate Governance and English pages, read on 2026-12-21
```

## Exclusions by activity (kib-shares)
- B7 test: primary_purpose. Excluded: riba-based dealing: conventional banks (2005/98 (2)); conventional insurance (2005/98 (2)); pork; alcohol, gambling and adult entertainment ("and the like"); tobacco, music, cinema and film, and weapons: computed in and out (KIB-Q7). [KIB-C8, KIB-C9, KIB-C10, KIB-C13]
- B7 open (KIB-Q7): B7's list ("prohibited things like pork and the like") and its test ("the basic activity is permissible"); interim: **Test:** core §3.1's rule for an undefined `primary_purpose`: compute both readings (the largest revenue segment; more than half of revenue), decided only where both agree. Revenue below that line counts in B3. **Counted:** `act_banking_interest` (riba dealing, named; conventional banks, 2005/98 (2)), `act_insurance_conventional` (2005/98 (2)), `act_pork` (named), and the prohibitions "and the like" plainly reaches: `act_alcohol`, `act_gambling`, `act_adult_entertainment`. **Computed in and out, decided only where both agree:** `act_tobacco`, `act_music`, `act_cinema_film`, the weapons ids. Music leans in: in 2023/22 the board barred song-app subscriptions as rewards for "a doubt" of Shariah non-compliance and for reputational risk, but that is a product ruling, not a screen. Anything else per §C5, as `ftse-yasaar`'s non-exhaustive list is. **The articles test:** a separate check that fails only where the company's charter or objects clause, as filed, names riba-based dealing or a prohibited good as an objective. A US charter's "any lawful business" passes it.
- B7 open (KIB-Q8): 2014/15's index route: whether, for an investor screening by 2011/05, a share "subject to" an approved Islamic index passes whatever its own ratios; and what "the AAOIFI index" is; interim: not applied. The verdict is 2011/05's. Where a company fails `kib-shares` but passes an enabled `msci-islamic-m` or `djim`, the line prints as information that KIB's board also accepts shares subject to an approved Islamic index (2014/15), never turning a FAIL into a PASS. The tool's verdict under another set is not the index's certificate. "The AAOIFI index" is not identified, so nothing is printed for it.
- kib-shares has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (kib-shares)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 33% | loans, bonds, convertibles; out: islamic_financing, sukuk_issued; open (KIB-Q1): finance_lease, operating_lease, lease_unspecified, hybrid | market_cap | exclude |
| B2 | interest-bearing assets | < 33% | deposits_interest_bearing; out: cash_non_earning, deposits_islamic, equity_securities; open (KIB-Q1): money_market_funds, government_securities, commercial_paper, debt_securities, loans_and_notes_receivable | market_cap | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_pork, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, rev_cinema_film, rev_tobacco, rev_tobacco_retail, rev_weapons, rev_weapons_controversial, rev_weapons_nuclear; open (KIB-Q7): rev_music, rev_firearms_civilian, income_other_unexplained; interest income counted | revenue_readings | exclude |

kib-shares has no illiquid floor test
kib-shares has no receivables and cash test

- B1 sources: KIB-C1, KIB-C4
  - the total amount borrowed at riba, long or short term, must not reach 33% of the market value of all the company's shares; no averaging
  - the market cap's date is open (KIB-Q1); islamic financing and sukuk issued are out
  - statements: the latest audited balance sheet (clause 5)
- B2 sources: KIB-C2, KIB-C4
  - the total amount deposited at riba, any term, must not reach 33% of the same market value
  - non-earning cash is out; a silent filing's deposit not called non-interest-bearing or Islamic counts (T4)
  - the market cap's date is open (KIB-Q1)
- B3 sources: KIB-C3, KIB-C4
  - revenue from a prohibited element, from practising a prohibited activity or from owning a prohibited thing, at most 5% of the company's total revenues; interest counted; no majority test
  - undisclosed revenue is estimated with caution (KIB-Q5)
  - the text says total revenues; the denominator is read two ways (KIB-Q4)

```
READINGS:  B1: while KIB-Q1 is OPEN, its open lines are held, not applied by the engine: the market cap at the balance-sheet date of the latest audited statements is not a window the engine computes (KIB-Q1), so a B1 PASS on the run's price date reads BORDERLINE; finance_lease, operating_lease, lease_unspecified and hybrid (KIB-Q2) sit here, held with it
           B1: while KIB-Q1 is OPEN, market cap at the balance-sheet date of the latest audited statements, and at the run's price date. Each is computed, and the test is decided only where both agree (as FCNA-Q1 and SECLK-Q5); otherwise BORDERLINE
           B1: while KIB-Q2 is OPEN, count `loans`, `bonds` (interest-bearing, issued) and `convertibles`, all borrowing at riba. Compute with and without `finance_lease`, `operating_lease`, `lease_unspecified` and `hybrid` (preference shares issued), decided only where both agree (as SPSH-Q1). `islamic_financing` and `sukuk_issued` are out
           B2: while KIB-Q1 is OPEN, its open lines are held, not applied by the engine: the market cap at the balance-sheet date (KIB-Q1) is not computed, so a B2 PASS reads BORDERLINE; money_market_funds, government_securities, commercial_paper, debt_securities and loans_and_notes_receivable (KIB-Q3) sit here, held with it
           B2: while KIB-Q1 is OPEN, market cap at the balance-sheet date of the latest audited statements, and at the run's price date. Each is computed, and the test is decided only where both agree (as FCNA-Q1 and SECLK-Q5); otherwise BORDERLINE
           B2: while KIB-Q3 is OPEN, two readings: (a) `deposits_interest_bearing` only, the text's word; (b) adding `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` and `loans_and_notes_receivable`. Decided only where both agree. `cash_non_earning`, `deposits_islamic` and `equity_securities` are out in both. The silent-filing default applies to both (a deposit not called non-interest-bearing or Islamic counts, T4)
           B3: while KIB-Q7 is OPEN, its open lines are both readings: rev_music and rev_firearms_civilian (KIB-Q7), and income_other_unexplained (KIB-Q5, the cautious bound), counted and not counted, decided only where both agree; rev_cinema_film, rev_tobacco, rev_tobacco_retail and the weapons lines are counted (the text counts revenue from any prohibited element)
           B3: while KIB-Q4 is OPEN, total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1 and SECLK-Q4)
           B3: while KIB-Q5 is OPEN, where a filing does not split a line or segment that contains prohibited revenue, count the whole line (the cautious bound) and print it OPEN, never zero without saying so. A company that fails only on that bound is BORDERLINE, never PASS or FAIL (as OJK-Q4)
```

## Instrument and conduct rules (kib-shares)
- kib-shares has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (kib-shares)
- label: purification · attribution: revenue_share
- base: the larger of (a) the company's prohibited revenue per share x shares held, for each audited financial period during which the shares were held, pro rata by days held, and (b) dividends received x the company's own B3 share (KIB-Q6); gains OPEN
- who owes: the holder (the bank, for its own share investments)
- gains: not settled: printed, the amount OPEN, never zero (KIB-Q6)
- sources: KIB-C5, KIB-C6
- a fund held: N/A·NOT SOURCED. the resolution states no rule for a fund held. URL tried: https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (kib-shares)
- B6 drift and grace: N/A·NOT SOURCED. The resolution states no buffer; at purchase and on a drift sale: N/A·NOT SOURCED. URL tried: https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf

## Undefined terms (kib-shares)
```
DETERMINATION HIERARCHY   kib-shares@0.1.0
  T1  KIB Fatwa and Shariah Supervisory Board, Resolution 2011/05, Controls for investing in compliant shares, in the board's fatwa book, second edition (June 2024) — the standard
  T2  KIB's home, About, Corporate Governance and English pages, read 2026-12-21: each links this edition of the book and no other; Resolution 2018/12 applies 2011/05 again — shows the edition is current
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the fatwa book, or the board's own ruling on a term
```
```
KIB-Q1  B1 open lines: finance_lease, operating_lease, lease_unspecified, hybrid (also B1, B2, B2)
    status:   OPEN
    interim:  held, not applied by the engine: the market cap at the balance-sheet date of the latest audited statements is not a window the engine computes (KIB-Q1), so a B1 PASS on the run's price date reads BORDERLINE; finance_lease, operating_lease, lease_unspecified and hybrid (KIB-Q2) sit here, held with it
    cites:    KIB-C1
KIB-Q2  B1 B1's lines beyond "loans, long or short term": bonds and notes issued at interest, convertibles, leases, preference shares issued
    status:   OPEN
    interim:  count `loans`, `bonds` (interest-bearing, issued) and `convertibles`, all borrowing at riba. Compute with and without `finance_lease`, `operating_lease`, `lease_unspecified` and `hybrid` (preference shares issued), decided only where both agree (as SPSH-Q1). `islamic_financing` and `sukuk_issued` are out
    cites:    KIB-C1
KIB-Q3  B2 B2's numerator, "the amount deposited at riba": deposits only, or every interest-bearing asset
    status:   OPEN
    interim:  two readings: (a) `deposits_interest_bearing` only, the text's word; (b) adding `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` and `loans_and_notes_receivable`. Decided only where both agree. `cash_non_earning`, `deposits_islamic` and `equity_securities` are out in both. The silent-filing default applies to both (a deposit not called non-interest-bearing or Islamic counts, T4)
    cites:    KIB-C2
KIB-Q4  B3 B3's denominator, إجمالي إيرادات الشركة ("the company's total revenues")
    status:   OPEN
    interim:  total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1 and SECLK-Q4)
    cites:    KIB-C3
KIB-Q5  B3 B3's undisclosed revenue: "effort is made to know it, with caution"
    status:   OPEN
    interim:  where a filing does not split a line or segment that contains prohibited revenue, count the whole line (the cautious bound) and print it OPEN, never zero without saying so. A company that fails only on that bound is BORDERLINE, never PASS or FAIL (as OJK-Q4)
    cites:    KIB-C3
KIB-Q6  B5 B5's timing and base beyond "the share's portion": when it is owed, and whether "returns" (عوائد) reach capital gains
    status:   OPEN
    interim:  owe the larger of (a) the company's prohibited revenue per share × shares held, for each audited financial period during which the shares were held, pro rata by days held; and (b) dividends received × the company's own B3 share. The larger is owed as FTSEY-Q1 and SECLK-Q7 owe theirs; B5 is never filled from another set. Gains: print "purification of gains not settled (KIB 2011/05)", the amount OPEN, never zero. The destination: charitable causes, never to the holder's benefit (2014/07)
    cites:    KIB-C5, KIB-C6
KIB-Q7  B3 open lines: rev_music, rev_firearms_civilian, income_other_unexplained (also B7)
    status:   OPEN
    interim:  both readings: rev_music and rev_firearms_civilian (KIB-Q7), and income_other_unexplained (KIB-Q5, the cautious bound), counted and not counted, decided only where both agree; rev_cinema_film, rev_tobacco, rev_tobacco_retail and the weapons lines are counted (the text counts revenue from any prohibited element)
    cites:    KIB-C3, KIB-C13
KIB-Q8  B7 2014/15's index route: whether, for an investor screening by 2011/05, a share "subject to" an approved Islamic index passes whatever its own ratios; and what "the AAOIFI index" is
    status:   OPEN
    interim:  not applied. The verdict is 2011/05's. Where a company fails `kib-shares` but passes an enabled `msci-islamic-m` or `djim`, the line prints as information that KIB's board also accepts shares subject to an approved Islamic index (2014/15), never turning a FAIL into a PASS. The tool's verdict under another set is not the index's certificate. "The AAOIFI index" is not identified, so nothing is printed for it
    cites:    KIB-C11, KIB-C12
```
<!-- set:kib-shares@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (kib-shares)

Read from KIB's fatwa book, second edition (June 2024), Resolution 2011/05, saved 2026-12-21 (the book is byte-identical to the design's copy;
the home, About, Corporate Governance and English pages differ from the design's copy, as pages do, and each still links this edition of the
book). Resolution 2018/12 applies 2011/05 again and nothing amends it; a resolution after June 2024 would not be in this edition, and KIB posts
no list of single resolutions. The resolution binds the bank's own investment department and is worded as a general ruling. A verdict under it
is the tool's reading of the resolution, never the bank's list. In structure it is AAOIFI SS-21's clauses 3/4/1-3/4/6 at 33%, with no illiquid floor.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | the total amount borrowed at riba, long or short term, under 33% of the market value of all the shares | `loans`, `bonds`, `convertibles`; open leases and preference shares (KIB-Q2); the date of the market cap (KIB-Q1) |
| B2 numerator | the total amount deposited at riba, any term | `deposits_interest_bearing`; the other interest-bearing assets open (KIB-Q3) |
| B3 | revenue from a prohibited element, at most 5% of total revenues | `rev_*` lines; `revenue_readings` (KIB-Q4); undisclosed revenue (KIB-Q5); open lines: music, civilian firearms (KIB-Q7) |
| B5 | the share's portion of the prohibited revenue, to the bank's charity fund | the larger of two readings (KIB-Q6); gains OPEN |
| B7 | a permissible basic activity; articles that name no riba dealing or prohibited goods | `primary_purpose`, the list and the articles test (KIB-Q7) |
| Index route | 2014/15 | not applied, printed as information (KIB-Q8) |

- **Unscreened and open:** the articles test is a filing read by hand, never a PASS the engine gives; the gains of B5 are OPEN.
- **Closest sets.** `aaoifi-ss21` (the same clauses at 30%) and `fcna` (30% of market value); a company with debt between 30% and 33% of
  market cap passes this set and fails those.
