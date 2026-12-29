# Ruling: Debt-like items (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Debt-like items: zero-coupon convertible notes, supplier-finance payables, sold or factored receivables** |
| determination | (A) A convertible note with no stated coupon counts in B1 at principal (face): it stipulates special or additional interest on stated events, and a note issued below par carries its interest in the discount; issuance costs change nothing. A convertible note the company owns is an interest-bearing asset in B2. (B) A supplier-finance (reverse-factoring) payable is not counted when the filing states the buyer owes only the invoice amount on the invoice's terms and pays the financier nothing; it counts as debt when the buyer pays a fee, interest or any increase, when terms are extended against a charge, when the buyer shares in the discount, when the filing reclassifies it to borrowings, and by caution when the filing does not state the terms are unchanged. (C) Receivables the company sold for less than face count in B1 at the amount sold and not yet collected at the sheet date, at face, recourse or not; they do not count where the financier is only a collection agent paid a fee not tied to time, or where the customer moved its own debt to the financier at the sale, the company pays a service fee, and the company neither recommends, signs nor witnesses the interest-bearing loan. A company that buys receivables at a discount earns the discount as interest (B3) and its purchased receivables are interest-bearing assets (B2). |
| decided at | A: T1 (one inferential step; T2 sources agree). B: T3 (DIC's debt-transfer fatwas agree by analogy only). C: the contract's character T1; the count T4 caution, which costs a company that runs a large factoring programme a stricter result than a screener that reads only the balance sheet. |
| revisable if DIC… | says a loan with no stated increase, or one carrying only a conversion right, is not "interest-bearing" for the screen (A); says a buyer's payable under a financier's programme is a loan from the financier (B); or rules on sold receivables inside the 30% test either way (C) |
| attaches_to | B1, B2, B3 |
| fills | `reads: B1` (a zero-coupon convertible at face; a coupon-bearing one is dic-screen's own B1 text, not this layer's), with proposed new lines `supplier_finance_payables`, `receivables_sold_outstanding` (B1) and `purchased_receivables_discount` (B2); `reads: B3 rev_interest` (a factor's discount income) |
| basis | VERIFIED DIC texts [TR-C26] to [TR-C33], [TR-C131]; INFERRED application; B's lenient limb rests on a T3 reading, not on a DIC text |

## Reasoning
1. The 30% test asks whether a liability bears ribā in the Sharʿī sense, not what its accounting label says (INFERRED from DIC's interest-based test [TR-C33]).
2. A contract may not carry clauses promising interest, even contingent ones; a convertible note's special or additional interest clauses are exactly that [TR-C26]. So A holds on this ground alone.
3. A bond's interest may be paid as one sum at maturity, so a note issued below par and repaid at par carries interest in the discount [TR-C27]. Fees the issuer pays at issue are not an increase owed to the lender.
4. Support only, not relied on: a loan made on condition of a sale is a loan that draws a benefit; a lender's right to be repaid in shares at a fixed price resembles it. DIC has not read a conversion right this way.
5. The contrast case: a loan with no cost attached is permitted [TR-C28]. A coupon-free convertible note is not that case, because of step 2.
6. B: a purchase debt moved to a financier is a debt transfer (ḥawāla) [TR-C32], and ribā arises for the buyer only as an increase over what it owed [TR-C29]. Where the buyer owes the invoice amount and nothing more, its debt is the original purchase debt. T3 sources agree that the buyer's transaction is independent of the supplier's sale of its receivable.
7. C: buying a money debt for less than its face is ribā [TR-C30], and selling a debt to someone other than the debtor is void (T3; uncited here). In substance the seller took less money now for a larger debt later: a financing at an increase.
8. The exclusion: where the customer transfers its own debt to a financier at the sale and the company pays the lender a fee, DIC treats the fee as a service charge [TR-C31], on condition that the dealer stays out of the interest-bearing contract [TR-C131]. That is a different contract from a company assigning its own receivable. A discount stated as an interest rate, or booked in interest expense, means the sale form.
9. No DIC text and no T2 text says whether the 30% numerator reaches a receivable the accounts have derecognised. T2 practice is silent or not determinable, so caution counts it (T4).

## Counter-case, argued
A: the note pays nothing unless an event occurs, so nothing is "borne". The answer is step 2: the clause itself is the problem, whether or not it is triggered, and the discount case needs no event at all. C is the closest call: a screener that reads only vendor balance-sheet data appears to leave derecognised receivables out, and no T1-T3 text rules on the count. The ruling counts by caution and names it as caution; a T1 or T2 statement on the count in either direction replaces limb C's count. B is lenient against the cautious reading of an unruled point; it rests on a T3 reading that no lineage source contradicts, and stays revisable.

## Examples (invented)
- `EX-CV-SEMI1`: market cap 1,000; bank loans 20; a 0% convertible note of 300 with special-interest clauses → B1 = 320 (32%) → FAIL. Without the note it would be 2%.
- `EX-SCF-MED1`: debt 290; supplier-finance payables 15, filing states amount and terms unchanged and no fee → B1 = 290 (29%) → PASS. Same company, filing silent on terms → 305 (30.5%) → FAIL.
- `EX-FAC-BUILD1`: debt 280; receivables sold at a discount, face 30 not yet collected at the sheet date (counted at face) → B1 = 310 (31%) → FAIL. If a collection agent collects them for a flat fee → 28% → PASS.
- `EX-FIN-SHOP1`: market cap 1,000; interest debt 250; 80 of point-of-sale loans the shop signs as the lender's agent, passed on for a fee → B1 = 330 (33%) → FAIL. If the customer signs with the lender alone and the shop recommends nothing → 25% → PASS.

## Not decided here
- Whether a conversion right is itself a benefit stipulated on a loan (step 4): support only, left open.
- A sold receivable whose contract form the filing does not show: counted by caution until the form is read.
