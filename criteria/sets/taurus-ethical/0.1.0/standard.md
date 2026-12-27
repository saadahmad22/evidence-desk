# === STANDARD === taurus-ethical@0.1.0: Taurus Ethical Fund

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/taurus-ethical/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:taurus-ethical@0.1.0 BEGIN -->
```
STANDARD:      Taurus Asset Management Company Ltd, Scheme Information Document of the Taurus Ethical Fund, Ethical Investment Framework (pp. 41-42)
SOURCE:        https://www.taurusmutualfund.com/sites/default/files/2025-11/SID_Ethical_Fund.pdf
PUBLISHED:     2025-11-28 (the SID); addenda 2026-03-06 and 2026-09-30; the advisor's certificate 2026-07-07
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's SID as served that day; sha256 in citations.json; the certificate holds no text layer)
SET:           taurus-ethical@0.1.0 · edition 2025-11-28+add13-2026-03-06+add06-2026-09-30+cert-2026-07-07 · terms TAUR-Q<n> · authority publisher · framework religious
READ FROM:     the SID https://www.taurusmutualfund.com/sites/default/files/2025-11/SID_Ethical_Fund.pdf, the BSE 500 Shariah methodology https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf and the certificate https://www.taurusmutualfund.com/sites/default/files/2026-07/Taurus_Shariah_Audit_Certificate_2025_26_0.pdf, read on 2026-12-21
```

## Exclusions by activity (taurus-ethical)
- B7 test: any_tie. Excluded: alcohol; gambling; tobacco; vulgar entertainment; film exhibition; media broadcasting and content (music is reached through content); film production and distribution; mainstream or conventional financial service providers; narcotic substances; meat, poultry and leather industries. [TAUR-C4, TAUR-C5, TAUR-C6]
- B7 applied by the engine (from a reading of the annual report): alcohol, gambling, tobacco, adult entertainment, cinema and film, music, interest-based banking, conventional insurance, recreational cannabis, pork, meat not shown to be halal.
- B7 any tie counts: a main business in one of them fails; a smaller one is held until the run records whether there is a tie, since a reading of the business section alone cannot show that there is none.
- B7 held, never failed, by the engine: conventional weapons, nuclear weapons, controversial weapons, civilian firearms.
- B7 named here, with no activity id, so unscreened: other conventional financial services (broking, asset management); narcotics other than cannabis; leather; animal products; broadcasting and content other than film, television and music; animation; non-halal food and beverages.
- B7 open (TAUR-Q1): two sets of exclusions in one SID: the framework's income test and the strategy section's Shariah and Jain lists, a sector test; only the strategy lists name animation content providers, non-halal food and beverages, animal products, weapons and 'anything largely harmful to society'; interim: the framework's entries are applied as written (any_tie); the strategy-only entries are computed as primary_purpose entries (two readings), and a company that fails on them alone is BORDERLINE; 'anything largely harmful to society' is reported unscreened on that axis.
- B7 open (TAUR-Q6): B7's scope words: 'vulgar entertainment' and 'media broadcasting and content' have no edges; 'narcotic substances' may or may not reach licensed medicines; for meat, poultry and leather the links of the chain are not said; 'conventional financial service providers' leaves out Islamic ones; interim: each name is mapped to the closest activity id; every link of the chain where the filing shows revenue from the activity; revenue shown with no segment figures prints OPEN; licensed medical narcotics computed in and out, decided only where both agree; a segment that lends, insures, brokers or manages assets conventionally counts; treasury interest does not (it is B3's), nor a provider whose own filing carries a Shariah board's report on all its operations.
- taurus-ethical has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (taurus-ethical)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 25% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (TAUR-Q2): operating_lease, lease_unspecified | total_assets | exclude |
| B3 | impermissible income | ≤ 4% | rev_interest; open (TAUR-Q3): rev_late_charges; interest income counted | revenue_readings | exclude |

taurus-ethical has no interest-bearing assets test
taurus-ethical has no illiquid floor test
taurus-ethical has no receivables and cash test

- B1 sources: TAUR-C1, TAUR-C3
  - interest-bearing borrowing and debt at most 25% of the company's total assets (Framework 2, p. 42); no window or averaging stated: the latest audited annual consolidated statements, year-end balances (TAUR-Q5)
- B3 sources: TAUR-C2, TAUR-C3, TAUR-C15
  - interest and interest-linked income at most 4% of total income (Framework 2, p. 42); interest only: any income from a B7 activity fails B7 instead; no imputed return, no majority test
  - the framework calls itself 'in line with BSE500 Shariah Index criteria'; the index's methodology reads under 3% of total revenue on all non-permissible revenue, interest included, since 2025-09-19 (under 4% before): the SID's 4% is the index's earlier value, on another numerator and denominator; the SID's value is carried (TAUR-Q10)

```
READINGS:  B1: while TAUR-Q2 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; loans, bonds, convertibles, hybrid (at principal) and finance_lease counted; islamic_financing and sukuk_issued out; deposits_accepted is not a registry line and is not counted
           B1: while TAUR-Q2 is OPEN, both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; loans, bonds, convertibles, hybrid (at principal) and finance_lease counted; islamic_financing and sukuk_issued out
           B1: while TAUR-Q5 is OPEN, the latest audited annual consolidated statements (for a US filer, the latest 10-K): year-end balances for B1, the fiscal year's flows for B3, no averaging; labelled the template's reading
           B3: while TAUR-Q3 is OPEN, its open lines are both readings: rev_late_charges counted and not counted, decided only where both agree; rev_interest, operating and non-operating, gross, always counted; interest-linked income from fixed-income holdings is held under TAUR-Q3's numerator term
           B3: while TAUR-Q3 is OPEN, held, not applied by the engine: interest-linked income from fixed-income holdings (the proposed line rev_interest_bearing_investment_income, which the design computes in and out, decided only where both agree) has no registry line, so a B3 PASS reads BORDERLINE until the line is built; a FAIL stands; rev_late_charges is read in and out (open_lines)
           B3: while TAUR-Q4 is OPEN, both readings: revenue plus other income, and revenue alone, decided only where both agree (as NTASIS-Q4)
           B3: while TAUR-Q10 is OPEN, the SID's stated values govern: B1 agrees in value with the index (25% of total assets); the index's B3 has been under 3% of total revenue on all non-permissible revenue, interest included, since 2025-09-19 (under 4% before); no index value is carried into this set, and index membership is index construction and is not carried
```

## Instrument and conduct rules (taurus-ethical)
- the fund's own rules (p. 20): no short selling or securities lending; no equity derivatives for non-hedging purposes; no securitised debt; hedging and interest-bearing cash are not ruled on (TAUR-Q9). [TAUR-C11, TAUR-C12, TAUR-C13]
- open (TAUR-Q9): B9 rules the current SID does not state: derivatives used for hedging, and interest-bearing cash (the no-interest cash rule was dropped in March 2025); interim: no derivatives; interest-bearing cash off where it can be switched off, and any interest received given away in full; common shares only (caution, T4).
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (taurus-ethical)
- B5 purification: N/A·NOT SOURCED. The advisor's certificate SC/TAMCO/2026/01 (the per-unit rate: the fund's interest income, divided by average units and by 365, times units held and days held, TAUR-Q8) is a two-page scan with no text layer, so no quote of it can be checked; the SID states no purification rule. URL tried: https://www.taurusmutualfund.com/sites/default/files/2026-07/Taurus_Shariah_Audit_Certificate_2025_26_0.pdf ; URL tried: https://www.taurusmutualfund.com/sites/default/files/2025-11/SID_Ethical_Fund.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (taurus-ethical)
- buffer: none: a holding that fails is removed from the portfolio within a stipulated timeframe, which the text does not state (TAUR-Q7)
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: TAUR-C7

## Undefined terms (taurus-ethical)
```
DETERMINATION HIERARCHY   taurus-ethical@0.1.0
  T1  Taurus Asset Management Company Ltd, Scheme Information Document, Taurus Ethical Fund (2025-11-28), Ethical Investment Framework pp. 41-42, with addenda 13/2025-26 (2026-03-06) and 06/2026-27 (2026-09-30), neither changing a block — the standard; the SID governs the KIM, whose risk factors still describe the pre-2025 universe
  T2  the Shariah advisor's certificate SC/TAMCO/2026/01 (2026-07-07), a 2-page scan with no text layer — B5's per-unit rate formula; not quotable, so B5 reads N/A·NOT SOURCED (TAUR-Q8)
  T3  N/A·NOT SOURCED — no tradition is named
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  an addendum that changes the framework, a statement of the exit timeframe, or the advisor's certificate in text form
```
```
TAUR-Q1  B7 two sets of exclusions in one SID: the framework's income test and the strategy section's Shariah and Jain lists, a sector test; only the strategy lists name animation content providers, non-halal food and beverages, animal products, weapons and 'anything largely harmful to society'
    status:   OPEN
    interim:  the framework's entries are applied as written (any_tie); the strategy-only entries are computed as primary_purpose entries (two readings), and a company that fails on them alone is BORDERLINE; 'anything largely harmful to society' is reported unscreened on that axis
    cites:    TAUR-C9, TAUR-C10
TAUR-Q2  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree; loans, bonds, convertibles, hybrid (at principal) and finance_lease counted; islamic_financing and sukuk_issued out; deposits_accepted is not a registry line and is not counted
    cites:    TAUR-C1
TAUR-Q3  B3 open lines: rev_late_charges (also B3)
    status:   OPEN
    interim:  both readings: rev_late_charges counted and not counted, decided only where both agree; rev_interest, operating and non-operating, gross, always counted; interest-linked income from fixed-income holdings is held under TAUR-Q3's numerator term
    cites:    TAUR-C2
TAUR-Q4  B3 'total income', B3's denominator: in Indian accounts a statement line, revenue from operations plus other income
    status:   OPEN
    interim:  both readings: revenue plus other income, and revenue alone, decided only where both agree (as NTASIS-Q4)
    cites:    TAUR-C2
TAUR-Q5  B1 the data basis: which statements, as of when, and whether anything is averaged
    status:   OPEN
    interim:  the latest audited annual consolidated statements (for a US filer, the latest 10-K): year-end balances for B1, the fiscal year's flows for B3, no averaging; labelled the template's reading
    cites:    TAUR-C1, TAUR-C2
TAUR-Q6  B7 B7's scope words: 'vulgar entertainment' and 'media broadcasting and content' have no edges; 'narcotic substances' may or may not reach licensed medicines; for meat, poultry and leather the links of the chain are not said; 'conventional financial service providers' leaves out Islamic ones
    status:   OPEN
    interim:  each name is mapped to the closest activity id; every link of the chain where the filing shows revenue from the activity; revenue shown with no segment figures prints OPEN; licensed medical narcotics computed in and out, decided only where both agree; a segment that lends, insures, brokers or manages assets conventionally counts; treasury interest does not (it is B3's), nor a provider whose own filing carries a Shariah board's report on all its operations
    cites:    TAUR-C4, TAUR-C6
TAUR-Q7  B6 B6's exit timeframe ('stipulated timeframe', p. 42; 'prescribed time limit', p. 22)
    status:   OPEN
    interim:  FAIL at the first failing screen, with no buffer; the line prints 'exit timeframe not stated by the set'; what a sale owes: N/A·NOT SOURCED
    cites:    TAUR-C7
TAUR-Q9  B9 B9 rules the current SID does not state: derivatives used for hedging, and interest-bearing cash (the no-interest cash rule was dropped in March 2025)
    status:   OPEN
    interim:  no derivatives; interest-bearing cash off where it can be switched off, and any interest received given away in full; common shares only (caution, T4)
    cites:    TAUR-C12
TAUR-Q10  B3 the label 'in line with BSE500 Shariah Index criteria' (p. 42), and the KIM's stale statement that the fund invests only in the BSE 500 Shariah compliant universe
    status:   OPEN
    interim:  the SID's stated values govern: B1 agrees in value with the index (25% of total assets); the index's B3 has been under 3% of total revenue on all non-permissible revenue, interest included, since 2025-09-19 (under 4% before); no index value is carried into this set, and index membership is index construction and is not carried
    cites:    TAUR-C14, TAUR-C15, TAUR-C3
```
<!-- set:taurus-ethical@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (taurus-ethical)

Read from the Scheme Information Document of 2025-11-28 (both of the publisher's links serve the same text) and the BSE 500 Shariah methodology, saved
2026-12-21; none of these sources existed in the design's hash list (NO_DESIGN), so every quote was read from the saved text. Addenda 13/2025-26 and
06/2026-27 change the scheme's features, not a block. **The advisor's certificate is a two-page image-only scan** (no text layer): B5's per-unit
rate formula (TAUR-Q8) rests on it and cannot be quoted, so B5 reads N/A·NOT SOURCED. The framework's two financial screens are a closed list; B2,
B4, B8, B10 and B11 are absent.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | interest-bearing borrowing and debt at most 25% of total assets | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (TAUR-Q2); basis (TAUR-Q5) |
| B3 | interest and interest-linked income at most 4% of total income | `rev_interest`; open `rev_late_charges` (TAUR-Q3); denominator (TAUR-Q4); the BSE label (TAUR-Q10) |
| B5 | per-unit rate from the advisor's certificate | not sourced (TAUR-Q8) |
| B6 | removed within a stipulated timeframe | `sale_timing` (TAUR-Q7) |
| B7 | ten exclusions, any income from them | `sectors` (TAUR-Q1, Q6) |
| B9 | no short selling or lending, no non-hedging derivatives, no securitised debt | `rules` (TAUR-Q9) |

- **Not built, named open (a registry need).** `rev_interest_bearing_investment_income` (dividends and gains on debt funds and debt securities,
  TAUR-Q3) and `deposits_accepted` (TAUR-Q2) are not registry lines; the first is held under B3's TAUR-Q3 numerator term (a B3 PASS reads BORDERLINE), the second is not counted.
- **The label against the index.** The framework says "in line with BSE500 Shariah Index criteria". The index's own methodology (August 2026) reads
  under 3% of total revenue since 2025-09-19, under 4% before: the SID's 4% is the earlier value, and the SID governs (TAUR-Q10).
- **Closest set.** No held set uses a 25% debt ceiling on total assets with a 4% interest-only income test and a zero-tolerance activity list.
