# === FAILURES === every sign that already cost money, so none is missed twice
**Lane 2 — a rule change. A pull request, reviewed by a human.**

> A failure record turns a loss into a gate. Each row names a sign that was public before a fall, the dated case that
> showed it, where to check for it, and what now stops a repeat. A loss counts whether or not anyone acted on it.

**Checked by** `modules/reasoning/repeat-failure/src/repeat_failure.py` (`reasoning.repeat-failure`): it reads this file
and `LEDGER/trades.md`, and fails when a rule below is broken. It checks that each answer is present and well-formed, not
that it is true; the reviewer of the trade PR is the check on content.

ADOPTED: 2026-11-26

Tickets in a `trades.md` section dated before `ADOPTED` are exempt. Set it to the day the fork adopts this file, once.

## Gates
| Gate | Applies to | A hit means |
|---|---|---|
| **BLOCK** | every buy or add | No buy. The ticket line records `clear (<where it was checked>)`. |
| **ANSWER** | every buy or add | The buy may go ahead only if the line gives `answered (<a number and its source>)` or `wait YYYY-MM-DD (...)`. |
| **WATCH** | names already held | A run lists the hit and queues a deep dive. **Never a sale on price.** |

## The flags
Every row has an ID (`RF-` and two digits), a gate, and at least one dated case. A flag with a single case is
provisional until a second case confirms it or a dated note retires it.

| ID | Gate | The flag | Cases (dated) | Where and how to check | Gate now: what stops a repeat |
|---|---|---|---|---|---|
| RF-01 | BLOCK | bought while failing the screen | none yet (adopted 2026-11-26) | `LEDGER/screen_ledger.md`, every line of the standard | every buy reads its screen row first |
| RF-02 | ANSWER | one factor already carries the book | none yet (adopted 2026-11-26) | the factor table of the latest monthly run | — |
| RF-03 | WATCH | a key person leaves | none yet (adopted 2026-11-26) | the issuer's 8-K item 5.02 | — |

## The ticket line the checker reads
Every buy-side ticket (BUY, ADD, PURCHASE, OPEN, SWITCH) in `LEDGER/trades.md` carries one line **in the same section**,
keyed by the ticket's number, on a single line, covering every BLOCK and ANSWER flag, the items joined by ` · `:

```
RED-FLAGS 2: RF-01 clear (LEDGER/screen_ledger.md row <TICKER> 2026-05-01) · RF-02 answered (factor share 31% after the buy, LEDGER/allocation_rules.md 2026-05-01)
```
- **BLOCK** accepts only `clear (<reference>)`.
- **ANSWER** accepts `clear`; `n/a (<reason>)`; `answered (<a number and a source: a path, URL or date>)`;
  `wait YYYY-MM-DD (...)`; or `hit` followed by `answered (...)` or `wait YYYY-MM-DD`.
- A line that is missing, or sits in another section, fails. A table that lists tickers and shares with no side column
  fails too, so a ticket cannot slip past.
- Every sell-side ticket (SELL, TRIM, REDUCE) needs a post-mortem row below for its ticker, dated on or after the ticket.

## Post-mortem log: every loss, realised or not, and the flags it maps to
A row's last cell names flag IDs or says `none (<reason>)`. **A flag cited by two or more rows must say in "Gate now"
what stops the next hit, or OPEN with the task.**

| Ticker | Event (dated) | P&L | The stock's own move | Flags |
|---|---|---|---|---|

## Known limits
- A ticket counts as post-adoption when its section is dated on or after `ADOPTED`, is undated, or sits **above** the
  first pre-adoption heading. New trade lists go at the top; a ticket added under an old dated heading is not caught.
- These flags come from known falls, so they are hindsight by construction: no base rate is measured of the same sign
  appearing without a fall. That is why most of them ask for an answer rather than forbid a buy.
