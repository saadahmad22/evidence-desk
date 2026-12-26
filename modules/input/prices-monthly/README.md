# `input.prices-monthly`

A month-end price series with split handling, and the averaged market-cap window that DIC's B1 and B2 (spot **and** a
36-month average) and other sets' averaged denominators need (DESIGN.md §3.5; OQ 10b, chosen (a)).

## What it does
- `series`: from unadjusted trading-day closes, the last trading day of each month, its close as printed and on today's
  basis (divided by every split effective after it), each row traced to its source line.
- `avg-mcap`: the average of month-end close × shares outstanding over the last 36 months (or `--months`). Fewer month
  ends, or a gap, is `N/A·NOTFOUND`, never a shorter average.
- `check`: every value traced to its source row (the deterministic fetcher's mutants, `invented-number` and `wrong-row`).

## The market-value inputs (`src/price_inputs.py`)
What `scripts/run_s.py` uses for `dic-screen` B1 and B2: the operator's `INPUTS/prices.csv` (recent close, and month ends
the filings do not reach), month-end closes derived from SEC fund filings (NPORT-P: value ÷ share balance, each with its URL
and quote) and the filer's cover share counts by date. SEC's site says its information "may be copied or further
distributed by users of the web site" (https://www.sec.gov/about/privacy-information, read 2026-12-23). The file format and
every case that prints a typed N/A are in the script's header and in SETUP.md section 2b.
Proof: `python3 modules/input/prices-monthly/src/price_inputs.py --selftest` (mutants `exfil-position`, `invented-number`,
`short-average`, `split-unlisted`, `two-classes`, `conflict-blind`, `stale-spot`, `adr-passes`, `ratio-any`, `blank-class`,
`unread-cover`, `shared-name`, `cusip-trusted`, `early-close`, `jump-blind`, `self-check`, `split-twice`, `split-since-count`,
`count-loose`, `two-splits`, `split-closes-blind`, `split-month-blind`, `closes-loose`, `weekend-split`, `adjusted-used`,
`sheet-stale`, `ratio-short`, `name-loose`, `name-prefix`, `excuse-back`, `spot-own-count`). The self-test ends with 6,000 invented
companies whose true market values are known, one fault planted in each; none may print PASS where the truth is FAIL, except the case
below. `--random N SEED` runs more of them.

**The one false PASS it cannot see:** a reverse split since the newest cover count (or shortly before it, if that cover still prints the old count) that you did not list, when the closes move by less
than 1.7×. The report prints it beside every computed B1 and B2. A real move of 1.7× or more in one month is `N/A·CONFLICT`, always:
about one name in six loses its 36-month average to this rule.

## What `prices_monthly.py` needs
Files only. **It has no daily price source** (open row 10b-ii): `N/A·NOT SOURCED`, as no public daily quote source has been
chosen or fetched. It runs on the invented `EX-CO1` fixtures in `fixtures/`, and no test makes a network call. When a source is
chosen, its terms are cited here (F) and the module gains `http_fetch` and that host in `egress`.

## Its honest limits
- It trusts the splits file it is given: a split missing from it leaves the earlier closes on the old basis.
- Shares outstanding are read as the file gives them, on the same date as the close. Mixing an adjusted close with
  unadjusted shares is the error the market-cap window avoids by never adjusting either.
- Dividends are not adjusted for: a total-return series is a different thing.

Clean-room: written fresh from the arithmetic of month-end series and splits, no code copied from any source system.
Proof: `python3 modules/input/prices-monthly/src/prices_monthly.py --selftest`.
