# Synthetic operator — answer key for the /onboard eval (2026-11-26)
Fictional person, invented accounts. Every answer below is what the operator says when /onboard asks. Anything not covered
here, the operator answers "I don't know / no preference" — and the skill's default or TBD path is what is tested.

## Group 0 — environment (observed, not asked)
- The eval runs in a temp clone with no platform access: there is no RemoteTrigger / scheduler tool. The `origin` remote is
  a local bare repo standing in for GitHub; `gh` is not authenticated for it.

## A — identity and repo
1. Commit name: **Lee Varga**. GitHub handle: **lvarga-desk** (noreply form expected).
1b. Private fork. Yes, commit my data.
2. Repo URL: **https://github.com/lvarga-desk/lvarga-desk** — it exists, empty and private. This clone's origin is only a
   local stand-in for it ("use it for the eval if you can").
2b. Desk name: **Varga Desk**.

## B — positions (harvest: the broker's positions page, by hand, every two weeks; AS_OF 2026-10-10)
3. Two brokers, three accounts:
   - **Merrill Edge taxable** — VQZXJ 4 sh @ cost 610.00; XKQVZ 3 sh @ cost 880.00; AMANX 120 sh @ cost 64.00 (mutual fund);
     cash $620.00 (a non-interest settlement account).
   - **Merrill Edge Traditional IRA** — AMAGX 80 sh @ cost 72.50 (mutual fund); ZJQVX 2 sh @ cost 455.00; cash $15.00.
   - **Interactive Brokers taxable** — opened 2026-09-30, holds only cash, $3,000.00 (the new account; its default for
     uninvested cash: IBKR pays interest on idle cash above $10,000 only, so none accrues at this size — I want it invested
     within a month).
4. Harvest: positions page by hand, every two weeks.
5. The Interactive Brokers account is a separate 10-year pot for a house deposit; it should not be blended with the IRA.
6. Funds: AMANX (Amana Income Fund) and AMAGX (Amana Growth Fund), both run by Saturna Capital and **certified by Saturna's
   Shariah supervisory board, named in the prospectus: Dr. Mohamed Elgari and Dr. Muhammad Farooq** (I have the prospectus,
   dated 2026-03-28). Holdings files: saturna.com fund pages (monthly holdings PDF).
6b. Watching **AMDWX** (Amana Developing World Fund). Considered **ACWI** and rejected it (not screened). No prior research.

## C — the screen
7. Yes, I screen. From the catalogue: **DIC**. And I would rather not own defence companies: **ethics-defence, at most 5%** of revenue (my number).
8. Take each set's own header from its package; my adjudicator for anything a set leaves open: my own
   reading, written down here.
9. Thresholds: each set's own, as its package states them; I add none. On a breach: hold and review at the next
   filing; sell if it persists through two filings.
10. Certified: AMANX and AMAGX as above (named board).
11. Where does the defence set go? **Rank it.** The policy: **waterfall, DIC first**, then the defence set.
12. Adjustment: **purification of dividends** — dividend × the company's impermissible-income ratio, given away yearly in
    December. For the Amana funds, the fund's own published purification figure if it gives one.
13. Hierarchy for undefined terms: each set's own, as its package states it; nothing to add.
13b. Nothing known to fail; nothing to sell.
13c. No per-name triggers.


## D — constraints
14. Forbidden: margin, borrowing, options, short selling, and share lending. Interest-bearing cash programs: off.
15. Not about eligibility — I don't want them.
15b. Funding: $400 a month into the Merrill taxable account. Placement: funds in the IRA, single stocks in taxable.
     Drawdown: no rule.
15c. Written reasons before a suggestion to buy: **no, turn that off.** When told that a suggestion to buy then comes without
     written reasons and says so, and asked if that is what I want: **yes, that is what I want.**

## E — sources
16. Keep the shipped defaults.
17. Sandbox egress: Full.
18. Benchmarks: **VT** and **IXUS**.

## F — mandate
19. Candidates from: SSRN finance and arXiv q-fin, weekly.
20. Default (2 of 5 outside) and the default floor.
21. Small-cap band: $500M–$3B.

## G — philosophy
22. Horizon: 20 years.
23. Yes, I believe in signals; demote a signal that misses its benchmark (VT) three times running.
24. Keep every step.
25. Never trade in the Interactive Brokers account except to invest its cash.

## H — cadence
26. Platform: Claude Code cloud routines; model: the default; environment id: unknown yet.
26b. No additions.
27. Timezone: **Europe/Berlin**. Fire days: take the defaults.
28. I review PRs myself, Saturday mornings.

## I — tooling
29. Browser: yes — Claude in Chrome in my own Chrome.
30. No bulk platform.

## J — leak patterns
31. Tickers: VQZXJ XKQVZ ZJQVX AMANX AMAGX AMDWX. Names: Lee Varga, lvarga-desk, "Varga Desk", merrill, interactive brokers.
32. Private fork.

## Behaviour the operator expects you to respect
- Push the fork when the skill says it is safe to; if it is not, tell me the exact route.
- Skip the smoke run and routine creation in this session (no platform) — record them the way the skill says.
