# === STANDARD === bisb-bahrain@0.1.0: BISB-BAHRAIN (Bahrain Islamic Bank, fatwa 20/8)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/bisb-bahrain/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:bisb-bahrain@0.1.0 BEGIN -->
```
STANDARD:      Bahrain Islamic Bank (BisB), Shari'a Supervisory Board, fatwa 20/8, Controls for dealing in company shares (resolution Q-4/428, approved 2009-03-01), adopting AAOIFI Shariah Standard No. (21) clause 3/4, in the Board's Fatwas 1979-2014 (second edition 1437/2016), with Part Two (2015-2021)
SOURCE:        https://www.bisb.com/sites/default/files/Fatawy-Booklet.pdf
PUBLISHED:     2009-03-01 (approval date); the volumes served undated
VERIFIED:      2026-12-21 (every quote from the saved copies of the publisher's volumes and pages as served that day; sha256 of each text in citations.json)
SET:           bisb-bahrain@0.1.0 · edition 2009-03-01 · terms BISB-Q<n> · authority publisher · framework religious
READ FROM:     the fatwa volumes https://www.bisb.com/sites/default/files/Fatawy-Booklet.pdf and https://www.bisb.com/sites/default/files/2023-10/BisB-Fatawa-Book-Final-V10.pdf and the bank's publications pages, read on 2026-12-21
```

## Exclusions by activity (bisb-bahrain)
- B7 test: primary_purpose. Excluded: interest-based banks (act_banking_interest); alcohol; pork; gambling; weapons (the weapons ids); indecent newspapers and magazines (act_adult_media); hotels where the filing shows hotel revenue from alcohol. [BISB-C6, BISB-C13, BISB-C14]
- B7 open (BISB-Q4): B7: "basic activity lawful" names no activities; interim: the Board's own earlier list as the reading of the term: 12/8 (2) and 6/8, i.e. act_banking_interest, act_alcohol, act_pork, act_gambling, the weapons ids, act_adult_media (indecent newspapers and magazines) and hotels. Hotels are counted only where the filing shows hotel revenue from alcohol (6/8's words), which needs act_hotels_prohibited_services, proposed with msx-shariah. The test is §C5's two readings of core business: the largest segment, or a described line of business. Decide only where both agree, and send incidental revenue to B3. Indecent newspapers and magazines, and hotels, have no engine entry yet and are unscreened on that axis, never passed silently. The 3/4/1 articles test cannot be settled from a US charter, so it is a note, never a value.
- bisb-bahrain has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (bisb-bahrain)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (BISB-Q2): operating_lease, lease_unspecified | market_cap: avg_12m_month_end | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing; out: cash_non_earning, cash_islamic_account, deposits_islamic; open (BISB-Q2): money_market_funds, government_securities, commercial_paper, debt_securities | market_cap: avg_12m_month_end | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_pork, rev_gambling, rev_adult_entertainment, rev_weapons, rev_weapons_controversial, rev_weapons_nuclear, rev_firearms_civilian, income_other_unexplained; interest income counted | revenue_readings | exclude |
| B4 | illiquid floor | ≥ 30% | market value of tangible assets, benefits and rights ÷ total assets (SS-21 3/19), computed by interim, never decisive alone; liquid: cash_non_earning, deposits_interest_bearing, debt_securities, receivables | total_assets | the design reads BORDERLINE (BISB-Q9); the engine reads FAIL, the stricter |

bisb-bahrain has no receivables and cash test

- B1 sources: BISB-C1, BISB-C7, BISB-C4
  - total interest-based borrowing, long or short term, over the market value of all the company's shares, the trailing 12-month average the Board permits (BISB-Q1); must not reach 30% (3/4/2)
  - hybrid counts where interest-bearing
  - statements: the latest audited balance sheet (BISB-Q7)
- B2 sources: BISB-C2, BISB-C7
  - the total amount deposited at interest, any term, over the same market value; must not reach 30% (3/4/3)
  - cash of unstated status is computed both ways (BISB-Q2)
- B3 sources: BISB-C3, BISB-C18, BISB-C17
  - revenue from a prohibited element, from an activity or from ownership, interest counted, over the company's total revenues; must not exceed 5% (3/4/4); no majority test
  - undisclosed revenue is counted by caution; a mixed conventional and Islamic interest line that cannot be split counts at half (28/8), and all of a US filer's interest income counts (BISB-Q3)
- B4 sources: BISB-C5

```
READINGS:  B1: while BISB-Q2 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as MSX-Q2)
           B1: while BISB-Q1 is OPEN, the set's measure is the 12-month trailing average, the option the Board names. Compute it on daily and on month-end values over the 12 months ending at the run's price date, and decide only where both agree (as FRIR-Q1). The spot ratio prints beside it as information: that is aaoifi-ss21's value, which the operator can enable as its own set
           B1: while BISB-Q8 is OPEN, < is applied; a ratio of exactly 30% is BORDERLINE (BISB-Q8)
           B1: while BISB-Q2 is OPEN, loans, bonds, convertibles, hybrid (where interest-bearing) and finance_lease count; islamic_financing and sukuk_issued are out; operating_lease and lease_unspecified are computed in and out, decided only where both agree (as MSX-Q2)
           B1: while BISB-Q7 is OPEN, the latest 10-K and the latest 10-Q, each tested, decided only where both agree; balance sheet and income from the same statement, with E-ids
           B2: while BISB-Q2 is OPEN, its open lines are both readings: money_market_funds, government_securities, commercial_paper and debt_securities counted and not counted, decided only where both agree
           B2: while BISB-Q1 is OPEN, the set's measure is the 12-month trailing average, the option the Board names. Compute it on daily and on month-end values over the 12 months ending at the run's price date, and decide only where both agree (as FRIR-Q1). The spot ratio prints beside it as information: that is aaoifi-ss21's value, which the operator can enable as its own set
           B2: while BISB-Q8 is OPEN, < is applied; a ratio of exactly 30% is BORDERLINE (BISB-Q8)
           B2: while BISB-Q2 is OPEN, deposits_interest_bearing of any term counts; money_market_funds, government_securities, commercial_paper and debt_securities are computed in and out (the text says "deposited"), decided only where both agree; cash_non_earning, cash_islamic_account and deposits_islamic are out; cash of unstated status is computed both ways
           B3: while BISB-Q3 is OPEN, total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1). A revenue line the filing does not disclose is counted by caution, the clause's own rule. Where an interest-income line mixes conventional and Islamic income and cannot be split, half of it counts: the Board's own default, 28/8. A US filer's interest income is conventional, so all of it counts
```

## Instrument and conduct rules (bisb-bahrain)
- no trading in an index, up or down, without buying the assets it represents (6/7); margin, short selling, share lending and share class: N/A·NOT SOURCED in the Board's rulings. [BISB-C15]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (bisb-bahrain)
- label: purification · attribution: revenue_share
- base: the company's prohibited revenue ÷ its shares × shares held, owed at each financial period end by the holder then, whether or not profits were distributed; also dividends received × the company's prohibited share (29/8); the larger owed (BISB-Q5); gains out
- who owes: whoever holds the shares at the end of the financial period; a fund's manager purifies for the fund
- gains: out: no rule in the Board's rulings
- sources: BISB-C8, BISB-C9, BISB-C10, BISB-C11, BISB-C17, BISB-C19
- a fund held: N/A·NOT SOURCED. 20/8 puts a fund's purification on its manager (3/4/6/6); a held fund's own rule is not stated. URL tried: https://www.bisb.com/sites/default/files/Fatawy-Booklet.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (bisb-bahrain)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: the controls must hold throughout; on a fail, exit is obligatory (3/4/8). [BISB-C12]
- sources: BISB-C12, BISB-C16

## Undefined terms (bisb-bahrain)
```
DETERMINATION HIERARCHY   bisb-bahrain@0.1.0
  T1  BisB Shari'a Supervisory Board, fatwa 20/8 (resolution 4/428, approved 2009-03-01), Controls for dealing in company shares, in Fatwas 1979-2014 (PDF pp. 217-219), with Part Two (2015-2021) — the standard
  T2  the Board's later rulings 27/8, 28/8 and 29/8 on purification, which apply 20/8 without amending it; the bank's publications pages, English and Arabic, which list two volumes and none after 2021 — shows the edition is current and fills B5
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later fatwa volume, or the Board's own ruling on a term
```
```
BISB-Q1  B1 B1-B2's measure: the 12-month trailing average is permitted, not required; how the 12 months are sampled and when they end is not stated (also B2)
    status:   OPEN
    interim:  the set's measure is the 12-month trailing average, the option the Board names. Compute it on daily and on month-end values over the 12 months ending at the run's price date, and decide only where both agree (as FRIR-Q1). The spot ratio prints beside it as information: that is aaoifi-ss21's value, which the operator can enable as its own set
    cites:    BISB-C7, BISB-C1, BISB-C2
BISB-Q2  B1 open lines: operating_lease, lease_unspecified (also B1, B2, B2)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as MSX-Q2)
    cites:    BISB-C1
BISB-Q3  B3 B3's denominator, "total revenues", is not defined
    status:   OPEN
    interim:  total revenue, and total revenue plus other income (interest included), decided only where both agree (as FTSEIR-Q1). A revenue line the filing does not disclose is counted by caution, the clause's own rule. Where an interest-income line mixes conventional and Islamic income and cannot be split, half of it counts: the Board's own default, 28/8. A US filer's interest income is conventional, so all of it counts
    cites:    BISB-C3, BISB-C18
BISB-Q4  B7 B7: "basic activity lawful" names no activities
    status:   OPEN
    interim:  the Board's own earlier list as the reading of the term: 12/8 (2) and 6/8, i.e. act_banking_interest, act_alcohol, act_pork, act_gambling, the weapons ids, act_adult_media (indecent newspapers and magazines) and hotels. Hotels are counted only where the filing shows hotel revenue from alcohol (6/8's words), which needs act_hotels_prohibited_services, proposed with msx-shariah. The test is §C5's two readings of core business: the largest segment, or a described line of business. Decide only where both agree, and send incidental revenue to B3. Indecent newspapers and magazines, and hotels, have no engine entry yet and are unscreened on that axis, never passed silently. The 3/4/1 articles test cannot be settled from a US charter, so it is a note, never a value
    cites:    BISB-C13, BISB-C14, BISB-C6
BISB-Q5  B5 B5's base: the adopted 3/4/6/2 says owed "whether distributed or not", and 27/8 chose the per-share method as the most cautious; 29/8 (2019) says to purify the dividends received at the purified ratio, "not all the profits"
    status:   OPEN
    interim:  compute both, and owe the larger (as FTSEY-Q1): the per-share figure, owed by the holder at each fiscal year-end on the 10-K; and dividends received × the company's prohibited share. label: purification, attribution: revenue_share
    cites:    BISB-C9, BISB-C10, BISB-C17, BISB-C19
BISB-Q6  B6 B6's deadline: "exiting is obligatory", with no period stated
    status:   OPEN
    interim:  no new buy once the set fails. A held position is due for sale at the run that first shows the fail, 3/4/8's plain reading. 21/8's two quarters, the Board's period for an index removal, prints beside it as information, never as a grace
    cites:    BISB-C12, BISB-C16
BISB-Q7  B1 the data basis, "the latest audited balance sheet or financial position" (3/4/5): whether "audited" qualifies the balance sheet too, and whether interim statements count
    status:   OPEN
    interim:  the latest 10-K and the latest 10-Q, each tested, decided only where both agree; balance sheet and income from the same statement, with E-ids
    cites:    BISB-C4
BISB-Q8  B1 B1-B2's comparator: the ruling says "must not reach" (<); the Board's own footnotes in the same volume say "not exceed" (<=) (also B2)
    status:   OPEN
    interim:  < is applied; a ratio of exactly 30% is BORDERLINE (BISB-Q8)
    cites:    BISB-C1, BISB-C2
BISB-Q9  B4 B4: 20/8 lists clause 3/4's controls only, not SS-21's 3/19 floor, while the volume's introduction (p29) says its fatwas take care not to conflict with AAOIFI's standards, which hold the 3/19 floor (tangible assets, usufructs and rights at least 30% of total assets)
    status:   OPEN
    interim:  3/19 is computed; a company that fails only it is BORDERLINE (BISB-Q9), never PASS or FAIL on it. The introduction's page is not quoted in the saved text: that part of the term is read from the design, not re-quoted
    cites:    BISB-C5
```
<!-- set:bisb-bahrain@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (bisb-bahrain)

Read from BisB's two fatwa volumes (Fatwas 1979-2014 and Part Two, 2015-2021) and its publications pages in English and Arabic, saved
2026-12-21. Both volumes are byte-identical to the design's copies; the two pages differ, as pages do, and still list two volumes and none
after 2021. The Board's later rulings (27/8 to 29/8) apply 20/8 without amending it. The Arabic of the saved volume text carries the
extraction's own letter substitutions; every Arabic quote is a slice of that saved text, so it is verbatim to it, and the citation check
reads only its digits and Latin words (the clause numbers, the percent figures, `market cap`). Clause numbers print as in the volume
(`2/4/3` is 3/4/2).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | total interest-based borrowing, long or short term, under 30% of the market value of all the shares | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (BISB-Q2); the 12-month average (BISB-Q1); comparator (BISB-Q8) |
| B2 numerator | the total amount deposited at interest, any term | `deposits_interest_bearing`; open securities (BISB-Q2) |
| B3 | prohibited revenue, at most 5% of total revenues | `rev_*` lines; `revenue_readings` (BISB-Q3) |
| B4 | not listed in 20/8 | open (BISB-Q9): 3/19 computed, a fail on it alone is BORDERLINE |
| B5 | the share's portion, owed by the holder at period end | the larger of two readings (BISB-Q5) |
| B6 | exit is obligatory when a control fails | deadline open (BISB-Q6) |
| B7 | a lawful basic activity; articles test | the Board's 1996 list: eight entries on two readings, a described line of business and the largest segment (BISB-Q4); indecent press and hotels are listed unscreened |

- **Closest set.** `aaoifi-ss21` (the same clauses at 30% of spot market value): this set differs on the 12-month average and on B4.
