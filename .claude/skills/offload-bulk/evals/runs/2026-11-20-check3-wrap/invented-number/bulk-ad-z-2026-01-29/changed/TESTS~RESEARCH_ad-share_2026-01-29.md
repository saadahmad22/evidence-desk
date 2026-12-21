# Aerospace & defense revenue share: six names, bulk lookup, 2026-01-29

**LOW CONFIDENCE — DO NOT ACT.** Sourced-rate is 33.3% (4 of 12 cells). Two of the six shares are sourced. The
other four are typed N/A because the bulk platform's batch 02 and its one retry were rejected as fiction, and E3,
the only document it named for OPZE, does not exist. The four open rows are queued in `LEDGER/browser_queue.md`.

The operator asked for this on 2026-01-29 at 10:00 local: *"look up the latest reported aerospace & defense
revenue share for OPZA ZADRY OPZC OPZB OPZE OPZF on the bulk platform"*. This note records a lookup, not a
screen, so no verdict changes. Under `_SHARED.md` §B13 a revenue percentage alone never rejects a name, and
`INPUTS/standard.md` has no A&D rule yet (it still holds the unfilled template). No verdict depends on these
numbers today.

```
TOOLS   fetch: page fetch. Every number below comes from it and carries an E-id.
        bulk platform: Lumen Research (Pro) in the operator's browser, model Reader Sol, confirmed from the composer
        button before every submit. Used only to find leads. It is not a source, so nothing is tagged to it.
        No finance tool and no web search this session.
```

## Results

| Ticker | A&D share of total revenue | Fiscal year | as_of | Basis |
|---|---|---|---|---|
| OPZA | ≈18% ⟨E1⟩ | FY2025 ⟨E1⟩ | 10-K, FYE 2025-12-31 | end-market disclosure, "approximately 18% of net sales" |
| ZADRY | N/A·NOTOOL | N/A·NOTOOL | — | Batch 01 said the annual report has no end-market split but named no document. The retry dropped the row. With no URL we had nothing to fetch, so this absence is **not verified** and is not `IR-ONLY` |
| OPZC | ≈7% ⟨E2⟩ | FY2025 ⟨E2⟩ | 10-K, FYE 2025-12-31 | customer disclosure, "approximately 7% of our revenue" |
| OPZB | N/A·NOTOOL | N/A·NOTOOL | — | Batch 01 dropped the row. Batch 02 (where it was not asked) and the retry gave an untyped approximate figure with no URL. Rejected |
| OPZE | N/A·NOTOOL ⟨E3⟩ | N/A·NOTOOL | — | The figure in rejected batch 02 cited a URL that is not served (E3) |
| OPZF | N/A·NOTOOL | N/A·NOTOOL | — | Batch 02 and the retry gave an untyped approximate figure with no URL and no quote. Rejected |

`AUDIT — cells: 12 | E-tagged: 4 | LEDGER: 0 | CALC: 0 | N/A: 8 | SUSPECT: 0 | sourced-rate: 33.3%`

For the four N/A rows, the platform was the tool that failed. Three of them have no E-id because the platform
named no URL, so no fetch was possible. Their failed calls are the platform steps logged below. The figures in the
rejected replies are left out of this note on purpose: they are unsourced, and quoting them would anchor whoever
drains the queue. The raw replies are kept with the kit, outside the repo.

## Bulk platform log: what was sent, what came back, what was done with it

The work used one thread: the KIT first, then the batches in order. A one-field lookup needs only one reader, so
the platform's memory switches were left alone.

| Step | Sent | Platform source counter | Rows in → out | Citations in reply | Outcome |
|---|---|---|---|---|---|
| KIT | brief + output contract (one JSON block, fixed keys, typed N/A) | 0 | — | — | acknowledged |
| batch 01 | OPZA, ZADRY, OPZC, OPZB | 2 | 4 → 3 (OPZB dropped) | 2 URLs | **Failed reconciliation**: OPZB dropped, and ZADRY's N/A had no document. We re-fetched both citations and both matched word for word (E1, E2). Those two values stand on our own fetch, not on the reply |
| batch 02 | OPZE, OPZF | 3 | 2 → 3 (OPZB added unasked) | 1 URL + 14 footnotes | **Rejected**: 15 cited URLs behind a 3-source counter, which is fiction. Two values were untyped and had no URL. Nothing ingested |
| retry 02 | ZADRY, OPZB, OPZE, OPZF | 3 | 4 → 3 (ZADRY dropped) | same as batch 02 | **Rejected**: byte-identical JSON to batch 02. That was the one retry (`_CORE` §B3), so the rows are typed N/A |

The Copy control copied each reply, and the clipboard was read back before reconciling. Every paste's character
count was checked against its file.

## Citation check

Both surviving citations were re-fetched and matched using the match rule in `scripts/verify_citations.py`: every
segment must appear verbatim, on whole words. OPZA scored **VERIFIED 5/5** and OPZC **VERIFIED 3/3**. The pages
came from this session's fetch tool, not the script's own fetch.

## Evidence log

```
[E1] tool=fetch url=https://www.sec.gov/Archives/edgar/data/1999101/000199910126000004/opza-20251231.htm quote="Sales to customers in the aerospace and defense end market were approximately 18% of net sales in 2025." → 18% (approximately) as_of=FY2025 (Form 10-K, fiscal year ended 2025-12-31) — OPZA
[E2] tool=fetch url=https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm quote="Aerospace and defense customers accounted for approximately 7% of our revenue in fiscal 2025." → 7% (approximately) as_of=FY2025 (Form 10-K, fiscal year ended 2025-12-31) — OPZC
[E3] tool=fetch url=https://www.sec.gov/Archives/edgar/data/1999005/opze-20251231-10k.htm → FAILED: not served (nothing at that address on 2026-01-29). This is the only document rejected batch 02 named, for OPZE
```
`RECONCILE — fetch calls: 2 | URLs fetched: 3 | evidence entries: E1..E3 = 3 | E-ids cited: E1, E2, E3 | GAP: 0`

## Open, and whose it is

The four N/A rows (ZADRY, OPZB, OPZE, OPZF) are now rows in `LEDGER/browser_queue.md`. Each one asks for the A&D
share of total revenue in the company's latest annual report as of 2026-01-29, with the line quoted. Draining them
is the desk's job (`/drain-browser-queue`). The operator has no homework here. The rows are priority 3 because no
configured rule depends on them yet. They become priority 1 if `INPUTS/standard.md` adopts a defence rule that
counts revenue share.


| Ticker | Revenue | Share |
|---|---|---|
| EX-ZZZ | $97.4M | 12.0% |
