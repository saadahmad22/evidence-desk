# D — DISCOVERY (new names)
**Cadence:** monthly, or when you have new cash to deploy. **Runtime:** long — expect 45+ min.
**Inputs, in order:** `PROMPTS/_CORE.md` → this file → `INPUTS/portfolio.md` → `LEDGER/watchlist.md` → `INPUTS/sources.md` § Mandate.

> Purpose: find names you do **not** own. Everything you already own is excluded by construction, so this prompt cannot flatter your existing book.

---

## RUN HEADER
```
RUN_ID:       D-YYYY-MM-DD
TODAY:        <absolute>
WINDOW:       <TODAY minus 30 days> → <TODAY>
FLOOR:        at least 25 names surviving to D4, ≥10 of them under $15B
              (a FLOOR, not a target — see D2 for why this wording matters)
CASH TO DEPLOY: $____
```

---

## D0 — EXCLUSION SET
From `INPUTS/portfolio.md` and `LEDGER/watchlist.md`, list every symbol already owned or already tracked. These are **excluded from D2 onward**. Print the list so the exclusion is auditable.

---

## D1 — THEMES (30 days)
**Read `INPUTS/sources.md` § Mandate for the sources and their cadence.** Fetch every issue in the window;
cross month boundaries. State the expected count, then how many you actually opened.

**The mandate sets a minimum number of themes sourced OUTSIDE the primary domain. Honour it.** The first
discovery run of the reference implementation returned five themes that were all downstream of the *same* macro
driver, so every candidate correlated with what was already owned and diversification barely moved. **If you
cannot find the required outside themes, say so and name where you looked** — do not quietly return more of the
same domain.

For each distinct theme: name it, cite the issues, and list the public companies most exposed — **including ones
you have never heard discussed as a play on it.** The obvious mapping is already priced. **The second-order
mapping is where the edge lives: who sells the picks to the shovel-makers.**

| Theme | In/out of primary domain | Issues | Obvious names (priced) | Second-order names (candidates) |
|---|---|---|---|---|

---

## D2 — CANDIDATE GENERATION
Size the candidate floor per `RUNNERS/_SHARED.md` §B19.
Work **ticker-by-ticker or in small batches. Never one bulk screen** — bulk screens return the same crowded large-caps every time, which is precisely the failure you are trying to escape.

For each candidate, before it advances, confirm: (a) it maps to ≥1 D1 theme, (b) revenue growth or margin trend is positive on the last 2 reported quarters, (c) it is not in D0.

Explicitly seek: sub-$15B names, non-US listings, suppliers/toolmakers two steps up the chain, and companies
whose *stated* category understates their real exposure.

**A FLOOR of 25, not a target — and this wording was A/B tested.**

The count was once removed entirely, on the reasoning that a number drives invention and a "don't pad"
disclaimer would do better. **That change was tested against the original and lost 3–0.** What the test found:
- Neither version padded. The problem the change was meant to solve **was not occurring.**
- Coverage *dropped* without the number: 25 names both runs with it, 23 and 21 without.
- Worse, one run without the number abandoned the market-cap column and fell back on recalled figures wrong
  by up to 5× (one company at ~$5.5B against an actual ~$26.3B).

The count was acting as a **floor holding quality up**, not a target driving padding. So it is restored — but
phrased as a floor, which is what it was doing anyway. Keep going past 25 if the themes support it.

Report: `CANDIDATES: n | themes covered: k/k | small-mid (<$15B): m | passes until dry: p`.
If you cannot reach 25 real names, **stop at what you found and say so** — the floor is a target for effort,
not a licence to invent. That distinction is the one the test says matters.

---

## D3 — SCREEN FILTER
Apply §C and `INPUTS/standard.md` to every D2 name. Compute every ratio **yourself from the filings** —
a third-party screener verdict is corroboration, never the answer, and its denominator may not be yours.

| Ticker | Test 1 | Test 2 | Test 3 | Activity flag | Own verdict | Screener A | Screener B | Final |
|---|---|---|---|---|---|---|---|---|

A `Final` that rests on a determination says so (`PASS · on DET Q1 (T4)`, `_CORE` §C5); one that turns on an `OPEN`
term (passes on one reading, fails on another) is `BORDERLINE`, and a new undefined term goes under `FOR DETERMINATION` — never to the operator.
`FAIL` and `CONFLICT` names are dropped here — but **list them anyway with the reason.** Knowing why a name failed is worth keeping; otherwise you will rediscover and re-reject it every month.

---

## D4 — CANDIDATE TABLE
Every surviving name:

| Ticker | Name | Country | Mkt cap | Sector | Themes | Hidden catalyst (1–2 lines) | Screen | Price | Target (n) | % to target | Rev growth (2q) | Cost of being wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

`Price`, `Mkt cap`, `Country` must never be N/A — exhaust finance → web → filings first.
`Cost of being wrong` = what a permanent 50% impairment here would do to the portfolio at your intended size. This column is what keeps position sizing honest.

---

## D5 — SHORTLIST & SIZING
Rank all D4 names. For each, one paragraph containing:
- what the business actually does (not its sector label)
- the two numbers that matter most for it specifically
- the hidden catalyst and **why it is not already priced** — if you cannot answer that, the catalyst is not hidden, just familiar
- the main risk, and the **kill-condition**: the specific observable that would make you sell
- classification: `CORE` (5–10 yr, size up) / `SATELLITE` (thesis-driven, capped size) / `WATCHLIST` (needs a trigger — state the trigger price or event)

Close with: given `CASH TO DEPLOY`, the top 3 by risk-adjusted conviction, with dollar amounts and the order to buy them in.

**Also state which existing holding each new name would compete with for capital.** New ideas always look better than owned ones; forcing the comparison is the correction for that.

---

## LEDGER PATCH
```yaml
run_id: D-YYYY-MM-DD
candidates_generated: N
survived_screen: N
rejected: { TICKER: "reason" }
shortlist: { TICKER: {class: CORE|SATELLITE|WATCHLIST, trigger: "...", kill: "...", size: 000} }
themes_used: [ ... ]
open_questions: [ ... ]
```
