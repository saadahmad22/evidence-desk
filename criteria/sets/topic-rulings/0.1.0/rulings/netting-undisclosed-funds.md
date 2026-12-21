# Ruling: Netting, and funds of undisclosed content (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Netting deposits against borrowings; funds whose content is not disclosed** |
| determination | (1) Count both legs gross. An interest-bearing deposit counts in B2 and an interest-bearing borrowing counts in B1, each at its full amount, even when the deposit is pledged as collateral for the borrowing, or the filing offsets the two on the face of the balance sheet (an IFRS offsetting presentation): the offset amount is added back to both numerators from the netting note. A deposit and a debt drop out only once one has actually extinguished the other; where the filing shows both still outstanding at the sheet date, no set-off has discharged them. (2) A fund whose content is not disclosed is classed by why the company owns it. (i) A treasury or liquidity fund (surplus cash in cash, short-term investments or current financial assets under an investment policy) counts in full in B2, by caution; a document showing the fund's type reverses it (an equity fund is excluded, a money-market or bond fund counts). (ii) Any other fund of unknown mix (employee-benefit or deferred-compensation trusts, strategic or venture stakes) counts only as an upper bound: if the result does not turn on it, it stands; if it does, B2 is UNRESOLVED (no buy; no adds). A fund named or shown as a money-market fund always counts. |
| decided at | (1): T2 (the standard DIC's fatwas cite for the ratios states two separate gross tests, and its set-off standard defines set-off as discharge); T1 is consistent and nowhere nets; no tier supports netting. (2)(i): T4 caution, because T1 gives a method (look through, estimate) but no line and T2/T3 practice splits; it costs a company whose treasury funds are in fact equity funds a FAIL on a presumption until their type is documented. (2)(ii): the template's bound rule. |
| revisable if DIC… | permits netting a pledged or offset deposit against the loan it secures, or treats a right of set-off as an actual set-off (1); excludes funds of undisclosed type from the asset test, or sets a different default for them (2) |
| attaches_to | B1, B2 |
| fills | `reads: B1 numerator_lines, B2 numerator_lines` (gross, never net of each other); `classifies:` new lines `fund_undisclosed_treasury`, `fund_undisclosed_other` (B2) |
| basis | VERIFIED DIC texts [TR-C93] to [TR-C100]; INFERRED application; (2)(i) by T4 caution |

## Reasoning
1. DIC states the test as two quantities, each against the cap, and never subtracts one from the other [TR-C93], [TR-C94]. T2 sources agree: the standard states the debt and the deposit conditions separately, each a gross total, and calls each act prohibited whatever its amount.
2. When DIC uses set-off, it is an act that discharges a debt [TR-C95]. A pledge or an IFRS offset is at most a right or a promise of a future set-off; both instruments are still outstanding on the sheet the ratios are read from. T2's set-off standard also requires equal maturities and forbids a set-off arranged on ribā, which cuts against reading an automatic one.
3. DIC does not net when it measures what is impermissible: each transaction is taken on its own [TR-C96]. That is a purification ruling, carried by analogy only.
4. The contrary analogy is zakat, where debts are subtracted from zakatable assets [TR-C97]. Zakat measures net wealth; the 30% tests measure involvement in ribā on each side, taking it and paying it. The zakat rule is not carried over.
5. Following the offsetting presentation would let two companies with identical positions pass and fail by accounting framework alone; the parent already refuses labels that move debt (hybrids).
6. Funds: DIC looks through a fund to what it holds. A money-market fund is impermissible for its reliance on interest [TR-C98], while an equity fund is judged by its holdings [TR-C99]. Where content is not exactly known, DIC accepts a reasonable estimate [TR-C100] (a purification ruling; its use for a ratio is the inferential step).
7. With no document on what a treasury fund holds there is nothing to estimate from. T3 screening text counts conventional funds in full; a T2 screener's practice appears not to. The authorities split, so class (i) takes the cautious side (T4). Class (ii) has no such default, since an employee trust mirrors staff choices, so it stays a bound (T4: an upper bound may fail a name, never pass one; the result is unresolved when it turns on it).

## Counter-case, argued
(1): a pledged deposit and the loan it secures are one economic position, and screeners that start from "net debt" would pass it. But no DIC or T2 text nets, the ratios read the stated sheet, and both instruments still bear interest; the ruling stands. (2)(i): counting a fund in full on a presumption may fail a company whose funds are equity funds, against a screener's live pass. The ruling says so, names it as caution, and the hierarchy without caution gives UNRESOLVED, which has the same buy effect.

## Examples (invented)
- `EX-PLEDGE-CHIP1`: market cap 1,000; time deposit 300 pledged against a bank loan of 300; other debt 20; other deposits 150 → B1 = 320 (32%), B2 = 450 (45%) → FAIL both. Netted it would read 2% and 15%: the rejected reading.
- `EX-OFFSET-ODM1`: cap 1,000; deposits and borrowings of 100 each offset in full in the presentation; other borrowings 250 → B1 = 350 (35%) → FAIL.
- `EX-FUND-TOOL1`: cap 1,000; cash 60; treasury funds of undisclosed type 280 → B2 = 340 (34%) → FAIL by caution; it reverses on a document showing 41 or more of the funds are not interest-bearing (B2 < 30%: 299 of 1,000).
- `EX-RABBI-CHEM1`: cap 1,000; cash 20; deferred-compensation trust funds 10 → B2 bound 3% → PASS on the bound.

## Not decided here
- A deposit actually set off against a loan before the sheet date: drops out, since it no longer exists; nothing further is decided.
- A fund of unknown mix whose result turns on it: UNRESOLVED (no buy; no adds) until its type is sourced.
