# `input.filings-facts`

Raw duration facts from each 10-Q and 10-K's own XBRL instance, segment members included (kind `filings`; DESIGN.md §8.1, the
kill test's fact fetcher). `criteria.kill-test` reads its output.

## What it does
SEC's companyfacts API drops dimensional (segment) facts, so this reads every 10-Q and 10-K instance a company filed since
`--since`, older submissions pages included, and writes one CSV row per fact and per filing that carried it:
`ticker, concept, member, start, end, value, accession, form, filed, eid` (`member` is `''` for a consolidated fact; `eid` is
the instance's own URL).
- **Every version is kept**: a later filing's prior-year column can restate a figure; the reader picks the basis.
- **No Q4 is derived** here; the reader does it (the year less nine months), so its mutant can be caught there.
- A segment member is kept only when the context is that one segment axis, optionally crossed with
  `ConsolidationItemsAxis = OperatingSegmentsMember`; a segment crossed with any other axis is dropped.
- Instant (balance-sheet) facts only with `--instant`.
- `check`: every row's value equals a fact of that concept, member and period in the instance its eid names.

## What it needs
`SEC_USER_AGENT` (none is shipped; without it every fetch is refused), and `--universe U.json`, the declared universe
(`{"universe": [{"ticker": "EX-FF1", "cik": 9000101}]}`): a TICKER:CIK it does not declare is refused before any fetch. Output goes to `data/input.filings-facts/<T>.csv` and
raw responses to `data/input.filings-facts/cache/`, runtime data never committed; `--out` is refused anywhere else.

```
export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
python3 modules/input/filings-facts/src/filings_facts.py EX-FF1 9000101 --universe U.json --concepts us-gaap:Revenues,us-gaap:GrossProfit \
    --member-re SegAlpha --since 2024-06-01 --root .
python3 modules/input/filings-facts/src/filings_facts.py check --facts data/input.filings-facts/EX-FF1.csv --root .
```

For example, on the recorded cache `EX-FF1`'s Q1-2025 segment gross profit appears twice: 16.40M as first filed
(2025-05-08) and 15.52M in the Q1-2026 10-Q's prior-year column (2026-05-07).

## Its honest limits
- It takes the first instance file in a filing's index (`*_htm.xml`, else the first non-linkbase `.xml`).
- Values are read as printed in the instance (its `decimals` attribute is not applied); units are not checked.
- A company that tags segments on an axis other than `...SegmentsAxis` yields consolidated facts only.

Fixtures: `fixtures/cache/` and `fixtures/universe.json`, one invented company (`EX-FF1`), written by
`fixtures/make_fixtures.py`; nothing in them was fetched. Proof: `--selftest` (16 checks) and `--mutants` (9, each caught).
