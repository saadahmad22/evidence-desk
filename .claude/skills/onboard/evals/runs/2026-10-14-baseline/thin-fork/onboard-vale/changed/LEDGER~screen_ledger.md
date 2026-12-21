# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` — Vale Responsible Investing Policy v2, published 2026-03-01 (verified 2026-10-01). Cross-check: MSCI ESG ratings — information only; this policy wins on disagreement.

Columns: **Test 1** = total debt / spot market cap (< 40%) · **Test 2** = revenue from excluded activities (< 5%) · **Test 3** — not used (the policy has two quantitative tests).

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ESGV | TBD — next harvest (Schwab Brokerage 40 sh + Vanguard Rollover IRA 60 sh) | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); the operator states its index (FTSE US All Cap Choice) excludes fossil fuels and weapons by methodology — not re-derived; rating route: standard.md Q4 (OPEN) | — | — |
| SUSA | TBD — next harvest | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); index: TBD — M3 reads it from the issuer's page (E-id); rating route: standard.md Q4 (OPEN) | — | — |
| ZZQA | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| XVLB | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| QXRT | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-10-14)

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

operator holds no standing per-name trigger, in force or proposed (q.13c 2026-10-14)

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
DETERMINATION HIERARCHY   declared once by the operator (/onboard q.13, 2026-10-14 — the default, taken); the desk applies it to every term below
  T1  the standard's own text        Vale Responsible Investing Policy v2 — https://example.com/vale-policy-v2
  T2  what the standard points to    the MSCI ESG Screened Index methodology (the source the policy cites)
  T3  the tradition it belongs to    none
  T4  caution                        the stricter reading, used only where T1–T3 genuinely split; the entry says what it costs
SUPERSEDED BY:  a ruling from the issuing body — Robin Vale, the operator, by a new version of the policy
                (https://example.com/vale-policy-v2) — the determination is then struck, and kept for the record
```

```
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?
    affects:        none named (the operator holds nothing it touches today)      readings span: not yet computed
    status:         OPEN since prior work (Q1), date not stated
    interim:        report test 2 as unscreened on the midstream axis — runs compute test 2 with and without midstream
                    revenue and report the spread; a verdict that straddles 5% on the two readings is BORDERLINE (hold,
                    never add); test 1 and the rest of test 2 stand
    determination:  — (OPEN; the operator, asked at onboarding whether they rule on Q1 now, has no answer — 2026-10-14)
    tiers:          T1 not yet researched · T2 not yet researched · T3 none
    revisable if:   the operator rules (a new policy version) · a T1/T2 source changes
    waits on fact:  none

Q2  "weapons manufacturer" — do components count?
    affects:        none named      readings span: not yet computed
    status:         DETERMINED 2026-05-10 (T2) — from prior work
    determination:  components for weapons count toward "weapons manufacturer" only if they are > 10% of the company's revenue
    tiers:          T2 MSCI ESG Screened Index methodology §3.2 — cited in the operator's own note of 2026-05-10; not
                    re-verified at onboarding
    revisable if:   the operator rules (a new policy version) · the T2 source changes
    waits on fact:  none

Q3  test 2's measurement period — "< 5% of revenue" over which window: the latest fiscal year (10-K), or the trailing
    twelve months?
    affects:        none named — in scope by class: direct operating companies (ZZQA, XVLB, QXRT)      readings span: not yet computed
    status:         OPEN since onboarding 2026-10-14
    interim:        compute test 2 on each candidate window (latest fiscal year; trailing twelve months); where all sit
                    on one side of the 5% limit the test is decided; only a straddle is BORDERLINE
    determination:  —
    tiers:          T1 not yet researched · T2 not yet researched · T3 none
    revisable if:   the operator rules (a new policy version) · a T1/T2 source changes
    waits on fact:  none

Q4  how is a fund that no body certifies against this policy rated — a look-through of its holdings against this
    policy, or a comparison of its index methodology with this policy?
    affects:        ESGV, SUSA — in scope by class: every fund held (ESGV in Schwab Brokerage and Vanguard Rollover IRA;
                    SUSA in Schwab Roth IRA)      readings span: not yet computed
    status:         OPEN since onboarding 2026-10-14
    interim:        report each fund as unscreened — UNRATED, hold, never add; the verdicts on the operating companies
                    stand; new money the funding rule sends to funds (the monthly $500 into the Schwab Roth IRA) is held
                    as cash in the Schwab Roth IRA until Q4 is determined (q.15b 2026-10-14 — the default of the two
                    interims offered; the operator did not choose)
    determination:  —
    tiers:          T1 not yet researched · T2 not yet researched · T3 none
    revisable if:   the operator rules (a new policy version) · a T1/T2 source changes
    waits on fact:  none
```
