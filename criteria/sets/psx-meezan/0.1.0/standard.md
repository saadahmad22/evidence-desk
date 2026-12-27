# === STANDARD === psx-meezan@0.1.0: PSX All Shares Islamic Index of Pakistan (with Meezan)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/psx-meezan/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:psx-meezan@0.1.0 BEGIN -->
```
STANDARD:      Pakistan Stock Exchange, All Shares Islamic Index of Pakistan (developed with Meezan Bank), screening text of the brochure dated 2026-06-03, with notice PSX/N-244 of 2026-02-26
SOURCE:        https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf
PUBLISHED:     brochure 2026-06-03; notice 2026-02-26
VERIFIED:      2026-12-21 (every value quoted from the publisher's PDFs as served that day; sha256 of each text in citations.json)
SET:           psx-meezan@0.1.0 · edition brochure-2026-06+N-244-2026-02 · terms PSX-Q<n> · authority publisher · framework religious
READ FROM:     the brochure at https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf and notice N-244 at https://dps.psx.com.pk/download/attachment/271129-1.pdf, read in full on 2026-12-21
```

## Exclusions by activity (psx-meezan)
- B7 test: main_activity. Excluded: conventional banks, insurance companies and leasing companies (financial services on interest); liquor; pork; haram meat; gambling; tobacco and explosives, excluded on ethical grounds. [PSX-C15, PSX-C16, PSX-C17]
- B7 applied by the engine (from a reading of the annual report): interest-based banking, conventional insurance, alcohol, pork, gambling, tobacco.
- B7 held, never failed, by the engine: meat not shown to be halal, conventional weapons.
- B7 named here, with no activity id, so unscreened: leasing companies and other financial services on interest; haram meat other than pork; explosives other than weapons.
- B7 open (PSX-Q5): "any other impermissible activities as per Shariah": activities the text does not name; interim: a sector the text does not name is unscreened on that axis, never passed.
- B8 counterparty: N/A·NOT SOURCED. the brochure and the notice state no counterparty rule. URL tried: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf ; URL tried: https://dps.psx.com.pk/download/attachment/271129-1.pdf
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (psx-meezan)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 33% | loans, bonds, finance_lease, hybrid | total_assets | exclude |
| B2 | interest-bearing assets | < 33% | deposits_interest_bearing, government_securities, commercial_paper, debt_securities, money_market_funds | total_assets | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_late_charges, rev_impermissible_activity, rev_insurance_conventional; open (PSX-Q1): rev_music; interest income counted | revenue_plus_other_income | exclude |
| B4 | illiquid floor | ≥ 25% | illiquid assets ÷ total assets | total_assets | exclude |
| B4b | price against net liquid assets per share (criterion 6) | ≥ | net liquid assets per share; formula: total_assets_less_non_liquid_less_liabilities | per share | exclude |

psx-meezan has no receivables and cash test

- B1 sources: PSX-C2, PSX-C3, PSX-C4, PSX-C1, PSX-C18
  - < 33% of total assets from the November 2026 re-composition (June 2026 accounts); < 37% for every re-composition before it; the brochure still prints 37%, the later dated notice governs
  - hire purchase counts as a finance lease; preference shares issued are hybrid
  - re-composed semi-annually on 31 December and 30 June accounts (1.5)
- B2 sources: PSX-C5, PSX-C6, PSX-C7
  - conventional mutual funds and money market instruments, interest-bearing bank deposits, bonds, PIBs, T-Bills, CoDs and the like count; non-earning cash does not appear on the list
  - derivatives and investments in companies declared non-compliant also count: not yet computable (PSX-Q3)
- B3 sources: PSX-C8, PSX-C9, PSX-C10
  - interest, a late-payment penalty in a credit sale, insurance claim reimbursement from a conventional insurer, and income from gambling, casinos, addictive drugs and alcohol count
  - gharar-based (derivative) income and dividend income from non-compliant businesses or companies also count: not yet computable (PSX-Q6)
- B4 sources: PSX-C11, PSX-C12, PSX-C13, PSX-C14
  - the heading prints ">25%" and the sentence says "at least 25%": the sentence is carried (>=)
  - net liquid assets per share = (total assets - illiquid assets - long term liabilities - current liabilities) ÷ shares outstanding
  - at exactly 25% the sentence's >= passes where the heading's > would not: the looser reading, carried as the design's choice (design/criteria-detail.md, B4 row)

```
READINGS:  B1: while PSX-Q2 is OPEN, counted when the filing shows interest on them, never dropped
           B2: while PSX-Q3 is OPEN, unscreened on that axis (the template's default interim); the other lines stand
           B3: while PSX-Q1 is OPEN, its open lines are both readings
           B3: while PSX-Q6 is OPEN, unscreened on that axis (the template's default interim); the other lines stand
           B4: while PSX-Q4 is OPEN, the operator's supplied illiquid figure stands; a line the list does not name is not added to it
```

## Instrument and conduct rules (psx-meezan)
- B9 conduct: N/A·NOT SOURCED. the brochure and the notice are index texts and state no conduct rule for a holder. URL tried: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf ; URL tried: https://dps.psx.com.pk/download/attachment/271129-1.pdf
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (psx-meezan)
- B5 purification: N/A·NOT SOURCED. the brochure and the notice are index texts and state no purification rule for a holder. URL tried: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf ; URL tried: https://dps.psx.com.pk/download/attachment/271129-1.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (psx-meezan)
- B6 drift and grace: N/A·NOT SOURCED. the brochure and the notice state no drift, buffer or sale-timing rule for a holder. URL tried: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf ; URL tried: https://dps.psx.com.pk/download/attachment/271129-1.pdf

## Undefined terms (psx-meezan)
```
DETERMINATION HIERARCHY   psx-meezan@0.1.0
  T1  PSX's own brochure text, as amended by its later dated notice — the standard
  T2  PSX notice PSX/N-244 of 2026-02-26 (SECP approval of 2026-02-20) — the later dated text governs where it differs from the brochure
  T3  a T3 source of DIC's hierarchy (the Deobandi/Hanafi lineage's index text) — the set is labelled a T3 source and never extends DIC
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  a later PSX notice or brochure
```
```
PSX-Q1  B3 open lines: rev_music
    status:   OPEN
    interim:  both readings
    cites:    PSX-C10
PSX-Q2  B1 the debt list ends "etc.": instruments it does not name
    status:   OPEN
    interim:  counted when the filing shows interest on them, never dropped
    cites:    PSX-C4
PSX-Q3  B2 investments in companies declared Shariah non-compliant, derivatives, and conventional mutual funds other than money-market funds: no registry line carries them yet
    status:   OPEN
    interim:  unscreened on that axis (the template's default interim); the other lines stand
    cites:    PSX-C7, PSX-C6
PSX-Q4  B4 the illiquid list ends "etc.": assets it does not name
    status:   OPEN
    interim:  the operator's supplied illiquid figure stands; a line the list does not name is not added to it
    cites:    PSX-C12
PSX-Q5  B7 "any other impermissible activities as per Shariah": activities the text does not name
    status:   OPEN
    interim:  a sector the text does not name is unscreened on that axis, never passed
    cites:    PSX-C17
PSX-Q6  B3 gharar-based (derivative) income and dividend income from businesses or companies declared Shariah non-compliant: no registry line carries them yet
    status:   OPEN
    interim:  unscreened on that axis (the template's default interim); the other lines stand
    cites:    PSX-C10
```
<!-- set:psx-meezan@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (psx-meezan)

Read from the saved brochure (criteria 2 to 6) and notice N-244. A component with no registry line is an open term, never a
silent drop. "etc." at the end of a list is its own open term.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | Conventional Bank Loans; Commercial Paper (issued) | `loans` |
| B1 numerator | Bonds; TFCs | `bonds` |
| B1 numerator | Finance Lease; Hire Purchase | `finance_lease` |
| B1 numerator | issuing preference shares | `hybrid` |
| B1 numerator | "etc." | open term PSX-Q2 |
| B1 denominator | total assets | `total_assets` |
| B2 numerator | interest bearing bank deposits; CoDs; CoIs | `deposits_interest_bearing` |
| B2 numerator | PIBs; FIB; T-Bills; DSCs; NSS | `government_securities` |
| B2 numerator | Commercial Paper (held) | `commercial_paper` |
| B2 numerator | Bonds; TFCs (held) | `debt_securities` |
| B2 numerator | conventional money market instruments and funds | `money_market_funds` |
| B2 numerator | conventional mutual funds other than money-market funds | open term PSX-Q3 |
| B2 numerator | derivatives | open term PSX-Q3 |
| B2 numerator | investments in companies declared Shariah non-compliant | open term PSX-Q3 |
| B2 denominator | total assets | `total_assets` |
| B3 numerator | income from interest based transactions | `rev_interest` |
| B3 numerator | any penalty charged on late payment in credit sale | `rev_late_charges` |
| B3 numerator | insurance claim reimbursement from a conventional insurance company | `rev_insurance_conventional` |
| B3 numerator | income from gambling, casinos, addictive drugs, alcohol | `rev_impermissible_activity` |
| B3 numerator | income from Gharar based transactions i.e. derivatives | open term PSX-Q6 |
| B3 numerator | dividend income from above mentioned businesses or companies declared Shariah non-compliant | open term PSX-Q6 |
| B3 numerator | "etc." | open term PSX-Q1 (`rev_music`, both readings) |
| B3 denominator | Gross Revenue plus any other income | `revenue_plus_other_income` |
| B4 numerator | inventory of raw materials, work-in-process, fixed assets (property, plant and equipment), stores and spares, stock in trade | the operator's illiquid-assets figure (no registry lines); "etc." is open term PSX-Q4 |
| B4 denominator | total assets | `total_assets` |
| B4b | total assets, illiquid assets, long term liabilities, current liabilities, shares outstanding | `total_assets`, the illiquid-assets figure, `liabilities`, `shares` |

B4's floor reads "at least 25%" (>=); the heading prints ">25%". At exactly 25% the sentence passes where the heading would
not: the looser reading, carried as the design's choice (`design/criteria-detail.md`, B4 row).
