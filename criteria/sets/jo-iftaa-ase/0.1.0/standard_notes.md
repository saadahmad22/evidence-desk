## Notes: what this set is (jo-iftaa-ase)

A national fatwa board's standard (Jordan). The Board adopted on 2019-01-31 the standards the Amman Stock Exchange's Sharia Advisory Committee drafted.
A verdict under it is this tool's reading of the resolution, never the exchange's classification and never a fatwa.

| Block | Component the text names | Goes to |
|---|---|---|
| B1, B2 | borrowed or deposited at interest, at most 25% of the book value of the company's shares | one test (`joint_with`): the sum, and each part (JOIF-Q11) |
| B3 | revenues or expenditures from an incidental prohibited element, at most 5% of total revenues | revenue lines, and `exp_interest` (interest only, JOIF-Q5) |
| B5 | dispose of the prohibited share of the profit, to general good causes, with no benefit to the holder | `base` (JOIF-Q10) |
| B7 | no dealing where definitive prohibitions are the core of the business; riba named | five entries on both readings: largest segment, and more than half of revenue (JOIF-Q8, JOIF-Q9); below that, B3 counts the revenue |

- **How it differs.** A debt test over book equity; borrowing and deposits in one test; an income test whose second part is expenditures. So a company
  can pass another set and fail this one, or the reverse.
- **Reservations.** Two of the signatories recorded one: on the mixed companies, and on the fourth point of the resolution.
- **What was not reread.** Only the first page of the Board's list of resolutions was read on 2026-12-26.
- **Not computed.** Expenditures other than interest expense; the registered-articles limb; activities the resolution does not list. A company's file
  must give `book_equity`, `book_equity_total` and the line `exp_interest` (zero where the statements show none): an unread one is never a pass. B7 needs `main_activity` (an activity id, or `other` once
  the business has been read) and the revenue lines: where neither settles it, the test is held.
