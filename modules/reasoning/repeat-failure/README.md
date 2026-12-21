# `reasoning.repeat-failure`

The repeat-failure check: no recorded failure is hit twice (DESIGN.md §8.1, a port at §8.3 step 7; kind `audit`).

## What it does
It reads two ledger files, `LEDGER/failures.md` (the failure record, from `LEDGER/failures.template.md`) and
`LEDGER/trades.md` (from `LEDGER/trades.template.md`), and fails when:
1. a flag row has no ID (`RF-NN`), no gate (BLOCK / ANSWER / WATCH) or no dated case, or the record has no `ADOPTED:` line;
2. a post-mortem row cites a flag that does not exist, or none without `none (<reason>)`;
3. a flag cited by two or more post-mortem rows has an empty "Gate now";
4. a buy-side ticket (BUY, ADD, PURCHASE, OPEN, SWITCH) in a section dated on or after `ADOPTED`, or undated, has no
   complete `RED-FLAGS <#>:` line in its own section covering every BLOCK and ANSWER flag;
5. a post-adoption table lists tickers and shares with no readable side column (fail closed);
6. a sell-side ticket (SELL, TRIM, REDUCE) from that date has no post-mortem row for its ticker dated on or after it.

```
python3 modules/reasoning/repeat-failure/src/repeat_failure.py --root .          # the fork's own LEDGER/
python3 modules/reasoning/repeat-failure/src/repeat_failure.py --failures F --trades T
python3 -B modules/reasoning/repeat-failure/src/repeat_failure.py --selftest
```
Exit 0 is a pass, 1 lists the problems, 2 is a missing file. It writes nothing and makes no network call.

Example, on the invented `fixtures/ledger_bad/`:
```
RED-FLAGS: SELL 1 (EX-LLL, undated) has no post-mortem row dated on or after it
RED-FLAGS: BUY 2 (EX-JJJ): RF-02 (BLOCK) must be `clear (<reference>)`, got "hit"
repeat_failure: FAIL (2 problem(s))
```

## Its proof
`--selftest` runs 34 cases on invented ledgers, the two fixture ledgers (`fixtures/ledger_good/`, `fixtures/ledger_bad/`)
and the shipped templates (which must pass), checks that every ticker the fixtures name is in the declared universe
(`fixtures/universe.json`, `EX-` names only), and then runs **three broken checkers**, each of which must get at least one
case wrong: BLOCK hits ignored, dispositions matched by prefix (`clearly hit` read as `clear`), and ticket lines keyed by
ID only (a line in another section covering a new ticket). `scripts/harness-selftest.sh` also patches each break into a
copy of the script and requires the selftest to fail.

## Its honest limits
- It checks that a reference, a number, a source and a date are present, not that they are true: `clear (abc)` passes.
  The reviewer of the trade PR is the check on content.
- A ticket counts as post-adoption when its section is dated on or after `ADOPTED`, is undated, or sits above the
  ledger's first pre-adoption heading. A ticket added under an old dated heading is not caught.
- It does not check the investment case behind a buy (`LEDGER/theses.md`); a fork that wants that adds a flag and a
  check of its own.
