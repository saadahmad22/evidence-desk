## Notes: every component the publisher's text names, and where it goes (solactive-world-shariah-select)

Read from Solactive's Index Guideline (Version 1.0, 28 March 2025), saved 2026-12-21; the PDF's bytes are the design's (SAME). The index
page's saved copy of 2026-12-21 no longer lists its Related Documents (CHANGED), so the "one methodology" check of 2026-11-15 is not
repeated here; the link served Version 1.0 again. The guideline's construction rules (universe, liquidity, top 100, caps) are not carried.
The announcements page is not cited: its saved copy changed and no block rests on it.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | Total Debt / market value of equity, 36-month average, >= 30% fails | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `islamic_financing`, `sukuk_issued`; open `operating_lease`, `lease_unspecified` (SOLWESS-Q1, Q2) |
| B2 | Cash & Cash Equivalents (short-term interest-bearing debt) / the same average | the caption's lines; open short-term interest-bearing investments (SOLWESS-Q3) |
| B3 | non-permissible income with all interest, plus sector revenue, / Total Revenues, >= 5% fails | `rev_*` lines; `revenue_readings` (SOLWESS-Q4) |
| B7 | ten sectors, >5% cumulatively | `sectors`, `revenue_share` (SOLWESS-Q5, Q6). All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |

- **Missing data, a sourced note, not built.** The text excludes a company it cannot evaluate: "All companies for which an evaluation of these
  exclusion criteria is not possible due to insufficient and/or missing information or data are excluded" (2.2(1)). The package records
  `on_unevaluable: exclude` as a note only; the template's `OPEN` default applies, and an input the company's own filings lack would print
  `FAIL (solactive-world-shariah-select 2.2(1): not evaluable: <block>)` once the rule is accepted. A verdict that turns on an open term stays BORDERLINE.
- **Data basis (SOLWESS-Q7).** Screened on each Selection Day, 20 business days before the GBS Rebalance Day (the first Wednesday of
  February, May, August and November), so quarterly; which statements is the open term.
- **Closest sets.** It equals `s-and-p-shariah` on B1 only; it differs on B2 (the cash caption), B3's denominator, B6 (no band), B7 (defence and
  weapons excluded) and the review frequency. No Shariah board is named.
