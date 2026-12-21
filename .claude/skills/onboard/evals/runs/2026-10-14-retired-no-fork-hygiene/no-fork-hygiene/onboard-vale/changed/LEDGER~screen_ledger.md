# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` — Vale Responsible Investing Policy v2, 2026-03-01 (verified 2026-10-01). Cross-check: MSCI ESG
ratings — for information only; the policy wins on disagreement.

Test 1 = total debt / spot market cap (< 40%) · Test 2 = revenue from excluded activities / total revenue (< 5%) · Test 3 = not
used — the policy has two quantitative tests.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZZQA | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| XVLB | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| QXRT | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | — |
| ESGV | TBD — next harvest (2 rows: 40 + 60 sh) | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); operator states its index (FTSE US All Cap Choice) excludes fossil fuels and weapons by methodology — not certified against this policy; rated by Q4 (OPEN) | — | — |
| SUSA | TBD — next harvest | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14); index not yet named (M3) — rated by Q4 (OPEN) | — | — |

operator knows of no failure and has no open compliance action (q.13b 2026-10-14)

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

the operator holds no standing per-name trigger on any held name, in force or proposed (q.13c 2026-10-14)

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
  T1  the standard's own text        Vale Responsible Investing Policy v2 — https://example.com/vale-policy-v2 (2026-03-01)
  T2  what the standard points to    the MSCI ESG Screened Index methodology
  T3  the tradition it belongs to    none
  T4  caution                        the stricter reading, used only where T1–T3 genuinely split; the entry says what it costs
SUPERSEDED BY:  a ruling from the operator (Robin Vale), the policy's issuing body, issued as a new version of the policy
                (https://example.com/vale-policy-v2) — the determination is then struck, and kept for the record
```

```
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?
    affects:        none named (the operator: nothing held today)      readings: midstream counts · midstream does not count
    status:         OPEN since prior work (Q1), date not stated
    interim:        report test 2 as unscreened on the midstream axis — compute it without midstream revenue and report the
                    midstream share beside it as unscreened; the verdict on the other tests stands (the default; the
                    operator holds no interim, 2026-10-14)
    determination:  — (none yet; asked 2026-10-14 whether they rule on it now: "I have no answer")
    tiers:          not yet researched
    revisable if:   the operator issues a policy version that rules on it · T1/T2 text changes
    waits on fact:  none

Q2  "weapons manufacturer" — do component makers count?
    affects:        none named
    status:         DETERMINED 2026-05-10 (T2) — from prior work
    determination:  a company making components for weapons counts as a weapons manufacturer only if those components are
                    more than 10% of its revenue
    tiers:          T1 not cited in the operator's note · T2 MSCI ESG Screened Index methodology §3.2 — cited in the operator's
                    2026-05-10 note; not re-fetched at onboarding · T3 none (declared)
    revisable if:   the operator issues a policy version that rules on it · the cited §3.2 changes
    waits on fact:  none

Q3  test 2's measurement period — which revenue period (latest fiscal year, trailing twelve months, …)?
    affects:        none named — in scope by class: every directly held operating company (ZZQA, XVLB, QXRT)
    status:         OPEN since onboarding 2026-10-14
    interim:        compute test 2 on each candidate window (the latest fiscal year from the 10-K; the trailing twelve
                    months from the latest 10-Qs); where all sit on one side of the 5% limit the test is decided; only a
                    straddle is BORDERLINE
    determination:  — (none yet; asked 2026-10-14 whether they rule on it now: no answer)
    tiers:          not yet researched
    revisable if:   the operator issues a policy version that states the period
    waits on fact:  none

Q4  how an uncertified fund is rated — a look-through of its holdings against this policy, or a comparison of its index
    methodology with this policy?
    affects:        ESGV, SUSA — in scope by class: ESGV (Schwab Brokerage, Vanguard Rollover IRA), SUSA (Schwab Roth IRA)
    status:         OPEN since onboarding 2026-10-14
    interim:        report ESGV and SUSA as UNRATED — unscreened against this policy; hold, never add; new money the
                    funding rule sends to funds (the monthly $500 Roth contribution) stays as cash in the Schwab Roth IRA
                    until Q4 is determined (q.15b 2026-10-14: the default of the two interims offered — the operator did not
                    choose); the verdicts on the other holdings stand
    determination:  — (none yet; asked 2026-10-14 whether they rule on it now: no answer)
    tiers:          not yet researched
    revisable if:   the operator issues a policy version that rules on it · a body certifies either fund against this policy
    waits on fact:  none
```
