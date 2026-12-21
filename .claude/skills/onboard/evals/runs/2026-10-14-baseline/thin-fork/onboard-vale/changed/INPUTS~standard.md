# === STANDARD === the screen — Vale Responsible Investing Policy v2
The operator's own written policy, configured at onboarding 2026-10-14 (`/onboard` Group C). `INPUTS/CLAUDE.md`
§ Seam 3 lists the five things this file must state. A run applies it as written and never edits it.

```
STANDARD:      Vale Responsible Investing Policy v2 — written and issued by the operator, Robin Vale. There is no external
               issuing body: the operator is the issuing body (operator-stated 2026-10-14).
SOURCE:        https://example.com/vale-policy-v2   (a stand-in URL — operator-stated)
PUBLISHED:     2026-03-01            VERIFIED:  2026-10-01 (the operator last checked it had not changed)
               A single document, not a reconstruction from a corpus.
CROSS-CHECK:   MSCI ESG ratings — for information only; where they disagree with this policy, this policy wins
               (operator-stated 2026-10-14). URL: not stated — TBD, the operator names the page a run reads the rating from.
```

## Exclusions by activity
The policy excludes (operator-stated 2026-10-14):
- **fossil-fuel extraction** — whether midstream (pipelines) counts is undefined: § Undefined terms Q1 (`OPEN`)
- **tobacco manufacturing**
- **weapons manufacturers** — whether components count: § Undefined terms Q2 (`DETERMINED`, T2)

Applied through test 2 below (revenue from these activities < 5% of revenue).
**What it does not cover:** every other sector. An instrument whose revenue comes from a sector not on this list is
**unscreened on that sector**, which is not the same as passing it.
**Unscreened sectors** (sectors a certified index or the cross-check screens that this policy does not): none can be
derived at onboarding — no fund is certified, and the cross-check is a rating used for information only, not a sector
screen. M3 adds a line `Vale Policy v2 has no <sector> screen — affects: <held tickers whose primary revenue is in it,
else 'none held'>` for each sector ESGV's or SUSA's index excludes that this policy does not, once it has read that
index's methodology with an E-id.

## Quantitative thresholds
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| 1 | total debt / market capitalisation | < 40% | short-term + long-term borrowings, **including finance leases**; **operating leases excluded** | **spot market capitalisation**; debt from the latest 10-Q / 10-K | TBD — the operator states exclude, exclude until a re-check, or admit with an adjustment |
| 2 | revenue from excluded activities | < 5% | revenue from fossil-fuel extraction, tobacco manufacturing and weapons manufacturing (midstream: Q1 `OPEN`; weapons components: on DET Q2 (T2)) | total revenue — measurement period not stated: Q3 (`OPEN`) | TBD — the operator states exclude, exclude until a re-check, or admit with an adjustment |
| — | interest-bearing assets (cash and equivalents) | — | Vale Policy v2 has no interest-bearing-assets test (the operator named none, 2026-10-14) | — | — |
| — | cross-check, test by test | — | not applicable — MSCI ESG ratings are a rating used for information only, not a threshold standard, so there is no test-by-test absence to list | — | — |

Comparators are the policy's own: `<` on both tests (operator-stated 2026-10-14).

```
READINGS:  both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5)
           — the default, taken because the operator stated no preference (2026-10-14). Test 2's numerator turns on Q1
           (midstream counted / not counted) and its window on Q3; while a term is OPEN, straddling the limit on the
           readings = BORDERLINE — hold, never add.
```

## Instrument and conduct rules
Rules about *how* the operator holds, which no filing can verify and only the operator can enforce. Mirrored in
`INPUTS/portfolio.md` § Constraints, which is where runs read them.

```
BLOCKLIST:  none — the operator named no listed instrument of a held issuer (preferred, convertible, warrant) that the
            policy forbids (q.14 2026-10-14)
CONDUCT:    no margin · no borrowing · no options · no short selling · share lending off · the interest-paying cash sweep
            (Schwab Brokerage) is allowed — operator-stated 2026-10-14, unverified by any run
```

## Certified instruments
No fund held is certified against this policy by a named board (operator-stated 2026-10-14). The shipped
`REFERENCE/` files carry nothing on either fund (`grep -n 'ESGV\|SUSA' REFERENCE/*.md` → no hits, 2026-10-14). The
policy as stated sets no rule on fund types as instruments. How an uncertified fund is rated is § Undefined terms Q4.

| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| ESGV | FTSE US All Cap Choice Index (operator-stated 2026-10-14) | none — no certifier (operator-stated 2026-10-14) | — | the operator states the index excludes fossil fuels and weapons by its methodology, but no body certifies it against this policy; divergence on tobacco, test 1 (debt) and test 2's 5% limit not stated — M3 compares the index methodology to this policy | N/A·NOTFOUND — SAI not read; re-verify: M3 | UNRATED |
| SUSA | Index: TBD — M3 reads it from the issuer's page (E-id) | none — no certifier (operator-stated 2026-10-14) | — | not stated — M3 compares the index methodology to this policy | N/A·NOTFOUND — SAI not read; re-verify: M3 | UNRATED |

## Adjustment / purification
**None.** Vale Policy v2 has no purification or adjustment rule (operator-stated 2026-10-14). `LEDGER/adjustment.md`
reads `NOT APPLICABLE`.

## Undefined terms — numbered, and decided by the desk, never parked
Every term this policy leaves undefined, decided by the desk by the hierarchy below and recorded here as a
determination; revisable the day the issuing body — the operator — rules, by a new policy version. Q1 and Q2 are the
operator's own numbers from prior work; Q3 and Q4 were raised at onboarding (q.9, q.10) and appended after them.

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

*Labelling:* a verdict resting on a determination takes its ordinary status and names it in its basis —
`on DET Q2 (T2)`. **A determination is not a ruling:** never attribute it to the issuing body. While a term is `OPEN`,
its interim applies; deciding it is the desk's task (`OPERATOR.md` § Desk tasks), never the operator's homework.
