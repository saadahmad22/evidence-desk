# === STANDARD === aaoifi-ss21@0.1.0: AAOIFI Shari'ah Standard 21

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/aaoifi-ss21/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:aaoifi-ss21@0.1.0 BEGIN -->
```
STANDARD:      AAOIFI Shari'ah Standard No. 21, Financial Paper (Shares and Bonds), 2004 text
SOURCE:        https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
PUBLISHED:     2004-05-20 (no revision found)
VERIFIED:      2026-11-15 (B1-B4 sentences quoted from the publisher's PDF as served that day; sha256 of its text in citations.json)
SET:           aaoifi-ss21@0.1.0 · edition ss21-2004 · terms AAOIFI-Q<n> · authority publisher · framework religious
READ FROM:     SS-21 as served at the source URL on 2026-11-15 (B1-B4), and the SS-21 phrases quoted in REFERENCE/fcna_ruleset_2026-09-02.md §1-§2 and REFERENCE/daruliftaa_determinations_2026-10-11.md (B5)
```

## Exclusions by activity (aaoifi-ss21)
- B7 excluded activities: N/A·NOT SOURCED. REFERENCE records prohibited activity generally, not enumerated in the screening clauses, and quotes no list. URL tried: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
- B8 counterparty: N/A·NOT SOURCED. nothing on counterparties is quoted or reported in REFERENCE. URL tried: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (aaoifi-ss21)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 30% | loans, bonds | market_cap | exclude |
| B2 | interest-bearing assets | ≤ 30% | deposits_interest_bearing | market_cap_total_equity | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity; open (AAOIFI-Q1): income_other_unexplained; interest income counted | total_income | exclude |
| B4 | illiquid floor | ≥ 30% | market value of tangible assets, benefits and rights ÷ total assets; liquid: cash_non_earning, deposits_interest_bearing, debt_securities, receivables | total_assets | N/A·NOT SOURCED |

aaoifi-ss21 has no receivables and cash test

- B1 sources: AAOIFI-C10, AAOIFI-C13, AAOIFI-C15, AAOIFI-C1, AAOIFI-C2, AAOIFI-C8
  - the numerator is money raised as loan on interest, long- or short-term; the text names no instrument: bonds are counted because SS-21's basis section calls them, in their customary nature, a loan (INFERRED, one step); leases are not named
  - no window: the percentages are taken from the last budget or verified financial position (3/4/5)
  - raising loans on interest is prohibited whatever the amount: the 30% is a tolerance, not a permission
- B2 sources: AAOIFI-C11, AAOIFI-C13, AAOIFI-C3, AAOIFI-C4, AAOIFI-C5, AAOIFI-C8
  - interest-taking deposits of any term (short, medium or long); no other instrument is named
  - no window: the last budget or verified financial position (3/4/5)
  - such deposits are prohibited whatever their amount: the 30% is a tolerance, not a permission
- B3 sources: AAOIFI-C12, AAOIFI-C13, AAOIFI-C6, AAOIFI-C7, AAOIFI-C8
  - prohibited income from any source counts: a prohibited activity, a prohibited asset, or some other way; an undisclosed source is to be identified with due care
  - no window: the last budget or verified financial position (3/4/5)
- B4 sources: AAOIFI-C14
  - 3/19 states the condition under which the shares trade without the rules of sarf or of debts; what a breach costs is not stated in the clause, so on breach is N/A·NOT SOURCED
  - total assets include all assets, benefits, rights and cash liquidity: the corporation's debts, current accounts with others, and bonds it holds
  - B4b (the par rule): N/A·NOT SOURCED: no SS-21 sentence on it is quoted

```
READINGS:  B3: while AAOIFI-Q1 is OPEN, its open lines are both readings: income_other_unexplained counted and not counted, decided only where both agree
           B3: while AAOIFI-Q1 is OPEN, an income line the filing does not explain (other income with no breakdown) is computed in and out of B3's numerator, decided only where both agree
```

## Instrument and conduct rules (aaoifi-ss21)
- B9 conduct: N/A·NOT SOURCED. REFERENCE finds no conduct rule in the screening clauses and quotes none of SS-21's other clauses on it. URL tried: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (aaoifi-ss21)
- label: purification · attribution: revenue_share
- B5 purification: N/A·NOT SOURCED. REFERENCE quotes who owes (3/4/6/1), not the base or its formula (3/4/6/4). The recipient phrase REFERENCE attributes to AAOIFI ('given away as charity without expectation of reward', fcna_ruleset §2.1) was NOT-FOUND in the PDF on 2026-11-15, so it is not used. URL tried: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf Quoted so far: who_owes: the owner at the end of the financial period, even if payment falls due when the final statements are issued [AAOIFI-C9].
- a fund held: N/A·NOT SOURCED. 3/4/7 and 3/4/6/6 are not quoted in REFERENCE
- B5 is this set's own: it is never filled from another set.

## Drift and grace (aaoifi-ss21)
- B6 drift and grace: N/A·NOT SOURCED. REFERENCE paraphrases 3/4/8 (the ratios hold through the holding period) and quotes none of it. URL tried: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf

## Undefined terms (aaoifi-ss21)
```
DETERMINATION HIERARCHY   aaoifi-ss21@0.1.0
  T1  SS-21's own text — the standard
  T2  N/A·NOT SOURCED — no source SS-21 points to is quoted in REFERENCE
  T3  N/A·NOT SOURCED — no tradition is declared in the quoted text
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  a revised edition of SS-21, or AAOIFI's own ruling on the term
```
```
AAOIFI-Q1  B3 open lines: income_other_unexplained (also B3)
    status:   OPEN
    interim:  both readings: income_other_unexplained counted and not counted, decided only where both agree
    cites:    AAOIFI-C12
```
<!-- set:aaoifi-ss21@0.1.0 END -->
