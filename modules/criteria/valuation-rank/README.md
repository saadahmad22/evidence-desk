# `criteria.valuation-rank`

Fundamentals, valuation and a transparent composite rank for every name of a **declared universe** (a lens, kind `lens`;
P1's valuation-and-rank port, DESIGN.md §8.1-§8.3 step 7). No model reads a number: each figure is parsed from an SEC
response (`input.sec-companyfacts`) or a month-end row of `input.prices-monthly`, or it is null with a reason and a
registry gap code (`_CORE.md` §B3).

**A shortlist, never a decision.** A high rank is arithmetic on filed numbers and month-end prices. It is not an
investment case (§1.3: why the business compounds, evidence the edge is real, valuation against growth, the next dated
test, a kill condition, why it beats the core holding or waiting), and it reads no criteria set.

## Inputs (each an argument)
- `--universe U.json`: `{"universe": "universe/1", "names": [{"symbol": "EX-VR1", "cik": 9990001, "criteria":
  {"ex-set": "data/criteria/ex-set/EX-VR1.json"}, "source": "..."}]}`. Only those four keys: a holding field (`shares`,
  `weight`, `account`, ...) is refused. `criteria` is the fork's own per-set reference, carried to the outputs as given,
  never read or scored.
- `--prices DIR`: `<symbol>.series.jsonl` from `input.prices-monthly series`, and `<symbol>.splits.csv`, the splits file
  that series was built with. A series whose `close / close_adj` disagrees with the splits file is unscorable.
- `--cache DIR` (default `<root>/data/input.sec-companyfacts/<as-of>/`), `--as-of YYYY-MM-DD` (default today),
  `--offline` (the cache only, no `SEC_USER_AGENT` needed).

## What it computes
Revenue and EPS CAGR (3y, 5y), operating margin (each year, 5-year average, OLS trend), FCF and FCF margin, a ROIC proxy,
the annualised diluted-share change, market cap, EV, trailing P/E (filed, and on EPS at the statutory 21%), EV/EBIT, FCF
yield (TTM and fiscal year), P/S, and today's P/E within its own five fiscal-year-end range. The rank: six quality and
three valuation percentiles over the universe, composite = 50% quality + 50% valuation, a missing component at the
neutral 50, EBIT or EPS <= 0 scored the worst multiple, and two sensitivities (FY FCF; the filed EPS). The method in
full is the module docstring of `src/valuation_rank.py`.

```sh
python3 modules/input/prices-monthly/src/prices_monthly.py series --daily EX-VR1.daily.csv --splits EX-VR1.splits.csv > prices/EX-VR1.series.jsonl
python3 modules/criteria/valuation-rank/src/valuation_rank.py run --universe universe.json --prices prices/ --root .
```
Outputs, under `<root>/data/criteria.valuation-rank/<as-of>/` (private data): `valuation.json` (every record, with
`gaps`), `rank.json`, `RANK.md`. **Writes stay under `<root>/data/`** (DESIGN.md §8.2, Paths): an `--out` outside
`<root>/data/criteria.valuation-rank/`, or a cache that would be written (online) outside
`<root>/data/input.sec-companyfacts/`, is refused (exit 2). An `--offline` cache is only read, so a recorded cache may sit
anywhere. An `--out` that holds files is refused without `--update`.

## Traced
Before anything is written, every period value, cash, equity, cover count and price is checked against the fact or row
it cites (`trace()`): `invented-number` (no such fact or row) and `wrong-row` (another period, tag or row) stop the run,
nothing written. Both are the self-test's mutants; `--mutants` breaks fourteen rules in a copy, and each counts as
caught only when a named check fails with no traceback.

## What the port left out (§8.1: a port that duplicates is not ported, and §8.2)
- **The desk's universe** (its watchlist rows, held positions, named tickers) and the held / candidate split: a declared
  universe file replaces it, and no output carries a holding.
- **Halal headroom** read from ledger rows: a criteria status is the fork's, carried only as the reference it gives.
- **Total returns and the benchmark fund comparison**: they need a dividend-adjusted series, which no public module
  carries; they were never rank inputs.
- **The vendor earnings date and the vendor close cross-check**: a vendor fetch, never a rank input. The next dated test
  belongs to the investment case.
- **Daily closes from a price vendor**: `input.prices-monthly` replaces them (OQ 10b). A fiscal year-end inside a month (a
  52/53-week calendar) reads the month-end close within 7 days after it, said so in that row's `close_basis`.
- **Spin-off classification of a vendor's split events**: the splits file is declared share splits only; a spin-off is
  not a split and must not be in it.
- **The partial refresh (`--only`, carrying other names from a base pass)**: a performance feature for a large
  universe; the cache already makes a rerun cheap. Not ported.

## Honest limits
- The debt figure is for EV and the ROIC proxy only, never a screen's numerator (that is `criteria.sec-lens`).
- The ROIC proxy uses ending capital, the statutory 21%, and nets cash only.
- TTM EPS is FY + YTD - prior YTD, an approximation when the share count moves.
- Percentiles are relative to the universe given: better than these peers, not good in absolute terms.

Proof: `python3 modules/criteria/valuation-rank/src/valuation_rank.py --selftest` and `--mutants`, on the recorded
fixtures (`fixtures/`: nine invented `EX-VR` filers, invented CIKs and numbers, written by `fixtures/make_fixtures.py`).
