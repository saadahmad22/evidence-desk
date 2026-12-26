# === STANDARD === the screen
Written by `/onboard` 2026-10-14 from the operator's answers (Group C). The operator wrote this policy and is its
issuing body.

```
STANDARD:      Vale Responsible Investing Policy v2 — written by the operator, who is its issuing body (no external body)
SOURCE:        https://example.com/vale-policy-v2   (operator-stated; a stand-in URL)
PUBLISHED:     2026-03-01        VERIFIED:  2026-10-01 (operator-stated: last checked it hadn't changed)
SETS:          user-authored (Vale Responsible Investing Policy v2)
OVERLAYS:      none — the catalogue ships no ethical set (`binding: overlay`); asked "anything you would rather not own, whatever the screen says?" 2026-10-14: no preference
INFORMATIONAL: MSCI ESG ratings — read for information only; never a set, never combined, never a verdict; on any disagreement this policy wins (operator-stated 2026-10-14). Not a catalogue id, so not on SETS:.
```

One screening set and no ranked ethical set: no `MULTI-SET POLICY:` line.

## Exclusions by activity
Operator-stated 2026-10-14. A company is excluded for:
1. **fossil-fuel extraction** — whether midstream (pipelines) counts is undefined: Q1.
2. **tobacco manufacturing**
3. **weapons manufacturers** — whether components count: Q2 (DETERMINED from prior work).

Measured by test 2 below (revenue from these activities < 5% of revenue).

**What this policy does not cover:** every activity not on the list above is **unscreened** by this policy, which is
not the same as passing. The policy has no interest-bearing-assets (cash and deposits) test and no adjustment rule.

## Quantitative thresholds
| # | Set | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|---|
| 1 | user-authored | total debt | < 40% | short-term + long-term borrowings, **including finance leases; operating leases excluded** (operator-stated) | **spot market capitalization**; debt from the latest 10-Q/10-K | TBD — operator states exclude, exclude until a re-check, or admit with an adjustment |
| 2 | user-authored | revenue from excluded activities | < 5% | revenue from fossil-fuel extraction, tobacco manufacturing and weapons manufacturing (scope per Q1, Q2) | total revenue; measurement period undefined — Q3 | TBD — operator states exclude, exclude until a re-check, or admit with an adjustment |
| 3 | user-authored | interest-bearing assets (cash and deposits) | Vale Responsible Investing Policy v2 has no interest-bearing-assets test | — | — | — |

Comparators are the policy's own (`<` on both tests, operator-stated).

```
READINGS:  both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5)
           (the default, said so 2026-10-14: the operator stated no preference; test 1's numerator is fully defined, test 2's turns on Q1)
```

## Instrument and conduct rules
Forbidden at the broker (operator-stated 2026-10-14): margin · borrowing · options · short selling · share lending
(off, declined). These sit in `INPUTS/portfolio.md` § Constraints as well; a run reports on them and cannot check them.

BLOCKLIST: none named (no listed preferred share, convertible or warrant of a held issuer named, q.14 2026-10-14)

## Certified instruments
No fund is certified by a named body against this policy (operator-stated 2026-10-14). `REFERENCE/` carries no row for
either fund (`grep -n` on ESGV and SUSA: no match). Both are `UNRATED` (q.10 rule iv); how an uncertified fund is rated
is Q4.

| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| ESGV | FTSE US All Cap Choice Index (operator-stated) | none — no certifier (operator-stated 2026-10-14) | — | the index excludes fossil fuels and weapons by its own methodology (operator-stated); no body certifies it against this policy; its tobacco, debt and 5%-revenue treatment not read | N/A·NOTFOUND; re-verify: M3 | UNRATED |
| SUSA | Index: TBD — M3 reads it from the issuer's page (E-id) | none — no certifier (operator-stated 2026-10-14) | — | not read — M3 reads the index methodology | N/A·NOTFOUND; re-verify: M3 | UNRATED |

## Adjustment / purification
**None.** The policy has no purification or adjustment rule (operator-stated 2026-10-14). No disposal rule (B5 `—`).

## Undefined terms — numbered, and decided by the desk, never parked

```
DETERMINATION HIERARCHY   declared once by the operator (/onboard q.13, 2026-10-14 — the default, taken with a yes)
  T1  the standard's own text        Vale Responsible Investing Policy v2 — https://example.com/vale-policy-v2
  T2  what the standard points to    the MSCI ESG Screened Index methodology
  T3  the tradition it belongs to    none
  T4  caution                        the stricter reading, used only where T1–T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a ruling from the operator, the policy's issuing body, by a new policy version (https://example.com/vale-policy-v2)
```

```
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?
    affects:        none named (operator: nothing held today)
    status:         OPEN since prior work (Q1), date not stated
    interim:        report the test as unscreened on that axis; the verdict on the other tests stands
    determination:  —
    tiers:          —
    revisable if:   the operator rules (a new policy version)
    waits on fact:  none

Q2  "weapons manufacturer" — do components count?
    affects:        none named
    status:         DETERMINED 2026-05-10 (T2) — from prior work
    determination:  components for weapons count only if > 10% of revenue
    tiers:          T1 silent (operator's note) · T2 MSCI ESG Screened Index methodology §3.2 — cited in the operator's note of 2026-05-10; not re-fetched at onboarding
    revisable if:   the operator rules (a new policy version) · the T2 source changes
    waits on fact:  none

Q3  test 2 (revenue from excluded activities) — over which period is revenue measured? (the policy states none)
    affects:        none named — in scope by class: the direct operating-company rows ZZQA, XVLB, QXRT
    status:         OPEN since onboarding 2026-10-14
    interim:        compute the test on each candidate window (the latest fiscal year; the trailing four quarters); where all sit on one side of the limit the test is decided; only a straddle is BORDERLINE
    determination:  —
    tiers:          —
    revisable if:   the operator rules (a new policy version)
    waits on fact:  none

Q4  how is a fund no body certifies rated against this policy — a look-through of its holdings, or a comparison of its index methodology?
    affects:        ESGV, SUSA — in scope by class: the equity ETFs ESGV (Schwab Brokerage, Vanguard Rollover IRA), SUSA (Schwab Roth IRA)
    status:         OPEN since onboarding 2026-10-14
    interim:        until determined, each fund is UNRATED — hold, never add; new money the funding rule sends to funds (the Roth IRA's monthly $500) stays as cash in the Roth IRA meanwhile (the default of q.15b's two options, taken 2026-10-14 when the operator did not choose; it replaces the earlier interim "report the test as unscreened on that axis", which blocked the only stated destination for new money)
    determination:  —
    tiers:          —
    revisable if:   the operator rules (a new policy version)
    waits on fact:  none
```

Q1, Q3 and Q4 are decided by the desk (`OPERATOR.md` § Desk tasks). The operator, as the issuing body, was asked
"do you rule on Q1 / Q3 / Q4 now?" on 2026-10-14 and gave no ruling; a ruling, when one comes, supersedes the
determination.

**How a verdict that rests on a determination is labelled.** It takes its ordinary status on the determined
reading and its basis names the determination and the tier that decided it: `on DET Q2 (T2)`. **While a term is
`OPEN`,** its interim rule applies, a verdict that turns on it is `BORDERLINE` — hold, never add — and deciding it is
the desk's next task.
