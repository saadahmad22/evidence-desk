# === STANDARD === bbi-sase@0.1.0: BBI-SASE (Bosna Bank International list criteria, Sarajevo)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/bbi-sase/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:bbi-sase@0.1.0 BEGIN -->
```
STANDARD:      Bosna Bank International (BBI), Shariah Board, BBI-SASE lista kompanija (the criteria of the list behind the SASE Islamic Index), Bosnian with BBI's English version, and its 2016 brief Ukratko o metodologiji
SOURCE:        https://bbi.ba/pravna-lica/investicije/bbi-sase-lista-kompanija/
PUBLISHED:     2025-12 (the page as modified); the same lines in the 2016 brief
VERIFIED:      2026-12-21 (every quote from the saved copies of the publisher's pages and PDF as served that day; sha256 of each text in citations.json)
SET:           bbi-sase@0.1.0 · edition 2025-12 · terms BBI-Q<n> · authority publisher · framework religious
READ FROM:     the Bosnian page https://bbi.ba/pravna-lica/investicije/bbi-sase-lista-kompanija/, the English page https://bbi.ba/en/legal-entities/investments/bbi-sase-list-of-companies/ and the 2016 brief http://www.sase.ba/v1/Indexi/Ukratko%20o%20metodologiji%20BBI.pdf, read on 2026-12-21; SASE's UP-027 edition 1.2 (https://www.sase.ba/v1/Indexi/Metodologija_2026_SASE-BBI.pdf) is the index's own rule, not carried as blocks
```

## Exclusions by activity (bbi-sase)
- B7 test: primary_purpose. Excluded: conventional finance: conventional banking and insurance; alcohol: production, packaging, processing, sale, distribution, marketing or any other related activity; pork and other non-halal food (BBI-Q8): production, packaging, processing, sale, distribution, marketing or any other related activity; entertainment: casino, gambling, cinema, music, pornography; hotels that do not have a halal certificate (BBI-Q7); tobacco: production or sale. [BBI-C9, BBI-C10, BBI-C11, BBI-C12, BBI-C13, BBI-C14, BBI-C15, BBI-C16]
- B7 open (BBI-Q5): B7's list, "not definitive, a basic guide"; and B3's "activities prohibited in Islamic economics", which may reach beyond it; interim: the activities of this set that have an id are counted; hotels, non-halal food other than pork, and another activity of the closed vocabulary (the weapons ids, defence, recreational cannabis, excluded advertising, deferred gold and silver) are unscreened on that axis, never passed silently (as FTSEY-Q2).
- B7 open (BBI-Q6): B7's test, osnovna djelatnost (main / core activity); interim: both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; revenue from the activity below that line goes to B3.
- B7 open (BBI-Q7): "hotels that do not have a halal certificate": which certificate, and how a filing shows it; interim: a company whose primary purpose is operating hotels is excluded unless its own filing states that its hotels hold a halal certificate from a named certifier (the burden rule); where only some are certified, BORDERLINE.
- B7 open (BBI-Q8): "other non-halal food": which foods; interim: pork, and other non-halal food, counted on the whole chain (production, packaging, processing, sale, distribution, marketing or any other related activity); meat and poultry and products made with them whose filing states no halal certification (the burden rule); other foods are not counted; revenue below the core-business line goes to B3.
- bbi-sase has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (bbi-sase)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 33.333% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (BBI-Q1): operating_lease, lease_unspecified | total_assets | exclude |
| B2 | interest-bearing assets | < 33.333% | cash_non_earning, cash_islamic_account, deposits_islamic, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, loans_and_notes_receivable; open (BBI-Q2): lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables | total_assets | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_pork, rev_gambling, rev_tobacco, rev_adult_entertainment, rev_cinema_film, rev_music, rev_insurance_conventional, rev_food_species, rev_lending_high_cost, rev_late_charges, gain_noncompliant_derivatives, fx_forward_income, income_other_unexplained; interest income counted | revenue_readings | exclude |
| B10 | receivables and cash | < 50% | receivables, cash_non_earning, cash_islamic_account, deposits_islamic, deposits_interest_bearing; open (BBI-Q11): loans_and_notes_receivable, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables | total_assets | exclude |

bbi-sase has no illiquid floor test

- B1 sources: BBI-C1, BBI-C2, BBI-C29
  - financial liabilities on which the company pays interest, over total assets; islamic financing and sukuk issued pay no interest and are out
  - no averaging; statements per BBI-Q9
- B2 sources: BBI-C3, BBI-C4
  - the sum of cash and interest-bearing items: all cash is counted, Islamic accounts included, since the text counts cash whole
  - no averaging
- B3 sources: BBI-C7, BBI-C8
  - income from activities prohibited in Islamic economics, over the company's total income; revenue from a B7 activity below the core-business line counts here
  - interest income counted by caution (BBI-Q4): each B3 line prints `interest income counted (BBI-Q4)`
  - the Bosnian says ukupnog prihoda (total revenue), BBI's English says total income: both readings (BBI-Q3)
  - "activities that are prohibited" counts every B3 classification line and the B7 activity lines the set names (food not slaughtered by the rules, high-cost lending), and unexplained income, never drops them (fail closed)
- B10 sources: BBI-C5, BBI-C6
  - cash and receivables over total assets; no averaging; trade receivables counted

```
READINGS:  B1: while BBI-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
           B1: while BBI-Q1 is OPEN, loans, bonds, convertibles, hybrid and finance_lease counted; operating_lease and lease_unspecified computed in and out, decided only where both agree (as SPSH-Q1); islamic_financing and sukuk_issued out
           B2: while BBI-Q2 is OPEN, its open lines are both readings: lease_receivable lines counted and not counted, decided only where both agree
           B2: while BBI-Q2 is OPEN, all cash counted (cash_non_earning, cash_islamic_account and deposits_islamic included), plus deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities and loans_and_notes_receivable; lease_receivable lines computed in and out, decided only where both agree
           B3: while BBI-Q3 is OPEN, total revenue, and total revenue plus other income, decided only where both agree (as FTSEIR-Q1)
           B3: while BBI-Q4 is OPEN, counted (rev_interest) by caution (T4) and by the burden rule: conventional finance is the first activity the text names
```

## Instrument and conduct rules (bbi-sase)
- no investor-conduct rule is stated as a value; a note: the holder should object at the shareholders' meeting to practices Islam prohibits, and one outvoted is not responsible for them (printed in the description, never tested). [BBI-C27]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (bbi-sase)
- label: purification · attribution: revenue_share
- base: dividends received × the company's prohibited-income share of total income for the year before the dividend; also dividends plus realised gains × that share, the larger owed (BBI-Q10); the text says "at least", so the figure is a floor
- who owes: the shareholder
- gains: not stated: computed both ways (BBI-Q10)
- sources: BBI-C24, BBI-C25, BBI-C26
- a fund held: N/A·NOT SOURCED. the page states no rule for a fund held. URL tried: https://bbi.ba/pravna-lica/investicije/bbi-sase-lista-kompanija/
- B5 is this set's own: it is never filled from another set.

## Drift and grace (bbi-sase)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: BBI-C18

## Undefined terms (bbi-sase)
```
DETERMINATION HIERARCHY   bbi-sase@0.1.0
  T1  BBI's own page, BBI-SASE lista kompanija (Bosnian governs; BBI's English version beside it), as modified December 2025 — the standard
  T2  BBI's 2016 brief, Ukratko o metodologiji: the same ten lines — confirms the page's lines are unchanged since the index's launch
  T2  SASE's UP-027 edition 1.2, the index's own rule (applied 2026-07-01), not carried as blocks — names the edition of the index the list feeds
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the BBI-SASE criteria, or the Shariah Board's own ruling on a term
```
```
BBI-Q1  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
    cites:    BBI-C1
BBI-Q2  B2 open lines: lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables (also B2)
    status:   OPEN
    interim:  both readings: lease_receivable lines counted and not counted, decided only where both agree
    cites:    BBI-C3
BBI-Q3  B3 B3's and B5's denominator: ukupnog prihoda, "total income" in BBI's English
    status:   OPEN
    interim:  total revenue, and total revenue plus other income, decided only where both agree (as FTSEIR-Q1)
    cites:    BBI-C7, BBI-C8
BBI-Q4  B3 B3's numerator: whether a non-financial company's interest income counts
    status:   OPEN
    interim:  counted (rev_interest) by caution (T4) and by the burden rule: conventional finance is the first activity the text names
    cites:    BBI-C7, BBI-C11
BBI-Q5  B7 B7's list, "not definitive, a basic guide"; and B3's "activities prohibited in Islamic economics", which may reach beyond it
    status:   OPEN
    interim:  the activities of this set that have an id are counted; hotels, non-halal food other than pork, and another activity of the closed vocabulary (the weapons ids, defence, recreational cannabis, excluded advertising, deferred gold and silver) are unscreened on that axis, never passed silently (as FTSEY-Q2)
    cites:    BBI-C16
BBI-Q6  B7 B7's test, osnovna djelatnost (main / core activity)
    status:   OPEN
    interim:  both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; revenue from the activity below that line goes to B3
    cites:    BBI-C9, BBI-C10
BBI-Q7  B7 "hotels that do not have a halal certificate": which certificate, and how a filing shows it
    status:   OPEN
    interim:  a company whose primary purpose is operating hotels is excluded unless its own filing states that its hotels hold a halal certificate from a named certifier (the burden rule); where only some are certified, BORDERLINE
    cites:    BBI-C14
BBI-Q8  B7 "other non-halal food": which foods
    status:   OPEN
    interim:  pork, and other non-halal food, counted on the whole chain (production, packaging, processing, sale, distribution, marketing or any other related activity); meat and poultry and products made with them whose filing states no halal certification (the burden rule); other foods are not counted; revenue below the core-business line goes to B3
    cites:    BBI-C13
BBI-Q10  B5 B5's base: "earnings on such shares" and "income from shares": dividends only, or realised gains too
    status:   OPEN
    interim:  dividends received × the company's B3 share for the year before the dividend (the larger where BBI-Q3's readings differ); also dividends plus realised gains × that share; the larger owed (as FTSEY-Q1); the "at least" printed: the figure is a floor
    cites:    BBI-C24, BBI-C26
BBI-Q11  B10 open lines: loans_and_notes_receivable, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables (also B10)
    status:   OPEN
    interim:  both readings: loans_and_notes_receivable, lease_receivable lines and other receivables computed in and out, decided only where both agree
    cites:    BBI-C5
```
<!-- set:bbi-sase@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (bbi-sase)

Read from BBI's list page (Bosnian, with its English version) and its 2016 brief, saved 2026-12-21. The page's Bosnian governs; its English
version says "main activity" and "total income" where the Bosnian says osnovna djelatnost and ukupnog prihoda. The index's own rule,
SASE's UP-027 edition 1.2 (applied 2026-07-01), is cited as the index's edition and is not carried as blocks. A component with no
registry line is an open term, never a silent drop.

**Publisher's scope (`publisher_scope`).** BBI: "These criteria apply only to companies listed on SASE ... cannot be considered as
general criteria". The registry has no `publisher_scope` field yet, so the limit is carried in the header and printed here:
every verdict under this set is the tool's reading applied outside that scope.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | financial liabilities on which the company pays interest | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open `operating_lease`, `lease_unspecified` (BBI-Q1) |
| B2 numerator | the sum of cash and interest-bearing items | all cash, then `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`, `loans_and_notes_receivable` (BBI-Q2) |
| B3 | income from prohibited activities / total income | `rev_*` lines; `revenue_readings` (BBI-Q3, Q4) |
| B7 | the activity list | nine entries on both readings (largest segment, and more than half of revenue) (BBI-Q6); hotels (excluded without a halal certificate) and non-halal food other than pork have no id and are listed unscreened (BBI-Q5, Q7, Q8) |
| B10 | cash and receivables | `receivables` and all cash lines; open receivable kinds (BBI-Q11) |

- **Closest set.** `ftse-yasaar`: the same 33.333%, 33.333% and 50% of total assets. It differs on B3 (`<`, total income), B7 (a
  core-business test; no weapons or cannabis; halal-certified hotels allowed), B5, and B6 (no band).
- **Not carried as new registry ids:** NEW `act_food_non_halal` and `act_hotels` are in the B7 sector text; the engine's closed
  activity vocabulary is unchanged.
