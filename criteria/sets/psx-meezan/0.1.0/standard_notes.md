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
