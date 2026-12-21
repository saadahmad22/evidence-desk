# === STANDARD === the screen
The operator screens (q.7, 2026-10-14) against their own written policy, and **the operator is its issuing body**.
Written by `/onboard` on 2026-10-14 from the operator's answers (q.7–q.13); `INPUTS/CLAUDE.md` § Seam 3 lists what a
usable standard must state. A run applies this file as written and never edits it.

```
STANDARD:      Vale Responsible Investing Policy v2 — written and issued by the operator, Robin Vale (no external issuing body)
SOURCE:        https://example.com/vale-policy-v2     # the operator calls this a stand-in URL (2026-10-14)
PUBLISHED:     2026-03-01        VERIFIED:  2026-10-01 (operator-stated: last checked it had not changed)
CROSS-CHECK:   MSCI ESG ratings — for information only; when they disagree, the Vale policy wins (operator-stated 2026-10-14)
               URL: TBD — the operator names the MSCI page a run should read
```

## Exclusions by activity
The policy excludes three activities (operator-stated 2026-10-14). Test 2 below applies them at a revenue limit.
- **fossil-fuel extraction** — whether midstream (pipelines) counts is undefined: **Q1, OPEN**
- **tobacco manufacturing**
- **weapons manufacturers** — components count only above 10% of revenue: **DET Q2 (T2)**

**What it does not cover — the absence of a rule is a finding; an instrument is reported unscreened on it, never passed:**
- any activity not named above
- interest-bearing assets (cash, deposits, short-term investments): no test
- interest income: not counted in any revenue test
- an ESG-rating floor: none — the MSCI ESG rating is information only (CROSS-CHECK)
- **Unscreened sectors** (sectors the cross-check or a fund's index screens and this policy does not): none identified
  at onboarding. The cross-check is a rating, not a sector screen; no held fund is certified (§ Certified
  instruments); ESGV's index exclusions as the operator stated them — fossil fuels and weapons — are both screened
  here. Neither fund's full index exclusion list is on file: M3 reads each methodology (with an E-id), and every sector
  it screens that this policy does not is added here as `Vale policy has no <sector> screen — affects: <held tickers
  whose primary revenue is in it, else 'none held'>`.

## Quantitative thresholds
Comparators are the policy's own (`<`, operator-stated). Measurement: debt from the latest 10-Q/10-K against spot market
capitalisation (operator-stated); the revenue period is not stated by the policy — Q3.

| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| 1 | Debt | < 40% | short-term + long-term borrowings, **finance leases included; operating leases excluded** (operator-stated) — from the latest 10-Q/10-K | **spot market capitalisation** | TBD — the operator (the issuing body) states: exclude · exclude until a re-check · admit with an adjustment |
| 2 | Revenue from excluded activities | < 5% | revenue from fossil-fuel extraction + tobacco manufacturing + weapons manufacturing (midstream: Q1 OPEN · weapons components: counted only if > 10% of revenue, DET Q2) | total revenue — period undefined: **Q3** | TBD — the operator (the issuing body) states: exclude · exclude until a re-check · admit with an adjustment |
| — | MSCI ESG ratings has no debt / market-cap test | — | — | — | — |
| — | MSCI ESG ratings has no excluded-activity revenue test | — | — | — | — |
| — | Vale policy has no ESG-rating test (the MSCI rating is information only) | — | — | — | — |

```
READINGS:  both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5)
           — the default; the operator stated no preference (q.9, 2026-10-14). Test 1's numerator is fully stated (one
           reading). Test 2's turns on Q1 (OPEN — narrow: upstream extraction only · broad: + midstream pipelines) and
           Q2 (DETERMINED). While a term is OPEN, straddling the limit on the two readings = BORDERLINE — hold, never add.
```

> **Test 1 is geared to price** (spot market capitalisation is its denominator): a falling price raises the ratio. A
> run records the flip price as a named trigger in `LEDGER/screen_ledger.md` once the ratio is derived.

## Instrument and conduct rules
How the operator holds — no filing can verify these; only the operator can, at the broker. Also in
`INPUTS/portfolio.md` § Constraints (operator-stated 2026-10-14, q.14–q.15).
- forbidden: **margin · borrowing · options · short selling**
- share lending: **off** — declined, not ineligibility
- interest-bearing cash programs: not forbidden; share classes: no rule stated
```
BLOCKLIST:  none — the operator names no listed instrument of a held issuer (preferred, convertible, warrant) that this policy forbids (q.14 2026-10-14)
```

## Certified instruments
**No held fund is certified against this policy** (operator-stated 2026-10-14, q.10). Pre-read on 2026-10-14:
`grep -n` for ESGV and SUSA across `REFERENCE/*.md` — 0 hits each, so there was nothing to pre-fill. The operator
states no rule restricting a fund *type*, and the policy's text is not in this repo; both held funds are equity ETFs,
so no fund-type term was raised (q.10 iii). How a fund no body certifies is rated is **Q4** (OPEN).

| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| ESGV | FTSE US All Cap Choice Index (operator-stated 2026-10-14) | N/A·NOTFOUND — none: no body certifies it against this policy (operator-stated 2026-10-14); not in `REFERENCE/` | — (no certificate) | operator-stated: the index excludes fossil fuels and weapons by its methodology. Not stated and not in `REFERENCE/`: whether it excludes tobacco manufacturing, applies any debt / market-cap test or a 5% revenue limit, and its measurement window — M3 reads the index methodology (E-id) | N/A·NOTFOUND — SAI unread; re-verify: M3 | UNRATED |
| SUSA | Index: TBD — M3 reads it from the issuer's page (E-id) | N/A·NOTFOUND — none: no certifier (operator-stated 2026-10-14); not in `REFERENCE/` | — (no certificate) | TBD — M3 reads the index methodology (E-id) once the index is named | N/A·NOTFOUND — SAI unread; re-verify: M3 | UNRATED |

## Adjustment / purification
**None — the policy has no purification or adjustment rule** (operator-stated 2026-10-14, q.12). So (a) a fund's
own distributions owe nothing under this policy; (b) no income is disposed of in full — `DISPOSE-IN-FULL: none`;
(c) the owes-zero / pays / not-stated lists do not apply. `LEDGER/adjustment.md` reads NOT APPLICABLE.

## Undefined terms — numbered, and decided by the desk, never parked
Every term the policy leaves undefined, decided by the desk by the hierarchy below and recorded here as a
determination; the operator — the issuing body — may rule on any of them in a new policy version, which supersedes it.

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

**How a verdict that rests on a determination is labelled:** its ordinary status on the determined reading, with
`on DET Q<n> (T<k>)` in its basis (and the verdict another reading would give, where it differs). **A determination
is not a ruling** — never attribute it to the operator's policy text. **While a term is `OPEN`,** its interim applies,
a verdict that turns on it is `BORDERLINE` — hold, never add — and deciding it is the desk's next task
(`PROMPTS/_CORE.md` §C5). A missing fact is a `LEDGER/browser_queue.md` row, not an undefined term.
