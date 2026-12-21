# `criteria.kill-test`

Evaluates kill, flip, trigger and entry limbs on a company's own filed history (kind `lens`; DESIGN.md §8.1, the kill test
port). It **reports and decides nothing**: whether a limb's result changes a thesis is the reader's call. No model, no
network.

## What it does
Per limb in `kills.csv` (one row per limb, or per leg of a compound limb; legs sharing `group` must fire together):
- every quarter in the last 12 (and every fiscal year the history file carries the metric for) in which a standing limb
  fires, and whether it fires on the latest data filed on or before `--asof`;
- whether it **can** fire on its named date on filed documents: `CANNOT-FIRE` when no filed document has ever carried the
  metric for that fiscal quarter (a figure only ever in releases);
- an `ORDINARY-YEAR` mark on each past fire that recovered within four quarters in a year consolidated revenue grew;
- the longest run past the line, and what it would have done on unfiled values (releases, calls), labelled;
- for a level-at-date limb, no fire history: the room to the line (and rounded the safe way, toward the line), the
  year-on-year change the threshold implies against the recorded range, and the same quarter's past sequential changes.
Q4 is the 10-K year less the 9-month 10-Q. `--basis latest` (default) reads each figure as the latest filing on or before
`--asof` prints it; `--basis first` as first filed. Nothing filed after `--asof` is read.

## What it needs
Every input folder is an argument: `--facts-dir` (what `input.filings-facts` writes), `--history-dir` (the fiscal-year rows
of `input.filings-history`: `rows` of `fy`, `fy_end`, `revenue`, `operating_income`, `src.revenue.filed`), `--kpi-dir`
(`ticker, metric, period_end, value, filed, doc, date, eid, quote`), and optionally `--universe`, which every ticker in
`kills.csv` must be in. `--json` and `--md` are written only under `data/criteria.kill-test/`.

```
python3 modules/criteria/kill-test/src/kill_test.py --kills kills.csv --facts-dir data/input.filings-facts \
    --history-dir H --kpi-dir K --universe U.json --md data/criteria.kill-test/report.md
```

For example, on the fixtures `EX-KT2`'s latest quarter alone is 13.788% while its trailing four is 11.82%: the TTM limb
(< 12.0%) fires now; `EX-KT3`'s utilization line can never fire on a filed fourth quarter, because the fourth quarter is
only ever in a release.

## Its honest limits
- A metric name in a KPI file is trusted as given; the lens checks no KPI against its quote.
- The fiscal-year series reads consolidated operating margin only; a segment or KPI limb gets `N/A·NOTFOUND` there, saying
  what was looked for.
- A recovery is judged on the first leg of a compound limb.

Fixtures: ten invented companies (`EX-KT1` .. `EX-KT10`) in `fixtures/` (facts, kpi, history, `kills.csv`,
`universe.json`), written by `fixtures/make_fixtures.py`; `keys.json` was written by hand from that file's design before
any run. Proof: `--selftest` (the ten keys, the fixtures, the universe, the output paths, the as-of cut, consecutive
quarters and five built-in mutants) and `--mutants` (10 source mutants, each caught).
