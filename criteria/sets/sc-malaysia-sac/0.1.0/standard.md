# === STANDARD === sc-malaysia-sac@0.1.0: Securities Commission Malaysia Shariah-Compliant Securities Screening

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/sc-malaysia-sac/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:sc-malaysia-sac@0.1.0 BEGIN -->
```
STANDARD:      Securities Commission Malaysia, Shariah Advisory Council: Shariah-Compliant Securities Screening Methodology, with the single 5% business activity benchmark of the SAC's 288th (2025-02-24) and 296th (2025-11-13) meetings
SOURCE:        https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
PUBLISHED:     the page carries no edition date; the resolution is dated 2025-11-13, in effect for financial years ending on or after 2025-12-31
VERIFIED:      2026-12-21 (the page's visible text as served that day, sha256 in citations.json; the resolution PDF)
SET:           sc-malaysia-sac@0.1.0 · edition page-2026-12-21+sac-2025-11-13 · terms SCMY-Q<n> · authority publisher · framework religious
READ FROM:     the page at https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology and the resolution at https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9, read in full on 2026-12-21
```

## Exclusions by activity (sc-malaysia-sac)
- B7 test: revenue_share. Excluded: conventional banking and lending; conventional insurance; gambling; liquor and liquor-related activities; pork and pork-related activities; non-halal food and beverages, food and beverages without halal certification included; tobacco, cigarettes, electronic cigarettes and their related activities and products; interest income from conventional accounts and instruments; dividends from Shariah non-compliant investments; Shariah non-compliant entertainment; share trading; stockbroking business; cinema; rental received from Shariah non-compliant activities; other activities deemed non-compliant according to Shariah principles as determined by the SAC. [SCMY-C1, SCMY-C3, SCMY-C4, SCMY-C5, SCMY-C11]
- B7 open (SCMY-Q2): the public-perception test: the page names a qualitative assessment of the company's activities from the perspective of Islamic teaching and defines neither the test nor its measure; interim: unscreened on that axis, never passed; the activity list above is the tested screen.
- B7 open (SCMY-Q6): "other activities deemed non-compliant ... as determined by the SAC": the SAC's determinations are not on the page; interim: an activity the page does not name is unscreened on that axis, never passed.
- B8 counterparty: N/A·NOT SOURCED. the page and the resolution state no counterparty rule. URL tried: https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology ; URL tried: https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (sc-malaysia-sac)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | < 33% | loans, bonds | total_assets | exclude |
| B2 | interest-bearing assets | < 33% | cash_non_earning, deposits_interest_bearing, money_market_funds; open (SCMY-Q4): government_securities, commercial_paper | total_assets | exclude |
| B3 | impermissible income | < 5% | rev_interest, rev_late_charges, rev_impermissible_activity; interest income counted | total_income | exclude |

sc-malaysia-sac has no illiquid floor test
sc-malaysia-sac has no receivables and cash test

- B1 sources: SCMY-C7, SCMY-C8, SCMY-C15
  - interest-bearing debt only: Islamic financing and sukuk are out of the numerator
  - no averaging stated
- B2 sources: SCMY-C6, SCMY-C8, SCMY-C15
  - cash and cash equivalent in conventional accounts and instruments; cash in Islamic accounts and instruments is out
  - the registry has no Islamic-account line yet: a placement the filing does not mark as Islamic is counted as conventional
- B3 sources: SCMY-C2, SCMY-C3, SCMY-C5, SCMY-C12, SCMY-C13, SCMY-C14
  - interest income from conventional accounts and instruments, with late payment and penalty charges, counts; so do dividends from non-compliant investments and rent from non-compliant activities
  - the single 5% benchmark: the 20% benchmark is removed; in effect for financial years ending on or after 2025-12-31

```
READINGS:  B1: while SCMY-Q1 is OPEN, the latest audited annual statements; the run names the statement date beside the figure
           B1: while SCMY-Q5 is OPEN, loans and bonds, counted; a financing the filing does not mark as Islamic financing or sukuk is counted as interest-bearing, never dropped
           B2: while SCMY-Q4 is OPEN, its open lines are counted: a short-term instrument the filing does not call a cash equivalent is counted, never dropped
           B2: while SCMY-Q1 is OPEN, the latest audited annual statements; the run names the statement date beside the figure
           B2: while SCMY-Q5 is OPEN, a placement the filing does not mark as Islamic is counted as conventional, never dropped
           B3: while SCMY-Q3 is OPEN, the registry's total income; a share of profit the filing reports is added by hand and the run says so
```

## Instrument and conduct rules (sc-malaysia-sac)
- B9 conduct: N/A·NOT SOURCED. the page and the resolution are screening texts and state no conduct rule for a holder. URL tried: https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology ; URL tried: https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (sc-malaysia-sac)
- B5 purification: N/A·NOT SOURCED. the page and the resolution state no purification rule. URL tried: https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology ; URL tried: https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
- B5 is this set's own: it is never filled from another set.

## Drift and grace (sc-malaysia-sac)
- B6 drift and grace: N/A·NOT SOURCED. the page and the resolution state no drift, buffer or sale-timing rule for a holder. URL tried: https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology ; URL tried: https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9

## Undefined terms (sc-malaysia-sac)
```
DETERMINATION HIERARCHY   sc-malaysia-sac@0.1.0
  T1  the Securities Commission Malaysia's methodology page — the standard
  T2  the SAC's resolution of its 288th and 296th meetings — the single 5% business activity benchmark and its effective date
  T3  N/A·NOT SOURCED — the page does not say which statements it reads or when
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  a later edition of the page, or a later resolution of the Shariah Advisory Council
```
```
SCMY-Q1  B1 the page does not say which financial statements the ratios read or when (also B2)
    status:   OPEN
    interim:  the latest audited annual statements; the run names the statement date beside the figure
    cites:    SCMY-C8
SCMY-Q2  B7 the public-perception test: the page names a qualitative assessment of the company's activities from the perspective of Islamic teaching and defines neither the test nor its measure
    status:   OPEN
    interim:  unscreened on that axis, never passed; the activity list above is the tested screen
    cites:    SCMY-C9
SCMY-Q3  B3 the group's total income includes share of profit (the page's footnote), which the registry's total income (revenue plus other income) does not carry
    status:   OPEN
    interim:  the registry's total income; a share of profit the filing reports is added by hand and the run says so
    cites:    SCMY-C10
SCMY-Q4  B2 open lines: government_securities, commercial_paper
    status:   OPEN
    interim:  counted: a short-term instrument the filing does not call a cash equivalent is counted, never dropped
    cites:    SCMY-C6
SCMY-Q5  B1 the registry has no lines yet for Islamic financing or sukuk, and the page names no debt instrument (also B2)
    status:   OPEN
    interim:  loans and bonds, counted; a financing the filing does not mark as Islamic financing or sukuk is counted as interest-bearing, never dropped
    cites:    SCMY-C7
SCMY-Q6  B7 "other activities deemed non-compliant ... as determined by the SAC": the SAC's determinations are not on the page
    status:   OPEN
    interim:  an activity the page does not name is unscreened on that axis, never passed
    cites:    SCMY-C5
```
<!-- set:sc-malaysia-sac@0.1.0 END -->


## Notes: every component the publisher's text names, and where it goes (sc-malaysia-sac)

Read from the saved methodology page and the SAC resolution of the 288th and 296th meetings. A component with no registry line is
an open term, never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | interest-bearing debt; Islamic financing and sukuk out | `loans`, `bonds` (open term SCMY-Q5: no Islamic-financing line yet) |
| B1, B2 denominator | total assets | `total_assets` (open term SCMY-Q1: which statements) |
| B2 numerator | cash and cash equivalent in conventional accounts and instruments; Islamic accounts out | `cash_non_earning`, `deposits_interest_bearing`, `money_market_funds`; `government_securities`, `commercial_paper` as open lines counted (SCMY-Q4) |
| B3 numerator | non-compliant activities; conventional interest income; late payment and penalty charges | `rev_impermissible_activity`, `rev_interest`, `rev_late_charges` |
| B3 denominator | the group's total income: revenue, other income, share of profit | `total_income` (open term SCMY-Q3: share of profit) |
| B7 sectors | the page's activity list, under the single 5% benchmark | the sector list; the public-perception test is SCMY-Q2. All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |

### Differences between the publisher's current edition and the design's table

The design's edition note reads the page and the resolution as this package does; no value differs. The page's edition is its
own text as served on 2026-12-21 (it prints no edition date), and the single 5% benchmark is in effect for financial years ending on or
after 2025-12-31. The design's two open terms, the data basis (SCMY-Q1) and the public-perception test (SCMY-Q2), stand; four more are
open here because the registry cannot yet carry what the page says (SCMY-Q3 share of profit, SCMY-Q4 cash equivalents, SCMY-Q5
Islamic accounts and financing, SCMY-Q6 the SAC's own determinations).

## Fixtures held by the open debt term (2026-12-22)

The engine reads a ratio as BORDERLINE, never PASS, when its numerator holds an open term the engine does not apply (evaluate.py, `numerator_held`). Here that term is SCMY-Q5: the page names no debt instrument and SCMY-Q5 keeps the Islamic-financing and Islamic-account split open; its interims are not ones the engine applies. The fixtures were restated to the stricter verdict; nothing moved toward PASS.

- `ex-scm1-alone`: PASS to BORDERLINE; the open term in the numerator is SCMY-Q5.
- `ex-scm7-alone`: PASS to BORDERLINE; the open term in the numerator is SCMY-Q5.
- `ex-scm1-all-dic-scmy`: PASS to SPLIT·sc-malaysia-sac; the open term in the numerator is SCMY-Q5.

SCMY-Q5 sits on both numerators (B1 debt, B2 cash), so B1 and B2 read BORDERLINE where they read PASS before, in ex-scm2 to ex-scm5 and their combined cases too; those verdicts rest on a FAIL and do not move.
