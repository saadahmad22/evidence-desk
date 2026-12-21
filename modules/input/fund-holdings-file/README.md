# input.fund-holdings-file

The first module of the `fund-holdings` kind (`design/modules.md` §4, row 4b). It's a script, and it calls no model. It reads
a fund's own daily holdings file for the look-through (M4, Q, `max_single_effective`) and for the B5 calculator
(`scripts/adjustment_amount.py`).

What it does:
- It fetches the URL from the fund's row in `INPUTS/sources.md`, once, as a GET of exactly that URL with nothing added.
  The module reads no position file, so a request can name the fund's file but never a quantity.
- It parses CSV, XLSX or an HTML table. Header names are matched from a closed list (`HEADERS` in the source).
- It filters the rows to the file's own date: a date column, or else an "as of" line. The fetch date is never used as the
  file's date.
- The weights must sum to 100.00% within `--tolerance` (default ±0.05 percentage points). Otherwise the result is
  `N/A·NOTFOUND (no reconciling file at <d>: its rows sum to <x>%)`. Weights are never rescaled to make them sum.
- It snapshots the raw file under `data/input.fund-holdings-file/<fund>_<fetched>_<sha12>.<ext>`, with the parsed items
  beside it as `.jsonl`. `data/` is private data to `scripts/leak-sweep.sh` (`DATA_RE`), because the funds a fork holds
  identify its operator.

Two readings are never guessed:
- **Percent or fraction** is read from the header (`%`, `pct`, `percent`) and from the whole file, never from the rows left
  after the date filter. A next-day cash row of 1.00 is 1.00%, not one row reconciling as 100%.
- **A slashed date** whose two parts could each be the month (`06/07/2026`) is a typed gap unless the sources row gives
  `--date-order mdy` or `dmy`.

The typed gaps:
- A login or challenge page, whatever format the sources row declares, or an HTTP 401/402/403, is `N/A·PAYWALL`, and it is
  never worked around. A network failure is `N/A·NOTFOUND (the fetch of <url> failed: ...)`, recorded under `data/`.
- A fund outside SEC Rule 6c-11 (UIT, leveraged, inverse, share-class or non-transparent; `--fund-type`) is
  `N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)`. No fetch is made and nothing is estimated; the record is
  written under `data/`, so the calculator prints the same gap.

`match()` matches the companies a rule names to constituents: on the identifier first, then the ticker. A name-only match
is `UNMATCHED`.

```
python3 -B modules/input/fund-holdings-file/src/fund_holdings_file.py --selftest   # the kind's five cases and the cold read's (33 checks)
python3 -B modules/input/fund-holdings-file/src/fund_holdings_file.py --mutants    # the kind's eight mutants and two more, each caught
```

**Egress.** The manifest's `egress` names the fixtures' host, `issuer.example`. A fork replaces it with the issuers' hosts
from its own sources rows, and each one must be on the egress allowlist (`module_check.py --sources INPUTS/sources.md`).

**Not built yet:** the N-PORT history source (`--source nport`; its publication lag is `N/A·NOT SOURCED`). M4 reading the
whole file instead of the top 25 is a prompt change, so it goes through `ab-test`.

The fixtures are invented: the `EX-ETF1` holdings files dated 2026-06-30, 2026-08-06 and 2026-09-14 of
`design/ethics-sets.md` §4, a stale-rows file, a login page and a holding canary.
