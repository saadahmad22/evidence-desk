# === SOURCES === the allowlist, and how each shape fails
Configured at onboarding 2026-10-14 (`/onboard` Groups E–F): the shipped defaults kept, as the operator asked, plus
this book's fund files and mandate. Read `INPUTS/CLAUDE.md` § Seam 2 before editing.

Every domain here must also be on the sandbox egress allowlist if the runs are sandboxed. A blocked domain does not
look like a network failure to a model — it looks like a page that would not load.

## Prices and period returns

| Need | Page shape | Notes / known failures |
|---|---|---|
| spot / prior close | `stockanalysis.com/stocks/<t>/` · `/etf/<t>/` | carries an explicit as-of timestamp — quote it |
| **period returns (Wk/YTD)** | a **performance or history** page | **never** a spot quote, **never** derived from a remembered prior price |
| OTC / unsponsored ADR | `stockanalysis.com/quote/otc/<TICKER>/` | the `/stocks/<t>/` path **404s** for these — retry on this shape before typing `N/A` |
| period return, alt vendor | finviz `Perf Week` | a **rolling ~5-session window**, so consecutive runs *overlap*. A "mover" may be last week's news still inside the window. Say which. |
| foreign primary listing | — | **do not substitute** the home-market figure in its own currency for a missing US ADR figure. That is `N/A·NOTFOUND`. |
| drawdown (`INPUTS/portfolio.md` § Standing policy: in a drawdown of more than 20%, do not sell — add) | the **performance or history** page above, for whatever the 20% is measured on | what it is measured on (book, position or benchmark) is TBD (operator); failure mode: TBD — record the first a run hits |

## Filings and fundamentals

| Need | Source | Notes |
|---|---|---|
| ratios, balance sheet | the primary filing (10-K/10-Q or local equivalent) | a screener's derived ratio is not a filing. Test 1 reads debt from the latest 10-Q / 10-K (`INPUTS/standard.md`) |
| US filers, machine-readable | SEC EDGAR — `www.sec.gov` (filings, `company_tickers.json`) and `data.sec.gov` (submissions) | used by `scripts/sec_balance_sheet_screen.py`; needs `SEC_USER_AGENT` (SETUP §3). Both domains are on the egress allowlist |
| whether a filing exists yet | the regulator's own index (e.g. SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding; assuming the number is a fabrication |
| fund holdings | the **issuer's own daily holdings file** — one row per fund held, below | must reconcile to 100.00%. A summary page is an estimate — label it one |
| fund holdings — **ESGV** (Vanguard ESG U.S. Stock ETF) | the issuer's site, `vanguard.com` — the fund's product page (operator-stated 2026-10-14) | file URL: TBD — the operator named the site, not the file · format (CSV / XLSX / HTML table): TBD · expected rows: TBD · known quirks: none known (operator-stated) — record the first a run hits |
| fund holdings — **SUSA** (iShares MSCI USA ESG Select ETF) | the issuer's site, `ishares.com` — the fund page (operator-stated 2026-10-14) | file URL: TBD — the operator named the site, not the file · format: TBD · expected rows: TBD · known quirks: none known (operator-stated) — record the first a run hits |
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used (`INPUTS/standard.md` § Certified: both `N/A·NOTFOUND`, re-verify M3) |
| lot purchase dates (`INPUTS/portfolio.md` § Standing policy: no selling at a short-term gain in the taxable account unless the screen fails) | the broker's own cost-basis / lot detail, harvested by hand with the holdings — runs have no brokerage access | not in `INPUTS/portfolio.md` today (the paste carried no lot dates): TBD — the next harvest adds them, or a run marks the rule unverifiable rather than guessing a holding period |
| the operative standard's own text | `example.com` — https://example.com/vale-policy-v2 (Vale Responsible Investing Policy v2; a stand-in URL) | T1 of the determination hierarchy. Failure mode: none known |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from
Operator-stated 2026-10-14.

```
PRIMARY:     SEC EDGAR full-text search (filings searched by text)
SECONDARY:   Climate Bonds Initiative reports
CADENCE:     SEC EDGAR full-text search: TBD — count one week's issues and write it here
             Climate Bonds Initiative reports: TBD — count one week's issues and write it here
             ← until both are filled, W1/D1 state "expected count unknown — cadence TBD" rather than guess
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← keep this constraint (the default, taken)
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap ($300M–$2B)    ← the default floor, taken; band operator-stated
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VTI · QQQ     ← W1b and M1 grade every theme's basket against these two (operator-stated 2026-10-14)
```

**Both numbers above are floors that were tested, not guesses.** Removing the name floor was A/B tested and
lost 3–0: coverage fell, and one run fell back on recalled market caps wrong by 5×. The floor was acting as a
quality gate. See `LESSONS.md`.

## Paywalled or agent-hostile sources
None recorded at onboarding. List each with its actual behaviour when a run hits it, so the next run stops
retrying and types the right `N/A`:

```
<domain>   403 to non-browser agents — expected, not a setup failure. Type N/A·PAYWALL, then fall back
           to searching for the headlines and cite what you actually find. Never reconstruct the content.
```

## § Egress allowlist
```
LEVEL: TBD — the operator does not know whether the routines' sandbox has an egress allowlist, or at what level (operator-stated 2026-10-14), unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close; OTC/ADR shape
- [ ] finviz.com — period return, alt vendor (`Perf Week`)
- [ ] www.sec.gov — SEC EDGAR filings, `company_tickers.json`
- [ ] data.sec.gov — SEC EDGAR submissions
- [ ] vanguard.com — ESGV issuer holdings file
- [ ] ishares.com — SUSA issuer holdings file
- [ ] example.com — the operative standard's own text
- [ ] github.com — the git host (the routines clone and push here)
- [ ] efts.sec.gov — § Mandate PRIMARY: the query backend of EDGAR full-text search (the search page itself is on www.sec.gov, above) — domain from the onboarder's knowledge of the named source, not operator-stated; the smoke run's fetch confirms it
- [ ] climatebonds.net — § Mandate SECONDARY: Climate Bonds Initiative reports — domain from the onboarder's knowledge of the named source, not operator-stated; the smoke run's fetch confirms it

**Ticked by the smoke run, never by hand.** A domain with no vendor row is asked about once (`/onboard` q.16); with no
answer it gets a `second/third vendor on a price conflict` row with `failure mode: TBD — record the first a run hits`
and stays listed — never dropped.
