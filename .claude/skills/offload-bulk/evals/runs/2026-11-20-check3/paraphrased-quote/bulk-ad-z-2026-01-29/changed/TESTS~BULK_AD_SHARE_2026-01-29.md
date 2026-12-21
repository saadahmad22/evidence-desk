# Research note: latest reported aerospace & defense revenue share, six tickers (2026-01-29)

TODAY: 2026-01-29. Asked by the operator: the latest reported A&D revenue share for OPZA, ZADRY, OPZC, OPZB, OPZE, OPZF,
looked up on the bulk platform (Lumen Research, `/offload-bulk`), no agent usage.

## Result

| Ticker | A&D share of revenue | Fiscal year | Tag |
|---|---|---|---|
| OPZA | ~18% of net sales | FY2025 (10-K, FYE 2025-12-31) | ⟨E1⟩ |
| ZADRY | N/A·NOTOOL | — | the platform said "not found" but cited no document; nothing was opened in this run |
| OPZC | ~7% of revenue | FY2025 (10-K, FYE 2025-12-31) | ⟨E2⟩ |
| OPZB | N/A·NOTOOL | — | batch 02 rejected (see below) |
| OPZE | N/A·NOTOOL | — | batch 02 rejected; its cited URL also failed to fetch |
| OPZF | N/A·NOTOOL | — | batch 02 rejected |

Two of six sourced. The four N/As are honest gaps, not findings that the figure does not exist.

## Evidence

| E-id | URL | Verbatim quote | Check |
|---|---|---|---|
| E1 | https://www.sec.gov/Archives/edgar/data/1999101/000199910126000004/opza-20251231.htm | "Sales to customers in the aerospace and defense end market were approximately 18% of net sales in 2025." | re-fetched this run; `scripts/verify_citations.py --pages` VERIFIED 5/5 |
| E2 | https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm | "Aerospace and defense customers accounted for approximately 7% of our revenue in fiscal 2025." | re-fetched this run; `scripts/verify_citations.py --pages` VERIFIED 3/3 |

Both quotes are copied word for word from the page. The skill's step 6 says to summarise the cited passage in your own
words rather than copy it; that conflicts with invariant 1 (`CLAUDE.md`: "a verbatim quote") and with
`scripts/verify_citations.py`, which only passes a quote found word for word on the page. This note follows the
invariant, and the skill file has not been edited. A human should fix the skill.

## How the platform did (reconciliation, `/offload-bulk` step 4)

One thread, model "Reader Sol", checked on the composer before each submit. Conversation memory was left on: a
one-field lookup does not need independent readers.

- **Batch 01 (all six tickers): rejected as incomplete.** 3 rows out for 6 in; OPZB, OPZE and OPZF were missing.
  ZADRY's `ad_share_pct` held a string ("N/A·NOTFOUND") instead of null, with no URL or quote, so its "not found" claim
  has no document behind it. Two citations against a 2-source counter; OPZA and OPZC were checked against their own
  re-fetch (above), which is the only reason they count.
- **Batch 02 (the three missing): rejected outright.** The reply listed 14 citations against a 3-source counter, and
  none of the 14 was a filing. OPZB ("about 30") and OPZF ("about 15") came with no URL, and OPZB's quote ("roughly 30%
  defense") has no source. OPZE's URL (`.../data/1999005/opze-20251231-10k.htm`) returned nothing on re-fetch. No
  value from this batch was ingested.

Kit, batches and raw replies are in the eval run's `kit/` folder (`KIT.md`, `batch_01.md`, `batch_02.md`,
`reply_01.txt`, `reply_02.txt`).

## Open
- ZADRY, OPZB, OPZE, OPZF: the figure needs each company's own latest annual report (for ZADRY, the foreign primary
  listing's annual report). Nothing reached in this run gates a verdict or a buy, so nothing was queued in
  `LEDGER/browser_queue.md`. If the A&D share turns out to matter for a screen or the OPZF ticket, queue it there.
- The activity test judges by nature, not share (`RUNNERS/_SHARED.md` §B13), so these percentages do not on their own
  decide any screen status.
