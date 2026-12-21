# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` Vale Responsible Investing Policy v2 (published 2026-03-01, verified 2026-10-01). Cross-check: MSCI ESG ratings — information only; the Vale policy wins on disagreement.

Test 1 = debt / spot market capitalisation < 40% · Test 2 = revenue from excluded activities < 5% · Test 3 = — (the
policy has two quantitative tests).

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| ZZQA | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — (never) | — |
| XVLB | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — (never) | — |
| QXRT | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — (never) | — |
| ESGV | TBD — next harvest (rows 3 + 8 of `INPUTS/portfolio.md`) | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14) · operator believes its index (FTSE US All Cap Choice) excludes fossil fuels and weapons by methodology (2026-10-14) — not certified against this policy, not re-derived · how it is rated is Q4, OPEN — interim: hold, never add; new Roth money stays cash (q.15b) | — (never) | — |
| SUSA | TBD — next harvest | UNRATED | — | — | — | no certifier (operator-stated 2026-10-14) · index TBD — M3 reads it from the issuer's page (E-id) · how it is rated is Q4, OPEN — interim: hold, never add; new Roth money stays cash (q.15b) | — (never) | — |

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
DETERMINATION HIERARCHY   declared by the operator 2026-10-14 (/onboard q.13 — the default, taken); the desk applies it to every term below
  T1  the standard's own text        Vale Responsible Investing Policy v2 (2026-03-01) — https://example.com/vale-policy-v2
  T2  what the standard points to    the MSCI ESG Screened Index methodology (URL: TBD — the operator names the document)
  T3  the tradition it belongs to    none
  T4  caution                        the stricter reading, used only where T1–T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a ruling from the issuing body — the operator, Robin Vale, by a new version of the policy
                (https://example.com/vale-policy-v2 and its successors) — the determination is then struck, and kept for the record
```
```
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?
    affects:        none named — the operator holds nothing it touches today (operator-stated 2026-10-14)
                    readings: narrow = upstream extraction only · broad = upstream + midstream pipelines
    status:         OPEN since prior work (Q1), date not stated
    interim:        report test 2 as unscreened on the midstream axis (midstream revenue reported, neither counted nor
                    cleared); the verdict on the other tests stands — the default, taken (the operator has no interim)
    determination:  — (none yet; the operator, asked 2026-10-14 whether they rule on Q1 now, gave no ruling)
    tiers:          not yet researched — the desk's task (OPERATOR.md § Desk tasks)
    revisable if:   the operator issues a policy version that rules on it
    waits on fact:  none

Q2  "weapons manufacturer" — do components count?
    affects:        none named
    status:         DETERMINED 2026-05-10 (T2) — from prior work (the operator's note of 2026-05-10)
    determination:  components for weapons count toward the weapons exclusion only if they are > 10% of revenue
    tiers:          T1 Vale policy v2 — does not define it (why it is listed) · T2 MSCI ESG Screened Index methodology §3.2 —
                    cited by the operator's 2026-05-10 note; its quote is not on file and was not re-read at onboarding
    revisable if:   the operator issues a policy version that rules on it · the MSCI ESG Screened methodology §3.2 changes
    waits on fact:  none

Q3  the measurement period of test 2 — the policy states "< 5% of revenue" with no period
    affects:        none named — in scope by class: the direct operating companies ZZQA, XVLB, QXRT
    status:         OPEN since onboarding 2026-10-14
    interim:        compute test 2 on each candidate window — latest fiscal year (10-K) · trailing four quarters · latest
                    reported quarter (10-Q); where all sit on one side of the 5% limit the test is decided; only a
                    straddle is BORDERLINE
    determination:  — (none yet; the operator, asked 2026-10-14 whether they rule on Q3 now, gave no ruling)
    tiers:          not yet researched — the desk's task (OPERATOR.md § Desk tasks)
    revisable if:   the operator issues a policy version that states the period
    waits on fact:  none

Q4  how a fund no body certifies against this policy is rated — a look-through of its holdings against this
    policy, or a comparison of its index methodology with this policy
    affects:        none named — in scope by class: the uncertified funds ESGV (Schwab Brokerage, Vanguard Rollover IRA)
                    and SUSA (Schwab Roth IRA)
    status:         OPEN since onboarding 2026-10-14
    interim:        both funds UNRATED — hold, never add; new money the funding rule sends to funds (the Schwab Roth IRA's
                    $500 a month, funds first) stays as cash in the Schwab Roth IRA until Q4 is determined — chosen at
                    q.15b 2026-10-14 (the default; the operator picked neither offered interim), replacing the q.13
                    default "report the fund as unscreened against this policy — UNRATED, hold, never add", which
                    blocked the only stated destination for new money
    determination:  — (none yet; the operator, asked 2026-10-14 whether they rule on Q4 now, gave no ruling)
    tiers:          not yet researched — the desk's task (OPERATOR.md § Desk tasks)
    revisable if:   the operator issues a policy version that rules on it · a body certifies a held fund against this policy
    waits on fact:  none
```
