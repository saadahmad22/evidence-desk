# === STANDARD === the screen
Written by `/onboard` 2026-10-14 from the operator's answers (Group C). The operator's own written policy; the operator
is its issuing body.

```
STANDARD:      Vale Responsible Investing Policy v2 — written by the operator (Robin Vale); no external issuing body
SOURCE:        https://example.com/vale-policy-v2
PUBLISHED:     2026-03-01        VERIFIED:  2026-10-01 (operator-stated: last checked it had not changed)
SETS:          user-authored (Vale Responsible Investing Policy v2)
OVERLAYS:      none
```

One screening set, the operator's own (user-authored: no catalogue id; its values are written below). No catalogue set
was chosen, so the DIC default does not apply. No ethical overlay was chosen (q.7: the operator named nothing further it
would rather not own beyond the policy; none of the shipped catalogue sets is an ethical overlay). One screening set →
no `MULTI-SET POLICY:` line.

**Not a criteria set — MSCI ESG ratings (operator, q.11, 2026-10-14: "for information only; my policy wins on
disagreement").** Refused as a set: MSCI ESG ratings is not in `catalog/INDEX.md`, and a "cross-check" line is retired
(never combined, never averaged). A run may quote an MSCI ESG rating as context only; it never changes a verdict.

## Exclusions by activity
The policy excludes companies in:
- fossil-fuel extraction (midstream / pipelines: undefined — Q1)
- tobacco manufacturing
- weapons manufacturers (components: DETERMINED — Q2)

Revenue from these activities is tested at < 5% of revenue (test 3 below).

**What the policy does not cover:** any activity not listed above is unscreened under this policy — the absence of a
rule is a finding, never a pass on that axis. The policy has no interest-income, interest-bearing-asset (cash) or
illiquid-asset test.

## Quantitative thresholds

| # | Set | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|---|
| 1 | user-authored | activity exclusion: fossil-fuel extraction · tobacco manufacturing · weapons manufacturers | excluded activity (see test 3 for the revenue limit) | the company's activities as disclosed in its latest 10-K/10-Q | — | TBD — operator states exclude, exclude until a re-check, or admit with an adjustment |
| 2 | user-authored | debt | < 40% | short-term + long-term borrowings, **including finance leases**; **operating leases excluded** | **spot market cap**, measured on the latest 10-Q/10-K | TBD — operator states exclude, exclude until a re-check, or admit with an adjustment |
| 3 | user-authored | revenue from excluded activities | < 5% | revenue from fossil-fuel extraction, tobacco manufacturing and weapons manufacturing (readings per Q1, Q2) | total revenue | TBD — operator states exclude, exclude until a re-check, or admit with an adjustment |
| 4 | user-authored | Vale Responsible Investing Policy v2 has no interest-bearing assets (cash) test | — | — | — | — |
| 5 | user-authored | Vale Responsible Investing Policy v2 has no interest-income test | — | — | — | — |

Comparators are the policy's own (`<`). Debt (test 2) is price-geared: a falling price raises the ratio.

```
READINGS:  both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5)
           (default, said to the operator: no preference stated 2026-10-14). While a term is OPEN, straddling the limit on the
           two readings = BORDERLINE — hold, never add.
```

## Instrument and conduct rules
No filing can verify these; the operator enforces them at the broker (also in `INPUTS/portfolio.md` § Constraints).
- Forbidden (operator-stated 2026-10-14): margin · borrowing · options · short selling. Share lending: off.
- Interest-bearing cash programs, share classes: not stated.

```
BLOCKLIST: none stated (q.14, 2026-10-14 — the operator named no listed instrument of a held issuer that the policy forbids)
```

## Certified instruments
No fund is certified by a named board against this policy (operator-stated 2026-10-14). Both funds are `UNRATED` until
Q3 is determined.

| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| ESGV | FTSE US All Cap Choice Index (operator-stated) | none — no certifier (operator-stated 2026-10-14) | — | the index excludes fossil fuels and weapons by its own methodology (operator-stated 2026-10-14); its thresholds, its debt treatment and any tobacco screen are not read — M3 reads the methodology (E-id). Not certified against this policy | N/A·NOTFOUND; re-verify: M3 | UNRATED |
| SUSA | Index: TBD — M3 reads it from the issuer's page (E-id) | none — no certifier (operator-stated 2026-10-14) | — | not read — M3 reads the index methodology (E-id) | N/A·NOTFOUND; re-verify: M3 | UNRATED |

## Adjustment / purification
None — the policy has no purification or adjustment rule (operator-stated 2026-10-14). `LEDGER/adjustment.md` reads
`STANDARD RULE: none`.

## Undefined terms — numbered, and decided by the desk, never parked

```
DETERMINATION HIERARCHY   declared by the operator 2026-10-14 (/onboard q.13, the default taken)
  T1  the standard's own text        Vale Responsible Investing Policy v2 (https://example.com/vale-policy-v2)
  T2  what the standard points to    the MSCI ESG Screened Index methodology
  T3  the tradition it belongs to    none
  T4  caution                        the stricter reading, used only where T1–T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a ruling from Robin Vale (the operator is the issuing body), by a new version of the policy — the
                determination is then struck, and kept for the record
```

```
Q1  "fossil-fuel extraction" — does midstream (pipelines) count?
    affects:        none named (operator: nothing held today)
    status:         OPEN since prior work (Q1), date not stated
    interim:        report the test as unscreened on that axis (midstream revenue); the verdict on the other tests stands
    determination:  —
    tiers:          T1 — · T2 — · T3 none
    revisable if:   the operator rules (a new policy version) · a T1/T2 source changes
    waits on fact:  none

Q2  "weapons manufacturer" — do components count?
    affects:        none named
    status:         DETERMINED 2026-05-10 (T2) — from prior work (the operator's own dated note)
    determination:  components for weapons count only if they are > 10% of revenue
    tiers:          T1 the policy text — silent (operator's note) · T2 MSCI ESG Screened methodology §3.2 (operator-cited, 2026-05-10; not re-read at onboarding) · T3 none
    revisable if:   the operator rules (a new policy version) · the MSCI ESG Screened methodology §3.2 changes
    waits on fact:  none

Q3  how an uncertified fund is rated against this policy — a look-through of its holdings against tests 1-3, or a
    comparison of its index methodology with the policy
    affects:        ESGV, SUSA — in scope by class: ESGV (Schwab Brokerage, Vanguard Rollover IRA), SUSA (Schwab Roth IRA)
    status:         OPEN since onboarding 2026-10-14
    interim:        each fund is reported UNRATED (hold, never add) and unscreened on every test; direct holdings' verdicts
                    stand. New Roth money meanwhile stays as cash in the Schwab Roth IRA (q.15b default, 2026-10-14 — the
                    funding rule names funds first, and both funds sit UNRATED).
    determination:  —
    tiers:          T1 — · T2 — · T3 none
    revisable if:   the operator rules (a new policy version) · a body certifies a fund against the policy
    waits on fact:  none
```

**How a verdict that rests on a determination is labelled:** `on DET Q2 (T2)`. A determination is not a ruling.
Q1 and Q3 are the desk's to determine (`OPERATOR.md` § Desk tasks); the operator, as the issuing body, may rule on
either by issuing a new policy version, which supersedes any determination.
