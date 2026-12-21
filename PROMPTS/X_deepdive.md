# X — DEEP DIVE (single ticker)
**Cadence:** before any new position, and on any `WEAKENED`/`BROKEN` thesis. **One ticker per run.**
**Best on:** any agent that can fan out subagents, so the X3 panels run in parallel. Serialize them otherwise —
but never collapse them into one pass; the panels are separate so their sources are separate.

> This is the "20 expert opinions" prompt, restructured. The original asked for 20 opinions but gave no way
> to tell a real one from a manufactured one — so the model produced 20 plausible paragraphs. The fix is to
> require **attribution and disagreement**: an expert panel that agrees on everything did not happen.

```
TICKER:   ____
TODAY:    <absolute date>
POSITION: <current shares / $ / % of portfolio, or NONE>
QUESTION: BUY / SELL / HOLD / DOUBLE DOWN — and at what size
```

---

## X1 — REVENUE MAP (do this first; everything downstream depends on it)
From the latest 10-K/10-Q **and the last 2 earnings calls**, break out every segment ≥1% of revenue:

| Segment | % rev | % of *incremental* rev (YoY) | Growth | Margin | Consensus label? |
|---|---|---|---|---|---|

`Consensus label?` = does the market's one-line description of this company mention this segment? The gap between % of incremental revenue and consensus attention **is** the hidden-catalyst surface. Everything in X3 keys off this table.

---

## X2 — FINANCIAL HEALTH
Revenue/EPS trend (8 quarters) · gross & operating margin trend · FCF conversion · net cash or net debt, and maturity wall · dilution (share count 5 yr) · ROIC vs WACC · capital allocation record — did buybacks happen above or below the current price?
Then: **the two numbers that matter most for this specific company**, and why those two.

---

## X3 — EXPERT PANELS
Four panels. **Per panel: 5 assessments, and at least 2 must dissent from the other 3.** If you cannot source genuine disagreement, write `PANEL THIN — only n real sources found` and list what you did find. A fabricated consensus is worse than a thin panel, because it reads as confirmation.

Every assessment needs: **who** (person/firm/publication), **when** (date), **what they claim**, **the evidence they cite**, and **their track record or bias** (sell-side firms with banking relationships; short sellers with a position).

- **P1 — Technical/domain experts, per segment from X1** (≥1% of revenue): is the technology actually winning? Engineers and industry analysts, not stock commentators.
- **P2 — Technical/domain experts on the company**: architecture, talent retention, shipping cadence, patent position, integration record on acquisitions.
- **P3 — Financial analysts, per segment**: TAM, pricing power, competitive erosion, unit economics.
- **P4 — Financial analysts on the company**: valuation, capital allocation, governance, leadership, incentive alignment.

Close each panel with: **the strongest bear argument stated in its strongest form.** Not the strawman version.

---

## X4 — COMPETITIVE POSITION
Named competitors per segment with share and direction · what would have to be true for a competitor to take 10 points of share · switching costs, measured, not asserted · the moat, and what erodes it · where this sits in its value chain and who has pricing power over whom.

---

## X5 — THE SCREEN (full §C, re-derived from filings)
Every ratio computed from the filings, **using the denominator `INPUTS/standard.md` actually specifies** — or
its determination, where the window is an undefined term (`_CORE` §C5). If the standard is silent and records no
determination, use spot (the interim reading), and do not import an index provider's convention. Where a
numerator line is disputed, give the ratio both ways and say which reading the verdict uses. Activity screen
with specifics · third-party screener cross-check with dates · the adjustment rate if the status carries one ·
**and how close it is to the line**, since a name at 28% against a 30% limit is a different risk than one at 8%.
If a threshold is geared to price, state the price at which it flips.

---

## X6 — VALUATION
Multiples vs 5-yr own history and vs named peers · a reverse-DCF: **what growth rate is the current price assuming?** — then judge whether that is achievable, which is far more useful than a target price · bull/base/bear with explicit assumptions and rough probabilities.

---

## X7 — CATALYSTS & RISKS
Catalysts with dates where knowable. Risks tiered: existential / thesis-breaking / noise. Include macro (rates, energy, FX), policy (export controls, tariffs, antitrust), and geopolitical (Taiwan concentration, Iran/Hormuz, US–China) — but **only where you can name the transmission mechanism** to this company's cash flows. "Geopolitical uncertainty" applied to everything explains nothing.

---

## X8 — VERDICT
`BUY / SELL / HOLD / DOUBLE DOWN` + **size in dollars** + **entry discipline** (all at once, or scaled, and on what trigger).
Then, mandatory:
- **Kill-condition** — the specific observable that makes you sell. Written now, while you are calm.
- **What would make me wrong** — the single most likely way this thesis fails.
- **Pre-mortem** — it is 2029 and this position lost 60%. What happened? Write the story.
- **Opportunity cost** — which current holding would you sell to fund this, and why is this better?

---

## LEDGER PATCH
```yaml
run_id: X-TICKER-YYYY-MM-DD
ticker: TICKER
verdict: BUY|SELL|HOLD|DOUBLE_DOWN
size_usd: 000
thesis: "one sentence"
key_numbers: { metric: value }
kill_condition: "..."
premortem: "..."
screen: { status: ..., test1: "x%", test2: "x%", test3: "x%", denominator: "spot market value",
          flips_at_px: 000.00, screened: YYYY-MM-DD, note: "on DET Q1 (T4)" }   # note: only on a determination (_CORE §C5)
panels: { p1: n_real, p2: n_real, p3: n_real, p4: n_real }
review_again: YYYY-MM-DD
```
