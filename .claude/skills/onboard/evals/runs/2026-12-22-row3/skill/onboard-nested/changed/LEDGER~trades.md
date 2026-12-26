# === TRADES === the current action list
**Lane 2 — always a pull request. This moves money.**

> Analysis, not advice. **Every line states its reason so a human can disagree with the reason rather than the
> number.** A line whose reason you cannot state does not belong here.

## Sells — separate compliance from preference
| # | Action | Ticker | Shares | ~$ | Why |
|---|---|---|---|---|---|

## Buys
| # | Action | Ticker | Shares | ~$ | Why | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|


**Every buy or add carries a `RED-FLAGS <#>:` line in its own section**, answering each BLOCK and ANSWER flag in
`LEDGER/failures.md`; every sell or trim has a post-mortem row there, dated on or after it. `reasoning.repeat-failure`
checks both (`modules/reasoning/repeat-failure/README.md`).

**One row per buy or add (a lot).** `Sets at buy` and `Policy at buy` are the set editions and the multi-set policy in force
on the lot's date (DESIGN.md §3.6), in canonical form; `criteria/evaluate.py` judges B6's at-purchase limb per lot under
them, and refuses a `Policy at buy` that does not parse (the ledger is the record and is never guessed).

**Share counts are the decision; dollar figures drift.** State the as-of of the prices you sized against.

## Holds — explicitly, with reasons
A hold you can defend is a decision. A position you forgot to mention is not.

## Unverified lines — name them
Any line resting on an estimate rather than a filing. **Say what was not checked, so nobody executes it
believing it was.**

## After these trades
| | Before | After |
|---|---|---|
| names failing the screen | n | **0** |
| effective factor count | F | F + k |

**Be honest about that last row.** If every diversifier you found is correlated to the same driver, this
softens concentration rather than fixing it — and the fix is a change to the *mandate*, not to the trade list.
