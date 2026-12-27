# === STANDARD === derayah-opportunistic@0.1.0: DERAYAH-OPPORTUNISTIC

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/derayah-opportunistic/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:derayah-opportunistic@0.1.0 BEGIN -->
```
STANDARD:      Derayah Financial, Annex (1) the Shariah standards of a public Saudi equity fund's terms, followed by the fund's Shariah supervisory committee (appointed by its Shariah adviser)
SOURCE:        https://web.derayah.com/wp-content/uploads/2024/08/Derayah-Opportunistic-Saudi-Equity-Fund-TnC-1026-.pdf
PUBLISHED:     2026-09-27 (terms dated 2024-08-12, updated 2026-09-27)
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's terms as served that day; sha256 of each text in citations.json)
SET:           derayah-opportunistic@0.1.0 · edition 2026-09-27 · terms DRYO-Q<n> · authority publisher · framework religious
READ FROM:     the fund's terms https://web.derayah.com/wp-content/uploads/2024/08/Derayah-Opportunistic-Saudi-Equity-Fund-TnC-1026-.pdf, read on 2026-12-21
```

## Exclusions by activity (derayah-opportunistic)
- B7 test: primary_purpose. Excluded: financial services lending or distributing interest-based products: conventional banks, conventional insurers, interest-based lending (Islamic windows excepted, DRYO-Q6); alcohol and tobacco; betting and gambling, casinos and gambling-machine makers and suppliers; pork and non-halal food and drink; biotechnology manipulating, altering or cloning human genes (medical research excepted): no registry line, unscreened on that axis; non-compliant entertainment: cinemas, music, pornography, non-compliant television or radio; any other activity the committee rules out. [DRYO-C7]
- B7 open (DRYO-Q4): B7's "core business"; interim: the core business: the two readings each entry states, decided only where they agree. The 5% limb (more than 5% of annual revenue, cumulatively) applies independently, as its own entry over all of them together; the listed activities that have no id are unscreened on that axis.
- B7 open (DRYO-Q6): the Islamic-window exception ("except Islamic windows"): how a window exempts a conventional lender; interim: an Islamic window does not exempt a conventional bank; its revenue is excluded only from B7's 5% test where the filing separates it (as DRYS-Q8's first half).
- derayah-opportunistic has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (derayah-opportunistic)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified, related_party_debt_interest_bearing, supply_chain_finance_conventional; out: islamic_financing, sukuk_issued; open (DRYO-Q3):  | total_assets | exclude |
| B2 | interest-bearing assets | < 30% | cash_non_earning, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities; out: deposits_islamic | total_assets | exclude |
| B3 | impermissible income | < 5% | rev_interest, gain_noncompliant_derivatives; open (DRYO-Q2): rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_pork, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, rev_music, rev_cinema_film; interest income counted | revenue_readings | exclude |

derayah-opportunistic has no illiquid floor test
derayah-opportunistic has no receivables and cash test

- B1 sources: DRYO-C1, DRYO-C4
  - total conventional debt divided by total assets equal to or above 30% fails: a ratio of exactly 30% fails here, where a line of 'at most 30%' would pass it
  - the latest audited report, period end, no averaging
  - islamic financing and sukuk issued are out
- B2 sources: DRYO-C2, DRYO-C4
  - all cash plus securities bearing prohibited interest, divided by total assets, equal to or above 30% fails: the text's "cash" is unqualified, so non-earning cash is counted
  - the latest audited report, period end
  - a deposit with an Islamic bank is out: it bears no prohibited interest
- B3 sources: DRYO-C3
  - income from investments not compliant with the Shariah equal to or above 5% fails; the text states no denominator (DRYO-Q1): total revenue, and total revenue plus other income, decided only where both agree; the verdict line prints that the text states no denominator
  - the numerator is investment income only on the text's words (DRYO-Q2); no majority test

```
READINGS:  B1: while DRYO-Q3 is OPEN, its open lines are counted: every kind of conventional debt is in the numerator, operating leases and an unspecified lease included (caution, T4)
           B1: while DRYO-Q3 is OPEN, count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `operating_lease`, `lease_unspecified`, related-party interest-bearing debt and conventional supply-chain finance (every kind, conventional); `islamic_financing` and `sukuk_issued` out (as DRYS-Q3)
           B3: while DRYO-Q2 is OPEN, its open lines are both readings: (a) interest income and income from non-compliant investments; (b) that plus revenue from B7's activities below B7's 5% line, counted and not counted, decided only where both agree
           B3: while DRYO-Q1 is OPEN, both readings: total revenue, and total revenue plus other income, decided only where both agree; the verdict line prints that the text states no denominator
           B3: while DRYO-Q2 is OPEN, two readings, decided only where both agree: (a) interest income and income from non-compliant investments; (b) that plus revenue from B7's activities below B7's 5% line
```

## Instrument and conduct rules (derayah-opportunistic)
- no buying or selling shares through futures, options, swaps, preferred shares or derivatives (Annex (1) 3). [DRYO-C8]
- no conventional bonds, preferred shares or interest-rate-based instruments; margin only where the structure is compliant and the committee approves; the fund's cash only in compliant instruments; murabaha, murabaha funds, sukuk and sukuk funds, each compliant and Shariah-supervised. [DRYO-C9]
- share class: common only (by the preferred-share bar, for the fund); short selling: N/A·NOT SOURCED. [DRYO-C8]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (derayah-opportunistic)
- label: purification · attribution: revenue_share
- base: the company's non-compliant income per share x the shares held, summed over every company invested in and paid to charity (Annex (1) 4); tied by the text to no dividend; owed per share held at the period end, gains OPEN (DRYO-Q5)
- who owes: the fund
- gains: not named in the text: printed, the amount OPEN, never zero (DRYO-Q5)
- sources: DRYO-C5
- a fund held: the fund sets aside the non-compliant income in a special account and spends it on charity, by the five steps of the annex [DRYO-C5]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (derayah-opportunistic)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: DRYO-C10, DRYO-C9, DRYO-C6

## Undefined terms (derayah-opportunistic)
```
DETERMINATION HIERARCHY   derayah-opportunistic@0.1.0
  T1  Derayah Financial, Annex (1) 'the Shariah standards' (pp47-49) of a public Saudi equity fund's terms, dated 2024-08-12 and updated 2026-09-27, followed by the fund's Shariah supervisory committee — the standard
  T2  the manager's fund page, which links this terms file only, and the regulator's byte-identical copy at the fund-id link, read 2026-12-21 — shows the text is the fund's current terms; the manager's file name carries '1026', so the currency rests on the page's one terms link and the regulator's copy
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the fund's terms, or the committee's own ruling on a term
```
```
DRYO-Q1  B3 B3's denominator: none stated
    status:   OPEN
    interim:  both readings: total revenue, and total revenue plus other income, decided only where both agree; the verdict line prints that the text states no denominator
    cites:    DRYO-C3
DRYO-Q2  B3 open lines: rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_pork, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, rev_music, rev_cinema_film (also B3)
    status:   OPEN
    interim:  both readings: (a) interest income and income from non-compliant investments; (b) that plus revenue from B7's activities below B7's 5% line, counted and not counted, decided only where both agree
    cites:    DRYO-C3
DRYO-Q3  B1 open lines:  (also B1)
    status:   OPEN
    interim:  counted: every kind of conventional debt is in the numerator, operating leases and an unspecified lease included (caution, T4)
    cites:    DRYO-C1
DRYO-Q4  B7 B7's "core business"
    status:   OPEN
    interim:  the core business: the two readings each entry states, decided only where they agree. The 5% limb (more than 5% of annual revenue, cumulatively) applies independently, as its own entry over all of them together; the listed activities that have no id are unscreened on that axis
    cites:    DRYO-C7
DRYO-Q5  B5 B5 for a holder: days held, and gains
    status:   OPEN
    interim:  the per-share amount owed on the shares held at the period end, gains `OPEN`, labelled `interim` (as DRYS-Q7's B5 half)
    cites:    DRYO-C5
DRYO-Q6  B7 the Islamic-window exception ("except Islamic windows"): how a window exempts a conventional lender
    status:   OPEN
    interim:  an Islamic window does not exempt a conventional bank; its revenue is excluded only from B7's 5% test where the filing separates it (as DRYS-Q8's first half)
    cites:    DRYO-C7
DRYO-Q7  B6 B6: a holding whose compliance changes may have to be disposed of, with no deadline
    status:   OPEN
    interim:  due at once; the verdict line prints the days since the breach was first computed (as ALNM-Q6)
    cites:    DRYO-C10
```
<!-- set:derayah-opportunistic@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (derayah-opportunistic)

Read from one public Saudi equity fund's terms (dated 2024-08-12, updated 2026-09-27), saved 2026-12-21: Annex (1), pages 47-49, with the
risk factors and the appointment of the Shariah adviser (section 25). The controls are one fund's, not a manager-wide standard: another
Derayah fund's terms carry the same three ratio clauses and purification steps with a main-activity-only test (no 5% revenue test), and the
manager's Saudi Equities Fund carries a different screen (`derayah-saudi-equity`). A verdict under them is the tool's reading, never the committee's list.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | total conventional debt / total assets, 30% or more fails | every conventional debt line (DRYO-Q3) |
| B2 | all cash plus securities bearing prohibited interest / total assets, 30% or more fails | `cash_non_earning` and the interest-bearing lines |
| B3 | income from non-compliant investments, 5% or more fails, no denominator | `rev_interest`; revenue two ways (DRYO-Q1); numerator two ways (DRYO-Q2) |
| B5 | income per share x shares held, to charity | `base` (DRYO-Q5); gains OPEN |
| B6 | no deadline; every trade pre-approved; yearly audit | `sale_timing` (DRYO-Q7) |
| B7 | core business or more than 5% of annual revenue, cumulative | nine core-business entries on both readings (largest segment, and more than half of revenue) (DRYO-Q4); the 5% limb over all of them together (`act_all_listed`), where an unread line holds the result; the activities without an id are listed unscreened; an Islamic window does not exempt a bank (DRYO-Q6) |

- **Comparator.** The text says "equal to or above fails": exactly 30% of total assets fails here, where a line of at most 30% would pass. Debt at 31%
  of total assets passes `ftse-yasaar` and `bbi-sase` (under 33.333%) and fails here. Debt 40 on total assets 100 and market capitalisation 200 passes
  `derayah-saudi-equity` (20% of the greater) and fails here (40% of total assets).
- **Unscreened and open:** the biotechnology entry has no registry
  line; B5's gains are OPEN; B3 prints that the text states no denominator.
- **Closest sets.** `derayah-saudi-equity` (same manager, greater-of denominator) and `snb-capital`.
