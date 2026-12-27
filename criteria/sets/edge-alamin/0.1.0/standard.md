# === STANDARD === edge-alamin@0.1.0: EDGE Al-Amin

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/edge-alamin/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:edge-alamin@0.1.0 BEGIN -->
```
STANDARD:      EDGE AMC (Bangladesh), the Shariah charter of its EDGE Al-Amin Shariah Consumer Fund, with the fund's English summary of 2026-08-19
SOURCE:        http://www.edgeamc.com/pdfs/EDGEALAMIN/shariah-charter.pdf
PUBLISHED:     undated (the charter's file title reads 'edited 5-2-2023'); the English summary 2026-08-19; the compliance report year to 2026-06-30
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's page as served that day; sha256 in citations.json; the charter and the report hold no readable text layer)
SET:           edge-alamin@0.1.0 · edition 2023-02 · terms EDGE-Q<n> · authority publisher · framework religious
READ FROM:     the charter http://www.edgeamc.com/pdfs/EDGEALAMIN/shariah-charter.pdf, the English summary http://www.edgeamc.com/blog/shariah-mutual-fund-bangladesh-screening-methodology, the report http://www.edgeamc.com/pdfs/EDGEALAMIN/Compliance_Report_2026_06_30.pdf and the fund page http://www.edgeamc.com/edge-alamin-shariah-consumer-fund, read on 2026-12-21
```

## Exclusions by activity (edge-alamin)
- B7 test: primary_purpose. Excluded: alcohol and intoxicants, tobacco and narcotics included (production, import, marketing, packaging, transport); non-halal meat; brothels, pubs, discos, casinos, housie (EDGE-Q8), pornography, hotels where unlawful acts occur; television and radio channels, cinema, music; work harming Islam and Muslims (EDGE-Q8); conventional banks and insurers, MLM and similar gharar schemes (sole or fundamental business). [EDGE-C11, EDGE-C12, EDGE-C13]
- B7 applied by the engine (from a reading of the annual report): alcohol, recreational cannabis, pork, gambling, adult entertainment, music, cinema and film, interest-based banking, conventional insurance.
- B7 held, never failed, by the engine: tobacco, meat not shown to be halal.
- B7 named here, with no activity id, so unscreened: narcotics other than cannabis; discos; hotels where unlawful acts occur; MLM and similar gharar schemes; work harming Islam and Muslims.
- B7 open (EDGE-Q7): B7's test: 'fundamental' product or business, with 'sole' in the p2 summary for class (2); interim: primary_purpose (largest segment, and more than half of revenue, decided only where both agree); revenue below it goes to B3.
- B7 open (EDGE-Q8): B7's 'harms Islam and Muslims', the 'etc.' in its lists, the reading of the Bengali word for housing as housie, and the board's power to bar any company; interim: reported unscreened on that axis, never inferred (as SCMY-Q2); the named activities computed.
- edge-alamin has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (edge-alamin)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 25% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (EDGE-Q1): operating_lease, lease_unspecified | market_cap: avg_36m_month_end | exclude |
| B2 | interest-bearing assets | < 30% | cash_non_earning, deposits_interest_bearing, government_securities, money_market_funds, commercial_paper, debt_securities; out: deposits_islamic, cash_islamic_account, sukuk_held | market_cap: avg_36m_month_end | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_impermissible_activity, gain_noncompliant_derivatives; interest income counted | revenue_readings | exclude |
| B10 | receivables and cash | < 49% | receivables | market_cap: avg_36m_month_end | exclude |

edge-alamin has no illiquid floor test

- B1 sources: EDGE-C2, EDGE-C1, EDGE-C7
  - interest-bearing debt under 25% of the market capitalization of all the company's shares, 36-month average; Shariah-compliant financing out
  - the charter's first step is to seek companies with no interest borrowing, a holding with any permitted only temporarily, on need (EDGE-Q15, a note)
- B2 sources: EDGE-C4, EDGE-C1, EDGE-C5
  - cash plus interest-bearing securities and savings under 30% of the same 36-month average; the line list is taken from S&P's (cash in hand, cash at interest-based banks, three-month deposits, short-term investments and short-term government bonds held for sale, non-Shariah funds held for sale); Islamic investments out
  - B2b, haram components and assets at most 15% of gross total assets, is a proposed sub-block with no engine block: EDGE-Q4, unscreened
  - the same need condition as B1 (EDGE-Q15, a note)
- B3 sources: EDGE-C6, EDGE-C7
  - interest and other haram income under 5% of total (net) revenue; no majority test
  - income from Islamic deposits, sukuk and Islamic securities is a temporary caution in the charter (p16-17): the registry has no revenue line for it, so it is unscreened on that axis (EDGE-Q6)
- B10 sources: EDGE-C3, EDGE-C1
  - accounts receivable under 49% of the 36-month average market value of equity, no cash in the numerator; the pre-2023 S&P test

```
READINGS:  B1: while EDGE-Q1 is OPEN, its open lines are both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1); loans, bonds, convertibles, hybrid and finance_lease counted; islamic_financing out
           B1: while EDGE-Q1 is OPEN, both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1); loans, bonds, convertibles, hybrid and finance_lease counted; islamic_financing out
           B1: while EDGE-Q2 is OPEN, as FRIR-Q1: daily closes and month-end values over the 36 months ending at the run's price date, decided only where both agree; a company listed for fewer than 36 months averaged over the months it has, labelled interim
           B2: while EDGE-Q3 is OPEN, count all cash and deposits except those the filing shows held in Islamic accounts (caution; the adopted list); a silent filing presumed interest-bearing
           B2: while EDGE-Q4 is OPEN, unscreened: B2b is not an engine block; the reading is B2's lines plus holdings of non-compliant shares and funds plus the identifiable assets of a segment in a B7 activity, over gross total assets, with the report's wording (B3's numerator over total assets) recorded beside it, never applied
           B3: while EDGE-Q5 is OPEN, both readings: the engine's two, total revenue and total revenue plus other income, decided only where both agree; the profit-before-tax reading is not computed
           B3: while EDGE-Q6 is OPEN, unscreened: no registry revenue line holds income from Islamic deposits, sukuk or Islamic securities; revisable_if the publisher's board revises it
```

## Instrument and conduct rules (edge-alamin)
- no investor-conduct rule is stated as a value; two notes, printed and never tested: stocks driven by speculation are avoided (EDGE-Q11), and a company with interest borrowing is bought only temporarily, on need, where no company without it serves (EDGE-Q15); a holder able to sway board decisions approves no interest transaction. [EDGE-C14]
- open (EDGE-Q14): the IPO branch's up-to-33% 'on a special Shariah opinion'; interim: unscreened: the IPO branch (applies_to ipo_subscription) is not built; its reading is 25% of total assets decides, above 25% and up to 33% BORDERLINE, above 33% FAIL.
- open (EDGE-Q16): the IPO branch's B2: its 36-month denominator does not exist before listing; interim: unscreened: the IPO branch is not built; under it B2 reads OPEN (no denominator), so an IPO subscription cannot PASS under this set.
- open (EDGE-Q11): B9's stock-level speculation test; interim: a note, never a value, as OJK-Q6.
- open (EDGE-Q15): the charter's need condition on B1 and B2: three steps in order, the first to seek companies with no interest borrowing, a company with it bought only if none is found, temporarily, on need; interim: a note, never a value: printed on every B1 or B2 PASS whose numerator is above zero (EDGE-Q15: permitted only temporarily, on need, where no company without interest borrowing serves).
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (edge-alamin)
- label: purification · attribution: revenue_share
- base: the company's haram income (B3's numerator) from its income statement, owed in proportion to shares held, given away without reward, publicity or tax use; a holder who leaves before the statement is published is told the amount afterwards; per share or dividend-based is open (EDGE-Q10)
- who owes: the holder
- gains: N/A·NOT SOURCED
- sources: EDGE-C10
- a fund held: N/A·NOT SOURCED. the English summary states no rule for a fund held; the charter's answer (the fund's own published figure) is in Bengali with no readable text layer. URL tried: http://www.edgeamc.com/blog/shariah-mutual-fund-bangladesh-screening-methodology
- B5 is this set's own: it is never filled from another set.

## Drift and grace (edge-alamin)
- buffer: B1 only: a held company's debt risen for temporary reasons is tolerated up to 33%; above it the Shariah board decides
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: EDGE-C9

## Undefined terms (edge-alamin)
```
DETERMINATION HIERARCHY   edge-alamin@0.1.0
  T1  EDGE AMC, Shariah policy for buying shares from the capital market (the Shariah charter of the EDGE Al-Amin Shariah Consumer Fund, Bengali, 22 pp.; undated in the text), read through the fund's English summary of 2026-08-19 — the standard; the charter governs, the summary restates its thresholds; the charter is Bengali with a text layer that drops conjuncts, so no quote of it is cited
  T2  the Shariah compliance report, year to 2026-06-30 (a scan) — restates the thresholds and records the fund's practice on a breach; no text layer, so no quote is cited; it words B3 over total revenue and puts non-permissible income over total assets in B2b: recorded, never applied
  T3  N/A·NOT SOURCED — no tradition is named
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a dated edition of the charter, the charter's divestment procedures, or a ruling on income from Islamic-mode deposits
```
```
EDGE-Q1  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  both readings: operating_lease and lease_unspecified counted and not counted, decided only where both agree (as SPSH-Q1); loans, bonds, convertibles, hybrid and finance_lease counted; islamic_financing out
    cites:    EDGE-C2
EDGE-Q2  B1 the 36-month average: daily or month-end values (its end date is the computation date); and a company listed for fewer than 36 months
    status:   OPEN
    interim:  as FRIR-Q1: daily closes and month-end values over the 36 months ending at the run's price date, decided only where both agree; a company listed for fewer than 36 months averaged over the months it has, labelled interim
    cites:    EDGE-C1
EDGE-Q3  B2 B2's non-earning cash: the adopted list names cash in hand and cash at interest-based banks, while p13 counts only interest-based cash
    status:   OPEN
    interim:  count all cash and deposits except those the filing shows held in Islamic accounts (caution; the adopted list); a silent filing presumed interest-bearing
    cites:    EDGE-C4
EDGE-Q4  B2 B2b's 'haram components/assets'
    status:   OPEN
    interim:  unscreened: B2b is not an engine block; the reading is B2's lines plus holdings of non-compliant shares and funds plus the identifiable assets of a segment in a B7 activity, over gross total assets, with the report's wording (B3's numerator over total assets) recorded beside it, never applied
    cites:    EDGE-C5
EDGE-Q5  B3 B3's denominator: 'total (net) revenue' in the rule, net profit after VAT and before tax in its reasoning
    status:   OPEN
    interim:  both readings: the engine's two, total revenue and total revenue plus other income, decided only where both agree; the profit-before-tax reading is not computed
    cites:    EDGE-C6
EDGE-Q6  B3 B3's Islamic-mode income: the text names this country's Islamic banks, sukuk and Islamic securities, as a temporary caution
    status:   OPEN
    interim:  unscreened: no registry revenue line holds income from Islamic deposits, sukuk or Islamic securities; revisable_if the publisher's board revises it
    cites:    EDGE-C6
EDGE-Q7  B7 B7's test: 'fundamental' product or business, with 'sole' in the p2 summary for class (2)
    status:   OPEN
    interim:  primary_purpose (largest segment, and more than half of revenue, decided only where both agree); revenue below it goes to B3
    cites:    EDGE-C11, EDGE-C13
EDGE-Q8  B7 B7's 'harms Islam and Muslims', the 'etc.' in its lists, the reading of the Bengali word for housing as housie, and the board's power to bar any company
    status:   OPEN
    interim:  reported unscreened on that axis, never inferred (as SCMY-Q2); the named activities computed
    cites:    EDGE-C12
EDGE-Q9  B6 B6: 'temporary reasons in the normal course of business', and what follows above 33% without a board
    status:   OPEN
    interim:  a held company with B1 at 25% or more and at most 33% stays held, with no new buys, printed as drift; above 33% it is FAIL (a fork has no board); a new buy needs B1 under 25%
    cites:    EDGE-C9
EDGE-Q10  B5 B5's base: haram income per share x shares held (the charter), or dividends x the company's ratio (the report's practice)
    status:   OPEN
    interim:  both computed and the larger owed, both printed (as FTSEY-Q1)
    cites:    EDGE-C10
EDGE-Q11  B9 B9's stock-level speculation test
    status:   OPEN
    interim:  a note, never a value, as OJK-Q6
    cites:    EDGE-C14
EDGE-Q13  B10 B10's 'accounts receivable': trade only, or trade and other receivables
    status:   OPEN
    interim:  trade and other receivables (caution)
    cites:    EDGE-C3
EDGE-Q14  B9 the IPO branch's up-to-33% 'on a special Shariah opinion'
    status:   OPEN
    interim:  unscreened: the IPO branch (applies_to ipo_subscription) is not built; its reading is 25% of total assets decides, above 25% and up to 33% BORDERLINE, above 33% FAIL
    cites:    EDGE-C8
EDGE-Q15  B9 the charter's need condition on B1 and B2: three steps in order, the first to seek companies with no interest borrowing, a company with it bought only if none is found, temporarily, on need
    status:   OPEN
    interim:  a note, never a value: printed on every B1 or B2 PASS whose numerator is above zero (EDGE-Q15: permitted only temporarily, on need, where no company without interest borrowing serves)
    cites:    EDGE-C7
EDGE-Q16  B9 the IPO branch's B2: its 36-month denominator does not exist before listing
    status:   OPEN
    interim:  unscreened: the IPO branch is not built; under it B2 reads OPEN (no denominator), so an IPO subscription cannot PASS under this set
    cites:    EDGE-C8
```
<!-- set:edge-alamin@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (edge-alamin)

Read from the fund's English summary (2026-08-19, CHANGED since the design) and its fund page, saved 2026-12-21. **The charter (`edge-sc`, Bengali,
22 pp.) and the compliance report (`edge-cr26`, a scan) are byte-identical to the design's, but hold no text the quote gate can read** (the charter's
text layer drops conjuncts; the report has none), so no quote of either is cited. Every threshold is quoted from the English summary, which restates
each with its 36-month window and base. The charter governs where it differs: the line list of B2, B3's Islamic-mode income, B5's fund held and
B4's decline of a floor rest on the Bengali alone and are not quoted. The summary heads all five tests "36-month average"; the charter gives that
window to its items 1-3 only.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | interest-bearing debt under 25% of the 36-month average market capitalization | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (EDGE-Q1); window (EDGE-Q2) |
| B2 | interest-bearing cash and securities under 30% of the same | cash, interest-bearing deposits, government securities, funds (EDGE-Q3) |
| B2b | haram assets at most 15% of gross assets | not built: EDGE-Q4, unscreened |
| B3 | interest and other haram income under 5% of net revenue | `rev_interest`, `rev_impermissible_activity` (EDGE-Q5, Q6) |
| B5 | haram income owed in proportion to shares | `base` (EDGE-Q10) |
| B6 | debt up to 33% tolerated on a temporary rise | `buffer` (EDGE-Q9) |
| B7 | core product or service; sole or fundamental business | `sectors` (EDGE-Q7, Q8) |
| B10 | accounts receivable under 49% of the same average | `numerator_lines` (EDGE-Q13) |

- **Not built, named open (an engine or registry need).** (1) B2b, a proposed sub-block. (2) The IPO branch (debt against total assets, up to 33%).
  (3) B3's income from Islamic deposits, sukuk and Islamic securities: the registry has no revenue line for it. (4) B3's profit-before-tax
  reading of the denominator: the engine's second reading is total revenue plus other income. (5) The daily-close average of EDGE-Q2: the engine's
  window is the month-end average.
- **Drift in practice.** The 2026 report records the fund's own practice on a breach (watch two quarters, then reclassify, no new buys, a six-month
  grace to sell): a note, never a value.
- **Closest set.** `s-and-p-shariah` shares B2's threshold, window and denominator but counts Islamic investments in; its receivables test is the
  one S&P removed in 2023. A company can pass S&P and fail here on B1 alone.
