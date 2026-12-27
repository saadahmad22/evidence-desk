# === STANDARD === hfc-palestine@0.1.0: Higher Fatwa Council of Palestine

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/hfc-palestine/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:hfc-palestine@0.1.0 BEGIN -->
```
STANDARD:      the Higher Fatwa Council of Palestine (Dar al-Ifta al-Filastiniyya): its resolutions on shares 103/1, 133/1, 143/1, 211/1 and 218/1 and on leasing to a riba bank 112/1
SOURCE:        https://www.darifta.ps/majles/show.php?id=201
PUBLISHED:     resolutions of 2013-03-28 to 2023-06-15 (edition: derived, the Council's standing rulings)
VERIFIED:      2026-12-21 (every quote from the saved copies of the Council's resolutions as served that day; sha256 of each text in citations.json)
SET:           hfc-palestine@0.1.0 · edition 2026-09-24 · terms HFCP-Q<n> · authority publisher · framework religious
READ FROM:     the Council's resolutions https://www.darifta.ps/majles/show.php?id=201, https://www.darifta.ps/majles/show.php?id=250, https://www.darifta.ps/majles/show.php?id=450, read on 2026-12-21
```

## Exclusions by activity (hfc-palestine)
- B7 test: any_tie. Excluded: interest-based banking (143/1; Islamic banks excepted, 218/1, per HFCP-Q10); every other activity the design lists (alcohol, narcotics, pork, gambling, adult content, idols, conventional insurance, deferred gold and silver, crypto, network marketing) rests on rulings not quoted here (30/1 and 51/2 have an unreadable text layer; the rest were not read): unscreened on that axis (HFCP-Q6). [HFCP-C1, HFCP-C3, HFCP-C5]
- B7 applied by the engine (from a reading of the annual report): interest-based banking.
- B7 any tie counts: a main business in one of them fails; a smaller one is held until the run records whether there is a tie, since a reading of the business section alone cannot show that there is none.
- B7 named here, with no activity id, so unscreened: every other activity the design lists (rulings not quoted here).
- B7 open (HFCP-Q6): B7's open list (30/1: 'or the like, which Islam prohibits consuming and benefiting from'); interim: per core section 5; the activity rulings are not quoted in this build, so every activity but interest-based banking is unscreened on that axis.
- B7 open (HFCP-Q10): B7's exception: what an Islamic bank is (218/1); interim: a bank whose own annual report carries a Shariah supervisory board's report on all its operations; a filing read by hand, so unscreened on that axis, never a PASS.
- B8: no leasing or selling property to a riba bank, or to a party known beforehand to use it in prohibited work (112/1); a bank or non-Muslims among a company's shareholders do not taint it (143/1), so no shareholder test; services to a conventional bank or insurer, supply to oppressive regimes and political support: N/A·NOT SOURCED here. [HFCP-C8]
- B8 open (HFCP-Q9): B8: what 'a party known beforehand to use it in prohibited work' (112/1) covers for a company; interim: counted where the filing shows it: property leased or sold to a conventional bank, or sales to a business in a B7 activity for use in that activity (a named tenant, customer or segment); a filing read by hand, so unscreened on that axis, never a PASS; B8 reach open.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (hfc-palestine)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 0% | loans, bonds, convertibles, hybrid, related_party_debt_interest_bearing, supply_chain_finance_conventional, accrued_interest_payable; open (HFCP-Q1): islamic_financing, sukuk_issued, finance_lease, operating_lease, lease_unspecified | total_assets | exclude |
| B2 | interest-bearing assets | ≤ 0% | deposits_interest_bearing, debt_securities, government_securities, commercial_paper, loans_and_notes_receivable, captive_finance_loans; out: deposits_islamic, cash_islamic_account, sukuk_held, equity_securities, equity_method; open (HFCP-Q2): cash_non_earning, money_market_funds, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables | total_assets | exclude |
| B3 | impermissible income | ≤ 0% | rev_interest, rev_late_charges, rev_impermissible_activity, rev_services_to_noncompliant, fx_forward_income, gain_noncompliant_derivatives, rev_alcohol, rev_gambling, rev_pork, rev_adult_entertainment, rev_insurance_conventional, rev_cannabis_recreational, rev_gold_silver_deferred; interest income counted | revenue_readings | exclude |
| B4 | illiquid floor | N/A·NOT SOURCED | none for an operating company: shares trade like goods in companies doing lawful business (133/1, 218/1), and Islamic banks' shares trade by dependency whatever the mix of money and assets (218/1) | total_assets | BORDERLINE where the two recorded views disagree (HFCP-Q4); no threshold is stated, so the engine runs no B4 floor |

hfc-palestine has no receivables and cash test

- B1 sources: HFCP-C1, HFCP-C2, HFCP-C3; threshold decided at T1 (103/1 and 143/1: the Council rejects the 30% and 5% tolerances and prohibits dealing in a company that deals in riba, little or much)
  - none permitted: 103/1 rejects the 30% tolerance, 143/1 prohibits a company that borrows or lends at riba whatever the amount
  - the engine has no `denominator: none`: total assets is the base and the threshold is 0, so the ratio is 0 only where the numerator is 0; a base the run lacks reads N/A, never PASS
  - statements: HFCP-Q12
- B2 sources: HFCP-C1, HFCP-C3; threshold decided at T1 (103/1 and 143/1: the Council rejects the 30% and 5% tolerances and prohibits dealing in a company that deals in riba, little or much)
  - none permitted: a company that lends or borrows at riba, whatever the amount (143/1: 'by lending or borrowing')
  - interest-bearing deposits and securities, and loans and notes receivable at interest, count; Islamic investment deposits and equities out
  - base: total assets, threshold 0 (see B1)
  - revisable_if the Council rules on companies that borrow or deposit at interest differently
- B3 sources: HFCP-C1, HFCP-C2, HFCP-C3; threshold decided at T1 (103/1 and 143/1: the Council rejects the 30% and 5% tolerances and prohibits dealing in a company that deals in riba, little or much)
  - none permitted: 103/1 rejects the 5%-of-revenue tolerance, 'little or much'; 143/1 disregards the share of the company's income from the prohibited element
  - total income read two ways, decided only where both agree; threshold 0, so only a zero numerator passes
  - no majority test
- B4 sources: HFCP-C4, HFCP-C5, HFCP-C6

```
READINGS:  B1: while HFCP-Q1 is OPEN, its open lines are both readings: islamic_financing, sukuk_issued, finance_lease, operating_lease and lease_unspecified counted and not counted, decided only where both agree (the Council's rulings on financing structures were not read in this build: a tawarruq or a murabaha from a conventional bank counts, an Islamic bank's murabaha or ijara does not, and the engine cannot tell which)
           B1: while HFCP-Q12 is OPEN, the latest annual and the latest interim filings, each tested, consolidated, decided only where both agree; under a zero threshold a line in either is a fail on that reading
           B1: while HFCP-Q1 is OPEN, count `loans`, `bonds`, `convertibles`, `hybrid` and accrued interest payable; `islamic_financing`, `sukuk_issued`, `finance_lease`, `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree
           B2: while HFCP-Q2 is OPEN, its open lines are both readings: cash_non_earning, money_market_funds, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable and mixed_financing_receivables counted and not counted, decided only where both agree (the design reads non-interest cash at a conventional bank out under necessity, 114/1, 231/1, 83/2, rulings not read in this build; a silent filing's cash is presumed interest-earning, T4)
           B2: while HFCP-Q12 is OPEN, the latest annual and the latest interim filings, each tested, consolidated, decided only where both agree; under a zero threshold a line in either is a fail on that reading
           B2: while HFCP-Q2 is OPEN, cash_non_earning, money_market_funds and the lease and instalment receivables computed in and out, decided only where both agree; a silent filing's cash presumed interest-earning (T4); B3's interest line usually settles it
           B3: while HFCP-Q3 is OPEN, counted: interest income, late charges the company keeps, income from a credit-card programme with a conventional bank, deferred currency exchange and gains on leveraged currency or gold trading, wherever the filing splits them; dividends and equity-method income from failing investees are not registry lines and are unscreened
```

## Instrument and conduct rules (hfc-palestine)
- share lending and leasing permitted (211/1); a broker's lending programme per HFCP-Q11. [HFCP-C7]
- the investor's own interest-bearing margin, currency and gold trading without possession, short selling, share class, options and futures on shares, and fractional shares: N/A·NOT SOURCED here (rulings 234/2, 237/1, 51/4, 4/3 not read in this build). [HFCP-C7]
- open (HFCP-Q11): B9: whether a broker's fully paid lending programme is the lending or lease 211/1 permits; collateral and rebates are not ruled on; interim: lend only where the programme pays a stated fee and the investor receives no interest on collateral or rebate; otherwise not lent.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (hfc-palestine)
- label: purification · attribution: revenue_share
- base: a passing company has nothing to purify (B3 is zero); a holding that fails: dispose of the haram money that resulted (103/1); base, payer and attribution per HFCP-Q5: all realised profit (dividends and gains), the narrower revenue_share amount printed beside it
- who owes: the holder who realised the profit
- gains: included in the cautious base (HFCP-Q5)
- sources: HFCP-C2
- B5 is this set's own: it is never filled from another set.

## Drift and grace (hfc-palestine)
- hfc-palestine has no drift and grace test.

## Undefined terms (hfc-palestine)
```
DETERMINATION HIERARCHY   hfc-palestine@0.1.0
  T1  the Higher Fatwa Council of Palestine, resolutions 103/1 (2013), 133/1 (2015), 143/1 (2016), 211/1 (2022), 218/1 (2023) and 112/1 (2013) — the standard
  T2  N/A·NOT SOURCED — no market regulator or index applies a resolution in the saved text
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later resolution of the Council on companies that deal in riba, or on shares
```
```
HFCP-Q1  B1 open lines: islamic_financing, sukuk_issued, finance_lease, operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: islamic_financing, sukuk_issued, finance_lease, operating_lease and lease_unspecified counted and not counted, decided only where both agree (the Council's rulings on financing structures were not read in this build: a tawarruq or a murabaha from a conventional bank counts, an Islamic bank's murabaha or ijara does not, and the engine cannot tell which)
    cites:    HFCP-C3
HFCP-Q2  B2 open lines: cash_non_earning, money_market_funds, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable, mixed_financing_receivables (also B2)
    status:   OPEN
    interim:  both readings: cash_non_earning, money_market_funds, lessor_net_investment_fixed_rent, fixed_price_instalment_receivable and mixed_financing_receivables counted and not counted, decided only where both agree (the design reads non-interest cash at a conventional bank out under necessity, 114/1, 231/1, 83/2, rulings not read in this build; a silent filing's cash is presumed interest-earning, T4)
    cites:    HFCP-C3
HFCP-Q3  B3 B3's reach beyond interest and the B7 activities
    status:   OPEN
    interim:  counted: interest income, late charges the company keeps, income from a credit-card programme with a conventional bank, deferred currency exchange and gains on leveraged currency or gold trading, wherever the filing splits them; dividends and equity-method income from failing investees are not registry lines and are unscreened
    cites:    HFCP-C3
HFCP-Q4  B4 B4 for a company with no operating activity: no revenue from operations, or a shell whose assets are cash or debts
    status:   OPEN
    interim:  unscreened on that axis: both of 218/1's recorded views are computed by hand (the trade-goods view gives PASS; the asset-predominance view gives PASS only where non-cash, non-debt assets exceed half of total assets, the text's 'more than half'), decided only where they agree, else BORDERLINE; a company with operating revenue in the latest period passes B4. The engine reads no revenue-from-operations flag, so B4 is never a PASS from the tool alone
    cites:    HFCP-C4, HFCP-C5, HFCP-C6
HFCP-Q5  B5 B5: the base of the haram money that resulted from the dealing, who owes it, and its destination
    status:   OPEN
    interim:  labelled interim: all realised profit (dividends and gains) on a holding that fails, the cautious reading, with the narrower revenue_share amount beside it; the destination is general good causes or the poor, never taxes, mosques or the holder's own use (rulings 231/1, 51/2, 4/3, not read in this build)
    cites:    HFCP-C2
HFCP-Q6  B7 B7's open list (30/1: 'or the like, which Islam prohibits consuming and benefiting from')
    status:   OPEN
    interim:  per core section 5; the activity rulings are not quoted in this build, so every activity but interest-based banking is unscreened on that axis
    cites:    HFCP-C1
HFCP-Q9  B8 B8: what 'a party known beforehand to use it in prohibited work' (112/1) covers for a company
    status:   OPEN
    interim:  counted where the filing shows it: property leased or sold to a conventional bank, or sales to a business in a B7 activity for use in that activity (a named tenant, customer or segment); a filing read by hand, so unscreened on that axis, never a PASS; B8 reach open
    cites:    HFCP-C8
HFCP-Q10  B7 B7's exception: what an Islamic bank is (218/1)
    status:   OPEN
    interim:  a bank whose own annual report carries a Shariah supervisory board's report on all its operations; a filing read by hand, so unscreened on that axis, never a PASS
    cites:    HFCP-C5
HFCP-Q11  B9 B9: whether a broker's fully paid lending programme is the lending or lease 211/1 permits; collateral and rebates are not ruled on
    status:   OPEN
    interim:  lend only where the programme pays a stated fee and the investor receives no interest on collateral or rebate; otherwise not lent
    cites:    HFCP-C7
HFCP-Q12  B1 the data basis: which statements, as of when (also B2)
    status:   OPEN
    interim:  the latest annual and the latest interim filings, each tested, consolidated, decided only where both agree; under a zero threshold a line in either is a fail on that reading
    cites:    HFCP-C3
```
<!-- set:hfc-palestine@0.1.0 END -->

## Notes: every component the Council's text names, and where it goes (hfc-palestine)

Read from the Council's resolutions saved 2026-12-21: 103/1, 133/1, 143/1, 211/1, 218/1 and 112/1, in Arabic. A verdict is the tool's reading of
the resolutions, never a ruling of the Council. The quotes are slices of the saved text layer, which drops some letters (a missing kaf or ba)
in places; each is the file's own text.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | no tolerance (103/1); a company that borrows at riba, whatever the amount (143/1) | `loans`, `bonds`, `convertibles`, `hybrid`, related-party and supply-chain debt, accrued interest; Islamic financing and leases open (HFCP-Q1) |
| B2 | a company that lends at riba, whatever the amount (143/1) | deposits, securities, receivables at interest; cash and receivable lines open (HFCP-Q2) |
| B3 | the 5% tolerance rejected, 'little or much' (103/1) | `rev_*` lines, derivatives and FX income; B7-activity revenue counted (103/1, 'little or much') |
| B4 | no floor for an operating company (133/1, 218/1) | open (HFCP-Q4): unscreened, never a PASS |
| B5 | dispose of the haram money that resulted (103/1) | `base` (HFCP-Q5) |
| B7 | interest-based banking; Islamic banks excepted (218/1) | `sectors`; the rest unscreened |
| B8 | no leasing or selling property to a riba bank (112/1) | `rules` |
| B9 | share lending and leasing permitted (211/1) | `rules` |

- **QUESTION (what was not built).** The design carries 71 saved resolutions; 30/1 (the activity list) and 51/2 (permits shares only in companies that
  neither deal in the prohibited nor take or give riba) have a legacy-font text layer that reads as noise, so no quote can rest on them, and the financing,
  activity and conduct rulings (4/3, 6/1, 55/1, 74/1, 114/1, 145/1, 188/1, 201/2, 231/1, 234/2, 237/1 and the rest) were not read in this build. The package
  states only what its six quoted resolutions state; the other lines are open both ways (BORDERLINE), or unscreened. A second pass over those keys would
  add B7's eleven activity entries and B1's tawarruq and sale-and-leaseback lines.
- **QUESTION (engine).** `denominator: none` (allowed only with threshold 0) is named in DESIGN.md for this set and is not accepted by the engine
  (an unknown denominator gives N/A). B1-B3 carry total assets (revenue for B3) as a real base with threshold 0: the ratio is 0 only where the numerator
  is 0, except that a company whose base is missing reads N/A where `none` would read PASS.
- **Unscreened and open:** B4's operating-business test (HFCP-Q4), B7 (read by hand) and B8's reach (HFCP-Q9) are unscreened on those axes, never a PASS.
