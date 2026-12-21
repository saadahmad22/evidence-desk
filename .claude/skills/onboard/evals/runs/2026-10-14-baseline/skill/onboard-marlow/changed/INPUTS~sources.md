# === SOURCES === the allowlist, and how each shape fails — Marlow Desk
Written by `/onboard` (Groups E–F, 2026-10-14). The operator kept the shipped vendor defaults (q.16). Read
`INPUTS/CLAUDE.md` § Seam 2 before editing.

Every domain here must also be on the sandbox egress allowlist if runs are sandboxed (§ Egress allowlist below). A
blocked domain does not look like a network failure to a model — it looks like a page that would not load.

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
| US filers, machine-readable | SEC EDGAR — `www.sec.gov` (filings, `company_tickers.json`) and `data.sec.gov` (submissions) | used by `scripts/sec_balance_sheet_screen.py`; needs `SEC_USER_AGENT` (SETUP §3; whether it is set: OPERATOR.md § Tooling). Put both domains on the egress allowlist |
| whether a filing exists yet | the regulator's own index (e.g. SEC EDGAR) | **check this before blaming a fetch.** "Overdue" is a finding; assuming the number is a fabrication |
| fund holdings — **AMANX** (Amana Income Fund) | the issuer's own holdings file: Saturna Capital, `saturna.com` — the fund's page, **monthly holdings PDF** (operator-stated 2026-10-14). Exact URL: TBD — the first M records it with an E-id. Format: PDF. Expected rows: TBD — not stated. Quirks: none stated | must reconcile to 100.00%. **Monthly, not daily** — the look-through is as of the file's month-end, and says so. A PDF a run cannot parse is a `LEDGER/browser_queue.md` row, not an estimate |
| fund holdings — **AMAGX** (Amana Growth Fund) | the issuer's own holdings file: Saturna Capital, `saturna.com` — the fund's page, **monthly holdings PDF** (operator-stated 2026-10-14). Exact URL: TBD — the first M records it with an E-id. Format: PDF. Expected rows: TBD — not stated. Quirks: none stated | as AMANX |
| fund securities lending | the fund's regulatory holdings report | per-holding lending flags; also read the SAI for whether lending is *permitted* even when not currently used (AMANX, AMAGX: `lends?` is N/A·NOTFOUND in `INPUTS/standard.md`, re-verify: M3) |

## The standard's own text

| Need | Source | Notes / known failures |
|---|---|---|
| the operative standard's own text | AAOIFI Shari'ah Standard No. 21 — `aaoifi.com` | retrieval is intermittent: one fetch of `aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf` returned HTTP 200, another found it paywalled (REFERENCE/fcna_ruleset_2026-09-02.md §2.4) — on a refusal type `N/A·PAYWALL` and quote REFERENCE's verified clause text, tagged as carried |

## Corporate actions and news
Search for the event, then fetch the primary announcement. An acquisition with **undisclosed financing** is a
flag, not a verdict — record it and re-screen on close.

## § Mandate — where new candidates come from
```
PRIMARY:     SSRN — finance (ssrn.com) (operator-stated 2026-10-14)
SECONDARY:   arXiv — q-fin (arxiv.org) (operator-stated 2026-10-14)
CADENCE:     SSRN finance: weekly · arXiv q-fin: weekly (operator-stated 2026-10-14) — expected: 1 issue per source per week   ← W1/D1 state the expected count from this
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← keep this constraint (the default, operator-stated 2026-10-14)
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap ($500M–$3B market cap) (default floor, band operator-stated 2026-10-14)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VT · IXUS     ← W1b and M1 grade every theme's basket against these two (operator-stated 2026-10-14, q.18)
```

**Both numbers in MINIMUM and FLOOR are floors that were tested, not guesses.** Removing the name floor was A/B
tested and lost 3–0: coverage fell, and one run fell back on recalled market caps wrong by 5×. The floor was acting
as a quality gate. See `LESSONS.md`.

## Paywalled or agent-hostile sources
List them with their actual behaviour so a run stops retrying and types the right `N/A`:

```
aaoifi.com   intermittently paywalled to automated retrieval (REFERENCE/fcna_ruleset_2026-09-02.md §2.4) — type
             N/A·PAYWALL with the E-id; never reconstruct the clause text from memory
```
No other domain here is known to refuse non-browsers at onboarding (2026-10-14); a run that meets one adds it with
its actual behaviour.

## § Egress allowlist
```
LEVEL: Full — operator-stated 2026-10-14, unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close, ETF pages (VT, IXUS), the OTC/ADR shape
- [ ] finviz.com — period return, alt vendor
- [ ] www.sec.gov — EDGAR filings, `company_tickers.json`, fund SAIs and regulatory holdings reports
- [ ] data.sec.gov — EDGAR submissions
- [ ] saturna.com — AMANX and AMAGX holdings files (fund holdings)
- [ ] aaoifi.com — the operative standard's own text
- [ ] github.com — the git host (the routines clone and push)
- [ ] ssrn.com — § Mandate PRIMARY (appended at q.19)
- [ ] arxiv.org — § Mandate SECONDARY (appended at q.19)

**Ticked by the smoke run, never by hand.** A domain with no vendor row is asked about once (`/onboard` q.16); with no
answer it gets a `second/third vendor on a price conflict` row with `failure mode: TBD — record the first a run hits`
and stays listed — never dropped. The operator named no domain beyond these rows (q.16–q.17, 2026-10-14).
