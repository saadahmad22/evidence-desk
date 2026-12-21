# Ruling: Deposits in the asset numerator (fcna@0.1.0)

A determination (DESIGN.md §3.6: topic rulings attach to blocks). It is not a ruling of the Fiqh Council's: it is what a
screen does about a line the fatwa's text does not name, and a Council fatwa that rules on the term supersedes it the day it
is published.

| Field | Value |
|---|---|
| term | which balance-sheet lines are FCNA's **"interest-bearing deposits"** (B2, formerly open term `FCNA-Q3`) |
| determination | Only interest-bearing **deposits** count. Money-market funds, government securities, commercial paper, other debt securities, and loans and notes receivable are **not** counted in B2. Non-earning cash is not counted. |
| decided at | **T1**, read in context (one inferential step) |
| revisable if the Council… | says that securities, funds or receivables other than deposits count |
| attaches_to | B2 |
| source | `REFERENCE/fcna_ruleset_2026-09-02.md` §1.2 (the Opinion, verbatim) and §2 `interest_bearing_deposits` |

## The reading, from the fatwa's own wording

- **The condition itself** (FCNA-C2): *"The company's interest-bearing deposits must be less than 30% of the company's market
  value."* The word is "deposits", not "assets", "securities" or "investments".
- **Its pair** (FCNA-C1): *"The company's interest-bearing loans must be less than 30% of the company's market value."* The
  Opinion sets the two side by side: what the company borrows on interest, and what it deposits on interest. Read in that
  context, condition 3 is about money placed on deposit, not about instruments the company buys.
- **The fatwa's own account of the rule it adapts** (`REFERENCE/fcna_ruleset_2026-09-02.md` §1.2, the fatwa's description of
  AAOIFI's exception, quoted as context and not as FCNA's ruling): *"The amount deposited earning interest should not exceed
  30% of the company's market value."* The same word, deposited, with nothing added.
- **The ruleset's numerator note** (§2 `interest_bearing_deposits`): *"FCNA screens the deposit BALANCE, not interest
  income, and not "cash + interest-bearing securities" (which is MSCI's and pre-2023 DJIM's broader numerator). Do not widen
  it."*

So the one reading: B2's numerator is `deposits_interest_bearing`. The five lines `FCNA-Q3` held open (`money_market_funds`,
`government_securities`, `commercial_paper`, `debt_securities`, `loans_and_notes_receivable`) are excluded lines.

## What it costs, and what it does not

- A company that holds its cash in T-bills, commercial paper or a money-market fund can pass FCNA's B2 where `dic-screen`,
  which counts every interest-bearing instrument, fails it. Under a multi-set policy that difference is printed
  (`DIFFERS`), never hidden.
- The interest those holdings earn is not let off: B3 counts all interest income against the 5% limit (FCNA-C3).
- A filing that does not say whether a cash balance earns interest is not decided here: the fatwa does not state a default.
