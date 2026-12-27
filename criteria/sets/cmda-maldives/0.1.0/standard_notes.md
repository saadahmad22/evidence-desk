## Notes: every component the publisher's text names, and where it goes (cmda-maldives)

Read from the saved English text of Regulation No. 2013/R-55 (sections 4, 5, 6, 7, 8). A component with no registry line is an open
term, never a silent drop. The regulation applies to companies listed, or seeking a listing, on the Maldives exchange that apply and
pay the Authority's fee (s.9); the Authority publishes the results (s.10). A verdict on a US filer is the tool's reading of the
criteria: label "a regulator's screen (Maldives); never CMDA's classification".

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | "interest bearing debts" (none listed) | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; `lease_unspecified` open (CMDA-Q2) |
| B1 denominator | "total tangible assets" | `total_tangible_assets` = total assets less goodwill and other intangibles (CMDA-Q3) |
| B2 numerator | interest bearing account receivables | `loans_and_notes_receivable`, `captive_finance_loans`, `mixed_financing_receivables` |
| B2 numerator | interest bearing securities | `government_securities`, `commercial_paper`, `debt_securities` |
| B2 numerator | deposits, money-market funds, cash equivalents (not named) | open lines `deposits_interest_bearing`, `money_market_funds` (CMDA-Q4) |
| B2 denominator | total assets | `total_assets` |
| B3 numerator | revenue from business with an s.4(a) element | `rev_interest` (CMDA-Q5), `rev_gambling`, `rev_alcohol`, `rev_pork`, `rev_impermissible_activity` |
| B3 denominator | "total revenue" (English); "total income" (Dhivehi) | `revenue_readings` (CMDA-Q6) |
| B7 | riba-based financial services; gambling; non-halal products or related products; any other activity deemed non-permissible | four entries on both readings (largest segment, and more than half of revenue): `act_banking_interest`, `act_gambling`, `act_pork`, `act_alcohol` (CMDA-Q7); `act_food_non_halal` has no id yet and is listed unscreened with the open clause (CMDA-Q8) |
| B5 | the non-compliant revenue goes to charity under an accepted plan (s.5(b)); a tainted-income account (s.8) | the issuer's duty; a holder's rule is `N/A·NOT SOURCED` (CMDA-Q10) |

The criteria of s.4 and s.5 are a closed list: there is no illiquid-assets floor, counterparty rule, conduct rule or
receivables-and-cash ratio (B4, B8, B9, B10 stated absent). Conclusions and limits:

- **Dhivehi version.** The English and the Dhivehi (gazetted) versions are read to agree on every value, and neither is stated to
  prevail. Four clauses read differently (the reach of the ratio tests; the catch-all activity; B3's "income (sales)" over "total
  income"; whether the issuer's charity plan is a condition of compliance), each an open term whose interim holds under both. The
  Dhivehi is not machine-verified here: its quotes are not in citations.json, and a fluent reader confirms them at §8.3 step 4.
- **Currency.** The regulation's page and the Authority's list of regulations (read 2026-12-21) show 2013/R-55 as the original
  text with no amendment, consolidation or cancellation. The Council's own instruments (R-63/2020, amended by 2023/R-126) govern the
  Council only; its two published rulings are on sukuk; none of the Authority's guidelines is a screening text.
- **Engine reading of the open terms.** `evaluate.py` computes B1 on total tangible assets (`intangibles` less from total assets,
  CMDA-Q3), B2's deposits and money-market funds both ways (CMDA-Q4), and B3 on both denominators (CMDA-Q6), a split being
  BORDERLINE. CMDA-Q1's reach split and CMDA-Q5's reading without interest income are stated interims, not yet computed as a
  second reading: a verdict that turns on them is printed with the term listed.
- **Closest set.** `psx-meezan` (debt over total assets). One company can pass that set and fail this one: debt 30% of total assets
  with goodwill and intangibles at 20% of total assets is 37.5% of total tangible assets, a B1 breach here.
