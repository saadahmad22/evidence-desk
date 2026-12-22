## Notes: every component the publisher's text names, and where it goes (tkbb-shares)

Read from the saved Standard (Turkish, with TKBB's English translation), the Guide, the purification guide and decision No. 49. A
component with no registry line is an open term, never a silent drop. The cautious interims of TKBB-Q4, Q10 and Q12 stand, so
BORDERLINE prints for many large US filers under this set; taking a narrow reading alone would be a loosening.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | loans other than from participation banks; bonds and other debt instruments except sukuk; interest-bearing related-party debt; accrued interest; conventional supply-chain finance; derivative liabilities | `loans`, `bonds`, `convertibles`, `hybrid`, `related_party_debt_interest_bearing`, `accrued_interest_payable`, `supply_chain_finance_conventional`, `derivative_liabilities` |
| B1 out | leases, finance leases, participation-bank credit, sukuk, CPI-indexed deposits | `finance_lease`, `operating_lease`, `lease_unspecified`, `islamic_financing`, `sukuk_issued` |
| B2 numerator | interest-bearing deposits (FX-protected included), bonds, eurobonds, derivative positions, all crypto-assets, non-participation shares and funds, equity-method investees, finance-sector receivables | `deposits_interest_bearing`, `government_securities`, `commercial_paper`, `debt_securities`, `money_market_funds`, `derivative_assets`, `crypto_assets`, `equity_securities`, `equity_method`, `loans_and_notes_receivable` (TKBB-Q9) |
| B2 out | cheques, cash, demand deposits, participation accounts, sukuk, compliant shares and funds | `cash_non_earning`, `cash_islamic_account`, `deposits_islamic`, `sukuk_held` |
| B3 numerator | interest; retail tobacco; services to non-compliant businesses; rent from them; advertising and brokerage from them; forward-exchange income; crypto income; gains on non-compliant derivatives; unexplained non-sales income | `rev_interest`, `rev_tobacco_retail`, `rev_services_to_noncompliant`, `rev_rent_noncompliant_tenant`, `rev_ads_impermissible_clients`, `fx_forward_income`, `crypto_income`, `gain_noncompliant_derivatives`, `income_other_unexplained` |
| B3 denominator | revenue plus the non-sales captions; the equity-method share only if positive | `total_income` (TKBB-Q2) |
| B7 | the Standard 1.2 list | `sectors`, any tie (TKBB-Q4, Q5, Q10, Q12) |

- **Not computed by the engine.** B7 (any tie), B8 (political support) and B9 (conduct, share class) are stated values with their
  open terms; `evaluate.py` runs the ratio tests B1-B3 (a set with B7 entries cannot meet the all-N/A fixture bar).
- **Currency.** TKBB's standards and guides pages (read 2026-12-21) link one edition of each. The standards page also lists a
  separate standard on income that does not comply with participation-finance principles and its disposal (24 pages); it was not
  read, so no value here rests on it, and whether it reaches a share screen stays open until it is read.
- **Applying it abroad.** TKBB's decision No. 49 (2022-04-21): domestic or foreign makes "bir fark yoktur" ("no difference").
- **BIST recorded inside it.** Borsa İstanbul's rule set (October 2026, §6.8) applies the Standard and the Guide to the BIST
  Participation indices through its KAFIF Committee; it adds procedure, not values (the optional B11 list is not shipped).
- **Closest set.** `psx-meezan`: both divide B1 and B2 by total assets and B3 by revenue plus other income; they differ on the
  comparator (≤ here, < there), the lease lines (out here, in there), B4 (none here), B5 and B6 (stated here) and B7. A lessee with
  large finance leases fails `psx-meezan`'s B1 and passes here.
