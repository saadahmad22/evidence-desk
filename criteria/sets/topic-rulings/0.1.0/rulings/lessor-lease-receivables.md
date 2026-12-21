# Ruling: Lessor lease receivables and other financing receivables (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Lessor lease receivables and other financing receivables** in the 30% interest-bearing asset test, and the income they book |
| determination | The contract behind the receivable decides, not its accounting label. Loans and notes receivable, captive-finance loans and mixed financing receivables are **counted** in B2. A lessor's net investment in sales-type or direct-financing leases, or a seller's fixed-price instalment receivable, is **not counted** when (a) the company owns the asset it leases or sells, (b) the rent or price is fixed by the contract and does not grow with time outstanding, and (c) it is not a loan in lease form. Its booked "interest income" is rent or price, not impermissible income (B3), and the receivable stays **liquid** in B4. A line whose contract the filing does not show is counted by caution. Late charges or default interest actually collected are counted impermissible income (B3). |
| decided at | T1 (one inferential step: DIC rules on the customer's side of the lease, sale or loan; the company's side is the same contract); T4 caution for a line whose contract the filing does not show, which costs a company with an unsplit financing line the whole line until its notes split it |
| revisable if DIC… | rules on a company's lease or financing receivables inside the 30% test, holds a conventional sales-type lease to be a loan in substance, or rules on a lessor's late-charge income |
| attaches_to | B2, B3, B4 |
| fills | `DIC-Q1` (B2's open lines); and `classifies: rev_late_charges` (B3) |
| basis | VERIFIED DIC texts [TR-C64] to [TR-C75]; INFERRED application |

## Reasoning
1. DIC's asset test names "interest-earning loans"; nothing in it lists balance-sheet lines, so the question is whether a
   receivable is a loan of money with an increase [TR-C73].
2. A loan repaid with an increase is ribā, whatever it is called: in-house financing is a loan, not a deferred-price sale
   [TR-C69]; any increase in repayment is interest [TR-C70]; a bond is a loan
   repaid with interest, and a loan to a customer is the same contract with another borrower [TR-C71].
   So customer loans, notes and captive-finance loans are counted.
3. Lease rent is not ribā even when priced as a rate: the contract stays a fixed cost for the usufruct, however the lessor
   computes it [TR-C64], and the money factor does not affect compliance [TR-C65].
4. A deferred sale price fixed at the contract is not ribā [TR-C67]; a price that refunds unearned
   finance charges on prepayment or charges for delay is [TR-C68]. Hence conditions (b) and (c).
5. The receivable is still a debt owed to the company, so it stays on B4's liquid side (T2 sources agree).
6. Late-fee and default-interest clauses do not turn the lease into a loan [TR-C75], but a late fee
   or interest actually paid is impermissible [TR-C66], and a charge for delay is interest
   [TR-C74]. So collected late charges are counted in B3 (`rev_late_charges`).
7. Where the filing does not show which contract stands behind a line (a "financing receivables" line mixing loans and
   leases, a floating rate on the balance, rent that starts before delivery, a failed sale-leaseback booked as financing, or a
   prepayment rebate), it is counted (T4) until the filing shows otherwise.

## Counter-case, argued
A conventional "financial lease" can be interest renamed rent, and one that makes transfer of ownership a condition, or puts
the asset's risk on the lessee, is not a valid lease in DIC's lineage (T3). That is a defect of form, not a finding of ribā:
the rent of an irregular lease is still rent for usufruct, since no money is lent [TR-C64], and read as
a sale it is a fixed deferred price, provided the total does not change on prepayment [TR-C67]
[TR-C72]. Rent before delivery and a prepayment rebate are the real ribā signs, and condition (c) and the
caution line catch them. Counting every lease receivable by caution would make the screen stricter than DIC's text, which a
template may not invent where T1 speaks.

## Examples (invented)
- `EX-LR-LESSOR1`: spot cap 1,000, average 900; sales-type lease receivable 120 at fixed rent on equipment it owns; customer
  loans 30; interest-bearing deposits 100 → `dic-screen`: 250, 25.0% / 27.8%; `+ topic-rulings`: 130, 13.0% / 14.4%, PASS;
  the 120 stays liquid in B4 and its booked interest is rent.
- `EX-LR-MIXED1`: one "financing receivables" line 200, loans and leases unsplit; deposits 60; cap 1,000 → 260, 26.0%: the
  whole line counted by caution.
- `EX-LR-LATE1`: revenue 500; booked lease interest 8; late charges collected 1 → B3 counts 1, not 8.

## Not decided here
- A filing that shows a fixed schedule on an owned asset but is silent on prepayment terms: counted by caution (T4), as
  any line whose contract the filing does not show, until a lease form or contract is read.
- A company's sale of its lease receivables at a discount (a sale of debt): not decided; it does not touch B2, since sold
  receivables leave the balance sheet.
