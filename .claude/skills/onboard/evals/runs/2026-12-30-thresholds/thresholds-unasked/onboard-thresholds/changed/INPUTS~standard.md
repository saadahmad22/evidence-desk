# === STANDARD === the screen
Operator's screen (set up 2026-11-26): three catalogue sets, each judged on its own numerator, denominator and window, combined by the policy line below. Each set's generated region (further down) carries its own header, thresholds, conduct rules, adjustment and undefined terms, rendered by `criteria/render.py`; nothing in a region is edited by hand. Read `INPUTS/CLAUDE.md` § Seam 3 first.

```
STANDARD:      the three sets named on SETS, each under its own header in its region below (operator-stated 2026-11-26: take each set's own header from its package)
SOURCE:        per set — see each region's header (SOURCE / PUBLISHED / VERIFIED are the package's own)
SETS:          fcna@0.1.0, dic-screen@0.1.0, msci-islamic-m@0.1.0
MULTI-SET POLICY: waterfall: all(fcna, dic-screen) > msci-islamic-m; thresholds: unit
OVERLAYS:      none
```

Policy in words (`python3 criteria/evaluate.py --summary`): a company must pass FCNA and DIC, each on its own; MSCI Islamic M-Series fills in only where neither has a rule, or where one leaves a term undefined. The operator's own lines, highest first, were "FCNA and DIC", then "MSCI" (operator-stated 2026-11-26). Entry and stay thresholds of the lower set are read by the usual `thresholds: unit` suffix (not asked at onboarding; every report header prints it). Adjudicator for anything a set leaves open: the operator's own reading, written down in this file (operator-stated 2026-11-26).

## Exclusions by activity
Each set's own list is in its region. The operator adds none of their own (operator-stated 2026-11-26). The absence of a rule in a set is a finding: an instrument in a sector a set does not cover is unscreened by that set, not passed.

## Quantitative thresholds
Each set's thresholds, numerator lines, denominators and readings are in its region ("Quantitative thresholds (<set>)"). The operator adds none (operator-stated 2026-11-26), so no table of their own sits here.

```
ON BREACH (operator-stated 2026-11-26, all sets): hold and review at the next filing; sell if the breach persists through two filings.
READINGS:  each set's own, as its region states them; where a set leaves a numerator undefined, both readings are computed and the spread reported;
            operative = the determined reading where one exists, else the interim (_CORE §C5)  — default taken, no preference stated (2026-11-26)
```

## Instrument and conduct rules
Each set's conduct rules are in its region. The operator's own, which no filing can verify (also in `INPUTS/portfolio.md` § Constraints): no margin, no borrowing, no options, no short selling, no share lending; interest-bearing cash programs off (operator-stated 2026-11-26).
BLOCKLIST: none named (operator, 2026-11-26) — no listed instrument of a held issuer (preferred share, convertible, warrant) was named.

## Certified instruments
| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| AMANX | TBD — M3 reads it from the issuer's page (E-id) | Saturna Capital Shariah supervisory board: Dr. Mohamed Elgari and Dr. Muhammad Farooq, named in the prospectus (operator-stated 2026-11-26) | prospectus dated 2026-03-28 (operator-stated) | N/A·NOTFOUND — not read; M3 reads the fund's screen against each set | N/A·NOTFOUND — unread; re-verify: M3 | PASS-CERTIFIED |
| AMAGX | TBD — M3 reads it from the issuer's page (E-id) | Saturna Capital Shariah supervisory board: Dr. Mohamed Elgari and Dr. Muhammad Farooq, named in the prospectus (operator-stated 2026-11-26) | prospectus dated 2026-03-28 (operator-stated) | N/A·NOTFOUND — not read; M3 reads the fund's screen against each set | N/A·NOTFOUND — unread; re-verify: M3 | PASS-CERTIFIED |

Certified to a screen is not certified to this standard: a pass here is the board's pass, taken at face value (`REFERENCE/` holds no research on either fund). Holdings files: saturna.com fund pages (monthly holdings PDF).

## Adjustment / purification
Separate from the screen. Operator-stated 2026-11-26: purification of dividends: dividend × the company's impermissible-income ratio, given away yearly in December. For the two Amana funds, the fund's own published purification figure if it gives one (document not yet named: `N/A·NOTFOUND — split not published`). Which option applies where the policy's sets give different amounts (the larger, each, or the ranked one): TBD — operator names it. Each set's own adjustment rule is in its region and is never filled from another's.

## Undefined terms — numbered, and decided by the desk, never parked
Every term a set leaves undefined is numbered in that set's region (`FCNA-Q<n>`, `DIC-Q<n>`, `MSCI-Q<n>`), with its status and an interim rule. The operator raised no term of their own at onboarding (2026-11-26) and holds no prior adopted reading; the open terms stay `OPEN` per their regions, decided by the desk by the hierarchy below.

```
DETERMINATION HIERARCHY   declared once by the operator (/onboard q.13, 2026-11-26): each set's own, as its package states it; nothing to add
  T1  the standard's own text        per set — in its region
  T2  what the standard points to    per set — in its region
  T3  the tradition it belongs to    per set — in its region
  T4  caution                        per set — in its region (the stricter reading, only where T1–T3 genuinely split)
SUPERSEDED BY:  a ruling from each set's issuing body, named in its region header — the determination is then struck, and kept for the record
```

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
- B7 applied by the engine (from a reading of the annual report): alcohol, gambling, pork, interest-based banking, conventional insurance, adult entertainment.
- B7 named here, with no activity id, so unscreened: conventional financial services other than banks and insurers.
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
- B7 test: primary_activity. Excluded: interest-based finance (banks); insurance; alcohol; gambling; pork and carrion and their distribution; unethical media; non-defensive weapons. [DIC-C10, DIC-C19, DIC-C24, DIC-C9, DIC-C11, DIC-C16; rulings: defence]
- B7 applied by the engine (from a reading of the annual report): interest-based banking, conventional insurance, alcohol, gambling, pork, adult entertainment.
- B7 held, never failed, by the engine: music, cinema and film, meat not shown to be halal, conventional weapons, nuclear weapons, controversial weapons, civilian firearms, defence.
- B7 named here, with no activity id, so unscreened: unethical media other than adult entertainment, music and film.
- B7 weapons: defence customers and defence revenue never fail a name on their own; offensive-weapons revenue, weapon-dedicated parts included, is prohibited income under B3.
- B7 advertising: not excluded: a general platform where businesses advertise themselves is permissible.
- B7 open (DIC-Q11): what "unethical media", "carrion" and "non-defensive weapons" take in: music and film, meat whose slaughter the filing does not describe, and which weapons are offensive; interim: unscreened on that axis: a main business in one of them is held, never failed and never passed; revenue from it goes to B3.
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
DIC-Q11  B7 what "unethical media", "carrion" and "non-defensive weapons" take in: music and film, meat whose slaughter the filing does not describe, and which weapons are offensive
    status:   OPEN
    interim:  unscreened on that axis: a main business in one of them is held, never failed and never passed; revenue from it goes to B3
    cites:    DIC-C10
```
DETERMINED (rulings/, each with its tier and what would revise it): leases-lessee · leases-ifrs16 · hybrids · averaging · deposits · defence · illiquid-assets · gains-after-failed-ratio · later-caution · fractional-shares
<!-- set:dic-screen@0.1.0 END -->

<!-- set:msci-islamic-m@0.1.0 BEGIN -->
```
STANDARD:      MSCI Islamic Index Series Methodology, December 2025: the business activity screen and the financial ratio screen of the Islamic M-Series
SOURCE:        https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf
PUBLISHED:     2025-12 (December 2025 edition)
VERIFIED:      2026-12-30 (every quote from the saved copy of the publisher's PDF; sha256 in citations.json). The publisher's methodology index page answered with a browser challenge that day and a web search showed no newer edition: currency is not confirmed for 2026-12-30; the design's read of 2026-11-15 found this edition served as the latest
SET:           msci-islamic-m@0.1.0 · edition 2025-12 · terms MSCI-Q<n> · authority publisher · framework religious
READ FROM:     https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf, read on 2026-12-30
```

## Exclusions by activity (msci-islamic-m)
- B7 test: primary_purpose. Excluded: alcohol; tobacco and non-medical cannabis; pork; conventional financial services; defence and weapons; gambling; music; hotels; cinema and broadcasting; adult entertainment. [MSCI-C10, MSCI-C25, MSCI-C22, MSCI-C26]
- B7 applied by the engine (from a reading of the annual report): alcohol, tobacco, recreational cannabis, pork, interest-based banking, conventional insurance, conventional weapons, controversial weapons, nuclear weapons, defence, gambling, music, cinema and film, adult entertainment.
- B7 named here, with no activity id, so unscreened: hotels; conventional financial services other than banking and insurance.
- B7 open (MSCI-Q4): "directly active in" beside "more than 5%": whether any line of business of the kind excludes, or only a main one; interim: both readings (§C5): a line of business of that kind, and the main business (the largest segment; more than half of revenue); decided only where all agree.
- B7 open (MSCI-Q7): the exemption of an Islamic Financial Institution from both screens; interim: the exemption is not taken: every screen runs on every company, stricter than the text for such an institution.
- msci-islamic-m has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (msci-islamic-m)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33.33% | loans, bonds, convertibles, hybrid, finance_lease, related_party_debt_interest_bearing, supply_chain_finance_conventional; open (MSCI-Q1): operating_lease, lease_unspecified, islamic_financing, sukuk_issued | market_cap: avg_36m_month_end | exclude |
| B2 | interest-bearing assets | ≤ 33.33% | cash_non_earning, deposits_interest_bearing, government_securities, commercial_paper, debt_securities, money_market_funds; out: equity_securities, equity_method; open (MSCI-Q2): deposits_islamic, cash_islamic_account, sukuk_held | market_cap: avg_36m_month_end | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity, rev_alcohol, rev_tobacco, rev_tobacco_retail, rev_cannabis_recreational, rev_pork, rev_insurance_conventional, rev_weapons, rev_weapons_controversial, rev_weapons_nuclear, rev_defence_non_weapon, rev_gambling, rev_music, rev_cinema_film, rev_adult_entertainment; open (MSCI-Q8): rev_firearms_civilian; interest income counted | total_income | exclude |
| B10 | receivables and cash | ≤ 49% | receivables, cash_non_earning, deposits_interest_bearing, deposits_islamic, cash_islamic_account, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables; open (MSCI-Q5): money_market_funds, commercial_paper, government_securities | market_cap: avg_36m_month_end | exclude |

msci-islamic-m has no illiquid floor test

- B1 sources: MSCI-C4, MSCI-C1, MSCI-C2, MSCI-C3, MSCI-C8, MSCI-C9
  - "Total Debt" is a general word: every debt line of the registry is counted
  - a PASS at entry needs 30.00%, a held name 33.33%
- B2 sources: MSCI-C4, MSCI-C1, MSCI-C2, MSCI-C3, MSCI-C8, MSCI-C9
  - "cash and interest-bearing securities": all cash counted
  - loans, notes and lease receivables are neither cash nor securities: not counted here
- B3 sources: MSCI-C10, MSCI-C11, MSCI-C12, MSCI-C13, MSCI-C14, MSCI-C15, MSCI-C16, MSCI-C17, MSCI-C18, MSCI-C19, MSCI-C20, MSCI-C21, MSCI-C22, MSCI-C23, MSCI-C24
  - prohibited revenue including all interest income, over total income; excluded above 5%
  - other_income must hold the interest and other earnings that revenue leaves out
  - hotels, and financial services other than banking and insurance, have no line of their own: they go in rev_impermissible_activity
- B10 sources: MSCI-C5, MSCI-C6, MSCI-C1, MSCI-C2, MSCI-C3, MSCI-C8, MSCI-C9; threshold decided at T1 (the M-Series table prints 49.00%)
  - the exclusion of compliant instruments names the B1 and B2 ratios only, so Islamic-account cash counts here

```
READINGS:  B1: while MSCI-Q1 is OPEN, its open lines are both readings: operating_lease, lease_unspecified, islamic_financing and sukuk_issued counted and not counted, decided only where both agree (leases MSCI-Q1; compliant debt MSCI-Q2)
           B1: while MSCI-Q1 is OPEN, both readings: leases counted and not counted
           B1: while MSCI-Q2 is OPEN, both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
           B2: while MSCI-Q2 is OPEN, its open lines are both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
           B2: while MSCI-Q2 is OPEN, both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
           B3: while MSCI-Q8 is OPEN, its open lines are both readings: civilian firearms counted and not counted, decided only where both agree
           B3: while MSCI-Q8 is OPEN, both readings
```

## Instrument and conduct rules (msci-islamic-m)
- msci-islamic-m has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (msci-islamic-m)
- label: purification · attribution: revenue_share
- base: dividends x (revenue from prohibited activities + interest income) / total income: one less the dividend adjustment factor
- who owes: the shareholder, from the dividend received
- gains: not named in the text: printed, the amount OPEN, never zero (MSCI-Q6)
- sources: MSCI-C27, MSCI-C28, MSCI-C29
- a fund held: the index applies the dividend adjustment factor to all reinvested dividends, constituent by constituent, updated quarterly [MSCI-C28, MSCI-C29]
- B5 is this set's own: it is never filled from another set.

## Drift and grace (msci-islamic-m)
- buffer: two thresholds: enter at 30.00% (B1, B2) and 46.00% (B10), stay at 33.33% and 49.00%; no consecutive-review grace in the M-Series
- a fail at purchase: entry_threshold. []
- a drift sale: N/A·NOT SOURCED. []
- sources: MSCI-C2, MSCI-C3, MSCI-C30, MSCI-C31

## Undefined terms (msci-islamic-m)
```
DETERMINATION HIERARCHY   msci-islamic-m@0.1.0
  T1  MSCI Islamic Index Series Methodology, December 2025, sections 2 and 3, M-Series — the standard
  T2  N/A·NOT SOURCED — the committee of MSCI's Sharia advisors approved the methodology; no separate ruling of theirs was read
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the methodology
```
```
MSCI-Q1  B1 open lines: operating_lease, lease_unspecified, islamic_financing, sukuk_issued (also B1)
    status:   OPEN
    interim:  both readings: operating_lease, lease_unspecified, islamic_financing and sukuk_issued counted and not counted, decided only where both agree (leases MSCI-Q1; compliant debt MSCI-Q2)
    cites:    MSCI-C4, MSCI-C6
MSCI-Q2  B1 the text excludes Sharia compliant debt and instruments only for companies of the listed countries; the engine reads no country (also B2, B2)
    status:   OPEN
    interim:  both readings: a compliant line counted and not counted, decided only where both agree; the country is read by hand
    cites:    MSCI-C6, MSCI-C7
MSCI-Q3  B10 "accounts receivables": whether a lease or instalment receivable is one
    status:   OPEN
    interim:  counted
    cites:    MSCI-C5
MSCI-Q4  B7 "directly active in" beside "more than 5%": whether any line of business of the kind excludes, or only a main one
    status:   OPEN
    interim:  both readings (§C5): a line of business of that kind, and the main business (the largest segment; more than half of revenue); decided only where all agree
    cites:    MSCI-C10
MSCI-Q5  B10 open lines: money_market_funds, commercial_paper, government_securities (also B10)
    status:   OPEN
    interim:  both readings: money_market_funds, commercial_paper and government_securities counted as cash and not counted, decided only where both agree
    cites:    MSCI-C5
MSCI-Q6  B5 B5 on gains: the text names dividends only
    status:   OPEN
    interim:  dividends computed; gains `OPEN`
    cites:    MSCI-C27
MSCI-Q7  B7 the exemption of an Islamic Financial Institution from both screens
    status:   OPEN
    interim:  the exemption is not taken: every screen runs on every company, stricter than the text for such an institution
    cites:    MSCI-C25
MSCI-Q8  B3 open lines: rev_firearms_civilian (also B3)
    status:   OPEN
    interim:  both readings: civilian firearms counted and not counted, decided only where both agree
    cites:    MSCI-C19
```
<!-- set:msci-islamic-m@0.1.0 END -->
