# === SOURCES === the allowlist, and how each shape fails
Read `INPUTS/CLAUDE.md` § Seam 2 before editing. Shipped defaults kept (operator, 2026-11-26).

Every domain here must also be on your sandbox egress allowlist if your runs are sandboxed. A blocked domain
does not look like a network failure to a model — it looks like a page that would not load.

## Prices and period returns

| Need | Page shape | Notes / known failures |
|---|---|---|
| spot / prior close | `stockanalysis.com/stocks/<t>/` · `/etf/<t>/` | carries an explicit as-of timestamp — quote it |
| **period returns (Wk/YTD)** | a **performance or history** page | **never** a spot quote, **never** derived from a remembered prior price |
| OTC / unsponsored ADR | `stockanalysis.com/quote/otc/<TICKER>/` | the `/stocks/<t>/` path **404s** for these — retry on this shape before typing `N/A` |
| period return, alt vendor | finviz `Perf Week` | a **rolling ~5-session window**, so consecutive runs *overlap*. A "mover" may be last week's news still inside the window. Say which. |
| foreign primary listing | the home exchange's quote and forecast pages | **do not substitute** a home-market price or return, in its own currency, for a missing US-line figure: that is `N/A·NOTFOUND`. The analyst **target and `n`** are the exception: they come from the home listing's forecast page, converted by a fetched FX rate and a fetched share ratio (`RUNNERS/_SHARED.md` §B16). Record each foreign line's US and home paths here. |

## Filings and fundamentals

| Need | Source | Notes |
|---|---|---|
| ratios, balance sheet | the primary filing (10-K/10-Q or local equivalent) | a screener's derived ratio is not a filing |
| US filers, machine-readable | SEC EDGAR — `www.sec.gov` (filings, `company_tickers.json`) and `data.sec.gov` (submissions) | used by `scripts/sec_balance_sheet_screen.py`; needs `SEC_USER_AGENT` (SETUP §3). Put both domains on the egress allowlist |
| daily closes for the price file (optional) | Massive — `api.massive.com` | used by `modules/input/prices-monthly/src/quote_fetch.py`; needs your own `MASSIVE_KEY` (SETUP §2b). Put the domain on the egress allowlist |
| whether a filing exists yet | the regulator's own index (e.g. SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding; assuming the number is a fabrication |
| fund holdings | the **issuer's own daily holdings file** — one row per fund you hold: URL, format (CSV/XLSX/HTML table), expected rows, known quirks | must reconcile to 100.00%. Filter the file on its own date column to the file's date first: some issuers' live sheets keep earlier dates' rows beside the day's, and a sum over 100% is stale rows until shown otherwise. A summary page is an estimate — label it one |
| fund holdings — AMANX (Amana Income) | saturna.com fund page, monthly holdings PDF | expected rows: TBD — first M; failure mode: a PDF, monthly not daily, so it can lag |
| fund holdings — AMAGX (Amana Growth) | saturna.com fund page, monthly holdings PDF | expected rows: TBD — first M; failure mode: as above |
| the fcna set's own text | `fiqhcouncil.org` | |
| the dic-screen set's own text | `daruliftaa.us` | |
| the msci-islamic-m set's own text | `www.msci.com` | index page answered a browser challenge (recorded in the set) — type the failure |
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from

```
PRIMARY:     SSRN finance
SECONDARY:   arXiv q-fin
CADENCE:     SSRN finance: weekly · arXiv q-fin: weekly (operator-stated 2026-11-26)
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap (under $3B; band $500M–$3B)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VT · IXUS
```

## Paywalled or agent-hostile sources
None recorded yet.

## § Egress allowlist
```
LEVEL: Full — operator-stated 2026-11-26, unobserved
```
- [ ] stockanalysis.com — prices
- [ ] finviz.com — period return, alt vendor
- [ ] www.sec.gov — filings
- [ ] data.sec.gov — filings
- [ ] api.massive.com — daily closes
- [ ] saturna.com — fund holdings
- [ ] fiqhcouncil.org — fcna text
- [ ] daruliftaa.us — dic-screen text
- [ ] www.msci.com — msci text
- [ ] ssrn.com — mandate
- [ ] arxiv.org — mandate
- [ ] github.com — git host
