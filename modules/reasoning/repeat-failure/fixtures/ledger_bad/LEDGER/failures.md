# === FAILURES === an invented fork's record (EX- names, invented numbers)
ADOPTED: 2026-03-01

## The flags
| ID | Gate | The flag | Cases (dated) | Where and how to check | Gate now: what stops a repeat |
|---|---|---|---|---|---|
| RF-01 | BLOCK | bought while failing the screen | EX-AAA 2026-01-12; EX-BBB 2026-02-03 | `LEDGER/screen_ledger.md` | every buy reads its screen row first, from 2026-02-20 |
| RF-02 | BLOCK | bought over the position's size cap | EX-CCC 2026-02-11 | `LEDGER/theses.md` size cap | — |
| RF-05 | ANSWER | one factor already carries the book | EX-DDD 2026-01-30 | the latest monthly factor table | — |
| RF-06 | ANSWER | guidance cut in the last quarter | EX-EEE 2026-02-25 | the issuer's last 8-K | — |
| RF-09 | WATCH | a key person leaves | EX-FFF 2026-02-01 | 8-K item 5.02 | — |

## Post-mortem log: every loss, realised or not
| Ticker | Event (dated) | P&L | The stock's own move | Flags |
|---|---|---|---|---|
| EX-AAA | bought 2026-01-12 failing screen test 3; sold 2026-02-02 | +$31.00 given away | +9% after the sale | RF-01 |
| EX-BBB | bought 2026-02-03 failing screen test 2; sold 2026-02-19 | −$12.40 | −6% | RF-01, RF-05 |
| EX-GGG | trimmed 2026-02-14 (an allocation rule) | −$2.10 | — | none (an allocation rule, not a flag) |
| EX-HHH | sold 2026-03-10 after a guidance cut | −$18.00 | −22% | RF-06 |
