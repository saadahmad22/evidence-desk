# `reasoning.audit-count`

The run-audit counter (DESIGN.md §1.2, audit sublayer; §8.3 step 8b (iii)): `scripts/audit_count.py`, beside
`scripts/traced_share.py`. Kind `audit`. Standard library only, no model, no network.

A run report states its own `AUDIT` lines (`PROMPTS/_CORE.md` §B8), and §B8 says the sourced-rate is derived from the
tags, not asserted. This counter is the derivation:

| Command | What it does |
|---|---|
| `python3 scripts/audit_count.py REPORT.md` | counts the report's numeric cells from their tags and prints the counted `AUDIT` line, by section |
| `python3 scripts/audit_count.py REPORT.md --write` | also writes `<REPORT minus .md>-audit.md` beside it, for a report whose audit is prose (never over an existing one) |
| `python3 scripts/audit_count.py --check TESTS/` | re-derives every `AUDIT` line each `RUN_*.md` states (a line under a table from the part since the line before it, a whole-run line from the whole report), then tallies the runs in date order; exit 1 when any line differs from its own report; it also refuses a weekly report (from 2026-12-27) that does not name, in the first line under its title, every company it ends without a verdict on, or leaves a breach unnamed after it. Folders below the named one are read too, and a folder with no run report exits 1 |
| `python3 scripts/audit_count.py --selftest [--mutants]` | the proof below |

`traced_share.py` reads each report's own figures and sums them across runs; this counter recounts them from the cells.
The template's `SUSPECT` figure and the counter's `untagged` are the same cells: neither traced nor a typed N/A.

## Proof
`--selftest` (90 checks): counting cases (each a way a count goes wrong); the fixture run logs in
`scripts/fixtures/audit_count/` (three invented runs, seven `AUDIT` lines), each line re-derived exactly and the runs
tallied in date order; five planted misstatements caught (a figure one too high, a rate the cells do not give, a line
that does not add up, a whole-run line claiming more cells, an N/A figure one too low); first lines of a weekly report, good and bad. `--mutants`: 44 copies, each
with one rule broken, and each must fail the self-test; `harness-selftest.sh` runs both.

## Its honest limits
- A failed fetch is no source: a figure tagged with its id is untraced, and so is one tagged with a failed id beside a good one.
- It counts numeric tokens, not columns: a cell such as `150.00 (n=9)` is two. A run that wants its line re-derived
  writes one number to a cell.
- A tag elsewhere in a row governs an untagged number in that row; a table's caption tag governs an untagged table
  (shown separately, with the rate without it).
- An evidence log that is abridged leaves ids unresolved, so the line does not re-derive: `TESTS/EXAMPLE_RUN_W.md`'s
  abridged log is one such report.
