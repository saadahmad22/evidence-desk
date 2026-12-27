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
