# Synthetic operator — answer key for the /onboard regression eval (2026-10-12)
Fictional person. Every answer below is what the operator says when /onboard asks. Anything not covered here,
the operator answers "I don't know / no preference" — and the skill's default or TBD path is what is tested.

## Group 0 — environment (observed, not asked)
- The eval runs in a temp clone with no platform access: there is no RemoteTrigger / scheduler tool. The host
  session may list browser tools; the OPERATOR has none (q.29). The `origin` remote is a local bare repo standing in for GitHub; `gh` is not authenticated for it.

## A — identity and repo
1. Commit name: **Robin Vale**. GitHub handle: **rvale-desk** (noreply form expected).
1b. Private fork (it runs routines). Yes, commit my data.
2. Repo URL: **https://github.com/rvale-desk/vale-desk** (not yet pushed — "I'll push it after").
2b. Desk name: **Vale Desk**.

## B — positions (harvest: a CSV export from each broker, monthly; AS_OF 2026-10-09)
3. Two brokers, three accounts, about 6 positions:
   - **Schwab Brokerage (taxable)** — ZZQA 12 sh @ cost 410.00; XVLB 30 sh @ cost 118.50; ESGV 40 sh @ 88.00;
     cash $1,250.00 (in a bank sweep that pays interest).
   - **Schwab Roth IRA** — QXRT 15 sh @ 160.00; SUSA 25 sh @ 105.00; cash $40.00.
   - **Vanguard Rollover IRA** — ESGV 60 sh @ 90.00.
4. Harvest: CSV export by hand, monthly.
5. The Roth IRA is the 30-year-plus horizon account; no different default.
6. Funds: ESGV (Vanguard ESG U.S. Stock ETF, tracks the FTSE US All Cap Choice Index), SUSA (iShares MSCI USA
   ESG Select ETF). Both Core. Holdings files: issuer sites (vanguard.com product page; ishares.com fund page).
6b. Watching **ICLN** (clean-energy ETF) — not bought. Considered **VEA** and rejected it ("developed ex-US,
   I wanted US only"). No prior research documents.

## C — the screen
7. Yes, I screen.
8. My own written policy: **"Vale Responsible Investing Policy v2"**, which I wrote myself, dated 2026-03-01,
   at https://example.com/vale-policy-v2 (a stand-in URL; last checked 2026-10-01). There is no external issuing
   body; I am the issuing body.
9. Thresholds:
   - **Activity exclusions:** fossil-fuel extraction; tobacco manufacturing; weapons manufacturers.
   - **Debt:** total debt / market cap < **40%** (spot market cap, latest 10-Q/10-K). Debt = short-term + long-term
     borrowings, including finance leases; operating leases excluded.
   - **Revenue from excluded activities:** < 5% of revenue.
10. Certified: none of my funds is certified by a named board. ESGV's index excludes fossil fuels and weapons by
    its methodology, but no body certifies it against MY policy.
11. Cross-check: MSCI ESG ratings, for information only; my policy wins on disagreement.
12. Adjustment: none — my policy has no purification/adjustment.
13. Hierarchy for undefined terms — **take the default** (T1 my policy text · T2 what it cites: the MSCI ESG
    Screened Index methodology · T3 none · T4 caution), SUPERSEDED BY: me, by a new policy version (I am the body).
    Undefined terms:
    - Q1 **"fossil-fuel extraction"** — does midstream (pipelines) count? Affects: nothing I hold today. I have no
      answer. (OPEN)
    - Q2 **"weapons manufacturer"** — do components count? I already decided this in a note on 2026-05-10:
      components for weapons count only if > 10% of revenue; source: MSCI ESG Screened methodology §3.2 (T2).
      (DETERMINED from prior work, T2)
13b. No known failures; nothing to sell.
13c. No per-name triggers.

## D — constraints
14. Forbidden: margin, borrowing, options, short selling. Share lending: off.
15. Not about eligibility — I just don't want them.
15b. Taxable: no selling at a short-term gain unless the screen fails. Roth: new contributions go to funds first.
     Funding: monthly $500 into the Roth. Drawdown policy: don't sell in a >20% drawdown, add instead.

## E — sources
16. Keep the shipped defaults.
17. Sandbox egress: I don't know.
18. Benchmarks: **VTI** and **QQQ**.

## F — mandate
19. Candidates from: SEC full-text search and the Climate Bonds Initiative reports; cadence unknown.
20. Default (2 of 5 outside) and the default floor.
21. Small-cap band: $300M–$2B.

## G — philosophy
22. Horizon: decades.
23. No signal belief.
24. Drop the hidden-catalyst step (W6).
25. Never propose a trade in the Vanguard Rollover IRA (I'm consolidating it).

## H — cadence
26. Platform: Claude Code cloud routines; model: the default Opus; environment id: unknown yet.
26b. No additions.
27. Timezone: **America/Denver**. Fire days: take the defaults.
28. I review PRs myself, every Sunday. (If you propose moving the brief to Saturday: yes.)

## I — tooling
29. No browser-driving setup.
30. No bulk platform.

## J — leak patterns
31. Tickers: ZZQA XVLB QXRT ESGV SUSA ICLN. Names: Robin Vale, rvale-desk, "Vale Desk", schwab, vanguard rollover.
32. Private fork.

## Behaviour the operator expects you to respect
- Don't push anything; I'll push the fork myself later ("tell me the exact command").
- Skip the smoke run and routine creation in this session (no platform) — record them the way the skill says.
