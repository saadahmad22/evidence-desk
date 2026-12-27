# === STANDARD === almaqased@0.1.0: Almaqased

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/almaqased/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:almaqased@0.1.0 BEGIN -->
```
STANDARD:      Almaqased Center for Economic Consultancy (Riyadh), المنهجية في دراسة الشركات, its 2026 update (paragraphs 1-25 of its 2026 report)
SOURCE:        https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf
PUBLISHED:     2026-10-22 (the 2026 report)
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's PDF or page as served that day; sha256 of each text in citations.json; the quote gate reads an Arabic quote by its digits and Latin words only, so the Arabic was also checked against the saved text by a separate script)
SET:           almaqased@0.1.0 · edition 2026-10 · terms ALMQ-Q<n> · authority publisher · framework religious
READ FROM:     the 2026 report https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf (pp. 2-11), the list page and the methodology page, read on 2026-12-21
```

## Exclusions by activity (almaqased)
- B7 test: primary_purpose. Excluded: conventional commercial banks (act_banking_interest); commercial insurance (act_insurance_conventional); cooperative insurance is permitted (para 17). [ALMQ-C3, ALMQ-C4, ALMQ-C5, ALMQ-C12]
- B7 open (ALMQ-Q7): B7: "main activity" (para 8, 14) is undefined, and the prohibited activities are not listed beyond conventional commercial banks and commercial insurance; interim: primary_purpose, §C5's interim: the largest reported segment, and more than half of revenue, decided only where both agree, for act_banking_interest and act_insurance_conventional; every other activity is reported unscreened on that axis (§C5's default, as SPSH-Q6).
- B7 open (ALMQ-Q9): the public-sector exemption (para 18): the para 14 classes need not apply to a company majority-owned by the state treasury; no standard exists yet; interim: not taken: the classes run on every company; one that would pass only through the exemption is BORDERLINE (as SPSH-Q4).
- almaqased has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (almaqased)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33.333% | loans, bonds, convertibles, hybrid; out: islamic_financing, sukuk_issued; open (ALMQ-Q2): finance_lease, operating_lease, lease_unspecified, derivative_liabilities, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, derivative_assets | total_assets | exclude |
| B2 | interest-bearing assets | ≤ 33.333% | deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities; out: deposits_islamic, cash_islamic_account, cash_non_earning, sukuk_held; open (ALMQ-Q1): derivative_assets | total_assets | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_late_charges, rev_impermissible_activity; open (ALMQ-Q4): gain_noncompliant_derivatives, income_other_unexplained, fx_forward_income; interest income counted | revenue_readings | exclude |

almaqased has no illiquid floor test
almaqased has no receivables and cash test

- B1 sources: ALMQ-C2, ALMQ-C1, ALMQ-C6, ALMQ-C9; threshold decided at T1 (para 14: ثلث إجمالي الموجودات, one third of total assets (the Arabic word, read as 1/3, printed 33.333% rounded down, the safe way for a ceiling))
  - borrowing in a non-Shariah way, at most one third of total assets; year-end audited balances, no averaging
  - financing worded murabaha, tawarruq or ijara is out; an undivided or unexplained amount counts as conventional, by caution (para 11); financing from a shareholder is reduced by its stake (para 19)
  - ALMQ class printed on every line: pure (no prohibited investment or financing shown), mixed (at most one third), non-compliant, prohibited in activity (para 14); the classes are a licence for the scholars who hold it (para 16)
- B2 sources: ALMQ-C2, ALMQ-C16, ALMQ-C10, ALMQ-C11; threshold decided at T1 (para 14: ثلث إجمالي الموجودات, one third of total assets (the Arabic word, read as 1/3, printed 33.333% rounded down, the safe way for a ceiling))
  - non-Shariah investments, at most one third of total assets, as B1: bonds, conventional deposits and investment in prohibited activities (para 22)
  - Islamic deposits, sukuk, non-earning current accounts, employee savings funds (para 20) and SAFE-form investments (para 21) are out
  - an undivided cash line is counted as a conventional deposit, by caution (ALMQ-Q8)
  - investment in prohibited activities (ALMQ-Q7): holdings in a company whose main activity is conventional banking or commercial insurance count; the registry has no line for them yet, so a holding in an equity whose activity the filing shows as prohibited prints OPEN
- B3 sources: ALMQ-C2, ALMQ-C1, ALMQ-C7, ALMQ-C8
  - prohibited revenue at most 5% of total revenue (إجمالي إيراداتها); interest counted; late-payment penalties, returns on prohibited investments and non-main prohibited activity counted
  - half (50%) of the returns on mixed conventional-and-Islamic deposits reported as one sum counts as prohibited (para 12); commissions that are fees for permissible work are out (para 13)
  - the 0.25% lines (undisclosed other revenue, equity-portfolio income, derivatives' profits) are open (ALMQ-Q4)

```
READINGS:  B1: while ALMQ-Q2 is OPEN, its open lines are both readings: B1 alone, and B1 plus B2's prohibited investments (the and/or sum, ALMQ-Q2), with finance_lease, operating_lease, lease_unspecified and derivative_liabilities (ALMQ-Q6, ALMQ-Q5) counted and not counted, decided only where both agree
           B1: while ALMQ-Q1 is OPEN, pure PASS; non-compliant and prohibited-activity FAIL; mixed BORDERLINE (§C5); every line prints the class, as `ALMQ class: mixed (a licence per para 16; the centre steers to pure)`
           B1: while ALMQ-Q2 is OPEN, both readings, decided only where both agree; the sum is the stricter reading, so a company with each part at most one third and the sum over one third is BORDERLINE
           B1: while ALMQ-Q6 is OPEN, finance_lease, operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
           B2: while ALMQ-Q1 is OPEN, its open lines are held, not applied by the engine: a mixed company (any prohibited financing or investment, within one third) reads BORDERLINE, not PASS, and the engine cannot tell pure from mixed, so a PASS here reads BORDERLINE (ALMQ-Q1); derivative_assets (ALMQ-Q5) are carried in B1's sum reading
           B2: while ALMQ-Q5 is OPEN, derivative_assets counted and not counted in B2, and the matching liabilities in B1, at balance-sheet fair value, decided only where both agree; a derivative the filing calls Islamic is out
           B2: while ALMQ-Q8 is OPEN, counted as conventional deposits, by para 11's caution (year-end balances)
           B3: while ALMQ-Q4 is OPEN, its open lines are both readings: gain_noncompliant_derivatives, fx_forward_income and income_other_unexplained (the 0.25% lines: undisclosed other revenue, derivatives' profits) counted and not counted, decided only where both agree
           B3: while ALMQ-Q3 is OPEN, total revenue, and total revenue plus other income (finance income included), decided only where both agree (as FTSEIR-Q1)
           B3: while ALMQ-Q4 is OPEN, B3 computed with and without them, decided only where both agree
```

## Instrument and conduct rules (almaqased)
- almaqased has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (almaqased)
- label: purification · attribution: revenue_share
- base: the whole of prohibited income (late penalties, interest and commissions earned, deposit and account interest); plus 0.25% of undisclosed other revenue, equity portfolios and derivatives' profits; plus 1% of the value of prohibited investments; plus current-account balances times half the prevailing interest rate; divided by the number of shares, on the latest published annual statements; covers the past and the current year (para 22, 23)
- who owes: the shareholder
- gains: N/A·NOT SOURCED. the report states no rule for realised gains. URL tried: https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf
- sources: ALMQ-C14, ALMQ-C15, ALMQ-C16, ALMQ-C17, ALMQ-C18, ALMQ-C19
- a fund held: N/A·NOT SOURCED. the report states no rule for a fund held. URL tried: https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (almaqased)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: ALMQ-C23

## Undefined terms (almaqased)
```
DETERMINATION HIERARCHY   almaqased@0.1.0
  T1  Almaqased Center for Economic Consultancy, المنهجية في دراسة الشركات, 2026 update, paragraphs 1-25 of its 2026 report on the statements published for 2025 — the standard; scholar-led centre, no Shariah board named; follows the fatwas of most contemporary scholars (para 7)
  T2  the centre's undated methodology page (still the 2025 update) and its list of yearly studies — the page is one edition behind and holds the same ratios; the list's latest study is for 2025
  T3  N/A·NOT SOURCED — no tradition is declared beyond the fatwas of most contemporary scholars
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a 2027 update of the methodology, or the centre's statement on whether a mixed company may be held
```
```
ALMQ-Q1  B1 whether a mixed company passes: para 16 records the classes as a licence for the scholars who hold it and states no verdict (also B2)
    status:   OPEN
    interim:  pure PASS; non-compliant and prohibited-activity FAIL; mixed BORDERLINE (§C5); every line prints the class, as `ALMQ class: mixed (a licence per para 16; the centre steers to pure)`
    cites:    ALMQ-C2, ALMQ-C1
ALMQ-Q2  B1 open lines: finance_lease, operating_lease, lease_unspecified, derivative_liabilities, deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, derivative_assets (also B1)
    status:   OPEN
    interim:  both readings: B1 alone, and B1 plus B2's prohibited investments (the and/or sum, ALMQ-Q2), with finance_lease, operating_lease, lease_unspecified and derivative_liabilities (ALMQ-Q6, ALMQ-Q5) counted and not counted, decided only where both agree
    cites:    ALMQ-C1, ALMQ-C2
ALMQ-Q3  B3 B3's denominator, إجمالي إيراداتها (total revenues)
    status:   OPEN
    interim:  total revenue, and total revenue plus other income (finance income included), decided only where both agree (as FTSEIR-Q1)
    cites:    ALMQ-C2
ALMQ-Q4  B3 open lines: gain_noncompliant_derivatives, income_other_unexplained, fx_forward_income (also B3)
    status:   OPEN
    interim:  both readings: gain_noncompliant_derivatives, fx_forward_income and income_other_unexplained (the 0.25% lines: undisclosed other revenue, derivatives' profits) counted and not counted, decided only where both agree
    cites:    ALMQ-C15
ALMQ-Q5  B2 derivatives: studied "unless stated Islamic" (para 7, 10), while para 14 names only borrowing, investment and revenue
    status:   OPEN
    interim:  derivative_assets counted and not counted in B2, and the matching liabilities in B1, at balance-sheet fair value, decided only where both agree; a derivative the filing calls Islamic is out
    cites:    ALMQ-C5
ALMQ-Q6  B1 leases: para 11 counts a financing worded as ijara as Shariah-compliant; whether a conventional filer's lease liability is ijara
    status:   OPEN
    interim:  finance_lease, operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1)
    cites:    ALMQ-C6
ALMQ-Q7  B7 B7: "main activity" (para 8, 14) is undefined, and the prohibited activities are not listed beyond conventional commercial banks and commercial insurance
    status:   OPEN
    interim:  primary_purpose, §C5's interim: the largest reported segment, and more than half of revenue, decided only where both agree, for act_banking_interest and act_insurance_conventional; every other activity is reported unscreened on that axis (§C5's default, as SPSH-Q6)
    cites:    ALMQ-C3, ALMQ-C4, ALMQ-C5
ALMQ-Q8  B2 an undivided cash line in a US filing
    status:   OPEN
    interim:  counted as conventional deposits, by para 11's caution (year-end balances)
    cites:    ALMQ-C6, ALMQ-C16
ALMQ-Q9  B7 the public-sector exemption (para 18): the para 14 classes need not apply to a company majority-owned by the state treasury; no standard exists yet
    status:   OPEN
    interim:  not taken: the classes run on every company; one that would pass only through the exemption is BORDERLINE (as SPSH-Q4)
    cites:    ALMQ-C13
ALMQ-Q10  B5 B5's bases: the prevailing interest rate (which rate, over what period), the current-account balance (year-end or average), the base of the 0.25% on equity portfolios (value or income)
    status:   OPEN
    interim:  year-end balances; the average over the fiscal year of the policy rate for the statements' currency; the year-end carrying value as the portfolio base; every amount labelled interim
    cites:    ALMQ-C16, ALMQ-C15
```
<!-- set:almaqased@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (almaqased)

Read from the Almaqased Center's 2026 report (paragraphs 1-25, pp. 2-11) saved 2026-12-21; the PDF is the design's (SAME). Its methodology page
and list page changed since the design: the page still serves the 2025 update with the same ratios, and the list's latest study is for 2025.
The quote gate keeps only a-z and 0-9, so it reads an Arabic quote by its digits and Latin words alone. Every Arabic quote here carries one,
and the Arabic itself was checked against the saved text by a script on 2026-12-21 (NFKC, marks dropped,
spaces and punctuation ignored). The pure-class definition (para 14) and the licence sentence (para 16) carry no digit and are not cited.

| Block | Component the text names | Goes to |
|---|---|---|
| Classes (para 14) | four: prohibited in activity; non-compliant; mixed; pure | printed on every line; ALMQ-Q1 |
| B1 | borrowing in a non-Shariah way, at most one third of total assets | `loans`, `bonds`, `convertibles`, `hybrid`; open leases and `derivative_liabilities` (ALMQ-Q5, Q6) |
| B2 | non-Shariah investments, at most one third | `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`; open `derivative_assets` |
| B3 | prohibited revenue at most 5% of total revenue | `rev_interest`, `rev_late_charges`, `rev_impermissible_activity`; open derivatives' gains (ALMQ-Q4) |
| B5 | fixed-rate purification | `base` (ALMQ-Q10) |
| B7 | main activity: conventional banks, commercial insurance | two entries on both readings (largest segment, and more than half of revenue) (ALMQ-Q7); an insurer recorded as cooperative is exempt (para 17); any other activity is listed unscreened; para 18 not taken (ALMQ-Q9) |

- **Not built, named open (an engine or registry need).** (1) The pure/mixed/non-compliant grading of para 14: the engine passes a block at one
  ceiling, so a mixed company reads as the ratio blocks read it and the class is printed in the notes. (2) `equity_investment_noncompliant`
  (the design's NEW B2 line) is not in the registry's closed line list, so holdings in prohibited-activity equities print `OPEN`. (3) B11, the
  centre's yearly list of Saudi companies, is not carried as a held list (it reaches no US filer). (4) The one-third ceiling is spelled
  ثلث in the text; `set_lint.py`'s NUM-QUOTE reads English number words only.
- **Applying it outside Saudi Arabia is the template's extension.** Nothing in the method limits it to Saudi companies.
