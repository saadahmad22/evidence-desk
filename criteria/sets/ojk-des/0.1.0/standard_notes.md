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
