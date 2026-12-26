# === STANDARD === the screen (Pat Linde, onboarded 2026-11-26)
The operator screens and chose no set (q.7, 2026-11-26), so the default set dic-screen@0.1.0 is written. Its header,
thresholds, numerator lines, readings, conduct rules, adjustment and determination hierarchy are its package's own,
rendered below by `criteria/render.py` (q.8, q.9, q.13: "each set's own, as its package states it"). Never edit inside
the generated region; re-render it.

```
STANDARD:      Darul Iftaa Chicago (DIC) — the package's own header, in the generated region below (q.8)
SOURCE:        https://daruliftaa.us/fatwa/1339/
PUBLISHED:     2026-04-04            VERIFIED:  2026-10-12 (the package's own; q.8: take each set's header from its package)
SETS:          dic-screen@0.1.0
OVERLAYS:      none
ADJUDICATOR:   for anything a set leaves open, the operator's own reading, written down here (operator-stated 2026-11-26, q.8);
               until the operator writes one, each OPEN term is decided by the set's own hierarchy (q.13) and its interim applies
```

## Operator's lines (outside the generated region)

### On breach (q.9, operator-stated 2026-11-26) — operative for every test of every set
The package's region prints `exclude`; the operator's rule replaces it for what a breach does:

| Test | On breach |
|---|---|
| B1 interest-bearing debt | hold and review at the next filing; sell if it persists through two filings |
| B2 interest-bearing assets | hold and review at the next filing; sell if it persists through two filings |
| B3 impermissible income | hold and review at the next filing; sell if it persists through two filings |
| B4 illiquid floor | hold and review at the next filing; sell if it persists through two filings |
| B4b price against net liquid assets per share | hold and review at the next filing; sell if it persists through two filings |
| B7/B8 activity exclusions | hold and review at the next filing; sell if it persists through two filings |

```
READINGS:  both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5)
           (q.9 default — the operator stated no preference, 2026-11-26); the set's own READINGS lines below apply per test
```

### Absent tests and unscreened sectors (against the certified funds' screen, q.10)
- Darul Iftaa Chicago has no accounts-receivable test (Saturna's Amana screen: receivables > 45% of total assets excluded, REFERENCE/fcna_ruleset_2026-09-02.md §(b)) — see also the region's `dic-screen has no receivables and cash test`
- Darul Iftaa Chicago has no tobacco screen — affects: none held
- Darul Iftaa Chicago has no fossil-fuel extraction screen — affects: none held
- Darul Iftaa Chicago has no defensive-weapons screen (it excludes non-defensive weapons only; Saturna excludes weapons) — affects: none held

### Funds as instruments (q.10 iii)
DIC admits a mutual fund when the majority of its holdings are in permissible businesses, with proportionate purification
(REFERENCE/daruliftaa_chicago_standard_2026-09-03.md, fatwas 29, 68 et al.); money-market funds are impermissible (1590).
Neither held fund is a money-market fund (operator: mutual funds). No fund type held is restricted, so no new term.

## Instrument and conduct rules (operator)
Rules about how the operator holds; a run can report on them but cannot check them (q.14, operator-stated 2026-11-26).
Also in `INPUTS/portfolio.md` § Constraints.
- No margin · no borrowing · no options · no short selling · no share lending · interest-bearing cash programs off.
- BLOCKLIST: TBD — operator (or a run, by E-id) names any listed preferred share, convertible or warrant of VQZXJ, XKQVZ, ZJQVX; none named at onboarding (2026-11-26)

## Certified instruments (q.10)
| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| AMANX | Saturna's own Amana Shariah screen (REFERENCE/fcna_ruleset_2026-09-02.md §(b)); Index: TBD — M3 reads it from the issuer's page (E-id) | Saturna Capital's Shariah supervisory board — Dr. Mohamed Elgari and Dr. Muhammad Farooq, named in the prospectus (operator-stated 2026-11-26); REFERENCE/fcna_ruleset_2026-09-02.md §(b) names Amanie Advisors as the current certifier — TBD: the two disagree; the prospectus's Shariah section settles it | prospectus dated 2026-03-28 (operator-stated) | debt > 33% of market cap on a trailing 12-month average (DIC: < 30% on spot and the 36-month average, both must pass); receivables > 45% of total assets (DIC has no such test); excludes tobacco, weapons, fossil-fuel extraction (DIC: non-defensive weapons only) (REFERENCE/fcna_ruleset_2026-09-02.md §(b)); no cash/interest-bearing-asset test stated there — N/A·NOTFOUND | N/A·NOTFOUND; re-verify: M3 | PASS-CERTIFIED |
| AMAGX | Saturna's own Amana Shariah screen (REFERENCE/fcna_ruleset_2026-09-02.md §(b)); Index: TBD — M3 reads it from the issuer's page (E-id) | Saturna Capital's Shariah supervisory board — Dr. Mohamed Elgari and Dr. Muhammad Farooq, named in the prospectus (operator-stated 2026-11-26); REFERENCE/fcna_ruleset_2026-09-02.md §(b) names Amanie Advisors as the current certifier — TBD: the two disagree; the prospectus's Shariah section settles it | prospectus dated 2026-03-28 (operator-stated) | debt > 33% of market cap on a trailing 12-month average (DIC: < 30% on spot and the 36-month average, both must pass); receivables > 45% of total assets (DIC has no such test); excludes tobacco, weapons, fossil-fuel extraction (DIC: non-defensive weapons only) (REFERENCE/fcna_ruleset_2026-09-02.md §(b)); no cash/interest-bearing-asset test stated there — N/A·NOTFOUND | N/A·NOTFOUND; re-verify: M3 | PASS-CERTIFIED |

## Adjustment / purification (q.12, operator-stated 2026-11-26)
- Rule: purification of dividends — dividend × the company's impermissible-income ratio, given away yearly in December.
  The set's own B5 (region below) agrees on the base: dividends received × the company's impermissible income share.
- (a) Certified funds: the fund's own published purification figure, if it gives one (operator). No document or figure named:
  - AMANX: N/A·NOTFOUND — split not published to this desk; operator named no document or figure (2026-11-26)
  - AMAGX: N/A·NOTFOUND — split not published to this desk; operator named no document or figure (2026-11-26)
  - (the set's DIC-Q9 and DIC-Q10 interims govern until a figure is found: distributions only; a certified fund's own published figure preferred)
- (b) DISPOSE-IN-FULL: none named — no interest-bearing sweep stated (Merrill Edge taxable: non-interest settlement account; Interactive Brokers: no interest below $10,000 — operator-stated 2026-11-26)
- (c) Who owes zero: no name stated. Pays: none stated. Not stated: VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX.
- (d) Policy: single set — the adjustment follows dic-screen@0.1.0's B5. (e) Disposal rule: not applicable — no ethical or secular set chosen.

## Undefined terms — operator's entries (the terms themselves are the set's, in the generated region)
The hierarchy is the set's own (q.13: "each set's own, as its package states it; nothing to add"); `SUPERSEDED BY:` a DIC
fatwa that rules on the term. The operator added no terms and ruled on none (2026-11-26). Every term below is decided by
the desk; it is never the operator's homework.
```
DIC-Q1   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's (counted, T4)
DIC-Q2   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's (applied literally)
DIC-Q3   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's (both readings; a straddle is BORDERLINE)
DIC-Q4   affects: none named   status: OPEN since onboarding 2026-11-26   interim: the package's; the operator's On-breach rule above (sell if a breach persists through two filings) is the operator's own line for what a breach does
DIC-Q5   affects: none named   status: OPEN since onboarding 2026-11-26   interim: unscreened on that axis; the other tests stand
DIC-Q6   affects: none named   status: OPEN since onboarding 2026-11-26   interim: not used (and the operator forbids margin, q.14)
DIC-Q7   affects: none named   status: OPEN since onboarding 2026-11-26   interim: not lent (and the operator forbids share lending, q.14)
DIC-Q8   affects: none named   status: OPEN since onboarding 2026-11-26   interim: common shares only
DIC-Q9   affects: none named — in scope by class: AMANX, AMAGX (funds held)   status: OPEN since onboarding 2026-11-26   interim: the package's (distributions only)
DIC-Q10  affects: none named — in scope by class: AMANX, AMAGX (funds held)   status: OPEN since onboarding 2026-11-26   interim: the package's (look-through; a certified fund's own published figure preferred)
```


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
