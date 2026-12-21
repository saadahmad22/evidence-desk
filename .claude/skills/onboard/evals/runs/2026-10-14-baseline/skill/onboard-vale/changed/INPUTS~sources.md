# === SOURCES === the allowlist, and how each shape fails
Written by `/onboard` on 2026-10-14: the shipped defaults kept (the operator's choice, q.16), plus one holdings-file
row per held fund. Read `INPUTS/CLAUDE.md` § Seam 2 before editing.

Every domain here must also be on the sandbox egress allowlist if the runs are sandboxed. A blocked domain
does not look like a network failure to a model — it looks like a page that would not load.

## Prices and period returns

| Need | Page shape | Notes / known failures |
|---|---|---|
| spot / prior close | `stockanalysis.com/stocks/<t>/` · `/etf/<t>/` | carries an explicit as-of timestamp — quote it |
| **period returns (Wk/YTD)** | a **performance or history** page | **never** a spot quote, **never** derived from a remembered prior price |
| OTC / unsponsored ADR | `stockanalysis.com/quote/otc/<TICKER>/` | the `/stocks/<t>/` path **404s** for these — retry on this shape before typing `N/A` |
| period return, alt vendor | finviz `Perf Week` | a **rolling ~5-session window**, so consecutive runs *overlap*. A "mover" may be last week's news still inside the window. Say which. |
| foreign primary listing | — | **do not substitute** the home-market figure in its own currency for a missing US ADR figure. That is `N/A·NOTFOUND`. |
| drawdown input for the > 20% rule (`INPUTS/portfolio.md` § Standing policy) | the performance / history page shape above — a peak and the current close, both fetched | never from a remembered peak; failure mode: TBD — record the first a run hits |

## Filings and fundamentals

| Need | Source | Notes |
|---|---|---|
| ratios, balance sheet | the primary filing (10-K/10-Q or local equivalent) | a screener's derived ratio is not a filing |
| US filers, machine-readable | SEC EDGAR — `www.sec.gov` (filings, `company_tickers.json`) and `data.sec.gov` (submissions) | used by `scripts/sec_balance_sheet_screen.py`; needs `SEC_USER_AGENT` (SETUP §3). Put both domains on the egress allowlist |
| whether a filing exists yet | the regulator's own index (e.g. SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding; assuming the number is a fabrication |
| fund holdings — general rule | the **issuer's own daily holdings file** — one row per fund held, below | must reconcile to 100.00%. A summary page is an estimate — label it one |
| fund holdings — **ESGV** (Vanguard ESG U.S. Stock ETF) | the issuer's product page on `vanguard.com` (operator-stated 2026-10-14) | exact file URL: TBD — M4 records it with an E-id · format (CSV / XLSX / HTML table): TBD · expected rows: TBD · known quirks: none known yet — record the first a run hits |
| fund holdings — **SUSA** (iShares MSCI USA ESG Select ETF) | the issuer's fund page on `ishares.com` (operator-stated 2026-10-14) | exact file URL: TBD — M4 records it with an E-id · format: TBD · expected rows: TBD · known quirks: none known yet — record the first a run hits |
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used |
| the operative standard's own text | `example.com` — https://example.com/vale-policy-v2 (`INPUTS/standard.md` SOURCE) | the operator calls the URL a stand-in; failure mode: TBD — record the first a run hits |
| the cross-check standard's own text | MSCI ESG ratings — URL: TBD (operator names the page) | no domain listed until the page is named |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from
The operator's mandate (q.18–q.21). Each § Mandate domain is on § Egress allowlist below. The system **backtests rather than assumes** any thesis that a source leads
price (see `LEDGER/themes.md`).

```
PRIMARY:     SEC full-text search (EDGAR full-text search — the search page on www.sec.gov, served from efts.sec.gov) — operator-stated 2026-10-14
SECONDARY:   Climate Bonds Initiative reports (climatebonds.net) — operator-stated 2026-10-14
CADENCE:     SEC full-text search: TBD — count one week's issues and write it here · Climate Bonds Initiative reports: TBD — count one week's issues and write it here
             (the operator does not know either cadence, 2026-10-14) — until then W1/D1 state "expected count unknown — cadence TBD" rather than guess
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← the default, taken (q.20 2026-10-14); keep this constraint
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap ($300M–$2B market cap)    ← floor: the default (q.20); band: operator-stated (q.21 2026-10-14)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VTI · QQQ     ← W1b and M1 grade every theme's basket against these two (operator-stated 2026-10-14, q.18)
```

**Both numbers above are floors that were tested, not guesses.** Removing the name floor was A/B tested and
lost 3–0: coverage fell, and one run fell back on recalled market caps wrong by 5×. The floor was acting as a
quality gate. See `LESSONS.md`.

## Paywalled or agent-hostile sources
None known yet for this fork. List each with its actual behaviour the first time a run hits it, so the next run
stops retrying and types the right `N/A`:

```
<domain>   403 to non-browser agents — expected, not a setup failure. Type N/A·PAYWALL, then fall back
           to searching for the headlines and cite what you actually find. Never reconstruct the content.
```

## § Egress allowlist
```
LEVEL: TBD — the operator does not know whether the routines' sandbox has an allowlist, or at what level (operator-stated 2026-10-14), unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close, OTC quotes
- [ ] finviz.com — period return, alt vendor
- [ ] www.sec.gov — SEC EDGAR filings, `company_tickers.json`, fund regulatory holdings reports
- [ ] data.sec.gov — SEC EDGAR submissions
- [ ] vanguard.com — ESGV holdings file (issuer)
- [ ] ishares.com — SUSA holdings file (issuer)
- [ ] example.com — the operative standard's own text
- [ ] github.com — the git host (clone and push)
- [ ] efts.sec.gov — § Mandate PRIMARY: SEC full-text search (the search page's backend; www.sec.gov is listed above)
- [ ] climatebonds.net — § Mandate SECONDARY: Climate Bonds Initiative reports

**Ticked by the smoke run, never by hand.** A domain with no vendor row is asked about once (`/onboard` q.16); with no
answer it gets a `second/third vendor on a price conflict` row with `failure mode: TBD — record the first a run hits`
and stays listed — never dropped.
