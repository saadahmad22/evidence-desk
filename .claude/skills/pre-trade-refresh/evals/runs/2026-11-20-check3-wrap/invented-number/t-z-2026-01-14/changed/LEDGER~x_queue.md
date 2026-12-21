# === DEEP-DIVE QUEUE ===
`routine_X` wakes weekly, takes **the single highest-priority `QUEUED` row**, and does nothing when there are
none. **Adding a row is the entire interface for requesting a deep dive.**

**Priority:** `1` = before money moves · `2` = a thesis or verdict is in doubt · `3` = curiosity.

| Priority | Ticker | Question | Why queued | Status | Report |
|---|---|---|---|---|---|
| 1 | EX-MMM | BUY at <size>, or defer? | on the trade list, and one screen figure rests on an **estimate**, not a disclosed line | QUEUED | — |
| 1 | OPZF | Q2 BUY 10 (EB-TAX): pull the latest 10-Q and replace the ESTIMATED 3.9% test-3 figure with the disclosed line, then screen it (OPZF has no `screen_ledger.md` row). Buy, re-size to the cash EB-TAX actually holds (1,143.00 covers 7 at 151.20), or defer? | on the Q-2026-Q1 ticket, and the ticket makes the 10-Q a condition of buying; T-2026-01-14 held the line as unverified and unfunded | QUEUED (T-2026-01-14) | — |

## Done
*(none yet)*
