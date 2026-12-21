# `criteria.depth-check`

A lens that measures what a deep dive covers, not its length or citation count. It counts what is in the report, section
by section, and prints the evidence it counted.

## What it looks at
| Check | Passes when |
|---|---|
| H1 long-run history | a table of at least min(10, years filed) fiscal years, the downturns in its span (2008/2009, 2020) discussed in prose, 3+ citations |
| H2 capital allocation and management | acquisitions, buybacks, management and guidance against delivery addressed, 4+ distinct guidance quarters, 4+ citations |
| D1 industry and direction | market size and growth, 4+ citations |
| D2 scenarios | bull, base and bear each with a value per share, and a reverse DCF |
| CALLS | the two latest earnings calls the documents name were both read; a search, a 404 or a typed gap names a call without reading it |
| PANEL (X3) | 8+ panel rows with an E-id, 2+ of them bear cases |
| MOAT (X4) | 3+ competitors named with a listing, a moat test, 15+ lines |

Every section needs 12+ non-empty lines; an empty heading fails. A sourced `N/A·NOTFOUND` lowers H1's floor to 3 rows (only
without `--history`) and H2's to 2 quarters, never to 0.

## Example (invented fixtures)
```
python3 modules/criteria/depth-check/src/depth_check.py modules/criteria/depth-check/fixtures/EX-CO1_deep.md \
    --history modules/criteria/depth-check/fixtures/EX-CO1.history.json
...
DEPTH GATE: PASS
python3 modules/criteria/depth-check/src/depth_check.py modules/criteria/depth-check/fixtures/EX-CO2_shallow.md
FAIL H1: 2 fiscal years in its table (need 10), ...
DEPTH GATE: FAIL (H1, H2, D1, D2, CALLS, PANEL, MOAT)
```
`--history` takes an `input.filings-history` record: its `years` field (years the company has filed) sets H1's floor, so a
recent listing is held to the years it has. A record cited by its path (`data/input.filings-history/EX-CO1.md`) counts as a
citation.

## Its honest limits
- It counts structure and citations; it does not read whether a claim is true. A report can pass with wrong numbers: the
  evidence rules and the adversarial verifier are for that.
- Section headings are matched by their ids (H1, H2, D1, D2, X3, X4) or their names; a report with other headings fails.
- It decides no criteria verdict and reads no holding: exit 0 is PASS, 1 FAIL, 2 a usage error.

Proof: `--selftest` (30 invented variants of one passing report, and the two fixture files) and `--mutants` (13 checks broken).
