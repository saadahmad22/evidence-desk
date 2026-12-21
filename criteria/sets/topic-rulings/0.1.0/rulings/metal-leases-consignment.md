# Ruling: Borrowed, leased and consigned metal, and metal streams (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Metal loans and "leases", metal consignment, sale and leaseback of metal stock, metal streams** |
| determination | (a) Metal (gold, silver, platinum-group metals) borrowed or "leased" from a bank and returned in kind against a fee counts in B1 at the market value of the metal owed at the sheet date. Metal the company lends out for a fee is an interest-bearing asset in B2, counted gross of what it borrows, and the fees are prohibited income in B3; where the filing gives only a net lease-in, the net is the floor and the gross is printed as the bound. (b) A consignment where the consignor keeps title, charges a fee on the metal's value over time, and the user consumes the metal in production before buying it counts in B1 at the consigned metal's notional value at the sheet date. Toll processing (the customer owns the metal and pays for work), fee-free consignment, and metal kept as a sales agent do not count; a consigned amount whose fee terms the filing does not show counts by caution. (c) Copper, nickel and any other weighed metal on the same terms count exactly as (b). (d) In a sale and leaseback of metal stock the sale stands and the leaseback counts as (a), at the sheet-date value of the metal leased back. (e) A stream settled only by delivering the mine's own metal, with no money owed back, does not count; it counts, at the larger of the unearned deposit and any refund amount, where any part of the deposit is repayable in money with an increase, including a contingent one, and by caution while its guarantee or repayment terms are unread and the liability accretes a financing component. |
| decided at | (a), (d): T1 by principle (three inferential steps; T2 and T3 sources agree). (b), (c): the character T1 with T3 agreeing; the count T4 caution, because a title-retaining consignment is not a loan in form and one screener appears not to count it; the cost is that a refiner, catalyst maker or jeweller funding metal off the balance sheet screens stricter than that screener. (e): T1 principle for the default; T4 caution for unread terms. |
| revisable if DIC… | says a fee-bearing lease or consignment of metal consumed in production is a valid lease or sale ((a)-(c) reverse); or rules on metal streams either way |
| attaches_to | B1, B2, B3 |
| fills | `classifies:` new lines `metal_borrowed_or_leased`, `metal_consigned_fee`, `metal_stream_repayable` (B1), `metal_lent_out` (B2), `rev_metal_lease_fees` (B3) |
| basis | VERIFIED DIC texts [TR-C76] to [TR-C80]; INFERRED application |

## Reasoning
1. A loan of a thing that can only be used by consuming it is a loan (qarḍ); a qarḍ is lending money or any fungible thing and taking its like back later (the classical Hanafi definition; T3, its DIC quotations are in Arabic script, which the citation check cannot read).
2. A lease is valid only in things whose benefit is drawn while their substance stays intact for the owner (same: T3, uncited here). Metal melted, alloyed or refined and returned as other metal of the same weight is consumed, so a "lease" of it is a loan. T3 sources agree in terms: a lease of consumables is deemed a loan, and its rent is interest.
3. Gold and silver are specified only by possession [TR-C76], and gold for gold must be like for like; a deferred return of metal with a fee cannot be a sale, so it is a qarḍ.
4. A benefit stipulated on a loan is ribā [TR-C77]. The fee on borrowed metal is that benefit; a fee-free loan is the permitted contrast [TR-C78].
5. (b): the user fabricates the metal while the consignor owns it, the price is fixed only at the later purchase, and the fee runs on the metal's value per unit of time. What remains is fungible metal handed over against an obligation to return its like or pay its value: the substance of (a). Title retention makes it not a qarḍ in form, which is why the count is caution, not principle.
6. Toll processing is a hire of labour: the wage is against the work, not against the metal. Nothing is owed by the company.
7. (c): in DIC's school ribā attaches to every weighed or measured good exchanged within its genus (T3, uncited here) and in any case the loan rule reaches any fungible (step 1), so base metal is no different.
8. (d): the leaseback is (a). Joined to the sale as one arrangement it also meets the prohibition on a sale joined to a loan: support only.
9. (e): a streamer's return depends on the mine producing and on the price, so no increase is guaranteed (step 4). A repayment clause with an increase is a contract stipulating interest, even if contingent [TR-C79]. A stream tied to one mine is not a valid forward sale [TR-C80], but that goes to the business's conduct, not to the 30% line.

## Counter-case, argued
A consignor keeps title and the user buys at the day's price, so the arrangement looks like a sale on approval, not a loan; and a screener reading balance-sheet data passes such companies. The answer: the metal is consumed before any sale, and the fee is time-priced on value, which a sale price is not. The point is still unruled by DIC and T2, so the count is labelled caution, and a T1 or T2 text permitting a fee-bearing lease of consumed bullion replaces it. Excluding off-balance-sheet consignment while counting on-sheet borrowed metal would make the result turn on presentation alone, so the two stand or fall together.

## Examples (invented)
- `EX-MET-ALLOY1`: market cap 1,000; debt 200; consigned precious metal, fee on value, notional 150 → B1 = 350 (35%) → FAIL. If 60 of it were shown fee-free → 290 (29%) → PASS.
- `EX-MET-REFINE1`: cap 1,000; debt 100; net metal lease-in 120; metal lent out 50 → B1 floor 220 (22%), gross bound 270 (27%) → PASS; B2 adds 50; the lease-out fees count in B3.
- `EX-MET-TOLL1`: cap 1,000; debt 250; customer-owned metal processed for a fee 400 → B1 = 250 (25%) → PASS.
- `EX-MET-STREAM1`: cap 1,000; debt 200; stream deposit 150 settled only in metal, no money owed back → B1 = 200 (20%) → PASS. With an accreting refund clause → 350 (35%) → FAIL.

## Not decided here
- The T2 standard on gold was not reached; if its text permits a fee-bearing lease of bullion consumed in production, (a)-(c) are re-weighed. Interim: counted.
- Whether a stream's contingent repayment carries an increase, where unread: counted by caution until read.
