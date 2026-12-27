# === STANDARD === solactive-world-shariah-select@0.1.0: Solactive World Equity Shariah Select

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/solactive-world-shariah-select/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:solactive-world-shariah-select@0.1.0 BEGIN -->
```
STANDARD:      Solactive AG, Index Guideline: Solactive World Equity Shariah Select Index, Version 1.0, 28 March 2025 (screen step; screening data from IdealRatings)
SOURCE:        https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf
PUBLISHED:     2025-03-28 (Version 1.0)
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's PDF as served that day; sha256 of the text in citations.json)
SET:           solactive-world-shariah-select@0.1.0 · edition 2025-03 · terms SOLWESS-Q<n> · authority publisher · framework religious
READ FROM:     the PDF https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf, byte-identical to the design's copy, and the index page https://www.solactive.com/index/DE000SL0QHE7/, read on 2026-12-21
```

## Exclusions by activity (solactive-world-shariah-select)
- B7 test: revenue_share. Excluded: adult entertainment; alcohol; cinema; defense and weapons (the weapons ids and act_defence_non_weapon, both readings, SOLWESS-Q6); conventional financial services (insurance, conventional banking, conventional financial institutions, mortgage, "etc."); gambling and casinos; gold and silver hedging; music; pork; tobacco. [SOLWESS-C5, SOLWESS-C6]
- B7 open (SOLWESS-Q5): B7's ">5% cumulatively": of what (the table states no denominator); interim: B3's denominator, "Total Revenues", on both of SOLWESS-Q4's readings (revenue_readings).
- B7 open (SOLWESS-Q6): each B7 name's scope ("Defense & Weapons": non-weapon defence included or not; "Cinema"; "Music"; "Gold/Silver Hedging"), and the "etc." in conventional financial services; interim: each name mapped to the closest activity id; where the vocabulary splits a name (Defense & Weapons into act_weapons_conventional, act_weapons_controversial, act_weapons_nuclear, act_firearms_civilian and act_defence_non_weapon) both readings, decided only where both agree (as FRIR-Q2); a financial-services line the vocabulary marks non-compliant and the list does not name is treated per §C5, as ftse-yasaar's non-exhaustive list is.
- solactive-world-shariah-select has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (solactive-world-shariah-select)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, convertibles, hybrid, finance_lease, islamic_financing, sukuk_issued; open (SOLWESS-Q1): operating_lease, lease_unspecified | market_cap: avg_36m_month_end | exclude |
| B2 | interest-bearing assets | < 30% | cash_non_earning, cash_islamic_account, deposits_islamic; open (SOLWESS-Q3): deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities | market_cap: avg_36m_month_end | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_pork, rev_gambling, rev_tobacco, rev_adult_entertainment, rev_cinema_film, rev_music, rev_insurance_conventional, rev_weapons, rev_weapons_controversial, rev_weapons_nuclear, rev_firearms_civilian, rev_gold_silver_deferred; open (SOLWESS-Q6): rev_defence_non_weapon; interest income counted | revenue_readings | exclude |

solactive-world-shariah-select has no illiquid floor test
solactive-world-shariah-select has no receivables and cash test

- B1 sources: SOLWESS-C1, SOLWESS-C4
  - Total Debt over the 36-month average market value of equity; fails at >= 30%, so passes below 30%; no spot test
  - the text says Total, unqualified, and also counts islamic_financing and sukuk_issued
  - the 36-month average is the template's reading (SOLWESS-Q2); the statements are the latest filed at the screen date (SOLWESS-Q7)
- B2 sources: SOLWESS-C2, SOLWESS-C4
  - Cash & Cash Equivalents (short-term interest-bearing debt) over the 36-month average market value of equity; fails at >= 30%; the caption counted whole, non-earning cash and Islamic accounts included
  - the average and the statements are SOLWESS-Q2 and SOLWESS-Q7 (B1)
- B3 sources: SOLWESS-C3, SOLWESS-C4
  - non-permissible income with all interest income included, plus revenue from the B7 sectors, over Total Revenues; fails at >= 5%, so passes below 5%
  - B7's cumulative test fails at 5% as well, so B3 binds at exactly 5%
  - revenue_readings: Total Revenues alone, and with interest and other income (SOLWESS-Q4); rev_defence_non_weapon is the second reading of Defense & Weapons (SOLWESS-Q6)

```
READINGS:  B1: while SOLWESS-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
           B1: while SOLWESS-Q1 is OPEN, loans, bonds, convertibles, hybrid and finance_lease counted, and also islamic_financing and sukuk_issued; operating_lease and lease_unspecified computed in and out, decided only where both agree (as SPSH-Q1)
           B1: while SOLWESS-Q2 is OPEN, the 36 month-end values ending at the last month-end before the screen date (avg_36m_month_end), labelled the template's reading (as SPSH-Q2)
           B1: while SOLWESS-Q7 is OPEN, the latest statements filed at the screen date (quarterly where filed, else annual), the same statements for every numerator, with E-ids (as FRIR-Q3)
           B2: while SOLWESS-Q3 is OPEN, its open lines are both readings: (a) the whole caption; (b) the caption plus short-term interest-bearing investments outside it, decided only where both agree
           B2: while SOLWESS-Q3 is OPEN, two readings, decided only where both agree: (a) the whole caption, non-earning cash included (cash_non_earning, cash_islamic_account, deposits_islamic); (b) (a) plus short-term interest-bearing holdings reported outside the caption (deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities). The caption's interest-bearing part alone is not computed: a filing rarely splits the caption and the template counts by caution (T4)
           B3: while SOLWESS-Q6 is OPEN, its open lines are both readings: rev_defence_non_weapon counted and not counted, decided only where both agree (as FRIR-Q2)
           B3: while SOLWESS-Q4 is OPEN, B3 on both readings (total revenue; total revenue plus interest and other income), decided only where both agree (as FTSEIR-Q1)
```

## Instrument and conduct rules (solactive-world-shariah-select)
- solactive-world-shariah-select has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (solactive-world-shariah-select)
- B5 purification: N/A·NOT SOURCED. The guideline states no purification rule: dividends are reinvested in the index level (4.1), which is not a holder's rule. URL tried: https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (solactive-world-shariah-select)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: SOLWESS-C13, SOLWESS-C12, SOLWESS-C11, SOLWESS-C16

## Undefined terms (solactive-world-shariah-select)
```
DETERMINATION HIERARCHY   solactive-world-shariah-select@0.1.0
  T1  Solactive AG, Index Guideline: Solactive World Equity Shariah Select Index, Version 1.0, 28 March 2025: the screen step of the index — the standard; the thresholds are Solactive's, the screening data are IdealRatings'
  T2  Solactive's index page for the index (ISIN DE000SL0QHE7) — names the index the screen belongs to; its Related Documents list is not in the saved copy of 2026-12-21, so the link test rests on the PDF's own Version 1.0 text
  T3  N/A·NOT SOURCED — no Shariah board or tradition is named
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later version of Solactive's guideline, or a methodology-change notice for the index
```
```
SOLWESS-Q1  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
    cites:    SOLWESS-C1
SOLWESS-Q2  B1 the 36-month average of market value of equity (B1, B2): daily or month-end values, and the end date
    status:   OPEN
    interim:  the 36 month-end values ending at the last month-end before the screen date (avg_36m_month_end), labelled the template's reading (as SPSH-Q2)
    cites:    SOLWESS-C1, SOLWESS-C2
SOLWESS-Q3  B2 open lines: deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities (also B2)
    status:   OPEN
    interim:  both readings: (a) the whole caption; (b) the caption plus short-term interest-bearing investments outside it, decided only where both agree
    cites:    SOLWESS-C2
SOLWESS-Q4  B3 B3's "Total Revenues": revenue alone, or with interest and other income
    status:   OPEN
    interim:  B3 on both readings (total revenue; total revenue plus interest and other income), decided only where both agree (as FTSEIR-Q1)
    cites:    SOLWESS-C3
SOLWESS-Q5  B7 B7's ">5% cumulatively": of what (the table states no denominator)
    status:   OPEN
    interim:  B3's denominator, "Total Revenues", on both of SOLWESS-Q4's readings (revenue_readings)
    cites:    SOLWESS-C5
SOLWESS-Q6  B3 open lines: rev_defence_non_weapon (also B7)
    status:   OPEN
    interim:  both readings: rev_defence_non_weapon counted and not counted, decided only where both agree (as FRIR-Q2)
    cites:    SOLWESS-C5
SOLWESS-Q7  B1 the data basis: which statements, and as of when
    status:   OPEN
    interim:  the latest statements filed at the screen date (quarterly where filed, else annual), the same statements for every numerator, with E-ids (as FRIR-Q3)
    cites:    SOLWESS-C10, SOLWESS-C11
```
<!-- set:solactive-world-shariah-select@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (solactive-world-shariah-select)

Read from Solactive's Index Guideline (Version 1.0, 28 March 2025), saved 2026-12-21; the PDF's bytes are the design's (SAME). The index
page's saved copy of 2026-12-21 no longer lists its Related Documents (CHANGED), so the "one methodology" check of 2026-11-15 is not
repeated here; the link served Version 1.0 again. The guideline's construction rules (universe, liquidity, top 100, caps) are not carried.
The announcements page is not cited: its saved copy changed and no block rests on it.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | Total Debt / market value of equity, 36-month average, >= 30% fails | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `islamic_financing`, `sukuk_issued`; open `operating_lease`, `lease_unspecified` (SOLWESS-Q1, Q2) |
| B2 | Cash & Cash Equivalents (short-term interest-bearing debt) / the same average | the caption's lines; open short-term interest-bearing investments (SOLWESS-Q3) |
| B3 | non-permissible income with all interest, plus sector revenue, / Total Revenues, >= 5% fails | `rev_*` lines; `revenue_readings` (SOLWESS-Q4) |
| B7 | ten sectors, >5% cumulatively | `sectors`, `revenue_share` (SOLWESS-Q5, Q6). All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |

- **Missing data, a sourced note, not built.** The text excludes a company it cannot evaluate: "All companies for which an evaluation of these
  exclusion criteria is not possible due to insufficient and/or missing information or data are excluded" (2.2(1)). The package records
  `on_unevaluable: exclude` as a note only; the template's `OPEN` default applies, and an input the company's own filings lack would print
  `FAIL (solactive-world-shariah-select 2.2(1): not evaluable: <block>)` once the rule is accepted. A verdict that turns on an open term stays BORDERLINE.
- **Data basis (SOLWESS-Q7).** Screened on each Selection Day, 20 business days before the GBS Rebalance Day (the first Wednesday of
  February, May, August and November), so quarterly; which statements is the open term.
- **Closest sets.** It equals `s-and-p-shariah` on B1 only; it differs on B2 (the cash caption), B3's denominator, B6 (no band), B7 (defence and
  weapons excluded) and the review frequency. No Shariah board is named.
