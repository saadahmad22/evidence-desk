# === STANDARD === the screen — Vale Responsible Investing Policy v2
Filled by `/onboard` on 2026-10-14 from the operator's answers (Group C). The operator wrote this policy and is its
issuing body; there is no external body. It is one document, not a reconstruction from a corpus.

```
STANDARD:      Vale Responsible Investing Policy v2 — written by the operator (Robin Vale), its issuing body
SOURCE:        https://example.com/vale-policy-v2   (operator-stated; a stand-in URL)
PUBLISHED:     2026-03-01        VERIFIED:  2026-10-01 (the operator last checked it had not changed)
CROSS-CHECK:   MSCI ESG ratings — for information only; on any disagreement this policy wins (operator-stated 2026-10-14).
               Source page: TBD — not named at onboarding; a run names the page it reads, with its E-id
```

## Exclusions by activity
- **fossil-fuel extraction** — whether midstream (pipelines) counts is undefined: § Undefined terms Q1 (OPEN)
- **tobacco manufacturing**
- **weapons manufacturers** — whether component makers count: § Undefined terms Q2 (DETERMINED 2026-05-10, T2)

Measured by test 2 below (revenue from these activities, against total revenue).

**What it does not cover.** Every activity outside the three above: this policy excludes nothing else, and an instrument
whose revenue comes from any other activity is not excluded by it. No unscreened-sector line is derivable at onboarding:
no held fund is certified, ESGV's index exclusions as the operator stated them (fossil fuels, weapons) are both in this
policy, and SUSA's index is not yet named (§ Certified instruments).

## Quantitative thresholds
Measurement: test 1 on the latest 10-Q/10-K against spot market capitalisation; test 2's period is not stated by the
policy (§ Undefined terms Q3). Both limits are written with the operator's comparator, `<`.

| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| 1 | total debt | < 40% | short-term + long-term borrowings, **including finance-lease liabilities**; **operating-lease liabilities excluded** — from the latest 10-Q/10-K | **spot market capitalisation** | TBD — operator states exclude · exclude until a re-check · admit with an adjustment (not stated at onboarding; never inferred) |
| 2 | revenue from excluded activities | < 5% | revenue from fossil-fuel extraction (midstream: Q1, OPEN), tobacco manufacturing, and weapons manufacturing (component makers: Q2, DET) | total revenue — period: Q3 (OPEN) | TBD — operator states exclude · exclude until a re-check · admit with an adjustment (not stated at onboarding; never inferred) |
| — | Vale Responsible Investing Policy v2 has no interest-bearing-assets (cash and deposits) test | — | — | — | — |
| — | Vale Responsible Investing Policy v2 has no ESG-rating test — MSCI ESG ratings are recorded for information only | — | — | — | — |

```
READINGS:  test 1: one reading — its numerator lines are fully stated.
           test 2: both readings (midstream revenue in / out, Q1), spread reported; operative = the determined reading
           where one exists, else the interim (_CORE §C5) — the default; the operator stated no preference (2026-10-14).
           While Q1 is OPEN, straddling the 5% limit on the two readings = BORDERLINE — hold, never add.
```

## Instrument and conduct rules
No filing can verify these; only the operator can, at the broker. Mirrored in `INPUTS/portfolio.md` § Constraints.
Operator-stated 2026-10-14: margin, borrowing, options and short selling are forbidden; share lending is off (declined,
not ineligible); interest-bearing cash programs are not forbidden.

```
BLOCKLIST:  none named — the operator named no listed instrument of a held issuer (preferred, convertible, warrant) that
            the policy forbids (q.14, 2026-10-14)
```

## Certified instruments
Pre-read 2026-10-14: `grep -n` for ESGV and SUSA across `REFERENCE/*.md` — no hits, so nothing was pre-filled. The
operator states that no body certifies either fund against this policy, so neither is `PASS-CERTIFIED`: both are
`UNRATED` here and in `LEDGER/screen_ledger.md`, and how an uncertified fund is rated is § Undefined terms Q4.

| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| ESGV | FTSE US All Cap Choice Index (operator-stated) | none — no body certifies it against this policy (operator-stated 2026-10-14) | — (no certificate) | its methodology excludes fossil fuels and weapons (operator-stated); whether it excludes tobacco manufacturing, and whether it applies any debt test or a 5% revenue limit, was not stated — M3 reads the methodology (E-id) | N/A·NOTFOUND — SAI unread; re-verify: M3 | UNRATED |
| SUSA | Index: TBD — M3 reads it from the issuer's page (E-id) | none — no body certifies it against this policy (operator-stated 2026-10-14) | — (no certificate) | not stated — M3 reads the index methodology (E-id) | N/A·NOTFOUND — SAI unread; re-verify: M3 | UNRATED |

## Adjustment / purification, if your standard has one
**None.** The policy has no purification or adjustment rule (operator-stated 2026-10-14). Nothing is owed by any
holder, so no name is listed as owing zero, and no account's sweep interest is disposed of.

## Undefined terms — numbered, and decided by the desk, never parked
Q1–Q2 are the operator's own numbers, from prior work; Q3 (from q.9) and Q4 (from q.10) were raised at onboarding.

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

**How a verdict that rests on a determination is labelled:** its ordinary status on the determined reading, with the
basis `on DET Q<n> (T<k>)`, and the other reading's verdict beside it where it differs. **A determination is not a
ruling** — never attribute it to the operator as the issuing body. **While a term is `OPEN`,** its interim applies, a
verdict that turns on it is `BORDERLINE` — hold, never add — and deciding it is the desk's task (`OPERATOR.md` § Desk
tasks), by the hierarchy above. A missing fact is not an undefined term: it is a `LEDGER/browser_queue.md` row.
