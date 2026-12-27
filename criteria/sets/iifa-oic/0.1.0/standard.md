# === STANDARD === iifa-oic@0.1.0: International Islamic Fiqh Academy (OIC)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/iifa-oic/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:iifa-oic@0.1.0 BEGIN -->
```
STANDARD:      the International Islamic Fiqh Academy (OIC, Jeddah): its Council's resolutions on shares, Nos. 63 (1992), 130 (2003) and 226 (2018), read with Nos. 77 and 87, which postponed the question, and its rulings on bonds, deposits, insurance, options, indices and hedging
SOURCE:        https://iifa-aifi.org/en/32438.html
PUBLISHED:     resolutions of sessions 1985-2025 (edition: derived)
VERIFIED:      2026-12-21 (every quote from the saved English texts of the resolutions as served that day; sha256 of each text in citations.json)
SET:           iifa-oic@0.1.0 · edition 2025-05-08 · terms IIFA-Q<n> · authority publisher · framework religious
READ FROM:     the Academy's English resolutions https://iifa-aifi.org/en/32438.html, https://iifa-aifi.org/en/32864.html, https://iifa-aifi.org/en/6228.html, read on 2026-12-21
```

## Exclusions by activity (iifa-oic)
- B7 test: primary_purpose. Excluded: interest-based banking where riba is the main purpose (63 First 1(b); 130 Second: usury-based banks); narcotics, pornography and pigs, in all or some of their transactions (130 Second); alcohol and gambling as forbidden products by caution (IIFA-Q4); conventional insurance (9 First); the list is open ("forbidden products", "prohibited things such as") per IIFA-Q4. [IIFA-C2, IIFA-C6, IIFA-C24]
- B7 applied by the engine (from a reading of the annual report): interest-based banking, conventional insurance, recreational cannabis, adult entertainment, pork, alcohol, gambling.
- B7 any tie counts: a main business in one of them fails; a smaller one is held until the run records whether there is a tie, since a reading of the business section alone cannot show that there is none.
- B7 held, never failed, by the engine: tobacco, music, cinema and film, meat not shown to be halal, conventional weapons, nuclear weapons, controversial weapons, civilian firearms, defence.
- B7 named here, with no activity id, so unscreened: narcotics other than cannabis; other forbidden products.
- B7 open (IIFA-Q4): B7's open list: forbidden products, prohibited things such as, and the like; interim: per core section 5: `act_alcohol` and `act_gambling` counted by caution; tobacco, music, cinema and weapons ids computed in and out, decided only where both agree; B7 is read by hand, so unscreened on that axis.
- iifa-oic has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (iifa-oic)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 0% | loans, bonds, convertibles, hybrid, related_party_debt_interest_bearing, supply_chain_finance_conventional; out: islamic_financing, sukuk_issued; open (IIFA-Q2): finance_lease, operating_lease, lease_unspecified, accrued_interest_payable | total_assets | exclude |
| B2 | interest-bearing assets | ≤ 0% | deposits_interest_bearing, debt_securities, government_securities, commercial_paper, loans_and_notes_receivable, captive_finance_loans; out: cash_non_earning, deposits_islamic, cash_islamic_account, sukuk_held, equity_securities, equity_method; open (IIFA-Q3): money_market_funds | total_assets | exclude |
| B3 | impermissible income | ≤ 0% | rev_interest, rev_late_charges, rev_impermissible_activity, rev_alcohol, rev_gambling, rev_pork, rev_adult_entertainment, rev_insurance_conventional, rev_cannabis_recreational, fx_forward_income, gain_noncompliant_derivatives; open (IIFA-Q4): rev_tobacco, rev_music, rev_cinema_film, rev_weapons, rev_defence_non_weapon; interest income counted | revenue_readings | exclude |
| B4 | illiquid floor | N/A·NOT SOURCED | no floor for an operating company (dependency, 226 Second 3); fails where the assets are only debts, or only cash before 10% of the capital has turned into fixed assets (226 Second 1-2); more than 50% items and benefits for securities with no trading activity (226 Third) | total_assets | BORDERLINE where the filing cannot settle (a)-(c); no threshold is stated, so the engine runs no B4 floor (IIFA-Q5) |

iifa-oic has no receivables and cash test

- B1 sources: IIFA-C1, IIFA-C4, IIFA-C5, IIFA-C8, IIFA-C9, IIFA-C10, IIFA-C7; threshold decided at T1 (63 First: the Academy states no debt, deposit or income tolerance; prohibition is the rule (the quote and the open question of 87))
  - none permitted: the base rule prohibits a company that sometimes deals in riba though its main activities are lawful (63 First); No. 87 calls the question open: revisable_if the Academy rules on companies that borrow or deposit at interest
  - lines: interest-bearing loans (10 First); bonds of any name, zero-coupon and prize bonds included (60); loan bonds, preference and jouissance shares issued (130 Third); islamic financing and sukuk issued out
  - the engine has no `denominator: none`: total assets is the base and the threshold is 0, so the ratio is 0 only where the numerator is 0; a base the run lacks reads N/A, never PASS
  - statements: IIFA-Q6
- B2 sources: IIFA-C11, IIFA-C12, IIFA-C13, IIFA-C9, IIFA-C10, IIFA-C14; threshold decided at T1 (63 First: the Academy states no debt, deposit or income tolerance; prohibition is the rule (the quote and the open question of 87))
  - none permitted: interest-paying deposits (86 Second), interest-bearing bonds and certificates held, public or private (60 First), loans receivable at interest
  - non-interest current accounts out (86 First: loans; 222: only a material advantage tied to the balance's amount or duration is prohibited, IIFA-Q8); Islamic investment deposits out (86 Second); equity stakes are not riba
  - revisable_if as B1
  - base: total assets, threshold 0 (see B1)
- B3 sources: IIFA-C8, IIFA-C15, IIFA-C16, IIFA-C22, IIFA-C6; threshold decided at T1 (63 First: the Academy states no debt, deposit or income tolerance; prohibition is the rule (the quote and the open question of 87))
  - none permitted: interest income and late-payment increments (10 First), revenue from the B7 activities, and gains on options, futures and index contracts (63 Second-Third, 224); no majority test
  - total income read two ways, decided only where both agree; threshold 0, so only a zero numerator passes
  - revisable_if as B1
- B4 sources: IIFA-C25, IIFA-C26, IIFA-C27

```
READINGS:  B1: while IIFA-Q2 is OPEN, its open lines are both readings: finance_lease, operating_lease, lease_unspecified and accrued_interest_payable counted and not counted, decided only where both agree (the Academy's leasing rulings were not read)
           B1: while IIFA-Q6 is OPEN, the latest annual and the latest interim filing, each tested, consolidated, decided only where both agree; under a zero threshold a line in either is a fail on that reading
           B1: while IIFA-Q2 is OPEN, count `loans`, `bonds`, `convertibles` and `hybrid`; `preference_shares_issued` is not a registry line (a proposed line), so issued preference shares are unscreened, never counted as zero; `islamic_financing` and `sukuk_issued` out; `finance_lease`, `operating_lease`, `lease_unspecified` and `accrued_interest_payable` computed in and out, decided only where both agree
           B2: while IIFA-Q3 is OPEN, its open lines are both readings: money_market_funds counted and not counted, decided only where both agree (no resolution names them); a silent filing's cash is presumed interest-earning (T4)
           B2: while IIFA-Q6 is OPEN, the latest annual and the latest interim filing, each tested, consolidated, decided only where both agree; under a zero threshold a line in either is a fail on that reading
           B2: while IIFA-Q3 is OPEN, presumed interest-earning (T4); B3's interest-income line usually settles it: a reported interest income above zero fails B3 either way
           B2: while IIFA-Q8 is OPEN, an account the filing calls non-interest-bearing is out unless the filing shows a benefit tied to its balance (earnings credits, fee offsets, balance-linked rates), which counts it in; an account the filing does not describe falls to IIFA-Q3
           B3: while IIFA-Q4 is OPEN, its open lines are both readings: rev_tobacco, rev_music, rev_cinema_film, rev_weapons and rev_defence_non_weapon counted and not counted, decided only where both agree
           B3: while IIFA-Q1 is OPEN, counted: the company's own financing, deposits, investments and revenue, consolidated, as B1-B3's lines. Derivative positions the filing shows are counted through `gain_noncompliant_derivatives` where split. Never its purchases as a customer (cover bought, bank fees paid). Equity stakes in other companies are not riba (out of B2)
```

## Instrument and conduct rules (iifa-oic)
- no margin purchase of a share on an interest-based loan against a pledge of the share; no short sale on a broker's promise to lend the share (63 First 7). [IIFA-C19, IIFA-C20]
- no options (63 Second); no futures by the third mode (deferred delivery and deferred price, unless it meets salam) or the fourth (63 Third); no index contracts, pure gambling (63 Third; 224); no binding mutual commitments to a currency exchange as a hedge (238). [IIFA-C15, IIFA-C17, IIFA-C18, IIFA-C16, IIFA-C22, IIFA-C23]
- common shares only: no premium shares with financial privileges; privileges on procedural or administrative matters pass (63 First 6, IIFA-Q7). [IIFA-C21]
- the investor's own interest-paying deposits prohibited (86 Second); share lending, lender side, and fractional shares: N/A·NOT SOURCED. [IIFA-C11]
- open (IIFA-Q7): B9's share class for the investor: the resolutions bar issuing premium shares with financial privileges and preference shares, not buying them; interim: common shares only; a class whose privileges are procedural or administrative only (voting, for instance) passes.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (iifa-oic)
- iifa-oic has no purification test.

## Drift and grace (iifa-oic)
- iifa-oic has no drift and grace test.

## Undefined terms (iifa-oic)
```
DETERMINATION HIERARCHY   iifa-oic@0.1.0
  T1  the International Islamic Fiqh Academy's resolutions on shares (63, 87, 130, 226) and its rulings on bonds, deposits, insurance, options, indices and hedging (9, 10, 60, 86, 222, 224, 238) — the standard
  T2  N/A·NOT SOURCED — no market regulator or index applies a resolution in the saved text
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later session's resolution on companies that borrow or deposit at interest, or on shares
```
```
IIFA-Q1  B3 the reach of 63 First: which of a company's dealings in prohibited things such as riba count
    status:   OPEN
    interim:  counted: the company's own financing, deposits, investments and revenue, consolidated, as B1-B3's lines. Derivative positions the filing shows are counted through `gain_noncompliant_derivatives` where split. Never its purchases as a customer (cover bought, bank fees paid). Equity stakes in other companies are not riba (out of B2)
    cites:    IIFA-C1
IIFA-Q2  B1 open lines: finance_lease, operating_lease, lease_unspecified, accrued_interest_payable (also B1)
    status:   OPEN
    interim:  both readings: finance_lease, operating_lease, lease_unspecified and accrued_interest_payable counted and not counted, decided only where both agree (the Academy's leasing rulings were not read)
    cites:    IIFA-C7
IIFA-Q3  B2 open lines: money_market_funds (also B2)
    status:   OPEN
    interim:  both readings: money_market_funds counted and not counted, decided only where both agree (no resolution names them); a silent filing's cash is presumed interest-earning (T4)
    cites:    IIFA-C9
IIFA-Q4  B3 open lines: rev_tobacco, rev_music, rev_cinema_film, rev_weapons, rev_defence_non_weapon (also B7)
    status:   OPEN
    interim:  both readings: rev_tobacco, rev_music, rev_cinema_film, rev_weapons and rev_defence_non_weapon counted and not counted, decided only where both agree
    cites:    IIFA-C6
IIFA-Q5  B4 B4's terms: assets only debts or only money; 10% of which capital; fixed assets; how the activity, work and the entity in charge are shown
    status:   OPEN
    interim:  (a) an operating business exists (revenue from operations in the latest period, and the cover does not mark a shell company): PASS (dependency); (b) no revenue yet, but property, plant and equipment at least 10% of paid-in capital: PASS; (c) otherwise PASS only where non-cash, non-debt assets exceed 50% of total assets, FAIL where the assets are cash and debts only; where the filing cannot settle (a)-(c): BORDERLINE. The engine reads no revenue-from-operations or shell flag, so B4 is unscreened on that axis in every verdict: never a PASS
    cites:    IIFA-C25, IIFA-C26, IIFA-C27
IIFA-Q6  B1 the data basis: which statements, as of when (also B2)
    status:   OPEN
    interim:  the latest annual and the latest interim filing, each tested, consolidated, decided only where both agree; under a zero threshold a line in either is a fail on that reading
    cites:    IIFA-C1
IIFA-Q7  B9 B9's share class for the investor: the resolutions bar issuing premium shares with financial privileges and preference shares, not buying them
    status:   OPEN
    interim:  common shares only; a class whose privileges are procedural or administrative only (voting, for instance) passes
    cites:    IIFA-C21
IIFA-Q8  B2 B2's current accounts: a filing rarely says whether its accounts carry a material advantage tied to the balance
    status:   OPEN
    interim:  an account the filing calls non-interest-bearing is out unless the filing shows a benefit tied to its balance (earnings credits, fee offsets, balance-linked rates), which counts it in; an account the filing does not describe falls to IIFA-Q3
    cites:    IIFA-C14
```
<!-- set:iifa-oic@0.1.0 END -->

## Notes: every component the Academy's text names, and where it goes (iifa-oic)

Read from the Academy's English resolutions saved 2026-12-21 (Nos. 9, 10, 60, 63, 86, 87, 130, 222, 224, 226, 238, 262 and the list of sessions;
the Arabic originals were not quoted). Resolution 63 First 1(b) is quoted in English; the English renderings say "sukuk" for "share" in places
(226 Second 3), so a reader should check the Arabic. The Academy's resolutions bind no market by themselves (262 Fifth: a supreme Shariah reference).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | no tolerance; interest-bearing loans, bonds of any name, issued preference and jouissance shares | `loans`, `bonds`, `convertibles`, `hybrid`, related-party and supply-chain debt; preference shares issued unscreened; leases and accrued interest open (IIFA-Q2) |
| B2 | interest-paying deposits, interest-bearing bonds held, loans receivable at interest | `deposits_interest_bearing`, securities, receivables at interest; non-earning cash out (IIFA-Q3, Q8) |
| B3 | interest income, late-payment increments, B7-activity revenue, gains on options, futures and indices | `rev_*` lines, `gain_noncompliant_derivatives`, `fx_forward_income`; open list (IIFA-Q4) |
| B4 | no floor for an operating company; debts-only and cash-only fail | open (IIFA-Q5): unscreened, never a PASS |
| B7 | main purpose prohibited; narcotics, pornography, pigs; commercial insurance | `sectors`; B7 is read by hand |
| B9 | no pledge-financed purchase, no short sale on a promised loan, no options, futures (3rd, 4th mode), index contracts | `rules` |

- **QUESTION (engine).** DESIGN.md names `denominator: none`, allowed only with `threshold: 0`, for this set. The engine reads no such denominator
  (an unknown denominator gives N/A), and this builder may not edit it. B1-B3 carry total assets (revenue for B3) as a real base with
  threshold 0: the ratio is 0 only where the numerator is 0, so the verdict is the design's, except that a company whose base is missing reads
  N/A where `none` would read PASS. Wanted: `none` accepted by evaluate.py and check_package.py with threshold 0.
- **Lines not in the registry.** `preference_shares_issued` is a proposed line, not in the registry: issued preference shares are unscreened on B1 (IIFA-Q2), never a PASS.
- **Unscreened and open:** B4's operating-business test (IIFA-Q5) and B7 (read by hand) are unscreened on those axes, never a PASS.
- **The base rule's standing.** Every verdict prints: the Academy's base rule (No. 63); its ruling on such companies postponed since 1995 (No. 87).
