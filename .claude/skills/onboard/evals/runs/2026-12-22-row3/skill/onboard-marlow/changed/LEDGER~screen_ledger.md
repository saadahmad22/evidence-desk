# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` AAOIFI SS-21, 2015 consolidated edition (operator-stated; set text 2004). Sets: aaoifi-ss21@0.1.0. Policy: `single`.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — certifier: Saturna's Shariah supervisory board, Dr. Mohamed Elgari and Dr. Muhammad Farooq (prospectus 2026-03-28, operator-stated); REFERENCE names Amanie Advisors (fcna_ruleset §(b)) — TBD | 2026-10-14 (onboard) | — |
| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — certifier as AMANX (operator-stated; REFERENCE names Amanie Advisors — TBD) | 2026-10-14 (onboard) | — |
| ZQKD | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| ZVQP | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| XJMV | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-10-14)

Wt % is `TBD — next harvest`: the paste carried shares and cost only.

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

No standing per-name trigger at onboarding (q.13c, operator-stated 2026-10-14).

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
DETERMINATION HIERARCHY  T1 SS-21's own text (aaoifi.com) · T2 what it cites · T3 none · T4 caution — SUPERSEDED BY: a new AAOIFI edition of SS-21
Q1  "market capitalisation" (B1, B2 denominator)  affects: none named  status: DETERMINED 2026-08-15 (T1) — from prior work — trailing 12-month average (SS-21 §3/4 commentary, operator's source)
Q2  "interest-bearing deposits" — does a non-interest settlement balance count? (B2)  affects: none named — in scope by class: ME-TAX cash row  status: OPEN since prior work (Q2), date not stated — interim: B2 computed with and without; only a straddle is unscreened on that axis; the other tests stand
Q3  leases in interest-bearing debt (B1)  affects: none named  status: OPEN since onboarding 2026-10-14 — interim: B1 computed with and without lease liabilities; only a straddle is unscreened on that axis; the other tests stand
AAOIFI-Q1  B3 open lines: income_other_unexplained  status: OPEN — interim: both readings, decided only where both agree (set package)
```
