# === STANDARD === tkbb-shares@0.1.0: TKBB shares (Pay Senedi Ihraci ve Alim-Satimi Standardi, with the Guide and the purification guide)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/tkbb-shares/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:tkbb-shares@0.1.0 BEGIN -->
```
STANDARD:      TKBB (Türkiye Katılım Bankaları Birliği, the Participation Banks Association of Türkiye; its Central Advisory Committee), Pay Senedi İhracı ve Alım-Satımı Standardı (Participation Finance Standards No. 1), version of 2024-07-18, with the Committee's Guide and its purification guide of 2023-07-13
SOURCE:        https://tkbb.org.tr/upload/Pay%20Senedi%20I%CC%87hrac%C4%B1%20ve%20Al%C4%B1m-Sat%C4%B1m%C4%B1%20Standard%C4%B1.pdf
PUBLISHED:     Standard 2024-07-18; Guide undated; purification guide 2023-07-13
VERIFIED:      2026-12-21 (every value quoted from the publisher's PDFs and page as served that day; sha256 of each text in citations.json; the TKBB standards page read for currency)
SET:           tkbb-shares@0.1.0 · edition 2024-07-18+guide+purif-2023-07-13 · terms TKBB-Q<n> · authority publisher · framework religious
READ FROM:     the Turkish Standard at https://tkbb.org.tr/upload/Pay%20Senedi%20I%CC%87hrac%C4%B1%20ve%20Al%C4%B1m-Sat%C4%B1m%C4%B1%20Standard%C4%B1.pdf, TKBB's English translation at https://tkbb.org.tr/upload/1738827566_96542b45441888ede8fc.pdf, the Guide at https://tkbb.org.tr/upload/KATILIM%20FI%CC%87NANS%20I%CC%87LKELERI%CC%87NE%20UYGUN%20FAALI%CC%87YET%20GO%CC%88STEREN%20S%CC%A7I%CC%87RKETLERI%CC%87N%20BELI%CC%87RLENMESI%CC%87NDE%20ESAS%20ALINACAK%20REHBER.pdf, the purification guide at https://tkbb.org.tr/upload/Pay-Senetlerine-Ait-Mahzurlu-Kazanclar%C4%B1-Ar%C4%B1nd%C4%B1rmaya-iliskin-Uygulama-Rehberinin-13.07.2023-Tarihli-Gu%CC%88ncel-Hal.pdf and decision No. 49 at https://tkbb.org.tr/merkezi-danisma-komitesi/kararlar/Global_Endeks_Degerlendirmeleri_Hk, read on 2026-12-21
```

## Exclusions by activity (tkbb-shares)
- B7 test: any_tie. Excluded: alcohol (production, trade, retail, hospitality, airline, financing); pork (the same chain); tobacco (production, wholesale, distribution, financing; retail goes to B3); gambling (betting, lotteries, horse racing, ticketing and marketing); narcotics not for medical purposes; adult entertainment (bars, clubs, discos, casinos, nightclubs); publications contrary to morality; lodging and entertainment contrary to Islamic values (with film, series, music and cinema); conventional finance (interest-based finance, insurance, leasing, factoring, brokerage, finance companies and asset management; participation finance with its own Shariah committee excepted); activities causing major harm to the environment and living beings; biological or genetic activities altering human nature. [TKBB-C13, TKBB-C14, TKBB-C15, TKBB-C50, TKBB-C51, TKBB-C53, TKBB-C49, TKBB-C61]
- B7 applied by the engine (from a reading of the annual report): alcohol, pork, gambling, tobacco, recreational cannabis, adult entertainment, interest-based banking, conventional insurance.
- B7 any tie counts: a main business in one of them fails; a smaller one is held until the run records whether there is a tie, since a reading of the business section alone cannot show that there is none.
- B7 held, never failed, by the engine: music, cinema and film.
- B7 named here, with no activity id, so unscreened: narcotics other than cannabis; leasing, factoring, brokerage, finance companies and asset management; publishing; lodging; harm to the environment; genetic work altering human nature.
- B7 open (TKBB-Q4): the KAFIF declaration that a company practising tourism, entertainment, hotels, publishing, journalism, photography, printing, film, advertising, media or exhibitions must make (Guide 1.B), without which publishing and lodging or entertainment fail (3.1.5-3.1.6); a non-Turkish filer files no KAFIF form; interim: where a reported segment or a described line of business is in publishing (print, digital, broadcast, internet), lodging, or film, series or music production or exhibition: FAIL by the Guide's own default, printed "no participation declaration (Guide 3.1.5/3.1.6)". Where it is in the other 1.B activities, whose consequence the text does not state: BORDERLINE. Incidental revenue below that line goes to B3.
- B7 open (TKBB-Q5): "major harm to the environment and living beings", "biological or genetic activities altering human nature", and the non-exhaustive "primary examples"; interim: reported unscreened on those axes unless a sourced determination is recorded (§C5's default).
- B7 open (TKBB-Q10): "legal-entity shareholders" (Standard 1.4): which ones; interim: two readings, decided only where both agree, since Standard 1.4 names "tüzel kişi niteliğindeki ortakları" ("its shareholders that are legal entities") with no threshold: (a) every legal-entity shareholder the filing discloses (the 5% holders in the proxy statement and the 13D and 13G filings, each with its E-id); (b) a parent that consolidates the company, or a legal entity the filing names as controlling or as holding ≥ 20%. A company that fails only on (a) is BORDERLINE (TKBB-Q10), never PASS. Taking (b) alone would be a loosening.
- B7 open (TKBB-Q12): B7's articles limb (Standard 1.3; Guide 1.A; KAFIF section 1, question 2): an excluded activity listed in the articles, or wording that the company may become a partner in companies carrying on such activities; a US charter's "any lawful act or activity" clause settles neither; interim: as OJK-Q2, §C5's two readings, decided only where both agree: (a) fails where a reported segment, a described line of business, or a disclosed consolidated or equity-method holding is in an excluded activity; (b) fails only where that activity is the largest segment. The literal reading, under which a general-purpose charter clause fails every filer, is printed as information ("TKBB-Q12: the literal reading fails every general-purpose charter"), never as the verdict.
- B8: political support: any tie on a public statement by the company's authorised body, or a decision of a public institution or of a national or international court, that it supports actions violating fundamental Islamic values, human rights or human dignity (Standard 1.5; Guide 1.D). [TKBB-C16]
- B8: sales to non-compliant businesses count in B3 (Guide 3.2.3); finance for the B7 businesses is a B7 tie. [TKBB-C37]
- B8 open (TKBB-Q6): B8's support test: which actions, what counts as support, and the justification's "support read from the financial statements"; interim: FAIL only on a public statement by the company's authorised body, or a public institution's or court's decision, each recorded with an E-id; otherwise unscreened on that axis, never inferred from press reports.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (tkbb-shares)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|
| B1 | interest-bearing debt | ≤ 33% | loans, bonds, convertibles, hybrid, related_party_debt_interest_bearing, accrued_interest_payable, supply_chain_finance_conventional, derivative_liabilities; out: finance_lease, operating_lease, lease_unspecified, islamic_financing, sukuk_issued | total_assets | exclude |
| B2 | interest-bearing assets | ≤ 33% | deposits_interest_bearing, money_market_funds, government_securities, commercial_paper, debt_securities, derivative_assets, crypto_assets, equity_securities, equity_method, loans_and_notes_receivable; out: cash_non_earning, cash_islamic_account, deposits_islamic, sukuk_held; silent filing: interest_earning | total_assets | exclude |
| B3 | impermissible income | ≤ 5% | rev_interest, rev_tobacco_retail, rev_services_to_noncompliant, rev_rent_noncompliant_tenant, rev_ads_impermissible_clients, fx_forward_income, crypto_income, gain_noncompliant_derivatives, income_other_unexplained; interest income counted | total_income | exclude |

tkbb-shares has no illiquid floor test
tkbb-shares has no receivables and cash test

- B1 sources: TKBB-C1, TKBB-C4, TKBB-C27, TKBB-C28, TKBB-C29, TKBB-C30, TKBB-C31
  - interest-bearing debt ÷ total assets, period-end amounts of the latest six-month or annual statement, no averaging, consolidated where consolidated (Standard 3.1.1; Guide 6, 7)
  - out (Guide 6.2): leases and finance leases ("kiralama işlemlerinden borçlar, finansal kiralama işlemlerinden borçlar"), Islamic financing, sukuk issued, CPI-indexed security deposits; trade payables out unless a written contract makes them interest-bearing
  - borrowing only in exceptional necessity: a note, never a value
- B2 sources: TKBB-C2, TKBB-C3, TKBB-C32, TKBB-C33, TKBB-C34, TKBB-C31
  - interest-bearing and non-compliant assets ÷ total assets: FX-protected deposits included, derivative positions and all crypto-assets, shares and funds that are not participation-based, equity-method investees in non-compliant investments, finance-sector receivables (Guide 5.1)
  - out (Guide 5.2): cheques, cash, demand deposits, participation-bank accounts, sukuk held, compliant shares, card receivables; deposits the law requires are assessed outside the ratio
  - silent filing: counted, since the form deducts only what the filing shows
- B3 sources: TKBB-C5, TKBB-C6, TKBB-C7, TKBB-C35, TKBB-C36, TKBB-C37, TKBB-C38, TKBB-C39, TKBB-C40, TKBB-C41, TKBB-C42, TKBB-C43, TKBB-C44, TKBB-C45
  - impermissible income ÷ total income (Standard 3.1.2-3.3; Guide 3.2-4.3): the 5% classes (retail tobacco, services to non-compliant businesses, rent from them, advertising and brokerage from them), interest, forward-exchange income, crypto income, gains on non-compliant derivatives, and unexplained non-sales income, less the lines the filing shows to be compliant
  - equity_method_noncompliant × the investee's ratio is added; total income counts the equity-method share only if positive
  - no majority test

```
READINGS:  B2: while TKBB-Q9 is OPEN, every equity_securities holding and fund counted, and equity_method investees counted unless screened compliant under this set with E-ids (caution, T4); a fund counted unless the filing names it a Shariah or participation fund
           B3: while TKBB-Q2 is OPEN, total income = revenue + every other-income, gain, interest and dividend line + equity-method earnings if positive. Gross interest income from the notes where the face shows net; a net-only line is an open line, counted at its positive value and printed OPEN. An income line moves out of the numerator only where an E-id'd note shows it is of a compliant kind (Guide 4.2). Interest on deferred customer payments is compliant only where the price was fixed at a sale on deferred terms (Guide 4.1)
           B3: while TKBB-Q11 is OPEN, a tenant whose primary business is an excluded activity: all its rent; another non-compliant tenant: its share where the filing gives it, else 25% (the Guide's own default)
```

## Instrument and conduct rules (tkbb-shares)
- no purchase with interest-based loans or on margin (2.3). [TKBB-C19]
- no short selling (2.4). [TKBB-C20]
- no futures, options or swaps on shares (2.7). [TKBB-C21]
- no share lending (2.8) or leasing (2.10). [TKBB-C22, TKBB-C24]
- pledging (2.9), a free loan of shares to be pledged (2.11) and deferred purchase (2.2) allowed. [TKBB-C23, TKBB-C25, TKBB-C26]
- share class, an issuer test: a company with a profit-share or liquidation privilege in any share group or usufruct certificate fails, written privileges counting even if unused (Standard 1.8; Guide 2). [TKBB-C18, TKBB-C52]
- open (TKBB-Q7): a US charter's blank-check preferred (authorised, terms unstated), and the negligible privilege ("e.g. 1 TL"); interim: a designated or outstanding class with a stated dividend or liquidation preference fails the company; blank-check authorisation alone (no class designated or outstanding) is BORDERLINE (TKBB-Q7), since the Guide counts written privileges even if unused, "gelecekte uygulanma ihtimali de gözetilerek" ("allowing for their possible use in future", Guide 2.1); negligibility is not computed.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (tkbb-shares)
- label: purification · attribution: revenue_share
- base: impermissible income ÷ total shares, owed whether or not a dividend was paid and in a loss year (Standard 3.6; purification guide 1)
- who owes: each holder pro rata by time held, at each audited six-month period end: the time the share was held is divided by the length of the financial period (purification guide 2-3)
- gains: out of the base: the guide purifies the impermissible income per share, with no separate dividend purification (purification guide 4)
- sources: TKBB-C11, TKBB-C54, TKBB-C55, TKBB-C56, TKBB-C57, TKBB-C58, TKBB-C59, TKBB-C60
- a fund held: N/A·NOT SOURCED. the Standard and the purification guide state no rule for a fund held. URL tried: https://tkbb.org.tr/upload/Pay-Senetlerine-Ait-Mahzurlu-Kazanclar%C4%B1-Ar%C4%B1nd%C4%B1rmaya-iliskin-Uygulama-Rehberinin-13.07.2023-Tarihli-Gu%CC%88ncel-Hal.pdf ; URL tried: https://tkbb.org.tr/upload/Pay%20Senedi%20I%CC%87hrac%C4%B1%20ve%20Al%C4%B1m-Sat%C4%B1m%C4%B1%20Standard%C4%B1.pdf
- B5 is this set's own: it is never filled from another set.

## Drift and grace (tkbb-shares)
- buffer: a ratio above its threshold by at most 10% of the threshold (B1 and B2 to 36.3%; B3 to 5.5%) holds the status until the next review; at that review an excess of any size on any of the three ratios fails; an excess above 10% fails at the period end (Guide 8; Standard 3.5)
- a fail at purchase: N/A·NOT SOURCED. []
- a drift sale: N/A·NOT SOURCED; the purification for the time held is still owed (purification guide 8). [TKBB-C59]
- sources: TKBB-C9, TKBB-C10, TKBB-C46, TKBB-C48, TKBB-C17, TKBB-C8, TKBB-C47

## Undefined terms (tkbb-shares)
```
DETERMINATION HIERARCHY   tkbb-shares@0.1.0
  T1  TKBB's Pay Senedi İhracı ve Alım-Satımı Standardı, version of 2024-07-18 (Turkish; TKBB's English translation agrees on every value), with the Committee's Guide (undated) and its purification guide (2023-07-13) — the standard
  T2  decision No. 49 of 2022-04-21 (applying the Standard to companies abroad as written); BDDK's Katılım Esaslarına Uyum Tebliği of 2025-12-19 (the Central Advisory Committee, whose standards BDDK approves), Borsa İstanbul's KAFIF form and rule set (procedure, no values; recorded, not shipped as a set) — the Standard applies to a US filer as written; Borsa İstanbul's KAFIF form computes the same ratios
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later TKBB Standard, Guide or purification guide, or a Committee decision under BDDK's communique
```
```
TKBB-Q1  B6 "the latest six-month and annual statements" (Standard 3.4), "audited six- or twelve-month statements" (Guide 8), for a filer with quarterly reports and a reviewed half-year
    status:   OPEN
    interim:  the later of the latest 10-K and the latest second-quarter 10-Q (six months to date; reviewed, the analogue of BIST's limited review); balance-sheet lines at its date, income over its period; never a Q1 or Q3 10-Q
    cites:    TKBB-C8, TKBB-C47
TKBB-Q2  B3 the Guide's Turkish statement captions mapped to US GAAP lines; net presentations
    status:   OPEN
    interim:  total income = revenue + every other-income, gain, interest and dividend line + equity-method earnings if positive. Gross interest income from the notes where the face shows net; a net-only line is an open line, counted at its positive value and printed OPEN. An income line moves out of the numerator only where an E-id'd note shows it is of a compliant kind (Guide 4.2). Interest on deferred customer payments is compliant only where the price was fixed at a sale on deferred terms (Guide 4.1)
    cites:    TKBB-C44, TKBB-C45
TKBB-Q3  B6 whether the 10% band holds for a company not compliant before, or only keeps an existing status, and when the "next review" falls
    status:   OPEN
    interim:  the band keeps an existing compliant status only (as BIST's 6.8(f) words it for members); a first screen must pass at the threshold. The next review is the next statement under TKBB-Q1
    cites:    TKBB-C9, TKBB-C46
TKBB-Q4  B7 the KAFIF declaration that a company practising tourism, entertainment, hotels, publishing, journalism, photography, printing, film, advertising, media or exhibitions must make (Guide 1.B), without which publishing and lodging or entertainment fail (3.1.5-3.1.6); a non-Turkish filer files no KAFIF form
    status:   OPEN
    interim:  where a reported segment or a described line of business is in publishing (print, digital, broadcast, internet), lodging, or film, series or music production or exhibition: FAIL by the Guide's own default, printed "no participation declaration (Guide 3.1.5/3.1.6)". Where it is in the other 1.B activities, whose consequence the text does not state: BORDERLINE. Incidental revenue below that line goes to B3
    cites:    TKBB-C50, TKBB-C53
TKBB-Q5  B7 "major harm to the environment and living beings", "biological or genetic activities altering human nature", and the non-exhaustive "primary examples"
    status:   OPEN
    interim:  reported unscreened on those axes unless a sourced determination is recorded (§C5's default)
    cites:    TKBB-C13
TKBB-Q6  B8 B8's support test: which actions, what counts as support, and the justification's "support read from the financial statements"
    status:   OPEN
    interim:  FAIL only on a public statement by the company's authorised body, or a public institution's or court's decision, each recorded with an E-id; otherwise unscreened on that axis, never inferred from press reports
    cites:    TKBB-C16
TKBB-Q7  B9 a US charter's blank-check preferred (authorised, terms unstated), and the negligible privilege ("e.g. 1 TL")
    status:   OPEN
    interim:  a designated or outstanding class with a stated dividend or liquidation preference fails the company; blank-check authorisation alone (no class designated or outstanding) is BORDERLINE (TKBB-Q7), since the Guide counts written privileges even if unused, "gelecekte uygulanma ihtimali de gözetilerek" ("allowing for their possible use in future", Guide 2.1); negligibility is not computed
    cites:    TKBB-C18, TKBB-C52
TKBB-Q8  B5 purification's inflation rate (no index named), the "average principal held", and whether the presumed-impermissible residual income is purified
    status:   OPEN
    interim:  inflation: the reporting currency's CPI over the six-month period, from its national statistics office; average principal: the mean of the opening and closing balances of B2's interest-bearing lines; the deduction taken only where both are sourced with E-ids, else none (caution). The amount is computed with and without the residual, and the larger is owed
    cites:    TKBB-C58
TKBB-Q9  B2 B2's "non-participation shares and funds": which holdings a filing shows to be compliant
    status:   OPEN
    interim:  every equity_securities holding and fund counted, and equity_method investees counted unless screened compliant under this set with E-ids (caution, T4); a fund counted unless the filing names it a Shariah or participation fund
    cites:    TKBB-C32, TKBB-C33
TKBB-Q10  B7 "legal-entity shareholders" (Standard 1.4): which ones
    status:   OPEN
    interim:  two readings, decided only where both agree, since Standard 1.4 names "tüzel kişi niteliğindeki ortakları" ("its shareholders that are legal entities") with no threshold: (a) every legal-entity shareholder the filing discloses (the 5% holders in the proxy statement and the 13D and 13G filings, each with its E-id); (b) a parent that consolidates the company, or a legal entity the filing names as controlling or as holding ≥ 20%. A company that fails only on (a) is BORDERLINE (TKBB-Q10), never PASS. Taking (b) alone would be a loosening
    cites:    TKBB-C15
TKBB-Q11  B3 a tenant whose income is "largely" impermissible (Guide 3.2.4)
    status:   OPEN
    interim:  a tenant whose primary business is an excluded activity: all its rent; another non-compliant tenant: its share where the filing gives it, else 25% (the Guide's own default)
    cites:    TKBB-C38, TKBB-C39
TKBB-Q12  B7 B7's articles limb (Standard 1.3; Guide 1.A; KAFIF section 1, question 2): an excluded activity listed in the articles, or wording that the company may become a partner in companies carrying on such activities; a US charter's "any lawful act or activity" clause settles neither
    status:   OPEN
    interim:  as OJK-Q2, §C5's two readings, decided only where both agree: (a) fails where a reported segment, a described line of business, or a disclosed consolidated or equity-method holding is in an excluded activity; (b) fails only where that activity is the largest segment. The literal reading, under which a general-purpose charter clause fails every filer, is printed as information ("TKBB-Q12: the literal reading fails every general-purpose charter"), never as the verdict
    cites:    TKBB-C14, TKBB-C51
```
<!-- set:tkbb-shares@0.1.0 END -->

## Notes: every component the publisher's text names, and where it goes (tkbb-shares)

Read from the saved Standard (Turkish, with TKBB's English translation), the Guide, the purification guide and decision No. 49. A
component with no registry line is an open term, never a silent drop. The cautious interims of TKBB-Q4, Q10 and Q12 stand, so
BORDERLINE prints for many large US filers under this set; taking a narrow reading alone would be a loosening.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | loans other than from participation banks; bonds and other debt instruments except sukuk; interest-bearing related-party debt; accrued interest; conventional supply-chain finance; derivative liabilities | `loans`, `bonds`, `convertibles`, `hybrid`, `related_party_debt_interest_bearing`, `accrued_interest_payable`, `supply_chain_finance_conventional`, `derivative_liabilities` |
| B1 out | leases, finance leases, participation-bank credit, sukuk, CPI-indexed deposits | `finance_lease`, `operating_lease`, `lease_unspecified`, `islamic_financing`, `sukuk_issued` |
| B2 numerator | interest-bearing deposits (FX-protected included), bonds, eurobonds, derivative positions, all crypto-assets, non-participation shares and funds, equity-method investees, finance-sector receivables | `deposits_interest_bearing`, `government_securities`, `commercial_paper`, `debt_securities`, `money_market_funds`, `derivative_assets`, `crypto_assets`, `equity_securities`, `equity_method`, `loans_and_notes_receivable` (TKBB-Q9) |
| B2 out | cheques, cash, demand deposits, participation accounts, sukuk, compliant shares and funds | `cash_non_earning`, `cash_islamic_account`, `deposits_islamic`, `sukuk_held` |
| B3 numerator | interest; retail tobacco; services to non-compliant businesses; rent from them; advertising and brokerage from them; forward-exchange income; crypto income; gains on non-compliant derivatives; unexplained non-sales income | `rev_interest`, `rev_tobacco_retail`, `rev_services_to_noncompliant`, `rev_rent_noncompliant_tenant`, `rev_ads_impermissible_clients`, `fx_forward_income`, `crypto_income`, `gain_noncompliant_derivatives`, `income_other_unexplained` |
| B3 denominator | revenue plus the non-sales captions; the equity-method share only if positive | `total_income` (TKBB-Q2) |
| B7 | the Standard 1.2 list | `sectors`, any tie (TKBB-Q4, Q5, Q10, Q12) |

- **Not computed by the engine.** B7 (any tie), B8 (political support) and B9 (conduct, share class) are stated values with their
  open terms; `evaluate.py` runs the ratio tests B1-B3 (a set with B7 entries cannot meet the all-N/A fixture bar).
- **Currency.** TKBB's standards and guides pages (read 2026-12-21) link one edition of each. The standards page also lists a
  separate standard on income that does not comply with participation-finance principles and its disposal (24 pages); it was not
  read, so no value here rests on it, and whether it reaches a share screen stays open until it is read.
- **Applying it abroad.** TKBB's decision No. 49 (2022-04-21): domestic or foreign makes "bir fark yoktur" ("no difference").
- **BIST recorded inside it.** Borsa İstanbul's rule set (October 2026, §6.8) applies the Standard and the Guide to the BIST
  Participation indices through its KAFIF Committee; it adds procedure, not values (the optional B11 list is not shipped).
- **Closest set.** `psx-meezan`: both divide B1 and B2 by total assets and B3 by revenue plus other income; they differ on the
  comparator (≤ here, < there), the lease lines (out here, in there), B4 (none here), B5 and B6 (stated here) and B7. A lessee with
  large finance leases fails `psx-meezan`'s B1 and passes here.
