# === STANDARD === the screen (written by /onboard 2026-11-26)
Three opted-in criteria sets, combined by the policy line below. Each set's header, thresholds, numerator lines, conduct
rules, purification and undefined terms are its package's own, rendered into its generated region (`criteria/render.py`);
the operator added no threshold (q.9). Everything outside a generated region is the operator's.

```
STANDARD:      three criteria sets, each with its own header below (operator, q.8 2026-11-26: "take each set's own header from its package")
               aaoifi-ss21 — AAOIFI Shari'ah Standard No. 21 (2004 text) · https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf · PUBLISHED 2004-05-20 · VERIFIED 2026-11-15 (package)
               fcna        — Fiqh Council of North America, Council fatwa · https://fiqhcouncil.org/investing-in-stocks/ · PUBLISHED 2024-10-27 · VERIFIED 2026-09-02 (package)
               dic-screen  — Darul Iftaa Chicago fatwas via the 2026-10-11 determinations · https://daruliftaa.us/fatwa/1339/ · PUBLISHED 2026-04-04 · VERIFIED 2026-10-12 (package)
SOURCE:        each set's SOURCE line, in its region below
PUBLISHED:     each set's own (above)        VERIFIED:  each set's own (above); the operator has not re-checked them separately (not stated)
SETS:          aaoifi-ss21@0.1.0, fcna@0.1.0, dic-screen@0.1.0
MULTI-SET POLICY: waterfall: all(aaoifi-ss21, fcna) > dic-screen
OVERLAYS:      none
ADJUDICATOR:   for anything a set leaves open — the operator's own reading, written down in this file (operator, q.8 2026-11-26); none written yet (§ Undefined terms)
```

One-line summary (`criteria/evaluate.py --summary`, printed in every report header): *A company must pass AAOIFI SS-21 and FCNA,
each on its own; DIC fills in only where neither has a rule, or where one leaves a term undefined.*

> **Three sets never average and never "cross-check".** Each is evaluated on its own numerator, denominator and window, in its
> own column; the policy line alone says how their verdicts combine (`criteria/evaluate.py`; DESIGN.md §3.7). AAOIFI SS-21 and
> FCNA are the leads, each on its own rules; DIC fills only a field neither lead has a value for, labelled with the set that
> supplied it. When the leads disagree, the status is `SPLIT·<set-ids>`, never a pass.

## Exclusions by activity
Each set's own list is in its region below (aaoifi-ss21: B7 N/A·NOT SOURCED; fcna: alcohol, gambling, pork products,
conventional financial services, pornography, with an open "etc." (FCNA-Q4); dic-screen: its seven exclusions). **Not covered:**
a sector no applicable list names is unscreened, which is not the same as passing.

**Unscreened sectors** (sectors another opted-in set or a certified fund's screen excludes that the leads' texts do not name):
- aaoifi-ss21 has no enumerated activity list (B7 N/A·NOT SOURCED) — affects: none held by name; every held operating company's activity test rests on fcna's list (and dic-screen's, where it fills)
- fcna has no weapons screen (dic-screen excludes non-defensive weapons; Saturna's screen excludes weapons, `REFERENCE/fcna_ruleset_2026-09-02.md` §1.7(b)) — affects: none held
- fcna has no tobacco screen, and neither has aaoifi-ss21 or dic-screen (Saturna's screen excludes tobacco, REFERENCE §1.7(b)) — affects: none held
- fcna has no fossil fuel extraction screen, and neither has aaoifi-ss21 or dic-screen (Saturna's screen excludes it, REFERENCE §1.7(b)) — affects: none held
- fcna has no unethical-media screen beyond pornography (dic-screen excludes unethical media) — affects: none held

## Quantitative thresholds
Each set's thresholds, numerator lines and denominators are its package's, in its region below — the operator added none (q.9).
Restated here with the operator's breach rule; the region is authoritative for every cell but `On breach`.

| # | Set | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|---|
| 1 | aaoifi-ss21 | B1 interest-bearing debt | ≤ 30% | loans, bonds (leases not named) | market cap; no window — last budget or verified financial position | hold and review at the next filing; sell if it persists through two filings (operator, q.9 2026-11-26) |
| 2 | aaoifi-ss21 | B2 interest-bearing assets | ≤ 30% | interest-taking deposits | market cap (total equity); no window | hold and review at the next filing; sell if it persists through two filings |
| 3 | aaoifi-ss21 | B3 impermissible income | ≤ 5% | interest income, impermissible-activity revenue; open (AAOIFI-Q1): unexplained other income | total income | hold and review at the next filing; sell if it persists through two filings |
| 4 | aaoifi-ss21 | B4 illiquid floor | ≥ 30% | tangible assets, benefits and rights ÷ total assets | total assets | hold and review at the next filing; sell if it persists through two filings (the package's own: N/A·NOT SOURCED) |
| 5 | fcna | B1 interest-bearing debt | < 30% | loans; open (FCNA-Q2): bonds, convertibles, hybrids, finance, operating and unspecified leases | market value; window open (FCNA-Q1) | hold and review at the next filing; sell if it persists through two filings |
| 6 | fcna | B2 interest-bearing assets | < 30% | interest-bearing deposits (out: non-earning cash, money-market funds, government securities, commercial paper, debt securities, loans and notes receivable) | market value; window open (FCNA-Q1) | hold and review at the next filing; sell if it persists through two filings |
| 7 | fcna | B3 impermissible income | ≤ 5% | interest income, impermissible-activity revenue | total revenue | hold and review at the next filing; sell if it persists through two filings |
| 8 | dic-screen | B1 interest-bearing debt | < 30% | loans, bonds, hybrids, finance leases, unspecified leases (out: operating leases) | market cap — spot and 36-month month-end average, all must pass | hold and review at the next filing; sell if it persists through two filings |
| 9 | dic-screen | B2 interest-bearing assets | < 30% | interest-bearing deposits, government securities, commercial paper, debt securities, money-market funds; open (DIC-Q1): five receivable lines | market cap — spot and 36-month average, all must pass | hold and review at the next filing; sell if it persists through two filings |
| 10 | dic-screen | B3 impermissible income | ≤ 5% | interest income, weapons revenue, impermissible-activity revenue | total revenue | hold and review at the next filing; sell if it persists through two filings |
| 11 | dic-screen | B4 illiquid floor | ≥ 30% | non-liquid assets ÷ total assets | total assets | hold and review at the next filing; sell if it persists through two filings |
| 12 | dic-screen | B4b par rule | price > net liquid assets per share | formula open (DIC-Q3) | per share | hold and review at the next filing; sell if it persists through two filings |

Absent tests: fcna has no illiquid floor test · fcna has no par rule (B4b) · aaoifi-ss21 has no par rule (B4b N/A·NOT SOURCED) ·
aaoifi-ss21 has no receivables and cash test · fcna has no receivables and cash test · dic-screen has no receivables and cash test
(Saturna's screen has one: accounts receivable > 45% of total assets excluded, REFERENCE §1.7(b)).

```
READINGS:  both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5)
           (the default — operator: no preference, q.9 2026-11-26); each set's own READINGS lines in its region apply to its open terms;
           while a term is OPEN, straddling the limit on the two readings = BORDERLINE — hold, never add
```

## Instrument and conduct rules
Rules about *how* the operator holds, which no filing can verify — restated in `INPUTS/portfolio.md` § Constraints.

```
FORBIDDEN:   margin · borrowing · options · short selling · share lending (operator-stated 2026-11-26, q.14)
CASH:        interest-bearing cash programs off (operator-stated); dic-screen: any interest received given away in full
BLOCKLIST:   none named by the operator (q.14 2026-11-26) — no held issuer's preferred share, convertible or warrant was named
SETS' OWN:   fcna — common shares only; spot trading only, no derivatives, margin or short selling; no lending shares for a fee ·
             dic-screen — no short selling; DIC-Q6 margin: not used; DIC-Q7 lending: not lent; DIC-Q8 share class: common only ·
             aaoifi-ss21 — B9 N/A·NOT SOURCED
```

## Certified instruments
| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| AMANX | Index: TBD — M3 reads it from the issuer's page (E-id); screen applied: Saturna's own (`REFERENCE/fcna_ruleset_2026-09-02.md` §1.7(b)) | Saturna's Shariah supervisory board, Dr. Mohamed Elgari and Dr. Muhammad Farooq (operator-stated 2026-11-26, from the prospectus) · REFERENCE §1.7(b): "Current certifier: Amanie Advisors" — the two disagree; TBD | prospectus dated 2026-03-28 (operator-stated); no certificate id | debt > 33% of market cap on a trailing 12-month average (the leads: ≤ 30% / < 30%, no average or a 36-month one); a receivables test (> 45% of total assets) none of the three sets has; tobacco, weapons and fossil fuel extraction excluded (REFERENCE §1.7(b)); cash / interest-bearing deposits screen: N/A·NOTFOUND in REFERENCE | N/A·NOTFOUND (SAI not read); re-verify: M3 | PASS-CERTIFIED |
| AMAGX | Index: TBD — M3 reads it from the issuer's page (E-id); screen applied: Saturna's own (REFERENCE §1.7(b)) | Saturna's Shariah supervisory board, Dr. Mohamed Elgari and Dr. Muhammad Farooq (operator-stated 2026-11-26, from the prospectus) · REFERENCE §1.7(b): "Current certifier: Amanie Advisors" — the two disagree; TBD | prospectus dated 2026-03-28 (operator-stated); no certificate id | as AMANX (the same Saturna screen, REFERENCE §1.7(b)) | N/A·NOTFOUND (SAI not read); re-verify: M3 | PASS-CERTIFIED |

Certified to Saturna's screen is not certified to this standard: REFERENCE §1.7(b) — "Amana holdings should not be assumed to
satisfy the FCNA fatwa."

## Adjustment / purification
Separate from the screen (operator, q.12 2026-11-26).

```
BASE:             dividends — purification of dividends (operator-stated 2026-11-26)
TIMING:           given away yearly, in December (operator-stated 2026-11-26)
RATE:             each set's own B5, in its region: aaoifi-ss21 B5 N/A·NOT SOURCED (who owes only) · fcna: the company's
                  unlawful revenue per share, prorated by the days the share was owned · dic-screen: dividends received × the
                  company's impermissible income share. A set's B5 is its own and is never filled from another set.
UNDER THE POLICY: the ranked option — MULTI-SET POLICY waterfall: all(aaoifi-ss21, fcna) > dic-screen; groups: larger
                  (for the group all(aaoifi-ss21, fcna), the larger of the two amounts) — operator, q.12(d) 2026-11-26
CERTIFIED FUNDS:  AMANX, AMAGX — N/A·NOTFOUND — no split document named (operator: don't know, q.12(a) 2026-11-26); never 0
DISPOSE-IN-FULL:  none stated (operator: don't know, q.12(b) 2026-11-26)
WHO OWES ZERO:    none stated — every held name is on the `not stated` list in LEDGER/adjustment.md (q.12(c))
```
Note: the operator's base (dividends) and fcna's B5 base (unlawful revenue per share, prorated by days held, whoever owned the
share in the period) differ; both are recorded, and the run computes each set's own B5 and applies the policy's option to them.

## Undefined terms — numbered, and decided by the desk, never parked
The desk decides each term by the hierarchy below (`PROMPTS/_CORE.md` §C5) and records it as a determination, labelled
`on DET <term> (T<k>)`; a ruling by the issuing body supersedes it. Never parked with the operator as homework.

```
DETERMINATION HIERARCHY   declared by the operator (q.13 2026-11-26): each set's own, as its package states it; nothing added
  aaoifi-ss21  T1 SS-21's own text · T2 N/A·NOT SOURCED · T3 N/A·NOT SOURCED · T4 caution, only where the tiers above genuinely split
  fcna         T1 the Council fatwa of 2024-10-27 (Opinion section) · T2 what it cites (AAOIFI; the International Islamic Fiqh Academy;
               the Islamic Fiqh Council of the Muslim World League), never read as FCNA's own · T3 N/A·NOT SOURCED · T4 caution
  dic-screen   T1 DIC's own fatwas · T2 AAOIFI SS-21 and what DIC's two named screeners do · T3 the Deobandi/Hanafi lineage
               (Mufti Taqi Usmani; askimam; Mufti Faraz Adam; the PSX–Meezan text) · T4 caution, only where T3 still splits
  (each set's full hierarchy is in its region below)
ADJUDICATOR (q.8): the operator's own reading, written down in this file, for anything a set leaves open — none written at onboarding
SUPERSEDED BY:  aaoifi-ss21 — a revised SS-21 or AAOIFI's own ruling (AAOIFI, https://aaoifi.com/) · fcna — a Council fatwa that
                rules on the term (Fiqh Council of North America, https://fiqhcouncil.org/) · dic-screen — a DIC fatwa that rules on
                the term (Darul Iftaa Chicago, https://daruliftaa.us/). The determination is then struck, and kept for the record.
```

Every term below is its package's own (numbered by the package's prefix), first raised for this desk at onboarding; the
operator named none of their own (q.13) and the onboarding raised none at q.9 or q.10.

```
AAOIFI-Q1  B3 open lines: unexplained other income (income_other_unexplained)
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings: unexplained other income counted and not counted, decided only where both agree
FCNA-Q1    B1/B2 "market value": no window and no measurement date
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        compute each candidate window (spot, 36-month month-end average); decided only where all agree, otherwise BORDERLINE (hold, never add)
FCNA-Q2    B1 open lines: bonds, convertibles, hybrids, finance, operating and unspecified leases
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
FCNA-Q4    B7 the list's closing "etc.": sectors the fatwa does not name
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        a sector the fatwa does not name is unscreened on that axis, never passed
DIC-Q1     B2 open lines: loans and notes receivable, captive finance loans, mixed financing receivables, lessor net investment (fixed rent), fixed-price instalment receivables
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        counted (T4)
DIC-Q2     B3 the 5% test on companies with minimal revenue
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        applied literally, as DIC 179 and 1630 apply it
DIC-Q3     B4b the formula for net liquid assets per share
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings, decided where they agree; the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
DIC-Q4     B6 how long a stock may continue to remain non-compliant before the divestment
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's
DIC-Q5     B8 sales of a permissible good to impermissible-business buyers
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        unscreened on that axis; the other tests stand
DIC-Q6     B9 margin borrowing
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        not used
DIC-Q7     B9 share lending, lender side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        not lent
DIC-Q8     B9 share class, investor side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        common shares only
DIC-Q9     B5 a fund held: what the fund's percentage is taken of — its distributions only, or all its earnings, capital gains included
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26
    interim:        distributions received only, capital gains exempt; the other reading printed beside it
DIC-Q10    B5 a fund held: whether the "reasonable estimate" may be the look-through
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26
    interim:        the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists
```
No interim above makes every holding unrateable: each applies to one axis or one reading, and the other tests stand.

---

## The sets' generated regions (rendered by `criteria/render.py --into`; never edited by hand)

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

<!-- set:fcna@0.1.0 BEGIN -->
```
STANDARD:      Fiqh Council of North America (FCNA), Council fatwa "What is the Islamic ruling on investing in stocks?"
SOURCE:        https://fiqhcouncil.org/investing-in-stocks/
PUBLISHED:     2024-10-27
VERIFIED:      2026-09-02 (the ruling body diffed line by line against the 2024-12 archive capture: no change)
SET:           fcna@0.1.0 · edition council-fatwa-2024-10-27 · terms FCNA-Q<n> · authority publisher · framework religious
READ FROM:     REFERENCE/fcna_ruleset_2026-09-02.md §1-§2 (R-fcna)
```

## Exclusions by activity (fcna)
- B7 test: main_activity. Excluded: alcohol; gambling; pork products; conventional financial services (bank, insurance); pornography. [FCNA-C4]
- B7 weapons: not named: the Council did not adopt the defence/weapons item an earlier FCNA-hosted article lists.
- B7 open (FCNA-Q4): the list's closing "etc.": sectors the fatwa does not name; interim: a sector the fatwa does not name is unscreened on that axis, never passed.
- B8 counterparty: N/A·NOT SOURCED. REFERENCE/fcna_ruleset_2026-09-02.md §1.8 records no FCNA fatwa on counterparties (defense segments, services to impermissible customers). URL tried: https://fiqhcouncil.org/investing-in-stocks/
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (fcna)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans; open (FCNA-Q2): bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified | market_value | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing; out: cash_non_earning, money_market_funds, government_securities, commercial_paper, debt_securities, loans_and_notes_receivable; silent filing: not stated by the fatwa | market_value | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity; interest income counted | total_revenue | exclude |

fcna has no illiquid floor test
fcna has no receivables and cash test

- B1 sources: FCNA-C1, FCNA-C8
  - numerators from the latest available financial statements
- B2 sources: FCNA-C2, FCNA-C8; rulings: deposits
- B3 sources: FCNA-C3
  - the fatwa says total revenue; an FCNA-hosted article (not a Council ruling) says total income: the fatwa governs

```
READINGS:  B1: while FCNA-Q2 is OPEN, its open lines are both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
           B1: while FCNA-Q1 is OPEN, compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add)
           B2: while FCNA-Q1 is OPEN, as B1
```

## Instrument and conduct rules (fcna)
- common shares only, not preferred shares. [FCNA-C5, FCNA-C12]
- spot trading of the actual shares only: no CFDs, margin trading, short selling, futures, forwards, options or other derivatives. [FCNA-C6]
- no lending or leasing shares for a fee. [FCNA-C9]
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (fcna)
- label: purification · attribution: revenue_share
- base: the company's unlawful revenue per share, prorated by the days the share was owned in the financial period
- who owes: whoever owned the share at any time during the financial period
- gains: N/A·NOT SOURCED. REFERENCE/fcna_ruleset_2026-09-02.md §1.0: the fatwa does not raise a capital-gains purification rule
- sources: FCNA-C7
- a fund held: N/A·NOT SOURCED. the fatwa covers shares held directly; REFERENCE/fcna_ruleset_2026-09-02.md §4.4 is a checklist question, not a Council rule. URL tried: https://fiqhcouncil.org/investing-in-stocks/
- B5 is this set's own: it is never filled from another set.

## Drift and grace (fcna)
- fcna has no drift and grace test.

## Undefined terms (fcna)
```
DETERMINATION HIERARCHY   fcna@0.1.0
  T1  the Council fatwa of 2024-10-27, its Opinion section only — the standard
  T2  what the fatwa cites: AAOIFI, whose exception it describes but does not incorporate; the International Islamic Fiqh Academy and the Islamic Fiqh Council of the Muslim World League, for the default prohibition — used where T1 leaves the term open; never read as FCNA's own ruling
  T3  N/A·NOT SOURCED — no tradition or named authors are declared by the fatwa
  T4  caution — only where T1 and T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a Council fatwa that rules on the term: the determination is then struck, and kept for the record
```
```
FCNA-Q1  B1 "market value": no window and no measurement date (also B2)
    status:   OPEN
    interim:  compute each candidate window (spot, avg_36m_month_end); decided only where all agree, otherwise BORDERLINE (hold, never add)
    cites:    FCNA-C1, FCNA-C8
FCNA-Q2  B1 open lines: bonds, convertibles, hybrid, finance_lease, operating_lease, lease_unspecified
    status:   OPEN
    interim:  both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
    cites:    FCNA-C1
FCNA-Q4  B7 the list's closing "etc.": sectors the fatwa does not name
    status:   OPEN
    interim:  a sector the fatwa does not name is unscreened on that axis, never passed
    cites:    FCNA-C4
```
DETERMINED (rulings/, each with its tier and what would revise it): deposits
<!-- set:fcna@0.1.0 END -->

<!-- set:dic-screen@0.1.0 BEGIN -->
```
STANDARD:      Darul Iftaa Chicago (DIC) fatwas, read through the public determinations of 2026-10-11
SOURCE:        https://daruliftaa.us/fatwa/1339/
PUBLISHED:     2026-04-04 (fatwa 1339, the fullest statement of the ratios)
VERIFIED:      2026-10-12 (every REFERENCE quotation re-checked against its page)
SET:           dic-screen@0.1.0 · edition determinations-2026-10-11 · terms DIC-Q<n> · authority publisher · framework religious
READ FROM:     REFERENCE/daruliftaa_determinations_2026-10-11.md (R-det), with REFERENCE/daruliftaa_chicago_standard_2026-09-03.md and REFERENCE/daruliftaa_scholar_answers_2026-09-21.md
```

## Exclusions by activity (dic-screen)
- B7 test: primary_activity. Excluded: interest-based finance (banks); insurance; alcohol; gambling; pork and carrion and their distribution; unethical media; non-defensive weapons. [DIC-C10, DIC-C19, DIC-C9, DIC-C11, DIC-C16; rulings: defence]
- B7 weapons: defence customers and defence revenue never fail a name on their own; offensive-weapons revenue, weapon-dedicated parts included, is prohibited income under B3.
- B7 advertising: not excluded: a general platform where businesses advertise themselves is permissible.
- B8: makes or supplies weapons to oppressive or genocidal regimes: fails. [DIC-C12; ruling: defence]
- B8: politically supportive of oppressive regimes without supplying them: avoid (no buys, no adds; a held position need not be sold). [ruling: defence]
- B8: either limb unsourced: ACTIVITY-UNRESOLVED (held: no adds; not held: no buy). [ruling: defence]
- B8 open (DIC-Q5): sales of a permissible good to impermissible-business buyers; interim: unscreened on that axis (the template's default interim); the other tests stand.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (dic-screen)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, hybrid, finance_lease, lease_unspecified; out: operating_lease | market_cap: spot and avg_36m_month_end, all must pass | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing, government_securities, commercial_paper, debt_securities, money_market_funds; out: cash_non_earning, equity_securities; open (DIC-Q1): loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable; silent filing: interest_earning | market_cap: spot and avg_36m_month_end, all must pass | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_weapons, rev_impermissible_activity; interest income counted | total_revenue | exclude |
| B4 | illiquid floor | ≥ 30% | non-liquid assets ÷ total assets; liquid: cash_non_earning, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, receivables | total_assets | exclude |
| B4b | price against net liquid assets per share (the par rule) | > | net liquid assets per share; formula open (DIC-Q3) | per share | exclude |

dic-screen has no receivables and cash test

- B1 sources: DIC-C1, DIC-C2; rulings: leases-lessee, leases-ifrs16, hybrids, averaging; window decided at T4 (determination §2)
  - hybrids (perpetual or subordinated notes, fixed or cumulative preference shares) count at full principal
  - a US GAAP finance lease counts unless its read contract passes the four tests of determination §1; a US GAAP operating lease never counts
  - an IFRS 16 lessee's whole lease liability counts, current plus non-current, as booked (lease_unspecified)
- B2 sources: DIC-C1; rulings: deposits, averaging; window decided at T4 (determination §2); silent_filing decided at factual default (determination §4)
- B3 sources: DIC-C3; rulings: defence
  - interest income counts: a lawful business that deposits surplus money at interest stays permissible while the impermissible part does not exceed 5% of revenue (DIC 179, paraphrased in R-det)
  - offensive-weapons revenue, weapon-dedicated parts included, is prohibited income here (determination §5)
- B4 sources: DIC-C4, DIC-C5; rulings: illiquid-assets; threshold decided at T2 (determination §7 (AAOIFI SS-21 3/19, with T4 choosing between the two authorities DIC cites))
  - book values stand in for market values (a proxy, INFERRED); no majority floor, no flag band

```
READINGS:  B1: every window must pass (spot, avg_36m_month_end)
           B2: every window must pass (spot, avg_36m_month_end)
           B2: while DIC-Q1 is OPEN, its open lines are counted (T4)
           B3: while DIC-Q2 is OPEN, applied literally, as 179 and 1630 apply it
           B4b: while DIC-Q3 is OPEN, its formula is both readings, decided where they agree: liquid assets net of total liabilities, and PSX–Meezan's formula (total assets − non-liquid − long-term liabilities − current liabilities); the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
```

## Instrument and conduct rules (dic-screen)
- no short selling. [DIC-C13]
- a book-entry fractional share is ownership; new fractional buys are paid from settled funds. [DIC-C14; ruling: fractional-shares]
- whole shares may be bought with one's own unsettled sale proceeds through a free broker bridge. [DIC-C15]
- interest-bearing cash off where it can be switched off; any interest received given away in full. [FROM REPO: REFERENCE/daruliftaa_determinations_2026-10-11.md The investor's own cash (DIC, VERIFIED 2026-10-01)]
- open (DIC-Q6): margin borrowing; interim: not used.
- open (DIC-Q7): share lending, lender side; interim: not lent.
- open (DIC-Q8): share class, investor side; interim: common shares only.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (dic-screen)
- label: purification · attribution: revenue_share
- base: dividends received × the company's impermissible income share
- who owes: the holder who receives the dividend
- gains: exempt on a compliant business; a business that is itself impermissible: divest, and all profit, capital gains included
- sources: DIC-C9, DIC-C18, DIC-C8, DIC-C7
- a fund held: the proportionate amount of its minority impermissible investments, the percentage of non-compliant income, is given in ṣadaqa; a reasonable estimate is accepted, since exact proportions for each fund are impractical (applies if the majority of the fund's holdings are in permissible sectors) [DIC-C20, DIC-C21, DIC-C22, DIC-C23]
  - open (DIC-Q9, base): what the fund's percentage is taken of: its distributions only, or all its earnings, capital gains included (neither 29 nor 68 says); interim: distributions received only, capital gains exempt, as this set's own B5 reads a compliant holding (its gains field); the other reading printed beside it.
  - open (DIC-Q10, share): whether the 'reasonable estimate' may be the look-through: the sum over constituents of weight × that constituent's impermissible share of income under this set's B3 (the whole of it for a constituent whose business is impermissible); interim: the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists.
- B5 is this set's own: it is never filled from another set.

## Drift and grace (dic-screen)
- open (DIC-Q4): how long a stock may 'continue to remain non-compliant' before the divestment; interim: hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's.
- buffer: none stated
- a fail at purchase: failed a ratio when bought: sell, and give all realised profit (capital gains and dividends) to ṣadaqa; no profit, nothing owed. [ruling: gains-after-failed-ratio]
- a drift sale: bought compliant and later drifted out: no gain obligation; only the impermissible share of dividends is purified. [DIC-C6, DIC-C7]
- editions at purchase: a purchase is judged by the readings recognised on its date; a caution adopted later binds forward only. [DIC-C17; ruling: later-caution]
- sources: DIC-C6; rulings: gains-after-failed-ratio, later-caution

## Undefined terms (dic-screen)
```
DETERMINATION HIERARCHY   dic-screen@0.1.0
  T1  DIC's own fatwas — the standard
  T2  what DIC points to: AAOIFI Shari'ah Standard 21, which DIC's screening fatwas footnote for the 30/30/5 ratios, and what the two screeners DIC names actually do — the closest outside proxy for how DIC's ratios are applied, not an extension of DIC
  T3  the Deobandi/Hanafi lineage DIC belongs to: Mufti Taqi Usmani; askimam (Mufti Ebrahim Desai); Mufti Faraz Adam; the PSX–Meezan screening text — used where T1 and T2 leave the term open
  T4  caution (iḥtiyāṭ) — only where T3 still leaves a real split; every use states what it costs
SUPERSEDED BY:  a DIC fatwa that rules on the term: the determination is then struck, and kept for the record
```
```
DIC-Q1  B2 open lines: loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable
    status:   OPEN
    interim:  counted (T4)
    cites:    DIC-C1, DIC-C13
DIC-Q2  B3 the 5% test on companies with minimal revenue
    status:   OPEN
    interim:  applied literally, as 179 and 1630 apply it
    cites:    DIC-C3
DIC-Q3  B4b the formula for net liquid assets per share
    status:   OPEN
    interim:  both readings, decided where they agree: liquid assets net of total liabilities, and PSX–Meezan's formula (total assets − non-liquid − long-term liabilities − current liabilities); the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
    cites:    DIC-C5
DIC-Q4  B6 how long a stock may 'continue to remain non-compliant' before the divestment
    status:   OPEN
    interim:  hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's
    cites:    DIC-C6
DIC-Q5  B8 sales of a permissible good to impermissible-business buyers
    status:   OPEN
    interim:  unscreened on that axis (the template's default interim); the other tests stand
    cites:    DIC-C12
DIC-Q6  B9 margin borrowing
    status:   OPEN
    interim:  not used
    cites:    DIC-C15
DIC-Q7  B9 share lending, lender side
    status:   OPEN
    interim:  not lent
    cites:    DIC-C13
DIC-Q8  B9 share class, investor side
    status:   OPEN
    interim:  common shares only
    cites:    DIC-C13
DIC-Q9  B5 a fund held: what the fund's percentage is taken of: its distributions only, or all its earnings, capital gains included (neither 29 nor 68 says)
    status:   OPEN
    interim:  distributions received only, capital gains exempt, as this set's own B5 reads a compliant holding (its gains field); the other reading printed beside it
    cites:    DIC-C20, DIC-C23, DIC-C8
DIC-Q10  B5 a fund held: whether the 'reasonable estimate' may be the look-through: the sum over constituents of weight × that constituent's impermissible share of income under this set's B3 (the whole of it for a constituent whose business is impermissible)
    status:   OPEN
    interim:  the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists
    cites:    DIC-C21, DIC-C22, DIC-C23
```
DETERMINED (rulings/, each with its tier and what would revise it): leases-lessee · leases-ifrs16 · hybrids · averaging · deposits · defence · illiquid-assets · gains-after-failed-ratio · later-caution · fractional-shares
<!-- set:dic-screen@0.1.0 END -->
