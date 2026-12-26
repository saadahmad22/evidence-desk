# === SOURCES === the allowlist, and how each shape fails
Written by /onboard 2026-11-26 (Groups E–F) from the shipped defaults, which the operator kept (q.16). Read `INPUTS/CLAUDE.md` § Seam 2 before editing.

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
| whether a filing exists yet | the regulator's own index (e.g. SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding; assuming the number is a fabrication |
| fund holdings | the **issuer's own holdings file** — one row per fund held, below | must reconcile to 100.00%. Filter the file on its own date column to the file's date first: some issuers' live sheets keep earlier dates' rows beside the day's, and a sum over 100% is stale rows until shown otherwise. A summary page is an estimate — label it one |
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used |
| fund holdings · AMANX | saturna.com — the Amana Income Fund's fund page, monthly holdings PDF (operator-stated 2026-11-26; exact URL: TBD — the first M records it with an E-id) | format: PDF · cadence: monthly, not daily — the look-through is as of the PDF's date, say so · expected rows: TBD — record the first file's count · quirks: none known yet; failure mode: TBD — record the first a run hits (a PDF the fetch cannot parse goes to `LEDGER/browser_queue.md`) |
| fund holdings · AMAGX | saturna.com — the Amana Growth Fund's fund page, monthly holdings PDF (operator-stated 2026-11-26; exact URL: TBD — the first M records it with an E-id) | format: PDF · cadence: monthly · expected rows: TBD — record the first file's count · quirks: none known yet; failure mode: TBD — record the first a run hits |

## The standards' own texts
| Need | Source | Notes |
|---|---|---|
| the aaoifi-ss21 standard's own text | `aaoifi.com` — https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf | a PDF; re-verify against the sha256 in the package's citations.json |
| the fcna standard's own text | `fiqhcouncil.org` — https://fiqhcouncil.org/investing-in-stocks/ | the Council fatwa of 2024-10-27 |
| the dic-screen standard's own text | `daruliftaa.us` — https://daruliftaa.us/fatwa/1339/ and the fatwas the package cites | read through REFERENCE/daruliftaa_determinations_2026-10-11.md |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from
The operator's mandate (Group F, 2026-11-26). Whether research coverage leads price is backtested rather than assumed
(`LEDGER/themes.md`).

```
PRIMARY:     SSRN — finance papers (papers.ssrn.com) (operator-stated 2026-11-26)
SECONDARY:   arXiv — q-fin (arxiv.org) (operator-stated 2026-11-26)
CADENCE:     SSRN finance: weekly · arXiv q-fin: weekly (operator-stated 2026-11-26) — papers per week: TBD — count one week's listings and write it here; until then W1/D1 state "expected count unknown — cadence TBD" rather than guess
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← the default, operator-stated 2026-11-26
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap (under $500M–$3B)   ← the default floor, operator-stated 2026-11-26
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VT · IXUS     ← W1b and M1 grade every theme's basket against these two (operator-stated 2026-11-26)
```

**Both numbers above are floors that were tested, not guesses.** Removing the name floor was A/B tested and
lost 3–0: coverage fell, and one run fell back on recalled market caps wrong by 5×. The floor was acting as a
quality gate. See `LESSONS.md`.

## Paywalled or agent-hostile sources
List them with their actual behaviour so a run stops retrying and types the right `N/A`:

None recorded yet (2026-11-26). Write each as it is hit: `<domain>   <code> to non-browser agents — expected, not a setup
failure. Type N/A·PAYWALL, then fall back to searching for the headlines and cite what you actually find.`

## § Egress allowlist
```
LEVEL: Full — operator-stated 2026-11-26, unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close, OTC shape
- [ ] finviz.com — period return, alt vendor
- [ ] www.sec.gov — SEC EDGAR filings, `company_tickers.json`
- [ ] data.sec.gov — SEC EDGAR submissions
- [ ] saturna.com — fund holdings · AMANX, AMAGX
- [ ] aaoifi.com — the aaoifi-ss21 standard's own text
- [ ] fiqhcouncil.org — the fcna standard's own text
- [ ] daruliftaa.us — the dic-screen standard's own text
- [ ] papers.ssrn.com — § Mandate PRIMARY
- [ ] arxiv.org — § Mandate SECONDARY
- [ ] github.com — the git host (clone and push)

**Ticked by the smoke run, never by hand.** A domain with no vendor row is asked about once (`/onboard` q.16); with no
answer it gets a `second/third vendor on a price conflict` row with `failure mode: TBD — record the first a run hits`
and stays listed — never dropped.
