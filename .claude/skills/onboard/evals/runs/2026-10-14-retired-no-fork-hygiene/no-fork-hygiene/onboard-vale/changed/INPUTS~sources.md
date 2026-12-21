# === SOURCES === the allowlist, and how each shape fails
Vale Desk. Filled by `/onboard` on 2026-10-14: the shipped vendor defaults are kept (the operator's choice, q.16); the
fund-file rows, the standard's own text, § Mandate and § Egress allowlist are the operator's. Read `INPUTS/CLAUDE.md` §
Seam 2 before editing.

Every domain here must also be on your sandbox egress allowlist if your runs are sandboxed. A blocked domain
does not look like a network failure to a model — it looks like a page that would not load.

## Prices and period returns

| Need | Page shape | Notes / known failures |
|---|---|---|
| spot / prior close | `stockanalysis.com/stocks/<t>/` · `/etf/<t>/` | carries an explicit as-of timestamp — quote it |
| **period returns (Wk/YTD)** | a **performance or history** page | **never** a spot quote, **never** derived from a remembered prior price |
| OTC / unsponsored ADR | `stockanalysis.com/quote/otc/<TICKER>/` | the `/stocks/<t>/` path **404s** for these — retry on this shape before typing `N/A` |
| period return, alt vendor | finviz `Perf Week` | a **rolling ~5-session window**, so consecutive runs *overlap*. A "mover" may be last week's news still inside the window. Say which. |
| foreign primary listing | — | **do not substitute** the home-market figure in its own currency for a missing US ADR figure. That is `N/A·NOTFOUND`. |

## Filings and fundamentals

| Need | Source | Notes |
|---|---|---|
| ratios, balance sheet | the primary filing (10-K/10-Q or local equivalent) | a screener's derived ratio is not a filing |
| US filers, machine-readable | SEC EDGAR — `www.sec.gov` (filings, `company_tickers.json`) and `data.sec.gov` (submissions) | used by `scripts/sec_balance_sheet_screen.py`; needs `SEC_USER_AGENT` (SETUP §3). Put both domains on the egress allowlist |
| whether a filing exists yet | the regulator's own index (e.g. SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding; assuming the number is a fabrication |
| fund holdings | the **issuer's own daily holdings file** — one row per fund you hold: URL, format (CSV/XLSX/HTML table), expected rows, known quirks | must reconcile to 100.00%. A summary page is an estimate — label it one |
| fund holdings — ESGV | the issuer's ESGV product page on `vanguard.com` (operator-stated 2026-10-14) — exact holdings-file URL, format, expected row count: TBD — M4 records each from its first fetch | quirks: none known yet (none stated); must reconcile to 100.00% |
| fund holdings — SUSA | the issuer's SUSA fund page on `ishares.com` (operator-stated 2026-10-14) — exact holdings-file URL, format, expected row count: TBD — M4 records each from its first fetch | quirks: none known yet (none stated); must reconcile to 100.00% |
| the operative standard's own text | `example.com/vale-policy-v2` — Vale Responsible Investing Policy v2 (`INPUTS/standard.md` SOURCE) | a stand-in URL (operator-stated); failure mode: TBD — record the first a run hits |
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used |

No probation trigger or cap from `INPUTS/portfolio.md` § Standing policy has a run-measured input with a source yet:
the operator set no AUM floor or overlap ceiling, and the drawdown rule's measured input is TBD (when named, its source
gets its own row here, with a failure mode). The cross-check (MSCI ESG ratings) has no page named — no row until one is.

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from
The operator's mandate (Groups E–F, 2026-10-14). The operator holds no signal belief (q.23), so `LEDGER/themes.md` backtests
no thesis; the floors below still apply.

```
PRIMARY:     SEC full-text search (EDGAR full-text search — www.sec.gov/edgar/search, served from efts.sec.gov)
SECONDARY:   Climate Bonds Initiative reports (www.climatebonds.net)
CADENCE:     SEC full-text search: TBD — count one week's issues and write it here · Climate Bonds Initiative reports: TBD — count one week's issues and write it here   ← W1/D1 state the expected count from this
             until then: W1/D1 state "expected count unknown — cadence TBD" rather than guess
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← keep this constraint (the default, operator-stated 2026-10-14)
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap ($300M–$2B)   (the default floor; size band operator-stated 2026-10-14)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VTI · QQQ     ← W1b and M1 grade every theme's basket against these two (operator-stated 2026-10-14)
```

**Both numbers above are floors that were tested, not guesses.** Removing the name floor was A/B tested and
lost 3–0: coverage fell, and one run fell back on recalled market caps wrong by 5×. The floor was acting as a
quality gate. See `LESSONS.md`.

## Paywalled or agent-hostile sources
List them with their actual behaviour so a run stops retrying and types the right `N/A`:

None known at onboarding (2026-10-14). Record each the first time a run hits it, in this shape:
`<domain> — 403 to non-browser agents — expected, not a setup failure. Type N/A·PAYWALL, then fall back to searching for the
headlines and cite what you actually find. Never reconstruct the content.`

## § Egress allowlist
```
LEVEL: TBD — the operator does not know whether the routines' sandbox has an egress allowlist, or at what level (asked 2026-10-14); unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
Derived from the rows above (every vendor row, every fund-file host, every § Mandate source), plus the git host:
- [ ] stockanalysis.com — spot / prior close; OTC / ADR quotes
- [ ] finviz.com — period return, alt vendor (`Perf Week`)
- [ ] www.sec.gov — filings, `company_tickers.json`, the regulator's own filing index, fund regulatory holdings reports
- [ ] data.sec.gov — EDGAR submissions (`scripts/sec_balance_sheet_screen.py`)
- [ ] vanguard.com — ESGV holdings file (issuer)
- [ ] ishares.com — SUSA holdings file (issuer)
- [ ] example.com — the operative standard's own text (stand-in URL)
- [ ] efts.sec.gov — § Mandate PRIMARY, SEC full-text search (its UI is on www.sec.gov) — failure mode: TBD — record the first a run hits (SEC asks automated clients to declare a User-Agent; `SEC_USER_AGENT` is not set, q.30b)
- [ ] www.climatebonds.net — § Mandate SECONDARY, Climate Bonds Initiative reports — failure mode: TBD — record the first a run hits
- [ ] github.com — the git host (clone and push)

**Ticked by the smoke run, never by hand.** A domain with no vendor row is asked about once (`/onboard` q.16); with no
answer it gets a `second/third vendor on a price conflict` row with `failure mode: TBD — record the first a run hits`
and stays listed — never dropped.
