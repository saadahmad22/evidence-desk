# === STANDARD === alrajhi-capital@0.1.0: Al Rajhi Capital

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/alrajhi-capital/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:alrajhi-capital@0.1.0 BEGIN -->
```
STANDARD:      Al Rajhi Capital, Shariah Board, Shariah guidelines for trading and investment in securities (the Arabic page and its English version), with product control no. 6 for B5
SOURCE:        https://alrajhi-capital.sa/shariah-group/about-us-guidelines
PUBLISHED:     undated (the page names no edition; its list is for Q3 2026); product control no. 6 dated 2022-08
VERIFIED:      2026-12-21 (every quote from the saved copy of the publisher's page or PDF as served that day; sha256 of each text in citations.json)
SET:           alrajhi-capital@0.1.0 · edition page-2026-12-21+pc6-2022-08 · terms ALRC-Q<n> · authority publisher · framework religious
READ FROM:     the Arabic page https://alrajhi-capital.sa/shariah-group/about-us-guidelines, the English page https://alrajhi-capital.sa/en/about%20us/shariah%20group/about%20us%20guidelines and product control no. 6 https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/6-The-Mechanism-for-Calculating-The-Prohibited-Income-AR.pdf, read on 2026-12-21
```

## Exclusions by activity (alrajhi-capital)
- B7 test: primary_purpose. Excluded: alcohol (wine); tobacco; pork; gambling; interest-based banks; companies of mujun (licentiousness) and obscene films (ALRC-Q7); investment funds in interest-bearing bonds (proposed act_bond_fund_conventional); companies specialised in trading debts (proposed act_debt_trading). [ALRC-C6]
- B7 open (ALRC-Q6): B7's test, "purposes and activities" (aghrad, a company's stated objects, which a US charter's "any lawful purpose" cannot settle), and the open class of "such as"; interim: both readings (§C5): a reported segment or a described line of business, and the largest segment; decided only where both agree: (a) fails where a reported segment or a described line of business is an excluded activity; (b) fails only where that activity is the largest segment; revenue below that line goes to B3; businesses beyond the listed names stay listed (ALRC-Q7).
- B7 open (ALRC-Q7): "companies of mujun (licentiousness) and obscene films": its reach; the English page renders it "illicit media"; interim: act_adult_entertainment counted; act_music and act_cinema_film are read as named and as not named, so they can hold a company and never fail it; interest-bearing bond funds, companies specialised in trading debts and any business beyond the "such as" list have no engine entry and are unscreened on that axis, never passed silently.
- alrajhi-capital has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (alrajhi-capital)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33% | loans, bonds, convertibles, hybrid, finance_lease; out: islamic_financing, sukuk_issued; open (ALRC-Q2): operating_lease, lease_unspecified | total_assets_or_market_cap | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_impermissible_activity; open (ALRC-Q5): income_other_unexplained; interest income counted | total_revenue | exclude |

alrajhi-capital has no interest-bearing assets test
alrajhi-capital has no illiquid floor test
alrajhi-capital has no receivables and cash test

- B1 sources: ALRC-C1, ALRC-C2, ALRC-C5
  - the total amount borrowed at interest, long- or short-term, at most 33% of the enterprise value (EV), unless EV is less than total assets (then total assets); interest-based borrowing is forbidden whatever its amount, a note
  - the engine has no enterprise-value denominator: the denominator is read two ways, total assets and the higher of total assets and market capitalization, decided only where both agree (ALRC-Q2)
- B3 sources: ALRC-C3, ALRC-C4
  - revenue from any prohibited element (interest-bearing investment, a prohibited dealing, ownership of something prohibited, or any other source) at most 5% of the company's total revenue; interest counted
  - suspicious or unclear earnings must be investigated; the page states no method (ALRC-Q5)

```
READINGS:  B1: while ALRC-Q2 is OPEN, its open lines are held, not applied by the engine: EV is not computed, and a reading of the clause (33% of EV alone; or any interest-bearing borrowing barred where EV is below total assets) can fail a company the two computed denominators pass, so a B1 PASS reads BORDERLINE; operating_lease and lease_unspecified (ALRC-Q4) sit here, held with it
           B1: while ALRC-Q2 is OPEN, EV is not computed (the engine has no EV denominator): the denominator is read two ways, total assets, which EV never falls below under the text's own fallback, and the higher of total assets and market capitalization, decided only where both agree; a company with net debt may FAIL here where its EV would pass it, never the reverse
           B1: while ALRC-Q4 is OPEN, as SPSH-Q1: loans, bonds, convertibles, hybrid and finance_lease counted; operating_lease and lease_unspecified computed in and out, decided only where both agree; islamic_financing and sukuk_issued out
           B3: while ALRC-Q5 is OPEN, its open lines are both readings: income_other_unexplained counted and not counted, decided only where both agree
           B3: while ALRC-Q5 is OPEN, an income line the filing does not explain (other income with no breakdown) is computed in and out of B3's numerator, decided only where both agree
```

## Instrument and conduct rules (alrajhi-capital)
- no investor-conduct rule is stated as a value; two notes, printed and never tested: trading in type two companies' shares is permitted only where needed, and companies that avoid prohibited dealings should be used where they meet the need (ALRC-Q10); no part in founding a company whose activity involves illicit transactions. [ALRC-C7, ALRC-C13]
- open (ALRC-Q10): the need rule: no test is given for "need", or for when riba-avoiding companies "fill" it; interim: a note, never a value: printed at setup and once in each run under the set: `alrajhi-capital: permitted only where needed; prefer companies that avoid riba (ALRC-Q10, not tested)`.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (alrajhi-capital)
- label: purification · attribution: revenue_share
- base: owed by whoever holds the shares when the final statements (quarterly or annual) are issued, dividend or not, investing or trading; not owed by a holder who sold before; amount = the company's prohibited earnings divided by its shares, times the shares held (no. 6, 6.1-6.2); spent on charitable works; gains are not in the base
- who owes: the holder when the final statements are issued
- gains: not in the base
- sources: ALRC-C11, ALRC-C12, ALRC-C14
- a fund held: N/A·NOT SOURCED. the page states no rule for a fund held. URL tried: https://alrajhi-capital.sa/en/about%20us/shariah%20group/about%20us%20guidelines
- B5 is this set's own: it is never filled from another set.

## Drift and grace (alrajhi-capital)
- buffer: none stated
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED. []
- sources: ALRC-C9

## Undefined terms (alrajhi-capital)
```
DETERMINATION HIERARCHY   alrajhi-capital@0.1.0
  T1  Al Rajhi Capital's Shariah Board, Shariah guidelines for trading and investment in securities (the page, Arabic and English, undated; its list is for Q3 2026) — the standard; the Arabic page governs, the English version agrees with it on B1 and B3 as read on 2026-12-21
  T2  Product control no. 6, the mechanism for calculating the prohibited element (2022-08) — the purification mechanism; it still restates an earlier B1 (30% of market value unless below book value, 90 days to sell), which the page no longer holds: the page governs
  T3  N/A·NOT SOURCED — no tradition is named
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a dated edition of the guidelines, a statement of the enterprise-value lines, or a ruling on which text governs
```
```
ALRC-Q2  B1 open lines: operating_lease, lease_unspecified (also B1)
    status:   OPEN
    interim:  held, not applied by the engine: EV is not computed, and a reading of the clause (33% of EV alone; or any interest-bearing borrowing barred where EV is below total assets) can fail a company the two computed denominators pass, so a B1 PASS reads BORDERLINE; operating_lease and lease_unspecified (ALRC-Q4) sit here, held with it
    cites:    ALRC-C1
ALRC-Q4  B1 B1's lines: "the total amount borrowed on a usurious basis, long-term or short-term"
    status:   OPEN
    interim:  as SPSH-Q1: loans, bonds, convertibles, hybrid and finance_lease counted; operating_lease and lease_unspecified computed in and out, decided only where both agree; islamic_financing and sukuk_issued out
    cites:    ALRC-C1
ALRC-Q5  B3 open lines: income_other_unexplained (also B3)
    status:   OPEN
    interim:  both readings: income_other_unexplained counted and not counted, decided only where both agree
    cites:    ALRC-C4
ALRC-Q6  B7 B7's test, "purposes and activities" (aghrad, a company's stated objects, which a US charter's "any lawful purpose" cannot settle), and the open class of "such as"
    status:   OPEN
    interim:  both readings (§C5): a reported segment or a described line of business, and the largest segment; decided only where both agree: (a) fails where a reported segment or a described line of business is an excluded activity; (b) fails only where that activity is the largest segment; revenue below that line goes to B3; businesses beyond the listed names stay listed (ALRC-Q7)
    cites:    ALRC-C6
ALRC-Q7  B7 "companies of mujun (licentiousness) and obscene films": its reach; the English page renders it "illicit media"
    status:   OPEN
    interim:  act_adult_entertainment counted; act_music and act_cinema_film are read as named and as not named, so they can hold a company and never fail it; interest-bearing bond funds, companies specialised in trading debts and any business beyond the "such as" list have no engine entry and are unscreened on that axis, never passed silently
    cites:    ALRC-C6
ALRC-Q9  B5 B5's period: a holder owes at the issue of each final statement, quarterly or annual: whether the annual statement's base is the whole year (counting the first three quarters twice for a holder who held throughout) or only the quarter not yet counted
    status:   OPEN
    interim:  both computed, the larger owed, both printed (the house rule for a B5 term, as SPSH-Q3): (A) each statement's whole-period prohibited revenue; (B) each quarter once, the annual statement bringing the year less the three quarters
    cites:    ALRC-C14
ALRC-Q10  B9 the need rule: no test is given for "need", or for when riba-avoiding companies "fill" it
    status:   OPEN
    interim:  a note, never a value: printed at setup and once in each run under the set: `alrajhi-capital: permitted only where needed; prefer companies that avoid riba (ALRC-Q10, not tested)`
    cites:    ALRC-C7
```
<!-- set:alrajhi-capital@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (alrajhi-capital)

Read from the Arabic and English guidelines pages and product control no. 6, saved 2026-12-21. **The page changed since the design was written
(2026-11-15), and the package follows the saved text, not the design:** (1) B1 now reads 33% of the enterprise value (EV), unless EV is less
than total assets (the Arabic and the English agree); the design's "33% of total market value unless less than EV" is gone, and so is the
book-value fallback of the English page. (2) The "preferably within 90 days" of B6 is gone: the page says to dispose once the capital is
recovered, and to wait until then. (3) The English page now agrees with the Arabic on B1, B3 and the type-two list, so the design's question
of which language governs no longer splits a verdict; the Arabic governs. (4) Product control no. 6 still states the older B1 (30% of market
value unless below book value, from the average of each quarter's value; 90 days to sell). It is not applied, and it is not computed beside
the page: its digits are Arabic-Indic, which the quote gate cannot read. Its purification mechanism (6.1-6.2) is carried in B5.
The page's undated link names no edition; its list is for Q3 2026 and is not built.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | borrowing at interest, long- or short-term, at most 33% of EV unless EV is less than total assets | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (ALRC-Q4); the denominator is read two ways (ALRC-Q2) |
| B3 | revenue from a prohibited element at most 5% of total revenue | `rev_interest`, `rev_impermissible_activity` (ALRC-Q5) |
| B5 | the holder at the issue of the final statements owes prohibited earnings / shares x shares held | `base` (ALRC-Q9) |
| B7 | type two, "such as" | eight entries on two readings, a described line of business and the largest segment (ALRC-Q6); music and film can hold, never fail; bond funds, debt trading and the open class are listed unscreened (ALRC-Q7) |

- **An engine need.** The engine has no enterprise-value denominator, so B1 reads the denominator two ways (total assets; the higher of total assets and
  market capitalization). A PASS is sound (debt within 33% of total assets is within 33% of any larger denominator); a FAIL can be false for a
  company with net debt, whose EV exceeds its market capitalization. The design's worked EV readings are not applied.
- **The Arabic quotes.** The gate reads an Arabic quote by its digits and Latin words alone; the Arabic itself was checked against the saved
  text by a script on 2026-12-21.
- **Closest sets.** `aaoifi-ss21` and `fcna` test debt against market value at 30%; this set's 33% rests on EV, and it has no B2 test.
