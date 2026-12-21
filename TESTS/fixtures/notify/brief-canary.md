# Weekly brief — trim EX-CANARY-1 before the vote
**3 things need you this week.**

## Do this week
### 1. Sell 40 EX-CANARY-1 in ACCT-CANARY — by 2099-01-09
- **What:** ACCT-CANARY · sell · 40 · EX-CANARY-1 · ~$98,765.43 today (invented fixture price, 2099-01-05)
- **Why:** the invented screen line moved past its limit; the fixture rule says trim.
- **If you don't:** the fixture position stays over its limit.
- **Confidence:** high
- **Source:** TESTS/RUN_W-2099-01-05.md
### 2. Pay the adjustment owed on EX-CANARY-1 — by 2099-01-07
- **What:** ACCT-CANARY · $98,765.43 to the fixture charity
- **Why:** invented.
### 3. Re-harvest holdings — by this week
- **What:** run /harvest-portfolio

## Decisions waiting on you
### PR #12 — X-2099-01-04: EX-CANARY-2 verdict flips to FAIL
- what · evidence · if merged / if not · recommendation: MERGE

## Desk tasks (the desk's, not yours)
- determine Q3 — it now decides EX-CANARY-1
- drain row 4 with /drain-browser-queue — it gates EX-CANARY-2, 12% of book

## Coming up (next 14 days)
- 2099-01-12 EX-CANARY-1 ex-dividend

## Did the system run?
| routine | due (UTC) | landed | sourced | usable | notes |
|---|---|---|---|---|---|
| W | 2099-01-05 06:00 | ✓ | 97% | true | |
| X | 2099-01-04 06:00 | ✓ | 88% | true | LOW CONFIDENCE on EX-CANARY-2 |
| D | 2099-01-01 06:00 | ✗ missing | — | — | |
| M | 2099-01-01 06:00 | ✓ | 91% | false | run_usable false |

## What changed (no action)
- EX-CANARY-2 verdict flipped (open PR #12)

## Sources
- TESTS/RUN_W-2099-01-05.md

## Glossary
- W = the weekly check of every holding
