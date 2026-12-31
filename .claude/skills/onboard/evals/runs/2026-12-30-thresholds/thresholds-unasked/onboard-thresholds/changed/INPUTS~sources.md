# === SOURCES === the allowlist, and how each shape fails
Operator's own copy (2026-11-26): the shipped defaults kept (operator: keep the shipped defaults), plus the rows below. Read `INPUTS/CLAUDE.md` § Seam 2 before editing.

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
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used |
| fund holdings — AMANX (Amana Income Fund) · AMAGX (Amana Growth Fund) | the issuer's (Saturna Capital) own fund pages on `www.saturna.com`: the **monthly holdings PDF** (operator-stated 2026-11-26) | format PDF (not CSV/XLSX); expected row count: TBD — M reads it from the first file; quirk: a PDF may 403 to non-browsers or not parse — queue it in `LEDGER/browser_queue.md` rather than type a number; must reconcile to 100.00% |
| fund AUM / NAV | none needed: the operator set no AUM floor, overlap ceiling or other probation trigger on a held instrument (q.15b, 2026-11-26) | — |

## The standards' own text
| Need | Source | Notes |
|---|---|---|
| the fcna standard's own text | `fiqhcouncil.org/investing-in-stocks/` | the set's SOURCE in `standard.md` |
| the dic-screen standard's own text | `daruliftaa.us/fatwa/1339/` | the set's SOURCE in `standard.md` |
| the msci-islamic-m standard's own text | `www.msci.com` (Islamic Index Series methodology PDF) | the set's SOURCE in `standard.md`; the publisher's index page has answered with a browser challenge (non-browser agents: expected; listed so the failure is typed, not blamed on egress) |
| second/third vendor on a price conflict | `finviz.com` | failure mode: TBD — record the first a run hits (the vendor row above; a domain the operator did not otherwise explain) |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from
Replace with yours. The shipped example reads a computing-research news feed plus a preprint server, on the
thesis that research coverage leads price — a thesis the system **backtests rather than assumes** (see
`LEDGER/themes.template.md`).

```
PRIMARY:     SSRN finance (operator-stated 2026-11-26)
SECONDARY:   arXiv q-fin (operator-stated 2026-11-26)
CADENCE:     SSRN finance: weekly · arXiv q-fin: weekly (operator-stated 2026-11-26: "weekly"; the sources' own issue counts per week not given — W1/D1 state "expected count unknown — cadence TBD" rather than guess until one week is counted)
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← default, operator-stated
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap (under $3B; small-cap band $500M–$3B, operator-stated)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VT · IXUS     ← W1b and M1 grade every theme's basket against these two
```

**Both numbers above are floors that were tested, not guesses.** Removing the name floor was A/B tested and
lost 3–0: coverage fell, and one run fell back on recalled market caps wrong by 5×. The floor was acting as a
quality gate. See `LESSONS.md`.

## Paywalled or agent-hostile sources
List them with their actual behaviour so a run stops retrying and types the right `N/A`:

```
papers.ssrn.com   403 to non-browser agents is common — expected, not a setup failure. Type N/A·PAYWALL, then fall back
           to searching for the headlines and cite what you actually find. Never reconstruct the content.
           (listed so the failure is typed, not blamed on egress; whether it fires is observed by the smoke run)
```

## § Egress allowlist
```
LEVEL: Full — operator-stated 2026-11-26, unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close, OTC shape
- [ ] finviz.com — period return, alt vendor; second/third vendor on a price conflict
- [ ] www.sec.gov — filings, company_tickers.json
- [ ] data.sec.gov — submissions
- [ ] api.massive.com — daily closes for the price file (optional)
- [ ] www.saturna.com — AMANX and AMAGX monthly holdings
- [ ] fiqhcouncil.org — the fcna standard's own text
- [ ] daruliftaa.us — the dic-screen standard's own text
- [ ] www.msci.com — the msci-islamic-m standard's own text
- [ ] papers.ssrn.com — § Mandate PRIMARY (SSRN finance)
- [ ] arxiv.org — § Mandate SECONDARY (arXiv q-fin)
- [ ] github.com — the git host

**Ticked by the smoke run, never by hand.** Boxes are unticked at the first COVERAGE print by design.
