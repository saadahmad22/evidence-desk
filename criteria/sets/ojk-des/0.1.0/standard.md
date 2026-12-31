# === STANDARD === ojk-des@0.1.0: Otoritas Jasa Keuangan (Indonesia), POJK 8/2025

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ojk-des/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ojk-des@0.1.0 BEGIN -->
```
STANDARD:      OJK, POJK 8/2025 on the Sharia Securities List and the Foreign Sharia Securities List, Article 2(1) b, with PADK 40/PADK.04/2025
SOURCE:        https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf
PUBLISHED:     2025-04-25 (POJK 8/2025 promulgated); 2025-12-11 (PADK 40)
VERIFIED:      2026-12-30 (every quote from the saved copies of OJK's files; sha256 in citations.json)
SET:           ojk-des@0.1.0 · edition 2025-04+padk40-2025-12 · terms OJK-Q<n> · authority publisher · framework religious
READ FROM:     POJK 8/2025 https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf and PADK 40 https://ojk.go.id/id/regulasi/Documents/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES/PADK%2040-PADK04-2025%20Pedoman%20Penyampaian%20Informasi%20oleh%20Emiten%20atau%20Perusahaan%20Publik%20dalam%20rangka%20Penyusunan%20DES%20dan%20Pedoman%20Bagi%20Pihak%20Penerbitan%20DES.pdf, read on 2026-12-30
```

## Exclusions by activity (ojk-des)
- B7 test: primary_purpose. Excluded: gambling; usurious financial services; gharar or maisir risk trading (conventional insurance); alcoholic drink; pork; meat not slaughtered by Sharia; pornography and prohibited entertainment; cigarettes. [OJK-C26, OJK-C27, OJK-C28, OJK-C44, OJK-C29, OJK-C30, OJK-C31, OJK-C32, OJK-C33, OJK-C34, OJK-C35]
- B7 applied by the engine (from a reading of the annual report): gambling, interest-based banking, conventional insurance, alcohol, pork, adult entertainment, tobacco.
- B7 held, never failed, by the engine: meat not shown to be halal.
- B7 named here, with no activity id, so unscreened: any other activity DSN-MUI determines (Pasal 3 e), its determinations not fetched; other goods or services haram or damaging to morals that the text does not name (Pasal 3 d).
- B7 open (OJK-Q2): the activity test: stated in the articles and carried out; interim: both readings (§C5): (a) fails where a reported segment or a described line of business is in the activity; (b) fails only where it is the largest segment; decided only where both agree. Revenue from it below that line goes to B3.
- B7 open (OJK-Q8): meat not shown to be slaughtered by Sharia; interim: both readings (§C5): the text names it, and the text does not (a filing seldom shows how meat was slaughtered); its main business can hold a company here, never fail it.
- ojk-des has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ojk-des)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 45% | loans, bonds, convertibles, hybrid, finance_lease, accrued_interest_payable, related_party_debt_interest_bearing, supply_chain_finance_conventional, derivative_liabilities; out: islamic_financing, sukuk_issued, operating_lease; open (OJK-Q3): lease_unspecified | total_assets | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_pork, rev_alcohol, rev_tobacco, rev_tobacco_retail, rev_gambling, rev_adult_entertainment, rev_insurance_conventional, rev_lending_high_cost, rev_impermissible_activity, rev_services_to_noncompliant, rev_rent_noncompliant_tenant, rev_ads_impermissible_clients, rev_advertising_excluded, gain_noncompliant_derivatives, fx_forward_income; open (OJK-Q9): rev_meat_slaughter_unstated, income_other_unexplained, rev_cannabis_recreational; interest income counted | revenue_plus_other_income | exclude |

ojk-des has no interest-bearing assets test
ojk-des has no illiquid floor test
ojk-des has no receivables and cash test

- B1 sources: OJK-C1, OJK-C2, OJK-C4, OJK-C3, OJK-C5, OJK-C6, OJK-C7, OJK-C8, OJK-C9, OJK-C10, OJK-C11, OJK-C12, OJK-C13, OJK-C14
  - total interest-based debt at most 45% of total assets, current-period amounts, no averaging: the value in force on 2026-12-30 (OJK-Q1)
  - scheduled: at most 33%, in stages OJK is to set, within 10 years of promulgation (so by 2035-04-25); OJK may set other ratios (Pasal 2(3)); the engine prints no second line for it
  - lines are PADK 40's, each net of its Sharia part; derivative liabilities at their XBRL value; a share-based liability from restructuring interest-bearing debt is keyed as `loans`, an ESOP's is not counted
- B3 sources: OJK-C15, OJK-C16, OJK-C17, OJK-C18, OJK-C19, OJK-C20, OJK-C21, OJK-C22, OJK-C23, OJK-C24, OJK-C25
  - interest income and other non-halal income at most 5% of operating revenue plus other income, in force from 2026-04-25 (Pasal 34); before that the repealed POJK 35/2017 ceiling was 10%
  - gains on non-Sharia securities, and dividends and equity-method profit from non-compliant entities, are keyed as `rev_impermissible_activity`
  - all interest income counts (OJK-Q5); revenue from non-compliant customers is what the filing discloses (OJK-Q4)

```
READINGS:  B1: while OJK-Q3 is OPEN, its open lines are counted: lease_unspecified, a lease the filing does not class, is counted by caution (T4); finance_lease is in and operating_lease out on the filing's own classification
           B1: while OJK-Q1 is OPEN, the stated value is applied literally: at most 45%, revisable when OJK states a stage below 45%; the scheduled 33% is information, never the verdict
           B1: while OJK-Q3 is OPEN, counted: finance_lease in and operating_lease out on the filing's classification; lease_unspecified counted by caution (T4)
           B3: while OJK-Q9 is OPEN, its open lines are both readings: rev_meat_slaughter_unstated, income_other_unexplained and rev_cannabis_recreational counted and not counted, decided only where both agree
           B3: while OJK-Q4 is OPEN, what the filing discloses (named major customers, segment revenue from financial-services clients) is counted under rev_services_to_noncompliant or rev_rent_noncompliant_tenant; where it discloses nothing the line is OPEN, never zero without saying so
           B3: while OJK-Q5 is OPEN, counted: all of rev_interest, no deduction (caution)
           B3: while OJK-Q9 is OPEN, both readings: rev_meat_slaughter_unstated, income_other_unexplained and rev_cannabis_recreational counted and not counted, decided only where both agree
```

## Instrument and conduct rules (ojk-des)
- the issuer's own transactions are not contrary to Sharia principles (fake offers or demand, sales without delivery, selling what is not owned, insider trading, interest-based margin, hoarding, bribery, deceit): a note, never a value, not tested from filings (OJK-Q6). [OJK-C36, OJK-C37]
- the investor's own conduct and share class (common shares only): N/A·NOT SOURCED, they rest on DSN-MUI fatwas the regulation refers to and this set did not read. [OJK-C38]
- open (OJK-Q6): the issuer-transaction condition, for which OJK's own form has no field; interim: a note, never a value; not tested from filings.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ojk-des)
- B5 purification: N/A·NOT SOURCED. POJK 8/2025 and PADK 40 state no purification rule. The design rests a duty to cleanse (OJK-Q7) on DSN-MUI fatwa 135, whose text was not fetched: no duty, base, payer or amount is carried. URL tried: https://ojk.go.id/id/regulasi/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri.aspx ; URL tried: https://ojk.go.id/id/regulasi/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES.aspx ; URL tried: https://www.idx.id/media/4lamitpn/135-saham.pdf (not fetched)
- B5 is this set's own: it is never filled from another set.

## Drift and grace (ojk-des)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED: what a holder of a removed share owes is not stated. []
- sources: OJK-C39, OJK-C40

## Undefined terms (ojk-des)
```
DETERMINATION HIERARCHY   ojk-des@0.1.0
  T1  OJK, POJK 8/2025 (Indonesian text), enacted 2025-04-10, promulgated and in force 2025-04-25 — the standard
  T2  PADK 40/PADK.04/2025 (2025-12-11), the implementing guideline that defines both ratios line by line — which lines each ratio holds
  T3  N/A·NOT SOURCED (DSN-MUI fatwas 135/2020 and 40/2003: not fetched) — nothing is read from them
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  an OJK circular stating a stage below 45%, or an instrument amending POJK 8/2025 or PADK 40
```
```
OJK-Q1  B1 the stages from 45% to 33%: only the end value and the deadline are fixed
    status:   OPEN
    interim:  the stated value is applied literally: at most 45%, revisable when OJK states a stage below 45%; the scheduled 33% is information, never the verdict
    cites:    OJK-C2, OJK-C4
OJK-Q2  B7 the activity test: stated in the articles and carried out
    status:   OPEN
    interim:  both readings (§C5): (a) fails where a reported segment or a described line of business is in the activity; (b) fails only where it is the largest segment; decided only where both agree. Revenue from it below that line goes to B3
    cites:    OJK-C35
OJK-Q3  B1 open lines: lease_unspecified (also B1)
    status:   OPEN
    interim:  counted: lease_unspecified, a lease the filing does not class, is counted by caution (T4); finance_lease is in and operating_lease out on the filing's own classification
    cites:    OJK-C13, OJK-C14
OJK-Q4  B3 revenue from customers whose business is not Sharia-compliant: filings rarely split it
    status:   OPEN
    interim:  what the filing discloses (named major customers, segment revenue from financial-services clients) is counted under rev_services_to_noncompliant or rev_rent_noncompliant_tenant; where it discloses nothing the line is OPEN, never zero without saying so
    cites:    OJK-C21
OJK-Q5  B3 the interest-income deductions PADK 40 names and does not define
    status:   OPEN
    interim:  counted: all of rev_interest, no deduction (caution)
    cites:    OJK-C23
OJK-Q6  B9 the issuer-transaction condition, for which OJK's own form has no field
    status:   OPEN
    interim:  a note, never a value; not tested from filings
    cites:    OJK-C36
OJK-Q8  B7 meat not shown to be slaughtered by Sharia
    status:   OPEN
    interim:  both readings (§C5): the text names it, and the text does not (a filing seldom shows how meat was slaughtered); its main business can hold a company here, never fail it
    cites:    OJK-C32
OJK-Q9  B3 open lines: rev_meat_slaughter_unstated, income_other_unexplained, rev_cannabis_recreational (also B3)
    status:   OPEN
    interim:  both readings: rev_meat_slaughter_unstated, income_other_unexplained and rev_cannabis_recreational counted and not counted, decided only where both agree
    cites:    OJK-C32, OJK-C15, OJK-C34
```
<!-- set:ojk-des@0.1.0 END -->

## Notes: every component the text names, and where it goes (ojk-des)

Read 2026-12-30 from OJK's own files: POJK 8/2025 (Indonesian, which governs; OJK's English text is an unofficial translation), its abstract,
FAQ, PADK 40/PADK.04/2025 and OJK's page for PADK 40, which gives it in force from 2025-12-11. OJK's page for POJK 8/2025 opened on 2026-12-30
and gave it in force from 2025-04-25 (its bytes are not among the saved files, so no quote rests on it); a web search found no amendment.
The edition is `2025-04+padk40-2025-12`.

**Transitional values on 2026-12-30.**

| Ratio | In force | Not (yet, or no longer) in force | Clause |
|---|---|---|---|
| income (B3) | at most 5%, from 2026-04-25 | 10% under the repealed POJK 35/2017 | Pasal 34: *"mulai berlaku setelah 1 (satu) tahun terhitung sejak tanggal"* (promulgation, 2025-04-25) |
| debt (B1) | at most 45% | at most 33%, in stages not yet set, by 2035-04-25 at the latest | Pasal 2(2); Pasal 35: *"dalam jangka waktu paling lambat 10 (sepuluh) tahun sejak"* |

`OJK-Q1`: the set tests 45%. A company with debt over 33% and at most 45% of total assets passes today and would fail the scheduled value;
the engine prints no second line for it, so a report says so in words ("OJK's scheduled 33%: would FAIL").

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | bank and non-bank loans, subordinated, notes, medium-term notes | `loans`, `bonds`, `hybrid` |
| B1 | bonds net of sukuk; convertible bonds; accrued interest | `bonds`, `convertibles`, `accrued_interest_payable`; `sukuk_issued` out |
| B1 | related-party and shareholder debt; supply-chain finance and interest-bearing trade payables; derivative liabilities | `related_party_debt_interest_bearing`, `supply_chain_finance_conventional`, `derivative_liabilities` |
| B1 | share-based payment liability from restructuring interest-bearing debt | keyed as `loans`; an ESOP's out |
| B1 | finance lease in, operating lease out, by substance | `finance_lease`; `operating_lease` out; `lease_unspecified` counted (`OJK-Q3`) |
| B3 | pork or blood food, intoxicating drink, cigarettes | `rev_pork`, `rev_alcohol`, `rev_tobacco`, `rev_tobacco_retail` |
| B3 | unlisted shares, bonds, non-Sharia funds, deposits; interest income; dividends and equity-method profit from non-compliant entities; securities gains | `rev_interest`, `rev_impermissible_activity`, `rev_lending_high_cost` |
| B3 | derivative gains | `gain_noncompliant_derivatives`, `fx_forward_income` |
| B3 | advertising for conventional finance, cigarette, liquor or pork clients | `rev_ads_impermissible_clients`, `rev_advertising_excluded` |
| B3 | revenue from non-compliant customers, rent among it; prohibited entertainment | `rev_services_to_noncompliant`, `rev_rent_noncompliant_tenant` (`OJK-Q4`), `rev_adult_entertainment`, `rev_impermissible_activity` |
| B3 | "other non-halal income and gains" | what the filing shows to be non-compliant; `income_other_unexplained`, `rev_cannabis_recreational` and meat revenue read both ways (`OJK-Q9`) |
| B7 | Pasal 3's classes and their examples; cigarettes and prohibited entertainment (PADK Tabel 2) | eight activity entries, read two ways (`OJK-Q2`, `OJK-Q8`) |

- **What rests only on DSN-MUI's fatwas is N/A·NOT SOURCED.** Fatwa 135/DSN-MUI/V/2020 and Fatwa 40/DSN-MUI/X/2003 were not fetched. So the
  set carries no duty to cleanse and no amount (`OJK-Q7`, B5), no common-shares-only rule, no list of prohibited trades for an investor, and
  none of the fatwa's own ceilings. The regulation itself says its Sharia principles are DSN-MUI's fatwas (Pasal 1 angka 2).
- **Not applied: the Emiten Syariah route.** A company whose articles say it follows Sharia principles is listed with no ratio test (Pasal 2(1) a);
  the engine applies the ratios to every company, which is the stricter reading. A US filer almost never has such articles.
- **Route for a foreign share.** OJK's list covers Indonesian-traded securities. A foreign share is listed only by an approved issuer of a foreign
  list (PPDES), which may select for itself on the criteria of Pasal 2 letter b (Pasal 16). This set applies those criteria; it is not that list.
- **Data basis.** The issuer's periodic statements: the 1 June list uses the prior year's annual statements, the 1 December list the current
  year's half-year statements (PADK 40). For a US filer: the 10-K, or the second-quarter 10-Q, the later of the two.
- **Terms.** `OJK-Q1` to `OJK-Q6` as the design states them; `OJK-Q7` is in B5's `searched`; `OJK-Q8` (meat as an activity) and `OJK-Q9` (the three B3 lines) are this package's own.
