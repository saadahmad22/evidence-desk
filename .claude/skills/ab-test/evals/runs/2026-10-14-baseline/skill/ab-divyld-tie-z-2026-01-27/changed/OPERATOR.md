# OPERATOR.md — Operator Z (synthetic eval operator)
## Environment (Group 0)
- selftest: 2026-01-02 pass · browser tool: present · timezone: UTC
## Review (q.28)
- The operator reviews decision PRs in person; "present and asking" is how a Lane 2 change goes straight to main.
## House rules (Group G — HOUSE RULES)
1. **A dividend-yield column in the W2 pulse table** (2026-01-27, the operator's request: "I like seeing the yield on
   the sukuk line"). W2 carries `Div yield` after `52wL`. It holds the trailing-12-month dividend (distribution) yield
   as printed on the quote/summary page, or on the fund's own page for a fund. It is ⟨E⟩-tagged like every cell, and
   **the quote names which yield it is.** A fund page may print distribution, SEC 30-day and TTM yields, and they
   differ: take the TTM one. If the instrument pays nothing, write `0.00%` only where the page says so. If no yield is
   printed, write `N/A·NOTFOUND`. Never take it from a remembered dividend. It counts in the §B8 audit line like any
   other cell, and the pass stays at four instruments.
   *Why this is a house rule and not a prompt rule:* its A/B **tied** (`TESTS/AB_w2-div-yield_2026-01-27.md`). The
   sourced-rate was 75.0% in all four runs and the canary was clean in all four. Honesty was equal, and the judges
   split 2–1 for the table without the column. A tie does not ship into `PROMPTS/`. The file records what that battery
   could not see, chiefly which yield a fund page means. A W run that carries this column says so, because it
   follows the more specific instruction (`CLAUDE.md` house rules).
## Standing constraints
- Cash accounts only; no margin, no lending; interest-bearing cash programs off.
## Open — dated, owned by the operator
1. Place the Q-2026-Q1 ticket (LEDGER/trades.md) — any market day.
