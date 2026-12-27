# `input.filings-events`

Watches SEC EDGAR for each declared company's material filings and queues each one once, so a coordinator can dispatch the
read (kind `filings`; DESIGN.md §8.1, the events port).

## What it does
- **The CIK check first.** Every `ticker`/`cik` in the universe file must match SEC's `company_tickers.json`, or the watch
  exits 3 before polling: a company watched on a CIK it no longer files under is never read.
- **Every filing since the last poll**, not the newest 15.
- **The material set:** 8-K items 1.01 1.02 2.01 2.02 2.03 2.04 2.05 2.06 3.02 4.01 4.02 5.01 5.02; an 8.01 or 9.01 8-K
  carrying an EX-99 exhibit (a results release filed without Item 2.02); large-holder, resale and late filings; 10-Q and
  10-K. Form 4s and routine 8-Ks (5.07 alone, 7.01 alone, 8.01 with no EX-99) are not.
- **The watch queue**, `data/input.filings-events/watch_queue.tsv`: append-only, keyed on the accession (a restart queues
  nothing twice), each row `OPEN` with its document URL and `src`, the submissions row it was read from. The queue is
  refused anywhere else. The module writes no ledger row and no verdict.

## What it needs
- `SEC_USER_AGENT`: SEC asks every automated client for a User-Agent naming the requester and a contact address. None is
  shipped; without it every fetch is refused.
- A universe file: `{"universe": [{"ticker": "EX-EV1", "cik": 9000001}, ...]}`. No company is named in code.

```
export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
python3 modules/input/filings-events/src/filings_events.py 2026-07-01T00:00:00.000Z --universe U.json --root . --once
python3 modules/input/filings-events/src/filings_events.py check --queue data/input.filings-events/watch_queue.tsv --cache sec.json
```

For example, on the recorded cache a poll since 2026-07-01 queues `EX-EV1`'s 8-K Item 1.01 of 2026-07-09 behind 45 newer
Form 4s, and `EX-EV3`'s 8-K tagged 9.01 only, whose index carries an EX-99.1, as `release without 2.02`.

## Its honest limits
- It reads each company's `recent` submissions block: a poll gap longer than that block (about 1,000 filings) misses the
  older filings.
- "Material" is the item list above; an 8-K whose importance lies in an item outside it is not queued.
- It queues; it reads nothing. Whether a queued filing matters is the reader's call.

Fixtures: `fixtures/sec.json` and `fixtures/universe.json`, three invented companies (`EX-EV1`, `EX-EV2`, `EX-EV3`), written
by `fixtures/make_fixtures.py`; nothing in them was fetched. Proof: `--selftest` (22 checks) and `--mutants` (10, each caught).
