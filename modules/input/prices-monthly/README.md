# `input.prices-monthly`

A month-end price series with split handling, and the averaged market-cap window that DIC's B1 and B2 (spot **and** a
36-month average) and other sets' averaged denominators need (DESIGN.md §3.5; OQ 10b, chosen (a)).

## What it does
- `series`: from unadjusted trading-day closes, the last trading day of each month, its close as printed and on today's
  basis (divided by every split effective after it), each row traced to its source line.
- `avg-mcap`: the average of month-end close × shares outstanding over the last 36 months (or `--months`). Fewer month
  ends, or a gap, is `N/A·NOTFOUND`, never a shorter average.
- `check`: every value traced to its source row (the deterministic fetcher's mutants, `invented-number` and `wrong-row`).

## What it needs
Files only. **Its source is not chosen** (open row 10b-ii): `N/A·NOT SOURCED`, as no public price source has been chosen or
fetched. Until then it runs on the invented `EX-CO1` fixtures in `fixtures/`, and CI makes no network call. When a source is
chosen, its terms are cited here (F) and the module gains `http_fetch` and that host in `egress`.

## Its honest limits
- It trusts the splits file it is given: a split missing from it leaves the earlier closes on the old basis.
- Shares outstanding are read as the file gives them, on the same date as the close. Mixing an adjusted close with
  unadjusted shares is the error the market-cap window avoids by never adjusting either.
- Dividends are not adjusted for: a total-return series is a different thing.

Clean-room: written fresh from the arithmetic of month-end series and splits, no code copied from any source system.
Proof: `python3 modules/input/prices-monthly/src/prices_monthly.py --selftest`.
