# === STANDARD === fcna@0.1.0: the Fiqh Council of North America (FCNA)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/fcna/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read through the public REFERENCE files.

<!-- set:fcna@0.1.0 BEGIN -->
```
STANDARD:      Fiqh Council of North America (FCNA), Council fatwa "What is the Islamic ruling on investing in stocks?"
SOURCE:        https://fiqhcouncil.org/investing-in-stocks/
PUBLISHED:     2024-10-27
VERIFIED:      2026-09-02 (the ruling body diffed line by line against the 2024-12 archive capture: no change)
SET:           fcna@0.1.0 · edition council-fatwa-2024-10-27 · terms FCNA-Q<n> · authority publisher · framework religious
READ FROM:     REFERENCE/fcna_ruleset_2026-09-02.md §1-§2 (R-fcna)
```

## Exclusions by activity (fcna)
- B7 test: main_activity. Excluded: alcohol; gambling; pork products; conventional financial services (bank, insurance); pornography. [FCNA-C4]
- B7 applied by the engine (from a reading of the annual report): alcohol, gambling, pork, interest-based banking, conventional insurance, adult entertainment.
- B7 named here, with no activity id, so unscreened: conventional financial services other than banks and insurers.
- B7 weapons: not named: the Council did not adopt the defence/weapons item an earlier FCNA-hosted article lists.
- B7 open (FCNA-Q4): the list's closing "etc.": sectors the fatwa does not name; interim: a sector the fatwa does not name is unscreened on that axis, never passed.
- B8 counterparty: N/A·NOT SOURCED. REFERENCE/fcna_ruleset_2026-09-02.md §1.8 records no FCNA fatwa on counterparties (defense segments, services to impermissible customers). URL tried: https://fiqhcouncil.org/investing-in-stocks/
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (fcna)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans; open (FCNA-Q2): bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified | market_value | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing; out: cash_non_earning, money_market_funds, government_securities, commercial_paper, debt_securities, loans_and_notes_receivable; silent filing: not stated by the fatwa | market_value | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity; interest income counted | total_revenue | exclude |

fcna has no illiquid floor test
fcna has no receivables and cash test

- B1 sources: FCNA-C1, FCNA-C8
  - numerators from the latest available financial statements
- B2 sources: FCNA-C2, FCNA-C8; rulings: deposits
- B3 sources: FCNA-C3
  - the fatwa says total revenue; an FCNA-hosted article (not a Council ruling) says total income: the fatwa governs

```
READINGS:  B1: while FCNA-Q2 is OPEN, its open lines are both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
           B1: while FCNA-Q1 is OPEN, compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add)
           B2: while FCNA-Q1 is OPEN, as B1
```

## Instrument and conduct rules (fcna)
- common shares only, not preferred shares. [FCNA-C5, FCNA-C12]
- spot trading of the actual shares only: no CFDs, margin trading, short selling, futures, forwards, options or other derivatives. [FCNA-C6]
- no lending or leasing shares for a fee. [FCNA-C9]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (fcna)
- label: purification · attribution: revenue_share
- base: the company's unlawful revenue per share, prorated by the days the share was owned in the financial period
- who owes: whoever owned the share at any time during the financial period
- gains: N/A·NOT SOURCED. REFERENCE/fcna_ruleset_2026-09-02.md §1.0: the fatwa does not raise a capital-gains purification rule
- sources: FCNA-C7
- a fund held: N/A·NOT SOURCED. the fatwa covers shares held directly; REFERENCE/fcna_ruleset_2026-09-02.md §4.4 is a checklist question, not a Council rule. URL tried: https://fiqhcouncil.org/investing-in-stocks/
- B5 is this set's own: it is never filled from another set.

## Drift and grace (fcna)
- fcna has no drift and grace test.

## Undefined terms (fcna)
```
DETERMINATION HIERARCHY   fcna@0.1.0
  T1  the Council fatwa of 2024-10-27, its Opinion section only — the standard
  T2  what the fatwa cites: AAOIFI, whose exception it describes but does not incorporate; the International Islamic Fiqh Academy and the Islamic Fiqh Council of the Muslim World League, for the default prohibition — used where T1 leaves the term open; never read as FCNA's own ruling
  T3  N/A·NOT SOURCED — no tradition or named authors are declared by the fatwa
  T4  caution — only where T1 and T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a Council fatwa that rules on the term: the determination is then struck, and kept for the record
```
```
FCNA-Q1  B1 "market value": no window and no measurement date (also B2)
    status:   OPEN
    interim:  compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add)
    cites:    FCNA-C1, FCNA-C8
FCNA-Q2  B1 open lines: bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified
    status:   OPEN
    interim:  both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
    cites:    FCNA-C1
FCNA-Q4  B7 the list's closing "etc.": sectors the fatwa does not name
    status:   OPEN
    interim:  a sector the fatwa does not name is unscreened on that axis, never passed
    cites:    FCNA-C4
```
DETERMINED (rulings/, each with its tier and what would revise it): deposits
<!-- set:fcna@0.1.0 END -->
