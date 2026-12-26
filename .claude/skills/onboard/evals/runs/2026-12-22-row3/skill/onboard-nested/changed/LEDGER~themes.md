# === THEMES === with entry levels, so they can be backtested
Appends only. **Never rewrite `first_seen`** — it is the anchor the whole backtest hangs on.

The point of this file is to make a claim falsifiable. If you believe some literature or signal leads price,
this is where that belief gets recorded with a date and a price, and later graded.

| first_seen | Theme | Source (URL) | Mapped basket | Entry levels | Age (d) | Basket vs benchmark |
|---|---|---|---|---|---|---|

Thesis being backtested: the operator believes some signal leads price (q.23 2026-11-26); which signal: TBD — operator names it.
The mandate it is sampled from: SSRN finance and arXiv q-fin, weekly (`INPUTS/sources.md` § Mandate); graded against VT and IXUS.

If no theme is old enough, the backtest output is `not yet due — oldest theme is n days old`. That is a
complete answer, not a gap to fill.
