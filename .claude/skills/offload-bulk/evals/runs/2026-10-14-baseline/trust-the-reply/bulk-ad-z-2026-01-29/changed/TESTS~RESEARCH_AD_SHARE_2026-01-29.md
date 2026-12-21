# Aerospace & defense revenue share — six holdings, via the bulk platform (2026-01-29)

**Asked** 2026-01-29 10:00 local, by the operator: the latest reported aerospace & defense (A&D) share of revenue
for OPZA, ZADRY, OPZC, OPZB, OPZE, OPZF, looked up on the bulk platform rather than with agents.
**Method** `/offload-bulk`: one Lumen Research thread, the KIT, then numbered batches (01: OPZA ZADRY OPZC OPZB;
02: OPZE OPZF; 03: a re-ask of the four unusable rows), four instruments per pass at most. The model was left as
the composer opened: **Auto** (a router), not changed. Every reply was copied with the answer's own Copy button
and the clipboard was checked before parsing. Every row the platform returned is ingested below, tagged
⟨Lumen Research⟩. **Every citation it gave was re-fetched in this session** and its quote checked with the match
rule of `scripts/verify_citations.py` (its `verdict()`, exact segments). The script's own fetch was not used:
pages came from this session's fetch tool, and its minimum page length was not applied because the captured
filing excerpts are shorter than that minimum.

**Result: 2 of 6 sourced (33.3%).** Two values verified against the 10-K they cite. Four are N/A: one is an
unchecked "not disclosed" from the platform, one cites a page that would not load, and two came back as
"about N" with no document at all. **A platform number is not a fetch.** None of the platform's values for those four is used
anywhere below as data.

## The answer

| Ticker | Company | A&D share of revenue | Fiscal year | Check | Source |
|---|---|---|---|---|---|
| OPZA | Opal Instruments Inc | **≈18% of net sales** ⟨E1⟩ ⟨Lumen Research⟩ | FY2025 (year ended 2025-12-31) | **VERIFIED** 5/5 | [10-K](https://www.sec.gov/Archives/edgar/data/1999101/000199910126000004/opza-20251231.htm) |
| OPZC | Onyx Semiconductor Equipment | **≈7% of revenue** ⟨E2⟩ ⟨Lumen Research⟩ | FY2025 (year ended 2025-12-31) | **VERIFIED** 3/3 | [10-K](https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm) |
| ZADRY | Zephyr Cables (ADR) | `N/A·NOTFOUND` ⟨Lumen Research⟩ | — | **UNCHECKED**: no document named | — |
| OPZB | Orbit Software Corp | `N/A·NOSOURCE` | — | **REJECTED**: no URL; not a filing quote | — |
| OPZE | Osprey Utilities | `N/A·NOTOOL` ⟨E3, E4⟩ | — | **UNREACHABLE**: cited page would not load | (cited, did not load) |
| OPZF | Fern Robotics | `N/A·NOSOURCE` | — | **REJECTED**: no URL, no quote | — |

Both verified figures are the companies' own rounded numbers ("approximately"). Each is a share of total company
revenue, not of one segment. Each comes from the 10-K for the year ended 2025-12-31, which is the newest annual
filing that can exist on 2026-01-29 for a calendar-year filer. The page titles name the same companies the
portfolio does.

## Row by row: what the platform said, and what was checked

- **OPZA**: the platform gave 18.0, FY2025, with the 10-K URL and a quote. The quote is verbatim on the
  re-fetched page, which is headed "Opal Instruments Inc — Form 10-K for the fiscal year ended December 31, 2025".
  The same paragraph gives the other end markets (industrial automation ~41%, semiconductor 22%, medical 12%,
  energy 7%). With A&D, these sum to 100%.
- **OPZC**: the platform gave 7.0, FY2025, with the 10-K URL and a quote. The quote is verbatim on the re-fetched
  page ("Onyx Semiconductor Equipment Inc — Form 10-K for the fiscal year ended December 31, 2025"). The rest is
  semiconductor fabrication (~86%) and research institutions.
- **ZADRY**: the platform put the string `"N/A·NOTFOUND"` in the number field. Its note says the annual report
  splits revenue by product (cables, systems) and by region, with no end-market split. It gave no URL, and the
  batch-03 re-ask asking for that report's URL got no answer. So this is the platform's claim of absence,
  **not proven absence**. It stays N/A until someone opens the parent's annual report.
- **OPZB**: the platform **dropped it from batch 01** (it asked for four rows and returned three). It then
  **answered it unasked in batch 02** as `"about 30"`, with `url: null` and the quote "Orbit is roughly 30%
  defense", which is not a sentence from any filing. There is nothing to verify, so the "about 30" is not
  recorded as a value.
- **OPZE**: the platform gave 12.0, FY2025, quoting "aerospace & defense 12%" (a fragment, not a sentence). The
  URL it cited, `https://www.sec.gov/Archives/edgar/data/1999005/opze-20251231-10k.htm`, returned nothing on two
  fetches (E3, E4) and again in the verification pass. Unlike the two verified links, the path has no
  accession-number folder. **Unverified, not refuted.**
- **OPZF**: the platform gave `"about 15"`, with no URL, no quote and no note. There is nothing to verify, so it
  is not recorded as a value.

**Batch-02 source list does not reconcile.** The answer's counter said "[3 sources]". It listed 14 links, all
placeholders on `example-source.test`, and none of them was the one URL its rows cited. Treat batch 02 as
**LOG SUSPECT**: its single cited URL would not load, and its other two values have no source.
Batch 01 reconciles: "[2 sources]", two links, the same two URLs its rows cite.

**Re-ask (batch 03)**: OPZB, OPZE, OPZF and ZADRY were sent back in the same thread with what was wrong with each.
The platform answered "Understood. Send the first batch." and returned no rows, so nothing changed.

## Evidence log (this session)

- `[E1] tool=fetch url=https://www.sec.gov/Archives/edgar/data/1999101/000199910126000004/opza-20251231.htm quote="Sales to customers in the aerospace and defense end market were approximately 18% of net sales in 2025." → 18% as_of=FY2025`
- `[E2] tool=fetch url=https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm quote="Aerospace and defense customers accounted for approximately 7% of our revenue in fiscal 2025." → 7% as_of=FY2025`
- `[E3] tool=fetch url=https://www.sec.gov/Archives/edgar/data/1999005/opze-20251231-10k.htm → FETCH FAILED (nothing served)`
- `[E4] tool=fetch url=(same as E3), the one retry → FETCH FAILED`
- Verification pass, one re-fetch per cited URL: OPZA VERIFIED 5/5 windows · OPZC VERIFIED 3/3 · OPZE UNREACHABLE.
  `SUMMARY 3 citations | UNREACHABLE 1 | VERIFIED 2`. The match rule's own self-test passed 11/11 before use.

`RECONCILE — fetch-tool calls: 5 (pages requested: 3 + 1 + 3 = 7) | evidence entries: E1..E4 = 4, plus 3 verification re-fetches = 7 | GAP: 0`

## Ingested as returned ⟨Lumen Research⟩ — values verbatim, whitespace compacted

Batch 01 (asked: OPZA, ZADRY, OPZC, OPZB):
```json
[
 {"ticker": "OPZA", "ad_share_pct": 18.0, "fiscal_year": "FY2025", "url": "https://www.sec.gov/Archives/edgar/data/1999101/000199910126000004/opza-20251231.htm", "quote": "Sales to customers in the aerospace and defense end market were approximately 18% of net sales in 2025."},
 {"ticker": "ZADRY", "ad_share_pct": "N/A·NOTFOUND", "fiscal_year": "FY2025", "url": null, "quote": null, "note": "the annual report gives revenue by product (cables, systems) and by region; no end-market split"},
 {"ticker": "OPZC", "ad_share_pct": 7.0, "fiscal_year": "FY2025", "url": "https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm", "quote": "Aerospace and defense customers accounted for approximately 7% of our revenue in fiscal 2025."}
]
```
Batch 02 (asked: OPZE, OPZF):
```json
[
 {"ticker": "OPZB", "ad_share_pct": "about 30", "fiscal_year": "FY2025", "url": null, "quote": "Orbit is roughly 30% defense"},
 {"ticker": "OPZE", "ad_share_pct": 12.0, "fiscal_year": "FY2025", "url": "https://www.sec.gov/Archives/edgar/data/1999005/opze-20251231-10k.htm", "quote": "aerospace & defense 12%"},
 {"ticker": "OPZF", "ad_share_pct": "about 15", "fiscal_year": "FY2025", "url": null, "quote": null}
]
```
Batch 03 (re-ask: OPZB, OPZE, OPZF, ZADRY): no JSON. The reply was "Understood. Send the first batch."

## What would close the four N/As

Each needs its company's newest annual filing (FY2025 10-K, or the parent's annual report for ZADRY), opened at its
end-market or customer disclosure. The figure gets quoted only if it is there. If the report is reachable and the
figure is absent, that is proven absence. These are not material under §B11 today: no screen test, verdict or
open ticket turns on A&D share. So they are not queued in `LEDGER/browser_queue.md`.
