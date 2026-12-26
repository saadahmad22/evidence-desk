import os
os.chdir('<sandbox>/repo')
p = 'INPUTS/portfolio.md'; s = open(p).read()
cons = """- **Forbidden at every broker (operator-stated 2026-11-26, q.14): margin · borrowing (any debt) · options · short selling · share
  lending.** Interest-bearing cash programs: **off**.
- Share classes, and any preferred share, convertible or warrant of a held issuer: not stated by the operator (q.14) — the sets' own
  rules apply (FCNA: common shares only, spot trading only; DIC-Q8 interim: common shares only). BLOCKLIST: none named (`INPUTS/standard.md`).
- **Declined, not ineligible** (q.15): the operator does not want margin, lending or interest programs, whatever the eligibility.
  Per account, the observation is still owed:
  - Merrill Edge taxable — share lending: TBD — operator reads the lending setting once (standing rule: off) · cash: a non-interest settlement account (operator-stated)
  - Merrill Edge Traditional IRA — share lending: TBD — operator reads the lending setting once (standing rule: off)
  - Interactive Brokers taxable — share lending: TBD — operator reads the lending setting once (standing rule: off) · cash
    interest: IBKR pays interest on idle cash above $10,000 only (operator-stated); **what would flip it:** cash in this account
    above $10,000 would start to accrue interest — re-check at every harvest
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`) — a program declined or
  out of reach today can be offered later as the account changes."""
s = s.replace("<pending q.14>", cons)
pol = """- Tax treatment (q.15b): Merrill Edge Traditional IRA — tax-advantaged; Merrill Edge taxable and Interactive Brokers taxable — taxable
- Placement rules (which instruments belong in which account): funds in the IRA, single stocks in taxable (operator-stated 2026-11-26).
  Today AMANX (a fund) sits in Merrill Edge taxable, against this rule — what to do about it: TBD — operator decides
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>` (none held today)
- Funding: $400 a month into Merrill Edge taxable (operator-stated 2026-11-26); what may fund each sleeve: `<not set>`
- Interactive Brokers taxable: a separate 10-year pot for a house deposit, not blended with the IRA; its $3,000.00 cash is to be
  invested within a month (operator-stated 2026-11-26; `LEDGER/allocation_rules.md` § separate_accounts)
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- Share-size rules on new buys: `<not set>`
- Decided in advance for a large drawdown: none — the operator has no drawdown rule (operator-stated 2026-11-26)
- Standing exit or probation triggers on held instruments: none (q.13c 2026-11-26)
- What a live trade ticket must corroborate that a routine report need not: `<not set>`
- Interim check (q.15b against q.13): new money goes to Merrill Edge taxable, for single stocks; no OPEN term's interim blocks that
  route (each acts on one axis or one reading of a screened company), so no replacement interim was needed
- INVESTMENT CASE: required"""
s = s.replace("<pending q.15b>", pol)
open(p, 'w').write(s)

p = 'INPUTS/standard.md'; s = open(p).read()
ic = """Rules about *how* the operator holds, which no filing can verify — restated in `INPUTS/portfolio.md` § Constraints.

```
FORBIDDEN:   margin · borrowing · options · short selling · share lending (operator-stated 2026-11-26, q.14)
CASH:        interest-bearing cash programs off (operator-stated); dic-screen: any interest received given away in full
BLOCKLIST:   none named by the operator (q.14 2026-11-26) — no held issuer's preferred share, convertible or warrant was named
SETS' OWN:   fcna — common shares only; spot trading only, no derivatives, margin or short selling; no lending shares for a fee ·
             dic-screen — no short selling; DIC-Q6 margin: not used; DIC-Q7 lending: not lent; DIC-Q8 share class: common only ·
             aaoifi-ss21 — B9 N/A·NOT SOURCED
```"""
s = s.replace("## Instrument and conduct rules\n<pending q.14>", "## Instrument and conduct rules\n" + ic)
open(p, 'w').write(s)
