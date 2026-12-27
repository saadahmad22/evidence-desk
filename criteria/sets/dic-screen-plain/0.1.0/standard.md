# === STANDARD === dic-screen-plain@0.1.0: the template's plain readings of DIC's screen (not DIC's own)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/dic-screen-plain/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice. It reports what the body has published, read through the public REFERENCE files, except on three terms
the body names no value for (the window, IFRS 16 rent, the illiquid floor): those are the template's readings, in `rulings/`,
and a user chooses them; dic-screen stays the default.


<!-- set:dic-screen-plain@0.1.0 BEGIN -->
```
STANDARD:      The template's less strict readings, on three terms where Darul Iftaa Chicago (DIC) names no value, of DIC's screen: the template's reading, not DIC's
SOURCE:        https://daruliftaa.us/fatwa/1339/
PUBLISHED:     2026-04-04 (fatwa 1339, the fullest statement of the ratios)
VERIFIED:      2026-10-12 (every REFERENCE quotation re-checked against its page)
SET:           dic-screen-plain@0.1.0 · edition template-readings-0.1.0 · terms DIC-Q<n> · authority template · framework religious
READ FROM:     REFERENCE/daruliftaa_determinations_2026-10-11.md (R-det), with REFERENCE/daruliftaa_chicago_standard_2026-09-03.md and REFERENCE/daruliftaa_scholar_answers_2026-09-21.md
```

## Exclusions by activity (dic-screen-plain)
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

## Quantitative thresholds (dic-screen-plain)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 30% | loans, bonds, hybrid, finance_lease; out: operating_lease; open (DIC-Q11): lease_unspecified | market_cap: spot | exclude |
| B2 | interest-bearing assets | < 30% | deposits_interest_bearing, government_securities, commercial_paper, debt_securities, money_market_funds; out: cash_non_earning, equity_securities; open (DIC-Q1): loans_and_notes_receivable, captive_finance_loans, mixed_financing_receivables, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable; silent filing: interest_earning | market_cap: spot | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_weapons, rev_impermissible_activity; interest income counted | total_revenue | exclude |
| B4 | illiquid floor | ≥ 30% | 1 − liquid assets ÷ (market value + all liabilities); liquid: cash_non_earning, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, receivables | market_value_plus_liabilities | exclude |
| B4b | price against net liquid assets per share (the par rule) | > | net liquid assets per share; formula open (DIC-Q3) | per share | exclude |

dic-screen-plain has no receivables and cash test

- B1 sources: DIC-C1, DIC-C2; rulings: leases-lessee, ifrs16-rent, hybrids, spot-close; window decided at TEMPLATE (the template's reading: the last close)
  - hybrids (perpetual or subordinated notes, fixed or cumulative preference shares) count at full principal
  - a US GAAP finance lease counts unless its read contract passes the four tests of determination §1; a US GAAP operating lease never counts
  - the template's reading, not DIC's: rent for use booked under IFRS 16 is not debt (operating_lease, only where the filing shows the amount is rent for use); finance leases, sale and lease-back and hire purchase are debt (finance_lease); an IFRS 16 liability the filing does not split is lease_unspecified, judged both ways (DIC-Q11)
  - the 36-month average is not tested: a name may pass at the last close and fail on the average; the monthly check (scripts/run_s.py) prints the average as a warning that decides nothing
- B2 sources: DIC-C1; rulings: deposits, spot-close; window decided at TEMPLATE (the template's reading: the last close); silent_filing decided at factual default (determination §4)
  - the 36-month average is not tested: a name may pass at the last close and fail on the average; the monthly check (scripts/run_s.py) prints the average as a warning that decides nothing
- B3 sources: DIC-C3; rulings: defence
  - interest income counts: a lawful business that deposits surplus money at interest stays permissible while the impermissible part does not exceed 5% of revenue (DIC 179, paraphrased in R-det)
  - offensive-weapons revenue, weapon-dedicated parts included, is prohibited income here (determination §5)
- B4 sources: DIC-C4, DIC-C5; rulings: floor-at-market-value; threshold decided at TEMPLATE (the template's reading: the 30% of AAOIFI SS-21 3/19, read at market value)
  - the template's reading, not DIC's: market value of the assets is taken as the share price times the shares plus all liabilities (INFERRED); liquid assets are total less non-liquid assets at book; a missing price or liabilities total is no pass; no majority floor, no flag band
  - the book share of non-liquid assets is printed beside the result and does not decide

```
READINGS:  B1: while DIC-Q11 is OPEN, its open lines are both readings, decided where they agree: an IFRS 16 lease row the filing does not split may hold a finance lease, a sale and lease-back or a hire purchase, so it is judged once counted and once not
           B2: while DIC-Q1 is OPEN, its open lines are counted (T4)
           B3: while DIC-Q2 is OPEN, applied literally, as 179 and 1630 apply it
           B4b: while DIC-Q3 is OPEN, its formula is both readings, decided where they agree: liquid assets net of total liabilities, and PSX–Meezan's formula (total assets − non-liquid − long-term liabilities − current liabilities); the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
```

## Instrument and conduct rules (dic-screen-plain)
- no short selling. [DIC-C13]
- a book-entry fractional share is ownership; new fractional buys are paid from settled funds. [DIC-C14; ruling: fractional-shares]
- whole shares may be bought with one's own unsettled sale proceeds through a free broker bridge. [DIC-C15]
- interest-bearing cash off where it can be switched off; any interest received given away in full. [FROM REPO: REFERENCE/daruliftaa_determinations_2026-10-11.md The investor's own cash (DIC, VERIFIED 2026-10-01)]
- open (DIC-Q6): margin borrowing; interim: not used.
- open (DIC-Q7): share lending, lender side; interim: not lent.
- open (DIC-Q8): share class, investor side; interim: common shares only.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (dic-screen-plain)
- label: purification · attribution: revenue_share
- base: dividends received × the company's impermissible income share
- who owes: the holder who receives the dividend
- gains: exempt on a compliant business; a business that is itself impermissible: divest, and all profit, capital gains included
- sources: DIC-C9, DIC-C18, DIC-C8, DIC-C7
- a fund held: the proportionate amount of its minority impermissible investments, the percentage of non-compliant income, is given in ṣadaqa; a reasonable estimate is accepted, since exact proportions for each fund are impractical (applies if the majority of the fund's holdings are in permissible sectors) [DIC-C20, DIC-C21, DIC-C22, DIC-C23]
  - open (DIC-Q9, base): what the fund's percentage is taken of: its distributions only, or all its earnings, capital gains included (neither 29 nor 68 says); interim: distributions received only, capital gains exempt, as this set's own B5 reads a compliant holding (its gains field); the other reading printed beside it.
  - open (DIC-Q10, share): whether the 'reasonable estimate' may be the look-through: the sum over constituents of weight × that constituent's impermissible share of income under this set's B3 (the whole of it for a constituent whose business is impermissible); interim: the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists.
- B5 is this set's own: it is never filled from another set.

## Drift and grace (dic-screen-plain)
- open (DIC-Q4): how long a stock may 'continue to remain non-compliant' before the divestment; interim: hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's.
- buffer: none stated
- a fail at purchase: failed a ratio when bought: sell, and give all realised profit (capital gains and dividends) to ṣadaqa; no profit, nothing owed. [ruling: gains-after-failed-ratio]
- a drift sale: bought compliant and later drifted out: no gain obligation; only the impermissible share of dividends is purified. [DIC-C6, DIC-C7]
- editions at purchase: a purchase is judged by the readings recognised on its date; a caution adopted later binds forward only. [DIC-C17; ruling: later-caution]
- sources: DIC-C6; rulings: gains-after-failed-ratio, later-caution

## Undefined terms (dic-screen-plain)
```
DETERMINATION HIERARCHY   dic-screen-plain@0.1.0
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
DIC-Q11  B1 open lines: lease_unspecified (also B7)
    status:   OPEN
    interim:  both readings, decided where they agree: an IFRS 16 lease row the filing does not split may hold a finance lease, a sale and lease-back or a hire purchase, so it is judged once counted and once not
    cites:    DIC-C1, DIC-C2
```
DETERMINED (rulings/, each with its tier and what would revise it): leases-lessee · ifrs16-rent · hybrids · spot-close · deposits · defence · floor-at-market-value · gains-after-failed-ratio · later-caution · fractional-shares
<!-- set:dic-screen-plain@0.1.0 END -->
