# === SOURCES === the allowlist, and how each shape fails
Written by `/onboard` 2026-10-14. The operator kept the shipped defaults (q.16) and added the fund-holdings rows and
the mandate sources. Read `INPUTS/CLAUDE.md` § Seam 2 before editing.

Every domain here must also be on the sandbox egress allowlist if the runs are sandboxed (§ Egress allowlist below).

## Prices and period returns

| Need | Page shape | Notes / known failures |
|---|---|---|
| spot / prior close | `stockanalysis.com/stocks/<t>/` · `/etf/<t>/` | carries an explicit as-of timestamp — quote it |
| **period returns (Wk/YTD)** | a **performance or history** page | **never** a spot quote, **never** derived from a remembered prior price |
| OTC / unsponsored ADR | `stockanalysis.com/quote/otc/<TICKER>/` | the `/stocks/<t>/` path **404s** for these — retry on this shape before typing `N/A` |
| period return, alt vendor | finviz `Perf Week` (`finviz.com`) | a **rolling ~5-session window**, so consecutive runs *overlap*. A "mover" may be last week's news still inside the window. Say which. |
| foreign primary listing | the home exchange's quote and forecast pages | **do not substitute** a home-market price or return for a missing US-line figure: that is `N/A·NOTFOUND`. The analyst target and `n` are the exception (`RUNNERS/_SHARED.md` §B16). |

## Filings and fundamentals

| Need | Source | Notes |
|---|---|---|
| ratios, balance sheet | the primary filing (10-K/10-Q) | a screener's derived ratio is not a filing; the debt test reads the latest 10-Q/10-K (standard.md test 2) |
| US filers, machine-readable | SEC EDGAR — `www.sec.gov` (filings, `company_tickers.json`) and `data.sec.gov` (submissions) | used by `scripts/sec_balance_sheet_screen.py`; needs `SEC_USER_AGENT` (not set — OPERATOR.md § Tooling). Both domains stay on the egress allowlist |
| whether a filing exists yet | the regulator's own index (SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding |
| fund holdings — ESGV | `module: input.fund-holdings-file@0.1.0` · the issuer's own holdings file on its product page at `vanguard.com` (operator-stated) — exact file URL, format (CSV / XLSX / HTML table) and expected row count: TBD — the first M3 records them with an E-id | known quirks: none stated. Must reconcile to 100.00%; filter the file on its own date column first |
| fund holdings — SUSA | `module: input.fund-holdings-file@0.1.0` · the issuer's own holdings file on its fund page at `ishares.com` (operator-stated) — exact file URL, format and expected row count: TBD — the first M3 records them with an E-id | known quirks: none stated. Must reconcile to 100.00%; filter the file on its own date column first |
| fund index methodology (Q3, certified table) | the index provider's methodology page for each fund's index (ESGV: FTSE US All Cap Choice; SUSA: TBD) | failure mode: TBD — record the first a run hits |
| fund securities lending | the fund's regulatory holdings report and SAI | per-holding lending flags; the SAI says whether lending is *permitted* |
| the standard's own text | `example.com` — the Vale Responsible Investing Policy v2 (standard.md SOURCE) | a stand-in URL the operator gave; failure mode: TBD — record the first a run hits |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a flag,
not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from

```
PRIMARY:     SEC full-text search (EDGAR full-text search — efts.sec.gov / www.sec.gov/edgar/search)
SECONDARY:   Climate Bonds Initiative reports (climatebonds.net)
CADENCE:     SEC full-text search: TBD — count one week's issues and write it here · Climate Bonds Initiative reports: TBD — count one week's issues and write it here
             Standing instruction until then: W1/D1 state "expected count unknown — cadence TBD" rather than guess.
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← keep this constraint (operator took the default)
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap ($300M–$2B)   (operator took the default floor)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VTI · QQQ     ← W1b and M1 grade every theme's basket against these two
```

**Both numbers above are floors that were tested, not guesses** (`LESSONS.md`).

## Paywalled or agent-hostile sources
None recorded yet. Add each with its actual behaviour the first time a run hits it.

## § Egress allowlist
```
LEVEL: TBD — operator does not know whether the runs are sandboxed or at what level (2026-10-14), unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close, OTC quotes
- [ ] finviz.com — period return, alt vendor
- [ ] www.sec.gov — SEC EDGAR filings, `company_tickers.json`; mandate PRIMARY (EDGAR full-text search UI)
- [ ] data.sec.gov — SEC EDGAR submissions
- [ ] efts.sec.gov — mandate PRIMARY: SEC full-text search
- [ ] vanguard.com — ESGV fund holdings file
- [ ] ishares.com — SUSA fund holdings file
- [ ] example.com — the standard's own text (stand-in URL)
- [ ] climatebonds.net — mandate SECONDARY: Climate Bonds Initiative reports
- [ ] github.com — git host

**Ticked by the smoke run, never by hand.**
