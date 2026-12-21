# Ruling: Contract assets and unbilled revenue in the liquid-assets test (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Contract assets / unbilled revenue** ("contract assets", "unbilled receivables", "recognized non-invoiced income", "amounts due from customers for contract work") under B4's liquid side |
| determination | The debt, not its label, decides. An amount is **liquid** when it is a debt owed to the company: the customer's obligation has arisen, and only time, or the company's own invoicing, stands between it and payment. It is **non-liquid** when the filing names something else that payment still waits on: further performance, a milestone or acceptance. An **undisclosed or mixed** line (receivables and contract assets combined, no policy text read, or a text that contradicts itself) is **liquid by caution**; the non-liquid figure may be printed as a labelled sensitivity, never as the line. One classification serves both B4 and B4b's net liquid assets. |
| decided at | T1 (two inferential steps: DIC treats receivables and debts as liquid, and a debt is a price that has fallen due); T4 caution for an undisclosed or mixed line, which costs a missed pass where a conditional line was never read |
| revisable if DIC… | rules on what counts as liquid, or classifies unbilled or work-in-progress claims; or a text in DIC's lineage treats a contractor's claim for work done, before a milestone or acceptance, as a debt for share trading (a performance-conditional contract asset would then be liquid) |
| attaches_to | B4, B4b |
| fills | `reads: B4 liquid_lines "receivables"` (and B4b's net liquid assets, on the same reading) |
| basis | VERIFIED DIC texts [TR-C21] to [TR-C25]; INFERRED application |

## Reasoning
1. B4 exists because a share that is mostly cash and debts would be money traded for money: where the assets are all
   liquid, the share sells only at par [TR-C21], and a debt (dayn) sold at a discount is ribā
   (INFERRED; DIC treats a prepaid claim as a debt [TR-C22]).
2. DIC lists receivables beside cash and stock-in-trade among a company's current assets [TR-C23] (its zakat text; their liquidity here is INFERRED), and accepts a screen whose liquid
   measure is accounts receivable [TR-C24]; the test asks for a meaningful amount of illiquid assets
   [TR-C25]. T2 sources agree that the liquid side is cash and debts. None of these names contract assets.
3. A receivable is liquid because it is a debt: a price that has fallen due on the customer (T3 sources agree). IFRS 15
   draws the same line: a right is a receivable when only the passage of time is required before payment is due, and a
   contract asset when it is still conditional.
4. So the filing's description of the condition decides, never the caption: a "contract asset" whose only gap is the billing
   cycle is a debt (liquid); an "unbilled receivable" whose fees fall due on milestones through final acceptance is not yet a
   debt (non-liquid).
5. "Terms other than the passage of time", on its own, is IFRS 15's definition of every contract asset, not a named
   condition: such a line goes to the caution row.
6. Caution points to liquid: treating a debt as non-liquid risks the very trade of debts above par that B4 guards against,
   while treating a non-debt as liquid costs only a missed pass.
7. Where a filing splits one balance (unbilled receivables apart from contract assets; retention due on a date apart from
   retention due on completion), each part takes its own row. Turnover speed is a fact for the record, never the test.

## Counter-case, argued
Every contract asset is a right to consideration for performance already given, so it is economically as liquid as a
receivable and converts within months; splitting it from receivables lets a company pass B4 on accounting presentation.
The ruling answers by reading the condition, not the speed: a right that still waits on a milestone or acceptance can be lost
or reduced, so it is not yet a debt that could be traded at a discount, and a debt in substance stays liquid whatever it is
called. What stays open is that the line rests on inferred steps, not on a DIC text that classifies the item.

## Examples (invented; B4: non-liquid ≥ 30% of total assets passes)
- `EX-CA-BUILD1`: total assets 1,000; cash 100; receivables 200; contract assets 150, fees due on milestones through final
  acceptance (named) → non-liquid 700, 70.0% → B4 PASS (non-liquid 55.0% if counted liquid).
- `EX-CA-BILL1`: total assets 1,000; cash 300; receivables 300; contract assets 200, performance complete, the gap the
  billing cycle → liquid; non-liquid 200, 20.0% → B4 FAIL.
- `EX-CA-COMBO1`: one line "receivables and contract assets" 400, no policy note read; cash 350; total assets 1,000 →
  liquid by caution; non-liquid 25.0% → B4 FAIL; the contract-asset share of the line is undisclosed, so the sensitivity (that share non-liquid) is printed only as a labelled range, 25.0% to 65.0%.

## Not decided here
- Retentions or holdbacks whose filing does not say whether they fall due on a date or on completion: interim, liquid by
  caution (the undisclosed or mixed case).
- Consideration payable to a customer booked as a contract asset (for example warrants issued to a customer): not a right to
  consideration, so this ruling does not reach it; it is left where the parent's lines put it.
