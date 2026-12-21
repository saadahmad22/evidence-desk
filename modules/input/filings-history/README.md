# `input.filings-history`

A company's long-run annual record from SEC XBRL companyfacts: one row per fiscal year, ten years and more where the company
has filed them, every cell tied to the accession and us-gaap tag of the annual filing it came from. Read by the depth-check
lens (`criteria.depth-check`, its H1 check) and by any reader that needs a long run of revenue, margins, cash flow and capital
allocation rather than the last two years.

## What it does
- `build --universe U.csv [--tickers T ...] [--root DIR]`: for each name in the declared universe (CSV `ticker,cik,name`), one
  GET of `https://data.sec.gov/api/xbrl/companyfacts/CIK<cik>.json`, then `<root>/data/input.filings-history/<T>.json` and
  `<T>.md`. The raw file is kept under `data/input.filings-history/raw/`, so the same run replays offline.
- `build ... --cache DIR`: the same, from `DIR/CIK<cik>.json`, with no network call.
- Columns: revenue and growth, operating income and margin, net income, OCF, capex, FCF and FCF margin, an ROIC proxy
  (operating income x 0.79 over debt + equity - cash), diluted shares, buybacks, dividends, acquisitions, debt, equity, cash;
  5- and 10-year revenue CAGRs.

## Its reading rules (each pinned by a self-test case and a mutant)
- The **latest** annual filing that reports a year wins, across synonym tags: a restatement wins, and a value one filing
  tags on the wrong year's context gives way to the right one.
- Only full-year flows (350-380 days) ending on the fiscal year end: a quarter ending on the year end is never the year.
- No capex tag is a blank FCF, never OCF. A value companyfacts does not carry is null (N/A·NOTFOUND), never zero.
- Fiscal-year labels follow the company's own usage (a year ending 2026-01-31 is FY2025 when its filings say so), and
  comparatives in a first filing after a listing are kept as years.
- Two revenue synonyms that disagree inside one filing are recorded in `revenue_tag_conflicts` (N/A·CONFLICT until the
  income statement is read), and the `.md` says so in its header.

## Example (the recorded fixtures, invented companies)
```
python3 modules/input/filings-history/src/filings_history.py build --universe modules/input/filings-history/fixtures/universe.csv \
    --root /tmp/fh --cache modules/input/filings-history/fixtures/cache
EX-CO1: 13 years (2013..2025)
EX-CO2: 6 years (2020..2025)
EX-CO3: 3 years (2022..2024)
```

## What it needs
`SEC_USER_AGENT` (your name or organisation and a contact address, as SEC's fair-access policy asks) for any network run; there
is no default, and the module refuses to start without it. Offline `--cache` runs need nothing. A universe file: a ticker not
in it is a usage error, never a guessed CIK.

## Its honest limits
- It reads what companyfacts holds. A company that changed its revenue tag mid-history, or reports outside us-gaap (IFRS
  filers), can show gap years; they are listed, never filled.
- The ROIC proxy uses a flat 21% tax rate and year-end capital; it is a proxy, not a reported figure.
- A gap code: a failed fetch is N/A·NOTOOL with the URL tried; HTTP 404 (no companyfacts file) is N/A·NOTFOUND.

Proof: `--selftest` (the reading rules on fixed facts and the recorded cache) and `--mutants` (each rule broken on a copy).
