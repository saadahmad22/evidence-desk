# `input.sec-companyfacts`

A filer's SEC XBRL facts, cached response by response (kind `filings`). The fetch half of `criteria.valuation-rank`,
ported with it (DESIGN.md §8.2: a fetcher a port depends on ports with it, into the filings input). The code is
`scripts/sec_companyfacts.py`, not under this module: §8.2's import rule lets a port import the standard library and
`scripts/` only, so a fetcher the lens calls in-process lives in `scripts/` and this manifest wraps it, the pattern
`input.sec-filings` already uses for `scripts/sec_balance_sheet_screen.py`.

## What it does, per CIK
- **companyfacts** (`data.sec.gov/api/xbrl/companyfacts`) and the **submissions list** (`data.sec.gov/submissions`), as served.
- **companyfacts can lag EDGAR by a quarter.** A 10-Q or 10-K on the submissions list that companyfacts holds no fact
  from is read from its own XBRL instance (the filing's `index.json` names it) and its non-dimensional facts are merged
  in, flagged `COMPANYFACTS_LAGGED`. One that cannot be read flags `STALE_COMPANYFACTS`, and the reader treats the filer
  as unscorable rather than score last quarter as this one.
- **The cover count of a filer with several share classes** (tagged per class, which companyfacts omits): read from the
  latest filing's instance, its class rows kept, `COVER_SHARES_SUMMED_BY_CLASS`.
- **A capex line under the filer's own element** (`capex_ext`): read from the latest 10-K and the 10-Q after it; used
  only when exactly one element reads as a purchase of property and equipment.

## The cache and the boundary
- Every body is kept as received, gzipped, at `<cache>/<kind>/<key>.gz`; a saved response is re-read, never fetched
  again. `fetch_log.json` records URL, bytes, sha256 and time, never the User-Agent. The default cache is
  `<root>/data/input.sec-companyfacts/<date>/`, and a cache that is written (any online fetch) must lie inside
  `<root>/data/input.sec-companyfacts/`: anything else is refused (`under_data()`). Offline, a recorded cache is only
  read and may sit anywhere.
- **`SEC_USER_AGENT` is required for any fetch**, and there is no default of any kind (`sec_balance_sheet_screen.user_agent()`).
  Offline (`--offline`) reads the cache only and needs none; a miss is `OFFLINE_NOT_CACHED` (registry: `N/A·NOTOOL`).
- Requests go to `sec.gov` hosts only, by host name; any other host is refused.

## Use
```sh
export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
python3 scripts/sec_companyfacts.py fetch --cik 9990003 --root .     # an invented CIK, for the shape only
python3 scripts/sec_companyfacts.py --selftest
```
The facts it caches are traced value by value by the lens that reads them (`criteria.valuation-rank`'s `trace()`,
whose self-test carries this kind's `invented-number` and `wrong-row` mutants on the `EX-VR` fixtures).
