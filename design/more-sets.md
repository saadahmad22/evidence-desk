# More screening sets: the search before launch (NEW, 5c (iii))

Detail for the core's §3.3 ([../DESIGN.md §3.3](../DESIGN.md#33-values-index-methodologies-dated-and-a-secular-set)):
the thirty-four screening sets the search before launch (row 5c (iii)) read in full on 2026-11-15, launch rows 14-47, one
section each, in launch order; all thirty-four ship. The first thirteen stay in [criteria-detail.md §2-§3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33),
which also holds the launch table (all forty-seven sets at launch), the count and the candidates
([The launch count and the candidates](criteria-detail.md#the-launch-count-and-the-candidates-oq-5a-5c)). Each set here
ships by row 5c's choice (core §7.1): every published screen read in full from its current edition ships, labelled for
what it is.

**What every set here meets.** The quality rule and the word *current* are the core's (§3.3), stated there once: read in
full from its current edition; every block its text states transcribed with its clause (a quote at most 25 words); every
term the text leaves undefined an open term, numbered with the set's `term_prefix`, with an interim (§C5: a verdict that
turns on one is `BORDERLINE` unless its interim decides it); and different from every held set on something a verdict
turns on. A block the text does not state is `—`; one whose absence is not established is `N/A·NOT SOURCED`. The
vocabulary and fields these sets need are NEW, proposed, and join at core §8.3 step 4: the registry's in core §3.1, the
lines in [criteria-detail.md §1](criteria-detail.md#1-the-line-vocabulary-core-31), the activity ids in
[ethics-sets.md §1](ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a) and the edition forms in
[modules.md §4](modules.md#4-per-kind-blocks-and-kind-entries-core-22).

**Scope labels** (the rule is the core's, §3.3). Each section opens with what the set is, and that label prints at setup and in each verdict header
beside the set's name (the catalogue below; core §6.2). There are seven: a regulator's or an exchange's screen; a Shariah
board's screen (a board, a fiqh academy, a fatwa council or a Darul Ifta, each named); an index publisher's screen; a
screening vendor's screen; one fund manager's screen; one fund's screen; and a configuration of a held set (*thin*: a
held set's values on most blocks, its own on a few). A research centre's yearly screen (`almaqased`) is labelled as its
publisher describes itself. Where a publisher limits its own screen (to one exchange's listings, one index's pool, one
market, or a bank's own investments), the label says so, and a verdict under it applies the set's values to the filer
screened, prints the limit, and never claims to be the publisher's own classification (`publisher_scope`, NEW, proposed,
core §3.1).

**Each section holds:** its scope label; the publisher, and who sets the screen; its edition, as the package's `edition`
names it, and its package line (`<set-id>@0.1.0`, `framework: religious`, `authority: publisher`, or `authority:
regulator` for `secp-sgr` and `pex-alquds-islamic`, `status: active`, its term prefix); the currency evidence, by core
§3.3's first or second test or row 5d (i)(a); its column, block by block, in criteria-detail §3's form; its open terms,
each with its interim; how it differs from the held sets, with invented `EX-` companies only; and its source lines (F,
read 2026-11-15 unless the line says otherwise), each with the sha256 of the text read. Each reference key is defined
once in this file.

**The catalogue of these sets** (each `@0.1.0`, enableable at the set question, Q6):

| # | Set | Scope label | Edition | Term prefix (open terms) | Label at setup |
|---|---|---|---|---|---|
| 14 | [`tkbb-shares`](#tkbb-shares) | a Shariah board's screen, market-wide (Türkiye's participation-finance sector standard) | `2024-07-18+guide+purif-2023-07-13` | `TKBB` (12) | Türkiye's participation-finance share standard |
| 15 | [`sec-srilanka`](#sec-srilanka) | a regulator's screen, market-wide (Sri Lanka's national standard) | `2026-02` | `SECLK` (14) | a regulator's national standard (Sri Lanka); the tool's reading, never a certified whitelist |
| 16 | [`cmda-maldives`](#cmda-maldives) | a regulator's screen (Maldives); its publisher applies it to companies listed, or seeking a listing, on the Maldives exchange | `2013-07` | `CMDA` (10) | a regulator's screen (Maldives); never CMDA's classification |
| 17 | [`msx-shariah`](#msx-shariah) | an exchange's screen (Muscat); its publisher applies it to MSX-listed securities; IdealRatings on AAOIFI SS-21 | `2026-09` | `MSX` (7) | an exchange's screen (Muscat), IdealRatings on SS-21 |
| 18 | [`jo-iftaa-ase`](#jo-iftaa-ase) | a Shariah board's screen, market-wide (Jordan's national fatwa board) | `2019-01` | `JOIF` (11) | a national fatwa board's standard (Jordan) |
| 19 | [`bbi-sase`](#bbi-sase) | a Shariah board's screen for one exchange's list (Sarajevo); its publisher limits it to SASE-listed companies | `2025-12` | `BBI` (11) | a bank board's list criteria for one exchange; prints `publisher_scope` |
| 20 | [`nifty-tasis`](#nifty-tasis) | an index publisher's screen on a Shariah advisor's norms, market-wide (India) | `2026-11+tasis-faq-2022-10` | `NTASIS` (12) | an advisor's norms behind an exchange's indices (India) |
| 21 | [`solactive-world-shariah-select`](#solactive-world-shariah-select) | an index publisher's screen for one index; no Shariah board named | `2025-03` | `SOLWESS` (7) | one index's screen; no Shariah board named |
| 22 | [`iifa-oic`](#iifa-oic) | a Shariah board's screen: a fiqh academy's general rulings, for every market | `derived` | `IIFA` (8) | an international fiqh academy's rulings; no tolerance; will pass few companies |
| 23 | [`almaqased`](#almaqased) | a Shariah research centre's yearly screen; its publisher applies it to the Saudi market | `2026-10` | `ALMQ` (9) | a research centre's yearly screen (Saudi market); graded pure or mixed |
| 24 | [`alrajhi-capital`](#alrajhi-capital) | a Shariah board's screen, market-wide: a brokerage's board (Saudi) | `page-2026-11-15+pc6-2022-08` | `ALRC` (11) | a brokerage board's screen (Saudi) |
| 25 | [`kib-shares`](#kib-shares) | a Shariah board's screen: one bank's board, for its own investments (Kuwait); a thin configuration of AAOIFI SS-21 at 33% | `2024-06` | `KIB` (8) | a bank board's screen (Kuwait) |
| 26 | [`cham-bank-shares`](#cham-bank-shares) | a Shariah board's screen: one Islamic bank's board, for its own investments (Syria); a thin configuration of held sets | `undated@sha256:baa632c2` | `CHAM` (9) | a bank board's screen (Syria) |
| 27 | [`bisb-bahrain`](#bisb-bahrain) | a Shariah board's screen: one Islamic bank's board, for its own dealing (Bahrain); a thin configuration of `aaoifi-ss21` | `2009-03-01` | `BISB` (9) | a bank board's adoption of AAOIFI SS-21 §3/4 (Bahrain) |
| 28 | [`ratings-intelligence`](#ratings-intelligence) | a screening vendor's screen, market-wide (its own house screen) | `2026-09-09-page` | `RI` (7) | a screening vendor's house screen |
| 29 | [`musaffa`](#musaffa) | a screening vendor's screen, market-wide (its own reading of AAOIFI) | `2026-11-15-page` | `MSFA` (10) | a screening vendor's house screen; its reading of AAOIFI, not SS-21's text |
| 30 | [`islamicly`](#islamicly) | a screening vendor's screen for its own platform; a thin configuration of `s-and-p-shariah` | `2026-07-28-annexure` | `ISL` (9) | a screening platform's certified screen; a configuration of S&P Shariah |
| 31 | [`edge-alamin`](#edge-alamin) | one fund's screen (Bangladesh) | `2023-02` | `EDGE` (16) | one fund's screen (Bangladesh) |
| 32 | [`albilad-capital`](#albilad-capital) | one fund manager's screen: its Shariah committee's controls, in two funds' terms (Saudi) | `2025-03-10` | `ALBC` (11) | a fund manager's committee screen (Saudi) |
| 33 | [`meethaq-oman`](#meethaq-oman) | one fund's screen (Oman) | `2026-07-21` | `MTHQ` (14) | one fund's screen (Oman) |
| 34 | [`taurus-ethical`](#taurus-ethical) | one fund's screen: Shariah and Jain principles together (India) | `2025-11-28+add13-2026-03-06+add06-2026-09-30+cert-2026-07-07` | `TAUR` (10) | one fund's Shariah and Jain screen (India); its meat, poultry and leather exclusions are the fund's |
| 35 | [`egx33-shariah`](#egx33-shariah) | an exchange's screen for one index (Egypt); its publisher applies it to one index's pool of Egyptian listings | `2026-08` | `EGX` (10) | an exchange's Shariah index screen (Egypt), set by its Shariah Committee |
| 36 | [`darulifta-deoband`](#darulifta-deoband) | a Shariah board's screen: a seminary's Darul Ifta answers, for any listed company (India) | `derived` | `DEOB` (12) | a seminary's Darul Ifta answers (India); values in the tool's words |
| 37 | [`saturna-amana`](#saturna-amana) | one fund manager's screen: a US fund adviser's house screen for one fund family | `2026-11-15-page` | `AMANA` (8) | a US fund adviser's house screen for one fund family; not FCNA's ruling |
| 38 | [`hfc-palestine`](#hfc-palestine) | a Shariah board's screen: a national fatwa council's general rulings (Palestine) | `derived` | `HFCP` (13) | a national fatwa council's rulings (Palestine); no tolerance; will pass few companies |
| 39 | [`secp-sgr`](#secp-sgr) | a regulator's screen (Pakistan); its publisher's scope: a claim, under Pakistan's Companies Act, that listed shares are Shariah-compliant | `2023-09-19+sgr-2023` | `SGR` (11) | a regulator's notified levels (Pakistan); never a screener's certified list |
| 40 | [`snb-capital`](#snb-capital) | one fund manager's screen: its Shariah committee's controls (Saudi) | `2026-08-20` | `SNBC` (10) | a fund manager's committee screen (Saudi) |
| 41 | [`riyad-capital`](#riyad-capital) | one fund manager's screen: its Shariah committee's standards (Saudi) | `2026-10-07` | `RIYC` (9) | a fund manager's committee screen (Saudi) |
| 42 | [`alinma-investment`](#alinma-investment) | one fund manager's screen, thin: its committee's most prominent rulings (Saudi) | `2026-03-29` | `ALNM` (9) | a fund manager's committee screen (Saudi); published as the most prominent of its rulings |
| 43 | [`derayah-saudi-equity`](#derayah-saudi-equity) | one fund's screen (Saudi) | `2026-09-27` | `DRYS` (10) | one fund's screen (Saudi), set by the committee its Shariah adviser appointed |
| 44 | [`derayah-opportunistic`](#derayah-opportunistic) | one fund's screen (Saudi) | `2026-09-27` | `DRYO` (7) | one fund's screen (Saudi); B3's denominator unstated |
| 45 | [`pex-alquds-islamic`](#pex-alquds-islamic) | a regulator's screen for one exchange's index (Palestine); its publisher's scope: companies listed on the Palestine Exchange | `2022-03@sha256:8922cf43` | `ALQI` (9) | a regulator's controls for one exchange's Islamic index (Palestine) |
| 46 | [`bse500-shariah`](#bse500-shariah) | an index publisher's screen for one index (India); its list supplied by a Shariah consultancy | `2026-08` | `BSESH` (8) | one index's screen (India), its list supplied by a Shariah consultancy |
| 47 | [`askimam`](#askimam) | a Shariah board's screen: a Darul Iftaa's standing answer, market-wide (South Africa) | `2020-09-10` | `ASKIM` (8) | a Darul Iftaa's standing answer (South Africa); values in the tool's words |

## `tkbb-shares`

**Scope label: a Shariah board's screen, market-wide (Türkiye).** It is the participation-finance sector's own standard for
shares, set by the central Shariah board the banking regulator recognises. Borsa İstanbul applies it to its participation
indices, and participation funds apply it to shares at home and abroad. It is not one index's rule or one fund's mandate.
Label at setup and in each verdict header: "Türkiye's participation-finance share standard".

**Publisher and texts.** TKBB (*Türkiye Katılım Bankaları Birliği*, the Participation Banks Association of Türkiye) is the
Central Advisory Committee's secretariat. It publishes the three texts the screen is made of, each read in full:
- the *Pay Senedi İhracı ve Alım-Satımı Standardı* (Participation Finance Standards No. 1), in its current version dated
  2024-07-18. The Turkish text is cited; TKBB's English translation agrees on every value [TKBB-STD][tkbb-std],
  [TKBB-STD-EN][tkbb-std-en] F;
- the Committee's *Guide* for identifying companies that comply with participation finance principles (undated), which
  defines every ratio on the statement captions [TKBB-G][tkbb-guide] F. Borsa İstanbul's KAFIF form computes the same ratios
  [KAFIF][kafif] F;
- its purification guide, current version of 2023-07-13 [TKBB-PG][tkbb-purif] F.

**Who sets it.** The Standard was made by TKBB's Advisory Board. It is now listed as a standard of the Central Advisory
Committee that BDDK's *Katılım Esaslarına Uyum Tebliği* of 2025-12-19 set up, and BDDK approves that Committee's standards
[BDDK communiqué][bddk-teblig], [TKBB directive][tkbb-yonerge] F.

**Edition.** `edition: 2024-07-18+guide+purif-2023-07-13`, the three texts joined.

**Current, by the publisher's own lists.** TKBB's standards and guides pages, read 2026-11-15, link one edition of each
[TKBB standards][tkbb-stds], [TKBB guides][tkbb-guides] F. The standards page also lists a separate standard on income
that does not comply with participation-finance principles and its disposal (*Katılım Finansı İlkelerine Uygun Olmayan
Gelirler ve Bunların Tasfiyesi Standardı*, 24 pages). It was not read, so no value here rests on it: B3's income classes
and B5 are the three texts' own, and whether that standard reaches a share screen or binds only the participation
institutions' own income stays open until it is read (`revisable_if`: it is read in full).

**Catalogue.** `tkbb-shares@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, enableable at Q6;
term prefix `TKBB`, twelve open terms.

| Block | **`tkbb-shares`**: TKBB (Central Advisory Committee), *Pay Senedi İhracı ve Alım-Satımı Standardı*, current version of 2024-07-18, with the Committee's *Guide* (undated) and its purification guide (2023-07-13); `edition: 2024-07-18+guide+purif-2023-07-13` [TKBB-STD][tkbb-std], [TKBB-STD-EN][tkbb-std-en], [TKBB-G][tkbb-guide], [TKBB-PG][tkbb-purif], [KAFIF][kafif] F |
|---|---|
| B1 debt | interest-bearing debt ÷ total assets **≤ 33%**: period-end amounts of the latest six-month or annual statement, no averaging, consolidated where consolidated (Standard 3.1.1; Guide 6, 7): *"şirketin toplam varlıklarının %33'ünü ... aşmamalıdır"* ("must not exceed 33% of the company's total assets"). Lines (Guide 6.1; KAFIF table I less J): `loans` other than from participation banks, `bonds`, `convertibles`, `hybrid` where interest-bearing, interest-bearing related-party debt, `accrued_interest_payable`, `supply_chain_finance_conventional`, `derivative_liabilities` at the caption's value; trade payables out unless a contract makes them interest-bearing. **Out** (Guide 6.2): `finance_lease`, `operating_lease`, `lease_unspecified` (*"kiralama işlemlerinden borçlar, finansal kiralama işlemlerinden borçlar"*, "payables from leasing and from finance-leasing transactions"), `islamic_financing`, `sukuk_issued`, CPI-indexed security deposits. Borrowing only in exceptional necessity: a note, never a value |
| B2 interest-bearing assets | interest-bearing and non-compliant assets ÷ total assets **≤ 33%** (Standard 3.1.1; Guide 5). Counted (Guide 5.1; KAFIF F less G): `deposits_interest_bearing` (FX-protected ones included), `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`, NEW `derivative_assets`, NEW `crypto_assets`, `equity_securities` and funds that are not participation-based (`TKBB-Q9`), `equity_method` in non-compliant investees, finance-sector receivables. Out (Guide 5.2): `cash_non_earning` (cash on hand, cheques, demand deposits), `cash_islamic_account`, `deposits_islamic`, sukuk held, compliant equity holdings, card receivables, and deposits the law requires (*"bu oranın dışında ve zaruret hükümleri çerçevesinde değerlendirilir"*, "assessed outside this ratio, under the rules of necessity"). Silent-filing default: **counted**, since the form deducts only what the filing shows. Windows as B1 |
| B3 income | impermissible income ÷ total income **≤ 5%** (Standard 3.1.2-3.3; Guide 3.2-4.3; KAFIF formula (4B + 4C − 4D) ÷ 4E). Numerator: the 5% classes, `rev_tobacco_retail`, NEW `rev_services_to_noncompliant`, NEW `rev_rent_noncompliant_tenant` (the tenant's impermissible share, else 25%, all of it for a tenant largely impermissible, `TKBB-Q11`), `rev_ads_impermissible_clients`; plus every non-sales income line (other operating income, finance income, investment income, finance-sector revenue, `equity_method_noncompliant` × the investee's ratio), less those the filing shows to be compliant (FX gains, deferred-sale price differences, NEW `late_charges_up_to_inflation`, rent, service income, insurance and lawsuit recoveries, reversed provisions, dividends from compliant companies, participation-instrument income). `rev_interest`, NEW `fx_forward_income`, NEW `crypto_income` and `gain_noncompliant_derivatives` always count. Unexplained non-sales income counts: *"faiz içerme şüphesinden dolayı meşru gelirler kapsamında değerlendirilmez"* ("not counted as permissible income, being suspected of containing interest", Guide 4.1). Denominator (Guide 4.3): revenue plus those non-sales captions, the equity-method share only if positive (`TKBB-Q2`). Interest counted: yes. No majority test |
| B4 illiquid floor | — (`status: absent`, stated): the proportion of cash and receivables to other assets *"is not taken into consideration"* (Standard 4.1). No B4b par rule |
| B5 purification | **base:** impermissible income ÷ total shares, owed whether or not a dividend was paid and in a loss year (Standard 3.6.1; purification guide 1); **who owes:** each holder pro rata by time held, *"pay senedinin elde bulundurulduğu süre mali dönem süresine bölünür"* ("the time the share was held is divided by the length of the financial period"), at each audited six-month period end (purification guide 2-3); **interest:** net of the period's inflation × average principal held, floor zero, a deduction the text permits (Standard 3.6.2; purification guide 5; `TKBB-Q8`); **gains:** out; no separate dividend purification (4). `label: purification`, `attribution: revenue_share`. A fund held: `N/A·NOT SOURCED` |
| B6 drift | a ratio above its threshold by **≤ 10% of the threshold** (B1 and B2 to 36.3%; B3 to 5.5%) holds the status until the next review; at that review an excess of any size on any of the three ratios fails; an excess above 10% fails at the period end (Guide 8; Standard 3.5). An activity breach (Standard 1.2, 1.5) fails at once (Guide 8; Standard 1.6). Whether the band holds for a company not compliant before: `TKBB-Q3`. At purchase and on a drift sale: `N/A·NOT SOURCED`; the purification for the time held is still owed (purification guide 8) |
| B7 activities | `test: any_tie`, on the articles, on practice, or on any income (Standard 1.2-1.4; Guide 1, 3.1): *"ilgili şirket doğrudan katılım finansı ilkelerine aykırı kabul edilir"* ("the company is deemed directly contrary to participation finance principles"). The articles limb also fails a company whose articles say it may become a partner in companies carrying on such activities (Guide 1.A: *"bu türden faaliyetleri yürüten şirketlere ortak olunabileceğine yönelik ibareler"*; the KAFIF form, section 1, question 2), which a US charter's general-purpose clause cannot settle (`TKBB-Q12`). Entries: `act_alcohol`, `chain: [production, trade, retail, hospitality, airline, financing]`; `act_pork`, the same chain; `act_tobacco`, `chain: [production, wholesale, distribution, financing]` (retail to B3); `act_gambling` (betting, lotteries, horse racing, ticketing and marketing); `act_narcotics`, `exceptions: [medical]` (narcotics not intended for medical purposes); `act_adult_entertainment` (bars, clubs, discos, casinos, nightclubs); NEW `act_publishing_immoral` and NEW `act_lodging_entertainment_immoral`, with film, series, music and cinema (the declaration rule, `TKBB-Q4`); `act_financial_services_conventional` (interest-based finance, with insurance, leasing, factoring, brokerage, finance companies and asset management included; participation-based finance with its own Shariah committee excepted); NEW `act_environmental_major_harm` and NEW `act_genetic_alteration` (`TKBB-Q5`). `entity_scope`: NEW `consolidated+associates+legal_entity_shareholders` (`TKBB-Q10`). Exceptions (Guide 1.A-1.C): financing methods in the articles go to B1, group-only financing to B2, a finance clause not practised fails nothing. The list is "primary examples": §C5's default for an unlisted activity. Weapons and defence: not excluded |
| B8 counterparty | political support: `any_tie` on a public statement by the company's authorised body, or a decision of a public institution or of a national or international court, that it supports actions violating fundamental Islamic values, human rights or human dignity (Standard 1.5; Guide 1.D; `TKBB-Q6`). Sales to non-compliant businesses count in B3 (Guide 3.2.3); finance for the B7 businesses is a B7 tie |
| B9 conduct | no purchase with interest-based loans or on margin (2.3); no short selling (2.4); no futures, options or swaps on shares (2.7); no share lending (2.8) or leasing (2.10); pledging (2.9), a free loan of shares to be pledged (2.11) and deferred purchase (2.2) allowed. **Share class, an issuer test:** a company with a profit-share or liquidation privilege in any share group or usufruct certificate fails, written privileges counting even if unused (the Standard, part 1, clause 8; Guide 2; `TKBB-Q7`) |
| B10 receivables + cash | — (`status: absent`, stated, Standard 4.1) |
| B11 published list (optional) | BIST Participation All Shares, decided by Borsa İstanbul's KAFIF Committee under the Standard and the Guide (rule set §6.8), Borsa İstanbul's listings only [BIST-KS][bist-ks] |
| Data basis and timing | the latest six-month and annual statements (Standard 3.4), audited, consolidated where consolidated (Guide 7-8). For a US filer, the template's mapping (`TKBB-Q1`): the later of the latest 10-K and the latest second-quarter 10-Q (six months to date), never a Q1 or Q3 10-Q; income over that statement's own period; a review at each such statement |
| Applying it abroad | TKBB decision No. 49 (2022-04-21): domestic or foreign makes *"bir fark yoktur"* ("no difference"), so the Standard applies as written [TKBB-K49][tkbb-k49] |

**Open terms (`TKBB`)**, each with its interim (§C5: a verdict that turns on one is `BORDERLINE` unless its interim says
otherwise):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `TKBB-Q1` | "the latest six-month and annual statements" (Standard 3.4), "audited six- or twelve-month statements" (Guide 8), for a filer with quarterly reports and a reviewed half-year | the later of the latest 10-K and the latest second-quarter 10-Q (six months to date; reviewed, the analogue of BIST's limited review); balance-sheet lines at its date, income over its period; never a Q1 or Q3 10-Q |
| `TKBB-Q2` | the Guide's Turkish statement captions mapped to US GAAP lines; net presentations | total income = revenue + every other-income, gain, interest and dividend line + equity-method earnings if positive. Gross interest income from the notes where the face shows net; a net-only line is an open line, counted at its positive value and printed `OPEN`. An income line moves out of the numerator only where an E-id'd note shows it is of a compliant kind (Guide 4.2). Interest on deferred customer payments is compliant only where the price was fixed at a sale on deferred terms (Guide 4.1) |
| `TKBB-Q3` | whether the 10% band holds for a company not compliant before, or only keeps an existing status, and when the "next review" falls | the band keeps an existing compliant status only (as BIST's 6.8(f) words it for members); a first screen must pass at the threshold. The next review is the next statement under `TKBB-Q1` |
| `TKBB-Q4` | the KAFIF declaration that a company practising tourism, entertainment, hotels, publishing, journalism, photography, printing, film, advertising, media or exhibitions must make (Guide 1.B), without which publishing and lodging or entertainment fail (3.1.5-3.1.6); a non-Turkish filer files no KAFIF form | where a reported segment or a described line of business is in publishing (print, digital, broadcast, internet), lodging, or film, series or music production or exhibition: `FAIL` by the Guide's own default, printed "no participation declaration (Guide 3.1.5/3.1.6)". Where it is in the other 1.B activities, whose consequence the text does not state: `BORDERLINE`. Incidental revenue below that line goes to B3 |
| `TKBB-Q5` | "major harm to the environment and living beings", "biological or genetic activities altering human nature", and the non-exhaustive "primary examples" | reported unscreened on those axes unless a sourced determination is recorded (§C5's default) |
| `TKBB-Q6` | B8's support test: which actions, what counts as support, and the justification's "support read from the financial statements" | `FAIL` only on a public statement by the company's authorised body, or a public institution's or court's decision, each recorded with an E-id; otherwise unscreened on that axis, never inferred from press reports |
| `TKBB-Q7` | a US charter's blank-check preferred (authorised, terms unstated), and the negligible privilege ("e.g. 1 TL") | a designated or outstanding class with a stated dividend or liquidation preference fails the company; blank-check authorisation alone (no class designated or outstanding) is `BORDERLINE (TKBB-Q7)`, since the Guide counts written privileges even if unused, *"gelecekte uygulanma ihtimali de gözetilerek"* ("allowing for their possible use in future", Guide 2.1); negligibility is not computed |
| `TKBB-Q8` | purification's inflation rate (no index named), the "average principal held", and whether the presumed-impermissible residual income is purified | inflation: the reporting currency's CPI over the six-month period, from its national statistics office; average principal: the mean of the opening and closing balances of B2's interest-bearing lines; the deduction taken only where both are sourced with E-ids, else none (caution). The amount is computed with and without the residual, and the larger is owed |
| `TKBB-Q9` | B2's "non-participation shares and funds": which holdings a filing shows to be compliant | every `equity_securities` holding and fund counted, and `equity_method` investees counted unless screened compliant under this set with E-ids (caution, T4); a fund counted unless the filing names it a Shariah or participation fund |
| `TKBB-Q10` | "legal-entity shareholders" (Standard 1.4): which ones | two readings, decided only where both agree, since Standard 1.4 names *"tüzel kişi niteliğindeki ortakları"* ("its shareholders that are legal entities") with no threshold: (a) every legal-entity shareholder the filing discloses (the 5% holders in the proxy statement and the 13D and 13G filings, each with its E-id); (b) a parent that consolidates the company, or a legal entity the filing names as controlling or as holding ≥ 20%. A company that fails only on (a) is `BORDERLINE (TKBB-Q10)`, never `PASS`. Taking (b) alone would be a loosening |
| `TKBB-Q11` | a tenant whose income is "largely" impermissible (Guide 3.2.4) | a tenant whose primary business is an excluded activity: all its rent; another non-compliant tenant: its share where the filing gives it, else 25% (the Guide's own default) |
| `TKBB-Q12` | B7's articles limb (Standard 1.3; Guide 1.A; KAFIF section 1, question 2): an excluded activity listed in the articles, or wording that the company may become a partner in companies carrying on such activities. A US charter's "any lawful act or activity" clause settles neither | as `OJK-Q2`, §C5's two readings, decided only where both agree: (a) fails where a reported segment, a described line of business, or a disclosed consolidated or equity-method holding is in an excluded activity; (b) fails only where that activity is the largest segment. The literal reading, under which a general-purpose charter clause fails every filer, is printed as information ("TKBB-Q12: the literal reading fails every general-purpose charter"), never as the verdict |

**What it is, and how it differs.**
- **BIST is recorded inside it, not shipped as a set.** Borsa İstanbul's *BIST Piyasa Değeri Ağırlıklı Pay Endeksleri Kural
  Seti* (October 2026, in force 2026-10-28, §6.8) applies the Standard and the Guide to the BIST Participation indices
  through its KAFIF Committee. It adds procedure, not values, so the cover records it, with its list as the optional B11
  [BIST rule set][bist-ks], [BIST rule set changes][bist-ks-page] F.
- **Applying it to a US filer is the publisher's own route.** TKBB's decision No. 49 (2022-04-21) applies the Standard to
  companies abroad as written [TKBB decision 49][tkbb-k49] F.
- **Its own screen.** Its nearest held set is `psx-meezan`. Both divide B1 and B2 by total assets and B3 by revenue plus
  other income, and both count non-compliant shares in B2. They differ on:
  - the comparator (≤ here, < there);
  - the lease lines (out here, in there);
  - B4 (none here, a floor with the par rule there);
  - B5 and B6 (stated here, unsourced there);
  - B7's test and scope.

  So one company can pass one and fail the other. A lessee with large finance leases fails `psx-meezan`'s B1 and passes
  here. A grocer that sells beer passes there and fails here. Of its B2 lines, only crypto-assets are new to the held sets.
- **The cautious interims of `TKBB-Q4`, `TKBB-Q10` and `TKBB-Q12` stand,** so `BORDERLINE` prints for many large US filers
  under this set. Taking a narrow reading alone would be a loosening.

**Sources** (F, read 2026-11-15):

[tkbb-std]: https://tkbb.org.tr/upload/Pay%20Senedi%20I%CC%87hrac%C4%B1%20ve%20Al%C4%B1m-Sat%C4%B1m%C4%B1%20Standard%C4%B1.pdf
[tkbb-std-en]: https://tkbb.org.tr/upload/1738827566_96542b45441888ede8fc.pdf
[tkbb-guide]: https://tkbb.org.tr/upload/KATILIM%20FI%CC%87NANS%20I%CC%87LKELERI%CC%87NE%20UYGUN%20FAALI%CC%87YET%20GO%CC%88STEREN%20S%CC%A7I%CC%87RKETLERI%CC%87N%20BELI%CC%87RLENMESI%CC%87NDE%20ESAS%20ALINACAK%20REHBER.pdf
[tkbb-purif]: https://tkbb.org.tr/upload/Pay-Senetlerine-Ait-Mahzurlu-Kazanclar%C4%B1-Ar%C4%B1nd%C4%B1rmaya-iliskin-Uygulama-Rehberinin-13.07.2023-Tarihli-Gu%CC%88ncel-Hal.pdf
[tkbb-stds]: https://tkbb.org.tr/merkezi-danisma-komitesi/standartlar
[tkbb-guides]: https://tkbb.org.tr/merkezi-danisma-komitesi/rehberler
[tkbb-k49]: https://tkbb.org.tr/merkezi-danisma-komitesi/kararlar/Global_Endeks_Degerlendirmeleri_Hk
[tkbb-yonerge]: https://tkbb.org.tr/upload/2355911300-yonerge.pdf
[bddk-teblig]: https://www.resmigazete.gov.tr/eskiler/2025/12/20251219-25.htm
[bist-ks]: https://www.borsaistanbul.com/files/bist-pd-agirlikli-pay-endeksleri-ks-tr-2026-ekim-temiz.pdf
[bist-ks-page]: https://www.borsaistanbul.com/bist-endeksleri/kural-setleri-ve-degisiklikleri
[kafif]: https://www.borsaistanbul.com/files/katilim-finans-ilkeleri-bilgi-formu.pdf

The SHA-256 of each text read, for `citations.json`:

| Text | SHA-256 |
|---|---|
| the Standard, Turkish `[tkbb-std]` | `a9966496eb3926b5fd26931892dffc500bb9930e9c0d30d6f64a9f47c5f1f7a2` |
| the Standard, English `[tkbb-std-en]` | `ba9f1d05ae32c7d2a34fce0e83841032cd0b4109dac633fc618be0dc4c9f3781` |
| the Guide `[tkbb-guide]` | `fcf391d329f5bcee5730ff03e3ab5008ff47eec61b7474942f62c3ee96e6bc6e` |
| the purification guide `[tkbb-purif]` | `eaec00f23aeb01147a0fc145709a0385fc312efccd444250071599d98994650c` |
| BIST's rule set, Turkish `[bist-ks]` | `ccc6f566b1d444d1607e3c9b623efad56017a8761fe07d2c15ba0652d4e5cc0d` |
| the KAFIF form `[kafif]` | `d23452637870af2d80aa7f1aaac90e309682c0534a32f93c5398fcd881cccdc2` |
| the Committee's directive `[tkbb-yonerge]` (PDF) | `a1f99b1720318e18f21be0d767e39864e485d27bc979f4a29d2998b6d730f961` |
| TKBB's decision No. 49 `[tkbb-k49]` (HTML) | `a7c22d7068719b83d383745df92064642704e6cacbe774bc3706621750477265` |
| BDDK's communiqué in the Official Gazette `[bddk-teblig]` (HTML) | `0e7e93d44338369a0e192d842c2d4db310b80eac299c814d48787af148e7aa0b` |
| TKBB's standards page `[tkbb-stds]` (HTML) | `27aebc90b223845b801314513e727473befd75c1aba4c3e09f98b7b297f49d65` |
| TKBB's guides page `[tkbb-guides]` (HTML) | `7e860f79b65b37e964fba1b6f6e8f401550fb13cbcdc87c02d2ef6a7f75f2583` |
| BIST's page of rule sets and changes `[bist-ks-page]` (HTML) | `4327452758603b06a8aa353dad58d9bbba75841a77a60d4b287be8deae412106` |

Each HTML row is the hash of the page as fetched on 2026-11-15; a page's hash can change from fetch to fetch, and the saved text is the record.

## `sec-srilanka`

**Scope label: a regulator's screen, market-wide (Sri Lanka's national standard).** By directive, every market
institution or intermediary that publishes a whitelist equity index in Sri Lanka must adopt it. Label at setup and in each
verdict header: "a regulator's national standard (Sri Lanka); the tool's reading, never a certified whitelist".

**Publisher and text.** The Securities and Exchange Commission of Sri Lanka (SEC), *The Standard Shariah Compliant
Securities Screening Methodology*. The SEC's accredited Shariah scholars developed it. It is enclosed with directive
SEC/DDG/2026/02/50 of 2026-02-26 [SECLK][seclk] F. The Commission first approved it on 2024-09-03 and issued it with
directive SEC/DG/2024/09/194 of 2024-09-05, with the same values [SECLK-2024][seclk-2024] F.

**Edition.** `edition: 2026-02`, the enclosure of the 2026-02-26 directive.

**Current, under row 5d (i)(a).** The SEC's own list of its directives, read 2026-11-15 (newest entry 2026-11-09), names
nothing later than the 2026-02-26 directive on whitelists or Shariah screening [SECLK-dirs][seclk-dirs] F. So the enclosure
is current. The 2024 file still linked from the SEC's What's New page is the earlier text, with the same values.

**Catalogue.** `sec-srilanka@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, enableable at Q6;
term prefix `SECLK`, fourteen open terms.

| Block | **`sec-srilanka`**: Securities and Exchange Commission of Sri Lanka, *The Standard Shariah Compliant Securities Screening Methodology*, developed by the SEC's accredited Shariah scholars, enclosed with directive SEC/DDG/2026/02/50 (2026-02-26; first issued with SEC/DG/2024/09/194, 2024-09-05, same values); `edition: 2026-02` [SECLK][seclk], [SECLK-2024][seclk-2024], [SECLK-dirs][seclk-dirs] F |
|---|---|
| B1 debt | interest-bearing borrowings **< 33%** of **total assets or market capitalization, whichever is higher** (the body, B(ii), p3), or of **total assets** alone (the document's own reference table, p4: *"Interest Bearing Borrowings/Total Assets < 33%"*): both readings, decided only where both agree (`SECLK-Q14`). `PASS` needs debt < 33% of total assets; `FAIL` needs debt ≥ 33% of the higher of total assets and market cap; anything between is `BORDERLINE`. No averaging; the market cap's date is open (`SECLK-Q5`). Lines: bonds and TFCs, commercial paper, conventional bank loans, finance leases and hire purchase, preference shares issued, "etc." (`SECLK-Q12`); Islamic financing and sukuk out |
| B2 interest-bearing assets | "Impermissible Investment or deposit" **< 33% of total assets** (B(iii)): conventional mutual funds and money-market instruments, commercial paper, interest-bearing bank deposits, bonds, T-bills, certificates of investment and deposit, derivatives and other interest-bearing securities, "etc." (`SECLK-Q13`); non-earning cash, Islamic deposits and shares held out |
| B3 income | impermissible income **< 5% of "Total Income"** (B(i); the denominator open, `SECLK-Q4`): gambling and casinos, **interest**, gharar-based transactions (derivatives), conventional-insurance claim reimbursements, late-payment penalties, addictive drugs, alcohol, and dividends from such businesses or non-compliant companies; no majority test |
| B4 illiquid floor | **open, `SECLK-Q1`**: the body reads "Illiquid Asset/Total Asset < 70%"; the reference table (p4) reads "Liquid Asset/Total Asset < 70%" (citing AAOIFI); the bullets define liquid assets. Interim: **liquid ÷ total assets < 70%**, liquid = conventional cash and equivalents, short-term deposits, other financial assets, receivables (`SECLK-Q2`); an industry exception at the scholars' discretion not taken (`SECLK-Q3`); no par rule |
| B5 purification | dividends: total dividend received ÷ shares owned × the impermissible share (`SECLK-Q7`: owed as total dividends × the company's B3 share); gains: required, no formula, "consult their equity brokers" (`SECLK-Q8`); the publisher advises the ratio twice a year, endorsed by the scholars. A fund held: `N/A·NOT SOURCED` |
| B6 drift | no buffer stated; status changes at the publisher's twice-yearly whitelist; at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | core business ("mainly involved"), `primary_purpose` (`SECLK-Q9`): riba-based financial services; conventional insurance; non-halal products "or related products"; gaming and gambling; non-permissible entertainment; tobacco products "or related products"; **arms and ammunition** (no defence exception; non-weapon defence not named); **stock broking or share trading in non-compliant securities** (NEW, proposed `act_broking_noncompliant_securities`); others the scholars deem non-permissible (`SECLK-Q10`). Non-core activity is measured through B3. A public-perception test at sign-off (`SECLK-Q11`, per §C5) |
| B8 counterparty | — |
| B9 conduct | ordinary shares are what the screen addresses; other classes `N/A·NOT SOURCED`; no investor-conduct rule |
| B10 receivables + cash | — (receivables and cash are B4's liquid assets) |
| Data basis | "the cumulative accounts" (`SECLK-Q6`); whitelists twice a year; the method revised every three years by the scholars |

**Open terms (`SECLK`)**, each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `SECLK-Q1` | B4's ratio. The body says illiquid ÷ total assets < 70%; the bullets list liquid assets, and the stated purpose is avoiding trading in debt; the reference table (p4, citing AAOIFI) states the liquid ratio, liquid ÷ total assets < 70% | **liquid assets ÷ total assets < 70%**, the reading the clause's own bullets and table support. The body's literal reading is printed beside it as information, as plain text, never as the verdict (as `OJK-Q1`'s scheduled 33% is). `revisable_if`: the SEC issues a corrected text. "Decided only where both agree" is not usable here. The two readings are complements: one passes when illiquid < 70%, the other when illiquid > 30%. So they agree only between 30% and 70%, and every other company would be `BORDERLINE` |
| `SECLK-Q2` | B4's liquid lines: "Other financial assets" (equities held?), the closing "etc.", "current assets ... taken into consideration", and whether Islamic cash leaves the numerator only or total assets too | liquid = cash and equivalents in conventional accounts, short-term deposits, current financial assets of every kind (equities held included, by caution), and receivables (trade, tax, other). Cash and deposits in Islamic accounts leave the numerator only and stay in total assets. A balance the filing does not call Islamic is counted as conventional (T4) |
| `SECLK-Q3` | B4's industry exception, at the scholars' discretion, the service industry named | not taken: B4 runs on every company. A company that fails on B4 alone, and whose largest reported segment is services, is `BORDERLINE`, never `PASS` |
| `SECLK-Q4` | B3's "Total Income" | total revenue, and total revenue plus other income (interest included), decided only where both agree (as `FTSEIR-Q1`) |
| `SECLK-Q5` | B1's market capitalization: the date, and whether it is averaged | market cap at the balance-sheet date of the accounts used, and at the run's price date. Each is set against total assets (the higher is the denominator), decided only where both agree |
| `SECLK-Q6` | the data basis, "cumulative accounts", and which statements each twice-yearly list uses | income lines on the latest filing's year-to-date (cumulative) figures and on the latest fiscal year's, decided only where both agree. The balance sheet at the same date as each. Consolidated, with E-ids |
| `SECLK-Q7` | B5's formula reads as a per-share figure, and "Percentage of Impermissible Income" is unnamed | owe total dividends received × the company's own B3 share (the larger reading, as `FTSEY-Q1` owes the larger); print the per-share figure beside it. A publisher's endorsed ratio, where one is published, is the certified-figure path (q.12(a)) |
| `SECLK-Q8` | B5 on capital gains: required, with no base or formula | print "purification of gains required (SEC Sri Lanka standard); no formula stated", with the amount `OPEN`, never zero |
| `SECLK-Q9` | B7's test, "mainly involved in ... core business", and A(b)'s discretion over non-core activity | §3.1's rule for an undefined `primary_purpose`: compute both readings (the largest revenue segment; more than half of revenue), decided only where both agree. Revenue from an activity below that line counts in B3 |
| `SECLK-Q10` | the open lists and undefined scopes: "non-halal products or related products"; "Gaming"; non-permissible "Entertainment"; tobacco "related products"; "Other activities deemed non-permissible"; and B3's closing "etc." | pork, alcohol and non-halal meat (NEW, proposed `act_food_non_halal`, the gap the lists of `psx-meezan`, `sc-malaysia-sac` and `ftse-idealratings` already have) are counted; e-cigarettes and other nicotine products are counted as tobacco. Gaming is counted as gambling only. `act_adult_entertainment` is counted; `act_music` and `act_cinema_film` are computed in and out, decided only where both agree. Anything else is treated per §C5, as `ftse-yasaar`'s non-exhaustive list is |
| `SECLK-Q11` | A(a)'s public-perception test, applied by the scholars at sign-off | per §C5, as `SCMY-Q2`: a note, never a value; not tested from filings |
| `SECLK-Q12` | B1's lines beyond those named ("etc."): leases other than finance leases and hire purchase | count §1's `loans`, `bonds`, `convertibles`, `finance_lease` and `preference_shares_issued`. Compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`) |
| `SECLK-Q13` | B2's lines beyond those named ("etc."); "conventional mutual funds" (any asset class?); derivatives (at what value) | count every non-Islamic fund unit, of any asset class, by caution, and derivative assets at their balance-sheet fair value. Equities held directly are not counted (the list, unlike PSX's, names none), nor are sukuk held |
| `SECLK-Q14` | B1's denominator. The body (p3, B(ii)) says total assets or market capitalization, whichever is higher; the document's own reference table (p4) says total assets alone, citing FTSE-Russell and SC Malaysia, which both screen on total assets | both readings, decided only where both agree: `PASS` needs debt < 33% of total assets; `FAIL` needs debt ≥ 33% of the higher of total assets and market cap (`SECLK-Q5`'s readings of the market cap); anything between is `BORDERLINE`. Unlike `SECLK-Q1`, both readings here are computable, so neither is preferred. Worked: `EX-SL1` (debt 35% of total assets, market cap twice total assets) is 17.5% on the body's reading and 35% on the table's: `BORDERLINE` |

**What it is, and how it differs.**
- **A regulator's national standard.** The SEC's accredited Shariah scholars developed the method, and the Commission
  approved it (2024-09-03) and issued it by directive. Every market institution or intermediary publishing a whitelist
  equity index in Sri Lanka must adopt it and have the index certified by two accredited scholars (directive
  SEC/DDG/2026/02/50, 1.1-1.2; three under the 2024 directive; the 2026 enclosure's own Conclusion (a) still says three,
  against its directive's two, and the tool reproduces neither sign-off). Those scholars are recognised as supplementary service
  providers under the SEC's guidelines for them [SECLK-GL][seclk-gl] F.
- **Its own screen.** Its B1 and B3 line lists follow PSX's brochure word for word, and its B2 list does too, less PSX's
  shares of non-compliant companies [PSX-cur][psx-cur] F. But three things make it a screen of its own: its debt
  denominator (on its body's reading the higher of total assets and market cap, `SECLK-Q14`), its 70% liquid-asset ceiling
  and its activity list. So one company can pass `psx-meezan` and fail it, or the reverse.
- **A verdict under it is the tool's reading of the published method, never a certified whitelist.** The scholars'
  sign-off and the public-perception test are not reproduced.

**Sources** (F, read 2026-11-15):

[seclk]: https://www.sec.gov.lk/wp-content/uploads/2026/02/Directive-on-Whitelist-Indices-dated-26th-February-2026.pdf
[seclk-2024]: https://www.sec.gov.lk/wp-content/uploads/2024/09/Directive-on-Whitelist-Indices.pdf
[seclk-dirs]: https://www.sec.gov.lk/directives-and-circulars/
[seclk-gl]: https://www.sec.gov.lk/wp-content/uploads/2026/03/GUIDELINES-APPLICABLE-FOR-ACCREDITED-SHARIAH-SCHOLARS.pdf
[psx-cur]: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan.pdf

The SHA-256 of each text read, for `citations.json`:

| Text | SHA-256 |
|---|---|
| the 2026 directive and its enclosure `[seclk]`, a scan: the package's `citations.json` records the page image for each quote | `6a3c5c0cb236247d11c48a09a14f8aac5a56a3a411556bfa1526e6711aa5893e` |
| the 2024 directive and its enclosure `[seclk-2024]` | `3d294fe9f23a995691a249cfacc0095611231ae09605b83ce0ed75fd655e1a7d` |
| the standalone 2024 file, the 2024 text without the directive (https://www.sec.gov.lk/wp-content/uploads/2024/09/Standard-Shariah-Compliant-Securities-Screening-Methodology.pdf) | `8a377a53396ef5cefc0595d7a190c8c078cc8aca848c6a8a04426e877c878407` |
| the guidelines for accredited Shariah scholars `[seclk-gl]` | `46ba44d38457d241aef616a6c0ae81dffe1e06eb0d1b91da078703c5bd7dd2d9` |
| the SEC's directives and circulars page `[seclk-dirs]` (HTML, as fetched 2026-11-15; a page's hash can change from fetch to fetch, and the saved text is the record) | `5c24720bbb645eca59fc0b2087c61eff0862bb0889884f054b753291f41c3408` |
| PSX's brochure `[psx-cur]`, read for the line-list comparison only | `452cc905909046386e84b1e12c8eb0193aa83b7505060e076fd994a881cc3857` |

## `cmda-maldives`

**Scope label: a regulator's screen (Maldives); its publisher applies it to companies listed, or seeking a listing, on the
Maldives exchange.** The Capital Market Development Authority screens those of them that apply and pay its fee, and
publishes the results.
The regulation gives no route for a company listed abroad, so a verdict on a US filer is the tool's reading of the
criteria. Label at setup and in each verdict header: "a regulator's screen (Maldives); never CMDA's classification".

**Publisher and text.** The Capital Market Development Authority (CMDA), Maldives, *Regulation on Shariah Screening of
Equity Securities*, Regulation No. 2013/R-55. It is dated 2013-07-21 and was printed that day in the Government Gazette
(vol. 42 no. 109), in force from that date (s.12). Its criteria were formulated with the advice of CMDA's Shariah advisory
body. It has an English and a Dhivehi version, neither stated to prevail [CMDA-R55][cmda-r55], [CMDA-R55-dv][cmda-r55-dv] F.

**Edition.** `edition: 2013-07`.

**Current, under row 5d (i)(a).**
- **The regulation's own page and CMDA's list of regulations,** read 2026-11-15, show 2013/R-55 as the original text, with
  no amendment, consolidation or cancellation [CMDA-R55-page][cmda-r55-page], [CMDA regulations][cmda-regs] F. The list
  marks all three for other regulations, so the absence tells.
- **The Council's own instruments** do not touch equity screening: R-63/2020 and its amendment 2023/R-126 govern the
  Council only [CMDA-SAC][cmda-sac], [CMDA-SAC-A1][cmda-sac-a1] F.
- **Nor do the rest:** the Council's two published rulings are on sukuk [CMDA rulings][cmda-rulings] F, and none of CMDA's
  guidelines is a screening text [CMDA guidelines][cmda-guidelines] F.

**Catalogue.** `cmda-maldives@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, enableable at Q6;
term prefix `CMDA`, ten open terms.

| Block | **`cmda-maldives`**: Capital Market Development Authority (CMDA), Maldives, *Regulation on Shariah Screening of Equity Securities*, Regulation No. 2013/R-55 (2013-07-21; Government Gazette vol. 42 no. 109, in force from that day, s.12), formulated with the advice of its Shariah advisory body; English and Dhivehi versions, neither stated to prevail; `edition: 2013-07` [CMDA-R55][cmda-r55], [CMDA-R55-dv][cmda-r55-dv] F |
|---|---|
| B1 debt | interest-bearing debts ÷ **total tangible assets** **≤ 33%** ("does not exceed", s.5(a)2, the formula stated): the debts *"does not exceed 33% of the total tangible assets"*. No averaging: period-end amounts. Lines not listed (`CMDA-Q2`); "total tangible assets" undefined (`CMDA-Q3`). On breach at a re-screen, a "disqualified company" (s.3, 7(a)). No other set divides debt by tangible assets. Tested where s.5 reaches (`CMDA-Q1`) |
| B2 interest-bearing assets | **(interest-bearing account receivables + interest-bearing securities) ÷ total assets ≤ 33%** (s.5(a)3). The formula governs; the clause above it names receivables only. Deposits, money-market funds and cash equivalents are not named (`CMDA-Q4`: counted by caution, the reading without them printed beside); non-earning cash out |
| B3 income | revenue from business carrying an s.4(a) element ÷ total revenue **≤ 5%** (s.5(a)1), one cumulative test; interest income open (`CMDA-Q5`: counted, by caution); "total revenue" open (`CMDA-Q6`; the Dhivehi says total income). No majority test |
| B4 illiquid floor | — (the criteria of s.4-5 are a closed list with no floor) |
| B5 purification | owed by the **issuer** (NEW `who owes: issuer`): the non-compliant revenue goes to charitable purposes under a plan the company files and the Authority accepts (s.5(b)), kept in a tainted-income account used only for social responsibility and reported yearly (s.8). For a holder: `N/A·NOT SOURCED`. The plan: a note, never a value (`CMDA-Q10`). `label: purification` |
| B6 drift | no buffer; re-screened twice a year, a failing company "disqualified", with reasons in writing (s.7(a)); dates open (`CMDA-Q9`). Re-entry, at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | core business or "a substantial part" (s.4(a)1; `primary_purpose` with §C5's two readings, `CMDA-Q7`; below that, B3's ≤ 5%): riba-based financial services (`act_banking_interest`); gambling (`act_gambling`); manufacture or sale of non-halal products "or related products" (`act_pork`, `act_alcohol`, NEW, proposed `act_food_non_halal`); any other activity non-permissible under Shariah principles (in the Dhivehi, as the relevant offices have declared: `CMDA-Q8`, per §C5). **Weapons and defence, tobacco, music and conventional insurance not named.** `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | — (no investor-conduct or share-class rule) |
| B10 receivables + cash | — (B2 counts interest-bearing receivables only) |
| Data basis and timing | first screen: the annual report with the latest audited statements (s.6); re-screens twice a year on the quarterly reports (s.7(b)). For a US filer: the latest 10-K first, then each new 10-K and second-quarter 10-Q (`CMDA-Q9`). All three tests on the balance sheet and income statement: no price needed (core row 13n) |
| Exceptions | none stated (no Islamic-institution exemption, no REIT rule) |

**Open terms (`CMDA`)**, each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `CMDA-Q1` | **The reach of s.5's three tests.** They apply where the company's business (English) or transactions "to any extent" (Dhivehi) include an s.4(a) element. Read narrowly, a company with no s.4(a) revenue faces no ratio test at all | Two readings, decided only where both agree. **(a)** The tests apply to every company that passes s.4(a) and has any interest-bearing debt, receivable, security or deposit, or any s.4(a) revenue. Dealing in interest is itself an s.4(a) element: item (a) names riba, item (d) covers any non-permissible activity, and the Dhivehi reaches the company's transactions "to any extent". **(b)** The tests apply only where the company earns revenue from an s.4(a) activity. The readings part only for a company that fails B1 or B2 and reports no s.4(a) revenue at all, interest income included under `CMDA-Q5`'s interim; that verdict is `BORDERLINE` |
| `CMDA-Q2` | **B1's lines:** "interest bearing debts", none listed | `loans`, `bonds`, `convertibles` and interest-bearing `hybrid` in. `finance_lease` in (it carries an interest component); `operating_lease` out; `lease_unspecified` an open line, counted by caution (T4), as DIC's and `ojk-des`' are. `islamic_financing` and `sukuk_issued` out where the filing names them. Non-interest-bearing payables out |
| `CMDA-Q3` | **B1's denominator:** "total tangible assets", undefined | Total assets less goodwill and less the other intangible assets, each the balance sheet's own line with its E-id. A combined "goodwill and intangibles" line is subtracted whole. Right-of-use and deferred-tax assets stay in, since the filing does not class them as intangible. With no intangible line, total tangible assets = total assets |
| `CMDA-Q4` | **B2's lines:** the formula names interest-bearing account receivables and interest-bearing securities only; deposits, money-market funds and cash equivalents are not named, and no default for a silent filing is given | Counted: `loans_and_notes_receivable`, `captive_finance_loans` and interest-bearing `lease_receivable` and `mixed_financing_receivables`, plus `government_securities`, `commercial_paper` and `debt_securities`. `deposits_interest_bearing` and `money_market_funds` are counted by caution: a deposit is an interest-bearing claim, and a fund's income is interest. The reading without them is printed beside, decided only where both agree. `cash_non_earning` and non-interest-bearing trade receivables out. A cash equivalent the filing does not describe is presumed interest-earning (T4), as DIC's are |
| `CMDA-Q5` | **B3, interest income:** does a company's own interest income count as revenue from an s.4(a) element? Item (a) names a business line, and the Dhivehi glosses the numerator "(sales)" | Counted (caution), as DIC, FCNA and PSX–Meezan count it and as `OJK-Q5`'s interim does. The reading without it is printed beside, and a verdict that turns on it is `BORDERLINE` |
| `CMDA-Q6` | **B3's denominator:** "total revenue" (English), "total income" (Dhivehi) | Computed on total revenue as the filing reports it, and on total revenue plus other income, interest included. Decided only where both agree, as `FTSEIR-Q1`'s interim |
| `CMDA-Q7` | **B7's "a substantial part"** of the business, undefined | No number of its own is needed. "Core business" is `primary_purpose`, with §C5's two readings (the largest revenue segment, and more than half of revenue), decided only where both agree. Every smaller share of s.4(a) revenue is tested by B3's ≤ 5% of total revenue, which s.4(b) applies to any company that has such an activity under either reading of `CMDA-Q1`. So any share that could be "substantial" already fails above 5% |
| `CMDA-Q8` | **B7's open edges:** "related products" of non-halal products, and the catch-all (d). The English says "deemed non-permissible according to the Shari'ah principles"; the Dhivehi says declared by "the relevant offices", none named | Treated per §C5, as `ftse-yasaar`'s non-exhaustive list and `DFM-Q2` are. Each named item maps to the closest activity id: (a) `act_banking_interest` (the Dhivehi's wider "financial services that contain riba" taken, by caution), (b) `act_gambling`, (c) `act_pork`, `act_alcohol` and NEW, proposed `act_food_non_halal`. A revenue line the vocabulary marks non-compliant under no named item (weapons, tobacco, music, conventional insurance and the rest) is decided by §C5, as `FRIR-Q2`'s interim decides such lines, never passed silently |
| `CMDA-Q9` | **The data basis for a company outside the Authority's process,** and the dates of the twice-yearly re-screens | For a US filer, the first screen uses the latest 10-K (the audited annual statements, s.6(1)). Re-screens use each new 10-K and each second-quarter 10-Q: two a year, each on the latest periodic report (s.7(b)(1)). A status changes only at a re-screen (B6), and the same statements serve every numerator and denominator, with E-ids |
| `CMDA-Q10` | **s.5(b)'s issuer plan.** The English makes it a duty of a compliant company; the Dhivehi makes it a condition of being found compliant. No company outside the Maldives files one | A note, never a value, as `OJK-Q6`'s issuer condition is. Every verdict line under the set prints that the issuer's charity plan (s.5(b)) and the Authority's own determination are not reproduced, so the verdict is the tool's reading of the criteria, never CMDA's classification. The package cover records the Dhivehi's condition beside it. B5 for a holder stays `N/A·NOT SOURCED` (B5 is never filled from another set, core §3.7) |

**What it is, and how it differs.**
- **A regulator's own screen.** CMDA applies it to the companies listed on, or seeking a listing on, the Maldives exchange
  that apply and pay its fee. The criteria were formulated with the advice of its Shariah advisory body, now the Capital
  Market Shariah Advisory Council (R-63/2020, amended by 2023/R-126). The results are published (s.10).
- **Its own screen.** Three of its tests are its own:
  - its debt test, over total tangible assets, which no other set uses;
  - its narrow B2 numerator (interest-bearing receivables and securities);
  - purification owed by the issuer rather than the holder.

  It also tests activities as the core business or a substantial part, over a short list. The closest set is
  `sc-malaysia-sac`, and one company can pass that set and fail this one, while another does the reverse (invented
  instruments):
  - **`EX-CMDA1`:** debt at 30% of total assets, with goodwill and intangibles at 20% of total assets (so debt is 37.5% of
    total tangible assets), interest income at 0.5% of revenue and conventional cash at 10% of total assets. It passes
    `sc-malaysia-sac`. It fails this set's B1 on both readings of `CMDA-Q1`, since its interest income is an s.4(a)
    element under `CMDA-Q5`'s interim.
  - **`EX-CMDA2`:** 40% of total assets in non-interest-bearing conventional current accounts, and no interest-bearing
    receivables or securities. It fails `sc-malaysia-sac`'s B2 (conventional cash < 33%) and passes this set's, since
    non-earning cash is out on both readings of `CMDA-Q4`.
- **Two languages.** The English and the Dhivehi (gazetted) versions agree on every value, and neither is stated to
  prevail. Four clauses read differently, each an open term whose interim holds under both:
  - the reach of the ratio tests;
  - the catch-all activity;
  - B3's "income (sales)" over "total income";
  - whether the issuer's charity plan is a condition of compliance.

  Item (a) reads "based on riba" in English and "that contain riba" in Dhivehi; both map to `act_banking_interest`
  (`CMDA-Q8`). The package's `citations.json` quotes both versions, and a fluent reader confirms the Dhivehi renderings at
  §8.3 step 4.
- **A verdict under it is the tool's reading of the published criteria, never CMDA's classification.** The issuer's plan,
  the documents and the fee belong to the Authority's process.

**Sources** (F, read 2026-11-15):

[cmda-r55]: https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
[cmda-r55-dv]: https://cmda.gov.mv/storage/uploads/Ejo63Qwr/udll8vg7.pdf
[cmda-r55-page]: https://cmda.gov.mv/en/regulations/regulation-on-shariah-screening-of-equity-securities
[cmda-regs]: https://cmda.gov.mv/en/regulations
[cmda-sac]: https://cmda.gov.mv/storage/uploads/xRwXK8oW/9rbgz0jl.pdf
[cmda-sac-a1]: https://cmda.gov.mv/storage/uploads/MwLK78or/3k9fjpot.pdf
[cmda-rulings]: https://cmda.gov.mv/en/cmsac-rulings
[cmda-guidelines]: https://cmda.gov.mv/en/guidelines

The SHA-256 of each text read, for `citations.json`. `[cmda-regs]` and the other HTML pages carry a per-request token, so
their hashes change from fetch to fetch; the saved text of each read is its record.

| Text | SHA-256 |
|---|---|
| the regulation, English `[cmda-r55]` | `7d1619d8225214584ed8f30948f637a257dc3f37046825f0986e63ed80218c24` |
| the regulation, Dhivehi `[cmda-r55-dv]`, the Government Gazette's printing, vol. 42 no. 109 | `11e1948d32a8cd3f399b02004fd1e8f6a38d82c6bf868239e812752a395ff26d` |
| the regulation's page `[cmda-r55-page]`, as served that day | `656151222b26c626369be24700f06834ee18cf2963bb9fd8c5dfc5b766d241ea` |
| the Council's regulation R-63/2020 `[cmda-sac]` | `d73b849268c860a8dae2366129dbecf63da77bdbdc1d4035dd1b0a12cc06c6ba` |
| its first amendment, 2023/R-126 `[cmda-sac-a1]` | `4e2dc4af8c233d1c0d1b5e717b76d78d5d297e716d2d7aed79e42112520836e1` |

## `msx-shariah`

**Scope label: an exchange's screen (Muscat); its publisher applies it to MSX-listed securities.** It is the Muscat Stock
Exchange's list of Shariah-compliant
companies, screened by IdealRatings on AAOIFI's *Shariah Standard No. 21*. Label at setup and in each verdict header: "an
exchange's screen (Muscat), IdealRatings on SS-21".

**Publisher and text.** The Muscat Stock Exchange (MSX), *MSX Shariah Services Guide: Shariah Index, Shares Purification &
Zakat Services*, in English and Arabic. The guide is undated; its file was created 2026-09-15 [MSX-SG][msx-sg],
[MSX-SG-AR][msx-sg-ar] F. MSX's *List of Shariah Compliant Companies* page states the data basis [MSX-LIST][msx-list] F.

**Who screens.** IdealRatings, on AAOIFI's *Shariah Standard No. 21*.

**Edition.** `edition: 2026-09`, the file's own creation month, with its sha256 pinned.

**Current, by the publisher's own link that names no edition.** MSX's own *Shariah Index* page, read 2026-11-15, links this
one rulebook at an undated link [MSX Shariah Index][msx-shidx] F.

**Catalogue.** `msx-shariah@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, enableable at Q6;
term prefix `MSX`, seven open terms.

| Block | **`msx-shariah`**: Muscat Stock Exchange (MSX), *MSX Shariah Services Guide: Shariah Index, Shares Purification & Zakat Services* (undated; file created 2026-09-15), English and Arabic, screening by IdealRatings on AAOIFI *Shariah Standard No. 21*, with MSX's *List of Shariah Compliant Companies* page for the data basis; `edition: 2026-09` [MSX-SG][msx-sg], [MSX-SG-AR][msx-sg-ar], [MSX-LIST][msx-list] F |
|---|---|
| B1 debt | interest-bearing loans ÷ the **12-month average market value** **< 30%** (p2): the value of *"interest-bearing loans … <30% of the average market value for 12 months"*. The FAQ restates AAOIFI's condition against the market value of the company's total shares, with no window (p9; its Arabic *"ألا يبلغ"*, "does not reach", agrees with `<`, its English "should not exceed" does not): both readings, decided only where both agree, and the average's sampling open (`MSX-Q1`). Lines: `loans`, `bonds`, `convertibles`, `hybrid` where interest-bearing, `finance_lease`; `islamic_financing`, `sukuk_issued` out; operating and unspecified leases computed in and out (`MSX-Q2`) |
| B2 interest-bearing assets | investments bearing interest, long- and short-term, ÷ the same 12-month average **< 30%** (p2). `deposits_interest_bearing` of any term, `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities` are in; `cash_non_earning`, `cash_islamic_account` and `deposits_islamic` are out. Cash of unstated status, and receivables, are computed both ways (`MSX-Q2`). The FAQ's deposits-only numerator over the spot value is a reading too (`MSX-Q2`); the company-side reading of p2's fourth standard is `MSX-Q6` |
| B3 income | incidental non-compliant income, **interest counted** (operating and non-operating: p3, p8), ÷ "total income achieved" **< 5%** (p2). The FAQ has "total revenues" and "should not exceed" (`≤`, both languages) and counts income from owning a prohibited item. The denominator and the 5.00% edge are open (`MSX-Q3`). An undisclosed line is counted by caution, the FAQ's own rule. No majority test |
| B4 illiquid floor | — (`status: absent`: p2's four financial standards hold none; AAOIFI's 3/19 floor is not restated) |
| B5 purification | base: the company's non-compliant revenue ÷ its shares, × the shares held, interest included (p6, p8); payer: the shareholder at the end of the financial period (a Gregorian year for MSX companies), paid on the final statements, nothing owed by a holder who sold before (p8); owed with or without a distribution, in profit or loss; on an exit after removal, owed on the closest statements (p8, p11); gains: not in the base; the quarterly figure against the annual rule (`MSX-Q7`); a fund held: its managing institution disposes (p7), else `N/A·NOT SOURCED`. `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer; reviewed quarterly, in March, June, September and December (p4); a company that leaves the list is to be exited and its prohibited income disposed of (p8), no deadline stated; at purchase: `N/A·NOT SOURCED`; a drift sale owes the per-share disposal |
| B7 activities | ten (p3): forbidden financial services such as non-takaful insurance, mortgages and conventional banking; investments bearing operating or non-operating interest (B3's interest line); cinema; adult entertainment; **arms and defence** (`act_defence_non_weapon` counted); gambling; **hotels "proven to be in violation of Shariah"** (NEW `act_hotels_prohibited_services`); **music**; alcohol and tobacco; pork. Test: `revenue_share`, cumulative with B3, < 5% of total income, with an excluded largest segment failing on its own (`MSX-Q4`); each name's scope `MSX-Q5`; `entity_scope` not stated (`consolidated`). The FAQ's articles condition is read as `MSX-Q4` |
| B8 counterparty | — |
| B9 conduct | share class: no **financially** preferred shares (priority in profit or liquidation); a voting preference allowed (p2, p4, p10; `MSX-Q6`); no interest-bearing bonds; no short selling, margin trading or forwards (p9); same-day trading allowed (p10); share lending: — |
| B10 receivables + cash | — (`status: absent`, p2) |
| B11 published list (optional) | MSX's quarterly list by circular, MSX-listed securities only; never matches a US filer; not used |
| Data basis and timing | the latest available quarterly statements (MSX's list page, [MSX-LIST][msx-list]); for a US filer, the latest 10-Q or 10-K filed at the run's date; reviews quarterly (p4); purification on the 10-K (`MSX-Q7`) |
| Exceptions | none: no Islamic-institution exemption, no REIT rule; MSX's route for a listed company to use another qualified provider (p1) does not reach a US filer |

**Open terms (`MSX`)**, each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `MSX-Q1` | **B1-B2's measure.** p2 uses the 12-month average market value. The FAQ uses the market value of the company's total shares, with no window. p2 does not say how the 12 months are sampled or when they end | compute three ways: the 12-month average on daily values; the 12-month average on month-end values (each over the 12 months ending at the run's price date, as `FRIR-Q1`); and the spot market value at that date. Decide only where all three agree |
| `MSX-Q2` | **B1's and B2's lines.** p2 has "interest-bearing loans" and "investments bearing long and short-term interest". The FAQ has amounts "borrowed" and "deposited" at interest. Neither text treats leases, cash of unstated status, or receivables | **B1:** count `loans`, `bonds`, `convertibles`, `hybrid` (where interest-bearing) and `finance_lease`; `islamic_financing` and `sukuk_issued` are out; compute `operating_lease` and `lease_unspecified` both in and out, decided only where both agree (as `SPSH-Q1`).<br>**B2:** count `deposits_interest_bearing` (any term), `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities` (short and long term); `cash_non_earning`, `cash_islamic_account` and `deposits_islamic` are out.<br>**The silent-filing default:** cash whose interest status the filing does not state is computed as earning and as non-earning, decided only where both agree. So are `loans_and_notes_receivable` and the lessor receivables.<br>The FAQ's reading (deposits only, over the spot market value) is computed too, as one of `MSX-Q1`'s readings: it cannot turn a `PASS`, and a company that fails on p2's lines but passes on the FAQ's is `BORDERLINE` |
| `MSX-Q3` | **B3.** The denominator is "total income achieved" on p2 and "total revenues" in the FAQ, and neither is defined. The comparator is `<` on p2 and "should not exceed" in the FAQ (`≤`, in both languages) | **Denominator:** total revenue, and total revenue plus other income (interest included), decided only where both agree (as `FTSEIR-Q1`).<br>**Comparator:** `<`, with a share of exactly 5.00% `BORDERLINE`.<br>**Numerator:** B7's activity revenue, plus `rev_interest` (operating and non-operating), plus `rev_late_charges` (by caution, as operating interest), plus income from owning a prohibited item (dividends and equity-method profit from companies this set excludes).<br>A revenue line the filing does not disclose is `OPEN` and counted by caution: the FAQ's own rule, *"reserve should be taken into account"* |
| `MSX-Q4` | **B7's test.** p3 says "dealing" in an activity excludes, with no threshold. p2's B3 tolerates incidental non-compliant income below 5%. The FAQ's articles condition cannot be settled from a US charter ("any lawful business") | `test: revenue_share`, cumulative with B3: below 5% of total income (as `MSX-Q3`), since p2 calls such income "incidental" and tolerates it. A company whose largest reported segment, or a described line of business, is an excluded activity fails on that alone, with §C5's two readings (as `OJK-Q2`) decided only where both agree. A literal any-tie reading is not used: it would void p2's 5% and the purification service, which both presume compliant companies with some prohibited income |
| `MSX-Q5` | **The scope of B7's names:** financial services "such as" (an open list); "arms and defense"; "hotels proven to be in violation of Shariah"; "alcohol and tobacco" (which links of the chain); "cinema" | **Financial services:** `act_banking_interest` (mortgage lending included) and `act_insurance_conventional`; other financial revenue counted where it is interest-based.<br>**Arms and defense:** `act_weapons_conventional`, `act_weapons_controversial`, `act_weapons_nuclear` and `act_defence_non_weapon`, all counted, since the text names defence itself.<br>**Hotels:** counted only where the filing shows the hotel business earning from alcohol, gambling or adult entertainment (the text's "proven"); otherwise not counted. That needs NEW id `act_hotels_prohibited_services`.<br>**Alcohol, tobacco and cinema:** all revenue from the activity, every link of the chain, inside the B3 revenue share.<br>A revenue line the vocabulary marks non-compliant under no listed name is treated per §C5 |
| `MSX-Q6` | **p2's fourth standard,** "Investments in preferred shares and interest-bearing bonds: Not allowed": whose investments, the investor's or the company's | **The investor's (B9):** a financially preferred share is never bought, per the FAQ's definition, and nor is an interest-bearing bond. **The company's own holdings:** two readings, decided only where both agree: (a) its interest-bearing bonds count in B2, tolerated below 30%, and its holdings of other companies' preferred shares are not tested; (b) the company-side reading: any interest-bearing bond or financially preferred share it holds fails it (B2 then still measures its deposits, money-market funds and commercial paper). A company that passes on (a) and fails on (b) is `BORDERLINE (MSX-Q6)` |
| `MSX-Q7` | **The purification period.** p8 says the shareholder at the end of the financial period owes, paying on the final statements, and for MSX companies that period is a Gregorian year. p5 and example 1 say holders purify by the quarterly list's per-share figure | owed by the holder at each fiscal year-end, on that year's 10-K (p8's rule). The quarterly figure from each 10-Q is printed as information. On an exit after a removal, owed on the latest 10-Q (p8, example 2). `label: purification`, `attribution: revenue_share` |

**What it is, and how it differs.**
- **The FAQ conflict.** The guide's FAQ restates AAOIFI's own conditions (market value with no window, deposits only,
  total revenues), so the two readings are open terms, decided only where both agree (`MSX-Q1`, `MSX-Q3`). The Arabic
  FAQ's "does not reach" agrees with the table's `<`.
- **Not `fr-idealratings` again.** It shares that set's screening provider, AAOIFI mandate and 12-month average. But the
  texts differ on:
  - the comparator;
  - B2's numerator (non-earning cash is out here);
  - B3's denominator, B5, B7 and B9;
  - the 67% liquidity ceiling (there only).

  So both ship.
- **Its list is MSX's own.** It covers MSX-listed securities only, so B11 is not used, and a verdict on a US filer is the
  tool's reading of the published criteria.

**Sources** (F, read 2026-11-15):

[msx-sg]: https://www.msx.om/MSMDOCS/downloads/en_1701852937802_MSX%20Shariah%20%20Index%20rulebook%20E%20Updated.pdf
[msx-sg-ar]: https://www.msx.om/MSMDOCS/downloads/ar_1701852937820_MSX%20Shariah%20%20Index%20rulebook%20A%20Updated.pdf
[msx-shidx]: https://www.msx.om/page.aspx?b1=Indices&b2=MSX-Indices&mi=9111&ti=MSX-Indices
[msx-list]: https://www.msx.om/ShariahCompliant.aspx

The SHA-256 of each text read, for `citations.json`:

| Text | SHA-256 |
|---|---|
| the guide, English `[msx-sg]` | `cdfe6f347b80eeedfe261e5ce78a21372e5ebda32259bb3519332d9f84112503` |
| the guide, Arabic `[msx-sg-ar]` | `8c26ee5c4a1dc00eee36c4a51d7a2de6a6baca22f52904bede3f2377eacd7109` |
| the list page `[msx-list]` | `0d8f2a93f45a959d233a2d72156e94f7ae616755420ee1a34e985a798bdea630` |
| the Shariah Index page `[msx-shidx]` | none stable: its HTML carries a per-session ViewState; the link's target is recorded instead |

## `jo-iftaa-ase`

**Scope label: a Shariah board's screen, market-wide (Jordan's national fatwa board).** It is the Board of Iftaa's ruling
on holding shares in mixed companies. The Amman Stock Exchange's Sharia Advisory Committee drafted its standards for
classifying listed companies. Label at setup and in each verdict header: "a national fatwa board's standard (Jordan)".

**Publisher and text.** Jordan's Board of Iftaa', Research and Islamic Studies (General Iftaa' Department), *Resolution No.
(271) (2/2019): ruling on holding shares in mixed companies*, 2019-01-31. It adopts the Sharia and accounting standards
that the Amman Stock Exchange's Sharia Advisory Committee drafted for classifying listed companies. The Arabic is cited,
with the department's English rendering beside it [JOIF-271][joif-271], [JOIF-271-en][joif-271-en] F. In 2019 the exchange
announced that it would classify its listed companies by these standards on their 2018 statements [ASE-2019-03][ase-2019-03],
[ASE-2019-03-ar][ase-2019-03-ar] F.

**Edition.** `edition: 2019-01`.

**Current, under row 5d (i)(a).** The Board's own list of its resolutions was read on 2026-11-15 from its newest entry
(Resolution 333) back to 225, every entry above Resolution 271 among them. It names no later ruling on shares, and the
resolution's page carries no amendment [JOIF-list][joif-list] F.

**Catalogue.** `jo-iftaa-ase@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, enableable at Q6;
term prefix `JOIF`, eleven open terms.

| Block | **`jo-iftaa-ase`**: Jordan's Board of Iftaa', Research and Islamic Studies (General Iftaa' Department), *Resolution No. (271) (2/2019): ruling on holding shares in mixed companies*, 2019-01-31, adopting the Sharia and accounting standards the Amman Stock Exchange's Sharia Advisory Committee drafted for classifying listed companies; `edition: 2019-01`; the Arabic cited, the department's English rendering beside it [JOIF-271][joif-271], [JOIF-271-en][joif-271-en], [JOIF-list][joif-list], [ASE-2019-03][ase-2019-03] F |
|---|---|
| B1 debt | **one test with B2** (NEW `joint_with: B2`): the total of amounts borrowed at interest and amounts deposited at interest **≤ 25% of the book value of the company's total shares** (Fourth, condition 1): *"عدم تجاوز إجمالي المبالغ المقترضة أو المودعة بالربا نسبة 25%"* ("that the total of amounts borrowed or deposited at interest not exceed 25%"), of the book value of the company's total shares. The sum, or each part ≤ 25%, is open (`JOIF-Q11`): *إجمالي* ("total") and the exchange's English ("The total interest-based amount") support the sum; the clause's *أو* ("or"), and the department's English, which has no "total", support each part. Borrowed lines `JOIF-Q1`, `islamic_financing` and `sukuk_issued` out; denominator NEW `book_equity` (`JOIF-Q3`); no averaging; statements `JOIF-Q7`. The department's English omits "book"; the Arabic governs |
| B2 interest-bearing assets | `status: defined`, inside B1's one test (`joint_with: B1`) on the sum reading and its own ≤ 25% test on the each-part reading (`JOIF-Q11`), so it never falls through: amounts deposited at interest, `deposits_interest_bearing`; `cash_non_earning`, `deposits_islamic` and `cash_islamic_account` out; securities held and the silent-filing default `JOIF-Q2` |
| B3 income | **revenues or expenditures** from an incidental prohibited element, as the mixed-company definition sets it out, **≤ 5% of the company's total revenues** (condition 2): *"عدم تجاوز الإيرادات أو المصروفات الناتجة عن عنصر محرم عارض"* ("that revenues or expenditures arising from an incidental prohibited element not exceed"). Interest income counted, and interest expense (NEW `exp_interest`), `JOIF-Q5`; each or the sum `JOIF-Q4`; total revenues `JOIF-Q6`; no majority test |
| B4 illiquid floor | — |
| B5 purification | the holder disposes of the prohibited share of the profit the shareholding brought, given to general good causes with no benefit to the holder: *"التخلص من نسبة الربح المحرم الذي تحصّل عليه نتيجة مساهمته هذه"* ("disposing of the share of prohibited profit obtained from this shareholding"). Base, gains and formula `JOIF-Q10`. `label: purification`, `attribution: revenue_share`; a fund held: `N/A·NOT SOURCED` |
| B6 drift | no buffer or grace stated; the conditions govern dealing in the shares, buying and selling; at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | a company whose core commercial activity involves definitive prohibitions is excluded (Second): *"لا يجوز التعامل بأسهم الشركات المحرمة التي تدخل المحرمات القطعية في صلب نشاطها التجاري"* ("dealing is not permitted in shares of prohibited companies whose core commercial activity involves definitive prohibitions"). `test: primary_purpose` (`JOIF-Q9`), and a prohibited activity stated in the registered articles takes a company outside the mixed-company rule (a note, not tested from a US charter). Activities not listed (`JOIF-Q8`); riba named (Third); weapons, defence and music not named |
| B8 counterparty | — |
| B9 conduct | — for an investor; Third's prohibition binds the companies and their managements (a note, never a value) |
| B10 receivables + cash | — |
| B11 published list | — (no current classification list by the exchange found) |
| Data basis | not stated: First names the company's investments, declared activities and financial statements; `JOIF-Q7` (interim: the latest annual audited statements, as the exchange's first classification used the 2018 annual statements) |

**Open terms (`JOIF`)**, each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `JOIF-Q1` | B1's "amounts borrowed at interest": which lines (bonds, convertibles, leases) | count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`); `islamic_financing` and `sukuk_issued` out |
| `JOIF-Q2` | B2's "amounts deposited at interest": whether interest-bearing securities held count; and a deposit or cash equivalent the filing does not describe | `deposits_interest_bearing` counted; `government_securities`, `commercial_paper`, `debt_securities` and `money_market_funds` computed in and out, decided only where both agree; a balance the filing does not call non-earning or Islamic counted (caution, T4, `dic-screen`'s silent-filing default); `cash_non_earning`, `deposits_islamic`, `cash_islamic_account` out |
| `JOIF-Q3` | the denominator, *"القيمة الدفترية لمجموع أسهم الشركة"* ("the book value of the company's total shares"): equity attributable to the parent's owners, or total equity with non-controlling interests; and book equity at or below zero | both, decided only where both agree, at the balance-sheet date of the statements `JOIF-Q7` picks; with book equity ≤ 0, the test fails where the joint numerator is above zero and passes where it is zero |
| `JOIF-Q4` | B3's "revenues **or** expenditures": each ≤ 5% of total revenues, or their sum | both readings, decided only where both agree: the sum passing passes both; either part failing fails both; each part passing while the sum fails is `BORDERLINE` |
| `JOIF-Q5` | B3's lines: which revenues and expenditures "arise from an incidental prohibited element" | revenue: `rev_interest`, and revenue from the activities `JOIF-Q8`'s interim counts (the `rev_<sector>` pattern); expenditure: NEW `exp_interest`, interest expense on `JOIF-Q1`'s borrowing (riba being the prohibited contract the text names); no other expenditure is computed, and each B3 line under this set prints `expenditures: interest only` |
| `JOIF-Q6` | B3's denominator, *"إجمالي إيرادات الشركة"* ("the company's total revenues"): revenue alone, or revenue plus other income | both, decided only where both agree (as `FTSEIR-Q1`) |
| `JOIF-Q7` | the data basis: which statements, audited or not, as of when; and when a status changes | the latest annual audited statements (for a US filer, the 10-K), as the exchange's first classification used the annual statements; no averaging; a new verdict at each annual filing |
| `JOIF-Q8` | B7's activities, "definitive prohibitions", not listed | `act_banking_interest` (riba, named in Third), `act_alcohol`, `act_pork`, `act_gambling` and `act_adult_entertainment` counted; a company with revenue in another activity of the closed vocabulary (`act_insurance_conventional`, `act_tobacco`, `act_music`, `act_cinema_film`, the weapons ids, `act_defence_non_weapon`) is reported unscreened on that axis (§C5's default), never passed silently |
| `JOIF-Q9` | B7's test, "the core of its commercial activity", undefined; and the articles limb, which a US charter ("any lawful business") cannot settle | `primary_purpose`, §C5's interim (largest revenue segment, and more than half of revenue, decided only where both agree); revenue from such an activity below that line goes to B3; the articles limb is a note, not tested from filings (as `OJK-Q2`'s articles test) |
| `JOIF-Q10` | B5: "the profit ... obtained" (dividends only, or realised gains too) and "the prohibited share" (no formula) | dividends received × the company's B3 revenue share (`JOIF-Q5`'s revenue lines ÷ total revenues, the larger share where `JOIF-Q6`'s readings differ), and the same plus realised gains × that share, computed both ways and the larger owed (as `FTSEY-Q1`); owed by the holder who received the profit; the use (general good causes, no benefit to the holder) printed as a note |
| `JOIF-Q11` | B1+B2's "amounts borrowed **or** deposited at interest" (*"إجمالي المبالغ المقترضة أو المودعة بالربا"*): the sum of both ≤ 25%, or each ≤ 25%. One *إجمالي* and the exchange's English ("The total interest-based amount") read as the sum; the *أو* ("or") and the department's English ("The borrowed or deposited amounts", no "total") read as each | both readings, decided only where both agree (as `JOIF-Q4`): the sum passing passes both; either part failing fails both; each part passing while the sum fails is `BORDERLINE (JOIF-Q11)` |

**What it is, and how it differs.**
- **A national fatwa board's standard.** Jordan's Board of Iftaa', Research and Islamic Studies adopted the standards on
  2019-01-31, at the request of the Amman Stock Exchange's Sharia Advisory Committee, which had drafted them. The exchange
  announced that it would classify its listed companies by them on their 2018 statements.
- **Its own screen.** Three of its measures are found in no other set:
  - a debt test over book equity;
  - interest-based borrowing and interest-bearing deposits summed in one test at 25% (or each at 25%, `JOIF-Q11`);
  - an income test whose numerator counts expenditures.

  So one company can pass `aaoifi-ss21` and fail it, or the reverse.
- **Two of its ten signatories recorded reservations** on the mixed-company rule. The cover records that.
- **A verdict under it is the tool's reading of the resolution, never the exchange's classification.**

**Sources** (F, read 2026-11-15):

[joif-271]: https://www.aliftaa.jo/decision/608/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-271-%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D9%84%D8%B7%D8%A9
[joif-271-en]: https://www.aliftaa.jo/decision-en/633/Resolution-No271-Ruling-on-Holding-Shares-in-Companies-whose-Business-is-a-Mixture-of-Lawful-and-Unlawful-Transactions
[joif-list]: https://www.aliftaa.jo/Decisions/%D8%AC%D9%85%D9%8A%D8%B9-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D8%A5%D9%81%D8%AA%D8%A7%D8%A1
[ase-2019-03]: https://exchange.jo/en/news/Classifying-listed-Companies-According-Islamic-Sharia
[ase-2019-03-ar]: https://exchange.jo/ar/news/tsnyf-alshrkat-almdrjt-hsb-twafqha-m-mayyr-alshryt-alaslamyt

The SHA-256 of each text read, for `citations.json`:

| Text | SHA-256 |
|---|---|
| the resolution's page `[joif-271]`, as served. The page carries a changing sidebar, so the package's `citations.json` hashes the resolution's body, not the page | `deeb111849e6d9398383721b0d4fc2467f53e58d87f29f8612d6f79da64d23b1` |
| the resolution's body, which `citations.json` hashes: from its heading, *"قرار رقم: (271) (2 / 2019)"*, through its last signatory, each line ending in a newline | `fc795dc7c6a43d25c1185eb9d8a50e1c20f6b97d06e12f794c8644e8dcc0459b` |
| the resolution in English `[joif-271-en]` (the page as fetched 2026-11-15; a page's hash can change from fetch to fetch, and the saved text is the record) | `82f3358770ce4351502e47206d18128310c24c55b9f48de305c4defbef8e4ae5` |
| the exchange's release of 2019-03-05 `[ase-2019-03]`, read as its print PDF, https://exchange.jo/en/print/pdf/node/10905 | `aafdc9b374ba3569f5c49932c1913978208de430363b8ac9618bbc9e8302a139` |
| the same release in Arabic `[ase-2019-03-ar]`, read as its print PDF, https://exchange.jo/ar/print/pdf/node/10905 | `f710ed9197502aa7a60dc1b11bca400b7a4d3379f82c504f28cb09fa55d5f556` |
| the Board's list `[joif-list]` | pages 2-9 come through the list's own pager, a form post, and the hash of each page is kept with the saved text |

## `bbi-sase`

**Scope label: a Shariah board's screen for one exchange's list (Sarajevo).** These are Bosna Bank International's Shariah
Board's criteria for the BBI-SASE list behind the Sarajevo Stock Exchange's SASE Islamic Index. **Its publisher limits
it:** the criteria apply only to companies listed on SASE and are not general criteria. So every verdict line under it
prints that limit (NEW `publisher_scope`). Label at setup and in each verdict header: "a bank board's list criteria for one
exchange; prints `publisher_scope`".

**Publisher and text.** Bosna Bank International (BBI), its Shariah Board, *BBI-SASE lista kompanija*, in Bosnian, with
BBI's English version and its 2016 brief *Ukratko o metodologiji* [BBI-SASE][bbi-sase], [BBI-SASE-en][bbi-sase-en],
[BBI-2016][bbi-2016] F. The index's own rule, SASE's UP-027 edition 1.2 (applied 2026-07-01), is not carried as blocks
[SASE-UP027][sase-up027], [SASE-idx][sase-idx] F.

**Edition.** `edition: 2025-12`, the page as modified in December 2025.

**Current, by the publisher's own link that names no edition.** BBI's undated link served it on 2026-11-15, byte-identical
on a second fetch, and SASE's revision table shows nothing after edition 1.2.

**Catalogue.** `bbi-sase@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, enableable at Q6; term
prefix `BBI`, eleven open terms; its manifest carries NEW `publisher_scope`.

| Block | **`bbi-sase`**: Bosna Bank International (BBI), its Shariah Board, *BBI-SASE lista kompanija* (the criteria of the list behind the Sarajevo Stock Exchange's *SASE Islamic Index Co-Created with BBI*, SASX-BBI), Bosnian, with BBI's English version and its 2016 brief *Ukratko o metodologiji*; the index's own rule, SASE's UP-027 edition 1.2 (applied 2026-07-01), not carried as blocks; `edition: 2025-12` [BBI-SASE][bbi-sase], [BBI-SASE-en][bbi-sase-en], [BBI-2016][bbi-2016], [SASE-UP027][sase-up027], [SASE-idx][sase-idx] F |
|---|---|
| B1 debt | **financial liabilities on which the company pays interest < 33.333% of total assets**: *"Finansijske obaveze na koje kompanija plaća kamatu"* ("financial liabilities on which the company pays interest") must be under 33.333% of total assets. Lines `BBI-Q1`; `islamic_financing` and `sukuk_issued` out; no averaging; statements `BBI-Q9` |
| B2 interest-bearing assets | **cash and interest-bearing items in the company's assets < 33.333% of total assets**, all cash counted: *"Suma novca i kamatonosnih stavki u aktivi kompanije"* ("the sum of cash and interest-bearing items in the company's assets") must be under 33.333% of total assets. Items `BBI-Q2`; no averaging |
| B3 income | **income from activities prohibited in Islamic economics < 5% of the company's total income**: *"Prihod od djelatnosti koje su u islamskoj ekonomiji zabranjene"* ("income from activities prohibited in Islamic economics") must be under 5% of the company's total income. Denominator `BBI-Q3` (revenue, or total income); interest income counted by caution, `BBI-Q4`; no majority test; B7's activities below the core-business line count here |
| B4 illiquid floor | — (B10's 50% ceiling on cash plus receivables is its mirror, placed in B10 as `ftse-yasaar`'s is) |
| B5 purification | the holder gives to charity **at least** the company's prohibited-income share of the holder's income from the shares (the example: 3% of a dividend, from the company's previous year): *"najmanje onaj procenat svog prihoda od dionica koliko iznosi procenat nedozvoljenog prihoda"* ("at least that percentage of one's income from shares equal to the percentage of impermissible income") in the company's total income. Base and gains `BBI-Q10`. `label: purification`, `attribution: revenue_share`; owed by the shareholder; a fund held: `N/A·NOT SOURCED` |
| B6 drift | no buffer or grace stated; the list is updated at least once a year; at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | a company whose **core business** is a listed activity is non-compliant: *"Kompanije čija je osnovna djelatnost neka od sljedećih djelatnosti"* ("companies whose core business is one of the following activities") are incompatible with Islamic economics. `test: primary_purpose` (`BBI-Q6`). Entries: `act_banking_interest` and `act_insurance_conventional` (conventional finance); `act_alcohol`, `act_pork` and NEW `act_food_non_halal` (other non-halal food, `BBI-Q8`), each on the text's whole chain, *"Proizvodnja, pakiranje, prerada, prodaja, distribucija, marketing ili bilo koje druge aktivnosti"* (every link: `chain: [production, distribution, retail, supply, licensing, services]`); `act_gambling` (casino, gambling); `act_cinema_film`; `act_music`; `act_adult_entertainment`; NEW `act_hotels`, `exceptions: [halal_certificate]` (`BBI-Q7`); `act_tobacco`, production or sale, `chain: [production, distribution, retail]`. The list is "not definitive, a basic guide" (`BBI-Q5`); weapons, defence and cannabis are not named; `entity_scope`: `consolidated` |
| B8 counterparty | — |
| B9 conduct | — as a value; a note: the holder should object at the shareholders' meeting to practices Islam prohibits, and one outvoted is not responsible for them (printed in the description, never tested) |
| B10 receivables + cash | **cash and receivables < 50% of total assets**: *"Suma novca i potraživanja kompanije mora biti manja od 50% ukupne imovine"* ("the sum of the company's cash and receivables must be less than 50% of total assets"). Receivables `BBI-Q11`; no averaging |
| B11 published list | — (BBI's list names SASE-listed companies only) |
| Data basis | the companies' financial reports and information on their activities and income structure; the list updated at least once a year; the company must prove compliance (a company not shown compliant is not listed). Statements `BBI-Q9` (interim: the latest annual audited statements) |
| Scope (NEW `publisher_scope`) | *"Ovi kriteriji se primjenjuju samo na kompanije koje kotiraju na SASE"* ("these criteria apply only to companies listed on SASE"), and they *"ne mogu se smatrati općim kriterijima"* ("cannot be considered general criteria"); printed on every verdict line (core §6.2's line form) |

**Open terms (`BBI`)**, each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `BBI-Q1` | B1's "financial liabilities on which the company pays interest": which lines | count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`. Compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`). `islamic_financing` and `sukuk_issued` are out: no interest is paid on them |
| `BBI-Q2` | B2's "interest-bearing items in the assets": which lines | count all cash (`cash_non_earning`, `cash_islamic_account` and `deposits_islamic` included, since the text counts cash whole), plus `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` and `loans_and_notes_receivable`. Compute `lease_receivable` lines in and out, decided only where both agree |
| `BBI-Q3` | B3's and B5's denominator, *ukupnog prihoda* ("total income" in BBI's English): revenue alone, or revenue plus financial and other income | both, decided only where both agree (as `FTSEIR-Q1`) |
| `BBI-Q4` | B3's numerator, "income from activities prohibited in Islamic economics": whether a non-financial company's interest income counts | counted (`rev_interest`), by caution (T4) and by the text's burden rule. Conventional finance is the first activity the text names. Each B3 line under this set prints `interest income counted (BBI-Q4)` |
| `BBI-Q5` | B7's list, "not definitive, a basic guide"; and B3's "activities prohibited in Islamic economics", which may reach beyond it | the eleven activity ids of the B7 row are counted. A company with revenue in another activity of the closed vocabulary (the weapons ids, `act_defence_non_weapon`, `act_cannabis_recreational`, `act_advertising_excluded`, `act_gold_silver_deferred`) is reported unscreened on that axis (§C5's default), never passed silently. This is how `ftse-yasaar`'s non-exhaustive list is treated |
| `BBI-Q6` | B7's test, *osnovna djelatnost* ("core / main activity") | `primary_purpose`, with §C5's interim: the largest revenue segment, and more than half of revenue, decided only where both agree. Revenue from the activity below that line goes to B3 |
| `BBI-Q7` | B7's "hotels that do not have a halal certificate": which certificate, and how a filing shows it | a company whose primary purpose is operating hotels is excluded unless its own filing states that its hotels hold a halal certificate from a named certifier (the burden rule). Where only some of its hotels are certified, the result is `BORDERLINE` |
| `BBI-Q8` | B7's "other non-halal food": which foods. The chain is the text's: *"vezane za svinjetinu i proizvodnju ostale ne-halal hrane"* ("related to pork and the production of other non-halal food") puts every link the clause names on it | pork, and other non-halal food, are counted on the whole chain (production, packaging, processing, sale, distribution, marketing or any other related activity: every link of the chain vocabulary). Which foods: meat and poultry, and products made with them, whose filing states no halal certification (the burden rule); other foods are not counted. Revenue below the core-business line, a retailer's pork lines among it, goes to B3 |
| `BBI-Q9` | the data basis: which statements, audited or not, as of when; and when a status changes | the latest annual audited statements (for a US filer, the 10-K), as `SCMY-Q1`. No averaging. A new verdict comes at each annual filing, matching the list's "at least once a year" |
| `BBI-Q10` | B5's base: "earnings on such shares" and "income from shares" (dividends only, or realised gains too) | dividends received × the company's B3 share for the year before the dividend (the larger share where `BBI-Q3`'s readings differ). Also compute dividends plus realised gains × that share, and owe the larger of the two (as `FTSEY-Q1`, `JOIF-Q10`). The text's "at least" is printed: the figure is a floor |
| `BBI-Q11` | B10's *potraživanja* ("receivables"): trade only, or all receivables | trade receivables counted. Compute `loans_and_notes_receivable`, `lease_receivable` lines and other receivables in and out, decided only where both agree |

**What it is, and how it differs.**
- **A bank Shariah board's screen for one exchange.** Bosna Bank International's Shariah Board adopted the criteria and
  oversees the testing. The Sarajevo Stock Exchange's SASE Islamic Index draws its 25 names from the list they produce
  (UP-027 edition 1.2, applied from 2026-07-01).
- **Unchanged since 2016.** The criteria have stood unchanged since the index's launch in October 2016. BBI's 2016 brief
  and its page as modified in December 2025 state the same ten lines.
- **Its own screen.** Its ratios equal `ftse-yasaar`'s: 33.333%, 33.333% and 50% of total assets. It differs on:
  - B3 (`<`, total income, interest unstated);
  - B7 (a core-business test; no weapons or cannabis; halal-certified hotels allowed);
  - B5, and B6 (no band);
  - its yearly basis.

  So one company can pass one and fail the other.
- **Its publisher's scope limit is printed.** BBI states that its criteria apply only to SASE-listed companies and are not
  general criteria, so every `bbi-sase` line prints that it is the tool's reading applied outside that scope.

**Sources** (F, read 2026-11-15):

[bbi-sase]: https://bbi.ba/pravna-lica/investicije/bbi-sase-lista-kompanija/
[bbi-sase-en]: https://bbi.ba/en/legal-entities/investments/bbi-sase-list-of-companies/
[bbi-2016]: http://www.sase.ba/v1/Indexi/Ukratko%20o%20metodologiji%20BBI.pdf
[sase-up027]: https://www.sase.ba/v1/Indexi/Metodologija_2026_SASE-BBI.pdf
[sase-idx]: https://www.sase.ba/v1/Tr%C5%BEi%C5%A1te/Op%C4%87e-Informacije/Indexi-SASE

The SHA-256 of each text read, for `citations.json`:

| Text | SHA-256 |
|---|---|
| BBI's page `[bbi-sase]`, as served (it carries the site's global menu, whose fee-tariff links change) | `9c46c58ef9c9c675ddc2e38f98aff45dd13088829ae563218d77f09bf2509655` |
| its criteria body, which `citations.json` hashes instead of the page. The body's data-basis sentence carries the list's company count, so each yearly list changes this hash: a re-read, not a false alarm | `e000c2ac1ba61db46995cc5c80a23f9632b6ecf3194ab32769cd3129a35393a1` |
| BBI's English page `[bbi-sase-en]` | `7804ddf348afb570adf0775236c72d849a5e6ca4b0124c07c5f3d79b9060a764` |
| BBI's 2016 brief `[bbi-2016]` | `4de8fd6e8cfb32d3efc45b0fbcf22e2e5874eeba4fc6f23efb795d3cff4d30ba` |
| SASE's UP-027 edition 1.2 `[sase-up027]` | `5c7d03b852766a44afe422586988ab3032e361747447ec6a370fb5b197986a74` |
| SASE's superseded edition 1.1 (http://www.sase.ba/v1/Indexi/Metodologija_SASX-BBI.pdf) | `3125bf99a5b7edf985c08835176e9fc1ec41626b4b3db7670a54a41d818cb69e` |
| SASE's index page `[sase-idx]` | none stable: the page carries live index data, so the cover check reads its SASX-BBI links, not its hash |

## `nifty-tasis`

**NSE Indices' NIFTY Shariah indices, screened on the norms of TASIS's Shariah Supervisory Board (India).** Launch row
20, NEW.

- **Scope (the label printed at setup):** an index publisher's screen on a Shariah advisor's norms, market-wide.
  NSE Indices applies the norms to its three Shariah indices (NIFTY50 Shariah, NIFTY500 Shariah, NIFTY Shariah 25), and
  TASIS screens the stocks listed on India's major exchanges with them every month. NSE's index rules on top of the
  screen are not carried. Label: *an advisor's norms behind an exchange's indices (India)*.
- **Publisher, and who sets the screen:** NSE Indices Limited, a subsidiary of the National Stock Exchange of India,
  publishes the methodology and contracts Taqwaa Advisory and Shariah Investment Solutions (TASIS) to supply the
  screens; the norms are *"the norms set by the Shariah Board of TASIS"*. NSE calls them "TASIS norms".
- **Edition and package:** `edition: 2026-11+tasis-faq-2022-10`, NSE's *Methodology Document for Equity Indices*,
  November 2026, §34, with TASIS's FAQ answers (2022-2024). `nifty-tasis@0.1.0`, `framework: religious`, `authority:
  publisher`, `status: active`, `term_prefix: NTASIS` (twelve open terms).
- **Current:** NSE's undated link served the November 2026 text on 2026-11-15; NSE's NIFTY50 Shariah page links it as
  its methodology, and NSE's methodology page links it for all three Shariah indices. TASIS's answers were served at
  undated links, and its FAQ list shows no later answer on the norms. The January 2020 stand-alone text, still served at
  another undated link and linked from no page read, is superseded.

| Block | **`nifty-tasis`** (NEW): NSE Indices, *Methodology Document for Equity Indices*, November 2026, §34 "Nifty Shariah Indices", on the norms of TASIS's Shariah Supervisory Board, with TASIS's own FAQ answers (2022-2024); `edition: 2026-11+tasis-faq-2022-10` [NIFTY-M][nifty-m], [TASIS-FAQ][tasis-faq] F |
|---|---|
| B1 debt | interest-based debt **≤ 25% of total assets**; no averaging; annual consolidated statements (§34, Financial Screening): *"Interest based-debt should be less than or equal to 25% of Total Assets"*. The lines are not defined; TASIS calls its own definition stricter than others' and does not publish it (`NTASIS-Q1`) [NIFTY-M][nifty-m], [TASIS-DEBT][tasis-debt] F |
| B2 interest-bearing assets | **—** (`status: absent`): the norms are a closed list of three, and interest-bearing assets reach them through B3's imputed return and B10's cash and bank balances [TASIS-NORMS][tasis-norms] F |
| B3 income | (interest income + returns from interest-based investments) ÷ total income **≤ 2.5%** (§34); TASIS imputes the returns at **7.5% of interest-based investments** [TASIS-IBI][tasis-ibi] F, a rate the 2026 text does not state (`NTASIS-Q2`, interim 7.5%); which investments count: `NTASIS-Q3`; "total income": `NTASIS-Q4`. Interest only: non-interest impermissible income is B7's secondary test. No majority test. ≤ 3% earlier ("Earlier 3%", TASIS's answer of 2022-09-06 [TASIS-NORMS][tasis-norms]); NSE's January 2020 edition [NIFTY-2020][nifty-2020] carries that value and is superseded |
| B4 illiquid floor | — (the liquidity test is B10) |
| B5 purification | the holder's share of impure income per share, pro rata by days held: (total impure income ÷ shares outstanding) × shares held × days held ÷ days in the accounting period, owed whether or not a dividend is paid, gains out; total impure income = interest income + k% of interest-based investments [TASIS-PURGE][tasis-purge], [TASIS-ART17][tasis-art17] F, where NSE's text says "interest income" (`NTASIS-Q9`). A fund held: the fund's own published per-unit-per-day ratio [TASIS-ART16][tasis-art16] F, else the same formula through look-through (the template's mechanism, not a TASIS rule). `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer, no consecutive periods; screened monthly; a status rests on an audited annual report and lapses after at most 3 years [TASIS-VALID][tasis-valid] F. At purchase, an IPO may be bought on a projected post-IPO basis (`NTASIS-Q11`); if the company then fails the debt promise of its offer document, TASIS says the holder *"should consider selling them immediately"* and must purify all capital gains, dividends and other proceeds at once [TASIS-IPO][tasis-ipo] F. Otherwise, what a drift sale owes: `N/A·NOT SOURCED` |
| B7 activities | NSE's five classes (§34): conventional financial services; pork, alcohol and tobacco "and such other items"; vulgar entertainment, film included; hotels and restaurants providing what is not permitted; gambling and narcotics, "etc."; and businesses affecting the environment (`NTASIS-Q8`). TASIS's list adds conventional insurance, broking, fund-based finance, other fee-based financial services and asset management, **hotels and restaurants** outright (wider than NSE's conditional class; building a hotel without running it passes), media broadcasting and content, film production and exhibition, animation, recreation, poultry and meat products, and tourism [TASIS-IND][tasis-ind] F. Test: `primary_purpose` (`NTASIS-Q5`). Secondary businesses and strategic investments fail where their non-compliant income, added to impure income, exceeds 3% of consolidated total income [TASIS-SEC][tasis-sec], [TASIS-INV][tasis-inv] F (`NTASIS-Q6`, `NTASIS-Q7`). Exceptions: media confined to news and comment [TASIS-MEDIA][tasis-media]; building hotels without running them; software for a platform without supplying content. **Weapons and defence: not named**; whether NSE's *"promoting promiscuity, violence, vulgarity"* reaches them is open (`NTASIS-Q8`) |
| B8 counterparty | software sold to non-compliant businesses passes unless the company serves them exclusively [TASIS-SW][tasis-sw] F; supply to oppressive regimes and political support: — |
| B9 conduct | no intraday trading (with a delivery-and-cash exception), derivatives, margin or short selling; no interest-bearing debentures, zero-coupon debentures at par permitted; a fresh-issue IPO allotment is not sold on listing day: TASIS advises holding it through a full financial year, and calls subscribing only for listing gains speculation, which it prohibits [TASIS-IPO-SELL][tasis-ipo-sell], [TASIS-FAQ][tasis-faq] F; share lending and share class: not ruled (`NTASIS-Q12`, interim: not lent, common shares only). TASIS's Shariah Board allows a fund derivatives only in exceptional cases, for rebalancing where the stocks themselves are not available [TASIS-PF-DER][tasis-pf-der] F: a fund's rule, recorded; an investor's bar stands |
| B10 receivables + cash | (receivables + cash and bank balances) ÷ total assets **≤ 90%** (§34); TASIS's FAQ calls it "Total Liquid Asset", a difference of wording (`NTASIS-Q10`) |
| B11 | — |
| Data basis | annual consolidated statements, audited only (never quarterly), screened monthly as reports arrive; data older than 3 years, or a nil total income or total assets, means not screened [NIFTY-M][nifty-m], [TASIS-BASIS][tasis-basis] F. For a US filer: the latest 10-K, never a 10-Q |

**Open terms (`NTASIS`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `NTASIS-Q1` | B1's "interest based-debt": which lines. TASIS says its own definition is stricter and does not publish it. The archived 2010 handbook (history) counted interest-bearing debt from banks, financial institutions, public deposits and inter-corporate deposits, *and issued preference capital* | count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease` and `preference_shares_issued`; compute with and without `operating_lease` and `lease_unspecified`; decide only where both agree |
| `NTASIS-Q2` | B3's rate of return on interest-based investments. The 2026 text gives none; TASIS's FAQ of 2022-09-16 and the January 2020 edition give 7.5%; the archived 2010 handbook gave 8%, tied to the bank rate and to be revised over time | **7.5%**, the latest rate the publisher states, `revisable_if: TASIS or NSE Indices states another rate`; the rate used is printed on every B3 line (as `OJK-Q1` carries the stated current value) |
| `NTASIS-Q3` | B3's "interest-based investments": which holdings, and at what date. The FAQ names money-market instruments, liquid and income mutual funds, preference shares and debt securities; the handbook (history) named preference shares, mutual funds and debt instruments | `debt_securities`, `government_securities`, `commercial_paper`, `money_market_funds`, NEW `debt_funds_held` and NEW `preference_shares_held`, at the fiscal year-end balance in the same 10-K; deposits and cash are left out, because their interest is already reported in interest income |
| `NTASIS-Q4` | "total income" (B3's denominator, and B7's 3% test). In Indian accounts it is a statement line (revenue from operations plus other income) | revenue plus other income, interest included; compute also on revenue alone; decide only where both agree |
| `NTASIS-Q5` | B7's "primarily into" | §C5's two readings: the largest segment, and more than half of revenue; decide only where both agree |
| `NTASIS-Q6` | B7's 3% secondary-business and strategic-investment test, against B3's 2.5%. The two FAQ answers that state it (2022-09-03 and 2022-10-07) do not say whether the 3% is a separate tolerance or the older interest limit carried over | compute (B3's numerator + non-compliant business income + the attributable non-compliant income of strategic investees) ÷ total income at both 3% and 2.5%; decide only where both agree (caution, T4) |
| `NTASIS-Q7` | "strategic investment" in subsidiaries and associates: which holdings | consolidated subsidiaries and equity-method investees, each one's non-compliant income counted pro rata to the holding; other investments are not looked through |
| `NTASIS-Q8` | B7's "etc." and "such other items"; "businesses affecting the environment"; the scope of "vulgar entertainment"; and whether NSE's *"promoting promiscuity, violence, vulgarity"* reaches weapons and defence | the named activities are mapped to the vocabulary and counted; "poultry & meat products" (unqualified) is computed as `act_food_non_halal` and as `act_meat_poultry`, decided only where both agree; the weapons and defence ids are computed in and out, decided only where both agree; the rest is reported unscreened on that axis (§C5's default) |
| `NTASIS-Q9` | B5's base: NSE says "interest income", TASIS says impure income including k% of interest-based investments | interest income + `NTASIS-Q2`'s rate × `NTASIS-Q3`'s holdings, plus any non-compliant business income the filing shows; per share, by days held; the line is labelled `interim` |
| `NTASIS-Q10` | B10's "receivables" (which ones), and the FAQ's word "liquid assets" | trade and other receivables, current and non-current, notes and lease receivables included, plus cash and bank balances of any term; interest-based investments are not added |
| `NTASIS-Q11` | an IPO screened "on a projected post-IPO basis" | the offering document's pro forma post-offering balance sheet where one is given; otherwise unscreened until the first audited 10-K |
| `NTASIS-Q12` | B9's share lending and share class, which no current text rules on (the FAQ describes preference shares without ruling; the 2010 handbook, history, barred lending shares and preferential securities) | not lent; common shares only (caution, T4), as `dic-screen`'s interims are |

- **`nifty-tasis` is one set, not NSE's configuration of TASIS's.** NSE Indices contracts TASIS to supply the screens.
  Its November 2026 methodology states them as *"TASIS norms"* at the values TASIS's own FAQ gives: 25%, 2.5%
  ("Earlier 3%") and 90%. The undated stand-alone January 2020 file still served by NSE carries the earlier 3%, and NSE's
  own index and methodology pages link only the November 2026 document ([NIFTY-PAGE][nifty-page],
  [NIFTY-METH][nifty-meth] F), so the January 2020 file is superseded. The set is current under the core's §3.3: NSE's
  text and each TASIS answer were served at the publishers' undated links. Of TASIS's 108 FAQ answers, the 82 under
  screening, purging, trading and investment and 14 of the 26 Passive Fund answers (those pages show a day and month
  and no year) were read on 2026-11-15, and none restates or changes the norms; 12 Passive Fund answers, fund
  explainers by their titles, were not read. NSE's index rules (parent-index membership, NIFTY Shariah 25's 24 months
  of compliance and its dividend norms, the weight caps) are index construction and are not carried. No held set uses a
  25% debt ceiling on total assets, an imputed investment return, or a 90% receivables ceiling.

**Source lines** (F, read 2026-11-15):

[nifty-m]: https://www.niftyindices.com/Methodology/Method_NIFTY_Equity_Indices.pdf
[nifty-page]: https://www.niftyindices.com/indices/equity/thematic-indices/nifty50-shariah
[nifty-meth]: https://www.niftyindices.com/resources/index-methodology
[nifty-2020]: https://www.niftyindices.com/Methodology/Method_Nifty_Shariah_Indices.pdf
[tasis-faq]: https://tasis.in/faq
[tasis-norms]: https://tasis.in/faqquestion/12/16/0/23
[tasis-debt]: https://tasis.in/faqquestion/12/16/0/51
[tasis-ibi]: https://tasis.in/faqquestion/12/16/0/52
[tasis-basis]: https://tasis.in/faqquestion/12/16/0/64
[tasis-valid]: https://tasis.in/faqquestion/12/16/0/72
[tasis-ind]: https://tasis.in/faqquestion/12/10/0/10
[tasis-media]: https://tasis.in/faqquestion/12/10/0/42
[tasis-sw]: https://tasis.in/faqquestion/12/10/0/60
[tasis-sec]: https://tasis.in/faqquestion/12/11/0/12
[tasis-inv]: https://tasis.in/faqquestion/11/23/0/81
[tasis-purge]: https://tasis.in/faqquestion/3/0/0/30
[tasis-ipo]: https://tasis.in/faqquestion/14/24/0/88
[tasis-ipo-sell]: https://tasis.in/faqquestion/14/24/0/86
[tasis-pf-der]: https://tasis.in/faqquestion/16/25/11/34
[tasis-art16]: https://storagetasisbiz.blob.core.windows.net/tasiscontainer/04102022_131305504.pdf
[tasis-art17]: https://storagetasisbiz.blob.core.windows.net/tasiscontainer/05102022_063356574.pdf

The rest of TASIS's answers cited above are under [tasis-faq]: the 2022-10-07 statement of the norms
(`tasis.in/faqquestion/11/23/0/83`), trading (`/faqquestion/15/17/0/25` to `/76`) and investment (`/faqquestion/14/...`).

| Key | sha256 of the text served |
|---|---|
| `[nifty-m]` | `978027bdad9e0602d61c21f8bbf729a38fe161de114d24a11445918c9415cf2a` |
| `[nifty-page]` | `b333d2a35507f22fd5b70b606e7664529cf6b120e02a7f093657859ed7e133e4` |
| `[nifty-meth]` | `0d7db83578b177c3db819bc7e4d15fa2d7091e3e03ccb15103a5817e735380cf` |
| `[nifty-2020]` | `266d1e9397be1ab6b2efedbdd4ce7535cedfa22966d004a5764da670f396727d` |
| `[tasis-faq]` | `352d4e1152cf135ff6a6d3c2aafc07709319e810e4d9917571ce83de396e82b3` |
| `[tasis-norms]` | `52e0fc5628b87dba6c9859a99408de819ebc816e4c0987d959ea167928e352e4` |
| `[tasis-debt]` | `426e5d8cc81e83d62057f20d22eb0c5887fbc7110b6b0758f4fb759701cc8ef5` |
| `[tasis-ibi]` | `058f3389eea27ef4f8b1e13b46306e0365f51d3d71962c9a9de5b6148337c26a` |
| `[tasis-basis]` | `753788f4bd026aeddba504cbfa32382358b3ee712ae5af0617fc72383439ec62` |
| `[tasis-valid]` | `b823b6869e986b5984fee5f64e90ec62c651f1a9b09aa2688af3f94e2e49a02d` |
| `[tasis-ind]` | `a1015c251dd5a0b610e18b308c6ed14e6066d1d99058d84ee2e9c81d266502e4` |
| `[tasis-media]` | `4306761ad1c3999b5cda5a3c7ed2d842555869fefbf0e5942627222d680c1f48` |
| `[tasis-sw]` | `e1d2c4a236fead7cec323b8ec86386649e86d840f7abd331901b1446ebf0d142` |
| `[tasis-sec]` | `b080799d99ddccdd27fea91147dd412149a43fb3935536ba9a2803d65abc419b` |
| `[tasis-inv]` | `e958788058314a5e9f50cabea42fb723927d375acd2860bd7a3cb8e928ba14ee` |
| `[tasis-purge]` | `f6c0b29d16f3a837b17c1c89c78c326d8a1b75b24784391f6fc4a6ad0ae3dc60` |
| `[tasis-ipo]` | `75c78f68aca5142c3815d59f93a9db0967986330672132a945fe772f0ee41354` |
| `[tasis-ipo-sell]` | `3ebd8c69d0e721778c9838cf8a05ecaa135ab76f72270dca15ae582f06899a97` |
| `[tasis-pf-der]` | `fb32ea2dcebf9a4907696406ee1fcb9db3d24e47e20b7abd341134df55cd9f99` |
| `[tasis-art16]` | `39673d8dabe433309e6d5bc8038cd4736a66ecc6b45a57276c2d4ef246bfe161` |
| `[tasis-art17]` | `a058a1e592e2df8d46bec90d50f926ee6d515af8c923421cb0d24364e8d5031a` |
| `tasis.in/faqquestion/11/23/0/83` (under `[tasis-faq]`) | `5cc0ff0834a1d39c25c7b97552454f0129778c62e16eab438e09421172fb1db5` |

The package's `citations.json` records each other answer's hash.

## `solactive-world-shariah-select`

**Solactive AG's World Equity Shariah Select Index, its screen step, on IdealRatings' screening data.** Launch row 21,
NEW.

- **Scope (the label printed at setup):** an index publisher's screen for one index (its compliance step): Solactive's
  own thresholds over a held vendor's screening data, identical to no held set; no Shariah board is named. Label: *one
  index's screen; no Shariah board named*.
- **Publisher, and who sets the screen:** Solactive AG; an index committee of Solactive staff amends the rules (5.5).
  IdealRatings, the data provider, supplies the screening data *"on the basis of the criteria outlined in the table
  below"* (2.2); the criteria are Solactive's.
- **Edition and package:** `edition: 2025-03`, *Index Guideline: Solactive World Equity Shariah Select Index*, Version
  1.0, 28 March 2025. `solactive-world-shariah-select@0.1.0`, `framework: religious`, `authority: publisher`, `status:
  active`, `term_prefix: SOLWESS` (seven open terms).
- **Current:** the publisher's undated link served Version 1.0 at each fetch on 2026-11-15, and the index's own page
  lists one methodology, "Version 1", linking that file, byte-identical. The notice list supports the link test and is
  not the test.
- **Missing data:** the template's `OPEN` default applies; the text's exclusion rule is carried as a sourced note,
  not built (below).

| Block | **`solactive-world-shariah-select`** (NEW): Solactive AG, *Index Guideline: Solactive World Equity Shariah Select Index*, Version 1.0, 28 March 2025, screening data from IdealRatings; `edition: 2025-03`, `status: active` [SOLWESS-GL][solwess-gl] F |
|---|---|
| B1 debt | "Total Debt" ÷ market value of equity, **36-month average**: fails at **≥ 30%**, so passes **< 30%** (2.2(1) table, p. 7; Appendix I (i), p. 17); no spot test. Lines open (`SOLWESS-Q1`), sampling open (`SOLWESS-Q2`) |
| B2 interest-bearing assets | "Cash & Cash Equivalents (short-term interest-bearing debt)" ÷ the same 36-month average: fails at **≥ 30%**, so passes **< 30%** (p. 7; Appendix I (ii)); the caption counted whole, non-earning cash included; what the parenthetical admits is open (`SOLWESS-Q3`) |
| B3 income | non-permissible income, **all interest income included**, plus revenue from the B7 sectors, ÷ **"Total Revenues"**: fails at **≥ 5%**, so passes **< 5%** (p. 7; Appendix I (iii)); "Total Revenues" open (`SOLWESS-Q4`); no majority test |
| B4 illiquid floor | — |
| B5 purification | `N/A·NOT SOURCED`: no rule is stated (dividends are reinvested in the index level, 4.1, which is not a holder's rule) |
| B6 drift | no buffer: screened at each quarterly selection, a failing company leaves at the next ordinary rebalance, with no extraordinary rebalance (1.1; 3.2); what a sale owes: `N/A·NOT SOURCED` |
| B7 activities | ten (pp. 6-7): adult entertainment; alcohol; cinema; **defense and weapons**; conventional financial services (insurance, conventional banking, conventional financial institutions, mortgage, "etc."); gambling and casinos; **gold and silver hedging**; **music**; pork; tobacco. Test: `revenue_share`, the ten **cumulatively**, fails **above 5%**; its denominator open (`SOLWESS-Q5`), each name's scope open (`SOLWESS-Q6`); `entity_scope` not stated (`consolidated`). No hotels, cannabis or advertising. B3's income test, which counts the same sector revenue, fails at 5% itself, so B3 binds at exactly 5% |
| B8 counterparty | — |
| B9 conduct | — (an index text; no share-class screen) |
| B10 receivables + cash | — |
| Data basis | screened on each Selection Day, 20 business days before the GBS Rebalance Day (the first Wednesday of February, May, August and November), so quarterly (2.2; definitions, pp. 14-15); which statements: open (`SOLWESS-Q7`) |
| Missing data | the text excludes a company it cannot evaluate (2.2(1)): carried as a sourced note (below) |
| Exceptions | none: no Islamic-institution exemption, no REIT rule |

**Open terms (`SOLWESS`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `SOLWESS-Q1` | B1's "Total Debt": which lines (leases; Islamic financing and sukuk issued; non-interest-bearing debt) | count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`, and also `islamic_financing` and `sukuk_issued`. The text says "Total", unqualified, while its sister GCC guideline writes "Total Conventional Debt", so the publisher qualifies the term when it means to. Compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`) |
| `SOLWESS-Q2` | the 36-month average of market value of equity (B1, B2): daily or month-end values, and the end date | the 36 month-end values ending at the last month-end before the screen date, labelled the template's reading (as `SPSH-Q2`) |
| `SOLWESS-Q3` | B2's numerator "Cash & Cash Equivalents (short-term interest-bearing debt)". The parenthetical may gloss cash equivalents as short-term interest-bearing paper, may restrict the count to interest-bearing cash, and leaves open whether short-term interest-bearing investments outside the caption count | two readings, decided only where both agree: (a) the filing's whole cash-and-cash-equivalents caption, non-earning cash included; (b) (a) plus short-term interest-bearing investments reported outside the caption. A third reading, the caption's interest-bearing part alone, is not computed, because a filing rarely splits the caption and the template counts by caution (T4) |
| `SOLWESS-Q4` | B3's "Total Revenues": revenue alone, or with interest and other income | B3 on both readings (total revenue; total revenue plus interest and other income), decided only where both agree (as `FTSEIR-Q1`) |
| `SOLWESS-Q5` | B7's ">5% cumulatively": of what (the table states no denominator) | B3's denominator, "Total Revenues", on both of `SOLWESS-Q4`'s readings |
| `SOLWESS-Q6` | each B7 name's scope ("Defense & Weapons": non-weapon defence included or not; "Cinema"; "Music"; "Gold/Silver Hedging"), and the "etc." in conventional financial services | each name mapped to the closest activity id. Where the vocabulary splits a name (Defense & Weapons into the weapons ids and `act_defence_non_weapon`), both readings, decided only where both agree (as `FRIR-Q2`). A financial-services line the vocabulary marks non-compliant and the list does not name is treated per §C5, as `ftse-yasaar`'s non-exhaustive list is |
| `SOLWESS-Q7` | the data basis: which statements, and as of when | the latest statements filed at the screen date (quarterly where filed, else annual), the same statements for every numerator, with E-ids (as `FRIR-Q3`) |

- **`solactive-world-shariah-select` is its own set (read 2026-11-15).** Solactive AG's guideline for its
  *World Equity Shariah Select Index*, Version 1.0 of 2025-03-28, was read in full at the publisher's undated link
  [SOLWESS-GL][solwess-gl] F, which served Version 1.0 at each fetch on 2026-11-15, so the edition is current by the
  link test. The guideline's history lists no other version, and the index's own page lists one methodology, "Version
  1", linking that file, byte-identical on 2026-11-15 [SOL-IDX][sol-idx] F. The publisher's notice list, matched by
  title, holds seven ordinary quarterly adjustments for the index to 2026-11-13 and no methodology-change notice titled
  for it [SOL-ANN][sol-ann] F; multi-index notices name their indices only in the body, so the list supports the link
  test and is not the test. Its screening data come from IdealRatings, *"on the basis of the criteria outlined in the
  table below"* (2.2), but the thresholds are Solactive's: 30% limits over a 36-month average market value of equity,
  and income over total revenues. So it is neither `ftse-idealratings` nor `fr-idealratings`, which differ from it on
  every ratio block. It equals `s-and-p-shariah` on B1 only, and differs on B2 (the cash caption, against all
  interest-bearing securities), B3's denominator, B6 (no band), B7 (defence and weapons excluded here, not there) and
  the review frequency. No Shariah board is named: an index committee of Solactive staff amends the rules (5.5).
  Solactive's other Shariah guidelines configure the same vendor's data differently, so the set is named for this
  index. Its GCC Shariah Dividend guideline, for instance, has a 0% sector tolerance and three ratio tests in its table.
  The index's construction rules (universe, liquidity, top 100, caps) are not carried.
- **The missing-data rule, a sourced note.** The text excludes *"All companies for which an evaluation of these
  exclusion criteria is not possible due to insufficient and/or missing information or data"* (2.2(1)). No held set
  states such a rule. The template's own default is to print an input it cannot find `OPEN`, or the company unscreened
  on that axis, and never to fail it silently. Proposed (NEW, not built until accepted): the
  package records the rule as a sourced note, `on_unevaluable: exclude` (2.2(1)), and a run prints `FAIL
  (solactive-world-shariah-select 2.2(1): not evaluable: <block>)`. It would do so only where the company's own filings
  lack the input (no segment revenue at all, for example), never where the template failed to extract it, which stays
  the template's `OPEN`. A verdict that turns on an open term stays `BORDERLINE` (§C5). Until it is accepted, the note
  is printed and the template's default applies.

**Source lines** (F, read 2026-11-15):

[solwess-gl]: https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf
[sol-ann]: https://www.solactive.com/news/announcements/
[sol-idx]: https://www.solactive.com/index/DE000SL0QHE7/

| Key | sha256 of the text served |
|---|---|
| `[solwess-gl]` | `bb04f746ff32bf62544271cdf230080834de29ed9eb731379a48a194cf7d8f19`, the PDF's bytes, the same at every fetch, the index page's own link included |
| `[sol-ann]` | `dc0fa27c57aac146116f871374d24bce9f69085cf6dfe2d9446efddf465e6ac1` (served at `/announcements/` after a redirect) |
| `[sol-idx]` | `cd81b3cfa42f7629f9b2e6fb37fabefb7a9a5c1bfa8cf4ee547fa4790197ab7d`, the hash of the saved rendered text (its Related Documents and their links); the page's served HTML, which lists no document links, `8dc4d37455006f67238e02643d84a4e6d836e8af22aafe2c6cf03c7115968efd` |

Source line for the package's `citations.json`: Solactive AG, *Index Guideline: Solactive World Equity Shariah Select
Index*, Version 1.0, 28 March 2025, https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf, sha256
`bb04f746ff32bf62544271cdf230080834de29ed9eb731379a48a194cf7d8f19`, F.

## `iifa-oic`

**The International Islamic Fiqh Academy's resolutions on shares (OIC, Jeddah): the strictest set.** Launch row 22,
NEW.

- **Scope (the label printed at setup):** a Shariah board's screen: a fiqh academy's general rulings, for every market: no resolution names a
  market, and the Academy publishes no list and certifies no company. B1-B3 are a defined zero, so the set will pass
  few companies, which is its faithful result. Label: *an international fiqh academy's rulings; no tolerance; will
  pass few companies*.
- **Publisher, and who sets the screen:** the International Islamic Fiqh Academy of the Organization of Islamic
  Cooperation, Jeddah; each resolution is its Council's, adopted at a session. No. 262 (2025) calls the resolutions a
  reference Shariah boards and rating entities must follow; they bind no market by themselves.
- **Edition and package:** `edition: derived`: the resolutions are not issued in editions, each dated by its session
  (share rulings 1992, 1993, 1995, 2003, 2018; line and conduct rulings 1985-2019; the reaffirmation of 2025). The cover
  lists each with its session and date. `iifa-oic@0.1.0`, `framework: religious`, `authority: publisher`, `status:
  active`, `term_prefix: IIFA` (eight open terms).
- **Current:** by the Academy's own English and Arabic lists of sessions, read 2026-11-15 to the 26th session (Doha,
  May 2025, resolutions to No. 267): no share title after No. 226, and nothing amends or replaces the share rulings
  (row 5d (i)(a)'s test, applied to rulings). A 27th session's resolutions, if not yet posted, would not show; the
  cover check re-reads both lists.

| Block | **`iifa-oic`** (NEW): International Islamic Fiqh Academy (OIC), Jeddah: its Council's resolutions on shares, No. 63 (1/7), 1992 (First: Shares), No. 130 (4/14), 2003, and No. 226 (10/23), 2018 (Second: Shares), read with Nos. 77 (8/8) and 87 (4/9), which postponed the question, No. 30 (5/4), and, for the lines and conduct, Nos. 9 (9/2), 10 (10/2), 60 (11/6), 86 (3/9), 222 (6/23), 224 (8/23) and 238 (9/24); `edition: derived` (the Academy's lists of sessions read to the 26th, 2025) [IIFA-63][iifa-63], [IIFA-63-ar][iifa-63-ar], [IIFA-87-ar][iifa-87-ar], [IIFA-130][iifa-130], [IIFA-226-ar][iifa-226-ar], [IIFA-sessions][iifa-sessions] F |
|---|---|
| B1 debt | **none permitted** (`threshold: 0`, `≤`; no denominator or window): the base rule prohibits a company that sometimes deals in riba, though its main activities are lawful (63 First 1(c)). No. 87 names borrowing at interest, calls No. 63's rule preliminary and postpones the question: `revisable_if: the Academy rules on companies that borrow or deposit at interest`. Lines: interest-bearing loans (10 First); bonds of any name, zero-coupon and prize bonds included (60); loan bonds, preference and jouissance shares issued (130 Third); leases, convertibles and hybrids per `IIFA-Q2`; Islamic financing and sukuk out |
| B2 interest-bearing assets | **none permitted** (`threshold: 0`, `≤`): interest-paying deposits of every kind (86 Second), interest-bearing bonds and certificates held, public or private (60 First), loans receivable at interest; non-interest current accounts out (86 First), unless the bank gives a benefit tied to the balance's amount or duration, which No. 222 (2018) prohibits as a loan bringing a benefit (`IIFA-Q8`); Islamic investment deposits (86 Second), muḍārabah certificates and equities held out; a silent filing per `IIFA-Q3`; `revisable_if` as B1 |
| B3 income | **none permitted** (`threshold: 0`, `≤`; NEW `denominator: none`): interest income, late-payment increments (10 First), revenue from the B7 activities, and gains on options, futures and index contracts (63 Second-Third, 224); interest counted; no majority test; `revisable_if` as B1 |
| B4 illiquid floor | no floor for an operating company: dependency lets the share trade whatever its cash and debts while the activity and its management exist (226 Second, Shares 3); it fails where the assets are only debts, or only cash before 10% of the capital has turned into fixed assets (226 Shares 1-2; 30 Third); > 50% items and benefits is the test for securities with no trading activity (226 Third). Terms per `IIFA-Q5`; no B4b |
| B5 purification | — (none stated; a passing company's B3 is zero); a share held when it fails: `N/A·NOT SOURCED` |
| B6 drift | — |
| B7 activities | `act_banking_interest` where riba is the main purpose, `test: primary_purpose` (63 First 1(b): *"غرضها الأساسي محرم، كالتعامل بالربا"*, "whose main purpose is prohibited, such as dealing in riba"; 130 Second: usury-based banks, a main line of business); riba dealings short of that are B1-B3's, under their `revisable_if`. `any_tie` (130 Second, "in all or some" of their transactions): `act_narcotics` (NEW, proposed), `act_adult_entertainment`, `act_pork`. `act_insurance_conventional` (9 First; 130 Second's gharar clause), `any_tie`; an open list per `IIFA-Q4` (`act_alcohol` and `act_gambling` counted; tobacco, music, cinema, weapons and defence computed in and out) |
| B8 counterparty | — |
| B9 conduct | no margin purchase on an interest-based loan against a pledge of the share; no short sale on a broker's promise to lend (63 First 7); no options; no futures, neither the third mode (deferred delivery and deferred price, unless it meets salam) nor the fourth; no currency dealing by the third or fourth mode; no index contracts, *"pure gambling"* (63 Second-Third; confirmed by 224 and 238 (9/24)); no premium shares with financial privileges, common shares only (63 First 6, `IIFA-Q7`); the investor's own interest-paying deposits prohibited (86 Second); share lending, lender side, and fractional shares: `N/A·NOT SOURCED` |
| B10 receivables + cash | — |
| Data basis | not stated (`IIFA-Q6`) |

**Open terms (`IIFA`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `IIFA-Q1` | The reach of 63 First 1(c): which of a company's dealings in "prohibited things, such as riba and the like" count | The company's own financing, deposits, investments and revenue, consolidated, with E-ids: B1-B3's lines. Derivative positions the filing shows (options, futures, swaps) are counted as prohibited dealings (63 Second-Third, 224; 238 (9/24) bars binding FX forwards and swap-like binding commitments): through `gain_noncompliant_derivatives` where split, else on the position itself (T4). Never its purchases as a customer (commercial insurance cover bought, bank fees paid). Equity stakes in other companies are not riba (out of B2); dividends from an investee that fails B7 count in B3 (`dividend_noncompliant`) |
| `IIFA-Q2` | B1's lines the resolutions do not name: lessee leases, convertibles, hybrids, accrued interest | Count `loans`, `bonds`, `convertibles`, `hybrid` and `preference_shares_issued`. `islamic_financing` and `sukuk_issued` out. `finance_lease`, `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree: the Academy's leasing rulings were not read |
| `IIFA-Q3` | B2 on a silent filing: whether cash and equivalents earn interest | Presumed interest-earning (T4), as DIC's silent-filing default. B3's interest-income line usually settles it: a reported interest income above zero fails B3 either way |
| `IIFA-Q4` | B7's open list: "forbidden products", "prohibited things such as", "and the like" | Per §C5, as `ftse-yasaar`'s non-exhaustive list is. `act_alcohol` and `act_gambling` are counted, as forbidden products by caution: gambling's prohibition is in No. 63 Third, alcohol's in no text read. `act_cannabis_recreational` is counted under `act_narcotics`. `act_tobacco`, `act_music`, `act_cinema_film` and the weapons and defence ids are computed in and out, decided only where both agree |
| `IIFA-Q5` | B4's terms: assets "only debts" or "only money"; "10%" of which capital; "fixed assets"; how the existence of "the activity, work and the responsible entity" is shown | **(a)** An operating business exists: revenue from operations in the latest period, and the filing's cover does not mark the registrant a shell company. Then PASS (dependency). **(b)** No revenue yet, but property, plant and equipment at least 10% of paid-in capital: PASS, the activity having begun. **(c)** Otherwise PASS only where non-cash, non-debt assets (items and benefits) exceed 50% of total assets, and FAIL where the assets are cash and debts only. Where the filing cannot settle (a)-(c): `BORDERLINE` |
| `IIFA-Q6` | The data basis: which statements, as of when | The latest annual and the latest interim filing, each tested, consolidated, with E-ids, decided only where both agree. Under a zero threshold, a line in either is a fail on that reading |
| `IIFA-Q7` | B9's share class for the investor. The resolutions bar issuing premium shares with financial privileges (63 First 6), and bar the company from issuing preference shares (130 Third); buying them is not ruled on in words | Common shares only. A class whose privileges are procedural or administrative only (voting, for instance) passes |
| `IIFA-Q8` | B2's current accounts: No. 222 (6/23, 2018) holds them to be loans and prohibits *"material advantages"* tied to the account's amount and duration, and differential fees; a filing rarely says whether its accounts carry such benefits | an account the filing calls non-interest-bearing is out unless the filing shows a benefit tied to its balance (earnings credits, fee offsets, balance-linked rates), which counts it in; an account the filing does not describe falls to `IIFA-Q3` (presumed interest-earning) |

Not an open term, and printed on every verdict line under the set: **the base rule's standing.** No. 87 calls No. 63's
rule *"a preliminary resolution"* and says *"no resolution has yet been issued on these companies"*. So every
`iifa-oic` verdict prints `the Academy's base rule (No. 63); its ruling on such companies postponed since 1995 (No.
87)`. B1-B3's `revisable_if` is checked at each read of the cover (the two lists of sessions).

- **`iifa-oic`: the strictest set, from an international fiqh academy's standing rulings.**
  - **The rule.** The OIC's International Islamic Fiqh Academy prohibits holding a company whose main purpose is
    prohibited (No. 63, 1992). Its base rule also prohibits holding one that sometimes deals in riba, though its main
    activities are lawful. No. 130 (2003) prohibits owning shares of companies that deal in narcotics, vice or pigs "in
    all or some of their transactions".
  - **No tolerance, so B1-B3 are a defined zero.** No resolution sets a debt, deposit or income ratio, so B1-B3 are a
    defined zero, never `—`, which under row 4d (i)(a) would fall through to a lower rank.
  - **The base rule's standing.** No. 87 (1995) calls the base rule preliminary and postpones the question, and no
    later session has returned to it. So B1-B3 carry a `revisable_if`, and every verdict line prints that standing.
  - **B4 is looser than the floors held.** No. 226 (2018) lets an operating company's shares trade whatever their cash
    and debts (dependency). Only a cash-only or debt-only company fails.
  - **Current.** It is shown current by the Academy's English and Arabic lists of sessions, read 2026-11-15 to the 26th
    session (2025). No. 262 (2025) reaffirms the resolutions as the reference Shariah boards and rating entities must
    follow.
  - **What a verdict is.** It is the tool's reading of the resolutions, never a ruling of the Academy. The set will pass
    few companies, which is its faithful result.

**Source lines** (F, read 2026-11-15, `[iifa-222]` and `[iifa-238]` read 2026-11-16):

[iifa-63]: https://iifa-aifi.org/en/32438.html
[iifa-63-ar]: https://iifa-aifi.org/ar/1845.html
[iifa-77]: https://iifa-aifi.org/en/32481.html
[iifa-87]: https://iifa-aifi.org/en/32514.html
[iifa-87-ar]: https://iifa-aifi.org/ar/1994.html
[iifa-130]: https://iifa-aifi.org/en/32864.html
[iifa-130-ar]: https://iifa-aifi.org/ar/2120.html
[iifa-226]: https://iifa-aifi.org/en/6228.html
[iifa-226-ar]: https://iifa-aifi.org/ar/4897.html
[iifa-30]: https://iifa-aifi.org/en/32300.html
[iifa-9]: https://iifa-aifi.org/en/32229.html
[iifa-10]: https://iifa-aifi.org/en/32234.html
[iifa-60]: https://iifa-aifi.org/en/32428.html
[iifa-86]: https://iifa-aifi.org/en/32511.html
[iifa-222]: https://iifa-aifi.org/en/6238.html
[iifa-224]: https://iifa-aifi.org/en/6235.html
[iifa-238]: https://iifa-aifi.org/en/33165.html
[iifa-262]: https://iifa-aifi.org/en/56070.html
[iifa-sessions]: https://iifa-aifi.org/en/sessions
[iifa-sessions-ar]: https://iifa-aifi.org/ar/%d8%af%d9%88%d8%b1%d8%a7%d8%aa-%d8%a7%d9%84%d9%85%d8%ac%d9%85%d8%b9

The pages are HTML whose news sidebar changes between fetches, so the package's `citations.json` records the hash of
each resolution's body where its saved copy gives one, not of the whole page. The Arabic texts are the originals. The
package cites them for No. 63 §1, No. 87 and No. 226 Shares 3, where the English renderings say "sukuk" for "share".

| Key | sha256 of the page as served | sha256 of the resolution body (or list) |
|---|---|---|
| `[iifa-63]` | `1a30e394493308d74e3b138b9a71aea15f3ba2fee7855cf451d43f77cb59237f` | — |
| `[iifa-63-ar]` | `090176e15928f8b37c0d9b9bb20e02ce5500dec9d826c54d220f1476b4cee0e0` | `317aa0c7399ccf3448cd640704b722229e236ddd1d6013b0da60e4f95d879fa1` |
| `[iifa-77]` | `5a9886349c0b5d60898ff89e108d8527a6e60a7b87ca57afd5437dee21772a19` | — |
| `[iifa-87]` | `4c7934ff30ab9ce6a996a81f5f98cfe32d60bba0e78483a8ad5ad18e04101d57` | — |
| `[iifa-87-ar]` | `0261edf703a6b15307e554a8b2d3debcc48bbf339698f0adbd15c0ac626feadc` | `abeb31fa9c6520393c87edf285e179a5d971edb4c4a1fd04c24160934dcbaeb0` |
| `[iifa-130]` | `f6c475e783e1612256ad3f9b2daa1a8a8f04f29a26d4463e295fb47eb90ef220` | — |
| `[iifa-130-ar]` | `2b71d1249886791c466a776af5b0bdecb0314db92a509a1c8239ee680ec88991` | `506f19658ff5ea82b482e323da99e900fccdb8189bc3fda45753a88999b9d294` |
| `[iifa-226]` | `807943641a33c1d26b65dd9e567b33d729f2f9c8fe886be928ba538069decbd3` | — |
| `[iifa-226-ar]` | `985f490a6c277f11cf62ab56aa8ab4acf15d24fff900ca62c157609fd0316b8e` | `34a52e4615deb81a669392cf449c6227d218134b331b17873ba0957b807ae5e8` |
| `[iifa-30]` | `fc1533433935bd7c0c9d5180566593f52a0a111d53854689b8ed85ea17f8e856` | — |
| `[iifa-9]` | `1f7aa83696ecfefef61cf259f3ec6e001a86840cd83af56cbb69c0b16a04707b` | `564d24852b456f3b97802d0eb40eaec942f32efbade66fb2863e1b99e7dcb8f3` |
| `[iifa-10]` | `643579ae175de730d515e32249511c7e67fec0f711f411eb91873d6ae7c78ff2` | `5a1dd6c2993906cea93a62a3ec6f42f1a5a0c6b3073e24324422203229e0c40b` |
| `[iifa-60]` | `01a785abb5835ffffc48a560c77da69cf3bb489cc2cdc5c94e253e6b6a8095bb` | `7021a4feaa98f100ca4040880c8604b5410ff5bc1fbba91dd48eccceea78cc03` |
| `[iifa-86]` | `96a591bc778ef01f52f4523fec88ab63ba01a4f627fe5238870d69b78813a1b9` | `2e5ba6b8b74cf3e8c6044202f01d4089e3a2941cf3c7b28183d22d3d5b825b41` |
| `[iifa-222]` | `54e10953caf0ab9b182eb9c754104e081b340953efbf80ea39e3e87fda03aa5a`, the saved copy of the page, read 2026-11-16, against which B2's current-account clause and `IIFA-Q8`'s quote check; a dynamic page, so each fetch hashes differently (another fetch the same day: `4b781e5114b46121f972fe2b847fe621eb96ef11d5d3af0ace5242a646c82d62`) | — (the saved page text, menus and news sidebar included: `bbe0c93db29aed23f36c2996c5e594888110fe8f7ef4fa36238baf9db8cffef9`) |
| `[iifa-224]` | `2ba16b876dedf1274214d05f482473f72adf2eb9dc593346e05d00e8b1dd9a53` | `cb52267b8e91a6d0434fe62a2c24bbf6958425ae6d264aaa1f753405bbb59ea1` |
| `[iifa-238]` | `e53dad96fe8404e449f2a2f02d2424f2d54d942dc62af8637cd5c14ea32e31fe`, the page as fetched on 2026-11-16, against which B9's and `IIFA-Q1`'s readings of it were checked; no saved copy yet, and one is saved with its hash before the package cites it | — |
| `[iifa-262]` | `fe37ac8e756b9be1de4d61e154fba2cda0f13d81e5ea7ac0dc34899303cf95c1` | `103bcc31f8076e432f970c3353d5b72cdf1f63593113dbf09b66bb772f56891b` |
| `[iifa-sessions]` | `091d1a5430744954b984b83179a7f20b200c9143bcd1aa2d710359ae64c791f2` | — |
| `[iifa-sessions-ar]` | `6242fa928ace2550074353477d58fcda3c573fa097f3bdc9d6ec222960ab4a7a` | `07d9f0f3a31c0726feee7926c5c15ccba9052f60a1d1fee5bfb1f2c9b3762dde` |

## `almaqased`

**The Almaqased Center's methodology for studying listed companies (Riyadh), its 2026 update.** Launch row 23, NEW.

- **Scope (the label printed at setup):** a Shariah research centre's yearly screen, applied by its publisher to one
  market: every joint-stock company and traded REIT on the Saudi main market and Nomu, banks excepted (¶1), with a
  published method and a published list. Nothing in the method limits it to Saudi companies, so applying it to another
  filer is the template's extension, not a route the text provides. Label: *a research centre's yearly screen (Saudi
  market); graded pure or mixed*.
- **Publisher, and who sets the screen:** the Almaqased Center for Economic Consultancy (Riyadh), a scholar-led
  consultancy centre, on its own study; no Shariah board is named. It follows *"فتاوى جمهور العلماء المعاصرين"* ("the
  fatwas of most contemporary scholars", ¶7).
- **Edition and package:** `edition: 2026-10`, *المنهجية في دراسة الشركات* (methodology for studying listed
  companies), its 2026 update, ¶1-25 (pp. 2-11) of its *2026 report on the statements published for 2025* (2026-10-22).
  `almaqased@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, `term_prefix: ALMQ` (nine open
  terms). The method is renewed with each yearly study, so a 2027 update is a `new-info` read (5d (ii)).
- **Current:** the centre's own list of its yearly studies, its list of editions, read 2026-11-15, links the 2026 report
  first and nothing later. Its undated methodology page still serves the 2025 update, one edition behind; the cover
  check watches it, and the list page for a 2027 report. The two updates hold the same ratios.

| Block | **`almaqased`** (NEW): Almaqased Center for Economic Consultancy (Riyadh; general supervisor Dr. Mohammed bin Saud Al-Osaimi), *المنهجية في دراسة الشركات* (methodology for studying listed companies), its 2026 update, published as ¶1-25 (pp. 2-11) of its *2026 report on the statements published for 2025* (dated 2026-10-22); `edition: 2026-10` [ALMQ][almq], [ALMQ-list][almq-list] F |
|---|---|
| Classes | four (¶14): **prohibited in activity**; **non-compliant** (borrowing and/or prohibited investment > 1/3 of total assets, and/or prohibited revenues > 5%); **mixed** (*"بنسبة لا تزيد على ثلث إجمالي الموجودات"*, at most one third, and prohibited revenues ≤ 5%); **pure** (*"لا تُظهر قوائمها المالية استثمارات ولا تمويلات محرمة"*, no prohibited investment or financing shown). The classes are *"رخصة … عند العلماء القائلين بها"*, a licence for the scholars who hold it (¶16). Verdict: pure `PASS`; non-compliant and prohibited-activity `FAIL`; mixed `BORDERLINE` (`ALMQ-Q1`); the class is printed on every line |
| B1 debt | borrowing "in a non-Shariah way" **≤ 1/3 of total assets** (mixed; > 1/3 non-compliant; none for pure), "and/or" with B2 (`ALMQ-Q2`). Year-end audited balances, no averaging. Financing worded as murabaha, tawarruq or ijara is out; an undivided or unexplained amount counts as conventional, by caution (¶11); finance from a shareholder is reduced by its stake (¶19). Leases open (`ALMQ-Q6`), derivative liabilities open (`ALMQ-Q5`) |
| B2 interest-bearing assets | "non-Shariah investments" **≤ 1/3 of total assets** (as B1): bonds, conventional deposits, and investment in prohibited activities (¶22), that is `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` and NEW `equity_investment_noncompliant` (by `ALMQ-Q7`). Islamic deposits, sukuk, non-earning current accounts, employee savings funds (¶20) and SAFE-form investments (¶21) out; an undivided cash line counted, by caution (`ALMQ-Q8`); derivative assets open (`ALMQ-Q5`) |
| B3 income | prohibited revenues **≤ 5% of total revenues** (*"إجمالي إيراداتها"*, `ALMQ-Q3`); interest counted; late-payment penalties, returns on prohibited investments, non-main prohibited activity; **50% of mixed conventional-and-Islamic deposit returns** reported as one sum (¶12); "commissions" that are fees for permissible work out (¶13); the 0.25% lines open (`ALMQ-Q4`); no majority test |
| B4 illiquid floor | — |
| B5 purification | the whole of prohibited income (late penalties, interest and commissions earned, deposit and account interest), plus **0.25%** of undisclosed "other" revenues, equity portfolios and derivatives' profits, plus **1% of the value** of prohibited investments, plus **current-account balances × half the prevailing interest rate** (¶22; bases `ALMQ-Q8`); ÷ shares, on the latest annual statements; covers the past and current year; a holder for less than a year owes `(shares × per-share amount × days held) ÷ 365` (¶23); given to charitable causes, not zakat or ṣadaqa (¶24). `label: purification`, `attribution: revenue_share` (per-share form; NEW fixed-rate base lines). Gains and a fund held: `N/A·NOT SOURCED` |
| B6 drift | no buffer; the class changes at the next yearly study (the list page: usually May or June); at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | **main activity** (¶8, ¶14), `primary_purpose` (`ALMQ-Q7`): conventional commercial banks (`act_banking_interest`); commercial insurance (`act_insurance_conventional`), cooperative insurance permissible (¶17). No other activity enumerated: the rest are reported unscreened on that axis (`ALMQ-Q7`). The state-treasury exemption (¶18) is not taken (`ALMQ-Q9`) |
| B8 counterparty | — |
| B9 conduct | — |
| B10 receivables + cash | — |
| B11 published list (optional) | the centre's yearly list (Saudi main market, Nomu and traded REITs; banks out): class and per-share purification amount, held by reference (the yearly PDF's URL, report year, sha256), matched by the exchange's company code, `max_age_days: 550`; it reaches no US filer |
| Data basis | the audited annual statements only (¶2-4); half-year statements to verify an item's nature only (¶3); earlier years where the current disclosure is vague (¶5); judged on preponderant belief, with caution (¶6). For a US filer: the latest 10-K |

**Open terms (`ALMQ`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `ALMQ-Q1` | Whether a **mixed** company passes. ¶16 records the classes as a licence "for the scholars who hold it" and states no verdict of its own. The centre's list page says the study helps investors seek pure companies and keep away from mixed ones | **pure `PASS`; non-compliant and prohibited-activity `FAIL`; mixed `BORDERLINE` (§C5).** Every line prints the class, as `ALMQ class: mixed (a licence per ¶16; the centre steers to pure)`. `revisable_if`: the centre states whether a mixed company may be held. A possible alternative: a setup question, `mixed: pass` or `mixed: fail`, the operator's own, as GPFG's halves are |
| `ALMQ-Q2` | "و/أو" (and/or) with one third (¶14): prohibited borrowing and prohibited investment each ≤ 1/3 of total assets, or their sum | both readings, decided only where both agree. The sum is the stricter reading, so a company with each part ≤ 1/3 and the sum > 1/3 is `BORDERLINE` |
| `ALMQ-Q3` | B3's denominator, "إجمالي إيراداتها" (total revenues) | total revenue, and total revenue plus other income (finance income included), decided only where both agree (as `FTSEIR-Q1`) |
| `ALMQ-Q4` | whether the lines B5 purifies at 0.25% (undisclosed "other" revenue, equity-portfolio income, derivatives' profits) count as prohibited revenue in B3 | B3 computed with and without them, decided only where both agree |
| `ALMQ-Q5` | derivatives: studied "unless stated Islamic" (¶7, ¶10), while ¶14 names only borrowing, investment and revenue | B1 with and without derivative liabilities, and B2 with and without derivative assets, each at balance-sheet fair value, decided only where both agree; a derivative the filing calls Islamic is out |
| `ALMQ-Q6` | leases. ¶11 counts a financing worded as ijara as Shariah-compliant; the 2025 update named the finance lease, *الإيجار التمويلي*. Is a conventional filer's lease liability ijara? | B1 with and without `finance_lease`, `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`) |
| `ALMQ-Q7` | B7. "Main activity" (¶8, ¶14) is undefined, and the prohibited activities are not listed beyond conventional commercial banks (¶14) and commercial insurance (¶17). The same list decides B2's "investment in prohibited activities" | core §3.1's rule for `primary_purpose`: both readings (the largest reported segment; more than half of revenue), decided only where both agree, for `act_banking_interest` and `act_insurance_conventional`. **Every other activity is reported unscreened on that axis** (§C5's default, as `SPSH-Q6`). In B2, holdings in companies whose main activity is one of the two count; any other holding in an equity whose activity the filing shows as prohibited is an open line, printed `OPEN` |
| `ALMQ-Q8` | B5's bases: "the prevailing interest rate" (which rate, over what period); the current-account balance (year-end or average); the base of the 0.25% on equity portfolios (value or income); and an undivided cash line in a US filing | year-end balances from the annual statements. **Rate:** the average over the fiscal year of the central bank's policy rate for the statements' currency (for US dollars, the effective federal funds rate), printed with its source. **Portfolio base:** the year-end carrying value, as ¶22's 1% line is "of their value". **Undivided cash:** counted as conventional deposits, at 1% and in B2, by ¶11's caution. Every amount is labelled `interim` |
| `ALMQ-Q9` | the public-sector exemption (¶18): ¶14's classes need not apply to a company majority-owned by the state treasury (*بيت المال*); no standard exists yet | not taken: the classes run on every company. One that would pass only through the exemption is `BORDERLINE` (as `SPSH-Q4`). It almost never reaches a US filer |

- **`almaqased`: a scholar-led centre's yearly screen of the Saudi market, read from its 2026 update.**
  - The Almaqased Center studies every Saudi-listed company and traded REIT each year, banks excepted, from the audited
    annual statements. It publishes its methodology and a list giving each company's class and per-share purification
    amount.
  - The centre's undated methodology page still serves the 2025 update. Its own list of yearly studies, read 2026-11-15,
    links the 2026 report first, whose preface is the 2026 update. So the 2026 update is the current edition, and the
    cover check watches the page to catch up. The two updates hold the same ratios.
  - Against the held sets, its one third of total assets is inclusive where `ftse-yasaar`, `psx-meezan` and
    `sc-malaysia-sac` are strict. Its B2 counts investment in prohibited activities and leaves out non-earning current
    accounts. Its "and/or" may join B1 and B2 (`ALMQ-Q2`). It grades a pass as pure or mixed, and purifies by fixed
    rates on balances. So it is a screen of its own.
  - Its activity list names only conventional banking and commercial insurance (`ALMQ-Q7`). A verdict under it is the
    tool's reading of the published method, never the centre's classification.

**Source lines** (F, read 2026-11-15):

[almq]: https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf
[almq-list]: https://almaqased.net/cleansing-calculator/%d9%82%d9%88%d8%a7%d8%a6%d9%85-%d8%a7%d9%84%d8%aa%d8%ad%d9%84%d9%8a%d9%84-%d8%a7%d9%84%d9%85%d8%a7%d9%84%d9%8a-%d9%84%d9%84%d8%b4%d8%b1%d9%83%d8%a7%d8%aa/
[almq-web]: https://almaqased.net/cleansing-calculator/%d8%a7%d9%84%d9%85%d9%86%d9%87%d8%ac%d9%8a%d8%a9-%d9%81%d9%8a-%d8%af%d8%b1%d8%a7%d8%b3%d8%a9-%d8%a7%d9%84%d8%b4%d8%b1%d9%83%d8%a7%d8%aa/
[almq-2025]: https://almaqased.net/wp-content/uploads/2025/08/%D8%AA%D9%82%D8%B1%D9%8A%D8%B1-%D8%B9%D8%A7%D9%85-2024-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D8%B5%D8%AF.pdf

| Key | sha256 of the text served | What it is |
|---|---|---|
| `[almq]` | `e05d66f8bc5a3251707d2da570e6f25310e488f65a872e3fa78a2928ee828842` | the 2026 report; the methodology on pp. 2-11 |
| `[almq-list]` | `17e998af3615c9a132f24c7e80a08348d3fd7946b635991eb8c8a788a347c81f` | the centre's list of yearly studies, its list of editions |
| `[almq-web]` | `32cf172ea95b010c9c32ab0c4796d52b66d5fc60bc08a77561b38033cdb9c8f8` | the undated methodology page, still the 2025 update (the previous edition, watched) |
| `[almq-2025]` | `e4195a95d9b8ebabd06f196f1a47894ff220349e798ba83a081fd468fa1d2da0` | the 2025 update in its report |

The package's `citations.json` quotes the Arabic of `[almq]`, with comma placement as on the page images.

## `alrajhi-capital`

**Al Rajhi Capital's Shariah Board, *Shariah guidelines for trading and investment in stocks* (Saudi Arabia).** Launch
row 24, NEW.

- **Scope (the label printed at setup):** a Shariah board's screen, market-wide: a brokerage's Shariah Board, whose
  product controls bind the firm's local and international brokerage, funds and portfolios to it (nos. 1, 2, 5); its
  quarterly list covers Saudi-listed securities only and is not built. Label: *a brokerage board's screen (Saudi)*.
- **Publisher, and who sets the screen:** Al Rajhi Capital's Shariah Board; its resolutions bind the company, and no
  product issues without its approval (the Shariah policy panel, [ALRC-SG][alrc-sg] F).
- **Edition and package:** `edition: page-2026-11-15+pc6-2022-08`: the Arabic page as served on 2026-11-15 (undated;
  its list is for Q2 2026), with product control no. 6, *Mechanism for calculating the prohibited element* (2022-08),
  for B5. `alrajhi-capital@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, `term_prefix:
  ALRC` (eleven open terms).
- **Current:** at its undated link: the page names no edition and the site lists none. The Shariah Group page, read
  with its three panels open on 2026-11-15, dates nothing, and the board's resolutions nos. (1) and (2) are cited with
  no date. The guidelines block, re-read the same day, is the morning's text word for word.

| Block | **`alrajhi-capital`** (NEW): Al Rajhi Capital's Shariah Board, *Shariah guidelines for trading and investment in stocks* (الضوابط الشرعية للتداول والاستثمار في الأسهم), the Arabic page as served on 2026-11-15 (undated; its list is for Q2 2026), with product control no. 6, *Mechanism for calculating the prohibited element* (2022-08), for B5; `edition: page-2026-11-15+pc6-2022-08` [ALRC][alrc-ar], [ALRC-EN][alrc-en], [ALRC-PC6][alrc-pc6] F |
|---|---|
| B1 debt | *(as the page stood on 2026-11-15; it changed by 2026-12-21, and the package follows the new text)* the total amount borrowed at interest, long- or short-term, **≤ 33% of total market value**, *"unless it is less than enterprise value (EV)"* (`ALRC-Q2`: EV undefined; market value alone, the larger of market value and EV, and any borrowing failing where market value is below EV, decided only where all agree); no window stated (`ALRC-Q3`: spot and the latest calendar quarter's average); lines open (`ALRC-Q4`, as `SPSH-Q1`), Islamic financing and sukuk out. The English page's book-value fallback is not applied: a company only it would fail is `BORDERLINE` (`ALRC-Q1`). Product control no. 6's 30% of a quarterly average, unless below book value, is computed beside it (`ALRC-Q11`). Interest-based borrowing is *"forbidden whatever its amount"*, a note |
| B2 interest-bearing assets | **—** (`status: absent`): the conditions list has no deposits or securities ratio; interest-bearing deposits reach the screen through their income, in B3 |
| B3 income | revenue from any prohibited element (interest-bearing investment, a prohibited dealing, ownership of something prohibited, or otherwise) **≤ 5% of the company's total revenue**; **interest counted**; unexplained income in and out (`ALRC-Q5`); no majority test |
| B4 illiquid floor | — |
| B5 purification | owed by whoever holds the shares when the final statements (quarterly or annual) are issued, dividend or not, investing or trading; not owed by a holder who sold before; amount = the company's prohibited earnings ÷ its shares × the shares held (no. 6, items 6.1-6.2); the period per statement open (`ALRC-Q9`: both readings, the larger owed); gains not in the base. A fund held: the publisher's own funds' managers purify (no. 1); otherwise `N/A·NOT SOURCED`. `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer; on a breach, sell *"as soon as possible, and preferably within 90 days"* of the change (`ALRC-Q8`: from the filing that first shows it); at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | "such as" (an open list, `ALRC-Q6`): alcohol; tobacco; pork; gambling; interest-based banks; licentiousness and obscene films (`ALRC-Q7`); investment funds in interest-bearing bonds (NEW, proposed `act_bond_fund_conventional`); companies specialised in trading debts (NEW, proposed `act_debt_trading`). Test: the company's purposes and activities, `primary_purpose` (`ALRC-Q6`, `OJK-Q2`'s two readings); revenue below that line goes to B3. **Weapons, defence and conventional insurance are not named** |
| B8 counterparty | — |
| B9 conduct | — for an investor; two notes, never values: the need rule (`ALRC-Q10`) and no part in founding a company whose activity is tied to prohibited dealings |
| B10 receivables + cash | — |
| B11 published list (optional) | the publisher's quarterly list of Saudi-listed securities, by exchange symbol; not built at launch (a US filer is never on it) |
| Data basis | the latest issued statements, **annual, quarterly or monthly, audited or not**; for a US filer, the later of the latest 10-K and 10-Q; review calendar not stated |

**Open terms (`ALRC`, NEW),** each with its interim ("decided only where both agree" means `PASS` or
`FAIL` when every reading gives it, and `BORDERLINE` otherwise):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `ALRC-Q1` | **Which language governs.** No text says. The English page differs on four points: (a) B1 reads "% 33 of the company's total market value of assets", and its fallback is *"If the company's market value drops below its book value, any borrowing is deemed impermissible regardless of amount"*, not EV; (b) B3 is over "total earnings" and adds "undisclosed activities"; (c) B6 counts from "confirming the change"; (d) type two closes with "or those primarily involved in debt-related businesses" | **The Arabic page governs.** It is the board's language, and the undated link serves it by default. The English follows the current Arabic in every other sentence (deposits, suspicious earnings, "ideally within 90 days", a duty-only B5), so its book-value clause is its rendering of today's fallback, read as `ALRC-Q2` (iii). A company that fails only on the English B1 reading (market value below book value, with any interest-bearing borrowing) is `BORDERLINE (ALRC-Q1)`, never `FAIL`. Points (b)-(d) are recorded as differences of wording, and the Arabic is followed |
| `ALRC-Q2` | **EV, and what "unless it is less than EV" does.** The subject of *تقل* is the market value (feminine, the nearest noun), so the fallback fires when market value < EV, that is, whenever debt exceeds cash. EV's lines are not given | **EV** = market capitalization + B1's interest-bearing debt + preferred equity + noncontrolling interest − cash and cash equivalents, at the market value's date, each line with its E-id. **Three readings:** (i) the denominator is market value alone; (ii) it is the larger of market value and EV; (iii) where market value is below EV, any interest-bearing borrowing fails (the English page's structure for the same clause). Decided only where all agree: `PASS` only at debt ≤ 33% of market value with market value ≥ EV (or no interest-bearing debt); `FAIL` at debt above 33% of the larger of market value and EV; `BORDERLINE` otherwise. (With no cash, reading (ii) passes debt up to 49.2% of market cap) |
| `ALRC-Q3` | **The market value's date or window.** The page states none. The 2021 and 2022 texts took *"the average of its value for each quarter of the year"* | the market cap at the run's price date, and its average over the latest completed calendar quarter (daily closes), decided only where both agree |
| `ALRC-Q4` | **B1's lines:** "the total amount borrowed at interest, long-term or short-term loan" | as `SPSH-Q1`: count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree; `islamic_financing` and `sukuk_issued` out |
| `ALRC-Q5` | **"Suspicious or unclear profits"** (B3), which must be identified, with no method. The 2021 and 2022 texts: where revenue is undisclosed, *"the side of caution is observed"* | an income line the filing does not explain (other income with no breakdown) is computed in and out of B3's numerator, decided only where both agree |
| `ALRC-Q6` | **B7's test**, "purposes and activities" (*أغراض*, a company's stated objects, which a US charter's "any lawful purpose" cannot settle), and **the open class of "such as"** | `test: primary_purpose`, the closest word; the English page says "permissible core activities" and "primarily involved". Two readings, as `OJK-Q2`'s: (a) fails where a reported segment or a described line of business is an excluded activity; (b) fails only where that activity is the largest segment. Decided only where both agree. Revenue below that line goes to B3 either way. An activity the vocabulary marks non-compliant under no listed name is treated per §C5, as `ftse-yasaar`'s non-exhaustive list is |
| `ALRC-Q7` | **"Companies of *mujūn* (licentiousness) and obscene films"**: its reach. The English renders it "illicit media" | `act_adult_entertainment` counted; `act_music` and `act_cinema_film` computed in and out, decided only where both agree |
| `ALRC-Q8` | **B6's "date of change"** | the filing date of the statement that first shows the breach; for a breach of B1 driven by market value, the first price date on which it fails. The line prints `SELL: as soon as possible, preferably by <date + 90 days>`; the 90 days are a preference, never a deadline |
| `ALRC-Q9` | **B5's period.** A holder owes at the issue of each final statement, "quarterly or annual". Is the annual statement's base the whole year (which counts the first three quarters twice for a holder who held throughout), or only the quarter not yet counted? | both computed, the larger owed, both printed (the house rule for a B5 term, as `SPSH-Q3`'s and `FTSEY-Q1`'s): (A) each statement's whole-period prohibited revenue; (B) each quarter once, the 10-K bringing the year less the three 10-Q quarters |
| `ALRC-Q10` | **The need rule** (B9 note): no test is given for "need", or for when riba-avoiding companies "fill" it | a note, never a value (as `OJK-Q6` and FCNA's qualitative line are). It is printed at setup and once in each run under the set: `alrajhi-capital: permitted only where needed; prefer companies that avoid riba (ALRC-Q10, not tested)` |
| `ALRC-Q11` | **Product control no. 6** (CreationDate 2022-08-25), still linked, undated, from the current Shariah Group page, states B1 as ≤ 30% of total market value *"ما لم تقل عن القيمة الدفترية"* ("unless it is less than book value"), the market value taken *"من متوسط قيمتها لكل ربع"* ("from the average of its value for each quarter"). Neither text says which governs; the page's being later is read from its content, not from a date | computed beside the page's rule: ≤ 30% of the latest completed calendar quarter's average market value, its book-value proviso read as `ALRC-Q2`'s three readings with book value in place of EV, decided only where all agree. A verdict on which the page and no. 6 differ is `BORDERLINE (ALRC-Q11)` |

**Worked readings of B1** (invented instruments; all amounts in one currency):

| Instrument | Market cap | Interest-bearing debt | Cash | EV | Debt ÷ market cap | Debt ÷ larger of market cap and EV | Verdict |
|---|---|---|---|---|---|---|---|
| `EX-ALRC1` | 1,000 | 400 | 50 | 1,350 | 40.0% | 29.6% | `BORDERLINE (ALRC-Q2)`: (i) and (iii) fail, (ii) passes |
| `EX-ALRC2` | 1,000 | 300 | 400 | 900 | 30.0% | 30.0% (EV < market cap) | `PASS` |
| `EX-ALRC3` | 1,000 | 600 | 0 | 1,600 | 60.0% | 37.5% | `FAIL` |
| `EX-ALRC4` (book equity 1,000) | 800 | 100 | 50 | 850 | 12.5% | 11.8% (EV 850 > 800) | `BORDERLINE (ALRC-Q1, ALRC-Q2)`: readings (i) and (ii) pass; (iii) fails, market value 800 being below EV 850, and so does the English book-value clause |

`EX-ALRC2` passes `alrajhi-capital` at 30.0% (and no. 6's 30%, which is `≤`, `ALRC-Q11`), and fails `fcna` (< 30% of
market value) and `dic-screen` (< 30%) on B1, and on B2 as well where its cash, 40% of market cap, is interest-earning
(DIC presumes a silent filing so).

- **`alrajhi-capital`: an Islamic bank's brokerage's board screen, shown current at its undated page.**
  - Al Rajhi Capital's Shariah Board states the whole screen on one page, with its quarterly list of Saudi-listed
    securities beneath. Its product controls bind the firm's local and international brokerage, funds and portfolios to
    it (nos. 1, 2, 5) [ALRC-PC1][alrc-pc1], [ALRC-PC2][alrc-pc2], [ALRC-PC5][alrc-pc5] F.
  - The page names no edition and the site lists none, so it is current at the undated link. Its Shariah Group page,
    read with its policy, board-members and Shariah-management panels open (2026-11-15), dates nothing
    either: the policy, and the board's resolutions nos. 1 and 2 that it cites, carry no date [ALRC-SG][alrc-sg] F. Two
    publisher texts differ from it:
    - **product control no. 6 (2022)** still restates the earlier screen: 30% of a quarterly-average market value,
      unless below book value;
    - **the English page** renders the fallback as market value below book value, any borrowing then barred.

    The package follows the Arabic page and computes no. 6's rule beside it: a verdict on which they differ is
    `BORDERLINE` (`ALRC-Q11`), as is one that only the English reading would change (`ALRC-Q1`). The cover check watches
    all three.
  - It is a screen of its own:
    - **B1:** debt against market value, with an enterprise-value fallback that the text leaves undefined (`ALRC-Q2`).
      Read as the larger of the two, it passes a company with no cash at debt up to about 49% of market cap.
    - **B2:** no interest-bearing-assets test.
    - **B5:** purification owed by the holder at the issue of each final statement.
    - **Data basis:** statements of any period, audited or not.
  - A verdict under it is the tool's reading of the published guidelines, never the board's list.

**Source lines** (F, read 2026-11-15):

[alrc-ar]: https://alrajhi-capital.sa/shariah-group/about-us-guidelines
[alrc-en]: https://alrajhi-capital.sa/en/about%20us/shariah%20group/about%20us%20guidelines
[alrc-sg]: https://alrajhi-capital.sa/ar/about-us/Shariah-Group
[alrc-pc6]: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/6-The-Mechanism-for-Calculating-The-Prohibited-Income-AR.pdf
[alrc-pc5]: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/5-Local-and-International-Brokerage-of-Securities-AR.pdf
[alrc-pc2]: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/2-Discretionary-Portfolios-AR.pdf
[alrc-pc1]: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/1-Investment-Funds-AR.pdf
[alrc-2021]: https://alrajhi-capital.com/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Arabic/Mechanism-for-disposing-of-the-illicit-element-AR.pdf

| Key | sha256 of the text served |
|---|---|
| `[alrc-ar]` | `29865a1428663af4d08efec6641e8492b4fd6ace177d2f2096d0ff46c81bed2b` (the Arabic page as served); the same day's re-read, the same guidelines block: `6dfe0c641af31881b6503d62d34d0cd78e8c42c2e0952faa984831f115f3e76c`, the sha256 of the page HTML as fetched in the browser tab, and `47b2375599c09c1b53510bb4b584671350600f8899995ba1f3364c4fdb3a245e`, of its saved text |
| `[alrc-en]` | `6d1679ef9f9cbc8db2856badc0c2372dbad7a5707a2370d6c6da0dc4e835e3f9` |
| `[alrc-sg]` | `218ecf733270330dbc28cd8618d8c47457ccc52199d948f8fc450af14496dd8a`, the sha256 of the page HTML as fetched in the browser tab (the earlier extraction gave no page bytes); its saved text, with the three panels opened, `b73dbcbee63e4bfe9c37b64fc933452920fa85ae8c373f506c3db9c50354bc7e` |
| `[alrc-pc6]` | `5428144953e1d3026b6627beed572b05d8bc8608d84196edc50cdae30cd1aacc` |
| `[alrc-pc5]` | `80070ac42650069078720342f9fdb07e8948414754ca8f1812c0a4768957de56` |
| `[alrc-pc2]` | `8610219cc41ccaa8482c185e8ddfdf479ba9bb1a06e41f771f15d83afabac103` |
| `[alrc-pc1]` | `9a2d9e694f81f3c6631ed50f0a9fc185a4c297cf3bbb68c5fa9a78f9c65d33bc` |
| `[alrc-2021]` | `ed10be8cfdcec1d41e83e624d968c7924fda4adf7ba39cc9fb1ad91cb8ec328c` |

(Re-read on 2026-11-15: the guidelines block is the same text, and the Shariah Group page was read with its panels
open.)

## `kib-shares`

**Kuwait International Bank's Fatwa and Shariah Supervisory Board, Resolution 2011/05, *Controls for investing in
compliant shares* (Kuwait).** Launch row 25, NEW.

- **Scope (the label printed at setup):** a Shariah board's screen and a thin configuration of a held set: one bank's
  board, for the bank's own share investments, worded as a general ruling anyone can apply from audited statements; in
  structure AAOIFI SS-21's clauses 3/4/1-3/4/6 at 33%, with no illiquid floor. Not market-wide and not an index's rule.
  Label: *a bank board's screen (Kuwait)*.
- **Publisher, and who sets the screen:** Kuwait International Bank (KIB), its Fatwa and Shariah Supervisory Board; the
  resolution binds the bank's own investment department, and its specialist office's periodic list is unpublished.
- **Edition and package:** `edition: 2024-06`: Resolution 2011/05, with Resolution 2014/15 (the index route), in the
  board's fatwa book, second edition (June 2024). `kib-shares@0.1.0`, `framework: religious`, `authority: publisher`,
  `status: active`, `term_prefix: KIB` (eight open terms).
- **Current:** by the test used for `usccb-sri`: KIB's home, About, Corporate Governance and English pages, read
  2026-11-15, each link this edition and no other. Inside the booklet a 2018 resolution applies 2011/05 again, and
  nothing amends it. A resolution after June 2024 would not appear in this edition, and KIB posts no list of single
  resolutions: the cover check re-reads the home and About pages.

| Block | **`kib-shares`** (NEW): Kuwait International Bank (KIB), Fatwa and Shariah Supervisory Board, Resolution 2011/05, *Controls for investing in compliant shares*, with Resolution 2014/15 (the index route), in the board's fatwa book, second edition (June 2024); `edition: 2024-06` [KIB][kib], [KIB-about][kib-about], [KIB-home][kib-home] F |
|---|---|
| B1 debt | the total amount borrowed at riba, long- or short-term, **< 33%** ("must not reach") of **the market value of all the company's shares**; no averaging, the market cap's date open (`KIB-Q1`); lines beyond loans open (`KIB-Q2`); Islamic financing and sukuk out (2011/05 (2)) |
| B2 interest-bearing assets | the total amount deposited at riba, any term, **< 33%** of the same market value; deposits only or every interest-bearing asset open (`KIB-Q3`); non-earning cash out; a silent filing's deposits counted (T4) (2011/05 (3)) |
| B3 income | revenue from a prohibited element, from practising a prohibited activity or owning a prohibited thing, **≤ 5%** of **the company's total revenues** (the denominator open, `KIB-Q4`); **interest counted**; undisclosed revenue estimated with caution (`KIB-Q5`); no majority test (2011/05 (4)) |
| B4 illiquid floor | — (`status: absent`: the conditions are a closed list with no floor; SS-21's 3/19 not adopted) |
| B5 purification | the share's portion of the prohibited revenue mixed into its returns, set aside to the bank's charity fund and spent on charitable causes (2011/05 (6); the fund's policy, 2014/07); timing and gains open (`KIB-Q6`: owe the larger of prohibited revenue per share × shares held, by days held, and dividends × the B3 share; gains `OPEN`). `label: purification`, `attribution: revenue_share`. A fund held: `N/A·NOT SOURCED` |
| B6 drift | no buffer stated; at purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | the basic activity permissible, `primary_purpose`, undefined, and an articles test (the articles must not state riba dealing or prohibited goods among the objectives) (2011/05 preamble, (1)); named: riba-based dealing, pork, "and the like"; the board names conventional banks and conventional insurers as unlawful in basic activity (2005/98 (2)); the rest open (`KIB-Q7`) |
| B8 counterparty | — |
| B9 conduct | — (no investor-conduct rule in the share resolutions) |
| B10 receivables + cash | — |
| B11 published list | — (the specialist office's periodic list, 2011/05 (7), is unnamed and unpublished) |
| Data basis | the latest audited balance sheet or financial position (2011/05 (5)): for a US filer, the latest 10-K, never an unaudited 10-Q; B3 from the same audited fiscal year |
| Index route | 2014/15 permits shares subject to Islamic indices approved by Shariah boards that issue periodic certificates (MSCI Islamic and Dow Jones Islamic named): not applied, printed as information (`KIB-Q8`) |

**Open terms (`KIB`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `KIB-Q1` | the market cap's date (B1, B2). The text gives no window and no measurement date; its data basis (2011/05 (5)) dates the balance sheet only | market cap at the balance-sheet date of the latest audited statements, and at the run's price date. Each is computed, and the test is decided only where both agree (as `FCNA-Q1` and `SECLK-Q5`); otherwise `BORDERLINE` |
| `KIB-Q2` | B1's lines beyond "loans, long or short term": bonds and notes issued at interest, convertibles, leases, preference shares issued | count `loans`, `bonds` (interest-bearing, issued) and `convertibles`, all borrowing at riba. Compute with and without `finance_lease`, `operating_lease`, `lease_unspecified` and `preference_shares_issued`, decided only where both agree (as `SPSH-Q1`). `islamic_financing` and `sukuk_issued` are out |
| `KIB-Q3` | B2's numerator, "the amount deposited at riba": deposits only, or every interest-bearing asset | two readings: (a) `deposits_interest_bearing` only, the text's word; (b) adding `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` and `loans_and_notes_receivable`. Decided only where both agree. `cash_non_earning`, `deposits_islamic` and `equity_securities` are out in both. The silent-filing default applies to both (a deposit not called non-interest-bearing or Islamic counts, T4) |
| `KIB-Q4` | B3's denominator, *إجمالي إيرادات الشركة* ("the company's total revenues") | total revenue, and total revenue plus other income (interest included), decided only where both agree (as `FTSEIR-Q1` and `SECLK-Q4`) |
| `KIB-Q5` | B3's undisclosed revenue: "effort is made to know it, with caution" | where a filing does not split a line or segment that contains prohibited revenue, count the whole line (the cautious bound) and print it `OPEN`, never zero without saying so. A company that fails only on that bound is `BORDERLINE`, never `PASS` or `FAIL` (as `OJK-Q4`) |
| `KIB-Q6` | B5's timing and base beyond "the share's portion": when it is owed, and whether "returns" (*عوائد*) reach capital gains | owe the larger of (a) the company's prohibited revenue per share × shares held, for each audited financial period during which the shares were held, pro rata by days held; and (b) dividends received × the company's own B3 share. The larger is owed as `FTSEY-Q1` and `SECLK-Q7` owe theirs; B5 is never filled from another set. Gains: print "purification of gains not settled (KIB 2011/05)", the amount `OPEN`, never zero. The destination: charitable causes, never to the holder's benefit (2014/07) |
| `KIB-Q7` | B7's list ("prohibited things like pork and the like") and its test ("the basic activity is permissible") | **Test:** core §3.1's rule for an undefined `primary_purpose`: compute both readings (the largest revenue segment; more than half of revenue), decided only where both agree. Revenue below that line counts in B3. **Counted:** `act_banking_interest` (riba dealing, named; conventional banks, 2005/98 (2)), `act_insurance_conventional` (2005/98 (2)), `act_pork` (named), and the prohibitions "and the like" plainly reaches: `act_alcohol`, `act_gambling`, `act_adult_entertainment`. **Computed in and out, decided only where both agree:** `act_tobacco`, `act_music`, `act_cinema_film`, the weapons ids. Music leans in: in 2023/22 the board barred song-app subscriptions as rewards for "a doubt" of Shariah non-compliance and for reputational risk, but that is a product ruling, not a screen. Anything else per §C5, as `ftse-yasaar`'s non-exhaustive list is. **The articles test:** a separate check that fails only where the company's charter or objects clause, as filed, names riba-based dealing or a prohibited good as an objective. A US charter's "any lawful business" passes it |
| `KIB-Q8` | 2014/15's index route: whether, for an investor screening by 2011/05, a share "subject to" an approved Islamic index passes whatever its own ratios; and what "the AAOIFI index" is | not applied. The verdict is 2011/05's. Where a company fails `kib-shares` but passes an enabled `msci-islamic-m` or `djim`, the line prints as information that KIB's board also accepts shares subject to an approved Islamic index (2014/15), never turning a `FAIL` into a `PASS`. The tool's verdict under another set is not the index's certificate. "The AAOIFI index" is not identified, so nothing is printed for it |

- **`kib-shares`: a bank Shariah board's published screen, shown current by the publisher's own pages.**
  - Kuwait International Bank's Fatwa and Shariah Supervisory Board set it in Resolution 2011/05, for the bank's own
    share investments, and worded it as a general ruling. It is AAOIFI SS-21's clauses 3/4/1-3/4/6 at 33%:
    - debt and interest-bearing deposits each < 33% of the market value of all the company's shares, with no window;
    - prohibited revenue ≤ 5% of total revenues;
    - no illiquid floor;
    - the prohibited revenue per share given to the bank's charity fund.
  - The board's fatwa book, second edition (June 2024), carries it. KIB's home, About, Corporate Governance and English
    pages, read 2026-11-15, each link that edition and no other, the test used for `usccb-sri`. Within the book a 2018
    resolution applies it again, and nothing amends it.
  - One company can pass it and fail `aaoifi-ss21`, `fcna` or `dic-screen` (debt between 30% and 33% of market cap), or
    fail it and pass the total-assets sets.
  - A verdict under it is the tool's reading of the resolution, never the bank's list: the specialist office's list and
    the index certificates of Resolution 2014/15 are not reproduced.

**Source lines** (F, read 2026-11-15):

[kib]: https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf
[kib-home]: https://www.kib.com.kw/home/Personal.html
[kib-about]: https://www.kib.com.kw/home/Personal/about-us.html
[kib-gov]: https://www.kib.com.kw/home/Personal/about-us/Corporate-Governance.html
[kib-en]: https://www.kib.com.kw/en/home/Personal.html

| Key | sha256 of the text served |
|---|---|
| `[kib]` | `083b7f578e0b140494421e0e479ec522266bb121a30ad2d7bc5cb9c05fc9bca2` |
| `[kib-home]` | `97624b00d8e8adecd34c2eefff0d552eb7ff502551ddb53519ad11e76ba9b22c` |
| `[kib-about]` | `aff8c49f93abbe211b270261546cba3104f9a07aabeccfac6cb18a9b531efe98` |
| `[kib-gov]` | `1e4e92a034786e6256b868951c6e616612ce02d42077a12e991ec10637b83757` |
| `[kib-en]` | `4d505a07fb8ca44e9b6037ff0b96768929828be976b66a5dc2fcf6df21bff544` |

`[kib]` is a text PDF in Arabic presentation forms, so the package's `citations.json` records the page image as the
source of each quote: PDF p. 59 for 2011/05, p. 60 for 2014/15 and 2018/12, p. 50 for 2005/98, p. 68 for 2014/07.

## `cham-bank-shares`

- **Scope (label):** a Shariah board's screen: one Islamic bank's Sharia Supervisory Board (Syria), its controls for the
  bank's own investments in commercial companies' shares, published as board resolutions; a thin configuration of held
  sets (`fcna`'s ratio values, `aaoifi-ss21`'s purification), with a breach rule and a B7 test of its own. Its in-year
  check reads the Damascus Securities Exchange's Islamic index, which lists DSE companies only: a publisher's scope limit,
  printed `not applicable` for any other company (`CHAM-Q5`).
- **Package:** `cham-bank-shares@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`; `edition:
  undated@sha256:baa632c2` (the text states no date, number or meeting; the PDF was created 2026-02-18); term prefix
  `CHAM` (nine open terms); launch row 26; label at setup: "a bank board's screen (Syria)".
- **Current:** the bank's own resolutions page links the shares PDF, undated, at a link that names no edition, and it
  served the same bytes at two fetches on 2026-11-15 [CHAM-RES][cham-res] F. The page lists one file per subject and no
  editions. The cover check re-fetches the link; a changed hash is a new edition, read in full before it ships (core §3.3,
  5d (ii)).

| Block | **`cham-bank-shares`**: Cham Bank (Syria), Sharia Supervisory Board, *Resolutions of the Sharia Supervisory Board: shares* (3 pp, undated; PDF created 2026-02-18), linked undated from the bank's resolutions page [CHAM-SH][cham-shares], [CHAM-RES][cham-res] F; read against the bank's transcription [CHAM-T][cham-t] F; `edition: undated@sha256:baa632c2` |
|---|---|
| B1 debt | **< 30%** (*"ألا يبلغ"*, must not reach) of the **market value of the company's total shares**; the total borrowed at interest, long- or short-term (`loans`, `bonds`, `convertibles`; Islamic financing and sukuk out); `hybrid` and leases open, `CHAM-Q2` (computed with and without, decided where both agree); no averaging; window and date undefined, open, `CHAM-Q1` (as `FCNA-Q1`'s interim) (p1, control 2) |
| B2 interest-bearing assets | **< 30%** of the same; the total deposited at interest, of any term (`deposits_interest_bearing`), non-earning cash out; unsplit cash and interest-bearing securities held open, `CHAM-Q3` (computed in and out, decided where both agree); a deposit at interest *"حرام مهما كان مبلغه"* (prohibited whatever its amount) (p1, control 3) |
| B3 income | **≤ 5%** (*"ألا يتجاوز"*) of the company's **total revenues**; revenue from a prohibited activity or from owning a prohibited thing, **interest counted** (p2 names interest as prohibited revenue); undisclosed revenue estimated with caution; whether other income is in the denominator open, `CHAM-Q4` (both readings, decided where both agree); no majority test (p1, control 4) |
| B4 illiquid floor | — (the four controls are the list; no floor, no par rule). `applies_to: islamic_bank` (NEW, proposed): an Islamic bank's shares trade at any agreed price once "part" of its capital is in tangible assets and usufructs, `CHAM-Q9` (p1, second fatwa) |
| B5 purification | owed by whoever owns the shares **at the end of the financial period**, investor or trader, on issue of the final statements (quarterly, annual or other); the company's total prohibited revenue, interest included, ÷ its shares × shares held, whether or not profits are distributed, profit or loss; gains out; not used in any way, recorded in a charity account. A fund held: `N/A·NOT SOURCED`. `label: purification`, `attribution: revenue_share` (p2) |
| B6 drift and grace | no buffer; a control breached while held: liquidate at once, a delay excused for necessity or need, `CHAM-Q8` (due at once; the delay recorded and its days printed); the drift sale owes the operating returns' prohibited share, **never the capital gain**; a fail at purchase: `N/A·NOT SOURCED` (new investments go to the board for prior approval) (p3) |
| B7 activities | test `stated_objective` (NEW, proposed): the articles of association must not state as an objective dealing in interest (`act_banking_interest`) or in prohibited things like pork (`act_pork`) "and the like", `CHAM-Q6` (others printed `OPEN`); for "commercial companies (mixed activities)", `CHAM-Q7` (B3 decides); weapons and defence not named, so not excluded; `entity_scope`: the issuer's own articles (p1, control 1; p2) |
| B8 counterparty | `N/A·NOT SOURCED` |
| B9 conduct | `N/A·NOT SOURCED` (margin, short selling, lending, share class, derivatives); notes: murabaha financing of share purchases after the bank owns them; the bank's broker avoids illegitimate speculation, gambling-like risk and sham trades (p1) |
| B10 receivables + cash | — |
| B11 published list | — (the bank's in-year check reads the DSE's Islamic index, DIX, whose published criteria are SS-21 §3/4/1-3/4/5, this set's controls 1-4 with *"اخر ميزانية أو مركز مالي مدقق"* as its data basis, plus an annual volume floor of 15,000 shares [DSE-DIX][dse-dix] F; it lists DSE companies only) |
| Data basis | an annual study, which statements open, `CHAM-Q5` (the latest annual audited statements); in-year, the DSE Islamic index, printed `not applicable` outside the DSE (p2) |

**Why it is a set of its own.** The four controls are AAOIFI SS-21 3/4/1-3/4/4, and its purification is 3/4/6, in the
board's Arabic. The text states no counterpart to 3/17-3/20 (so no illiquid floor), to 3/5-3/16 (margin, short sale,
lending, salam, futures, options, swaps and renting of shares among them), or to 3/4/6/3, 3/4/6/6 and 3/4/7. Its breach
rule is its own: sell at once, keep the gain. Its ratio blocks equal `fcna`'s as held, and its purification is
`aaoifi-ss21`'s. No held policy reproduces that combination, since B5 never falls through (core §3.7). Against `fcna` it
differs on B5 (owed at the period's end, against days held), B6 and B7; against `aaoifi-ss21` on B1-B2 (< against ≤: a ratio of exactly 30% fails here and passes there), on B3's
denominator wording (total revenues against total income), on B4 (no 3/19 floor) and on B6. The
board's prior approval of each investment, and its in-year check against the Damascus exchange's Islamic index, are the
bank's own procedure, recorded in the cover. That index's criteria are published: SS-21 §3/4/1-3/4/5 and a trading-volume
floor, its sample and conditions reviewed by an index committee the exchange's board formed by decision 1657
(2022-08-16), amended by decision 1897 (2024-05-28) [DSE-DIX][dse-dix], with the index's guide (base date 2023-12-21,
rebalanced each 1 July) [DSE-IDX][dse-idx] F. On every block a verdict turns on, that is this
set's controls 1-4, so the index is recorded here and is not a set (`dse-dix`); its volume floor is index construction.
The board's sales resolutions let the bank's brokerage broker only shares of companies that do not deal in prohibited
things, or whose dealings are mostly permissible, and never conventional banks' shares [CHAM-SALES][cham-sales] F: a
broker's conduct rule, not the screen.

**Open terms (`CHAM`),** each with its interim (§C5: a verdict that turns on one is `BORDERLINE` unless its interim says
otherwise):

| Term | The text's word | Interim |
|---|---|---|
| `CHAM-Q1` | the "market value of the company's total shares" (B1, B2): no window and no measurement date | the template's, as `FCNA-Q1`'s: compute each candidate window, decided only where all agree; under `waterfall`, the open window falls through to the next set's (core §3.7) |
| `CHAM-Q2` | "the amount borrowed at interest" (B1), beyond loans | `loans`, `bonds` and `convertibles` count. `hybrid`, `finance_lease`, `operating_lease` and `lease_unspecified` are computed with and without, decided only where both agree; otherwise `BORDERLINE`, the spread printed |
| `CHAM-Q3` | "the amount deposited at interest" (B2), beyond bank deposits | deposits of any term count, and cash the filing shows as non-interest-bearing is out. Cash and equivalents the filing does not split, and interest-bearing securities held (`government_securities`, `commercial_paper`, `debt_securities`, `money_market_funds`), are computed in and out, decided only where both agree |
| `CHAM-Q4` | "the company's total revenues" (B3) | compute on revenue alone and on revenue plus other income (interest income included), decided only where both agree |
| `CHAM-Q5` | the "annual study" (data basis): which statements | the latest annual audited statements, as `SCMY-Q1`'s interim. Each verdict line prints `in-year check (DSE Islamic index): not applicable` for a company outside the DSE |
| `CHAM-Q6` | "and the like" (*"ونحوه"*) after pork (B7) | interest and pork, the two named, decide. Any other prohibited objective a company's articles state (alcohol, gambling, conventional insurance, adult entertainment) prints `OPEN`, never a silent pass; beside a conventional-insurance objective the line cites the board's own insurance resolution (*"لأن التأمين التجاري حرام"*, "because commercial insurance is prohibited") [CHAM-INS][cham-ins]. B3 still screens their revenue |
| `CHAM-Q7` | "commercial companies (mixed activities)" (scope) | no separate test. A company whose main activity is prohibited earns more than 5% of its revenue from it and fails B3. Where its revenue is unclassified, the line is `OPEN` |
| `CHAM-Q8` | the delay excused for "necessity or need" (B6) | the sale is due at once. A delay is the operator's to record with its reason, and each line prints the days since the breach |
| `CHAM-Q9` | "part" (*"جزء"*) of an Islamic bank's capital in tangible assets and usufructs (B4, `applies_to: islamic_bank`) | any non-zero amount, the only share the word sets, printed beside B1-B3. Until the branch is built, an Islamic bank under this set prints B4 `OPEN` |

**Sources (`cham-bank-shares`; all F, read 2026-11-15):**

[cham-shares]: https://chambank.com/storage/documents/sharia-fatwas-shares.pdf
[cham-res]: https://chambank.com/sharia-fatwas
[cham-t]: https://chambank.com/sharia-fatwas-shares
[cham-sales]: https://chambank.com/storage/documents/sharia-fatwas-sales.pdf
[cham-ins]: https://chambank.com/storage/documents/sharia-fatwas-insurance.pdf
[dse-idx]: https://dse.sy/marketindex/indexes_brief_overview
[dse-dix]: https://dse.sy/marketindex/indexes_sample

| Text | Key | sha256 of what was read |
|---|---|---|
| the shares resolutions (3 pp; the set's text) | `cham-shares` | `baa632c2ba43c56e9ddb4024592453c95e10b27adf750549f3a6b3d64ceb11e5` (two fetches, the same bytes) |
| the resolutions page (HTML) | `cham-res` | `1728775a2ccd414ca91ce7cab9616ea54e5de3a63a0e3ac8c28df1f6c2ea26cb` |
| the bank's transcription of the shares text (HTML) | `cham-t` | `9ec48559821a5758f4d06aea3b3a4c704df8eab28d29089c2dbb3dc67980936a` |
| the sales resolutions (its brokerage ruling) | `cham-sales` | `c5fe72549f4c6c5d43cbfd2e3b7439d81ce28de11faab347a259ff4a290affd1` |
| the insurance resolutions (`CHAM-Q6`) | `cham-ins` | `ec3b1eb4f916d4696c946670669b290fbd1cd290dbb56306aefa488e0bbeb5f7` |
| the DSE index overview (DIX's guide) | `dse-idx` | `23d1aec2dcbd481cb9abe42f263abeb6c2148ee2625893c1623193a5d7b7293d` (HTML); `23225c0a7d2d1138ccd5ee63cb01b32d07e77dc80d6435491cf9f99a1f59a6e2` (the rendered DIX section) |
| the DSE index sample page, DIX tab (its criteria) | `dse-dix` | `dd1489593126d0d17d07768a304c0b132a892185ce61e98207790c239c0d222d` (the page text read) |

## `bisb-bahrain`

- **Scope (label):** a Shariah board's screen: one Islamic bank's Shari'a Supervisory Board (Bahrain), its controls for
  the bank's own dealing in shares, published in the Board's fatwa volumes; a thin configuration of `aaoifi-ss21` (SS-21
  §3/4 adopted by enumeration; the market value as a trailing 12-month average; SS-21's 3/19 floor not listed).
- **Package:** `bisb-bahrain@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`; `edition:
  2009-03-01` (the resolution's approval date; the volumes' sha256 pinned); term prefix `BISB` (nine open terms); launch
  row 27; label at setup: "a bank board's adoption of AAOIFI SS-21 §3/4 (Bahrain)".
- **Current:** both fatwa volumes were served at the bank's undated links, and the bank's own list of its Shari'a
  publications, read in English and Arabic, shows two volumes (1979-2014, and Part Two, 2015-2021) and none after 2021
  [BISB-PUBS][bisb-pubs], [BISB-PUBS-AR][bisb-pubs-ar] F; its later rulings (2013 to 2019) apply 20/8 without amending it.

| Block | **`bisb-bahrain`**: Bahrain Islamic Bank (BisB), Shari'a Supervisory Board, fatwa 20/8, *ضوابط التعامل في أسهم الشركات* (resolution Q-4/428, approved 2009-03-01), adopting AAOIFI *Shariah Standard No. (21)* §3/4, in the Board's *Fatwas 1979-2014* (second edition 1437/2016), PDF pp. 217-219, with Part Two (2015-2021); `edition: 2009-03-01` [BISB-F][bisb-fatawa], [BISB-F2][bisb-fatawa-2], [BISB-PUBS][bisb-pubs] F |
|---|---|
| B1 debt | total interest-based borrowing, long- or short-term, ÷ market value of the company's total shares (Market Cap) **< 30%** ("must not reach", 3/4/2, p218; the Board's own footnotes in the same volume paraphrase it "not exceed", `BISB-Q8`): *"ألا يبلغ إجمالي المبلغ المقترض بالربا … ٣٠٪ من القيمة السوقية (Market Cap) لمجموع أسهم الشركة"*. The market value is the **trailing 12-month average**, which the Board permits (p219); its sampling and the spot reading beside it are `BISB-Q1`. Lines: `BISB-Q2` |
| B2 interest-bearing assets | total amount **deposited** at interest, any term, ÷ the same market value **< 30%** (3/4/3, p218; `BISB-Q8`); securities held, and cash of unstated status, computed both ways (`BISB-Q2`) |
| B3 income | revenue from a prohibited element (activity or ownership; interest counted) ÷ the company's **total revenues** **≤ 5%** ("must not exceed", 3/4/4, p218); undisclosed revenue estimated by caution; the denominator `BISB-Q3`; a mixed conventional and Islamic interest line that cannot be split counted at half, by interim (`BISB-Q3`; 28/8 sets that half for purification, not screening); no majority test |
| B4 illiquid floor | **open** (`BISB-Q9`): 20/8 lists §3/4's controls (*"وهي:"*, "which are:") and not SS-21's 3/19 floor, while the volume's introduction says its fatwas take care not to conflict with AAOIFI's standards (the 1979-2014 volume, p29). Interim: 3/19 computed; a company that fails only it is `BORDERLINE` |
| B5 purification | owed by whoever holds the shares at the end of the financial period, on the share's portion of prohibited revenue (activity, ownership, interest), whether or not profits were distributed, in profit or loss; nothing owed by a holder who sold before the period end; the company's prohibited revenue ÷ its shares × shares held (3/4/6, p218; 20/8's printing of 3/4/6/4 drops the per-share step, so the formula is 27/8's quotation of it, p222); a fund's manager purifies (3/4/6/6, 3/4/7); against 29/8's dividends-received base (2019): `BISB-Q5`; gains out. `label: purification`, `attribution: revenue_share` |
| B6 drift | the controls must hold throughout; on a fail, exiting is obligatory (3/4/8, p218); no buffer; the deadline `BISB-Q6`; at purchase `N/A·NOT SOURCED` |
| B7 activities | basic activity lawful (3/4), and the articles must not state interest or prohibitions such as pork among the objectives (3/4/1, p217); no list: `BISB-Q4` reads the term by the Board's 1996 list (interest-based banks, alcohol, pork, gambling; weapons, indecent newspapers and magazines, hotels, 12/8 (2), p212); `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | no index trading without buying the assets it represents (6/7, p205); margin, short selling, share lending, share class: `N/A·NOT SOURCED` in the Board's rulings |
| B10 receivables + cash | — |
| B11 published list (optional) | — |
| Data basis and timing | *"آخر ميزانية أو مركز مالي مدقق"* (3/4/5, p218): "audited" (*مدقق*, masculine) agrees with the statement of financial position and need not qualify the balance sheet, and no clause excludes interim statements (the Board's 26/8 works from third-quarter results): `BISB-Q7`; review frequency not stated |
| Exceptions | none |

**Why it is a set of its own, and thin.** 20/8 adopts §3/4's controls by enumeration: *"ترى الهيئة الأخذ بالضوابط التي جاءت
في هذا المعيار، وهي:"* ("the Board sees fit to take the controls set out in this standard, namely:"), then 3/4 to 3/4/8
only. So SS-21's 3/19 floor is not adopted by its words (`BISB-Q9`), and the Board permits the trailing 12-month average
in 3/4/2-3/4/3 (*"لا مانع"*, "no objection"), which the set takes as its measure (`BISB-Q1`), so that the fund is not
moved by daily swings. One company can pass this set and fail `aaoifi-ss21`, or the reverse, on the average alone; the
held set's spot ratio prints beside it as information. Its rule for the bank's trading in Dow Jones Islamic constituents
(21/8, 2009-06-22: sell once two quarters have passed after an index removal, unless the stock returns) is a holder's rule
on an index list, printed with `BISB-Q6` as information, never a grace. The comparator is `<` as the ruling's Arabic
reads, with exactly 30% `BORDERLINE` (`BISB-Q8`), since the Board's own footnotes in the same volume paraphrase the rule
as "not exceed".

**Open terms (`BISB`),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `BISB-Q1` | **B1-B2's measure.** The 12-month trailing average is permitted, not required (*"لا مانع"*). The Board's stated reason is the fund's stability, and 20/8 sits in the same meeting as 17/8, the bank's planned fund. How the 12 months are sampled, and when they end, is not stated | **The set's measure is the average**, the option the Board names; it is the only thing that sets this configuration apart. Compute it on daily and on month-end values over the 12 months ending at the run's price date, and decide only where both agree (as `FRIR-Q1`). The spot ratio prints beside it as information: that is `aaoifi-ss21`'s value, which the operator can enable as its own set |
| `BISB-Q2` | **B1's and B2's lines:** "borrowed at interest" and "deposited at interest". Leases, bonds issued, interest-bearing securities held and cash of unstated status are not addressed | **B1:** `loans`, `bonds`, `convertibles`, `hybrid` (where interest-bearing) and `finance_lease` count; `islamic_financing` and `sukuk_issued` are out; `operating_lease` and `lease_unspecified` are computed in and out, decided only where both agree (as `MSX-Q2`).<br>**B2:** `deposits_interest_bearing` of any term counts. `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities` are computed in and out (the text says "deposited"), decided only where both agree. `cash_non_earning`, `cash_islamic_account` and `deposits_islamic` are out. Cash of unstated status is computed both ways |
| `BISB-Q3` | **B3's denominator,** "total revenues", is not defined | total revenue, and total revenue plus other income (interest included), decided only where both agree (as `FTSEIR-Q1`). A revenue line the filing does not disclose is counted by caution, the clause's own rule. Where an interest-income line mixes conventional and Islamic income and cannot be split, half of it counts: the Board's own default, 28/8. A US filer's interest income is conventional, so all of it counts |
| `BISB-Q4` | **B7:** "basic activity lawful" names no activities | the Board's own earlier list as the reading of the term: 12/8 (2) and 6/8, i.e. `act_banking_interest`, `act_alcohol`, `act_pork`, `act_gambling`, the weapons ids, `act_adult_media` (indecent newspapers and magazines) and hotels. Hotels are counted only where the filing shows hotel revenue from alcohol (6/8's words), which needs `act_hotels_prohibited_services`, proposed with `msx-shariah`.<br>The test is §C5's two readings of core business: the largest segment, or a described line of business. Decide only where both agree, and send incidental revenue to B3. The 3/4/1 articles test cannot be settled from a US charter, so it is a note, never a value |
| `BISB-Q5` | **B5's base.** The adopted 3/4/6/2 says owed "whether distributed or not", and 27/8 chose the per-share method as the most cautious. 29/8 (2019) says to purify the dividends received at the purified ratio, "not all the profits" | compute both, and owe the larger (as `FTSEY-Q1`): the per-share figure, owed by the holder at each fiscal year-end on the 10-K; and dividends received × the company's prohibited share. `label: purification`, `attribution: revenue_share` |
| `BISB-Q6` | **B6's deadline.** "Exiting is obligatory", with no period stated | no new buy once the set fails. A held position is due for sale at the run that first shows the fail, 3/4/8's plain reading. 21/8's two quarters, the Board's period for an index removal, prints beside it as information, never as a grace |
| `BISB-Q7` | **The data basis,** *"آخر ميزانية أو مركز مالي مدقق"* (3/4/5): whether "audited" qualifies the balance sheet too, and whether interim statements count | the latest 10-K and the latest 10-Q, each tested, decided only where both agree; balance sheet and income from the same statement, with E-ids |
| `BISB-Q8` | **B1-B2's comparator.** The ruling says *"ألا يبلغ"* ("must not reach", `<`); the Board's own footnotes in the same volume say *"لا تزيد عن"* and *"ألا يزيد"* ("not exceed", `≤`; 1/8 fn1, 5/8 fn1) | `<` is applied; a ratio of exactly 30% is `BORDERLINE (BISB-Q8)` |
| `BISB-Q9` | **B4.** 20/8 lists §3/4's controls only, while the volume's introduction (the 1979-2014 volume, p29) says its fatwas take care not to conflict with AAOIFI's standards, which hold SS-21's 3/19 floor (tangible assets, usufructs and rights ≥ 30% of total assets) | 3/19 is computed; a company that fails only it is `BORDERLINE (BISB-Q9)`, never `PASS` or `FAIL` on it |

**Sources (`bisb-bahrain`; all F, read 2026-11-15):**

[bisb-fatawa]: https://www.bisb.com/sites/default/files/Fatawy-Booklet.pdf
[bisb-fatawa-2]: https://www.bisb.com/sites/default/files/2023-10/BisB-Fatawa-Book-Final-V10.pdf
[bisb-pubs]: https://www.bisb.com/en/fatawy-and-publications-sharia
[bisb-pubs-ar]: https://www.bisb.com/ar/fatawy-and-publications-sharia

| Text | Key | sha256 of what was read |
|---|---|---|
| *Fatwas 1979-2014* (471 pp; 20/8 on PDF pp. 217-219; `Last-Modified` 2019-03-27) | `bisb-fatawa` | `9f64884448fe42f4dcd5bcf1b9806e93a67fd3fd817a2dafe56982f4993cd1f3` (two fetches, the same bytes) |
| *Fatwas, Part Two* (2015-2021; 292 pp) | `bisb-fatawa-2` | `33fce30ab9a9e0a24af6f3a6cef462cd51e85a95910c5f40dc3c9dd5e2e1ffff` |
| the publications page, English (HTML; may vary between fetches) | `bisb-pubs` | `ac7210390f000be36ac70eed064ea47675809d0fabb32396e1e63776a4d8cd61` |
| the publications page, Arabic (HTML) | `bisb-pubs-ar` | `ac3f46e0227ed2f73c8f931047cec3b392e256abe79ce212b316571bdbdc5dec` |

## `ratings-intelligence`

- **Scope (label):** a screening vendor's screen: Ratings Intelligence's market-wide house screen, set by its own Shariah
  board. The vendor is S&P Dow Jones Indices' Shariah screening provider, and both S&P methodologies name this page; the
  page is the vendor's own text, not the S&P methodology, and is labelled so at setup.
- **Package:** `ratings-intelligence@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`; `edition:
  2026-09-09-page` (the page's `Last-Modified`); term prefix `RI` (seven open terms); launch row 28;
  label at setup: "a screening vendor's house screen"; `revisable_if`: a Ratings Intelligence text states the 5% test with
  interest income included.
- **Current:** the publisher's own undated link served the page on 2026-11-15, twice, with the same hash [RI-PAGE][ri-page]
  F. The publisher keeps no list of editions. **Its own history:** five Internet Archive captures (history only, never a
  value source): those of 2019 and 2021 leave interest out of the income test, as the served page does, and those of
  2025-01-16 to 2026-09-06 count it; the served text states interest out twice. The cover records that history, and the package is re-read whenever the page's
  hash changes.

| Block | **`ratings-intelligence`**: Ratings Intelligence, *Shariah Screening Criteria For Equities* (its *Shariah Screening Services* page), undated; `edition: 2026-09-09-page`, `status: active` [RI-PAGE][ri-page], with its board page [RI-BOARD][ri-board] F; its history (the 2025-01-16 to 2026-09-06 text counted interest in B3) in the cover, `revisable_if`: a Ratings Intelligence text states the 5% test with interest income included |
|---|---|
| B1 debt | debt ÷ market value of equity, **36-month average**: **< 30%** (*Leverage Compliance*). Lines in: long-term, short-term and current-portion interest-bearing debt "as disclosed by the company's management", plus overdrafts and bridge loans. Lines out: non-interest-bearing operating liabilities, Islamic debt, non-interest-bearing debt, and a sovereign body's non-interest loans. Leases and convertibles are open (`RI-Q1`). No spot test |
| B2 interest-bearing assets | (cash + interest-bearing securities) ÷ the same 36-month average: **< 30%** (*Cash Compliance*). A closed sum of nine lines, **all cash counted** (cash in hand and current accounts included), with deposits, short-term interest-bearing securities, marketable securities, short-term trading investments, short-term government bonds, and mutual and equity funds held for trading. Islamic investments out. "Marketable securities" and long-term debt securities are open (`RI-Q3`) |
| B3 income | non-permissible income **other than interest income** ÷ **revenue**: **< 5%** (*Non-Permissible Revenue Tolerance Threshold*). Its own gloss: *"less than 5% of its total business incomes (excluding interest income)"*. "Revenue" and investment income are open (`RI-Q4`). No majority test. The same 5% is B7's tolerance |
| B4 illiquid floor | — |
| B5 purification | dividends × (non-permissible revenue, **interest included**, ÷ **total revenue**), on sixteen listed lines, from the latest annual report (else detailed quarterly reports or the prospectus) (*Dividend & Purification Ratio*). Who owes it, and gains: `N/A·NOT SOURCED`. `label: purification`, `attribution: revenue_share` |
| B6 drift | `N/A·NOT SOURCED` (no band or grace stated; stocks are reviewed daily, as the data basis says) |
| B7 activities | nine: **alcohol** (the whole chain, sales to the alcohol industry included; a landlord apportioned by the floor area its tenants use, `RI-Q5`); **conventional financial services** (Islamic banks, institutions and insurers excepted on four conditions, every accounting screen passed among them; a converting company counted compliant on four criteria, `RI-Q6`); **gambling**; **pork**; **pornography** (adult-themed games and abusive content included); **tobacco** (tobacco-funded research and cigarette paper included); **advertising** of the named and "all other non-Islamic activities"; **media and entertainment** (music, movies, television shows, cinemas; news, newspapers, sports, children's and educational channels, text advertising and animation excepted; `RI-Q5`); **gold and silver traded as cash on a deferred basis** (an exploration-stage company with hedged output fails, and so does one with a derivative loss that hedged more than one-third of its output). Test: `revenue_share`, below 5% through B3. `entity_scope` not stated (`consolidated`). No weapons or defence, cannabis or e-cigarette entry |
| B8 counterparty | — (sales to the alcohol industry are counted in B3, as `ojk-des` counts such sales) |
| B9 conduct | — |
| B10 receivables + cash | — (the < 49% receivables test was removed by 2026-09-09) |
| Averaging | moving average daily closing price over the window, adjusted for corporate actions, × total shares outstanding. Multi-class and short-history rules as written. End date and share count date open (`RI-Q2`) |
| Data basis | each company's latest statement, quarterly, semi-annual or annual, with the annual one where all three cover the period. Consolidated statements generally (the page's unconsolidated pro-rata rule is for "certain regions (e.g., Japan and India)"). Re-screened daily: *"Stocks reviewed daily are published to a web service"* |
| Exceptions | a fully Shariah-compliant company is exempt from B1-B2 subject to board approval: not taken (`RI-Q7`, as `SPSH-Q4`) |

**Why it is a set of its own, not `s-and-p-shariah` again.** Both S&P methodologies name this page for *"generalized
information"* on the screen, and its debt lines and averaging fill what they leave open (criteria-detail §3, beside the S&P Shariah and DJIM sets). But its values
are its own, and one company can pass it and fail `s-and-p-shariah`, or the reverse: its B2 counts marketable securities
and equity funds held for trading; its B3 leaves interest income out (stated twice: the threshold, and its gloss), where
S&P counts all of it; its B5 divides by total revenue; it states no band (B6); and its B7 has a converting-company rule
and no cannabis or e-cigarette entry. It differs from `s-and-p-shariah` on B2, B3, B5, B6 and B7. Not reached: the page's
*Research Reports*, sent by email after a name-and-email form (nothing was submitted; no value rests on them).

**Open terms (`RI`),** each with its interim (§C5). B3's interest treatment is not open: the text states it twice, and its
earlier wording is history, in the cover.

| Term | What the text leaves undefined | Interim (proposed) |
|---|---|---|
| `RI-Q1` | B1's lines beyond the four listed: leases (finance, operating, unclassified), convertibles and hybrids, and the "etc." after overdrafts and bridge loans | count §1's `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`. Keep `islamic_financing`, `sukuk_issued` and non-interest-bearing debt out, as the text says. Compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`) |
| `RI-Q2` | the 36-month window's end date, and as of when "total number of shares outstanding" is taken | daily closes over the 36 months ending at the last close before the screen date, times shares outstanding from the latest filing's cover, each with its E-id. The multi-class and short-history rules apply as written |
| `RI-Q3` | B2's "Marketable securities" (equity securities in or out), and long-term interest-bearing securities, which the closed list does not name | the nine lines as a closed sum, equity funds held for trading included as written. Long-term `debt_securities_long_term` out. "Marketable securities" on two readings (all of them; debt securities only), decided only where both agree. Islamic investments out where the filing identifies them |
| `RI-Q4` | B3's "Revenue" (total revenue, or revenue plus other income), and whether "non-permissible income" includes non-permissible investment income (B5's list names it) | numerator: B7-sector revenue plus non-permissible investment income (gains, dividends and equity-method income from non-compliant holdings), interest out. Denominator: total revenue, and total revenue plus other income with interest income left out (the text's "total business incomes (excluding interest income)"), decided only where both agree (as `FTSEIR-Q1`) |
| `RI-Q5` | B7's open words: advertising of "all other non-Islamic activities", "abusive/offensive" content, and *"revenue from advertising and media businesses"* (all advertising revenue, or only content that contravenes Islam). Also the landlord rule's floor area, which filings rarely give | the named activities counted. The rest is reported unscreened on that axis (§C5's default, as `SPSH-Q6`). Advertising revenue on two readings (all of it outside the excepted channels and text ads; ads for the named activities only), decided only where both agree. A landlord's rent from tenants in an excluded activity, where the filing gives no area, prints `OPEN`, never zero without saying so (as `OJK-Q4`) |
| `RI-Q6` | the converting-company rule: how a filing shows a "complete roadmap" within the board's time frame | counted compliant only where the company's own annual report carries its Shariah board's approval of the conversion roadmap and its supervision. Otherwise screened as conventional finance |
| `RI-Q7` | the exemption of a "fully Shariah-compliant" company from the accounting screens (no list; board approval) | not taken: B1-B2 run on every company, and one that would pass only through the exemption is `BORDERLINE` (as `SPSH-Q4`) |

**Sources (`ratings-intelligence`; F, read 2026-11-15):**

[ri-page]: https://www.ratingsintelligence.com/shariah-screening.html
[ri-board]: https://www.ratingsintelligence.com/shariah-supervisory-board.html

| Text | Key | sha256 of what was read |
|---|---|---|
| *Shariah Screening Criteria For Equities* (the *Shariah Screening Services* page; `Last-Modified` 2026-09-09) | `ri-page` | `317146efc0918edd4bdb5afc5a431a6b4ca7b27556c84d313b183a7a9b8c7d8b` (two fetches, the same bytes) |
| the *Shariah Supervisory Board* page (`Last-Modified` 2025-08-12) | `ri-board` | `db847785f3656e203829358fe2ea67bb5147f93b80934f542e577e71a239474d` |

## `musaffa`

- **Scope (label):** a screening vendor's screen: Musaffa's market-wide house screen, its own reading of AAOIFI (not the
  text of AAOIFI SS-21), certified by its Shariah advisors (Amanah Advisors, a company registered in England and Wales).
- **Package:** `musaffa@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`; `edition:
  2026-11-15-page`; term prefix `MSFA` (ten open terms); launch row 29; label at setup: "a screening vendor's house
  screen; its reading of AAOIFI, not SS-21's text".
- **Description line** (setup and every verdict header): `musaffa`: Musaffa's house screen, its own reading of AAOIFI (not
  the text of AAOIFI SS-21); three ratios (debt and interest-bearing assets each ≤ 30% of a 36-month average market value;
  impermissible and doubtful revenue ≤ 5% of total revenue, interest counted) and nine excluded activities.
- **Current:** the publisher's own undated link served the page on 2026-11-15, twice, with the same hash; the site lists no
  other methodology page, and the criteria section's text is unchanged since the earliest archived capture (2026-08-06).
  A rendered read later that day was served different HTML bytes, six bytes outside the criteria, with the
  criteria text unchanged, so the cover check hashes the criteria section, never the HTML. Re-read triggers: a changed
  criteria-section hash; the ETF certificate's expiry on 2027-05-09.

| Block | **`musaffa`**: Musaffa LLC, *Our Stock, ETF, and Sukuk (Islamic Bonds) Screening Methodology* (its *Screening Methodology* page), undated, with its Shariah advisors' certificates (Amanah Advisors: stock certificate MSFA-001, 2022-04-20; ETF certificate, 2026-05-10 to 2027-05-09); `edition: 2026-11-15-page`, `status: active` [MSFA][msfa], [MSFA-STOCK][msfa-stock], [MSFA-ETF][msfa-etf] F |
|---|---|
| B1 debt | interest-bearing debt ÷ **trailing 36-month average market value**; it fails when it **exceeds 30%** (criterion 3). The page's limit label reads "< 30%", and the sample compliance report says "should not exceed 30%" with legends "Less than 30%" and "Greater than 30%", so the boundary is open (`MSFA-Q4`). Lines: short- and long-term interest-bearing debt (the sample report), with examples only, "conventional loans and bonds" (`MSFA-Q1`). Averaging: sampling and end date open (`MSFA-Q3`). No spot test, no band |
| B2 interest-bearing assets | interest-bearing assets ÷ the same 36-month average; it fails when it **exceeds 30%** (criterion 2; `MSFA-Q4`). Lines: "interest-bearing securities and assets, whether short or long term" (the sample report), with examples only, "conventional bonds or interest-bearing cash and deposits". By its words, non-earning cash is out; a silent filing and receivables are open (`MSFA-Q2`). The card's description says "total assets", and its formula governs |
| B3 income | impermissible ("Not Halal") revenue, **interest included**, **plus "Doubtful" revenue**, ÷ **total revenue**; it fails when it **exceeds 5%** (criterion 1; `MSFA-Q4`). Classes named: interest, alcohol, gambling, pork and adult content, the list open (`MSFA-Q5`). "Doubtful" is income whose *"sources are unclear or may include non-halal revenue"*; which revenue it covers is open (`MSFA-Q5`) [MSFA-SAMPLE][msfa-sample], [MSFA-TIPS][msfa-tips], [MSFA-ACAD][msfa-acad] F. The denominator, "Total Revenue", is not defined on the page (`MSFA-Q5`). No majority test |
| B4 illiquid floor | — (the financial screens are a closed list of three: *"must pass all three"*) |
| B5 purification | the non-permissible portion of the holder's investment income, from the company's B3 ratio **over the period held**; whether gains count, and the formula: open (`MSFA-Q9`; interim: two readings, the larger owed). The same rule covers an ETF held. `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer: failing any criterion is Not Shariah-compliant (*Final Decision*). What a holder must do on a fail, and what a sale owes: `N/A·NOT SOURCED` |
| B7 activities | nine: non-halal foods (`act_pork`, and NEW `act_food_non_halal`); alcohol (production and sales); gambling (casinos, betting, lotteries); adult entertainment; tobacco (manufacturing and sales); recreational cannabis; **weapons: arms and defense products** (the weapons ids and `act_defence_non_weapon`, `MSFA-Q7`); **human cloning** (NEW `act_human_cloning`); interest-based finance (conventional banking; insurance open, `MSFA-Q7`). Test: "involved in", against B3's 5% tolerance for the same activities (`MSFA-Q6`). No music, cinema, hotel, advertising or gold-and-silver entry. `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | — (a screening text) |
| B10 receivables + cash | — |
| Data basis | not stated on the methodology page (`MSFA-Q8`; interim: the latest quarterly or annual statement filed before the screen date). The publisher's academy says *"we update our data every quarter"* [MSFA-ACAD][msfa-acad] F |
| A fund held | equity ETFs only, screened at fund and portfolio level as a holding company. Leveraged, inverse and fixed-income ETFs are non-compliant. The ETF's own cash is added to B2's numerator and its debt payables to B1's. The whole ETF fails if any holding's core business is clearly prohibited (ETF certificate, 2026-05-10). The aggregation is open (`MSFA-Q10`), so no fund-level verdict at launch: an ETF under `musaffa` is reported unscreened at fund level until the branch (`applies_to: fund`, NEW, proposed) is built |

**`musaffa` is its own set, not `aaoifi-ss21` again.** Musaffa's page calls its screen *"the official AAOIFI Shariah
screening methodology"*, but its values are its own. It averages market value over 36 months on both ratio tests, where
SS-21 averages nothing. Its B2 counts interest-bearing cash, bonds and deposits, where SS-21 counts interest-taking
deposits. B3 adds "doubtful" revenue to its numerator. There is no 3/19
floor. Purification falls on the holder over the period held, not on whoever owns the shares at the period's end. It names nine excluded
activities, arms and defense products among them. The held set nearest to it is `s-and-p-shariah`, which shares its B1
reading: debt under 30% of the 36-month average market value. They differ on B2's cash (all cash there), B3 (doubtful
revenue counted, and total revenue against total business income there), B5, B6 (a 2-point band there) and B7. The
certificates are Amanah Advisors' (England and Wales): the 2022 stock certificate endorses *"Musaffa Stock Screening
Documentation"*, which is not published, so the page is the text the package reads. Its description says it is Musaffa's
reading, never AAOIFI's text. Read in full on 2026-11-15 from the publisher's undated page, unchanged since the earliest
archived capture (2026-08-06), and re-read the same day as a rendered page, with its sample compliance report and its
academy's lessons [MSFA][msfa], [MSFA-SAMPLE][msfa-sample], [MSFA-ACAD][msfa-acad] F. Not reached: the per-company compliance reports
(a paid "Unlock") and the signed-in portfolio tracker's purification text (not attempted); B5 and B6 rest on neither
(`MSFA-Q9` and B6 stand).

**Open terms (`MSFA`),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `MSFA-Q1` | B1's "interest-bearing debt": the page gives examples, "such as conventional loans and bonds". It does not say whether leases, convertibles or hybrids count | as `SPSH-Q1`: count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree; `islamic_financing` and `sukuk_issued` out, by the page's word "interest-bearing" |
| `MSFA-Q2` | B2's "interest-bearing assets": examples only ("conventional bonds or interest-bearing cash and deposits"). Not stated: whether cash that earns nothing counts, what a filing silent on it means, and whether receivables count | count `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities`. `cash_non_earning` is out, by the page's words "interest-bearing cash". A filing silent on whether its cash earns interest is counted in, by caution (T4, DIC's default). `loans_and_notes_receivable` and `lease_receivable` are computed in and out, decided only where both agree |
| `MSFA-Q3` | B1-B2's trailing 36-month average: daily or month-end values, and its end date | as `SPSH-Q2`: the 36 month-end market values ending at the last month-end before the screen date, labelled the template's reading |
| `MSFA-Q4` | the comparator at each threshold, worded two ways. The page's criterion sentences fail a ratio that "exceeds" 5% or 30%, so a ratio exactly at the limit passes. Its limit labels read "< 5%" and "< 30%", so it fails. The page renders both (read 2026-11-15). The sample compliance report says "should not exceed" in its rule lines and "Less than 30%" / "Greater than 30%" in its legends, and the stock-report tooltips "must be less than 5%" | a ratio exactly at its threshold, to the precision computed, is `BORDERLINE`; any other value gets the same verdict under both wordings. The package stores `≤` (the threshold sentence, the operative server-rendered text) with this term open |
| `MSFA-Q5` | B3's numerator: the classes beyond the five named and B7's list, and which revenue is "Doubtful"; and B3's denominator, "Total Revenue", which the page does not define. The sample compliance report counts it in (*"Not Halal Sales & Income + Doubtful Sales & Income"*); the academy defines it only as income whose *"sources are unclear or may include non-halal revenue"* | numerator: interest income, the five named classes, and every B7 activity's revenue. Revenue the template leaves unclassified (`review`) is the tool's nearest reading of "Doubtful": computed in and out, decided only where both agree. A verdict that turns on it is `BORDERLINE`, the tool's counterpart of Musaffa's "Doubtful" status, which the package never prints as its own. Denominator: the sample compliance report defines total revenue as *"Gross Sales + Other Income"* [MSFA-SAMPLE][msfa-sample], a pointer, not yet the value; interim: revenue alone, the stricter reading, until the sample is re-saved with its page URL and hash |
| `MSFA-Q6` | B7's test: a company "involved in" a listed activity fails, while B3 tolerates up to 5% of revenue from the same activities | §C5's two readings, as `OJK-Q2`: (a) it fails where a reported segment or a described line of business is in a listed activity; (b) it fails only through B3. Decided only where both agree. Revenue from such an activity below a segment's line goes to B3 under either reading |
| `MSFA-Q7` | the scope of three names. "Arms & defense products": does non-weapon defence electronics or services count? "Non-halal foods": pork only, or also meat not slaughtered by Islamic rules and uncertified food? "Interest-based Finance: Conventional banking": does conventional insurance count? (The current ETF certificate names insurance among clearly prohibited core businesses) | each name is mapped to its closest ids. Where the vocabulary splits a name, both readings are computed, decided only where both agree (as `FRIR-Q2`): defence into the weapons ids and `act_defence_non_weapon`; finance into `act_banking_interest` and `act_insurance_conventional`; food into `act_pork` and NEW `act_food_non_halal` |
| `MSFA-Q8` | the data basis: which statements, and how often the screen runs | the latest quarterly or annual statement filed before the screen date, the same statement for every numerator, with B1-B2's average ending at that date (as `FRIR-Q3`). A pointer, not a value: the academy's *"we update our data every quarter"*; the hero line *"Shariah Status Updated Next Business Day After Each Report"* is in the page's code and is not rendered (2026-11-15) |
| `MSFA-Q9` | B5's base and formula. The page gives "investment income" × the company's ratio "for the period during which you hold". It does not say whether realised gains count (the calculator page heads *"Calculate the amount to purify from your gains"*), or how the holding period is prorated | compute (a) dividends and realised gains received while held × the company's B3 ratio for that period, and (b) non-permissible income per share (B3's numerator ÷ shares outstanding) × shares held × days held ÷ days in the period. Owe the larger (as `FTSEY-Q1`), labelled `interim`. Unrealised gains never count |
| `MSFA-Q10` | a fund held: how an ETF's holdings' figures combine into its three ratios, and the denominator for its own cash and debt payables | no fund-level verdict at launch: an ETF under `musaffa` is reported unscreened at fund level, never screened as a company (as `ftse-idealratings`' REIT branch is held). The branch, once built (`applies_to: fund`, NEW, proposed): each ratio's numerator and denominator summed over the constituents by the holdings file's weights (core §3.7's look-through), the fund's own cash and debt payables added, and an `UNMATCHED` constituent that could change the verdict makes it `BORDERLINE` |

**Sources (`musaffa`; F, read 2026-11-15).** The sample is the "View Sample Shariah Compliance Report" dialog on a stock
page reached from the screener; its rule lines and formula labels are read, never its figures. The academy is read through
its lessons "How Musaffa Screens Stocks", "Shariah Compliance Status" and "Staying Updated with Shariah Compliance Changes".
The tooltips are the stock report's tooltip strings in the platform's served code, a second, hashed source for the
Doubtful numerator.

[msfa]: https://musaffa.com/screening-methodology/
[msfa-stock]: https://musaffa.com/assets/stock-certificate.pdf
[msfa-etf]: https://musaffa.com/assets/etf-certificate.pdf
[msfa-acad]: https://academy.musaffa.com/learn/halal-investing-with-musaffa/
[msfa-sample]: https://musaffa.com/stock-screener/
[msfa-tips]: https://musaffa.com/chunk-MIVV5GBN.js

| Text | Key | sha256 of what was read |
|---|---|---|
| the *Screening Methodology* page (HTML), two fetches | `msfa` | `91eaec4de69eb933e5efd198af519b38fce29fe6898b7c44365d42509eaf4edc` |
| the same page, a later rendered read (HTML; criteria text unchanged) | `msfa` | `0a0ee3ccc4811f6dd94e979bb6b127a1ed1eb75922c5b3b3a261718cd73f975a` |
| its criteria section's text (the cover check's hash) | `msfa` | `5cf001699469da7c176a0fabe4bf6a56eb9f13709acff8b3e578c31a042f5cbb` |
| the page's popovers and limit labels (https://musaffa.com/chunk-R2ZZD2ON.js) | `msfa` | `3aceef92af6b3d41303701d3ce49f8589fcf853b4d564816580d87b31aa45276` |
| stock certificate MSFA-001 (2022-04-20) | `msfa-stock` | `ca5a97ab2141b79c6c9b63eee7b3acae1510e41f4b75f88f757bf4b093dff96a` |
| ETF certificate (2026-05-10 to 2027-05-09) | `msfa-etf` | `8edfa8a73830080ae6e8a07b635eda6c92f28535e031b86be45c99f29b80a1c8` |
| the academy's lessons page | `msfa-acad` | `a9cf27af4f4c3c5a07c27eb7951aeadd133c0ae847ae452d9d867b846b686a89` |
| the sample compliance report (a rendered dialog) | `msfa-sample` | none: no single document bytes; to be saved with its page URL and a hash before the denominator is applied |
| the stock-report tooltip strings | `msfa-tips` | `0cea33e237e368b7440925385b7911a8ba0928acdd19d3d5a10943ee8816a535` |

## `islamicly`

- **Scope (label):** a screening vendor's screen: Islamicly's market-wide certified screen for its own platform, certified
  by its Shariah Control Committee; a thin configuration of `s-and-p-shariah` (its own 2022 post speaks for "RI/Islamicly"
  [ISL-RI][isl-ri] F, and the Annexure's signatories are the Shariah board of Ratings Intelligence [RI-BOARD][ri-board] F,
  the screening provider both S&P texts name, criteria-detail §3).
- **Package:** `islamicly@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`; `edition:
  2026-07-28-annexure`; term prefix `ISL` (nine open terms); launch row 30; label at setup: "a screening platform's
  certified screen; a configuration of S&P Shariah".
- **Current, by both tests:** the publisher's own certificate link, which names no edition, served the Annexure of
  2026-07-28 on 2026-11-15 [ISL-ANNEX][isl-annex] F; and its own list of certificates shows the Master Certificate and the
  half-yearly audit certificates to H1 2026, the last of which places the cycle's changes in the Annexure, with no later
  methodology [ISL-CERTS][isl-certs] F. The retail pages lag or add to the Annexure; the Annexure governs.

| Block | **`islamicly`**: Islamicly Shariah Control Committee, *Annexure to Master Certificate* I-EF12M190, London, 28 July 2026 (the Annexure, A); `edition: 2026-07-28-annexure`, `status: active` [ISL-ANNEX][isl-annex] F; lines and averaging from its *Shariah Screening Criteria For Equities* page (the main page) [ISL-PAGE][isl-page] F; the board's drift ruling [ISL-GRACE][isl-grace] F |
|---|---|
| B1 debt | debt ÷ market value of equity, **36-month average**: **< 30%** (A p5, *Leverage Compliance*), since the board's meeting of 2026-07-28 (< 33% before) [ISL-UPDATE][isl-update] F. Lines in: long-term, short-term and current-portion interest-bearing debt "as disclosed by the company's management", and overdrafts and bridge loans. Lines out: non-interest-bearing operating liabilities, Islamic debt, non-interest-bearing debt, and a sovereign body's non-interest loans. Leases and convertibles open (`ISL-Q4`). No spot test |
| B2 interest-bearing assets | (cash & deposits + interest-bearing securities) ÷ the same 36-month average: **< 30%** (A p5, *Cash Compliance*), reinstated on 2026-07-28 (removed in June 2024). **All cash and deposits counted**; the main page's nine lines (cash in hand and in current accounts, cash and term deposits, short-term interest-based securities, marketable securities, trading investments, short-term government bonds, funds held for trading). Islamic deposits, sukuk held, marketable securities and long-term securities open (`ISL-Q5`) |
| B3 income | (operating-business non-permissible income **including all interest income**) ÷ **Total Income**: **< 5%** (A pp4-5); "Total Income" open (`ISL-Q1`); cumulative, one test with B7; no majority test. An IPO company's tolerance (non-operating interest out) is not taken (`ISL-Q2`) |
| B4 illiquid floor | — |
| B5 purification | dividends × (operating non-permissible income + all interest income + non-permissible investment income + non-permissible non-operating income) ÷ Total Income (A pp5-6; `ISL-Q1`); owed on dividends received; **trading gains out**. `label: purification`, `attribution: revenue_share`. A fund held: `N/A·NOT SOURCED` |
| B6 drift | no band: a breach fails at the next screen. A holding bought compliant that turns non-compliant: **90 days** to exit, gains to day 90 kept, **all gains after day 90 purified** until the sale (the board's ruling, [ISL-GRACE][isl-grace]; `ISL-Q9`). A fail at purchase: `N/A·NOT SOURCED` |
| B7 activities | nine (A pp2-4), as `s-and-p-shariah`'s: alcohol (pubs, bars and restaurants included); conventional financial services, Islamic banks, financial institutions and insurers excepted (`ISL-Q7`); gambling (lottery and casino operations, online gambling, gambling software developers, betting companies, gambling machine manufacturers, gambling promoters, advertisers and marketers, and gambling simulation games); pork (swine feed included); music, pornography and adult entertainment (news, newspapers, sports, children's and educational channels excepted); tobacco and e-cigarettes or vaping, alternatives included; recreational cannabis (medical supervision excepted); advertising of the named and "all other non-Islamic activities", with its agencies and publishers, and *"Advertising means and modes which contravene the tenants of Islam"* (`ISL-Q6`); trading gold and silver as cash on a deferred basis. Test: `revenue_share`, < 5% of Total Income with B3. `entity_scope` not stated (`consolidated`). **No weapons entry**: a retail page's weapons rule, and its other extra rules, are `BORDERLINE` only (`ISL-Q6`) |
| B8 counterparty | — |
| B9 conduct | — |
| B10 receivables + cash | — (the < 49% receivables test was removed in June 2024 and not reinstated) |
| Averaging | moving average daily closing price over the window, adjusted for corporate actions, × total shares outstanding; multi-class and short-history rules as written ([ISL-PAGE][isl-page]); end date and share count date open (`ISL-Q3`) |
| Data basis | each company's latest statement, quarterly, semi-annual or annual, the annual one where all three cover the period (A p4); re-screened daily ([ISL-PAGE][isl-page]) |
| Exceptions | a fully Shariah-compliant company's exemption from B1-B2, stated on the publisher's pages but not in the Annexure: not taken (`ISL-Q8`) |

**A configuration of `s-and-p-shariah`.** `islamicly` is the S&P Shariah eligibility text, as certified by Islamicly's
Shariah Control Committee for its own platform, and differs from `s-and-p-shariah` only in configuration: no band (S&P's
2-point band over three evaluation periods), a holder's 90-day exit, an IPO tolerance (not taken), "Total Income"
undefined, and a purification that counts only non-permissible non-operating income and excludes trading gains. The
Annexure's Islamic-institution exception has two factors, where S&P's has four. One company can pass one and fail the
other on B6 alone. The publisher's retail pages lag or add to the Annexure: one still shows the pre-June-2024 < 33% debt
and < 49% receivables, and one adds a weapons entry [ISL-CRIT][isl-crit] F. The package follows the Annexure, as
`s-and-p-shariah` follows its methodology body.

**Open terms (`ISL`),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim (proposed) |
|---|---|---|
| `ISL-Q1` | "Total Income", the denominator of B3 and B5. The Annexure does not define it. Its IPO line says "total business incomes". The retail pages divide by total revenue, and the main page's unshown modal by total operating income | B3 on two readings, (a) total revenue and (b) total revenue plus all interest income plus other income, decided only where both agree. B5 computed on both, the larger owed (as `SPSH-Q3`) |
| `ISL-Q2` | "IPO company" (B3's tolerance), with no period after listing stated | not taken. B3's main test runs on every company, and one that would pass only through the IPO tolerance is `BORDERLINE` (as `SPSH-Q4`'s exemption) |
| `ISL-Q3` | the 36-month window's end date, and as of when "total number of shares outstanding" is taken | daily closes over the 36 months ending at the last close before the screen date, times shares outstanding from the latest filing's cover, each with its E-id. The multi-class and short-history rules apply as written |
| `ISL-Q4` | B1's lines beyond the main page's four: leases (finance, operating, unclassified), convertibles, hybrids, and the "etc." | count §1's `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`. Keep `islamic_financing`, `sukuk_issued` and non-interest-bearing debt out, as the main page says. Compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `SPSH-Q1`) |
| `ISL-Q5` | B2's "Cash & Deposits": whether Islamic deposits count (the Annexure says all deposits; the "Islamic investments" exclusion is in the main page's hidden box only). Also "Marketable securities" (equity in or out), and long-term interest-bearing securities (the Annexure names no term; the main page lists short-term ones) | all cash and every deposit counted, Islamic ones included (the Annexure's words). Sukuk held out (not interest-bearing). "Marketable securities" and long-term debt securities each on two readings (in; out), decided only where both agree |
| `ISL-Q6` | the retail pages' rules that the Annexure does not state: the retail criteria page's **weapons** entry ("offensive" weapons, materially derived; dual-use case by case) [ISL-CRIT][isl-crit]; the main page's alcohol sub-rules (sales to the alcohol industry; a landlord apportioned by tenants' floor area); its media rule (*"revenue from advertising and media businesses"*); the gold and silver one-third hedging rule; the Annexure's own "all other non-Islamic activities" (advertising); and its *"Advertising means and modes which contravene the tenants of Islam"* (A p4, item 8) | B7 computed on the Annexure's nine entries. A company that passes the Annexure but would fail on one of the retail rules, where its filing shows the line, is `BORDERLINE`, with the rule and its page printed. The retail rules are never a `FAIL` alone. Activities in "all other non-Islamic activities", and advertising means that contravene Islam, are reported unscreened on that axis (§C5's default, as `SPSH-Q6`). `revisable_if`: the Annexure states the rule |
| `ISL-Q7` | B7's Islamic-institution factors: "a mechanism having Shariah scholars", and the board's statement of fully Islamic operation. The main page's detail adds every product certified, every investment Islamic, and every accounting screen passed | excepted from the financial-services entry only where the company's own annual report carries a Shariah supervisory board's report and a board statement of fully Islamic operation (as `FTSEIR-Q2`). B1-B3 run on it as on any company |
| `ISL-Q8` | the fully Shariah-compliant exemption from the accounting screens, on the main page and the retail criteria page, not in the Annexure | not taken: B1-B2 run on every company, and one that would pass only through the exemption is `BORDERLINE` (as `SPSH-Q4`) |
| `ISL-Q9` | B6: the date a holding "turns non-compliant" (the platform's status date, which a fork cannot read) and how the 90 days are counted | day 0 is the first screen date on which the tool's own computation fails a holding that passed at purchase, and 90 calendar days run from it (the ruling's example runs 1 April to 1 July). After day 90, gains on the holding are purified until the sale, each with its E-id |

**Sources (`islamicly`; F, read 2026-11-15).** The Annexure is a scan; its OCR was checked against the page images. The
main page's raw HTML has no stable hash (cache-busting script stamps), so its citation records the extracted text's hash
at build time.

[isl-annex]: https://pic.islamicly.com/certificate/islamicly/Islamicly_Shariah_Stock_Screening_Certification_English.pdf
[isl-page]: https://www.islamicly.com/home/screeningProcess
[isl-grace]: https://blog.islamicly.com/guide-to-halal-investing/stock-changes-shariah-compliance/
[isl-update]: https://blog.islamicly.com/guide-to-halal-investing/important-update-enhancement-to-the-shariah-screening-criteria/
[isl-certs]: https://blog.islamicly.com/certificates/islamicly-stocks-shariah-certificate/
[isl-crit]: https://blog.islamicly.com/screening/
[isl-ri]: https://blog.islamicly.com/guide-to-halal-investing/does-your-halal-stock-screening-app-follow-best-industry-practice/

| Text | Key | sha256 of what was read |
|---|---|---|
| *Certificate of Shariah Compliance* I-EF12M190 (Dubai, 2019-04-30) with its *Annexure to Master Certificate* (London, 2026-07-28); `Last-Modified` 2026-10-08 | `isl-annex` | `9166596ccd6219b8c4417e98d4a0d5c3dc82b558522cf790a827fcdf35fdd2a4` |
| *Shariah Screening Criteria For Equities* (the main page; HTML) | `isl-page` | none stable (the extracted text's hash at build time) |
| *What To Do If a Stock Changes Shariah Compliance?* (the board's 90-day ruling, 2021-02-26) | `isl-grace` | `b840ccf82dae50228c0ec46bd26af9dd9570cace83e04afb97e7d99c3c4c71bd` |
| *IMPORTANT UPDATE: Enhancement to the Shariah Screening Criteria* (the board meeting of 2026-07-28) | `isl-update` | `97c4e2baa82d4b3ce86a8e809f6c101144e6298875078da3292212e53ee21e92` |
| the certificate page (the Master Certificate and the half-yearly audit certificates) | `isl-certs` | `83eaa69f3aaf860c72d791b25a89ac8ba1a750b709db8b68a28af93c09d0ce0e` |
| *Shariah Screening Criteria* (the retail criteria page) | `isl-crit` | `de5a2c2e4b71c8bfd570bc9dff7d5f8327afbfe45f69d4c070a41647347540ce` |
| Islamicly's 2022 blog post on whether halal stock-screening apps follow industry practice (sitemap `lastmod` 2022-11-21; it speaks for "RI/Islamicly") | `isl-ri` | `9179e487722586c01761d3c9ec49ed8b135e6e85b6b223873c597745e2fb6f2a` |

## `edge-alamin`

- **Scope (label):** one fund's screen: the Shariah charter of EDGE AMC's Al-Amin Shariah Consumer Fund (Bangladesh), set by
  the fund's Shariah board and published in full with every ratio's numerator, denominator and window. Its text hopes
  other institutions will take it as an example (p5); it binds one fund. The fund's universe (a Bangladeshi exchange
  index, consumer sectors) is its trust deed's mandate, not the screen, and is not carried.
- **Package:** `edge-alamin@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`; `edition: 2023-02`
  (undated in the text; the file's title field reads "edited 5-2-2023", and the PDF was created 2023-02-13, Dhaka time);
  term prefix `EDGE` (sixteen open terms); launch row 31; label at setup: "one fund's screen (Bangladesh)". B2b and the
  IPO branch print unscreened until core §8.3 step 4 builds them.
- **Current:** the fund's own page links one "Shariah Charter", undated, at a link that names no edition, which served the
  charter on 2026-11-15 [EDGE-PAGE][edge-page], [EDGE-SC][edge-sc] F; the publisher's English summary of 2026-08-19
  [EDGE-BLOG][edge-blog] F and its compliance report for the year to 2026-06-30 [EDGE-CR26][edge-cr26] F restate every
  threshold, the report adding that divestment procedures are still being written into the charter.

The charter is in Bengali; quotes are the Bengali, rendered in English beside them, read from the page images (the PDF's
text layer drops conjuncts). The English summary and the 2026 report confirm B1, B2 and B10 with their 36-month windows
and denominators. The report words B3 as *"should not exceed 5% of total revenue"*, and puts non-permissible income over
total assets in B2b; the summary heads all five tests "36-month average", where the charter gives that window to its
items 1-3 only. The charter governs. B2's lines and B3's Islamic-mode income rest on the Bengali alone (pp. 11, 16-17).

| Block | **`edge-alamin`**: EDGE AMC (Bangladesh), *Shariah policy for buying shares from the capital market*, the Shariah charter of its EDGE Al-Amin Shariah Consumer Fund (Bengali, 22 pp; undated in the text), set by the fund's Shariah board; `edition: 2023-02` [EDGE-SC][edge-sc] F |
|---|---|
| B1 debt | interest-based borrowing **< 25%** of the market capitalization of all the company's shares, **36-month average**, over the 36 months back from the computation date (p3 item 1; p10; p13); Shariah-compliant financing out (p10); lines open (`EDGE-Q1`), sampling open (`EDGE-Q2`); the charter's first step (p8) is to seek companies with no interest borrowing, a holding with any being permitted only temporarily, on need (`EDGE-Q15`, a note) |
| B2 interest-bearing assets | cash plus interest-bearing securities and savings **< 30%** of the same 36-month average (p3 item 3; p13), the line list taken from S&P's (the base from S&P, the ratio from AAOIFI, p13): cash in hand, cash at interest-based banks, three-month deposits, short-term investments and short-term government bonds held for sale, non-Shariah funds held for sale; Islamic investments out (p11); non-earning cash open (`EDGE-Q3`); the same need condition (p11, `EDGE-Q15`) |
| B2b impermissible assets (NEW sub-block, proposed) | haram components and assets **≤ 15% of gross total assets** (p3 item 4; p16); the numerator open (`EDGE-Q4`); the compliance report's wording (non-permissible income over total assets) recorded as a difference, never applied |
| B3 income | interest, other non-Shariah income **and income from Islamic deposits, sukuk and Islamic securities** (a temporary caution, `EDGE-Q6`) **< 5% of total (net) revenue** (p3 item 5; p17); the denominator open between the rule's revenue and its reasoning's profit after VAT before tax (`EDGE-Q5`); no majority test |
| B4 illiquid floor | — (stated: the text weighs and declines a liquid-asset floor and the par rule, following AAOIFI SS 59 cl. 8/1, pp. 18-20) |
| B5 purification | the company's haram income (B3's numerator) from its income statement, owed in proportion to shares, given away without reward, publicity or tax use; a holder who leaves before the statement is published is told the amount afterwards (pp. 17-18); per share or dividend-based, open (`EDGE-Q10`); gains `N/A·NOT SOURCED`; a fund held: the fund's own published figure (q.12(a)). `label: purification`, `attribution: revenue_share` |
| B6 drift | B1 only: a held company's debt risen for temporary reasons is tolerated up to **≤ 33%**; above it the Shariah board decides (p22); interim `EDGE-Q9`; at purchase and on a drift sale `N/A·NOT SOURCED`. The 2026 report records the fund's practice (a breach watched for two quarters or more, then reclassified by the Shariah committee, with no new buys and a six-month grace period to sell): a note, never a value [EDGE-CR26][edge-cr26] |
| B7 activities | core product or service: alcohol and intoxicants, tobacco and narcotics included, through production, import, marketing, packaging and transport; non-halal meat; brothels, pubs, discos, casinos, «হাউজিং» (literally "housing"; read in context as housie, a gambling game: an open reading, `EDGE-Q8`), pornography, hotels where unlawful acts occur; TV and radio channels, cinema, music; work harming Islam and Muslims (`EDGE-Q8`); sole or fundamental business: conventional banks and insurers, MLM and similar *gharar* schemes (p6). Test: `primary_purpose` (`EDGE-Q7`), revenue below it to B3. No weapons or defence entry. Memorandum or articles declaring a haram activity fail (p2 item 4) |
| B8 counterparty | — |
| B9 conduct | a holder able to sway board decisions approves no interest transaction; object to interest borrowing at the AGM and write to the board (p11); the fund speculates not; shares under speculation not bought, a note, never a value (`EDGE-Q11`); margin, short selling, lending, share class: — |
| B10 receivables + cash | accounts receivable **< 49%** of the 36-month average market value of equity, no cash (p3 item 2; p20); which receivables open (`EDGE-Q13`) |
| Data basis | not stated: the latest statements, quarterly where filed (`EDGE-Q12`; the compliance report: monitored quarterly) |
| IPO branch (NEW `applies_to: ipo_subscription`) | B1 interest-based borrowing **≤ 25% of total assets** from the prospectus, up to 33% on a special Shariah opinion (`EDGE-Q14`); B10 and the speculation test off; the rest as above (p4; p21); B2's 36-month denominator does not exist for an IPO (`EDGE-Q16`) |

**Not the same as any held set.** Against the first thirteen sets (their values in criteria-detail §2-§3), its B1 (25% of a 36-month average market
cap) and B2b appear in none; its B2 matches `s-and-p-shariah`'s threshold, window and denominator but leaves Islamic
investments out; its B3 counts Islamic-mode income over a different denominator; its receivables test is the one S&P
Shariah removed in 2023. A company can pass `s-and-p-shariah` and fail here on B1 alone.

**Open terms (`EDGE`),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `EDGE-Q1` | B1's "interest-based borrowing": which lines (leases; non-interest-bearing debt) | as `SPSH-Q1`: count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`; decide only where both agree; `islamic_financing` out |
| `EDGE-Q2` | the 36-month average: daily or month-end values (its end date is stated: the computation date); and a company listed for fewer than 36 months | as `FRIR-Q1`: daily closes and month-end values over the 36 months ending at the run's price date, decided only where both agree; a company listed for fewer than 36 months averaged over the months it has, labelled interim |
| `EDGE-Q3` | B2's non-earning cash: the adopted list names cash in hand and cash at interest-based banks, while p13 counts only interest-based cash | count all cash and deposits except those the filing shows held in Islamic accounts (caution; the adopted list); a silent filing presumed interest-bearing |
| `EDGE-Q4` | B2b's "haram components/assets" | B2's lines (as `EDGE-Q3`), plus holdings of non-compliant shares and funds, plus the identifiable assets of a segment in a B7 activity, over gross total assets; the report's wording (B3's numerator over total assets) recorded beside it, never applied |
| `EDGE-Q5` | B3's denominator: "total (net) revenue" in the rule, net profit after VAT and before tax in its reasoning | as `FTSEIR-Q1`: both readings, total revenue net of indirect taxes and profit before income tax, decided only where both agree; where profit before tax is zero or negative, that reading cannot be computed and the line is `BORDERLINE` |
| `EDGE-Q6` | B3's Islamic-mode income: the text names "this country's" Islamic banks, sukuk and Islamic securities, as a temporary caution | count any income the filing attributes to Islamic deposits, sukuk or Islamic securities, wherever held; `revisable_if: the publisher's board revises it` (p16 says it will once conditions improve) |
| `EDGE-Q7` | B7's test: "fundamental" product or business, with "sole" in the p2 summary for class (2) | §C5's `primary_purpose` reading (largest segment, and more than half of revenue, decided only where both agree); revenue below it goes to B3 |
| `EDGE-Q8` | B7's "harms Islam and Muslims", the "etc." in its lists, the reading of «হাউজিং» as housie, and the board's power to bar any company | as `SCMY-Q2`: reported unscreened on that axis, never inferred; the named activities computed |
| `EDGE-Q9` | B6: "temporary reasons in the normal course of business", and what follows above 33% without a board | a held company with B1 at ≥ 25% and ≤ 33% stays held, with no new buys, printed as drift; above 33% it is `FAIL` (a fork has no board); a new buy needs B1 < 25% |
| `EDGE-Q10` | B5's base: haram income per share × shares held (the charter), or dividends × the company's ratio (the report's practice) | compute both and owe the larger, as `FTSEY-Q1` |
| `EDGE-Q11` | B9's stock-level speculation test | a note, never a value, as `OJK-Q6` |
| `EDGE-Q12` | the data basis for the ratios | as `FRIR-Q3`: the latest statements filed at the screen date (quarterly where filed), the same statements for every numerator, with E-ids |
| `EDGE-Q13` | B10's "accounts receivable": trade only, or trade and other receivables | trade and other receivables (caution) |
| `EDGE-Q14` | the IPO branch's up-to-33% "on a special Shariah opinion" | ≤ 25% decides; above 25% and ≤ 33% is `BORDERLINE`; above 33% is `FAIL` |
| `EDGE-Q15` | the charter's need condition on B1 and B2 (p8, p11): three steps "to be taken in order", the first to seek companies with no interest borrowing (*"প্রথমে চেষ্টা করবে এমন কোম্পানির শেয়ার ক্রয় করতে যারা সুদী লোনের সাথে জড়িত নয়"*), such a company being bought only if none is found, temporarily, on need (*হাজাহ*) | a note, never a value: printed on every B1 or B2 `PASS` whose numerator is above zero ("EDGE-Q15: permitted only temporarily, on need, where no company without interest borrowing serves") |
| `EDGE-Q16` | the IPO branch's B2: point 3 (B2) applies to an IPO (p4 turns off only points 2 and 7), but its denominator, the 36-month average market cap, does not exist before listing | B2 under the IPO branch prints `OPEN` (no denominator), so an IPO subscription cannot `PASS` under this set until the term is decided; the branch is offered only once core §8.3 step 4 builds it |

**Sources (`edge-alamin`; all F, read 2026-11-15):**

[edge-sc]: http://www.edgeamc.com/pdfs/EDGEALAMIN/shariah-charter.pdf
[edge-blog]: http://www.edgeamc.com/blog/shariah-mutual-fund-bangladesh-screening-methodology
[edge-cr26]: http://www.edgeamc.com/pdfs/EDGEALAMIN/Compliance_Report_2026_06_30.pdf
[edge-page]: http://www.edgeamc.com/edge-alamin-shariah-consumer-fund

| Text | Key | sha256 of what was read |
|---|---|---|
| the Shariah charter (Bengali, 22 pp; the set's text) | `edge-sc` | `6750b898ea15d67245216bbc8d39ecd92aa84b3f458a631ed5b2ecb3810e9cb3` (two fetches, the same bytes; read from the page images) |
| the English summary (2026-08-19) | `edge-blog` | `609a77581f4f09ecafb7e1f6fedd3d38a5fe7c0a7a51c9856f9bdb48c5c96601` |
| the Shariah compliance report, year to 2026-06-30 (a scan, OCR) | `edge-cr26` | `e4b2e0c1e47d19d1253b21bf1bb1fe59391fd88bd47a6cb39710fc98d3b24aad` |
| the fund page's document links | `edge-page` | `d1dbf861bac60a4ff94a97718c9d69032170cd22688abd57b8824ab469ce1f2d` |

## `albilad-capital`

- **Scope:** one fund manager's screen. The Shariah controls that the Shariah committee of a Saudi fund manager sets for
  its funds, published as Annex (1) of two public funds' terms. The funds buy Saudi-listed shares only; the
  controls name no market. Label at setup: *a fund manager's committee screen (Saudi)*.
- **Publisher, and who sets it:** Albilad Investment Company ("Albilad Capital"); the Shariah committee appointed for the
  fund.
- **Edition:** `2025-03-10`: a public Saudi equity fund's terms and conditions, issued 2022-12-29, last updated
  2025-03-10, Annex (1) *Al-Dawabit al-Shar'iyya* ("the Shariah controls", p49). Section letters are the terms' Arabic
  letters, transliterated: أ a, د d, ك k, ن n.
- **Current:** by the first test of core §3.3. The manager's own link that names no edition [ALBC-TC][albc-tc] served the
  2025-03-10 terms on 2026-11-15, byte-identical to the regulator's copy [ALBC-TC-CMA][albc-tc-cma]. The same Annex (1),
  word for word, stands in the manager's Saudi equity income fund's terms, last updated 2026-08-17 (pp42-43), at the
  manager's own undated link [ALBC-TC2][albc-tc2]. The manager's Arabic fund pages for the two funds
  ([ALBC-PAGE][albc-page], [ALBC-TC2-PAGE][albc-tc2-page]) were read as linking these files, but no copy of either page
  is saved, so the currency rests on the saved terms at those links alone.
- **Catalogue:** `albilad-capital@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix
  `ALBC` (eleven open terms).

| Block | **`albilad-capital`**: Albilad Investment Company ("Albilad Capital"), Annex (1) *Al-Dawabit al-Shar'iyya* ("the Shariah controls", p49) of a public Saudi equity fund's terms and conditions, issued 2022-12-29, last updated 2025-03-10, served at the manager's own undated link (the regulator's copy byte-identical); set by the Shariah committee appointed for the fund; the same Annex (1), word for word, stands in the manager's Saudi equity income fund's terms (last updated 2026-08-17), whose preamble calls the controls the most prominent of the committee's rulings (*"وأبرزها"*, `ALBC-Q11`); `edition: 2025-03-10` [ALBC-TC][albc-tc], [ALBC-TC2][albc-tc2] F |
|---|---|
| B1 debt | total prohibited financing **≤ 33% of the greater of total assets and the market value of the last 24 months** ("must not exceed", Annex (1) 1); lines not named (`ALBC-Q1`); the 24-month value's averaging, sampling and end date not stated (`ALBC-Q2`); no entry or exit threshold |
| B2 interest-bearing assets | total prohibited investments **≤ 33%** of the same denominator (Annex (1) 1); lines not named (`ALBC-Q3`) |
| B3 income | prohibited revenues **≤ 5% of total revenues** (Annex (1) 1); classes, and interest in or out, not stated (`ALBC-Q4`); "total revenues" with or without other income not stated (`ALBC-Q5`); no majority test |
| B4 illiquid floor | — |
| B5 purification | stated for the fund: the manager disposes of prohibited return as the fund's committee decides (Annex (1) 4), taking the purification amount out of the fund's assets on the committee's recommendation (§10(a)); base, formula and gains not stated (`ALBC-Q9`). `label: purification`, `attribution: revenue_share` |
| B6 drift | on a breach, **no new buys at once**; **sale within 90 days** if there is no loss, no loss meaning the share's price plus dividends distributed is not below the amount paid; **otherwise at most a year**, then sale with or without a loss (Annex (1) 1); no buffer; a trade found non-compliant at the periodic review has its return disposed of (§25(d); `ALBC-Q10`); a drift sale owes `N/A·NOT SOURCED`; the clock's start and the loss test's unit open (`ALBC-Q8`); NEW `edition_change: new_buys_only` (a revised standard applies only to new investments, Annex (1) 5) |
| B7 activities | the company's activity must be permissible (Annex (1) 1); no activity named and no test stated (`ALBC-Q6`); weapons and defence not named; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | stated for the fund as investor: financing ≤ 10% of net asset value, only when necessary, under the committee's standards, for a year at most, no pledge of the fund's assets (§3(k)); cash only in contracts the committee approves; commodity murabaha in permissible goods, with no deferred sale of gold, silver or currencies, no sale before possession, no *'inah*, and the broker barred from disposing of the goods while the fund owns them (Annex (1) 2); sukuk, funds, financial instruments and structured products only as the committee approves (Annex (1) 3); short selling, share lending, share class, fractional shares — |
| B10 receivables + cash | — |
| B11 published list | — (the fund's benchmark, the Albilad Saudi Equity Index, provided by IdealRatings, holds the Saudi shares compliant with these controls; no list is published in the text, §3(n)) |
| Data basis | not stated (`ALBC-Q7`); the committee's control of the fund's trades is periodic, at no stated interval (§25(d)); the fund buys Saudi-listed shares only |
| Exceptions | none stated (no Islamic-institution or REIT exemption) |

**Open terms (`ALBC`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `ALBC-Q1` | B1's "total prohibited financing": which lines | count §1's `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; `islamic_financing` and `sukuk_issued` out; `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree (as `SPSH-Q1`) |
| `ALBC-Q2` | "the market value of the last 24 months": an average or not, daily or month-end values, and the end date | the 24-month average market capitalisation on daily and on month-end values, ending at the run's price date; the denominator is the greater of that average and total assets on each reading; decided only where both agree (as `FRIR-Q1`) |
| `ALBC-Q3` | B2's "total prohibited investments": which lines | count `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` of any term and `loans_and_notes_receivable`; `cash_non_earning`, `cash_islamic_account`, `deposits_islamic` and sukuk held out; a silent filing presumed interest-earning (T4, as DIC's); `equity_securities` in companies that fail this set computed in and out, decided only where both agree |
| `ALBC-Q4` | B3's "prohibited revenues": which classes, and whether interest income counts | interest income counted (caution, T4), with revenue from `ALBC-Q6`'s activities; any other class per §C5 |
| `ALBC-Q5` | B3's "total revenues": revenue alone, or revenue plus other income | both readings (interest included in the second), decided only where both agree (as `FTSEIR-Q1`) |
| `ALBC-Q6` | B7's "permissible activity": no list and no test | `core business` on §C5's two readings (the largest reported segment; more than half of revenue), decided only where both agree, over the activities every held religious set with a list names (interest-based finance and conventional insurance, alcohol, pork, gambling, adult entertainment); any other activity reported unscreened on that axis (§C5's default, as `SPSH-Q6`); revenue from them below the core line counts in B3 |
| `ALBC-Q7` | the data basis and review timing: which statements, as of when | the latest statements filed at the screen date (quarterly where filed, else annual), the same statements for every numerator and for total assets, with E-ids (as `FRIR-Q3`) |
| `ALBC-Q8` | B6's clock and loss test: when the 90 days and the year start, and whether "loss" is per lot | the clock starts at the first run that computes the breach; the test is per lot, the day's close plus dividends received on that lot against its cost; the sale is due within 90 days where the lot shows no loss on some day in them, else on the first later day it shows none, and by day 365 in any case; printed as the tool's reading |
| `ALBC-Q9` | B5's "prohibited return" for a holder of the shares: base, formula, gains | print "purification as the committee decides (Annex (1) 4)", the amount computed as dividends × the company's own B3 share and labelled `interim` (core §3.7: B5 is never filled from another set); gains `OPEN` |
| `ALBC-Q10` | what a trade found non-compliant owes: "the return of that trade" | dividends and realised gain on that trade both given away (caution, T4), labelled `interim` |
| `ALBC-Q11` | whether Annex (1) is the committee's whole standard: the second fund's terms open it with *"يلتزم مدير الصندوق بالأحكام والضوابط الصادرة من لجنة الرقابة الشرعية للصندوق في جميع تعاملات الصندوق، وأبرزها ما يأتي"* ("the manager abides by the committee's rulings and controls in all the fund's dealings, the most prominent of them the following") | the annex's controls are applied as stated; every verdict line prints that the annex is published as the most prominent of the committee's rulings, never as its whole standard |

- **`albilad-capital` is a fund manager's committee screen, published as the most prominent of its rulings.** The same
  annex stands in two of the manager's funds' terms, the later updated in 2026, so it is the committee's standard for the
  manager's funds, not one fund's; every verdict line prints `ALBC-Q11`'s reading. Its nearest held set is
  `ftse-idealratings` (B1 and B2 over the greater of total assets and a 24-month market value, at 33%); it differs on B3's
  denominator, B7 (a rule with no list), and B6, a sale window that turns on a loss test: no new buys at once, a sale within
  90 days where the holding shows no loss, otherwise within a year. `dfm-shares` (4.4.1) states the same kind of window at
  0 and 30 days. Its rule that a revised standard binds new investments only (Annex (1) 5) is NEW
  `edition_change: new_buys_only`: under core §3.3's versioning, a fork that moves to a newer version of this set keeps
  earlier buys on the edition they were bought under, if they still pass it, and the verdict line prints
  `held under <earlier edition> (ALBC Annex (1) 5)`.

**Sources** (criteria-detail §8 and the core's list; F, read in full on 2026-11-15):

[albc-tc]: https://www.albilad-capital.com/Documents/Albilad%20Freestyle%20tc.pdf
[albc-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0581-1-23-043.pdf
[albc-page]: https://www.albilad-capital.com/ar/AssetManagement/pmf/Pages/freestyle.aspx
[albc-tc2]: https://www.albilad-capital.com/Documents/T%26Cs.pdf
[albc-tc2-page]: https://www.albilad-capital.com/ar/AssetManagement/pmf/Pages/ithmar.aspx

- The terms, 52 pp., Arabic, at the manager's link and the regulator's, the same bytes: sha256
  `0d6c3e38273d0bb07ba66f30f8cadea5b9c13ed8881d0492851667ef900221f5`; pp11, 14, 25 and 49 checked as images.
- The second fund's terms, 46 pp., last updated 2026-08-17, Annex (1) at pp42-43: sha256
  `bef181404d6c0cdccaff0a0f5a22e726cec7865e836fdf9eec48b4e0563a2162`.

## `meethaq-oman`

- **Scope:** one fund's screen. The Shariah guidelines of one Omani equity fund, set by its Shariah Supervisory Board.
  Its cover prints the Board's 2024 decision to rely on the S&P Shariah index (`MTHQ-Q14`). Label at setup: *one fund's
  screen (Oman)*.
- **Publisher, and who sets it:** Meethaq Islamic Banking (Bank Muscat's Islamic window, Oman); the fund's Shariah
  Supervisory Board.
- **Edition:** `2026-07-21`: the *Meethaq Equity Fund* prospectus of 21 July 2026, §4.5 *"The Shariah guidelines of the
  Fund"*, unchanged since the 26 June 2024 edition [MTHQ-P-2024][mthq-p-2024], [MTHQ-P-AR-2024][mthq-p-ar-2024] F; the
  Arabic text prevails.
- **Current:** by the first test of core §3.3: the publisher's links that name no edition serve the 2026-07-21 prospectus in
  English and Arabic [MTHQ-P][mthq-p], [MTHQ-P-AR][mthq-p-ar] F, from its fund page [MTHQ-FUND][mthq-fund]. The re-issue
  followed the unitholders' extraordinary general meeting of 22 June 2026, which amended only the single-issuer limit (10%
  to 15% of NAV) [MTHQ-EGM][mthq-egm] F. The fund's restated Article 12 requires an extraordinary resolution and the FSA's
  consent for any change to the investment policy, and its MSX disclosures of 2024-09 to 2026-11, as read on 2026-11-15,
  record none on the screen [MTHQ-MSX][mthq-msx] F (the read's finding: the listing itself is not saved).
- **Catalogue:** `meethaq-oman@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix `MTHQ`
  (fourteen open terms).

| Block | **`meethaq-oman`**: Meethaq Islamic Banking (Bank Muscat's Islamic window, Oman), *Meethaq Equity Fund* prospectus, §4.5 *"The Shariah guidelines of the Fund"*, set by the fund's Shariah Supervisory Board; prospectus of 21 July 2026 (§4.5 unchanged since the 26 June 2024 edition, approved by Oman's Financial Services Authority, Administrative Order KH/38/2024; re-issued after the unitholders' extraordinary general meeting of 22 June 2026, which amended only the single-issuer limit, from 10% to 15% of NAV [MTHQ-EGM][mthq-egm] F); the Arabic text prevails; `edition: 2026-07-21` [MTHQ-P][mthq-p], [MTHQ-P-AR][mthq-p-ar] F |
|---|---|
| B1 debt | interest-bearing debts, long- and short-term, **≤ 30% of the company's market capitalization** ("should not exceed", §4.5(2)); lines not named (`MTHQ-Q1`); window and date not stated (`MTHQ-Q2`); no entry or exit threshold; screened before every investment |
| B2 interest-bearing assets | interest-bearing **deposits**, long- and short-term, **≤ 30% of market capitalization** (§4.5(2)); securities and money-market funds not named (`MTHQ-Q3`); window `MTHQ-Q2` |
| B3 income | total haram income, **interest income included**, **≤ 5% of total income** (§4.5(2)); other classes and "total income" not defined (`MTHQ-Q4`); no majority test |
| B4 illiquid floor | — (the liquidity test is B10) |
| B5 purification | per share: the company's total prohibited income ÷ its total shares × the shares held (§4.5(4)); the fund donates it after the Board approves and tells unitholders the amount; the income period, the payer and gains not stated (`MTHQ-Q13`). `label: purification`, `attribution: revenue_share`; a fund held: `N/A·NOT SOURCED` |
| B6 drift | `N/A·NOT SOURCED`: no buffer, sale rule or grace stated; each investment screened before it is made (§4.5(2)); the Board audits the fund's investments quarterly and periodically updates its approved list (§4.5 role 4, item 3) |
| B7 activities | alcohol; tobacco; gambling; pork; non-halal meats and poultry (`MTHQ-Q9`); conventional banking, insurance and interest-related financial services; pornography, its production or distribution; and *"any activity contrary to Shariah principles as determined by the Shariah Supervisory Board"*, after *"such as"* (`MTHQ-Q10`) (§4.5(1)). Test: the text attaches *"generating income from"* to its first list (alcohol to poultry), against B3's 5% (`MTHQ-Q8`); the finance entries and pornography are named with no test of their own (`MTHQ-Q8`'s interim); weapons and defence, music: not named; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | stated for the fund as investor: no assets involving interest-based transactions, no forward currency contracts, no derivatives (futures, options, CFDs), no non-conforming collective schemes (§4.5(1)); borrowing ≤ 10% of NAV (§2.3(3)); margin, short selling, share lending, share class, fractional shares — |
| B10 receivables + cash | aggregate liquid assets, **receivables included**, **≤ 67% of total assets** (§4.5(2); the text reads "of the Fund" in both languages, `MTHQ-Q6`; "liquid assets" `MTHQ-Q5`); **on breach not an exclusion:** the shares are bought and traded only under the Shariah rules of money exchange, not stated (`MTHQ-Q7`; NEW `on_breach: sarf_rules`) |
| B11 published list | — (the Board's approved list is not published, §4.5(3); benchmark: the S&P GCC Shariah Index, §2.2) |
| Data basis | not stated (`MTHQ-Q12`); each investment screened before purchase (§4.5(2)) |
| Exceptions | the ratio screens (B1-B3, B10) do not apply to a company run entirely on Shariah principles, described as *"typically"* conducting all transactions under Shariah and keeping a Shariah supervisory board (§4.5, after item 2; `MTHQ-Q11`); B7 still applies |
| Cover note | the fund's Board decided in 2024 to *"rely on the S&P Shariah index to determine the Shariah compliance of companies"* (decision 91/2024, its FY2024 annex [MTHQ-SSB24][mthq-ssb24] F); the set applies §4.5's ratios, never S&P's values (`MTHQ-Q14`) |

**Open terms (`MTHQ`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `MTHQ-Q1` | B1's "interest bearing debts, including long-term and short-term debts": which lines | as `SPSH-Q1`: count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; `islamic_financing` and `sukuk_issued` out; `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree |
| `MTHQ-Q2` | "market capitalization": spot or an average, and as of when (B1, B2) | as `FCNA-Q1`: each candidate window computed (spot at the run's price date, and the trailing averages the template computes), decided only where all agree |
| `MTHQ-Q3` | B2 names deposits only: whether interest-bearing securities and money-market funds count | `deposits_interest_bearing` of any term counted; `cash_non_earning`, `cash_islamic_account` and `deposits_islamic` out; a filing that does not split cash from deposits presumed interest-earning (T4, as DIC's); `debt_securities`, `government_securities`, `commercial_paper` and `money_market_funds` computed in and out, decided only where both agree |
| `MTHQ-Q4` | B3's "total haram income" beyond interest, and "total income" | numerator: all interest income plus revenue from B7's activities and any class the vocabulary marks non-compliant; denominator on two readings, total revenue and total revenue plus other income (interest included), decided only where both agree (as `FTSEIR-Q1`) |
| `MTHQ-Q5` | B10's "aggregate liquid assets (including receivables)": which lines | two readings: (a) cash, deposits and receivables (trade, other, loans and notes), `fr-idealratings`' lines; (b) (a) plus debt securities, money-market funds and other short-term investments; decided only where both agree |
| `MTHQ-Q6` | B10's denominator, "total assets of the Fund" in both languages | the company's total assets: the clause's own consequence names "the underlying shares", the ratios screen each investment before it is made, and the text's cross-references slip elsewhere (its "Section 7.5" is §4.5); printed as the tool's reading; the fund-level reading screens no company and is not computed |
| `MTHQ-Q7` | B10's consequence: "acquired and traded according to the Shariah rules governing money exchange transactions", rules not stated | above 67% the B10 line is `BORDERLINE`, never `PASS` or `FAIL`, printing "liquid assets above 67%: under meethaq-oman, buy and trade only under the rules of money exchange (§4.5(2)); not tested by the tool" |
| `MTHQ-Q8` | B7's test: the text attaches "generating income from" (any income) to its first list only (alcohol to poultry), against B3's 5% of haram income; the finance entries and pornography carry no test of their own | two readings, for the first list and for pornography: (a) any revenue from a listed activity fails (`any_tie`); (b) that revenue counts in B3's 5% (`revenue_share` with B3); decided only where both agree; conventional banking, insurance and interest-related financial services taken as sector entries on §C5's core-business readings |
| `MTHQ-Q9` | "non-halal meats, and poultry"; "interest-related financial services" | poultry read as non-halal poultry: meat and poultry not slaughtered under Islamic rules, mapped to `act_food_non_halal`, the closest activity id (as `ftse-idealratings`' food line); the finance lines mapped to conventional finance and conventional insurance, takaful and Islamic finance out; printed as the tool's reading |
| `MTHQ-Q10` | B7's open class: "such as", and "any activity contrary to Shariah principles as determined by" the Board | §C5's default, as `ftse-yasaar`'s non-exhaustive list: a revenue line the vocabulary marks non-compliant under no listed name is reported unscreened on that axis |
| `MTHQ-Q11` | the exemption: "companies operating entirely on Shariah-compliant principles", its two markers introduced by "typically" | as `FTSEIR-Q2`, by caution: exempt from B1-B3 and B10 only where the company's own annual report carries a Shariah supervisory board's report on all its operations; otherwise screened; B7 always applies |
| `MTHQ-Q12` | the data basis: which statements, as of when | as `FRIR-Q3`: the latest statements filed at the screen date (quarterly where filed, else annual), the same statements for every numerator and for total assets, with E-ids; every buy screened at the run before it |
| `MTHQ-Q13` | B5's income period, who owes it, and gains | the company's financial year; owed by the holder at the company's financial-year end, the year's per-share amount × shares held (the Board's own principle for its bank's share holdings, decision 48/2025 [MTHQ-SSB25][mthq-ssb25] F, which allowed pro-rating by days held as an exception); labelled `interim`; gains `OPEN` |
| `MTHQ-Q14` | how the Board's decision 91/2024 (rely on the S&P Shariah index to determine compliance) combines with §4.5's ratios | the set applies §4.5's ratios (the FSA-approved text, re-issued 2026-07-21 unchanged). The fund's Article 12, as restated by the EGM of 2026-06-22, requires an extraordinary resolution of unitholders and the FSA's consent for any change to the investment policy [MTHQ-EGM][mthq-egm] F, and the fund's MSX disclosures of 2024-09 to 2026-11, as read on 2026-11-15, record none on the screen [MTHQ-MSX][mthq-msx] (the read's finding: the listing itself is not saved). Its audited annual filings there (FY2024, FY2025) carry no Shariah Supervisory Board certificate and name no screen, so they do not settle the term [MTHQ-AR24][mthq-ar24], [MTHQ-AR25][mthq-ar25] F. 91/2024 printed in the cover as information; an operator who wants the fund's practice enables `s-and-p-shariah` too, under an intersection policy; never filled from it; `revisable_if`: a Meethaq text states that the S&P index replaces §4.5's ratios, or the Board's annual certificate (prospectus §4.5, role 5) names the screen it audits against |

- **`meethaq-oman` is one fund's published screen.** Its B1-B3 are `aaoifi-ss21`'s values (30% of market capitalization on
  debt and on deposits, 5% of income, interest counted). What is its own is the 67% liquid-assets ceiling with receivables
  in, and its consequence: above it the shares are bought and traded only under the rules of money exchange, a condition
  on trading, not an exclusion (`MTHQ-Q7`). `aaoifi-ss21`'s 3/19 (shares trade without those rules only where tangible
  assets, usufructs and rights are at least 30% of total assets) and `dfm-shares`' B4 (an all-cash or all-debt company takes
  the rules of cash and debts) carry the same consequence on other triggers, so NEW `on_breach: sarf_rules` serves B4 and
  B10 alike. Its exemption for a company run wholly on Shariah principles lifts B1-B3 and B10, never B7 (`MTHQ-Q11`), the
  exemption three held sets state in other words (NEW shared id `shariah_run_company`). The fund purifies in practice: its
  audited FY2025 statements carry a purification expense [MTHQ-AR25][mthq-ar25] F, which sets no value. The Board's annual
  certificate (prospectus §4.5, role 5), which would decide `MTHQ-Q14`, is not on the MSX site, where the fund's audited
  FY2024 and FY2025 filings hold the statements, notes, chairman's statement and MD&A only, and is not linked by Meethaq.

**Sources** (criteria-detail §8 and the core's list; F, read 2026-11-15):

[mthq-p]: https://www.meethaq.om/en/about/Documents/Prospectus_Meethaq_Equity_Fund_EN.pdf
[mthq-p-ar]: https://www.meethaq.om/en/about/Documents/Prospectus_Meethaq_Equity_Fund_AR.pdf
[mthq-fund]: https://www.meethaq.om/en/Pages/equityfund.aspx
[mthq-ssb24]: https://www.meethaq.om/en/about/Documents/Fatwas/ME-Shariaa-Board-Fatwas-V1-April-2025.pdf
[mthq-ssb25]: https://www.meethaq.om/en/about/Documents/Fatwas/Meethaq_Shariaa_Board_Fatwas_2026.pdf
[mthq-p-2024]: https://web.archive.org/web/20251210055023id_/https://www.meethaq.om/en/about/Documents/Prospectus_Meethaq_Equity_Fund_EN.pdf
[mthq-p-ar-2024]: https://web.archive.org/web/20240814043711id_/https://www.meethaq.om/en/about/Documents/Prospectus_Meethaq_Equity_Fund_AR.pdf
[mthq-msx]: https://www.msx.om/snapshot.aspx?s=MEF&t=f
[mthq-ar25]: https://www.msx.om/MSMDOCS/FinancialReports/MEF_2025_Yearly%20(Audited)_e.zip
[mthq-ar24]: https://www.msx.om/MSMDOCS/FinancialReports/MEF_2024_Yearly%20(Audited)_e.zip
[mthq-egm]: https://www.msx.om/MSMDocs/Images/NewsDocs/MEF-07072026-54.pdf

- The prospectus, English, 76 pp., read in full: sha256 `02faffb5cc4c192085e537a5339057c53de892cdf97c545ab0795f36882375a2`;
  Arabic, 81 pp., the official text, §4.5 read and PDF p38 checked as an image:
  `fa5f4cc74aff7a6ee046e2b784e3b6c0614cba95f8e1e1ee3e14a6ebeb44f8a8`.
- The 2024 editions, from the web archive's raw captures: English `0c86109110f1110f02a99df8b39f9c0a3d86c2e958d61bd3adeb08cfc94ee350`,
  Arabic `abaa3c531b9d00d71403bbd2a76c203d0cef1fc6c725aefca0a8875af8555123`.
- The Board's annexes for FY2024 (decision 91/2024) `4bcbb83601ffb206107f8ab73995aa3909ca54b43fe18e97c8e5647655edc332`
  and FY2025 (decision 48/2025) `3b07ce270d1b1b682ae443c3f0954c6f9b2c75a3b987ea0f259df6f39be07c96`.
- The fund's MSX page, with its financial reports and news for 2024-2026 (read 2026-11-15, not saved: its lists are the
  read's finding, with no copy kept); the audited FY2025 filing
  `a0d761cbbbb4b8ab8ea4409c71c18b6cfcc6273e2510524aaa5608e931f7b775` and FY2024
  `324f7985b3572b5e8af73562dc4add187a7e4f855e6ee05ebd787457164367ae`, each a zip of 11 PDFs; the EGM minutes, an
  image-only scan transcribed from its page images, `120e3ffd3d969bb3ad39f7dd9eda78ec5ca513bacb6bef614d81b2743b345a56`.
- For §8's "not reached" list (not needed to ship; it would decide `MTHQ-Q14`): the Meethaq Equity Fund's Shariah
  Supervisory Board annual certificate (prospectus §4.5, role 5): not on the MSX website, where the fund's audited FY2024
  and FY2025 filings hold the statements, notes, chairman's statement and MD&A only and its 2024-2026 disclosures list no
  Board report, and not linked by Meethaq; only the fund can supply it.

## `taurus-ethical`

- **Scope:** one fund's screen. The Ethical Investment Framework of one Indian equity fund, whose exclusions follow
  Shariah and Jain principles together, with its Shariah advisor's purification rule. Label at setup: *one fund's Shariah
  and Jain screen (India); its meat, poultry and leather exclusions are the fund's*.
- **Publisher, and who sets it:** Taurus Asset Management Company Ltd, the fund manager, which applies the framework
  (trustee-approved, in the fund's Scheme Information Document); its Shariah advisor, ShariahCap Advisors LLP, guides where
  the framework is silent and certifies the fund each year.
- **Edition:** `2025-11-28+add13-2026-03-06+add06-2026-09-30+cert-2026-07-07`: the *Scheme Information Document, Taurus
  Ethical Fund*, dated 2025-11-28, its "Ethical Investment Framework" (pp. 41-42), with addenda 13/2025-26 (2026-03-06) and
  06/2026-27 (2026-09-30), and the advisor's certificate SC/TAMCO/2026/01 (2026-07-07) for B5.
- **Current:** by the first test of core §3.3: the SID was served at both of the publisher's links, the same bytes
  [TAURUS-SID][taurus-sid], [TAURUS-SID-FUND][taurus-sid-fund], linked from its SID list and fund page
  [TAURUS-SIDS][taurus-sids], [TAURUS-FUND][taurus-fund]; the publisher's addenda lists for 2025 and 2026
  [TAURUS-ADDENDA][taurus-addenda] show two later addenda that change the scheme's features (13/2025-26, 06/2026-27),
  both read, neither changing a block; the other later notices are administrative.
- **Catalogue:** `taurus-ethical@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix
  `TAUR` (ten open terms).

| Block | **`taurus-ethical`**: Taurus Asset Management Company Ltd, *Scheme Information Document, Taurus Ethical Fund*, dated 2025-11-28, its "Ethical Investment Framework" (pp. 41-42), with addenda 13/2025-26 (2026-03-06) and 06/2026-27 (2026-09-30), and its Shariah advisor's certificate SC/TAMCO/2026/01 (2026-07-07) for B5; `edition: 2025-11-28+add13-2026-03-06+add06-2026-09-30+cert-2026-07-07` [TAURUS-SID][taurus-sid], [TAURUS-ADD13][taurus-add13], [TAURUS-ADD06][taurus-add06], [TAURUS-CERT][taurus-cert] F |
|---|---|
| B1 debt | interest-bearing borrowing and debt **≤ 25% of total assets** (Framework 2, p. 42): *"Interest-bearing borrowing and debt of the company should not exceed 25% of the company's total assets."* Lines not listed (`TAUR-Q2`); no window or averaging stated (`TAUR-Q5`) |
| B2 interest-bearing assets | **—** (`status: absent`): the financial screen is a closed list of two criteria (p. 42) |
| B3 income | interest and interest-linked income ÷ total income **≤ 4%** (Framework 2, p. 42). Interest only: any income from a B7 activity fails B7 instead. "Interest-linked" `TAUR-Q3`; "total income" `TAUR-Q4`. No imputed return, no majority test. The framework calls itself *"In line with BSE500 Shariah Index criteria"*; that index's August 2026 methodology states < 3% of total revenue on all non-permissible revenue, interest included, since 2025-09-19 (< 4% before) [BSE500SH-M][bse500sh-m] F, so the SID's 4% is the index's earlier value, on another numerator and denominator; the SID's value is carried (`TAUR-Q10`) |
| B4 illiquid floor | — |
| B5 purification | not in the SID. The advisor's certificate: the interest income of the fund's investee companies attributable to the fund, ÷ average units outstanding ÷ 365, gives a rate per unit per day. Each holder owes units held × rate × days held: *"Purification Amount = Number of Units Held x 0.0011001 x Number of Days Units Held"* (FY 2024-25) [TAURUS-CERT][taurus-cert] F. For a company held directly, the holder's share of its interest income, by days held (`TAUR-Q8`). Gains: `N/A·NOT SOURCED`. A fund held: the fund's own published rate (q.12(a)). `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer; a holding that fails is *"removed from the portfolio within a stipulated timeframe"* (p. 42), the timeframe not stated (`TAUR-Q7`). At purchase, and what a drift sale owes: `N/A·NOT SOURCED` |
| B7 activities | `test: any_tie`, the text's *"drive income from"* and *"deriving income from"* (pp. 41-42): alcohol; gambling; tobacco; vulgar entertainment; film exhibition; media broadcasting and content; film production and distribution; mainstream or conventional financial service providers; narcotic substances; meat, poultry and leather industries. Scope words: `TAUR-Q6`. The SID's strategy section (p. 22) adds, on a sector test, animation content providers, non-halal food and beverages, animal products, weapons and "anything largely harmful to society": a company failing on these alone is `BORDERLINE` (`TAUR-Q1`). **Weapons and defence:** not in the framework. **Music:** reached through media content. The exclusions follow Shariah and Jain principles together |
| B8 counterparty | — |
| B9 conduct | the fund's own rules (p. 20): no short selling or securities lending; no equity derivatives for non-hedging purposes; no securitised debt, corporate-debt repo, credit default swaps or interest-rate hedging. Hedging and interest-bearing cash are not ruled on (`TAUR-Q9`; interim: no derivatives, interest-bearing cash off and any interest given away, common shares only) |
| B10 receivables + cash | — |
| B11 | — |
| Data basis | not stated (`TAUR-Q5`; interim: the latest audited annual consolidated statements, for a US filer the latest 10-K, no averaging) |

**Open terms (`TAUR`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `TAUR-Q1` | Two sets of exclusions in one SID: the framework's (an income test, pp. 41-42) and the strategy section's "Shariah Principles" and "Jainism Principles" lists (a sector test, p. 22). Only the strategy lists name animation content providers, non-halal food and beverages, animal products beyond meat, poultry and leather, weapons, and "anything largely harmful to society" | The framework's entries are applied as written (`any_tie`). The strategy-only entries are computed as `primary_purpose` entries (§C5's two readings), and a company that fails on them alone is `BORDERLINE`. "Anything largely harmful to society" is reported unscreened on that axis (§C5's default), and the line says so |
| `TAUR-Q2` | B1's "interest-bearing borrowing and debt": which lines | Count §1's `loans`, `bonds`, `convertibles`, `hybrid` (at principal), `finance_lease` and `deposits_accepted`. `islamic_financing` and `sukuk_issued` are out, being not interest-bearing. Compute with and without `operating_lease` and `lease_unspecified`, and decide only where both agree |
| `TAUR-Q3` | B3's "interest-linked income" | `rev_interest`, operating and non-operating, gross, is always counted. `rev_late_charges` and NEW `rev_interest_bearing_investment_income` (dividends and gains on debt funds and debt securities) are computed in and out, and the verdict is decided only where both agree |
| `TAUR-Q4` | "Total income", B3's denominator. In Indian accounts it is a statement line: revenue from operations plus other income | Revenue plus other income, interest included. Compute also on revenue alone, and decide only where both agree (as `NTASIS-Q4`) |
| `TAUR-Q5` | The data basis: which statements, as of when, and whether anything is averaged | The latest audited annual consolidated statements (for a US filer, the latest 10-K): year-end balances for B1, the fiscal year's flows for B3, no averaging. Labelled the template's reading, as `SCMY-Q1` is |
| `TAUR-Q6` | B7's scope words. "Vulgar entertainment" and "media broadcasting and content" have no edges. "Narcotic substances" may or may not reach licensed medicines. For meat, poultry and leather, the text does not say which links of the chain count. "Mainstream/conventional financial service providers" leaves out Islamic ones | Each name is mapped to the closest activity id (the ids ethics-sets §1 gains for this set). `chain`: every link where the filing shows revenue from the activity, since "derive income from" names none. Revenue the filing does not split prints `OPEN`, never zero without saying so. Licensed medical narcotics are computed in and out, and the verdict is decided only where both agree. A segment or described line of business that lends, insures, brokers or manages assets conventionally counts. Treasury interest does not count (it is B3's), nor does a provider whose own filing carries a Shariah board's report on all its operations |
| `TAUR-Q7` | B6's exit timeframe ("stipulated timeframe", p. 42; "prescribed time limit", p. 22) | The verdict is `FAIL` at the first failing screen, with no buffer. The line prints "exit timeframe not stated by the set". What a sale owes: `N/A·NOT SOURCED` |
| `TAUR-Q8` | B5's "interest income attributable to" the holding, and its period. The certificate gives the fund's total, not the method. It is published a year late (FY 2024-25's rate, in the FY 2025-26 certificate) | For a company held directly: (its interest income for the fiscal year ÷ weighted shares outstanding) × shares held × days held in that fiscal year ÷ days in it. The base is `TAUR-Q3`'s narrow reading, `rev_interest` only, as the certificate says "interest income". Gains `N/A·NOT SOURCED`. The line is labelled `interim` |
| `TAUR-Q9` | B9 rules the current SID does not state: derivatives used for hedging, and interest-bearing cash. The no-interest cash rule was dropped in March 2025, and the general restriction 6 permits bank deposits. The KIM's stale risk factors allow derivatives, lending and short selling | No derivatives. Interest-bearing cash is off where it can be switched off, and any interest received is given away in full. Common shares only. These follow caution (T4), as `dic-screen`'s interims do |
| `TAUR-Q10` | The label "In line with BSE500 Shariah Index criteria" (p. 42), and the KIM's stale statement that the fund invests only in the BSE 500 Shariah compliant universe (the KIM, p. 6) | The SID's stated values govern. Checked on 2026-11-15 against the index's own methodology (BSE Index Services, August 2026): B1 agrees in value (25% of total assets; the index's comparator is <); the index's B3 has been < 3% of total revenue on all non-permissible revenue, interest included, since 2025-09-19 (< 4% before), and its B7 is a core-business test. So the label is out of date, and no index value is carried into this set; the index's screen is its own set, bse500-shariah. Index membership is index construction and is not carried; an Indian index's universe cannot hold a US filer anyway. The set's description prints the label and this comparison |

- **`taurus-ethical` is one fund's published screen.** Taurus Asset Management Company Ltd brought the Ethical Investment
  Framework into the fund's SID from 2025-03-06 (addendum 24/2024-25 [TAURUS-ADD24][taurus-add24] F). Before that, the
  fund bought from the BSE 500 Shariah index's universe on a Shariah advisor's list. The fund manager applies the
  framework. The fund's Shariah advisor, ShariahCap Advisors LLP, gives guidance where the framework is silent, has no
  role in investment decisions, and certifies the fund each year against guidelines it does not publish
  [TAURUS-CERT][taurus-cert] F.
  - The edition is current under the core's §3.3. The SID was served at both of the publisher's links, the same bytes.
    The publisher's addenda lists for 2025 and 2026 [TAURUS-ADDENDA][taurus-addenda] F show two later addenda that change the
    scheme's features (13/2025-26, 06/2026-27), both read, neither changing a block; the other later notices are
    administrative.
  - The fund's KIM of the same date still describes the pre-2025 universe [TAURUS-KIM][taurus-kim] F. The SID governs
    (`TAUR-Q10`). Its label, "In line with BSE500 Shariah Index criteria", was checked against the index's own August 2026
    methodology [BSE500SH-M][bse500sh-m] F: the 25% ceiling on total assets agrees in value, and the index's income test
    has been 3% of total revenue on all non-permissible revenue since 2025-09-19, so the SID's 4% is the index's earlier
    value.
  - No held set uses a 25% debt ceiling on total assets, a 4% interest-only income test, or a zero-tolerance activity
    list.

**Sources** (criteria-detail §8 and the core's list; F, read 2026-11-15):

[taurus-sid]: https://www.taurusmutualfund.com/sites/default/files/2025-11/SID_Ethical_Fund.pdf
[taurus-sid-fund]: https://www.taurusmutualfund.com/sites/default/files/2025-06/SID_Ethical_Fund.pdf
[taurus-sids]: https://www.taurusmutualfund.com/sid
[taurus-fund]: https://www.taurusmutualfund.com/taurus-ethical-fund
[taurus-addenda]: https://www.taurusmutualfund.com/addendum-notices
[taurus-add24]: https://www.taurusmutualfund.com/sites/default/files/2025-03/addendum_04_03_2025.pdf
[taurus-add13]: https://www.taurusmutualfund.com/sites/default/files/2026-03/addendum_06_03_2026.pdf
[taurus-add06]: https://www.taurusmutualfund.com/sites/default/files/2026-10/addendum_30_09_2026.pdf
[taurus-kim]: https://www.taurusmutualfund.com/sites/default/files/2025-06/KIM_Ethical_Fund.pdf
[taurus-cert]: https://www.taurusmutualfund.com/sites/default/files/2026-07/Taurus_Shariah_Audit_Certificate_2025_26_0.pdf
[bse500sh-m]: https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf

- The SID, 86 pp., read in full, served the same bytes at both links: sha256
  `548577c347ec4254bb07ea07ce86b1231209e65a7ebf790e36d2bde35f4a9440`.
- The certificate, a 2-page scan: `f16cf06b513782f4b0a0d163ce33893310c8e009a40c2183b16de9b8653d6a5f`.
- The addenda: 24/2024-25 `3b671603d3be179e3920e690c78ade773b4fd2d682650e98cd8366d05440ef2f`; 13/2025-26
  `3444146962054939325296e5d49dadfb8a27f7861c8a08a8bf87dc3abaf6b07e`; 06/2026-27
  `1f8d8cf1a1ae1af5dff4d0661ae78cc648140ba3767fa60e6c899da018687fde`.
- The KIM: `ecf9f26bcead358893a5cf627da3e68462d0f885b5ab4956dae0cf191945b3b3`.
- The pages (HTML as served): the SID list `4f777af121c0e45e1d73e87ac822f3aa66ef82a41ed1a6b072e0f05c27b52460`; the fund
  page `61ad3655e95f8c8d14a6168e47baf13688a0fb7ad239900f9500ef39d0e9647f`; the addenda lists for 2026
  `1c26ae0d878b386292a04ece81ac54692f64d7203a25a66123010b1717b06775`, for 2025
  `f4da5dab9892164449c186de12d8257e8754d22975d511c1359767cc073d8990` and unfiltered
  `7da64ad51bdf01b534a4b79b44bfb679ce1c3e4a899c76c9b8026e888dce8952`.
- The index methodology (for `TAUR-Q10`, also `bse500-shariah`'s source):
  `f23c794144f9bb024e2ff5d63b6de7aa5144c9b42f76ed0f71b3d4bc4d86e7a0`.

## `egx33-shariah`

- **Scope:** an exchange's screen for one index: the screening step of the EGX33 Shariah Index, set by the exchange's
  Shariah Committee (Egypt). Its publisher applies it to one index's pool of Egyptian listings (the EGX 100 EWI pool plus
  companies with a Shariah board of their own, p3); the package carries the screens only, never the universe. Label at
  setup: *an exchange's Shariah index screen (Egypt), set by its Shariah Committee*.
- **Publisher, and who sets it:** the Egyptian Exchange (EGX); the criteria are approved by the EGX Shariah Committee
  (the Arabic: *"لجنة الرقابة الشرعية بالبورصة المصرية"*, the Exchange's Shariah Supervisory Committee), *"an independent
  committee"* of Shariah scholars (Index Governance, p7).
- **Edition:** `2026-08`: the *EGX33 Shariah Index Methodology*, August 2026, one edition in English and Arabic (12 pages
  each). Neither states which language prevails, and the two agree on every screen value.
- **Current:** by the first test of core §3.3: the exchange's undated methodology pages, English and Arabic
  [EGX33-PAGE][egx33-page], [EGX33-PAGE-AR][egx33-page-ar], each link one file, and both served the August 2026 edition on
  2026-11-15 (both `Last-Modified` 2026-08-31); the Arabic link's alias names no edition.
- **Catalogue:** `egx33-shariah@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix `EGX`
  (ten open terms).

| Block | **`egx33-shariah`**: the Egyptian Exchange (EGX), *EGX33 Shariah Index Methodology*, August 2026, in English and Arabic (12 pages each; neither states which language prevails, and the two agree on every screen value), the criteria approved by the EGX Shariah Committee, *"an independent committee"* of Shariah scholars (Index Governance, p7); served at the exchange's undated methodology pages, English and Arabic, each linking one file; `edition: 2026-08` [EGX33][egx33], [EGX33-AR][egx33-ar] F |
|---|---|
| B1 debt | interest-bearing borrowings, long- and short-term, **≤ 33%** ("should not exceed") of the **greater of total assets and the average market capitalization during the review period** (Second Stage Screening, p5): the period and the capitalization basis are not defined (`EGX-Q1`), nor are the lines (`EGX-Q2`); `islamic_financing` and `sukuk_issued` out; total assets at the statement date; no entry or exit threshold |
| B2 interest-bearing assets | interest-bearing investments, **long- and short-term**, **≤ 33%** of the same denominator (p5). Non-earning cash is out. Deposits, the silent-filing default and receivables are open (`EGX-Q3`) |
| B3 income | income from non-compliant business activities **≤ 5% of total revenues** ("must not exceed", p5). Whether interest counts is open (`EGX-Q4`; interim: counted). No majority test. B6's retention never covers it |
| B4 illiquid floor | — (the liquidity test is B10) |
| B5 purification | `N/A·NOT SOURCED` (an index text; no rule stated in either language) |
| B6 drift | no buffer. The Committee may retain a constituent for **one review period** if it fails exactly one financial criterion, never B3; it must meet all of them at the following review (p5; `EGX-Q9`). A constituent stays between reviews even if it loses eligibility (Continuity Criteria, p6). Compositions are reviewed semi-annually, effective the first business day of March and September; June and December adjust caps only (Index Rebalance, pp6-7). At purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | sixteen entries, introduced by "include" (First Stage Screening, pp4-5; `EGX-Q7`). Test: `primary_purpose`, the text's *"main business activity"* (`EGX-Q6`), with occasional revenue from them in B3. The entries: `act_banking_interest`, conventional banks and conventional non-bank companies (`EGX-Q8`); `act_insurance_conventional`; deferred trade in gold and silver (`act_gold_silver_deferred`) **and in currencies** (NEW, proposed: `act_currency_deferred`, which `dfm-shares` needs too); `act_pork`, the whole chain, with investment in pork-advertising companies, and the production, packaging and processing of non-halal food (`act_food_non_halal`; the Arabic extends the entry to any activity related to non-halal food); **media and entertainment**, producers, distributors and broadcasters of music, films, television programs and music-radio programs, and cinema operators (`act_music`, `act_cinema_film`, `act_media_broadcasting_content`), with news channels, newspapers, sports, children's and educational channels excepted; `act_alcohol` and `act_tobacco`, the whole chain (`EGX-Q8`); drugs for non-medical purposes (`act_narcotics`, `exceptions: [medical]`; `act_cannabis_recreational` counted under it); slaughter not by Islamic rules (`act_food_non_halal`); `act_gambling`; `act_adult_entertainment` (prostitution, pornography), and human and organ trafficking (NEW, proposed: `act_human_trafficking`); prohibited debt dealings, debt discounting and fees for guaranteeing a borrower (`act_debt_trading`, `EGX-Q8`); **every weapon and military product**: `act_weapons_controversial`, `act_weapons_nuclear`, `act_weapons_conventional`, `act_firearms_civilian` and `act_defence_non_weapon`, `chain: [production, distribution, retail]` (*"military equipment, parts, or products of all kinds"*); biological research against Shariah, such as human cloning or sex selection of embryos (`act_embryonic_research`, NEW `types`); genetic engineering that changes human nature, unless medical (`act_genetic_alteration`, `exceptions: [medical]`); harm to the environment or to living organisms (`act_environmental_major_harm`, `status: open`), and illegal dealings in general (open, unscreened: `EGX-Q7`). `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | **common stock only**: preferred stock, bonds and investment funds are not eligible (Securities Nature, p4). Margin, short selling and lending: — (an index text) |
| B10 receivables + cash | **liquid assets ≤ 70% of total assets** ("should not exceed", p5); "liquid assets" not defined (`EGX-Q5`); total assets at the statement date; a financial criterion, so B6's retention covers it. Its complement, non-liquid ≥ 30%, is near the floors `dic-screen`'s B4 and `aaoifi-ss21`'s 3/19 carry (SS-21's counts tangible assets, usufructs and rights); B4 would be the alternative placement, never both |
| B11 published list | — (the index's own list of 33 names covers Egyptian listings only, p7) |
| Data basis and timing | *"the latest annual/periodical financial statements"* (p5; the Arabic adds "available"): for a US filer, the later of the latest 10-K and the latest 10-Q. Market cap per `EGX-Q1` |
| Universe (not carried) | the EGX 100 EWI pool plus companies with a Shariah board of their own (`EGX-Q10`: no exemption), 33 names, liquidity and sector rules, a 15% cap; weights by free-float market capitalization in the English (p8), by market capitalization in the Arabic (pp3, 8-11) |
| Cover note | the 2024 launch press reported a 10% ceiling on non-compliant income [EGX33-PRESS][egx33-press] THIRD-PARTY; this edition states 5%. A press report, never an EGX text: a lead only |

**Open terms (`EGX`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `EGX-Q1` | B1's and B2's "average market capitalization during the review period" (the Arabic: the average of the company's market value): the period's length and end, daily or month-end values, and full or free-float capitalization. Each review's pre-announced calendar names its review period; the text does not (pp6-7). The text defines market value as closing prices × listed shares (p10, both languages), and weights the index by free-float capitalization in the English (p8) but by market capitalization in the Arabic | four readings, decided only where all agree: the average over the six months ending at the run's price date (the semi-annual composition cycle, the template's reading) of full and of free-float market capitalization, each on daily closes and on month-ends; each reading's denominator is the greater of that average and total assets at the statement date. Where the run carries no free-float share, the free-float readings take total assets alone (their floor). So a ratio ≤ 33% of total assets passes on every reading, and where total assets exceed every average the term does not reach the verdict |
| `EGX-Q2` | B1's "interest-bearing borrowings": which lines count (leases; Islamic financing) | as `SPSH-Q1`: count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree; `islamic_financing` and `sukuk_issued` out (not interest-bearing, on the text's own word) |
| `EGX-Q3` | B2's "interest-bearing investments": whether interest-bearing deposits and cash equivalents count as investments; what a silent filing means; receivables | count `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities`, short- and long-term both, as the text says; `cash_non_earning` out; cash and equivalents that a filing does not split presumed interest-earning (caution, T4); `loans_and_notes_receivable` and `lease_receivable` counted by caution (T4), as DIC's are |
| `EGX-Q4` | B3: whether interest income is "income generated from non-compliant business activities", and what "total revenues" covers | interest income counted in the numerator (caution, as `DFM-Q1`), over total revenue as the filing reports it, other income out (the stricter denominator); the reading without interest printed beside it as information |
| `EGX-Q5` | B10's "liquid assets": which lines | two readings: (a) cash and equivalents, deposits, debt securities and receivables (DIC's liquid lines, criteria-detail §2's B4 row); (b) the same without receivables; decided only where both agree |
| `EGX-Q6` | B7's "main business activity" | §C5's interim: compute both readings (the largest revenue segment; more than half of revenue), decided only where both agree. Revenue from a listed activity below that line goes to B3 |
| `EGX-Q7` | B7's list is introduced by "include" (open), and entries 13 (harm to the environment or to living organisms) and 16 (illegal deals, the general rule) have no measure | a revenue line that the vocabulary marks non-compliant under no listed entry is treated per §C5, as `ftse-yasaar`'s non-exhaustive list is; entry 13 (`act_environmental_major_harm`, `status: open`) and entry 16 are reported unscreened on that axis (§C5's default), never computed |
| `EGX-Q8` | loosely worded entries: (1) "conventional non-banking companies"; (6)-(7) "trafficking"; (11) prohibited debt-based transactions | (1): conventional non-bank finance (interest-based lending, leasing, factoring, consumer, mortgage and micro finance), under `act_banking_interest`. (6)-(7): the whole chain, production through retail (the Arabic's *"الاتجار"*, dealing). (11): `act_debt_trading`, counted where a segment or revenue line shows debt discounting or fees for guaranteeing borrowing; otherwise not computed |
| `EGX-Q9` | B6: retention is discretionary ("reserves the right"; the Arabic "may"), and a fork has no constituent status | a company that passed at the last March or September review date, and now fails exactly one of B1, B2 and B10 (never B3), is `BORDERLINE` until the next such date, printed with the rule. Any of these is `FAIL`: failing again after that date, failing two at once, or failing B3. A company that did not pass before must pass every block |
| `EGX-Q10` | the pool's companies with a Shariah board of their own: an addition to the pool only, or an exemption from the screens | no exemption: such a company is screened on B1-B3, B7 and B10 like any other (caution, as `FTSEIR-Q2`). The route is recorded as part of the index's universe, which the package does not carry |

- **`egx33-shariah`, read in full in both languages (NEW).** The exchange's undated methodology pages each
  link one file, and both served the August 2026 edition on 2026-11-15 ([EGX33-PAGE][egx33-page],
  [EGX33-PAGE-AR][egx33-page-ar] F), so it is current by the core's definition. The two languages agree on every screen
  value. Its nearest sets differ on verdicts: `albilad-capital` has the same B1-B3 forms and thresholds but no liquidity
  cap, no activity list, and a sale window rather than a period of grace; `ftse-idealratings` shares B1's form, with
  long-term securities out of B2 and no liquidity cap. No other set ties a one-period retention to failing exactly one
  financial test, at any margin and never the income test: `ftse-yasaar` holds a status for one quarter outside its ±5%
  band, `tkbb-shares` holds an excess of up to 10% until the next review, and S&P Shariah and DJIM hold a 2-point band for
  three periods. It is one index's selection rule, and the package carries its screens only.

**Sources** (criteria-detail §8 and the core's list; F, read in full on 2026-11-15):

[egx33]: https://www.egx.com.eg/getdoc/0e67f39a-9db6-4608-8b38-7f9f6b553841/EGX-33-Shariah-Index-english-2024.aspx
[egx33-ar]: https://www.egx.com.eg/getdoc/b15e1eb6-552b-4423-8237-92a8ac8ede58/Methodology-Shriah-EGX-33_ar.aspx
[egx33-page]: https://www.egx.com.eg/en/methodologyshariah33.aspx?nav=22
[egx33-page-ar]: https://www.egx.com.eg/ar/methodologyshariah33.aspx?nav=22
[egx33-press]: https://mondovisione.com/news/egx-launches-egx33-shariah-index-2024624

- For §8's list: *EGX: the EGX33 Shariah Index Methodology, August 2026, English [EGX33][egx33] and Arabic
  [EGX33-AR][egx33-ar] (12 pages each, read in full, F), linked from the exchange's methodology pages
  [EGX33-PAGE][egx33-page] and [EGX33-PAGE-AR][egx33-page-ar]*.
- The English PDF (served inline as `EGX-33-Shariah-Index-Methodology-Aug-2026_en.pdf`, 436,106 bytes): sha256
  `c44e7616a4c3a265320bbb1cf733fd1b7e8dc1c755bbad9ffe14686fb397ab2f`.
- The Arabic PDF (`...Aug-2026_ar.pdf`, 468,192 bytes): `9ce7767d5137272fd21978996708599bca6ea03de753f1b422749d2bd5f4a207`.
- The methodology pages (the sha256 of the text as read): English `c1c7045a9e91564f571eb76af83fffa5e903900480da8060be3ba9f5b6505afa`,
  Arabic `1aaa5ca945c0ca856f122042cd5b8a4c03cacb82f8b68520ef5d8013aeec9063`.
- The 2024 launch press [EGX33-PRESS][egx33-press]: THIRD-PARTY, a pointer only, never a value.

## `darulifta-deoband`

- **Scope:** a Shariah board's screen (a Darul Ifta): general conditions derived from the answers of a seminary's fatwa
  department,
  applied to any listed company, with no list. Its Terms of Use say an answer may differ with the questioner's country,
  and that short answers may omit details (so every share answer in its lists was read) [DEOB-TERMS][deob-terms]; the
  cover prints the first as a scope note. A verdict under it is the tool's reading of the answers, never a fatwa. Label
  at setup: *a seminary's Darul Ifta answers (India); values in the tool's words*.
- **Publisher, and who sets it:** the Darul Ifta of Darul Uloom Deoband, India, the seminary's own fatwa department,
  publishing on its own site; its muftis, answer by answer. Two answers send the reader to Mufti Taqi Usmani's treatise on
  buying and selling shares (*Fiqhi Maqalat*, vol. 1) for the detail; that treatise is not on the site and was not read
  (`DEOB-Q1`).
- **Edition:** `derived` (a set read from a body's answers, as `iifa-oic` is). Its cover lists the answers cited below and
  the lists read on 2026-11-15.
- **Current:** under row 5d (i)(a), as a body of answers by its own category lists, read in full on 2026-11-15
  [DEOB-lists][deob-lists], [DEOB-lists-en][deob-lists-en]: 142 Urdu and 49 English share answers, and the share-related
  answers of the other dealings categories. The ratios rest on 608522 (2022-01) and 175856 (2020). The newest share answer
  by fatwa number is 634542 (=11/1446, posted 2025-05-09); the latest posted, English 63040 (re-posted 2025-11-30), is a
  1437 AH fatwa that states no number. The lists are ordered by answer number, not by posting date. No later answer gives
  another number or withdraws these. Cover check: page 1 of the two share category lists, at each read.
- **Catalogue:** `darulifta-deoband@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix
  `DEOB` (twelve open terms).
- **Values in the tool's words.** The site's Terms of Use forbid reproducing, publishing or merging its fatwas or data
  without written permission, and allow personal, non-commercial use only [DEOB-TERMS][deob-terms]. So the package states
  every value in the tool's own words, with links and hashes, and quotes no value; an open term cites only the undefined
  word it turns on (the table below).

| Block | **`darulifta-deoband`**: the Darul Ifta of Darul Uloom Deoband, India, its answers on investing in shares (`edition: derived`; the ratios: 608522, 2022-01, and 175856, 2020; the newest share answer by fatwa number 634542, =11/1446, posted 2025-05-09; the latest posted, English 63040, re-posted 2025-11-30, is a 1437 AH fatwa that states no number); term prefix `DEOB` [DEOB-8522][deob-8522], [DEOB-5856][deob-5856], [DEOB-lists][deob-lists] F |
|---|---|
| B1 debt | interest-bearing loans **≤ 33%** of the company's **total capital**: market cap, total assets and equity computed, decided only where all agree (`DEOB-Q1`); lines beyond loans open (`DEOB-Q2`); no averaging. The company's borrowing owes no purification [DEOB-8522][deob-8522], [DEOB-3877][deob-3877] |
| B2 interest-bearing assets | the company's funds placed to earn interest **≤ one third** of its funds; numerator lines and base open (`DEOB-Q3`); non-earning cash out [DEOB-5856][deob-5856] |
| B3 income | interest income **out of the test** (purified, B5; capped through B2). Impermissible business: the core business must be halal, and a company with **half or more** of its business haram fails (majority test); any share computed too, decided only where both agree (`DEOB-Q5`) [DEOB-5055][deob-5055], [DEOB-63040][deob-63040], [DEOB-5856][deob-5856] |
| B4 illiquid floor | some non-cash assets (`> 0`), liquid being cash and debts; the company must exist and trade in fact (`DEOB-Q11`). **B4b:** a company whose assets are all liquid trades only at face value (`DEOB-Q12`) [DEOB-0519][deob-0519], [DEOB-4136][deob-4136] |
| B5 purification | dividends × the interest (and excluded-activity) share of the company's total income or net profit, the larger (`DEOB-Q8`); gains not purified; given to the poor without intention of reward; `label: purification`, `attribution: revenue_share`. A fund held: look through to its haram holdings [DEOB-6872][deob-6872], [DEOB-3877][deob-3877], [DEOB-4542][deob-4542], [DEOB-2684][deob-2684] |
| B6 drift | no buffer: a holding that stops complying is sold, and the impermissible share of its profits given away (`DEOB-Q9`); a company found to deal in interest, but otherwise compliant: object and purify; a fail at purchase owes the same [DEOB-15191][deob-15191] |
| B7 activities | core business, or any share (`DEOB-Q5`): interest-based banking; insurance based on interest and gambling (conventional insurance); alcohol; pork; the film industry; meat not slaughtered by Islamic rules; other haram goods (`DEOB-Q6`, whose interim also counts gambling, which no answer names as a business); Islamic banks and takaful in and out (`DEOB-Q7`); weapons, tobacco and music not named [DEOB-5856][deob-5856], [DEOB-4136][deob-4136], [DEOB-4597][deob-4597], [DEOB-9818][deob-9818] |
| B8 counterparty | — |
| B9 conduct | no sale before delivery; no intraday or difference trading; no short selling; no interest-bearing margin; buy to invest; object to the company's interest dealings at its general meeting or in writing, a note (`DEOB-Q10`); funds only if they hold compliant companies on profit-and-loss sharing; share lending `N/A·NOT SOURCED` [DEOB-6075][deob-6075], [DEOB-4182][deob-4182], [DEOB-5124][deob-5124], [DEOB-6814][deob-6814] |
| B10 receivables + cash | — |
| B11 published list | — |
| Data basis | not stated; interim: the latest consolidated annual or later interim statements, re-tested at each filing (`DEOB-Q4`) |

**Open terms (`DEOB`, NEW),** each with its interim:

| Term | What the texts leave undefined | Interim |
|---|---|---|
| `DEOB-Q1` | B1's denominator, *مجموعی سرمایہ* ("total capital"). The questioner wrote market capital; the answer used "total capital" and pointed to Usmani's treatise | compute three readings: (a) market capitalization, (b) total assets, (c) shareholders' equity. **Decided only where all three agree** (§C5); otherwise `BORDERLINE·DEOB-Q1`, every reading printed. `revisable_if`: a Darul Ifta answer, or the treatise it cites, read in full, names the base |
| `DEOB-Q2` | B1's lines beyond "interest-bearing loans" | count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`, all borrowing at interest. Compute with and without `operating_lease`, `lease_unspecified`, `islamic_financing` and `sukuk_issued`, decided only where both agree |
| `DEOB-Q3` | B2's numerator ("money engaged in earning interest") and denominator ("the company's money") | numerator: `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` and interest-bearing `loans_and_notes_receivable`. `cash_non_earning` out; `deposits_islamic` computed in and out. Denominator: total assets, and shareholders' equity. Decided only where every pair agrees |
| `DEOB-Q4` | the data basis and the market cap's date | the latest consolidated annual statements, or interim ones where later, with E-ids; reading (a)'s market cap at the balance-sheet date and at the run's price date, decided only where both agree (as `KIB-Q1`). Re-tested at each new filing |
| `DEOB-Q5` | the activity test (B3 and B7): the core business (605055, 174136, 2339, 63040) against any share (175856 (1), 14597, 1517); and the denominator | compute both: (a) any revenue from an excluded activity fails (`revenue_share > 0`); (b) impermissible business ≥ 50% of total revenue fails (605055: half fails). PASS only where neither fails, FAIL where both fail, otherwise `BORDERLINE·DEOB-Q5`. Interest income is in neither reading: it is B2's and B5's |
| `DEOB-Q6` | B7's open list ("any other haram thing") | counted: `act_banking_interest`, `act_insurance_conventional`, `act_alcohol`, `act_pork`, `act_gambling`, `act_cinema_film` (the film industry, named), `act_food_non_halal` (meat not slaughtered by Islamic rules, named, 14597), `act_adult_entertainment`. Computed in and out, decided only where both agree: `act_music`, `act_tobacco`, the weapons ids. Anything else per §C5 |
| `DEOB-Q7` | Islamic banks and takaful: the body declines to rule and advises leaving the doubtful (179818) | compute NEW proposed `act_banking_islamic` and `act_takaful` (as `banuri-darulifta` proposes) in and out, decided only where both agree |
| `DEOB-Q8` | B5's base: interest ÷ total income (166872, 820) or ÷ total profit (603877); and whether B7 revenue joins interest | owe the larger of dividends × (interest income + revenue from excluded activities) ÷ total income, and the same ÷ net profit, the larger printed beside the smaller (as `KIB-Q6` owes the larger). Gains: none (634542, 1446 AH, the later answer); an earlier answer (603877 ب, 1442 AH) has the interest share of the profit received on a sale given away, and that amount is printed beside the verdict as information. A fund held: look through, the fund's haram holdings as a share of its assets × the distribution (2684 (2)) |
| `DEOB-Q9` | B6's "get rid of" (15191): timing, and whether the sale's gain is owed | at the first run after the filing that shows the fail, with no buffer. Owe B5's amount on dividends received, and the same share of any sale gain by caution, printing the dividends-only figure beside it |
| `DEOB-Q10` | B9's duty to object at the annual meeting (or in writing) | a note on every holding with interest-bearing debt or interest income, never a value; not tested from filings |
| `DEOB-Q11` | B4's existence test ("exists in fact", not "on paper" or "only listed") | fail a company whose assets are only cash, a trust account and financial claims, such as a blank-check company before its business combination |
| `DEOB-Q12` | B4b's par rule when the floor fails (all assets liquid) | where non-cash assets are 0, the share passes only at a price equal to its face value: a FAIL at any market price that differs from par, printed with both figures |

- **`darulifta-deoband`: Darul Uloom Deoband's own Darul Ifta, read from its answers.**
  - Its answers on shares, read in full on its own site on 2026-11-15, set:
    - interest-bearing loans at no more than 33% of a company's total capital;
    - funds placed to earn interest at no more than a third;
    - a halal core business, with a company half of whose business is haram failing;
    - some non-cash assets, or else trading only at face value;
    - dividends purified by the interest share of income.
  - Interest income is purified rather than tested. One company can pass it and fail every held set that tests interest
    income at 5%.
  - It is an institution's own published screen of the kind row 5a (i) adds once found, beside `psx-meezan` in §3.2's
    fourth column. It cites Mufti Taqi Usmani's treatise, a source of the lineage `psx-meezan` carries, while Banuri
    Town's Darul Ifta rejects that lineage's ratios (`banuri-darulifta`, a candidate).
  - The ratios rest on one answer each (2020, 2022), and the bases are open terms.
  - A verdict under it is the tool's reading of the answers, never a fatwa. The site's Terms of Use forbid reproducing
    its fatwas, so the package states values in its own words and links.

**Sources** (criteria-detail §8 and the core's list; F, read 2026-11-15; each answer's sha256 is of its HTML as served,
and a package hashes the answer block, not the page; `[deob-9818]`'s title names a bank, so the design cites it by number
only):

[deob-8522]: https://darulifta-deoband.com/home/ur/shares-investments/608522
[deob-5856]: https://darulifta-deoband.com/home/ur/shares-investments/175856
[deob-5055]: https://darulifta-deoband.com/home/ur/shares-investments/605055
[deob-4542]: https://darulifta-deoband.com/home/ur/shares-investments/634542
[deob-3877]: https://darulifta-deoband.com/home/ur/shares-investments/603877
[deob-0519]: https://darulifta-deoband.com/home/ur/shares-investments/600519
[deob-6075]: https://darulifta-deoband.com/home/ur/shares-investments/606075
[deob-4182]: https://darulifta-deoband.com/home/ur/shares-investments/604182
[deob-6814]: https://darulifta-deoband.com/home/ur/shares-investments/606814
[deob-9818]: https://darulifta-deoband.com/home/ur/shares-investments/179818
[deob-6872]: https://darulifta-deoband.com/home/ur/business/166872
[deob-4136]: https://darulifta-deoband.com/home/ur/business/174136
[deob-4597]: https://darulifta-deoband.com/home/ur/business/14597
[deob-2684]: https://darulifta-deoband.com/home/ur/interest-insurance/2684
[deob-63040]: https://darulifta-deoband.com/home/en/shares-investments/63040
[deob-15191]: https://darulifta-deoband.com/home/en/shares-investments/15191
[deob-5124]: https://darulifta-deoband.com/home/en/shares-investments/5124
[deob-2339]: https://darulifta-deoband.com/home/ur/shares-investments/2339
[deob-1517]: https://darulifta-deoband.com/home/en/shares-investments/1517
[deob-820]: https://darulifta-deoband.com/home/ur/shares-investments/820
[deob-lists]: https://darulifta-deoband.com/home/qa_ur/shares-investments/36
[deob-lists-en]: https://darulifta-deoband.com/home/qa/shares-investments/36
[deob-terms]: https://darulifta-deoband.com/en/terms

- sha256 of each answer's HTML: 608522
  `e03765432ee7f668689af85e4956fe16f3b593d2353f5ed82aee573565e75b7d`; 175856
  `3a3d6093b97111c13ab9cc60667b61f3095be22087ee222150789913b0abea49`; 605055
  `9261c78d4c4bcc7770e5574eda02055a8e56cbf3a25da29b6382b982ea5c27ee`; 634542
  `0ecf56a8dab57eb4ba097144e2390adb14ac104a3065e3a8c72f8cee10ce3c30`; 603877
  `42faa6142b54e9e702bafc87bc0da572a8c3199bbcebcdf0a079c0264f508dd9`; 600519
  `4b0af61887b44b0c0e87252e3cc3646f1693e9b1f8feb86cff2e990d732960cc`; 606075
  `78ff97c3ceb988f1f7e4511fd37a08a4b05096c684d439a4d1cde7d5834c3376`; 604182
  `4fa20143204710ad9902abd43c5a03641ac88c5d1114a25b6bb7e70d4307bd4e`; 606814
  `eaf310d3d4c6468d8c6029516a02fb1176dc31686165e8cd57bee89282361315`; 179818
  `346772f16a8096b114d236f6066248da86fad810a6eb4f753647766faae62fa1`; 166872
  `a1a42446746af910cc5e06e825f6b2575dd8865e2462f31912e6f378588dac8a`; 174136
  `242fb3878cc8037f9d12f02da366639fc7b610a15f3813378c220bdc8168b3d1`; 14597
  `7114f7498f67feb84c655e38a350e4fd426a214bdc0383b58c34ba482fe9e6d3`; 2684
  `0fd7bcd0fb2e0e0308498c941275c91683dcfe1d98330d155ff3053b299eb6f0`; 63040
  `535641ca7b1f17f55e0b049f7c53a2a15c1b2c412d57e22a37b318804782c530`; 15191
  `be93ed98c8636c76ea87a524d0af523020a6f9922fbc79aea4e9ea60ad1f372a`; 5124
  `653ad58453c5919f81e4cba5b3620155c98442225e48856b516b48e8816e9a97`; and three the open terms cite by number, 2339 ([DEOB-2339][deob-2339])
  `2759589cf25c31fd41f4a77202941caa90e80f683201b6a4b1a60bd23b10570c`, 1517 ([DEOB-1517][deob-1517])
  `81a081c51c01c6b52dd612dc057a52ffc33eeb723c44c26fafe4af7e7284acce`, 820 ([DEOB-820][deob-820])
  `077dc1cde17450351deadd9012bdbd3ae266ebc7e20461e2108f2570b29bdd26`.
- The category lists: each page's HTML hashed as served; the Terms of Use, the sha256 of the text as read,
  `4d0fefee05fd3f74c2742d097d8c4ef0917c0809036486b9e539171fc987265a`. The publisher forbids republication, so the package
  carries no copy of any answer.

## `saturna-amana`

- **Scope:** one fund manager's screen: a US fund adviser's house screen for its Amana fund family, not FCNA's ruling. The
  funds' prospectuses (2026) [AMANA-N1A][amana-n1a], [AMANA-ETF][amana-etf] F state the activity list and no ratio, and
  make the adviser's own policies the binding text;
  these pages are its published statement of them. Label at setup: *a US fund adviser's house screen for one fund family;
  not FCNA's ruling*.
- **Publisher, and who sets it:** Saturna Capital, adviser to the Amana funds; Amanie Advisors is the funds' Shariah
  adviser and certifies compliance each quarter.
- **Edition:** `2026-11-15-page`: the adviser's *Amana Funds: Halal Focus* page and its *Halal Investing* page
  (2025-02-26), with its *Benefits of Halal Investing* page and its statement on weapons (2025-08-08), as served on
  2026-11-15.
- **Current:** by the first test of core §3.3: the adviser's own links that name no edition [SAT-FUNDS][sat-funds],
  [SAT-HALAL][sat-halal] served the three ratios on 2026-11-15, the Halal Investing page dated 2025-02-26. Its newest text that states the ratios,
  *"Are Your Mutual Funds Halal?"* (© 2026), restates them with no window [SAT-2026B][sat-2026b]; its November 2026
  article restates every weapons value [SAT-2026][sat-2026]. The *Equity Investment Process* flyer (© 2023) is still
  served unchanged, but linked from neither page, so it is a consistent older wording, not the edition [SAT-FLYER][sat-flyer].
- **Catalogue:** `saturna-amana@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix
  `AMANA` (eight open terms).

| Block | **`saturna-amana`** (NEW): Saturna Capital, the equity screen of its Amana fund family, stated on its *Amana Funds: Halal Focus* page and its *Halal Investing* page (2025-02-26), with its *Benefits of Halal Investing* page and its statement on weapons (2025-08-08); `edition: 2026-11-15-page`, `status: active`, `framework: religious`, `authority: publisher` [SAT-FUNDS][sat-funds], [SAT-HALAL][sat-halal], [SAT-BENEFITS][sat-benefits], [SAT-WEAPONS][sat-weapons] F; the same ratios in the *Equity Investment Process* flyer (© 2023) [SAT-FLYER][sat-flyer] F |
|---|---|
| B1 debt | total debt ÷ market capitalization, **trailing 12-month average**: it fails when **greater than 33%**, so **≤ 33%** passes (*"greater than 33 percent total debt as compared to their market capitalization (trailing 12 month average)"*). The page's graphic reads "> 33% total debt to market cap"; the 2021 deck [SAT-DECK][sat-deck] words it `<`, a difference of wording. "Total debt" is open (`AMANA-Q1`); the average and its sampling are open (`AMANA-Q2`). One threshold, no entry band. On breach: eliminated at the monthly screen; for a holding, B6 |
| B2 interest-bearing assets | — (`status: absent`: *"Saturna Capital applies the following financial screens"*, and the three listed include none). `revisable_if: a Saturna text states an interest-bearing-asset test` (the page's general sentence on interest-based "holdings" names no limit) |
| B3 income | revenue from haram sources ÷ revenue: it fails when **greater than 5%** (*"greater than five percent of their revenue coming from haram sources (the "five percent rule")"*). **Interest counts**: *"halal funds do not invest in companies whose total revenue from interest exceeds five percent"*. Whether interest is pooled with the other haram revenue or capped on its own is open (`AMANA-Q4`). Fossil-fuel revenue is computed both ways (`AMANA-Q5`). No majority test |
| B4 illiquid floor | — |
| B5 purification | the holder gives away the income derived from riba or other haram sources, to charity, anonymously (*"must account for any income derived from riba or other haram sources and then give it away to a charity"*). Base, formula and gains are open (`AMANA-Q8`). `label: purification`, `attribution: revenue_share`. The funds' own per-share factors apply to a fund held, not to a company |
| B6 drift | the universe is screened monthly. There is no buffer and no consecutive-period rule. A company failing at purchase is not bought. A holding that later fails: Saturna *"may sell if they fail screens at a later date"*, with no deadline stated. What a drift sale owes: `N/A·NOT SOURCED` |
| B7 activities | **The five percent rule** (`test: revenue_share`, share **> 5%** of revenue fails): *"a core business activity is one that accounts for more than five percent of a company's revenue"*. Entries: `act_banking_interest` (conventional interest-based financial services; interest-based banks and finance associations); `act_insurance_conventional` (insurers; "insurance" is unqualified in the page and the prospectus); `act_gambling` (gambling or gaming); `act_alcohol` (manufacture or marketing); `act_pork`; `act_adult_entertainment` (pornography, adult media); `act_tobacco`. **Weapons**, as the adviser's 2025-08-08 statement defines them [SAT-WEAPONS][sat-weapons] (`test: producer`, *"involved in the production of weapons"*): `act_weapons_conventional`, `act_weapons_controversial`, `act_weapons_nuclear` and `act_firearms_civilian`, with `types`: *"any directly lethal product, such as guns, missiles, ammunition, fighter jets, targeting equipment, and software etc."* `act_defence_non_weapon` is **not excluded**: `exceptions: [dual_use_components]` (*"We do not consider weapon components with dual-use commercial or consumer applications as haram"*: semiconductors, hydraulics, navigation, radar, other components, AI and large language models). **Military AI** (NEW, proposed `act_military_ai`, `test: producer`): companies that *"develop, produce, or supply AI technologies and systems that are specifically designed for, or primarily marketed to, military or defense applications"*; `exceptions: [dual_use_ai]`: dual-use AI passes *"provided that defense-related sales constitute less than 5% of total revenue"* (`<`, total revenue). **Fossil fuel extraction and refining** (NEW, proposed `act_fossil_fuel_extraction_refining`): its test and basis are open (`AMANA-Q5`). The list is open (`AMANA-Q6`). `entity_scope` is not stated (`consolidated`). There is no music, cinema, hotel, advertising or gold-and-silver entry. The weapons and military-AI entries rest on the 2025-08-08 statement and their restatement in *Beyond the Screen* (November 2026) [SAT-2026][sat-2026], which also cites a published policy text not found on 2026-11-15: `revisable_if` that text is read |
| B8 counterparty | — (the adviser's 2026 article says its guidelines impose no blanket exclusion on every company with business in one named country, and its 2025 statement records a holding's sales there below 1% of its total sales; `revisable_if`: the published policy text the 2026 article cites is read) |
| B9 conduct | *"No taking on excessive risk, speculation and debt, including short-selling and options"*: no margin, no short selling, no options. *"No payment or charging of interest"*: no interest-bearing cash and no interest received (cash *"cannot be invested in traditional money market funds or deposited in an interest-earning bank account"*). Common shares only (the funds' SAI: no preferred stocks). Share lending: `N/A·NOT SOURCED` (the funds' 1940-Act limit is not a Shariah rule) |
| B10 receivables + cash | accounts receivable ÷ total assets, **trailing 12-month average**: it fails when **greater than 45%**, so **≤ 45%** passes (*"greater than 45 percent accounts receivable as compared to their total assets (trailing 12 month average)"*). Cash is **not** in the numerator in any current text. Which receivable lines count is open (`AMANA-Q3`); the average is open (`AMANA-Q2`) |
| Data basis | screened monthly. Which statements, as of when, is open (`AMANA-Q7`) |
| Exceptions | none for REITs or Islamic institutions. The dual-use exceptions are in B7 |

**Open terms (`AMANA`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `AMANA-Q1` | B1's "total debt". Saturna's 2019 glossary [SAT-2019][sat-2019] reads it as all liabilities, but the same glossary is loose elsewhere, so it is not decisive | two readings: (a) every `debt`-class line (loans, bonds, convertibles, hybrids, and leases of every kind, since the word is "total"); (b) total liabilities. Decided only where both agree; otherwise `BORDERLINE (AMANA-Q1)` |
| `AMANA-Q2` | "trailing 12 month average" (B1, B10): what is averaged (the ratio, or its denominator) and how it is sampled. The adviser's newest text that states the ratios (© 2026) gives them with no window, so the window rests on its 2025 Halal Investing page and the 2023 flyer | B1: the market cap averaged over the 12 months ending at the run's price date, on daily and on month-end closes, with debt from the latest statement; decided only where both agree, as `FRIR-Q1`. B10: the ratio on the latest statement, and its mean over the statements filed in the trailing 12 months; decided only where both agree |
| `AMANA-Q3` | B10's "accounts receivable": which lines count. Cash is out: no current text includes it (only the 2019 and 2021 texts said "cash or accounts receivable") | trade receivables are counted. Notes, lease and financing receivables are computed in and out, decided only where both agree |
| `AMANA-Q4` | B3's interest is counted (*"total revenue from interest exceeds five percent"*), but it is not stated whether it is pooled with the other haram revenue in one 5% or capped on its own | two readings: (a) one ratio, interest plus every other haram class ÷ total revenue; (b) interest ÷ total revenue and the other classes ÷ total revenue, each ≤ 5%. Decided only where both agree. All interest income is counted wherever reported (below revenue too); the denominator is total revenue as reported |
| `AMANA-Q5` | fossil fuel extraction: the page's graphic lists it among the prohibited business sectors, while the prospectus files it under the adviser's sustainability criteria (*"primarily engaged in higher Sustainability risk businesses"*). Its test is open (the five percent rule, or primary purpose), and so is whether its revenue counts in B3 | the B7 entry is kept, labelled in its interim as a sustainability exclusion (the prospectus). Its test: (a) more than 5% of revenue, and (b) §C5's primary-purpose readings; decided only where both agree. B3 is computed with and without fossil-fuel revenue, decided only where both agree |
| `AMANA-Q6` | B7's list is open (*"such as … etc."*, the flyer's "including"). The test itself is settled by the five percent rule | a revenue line the vocabulary marks non-compliant under no listed name is treated per §C5, as `ftse-yasaar`'s non-exhaustive list is |
| `AMANA-Q7` | data basis: which statements, and as of when | the latest statements filed at the screening date (quarterly where filed, else annual), the same statements for every numerator and denominator, with E-ids |
| `AMANA-Q8` | B5's base and formula. The pages say the holder gives away the income derived from riba or other haram sources, but not how it is computed or whether gains count. The 2021 deck (not current) [SAT-DECK][sat-deck] purified dividends only, using interest income ÷ net income | compute (a) dividends received while held × the company's B3 share (impermissible revenue ÷ total revenue); (b) dividends × impermissible income ÷ net income (the deck's worked example, p. 19); and each again with realised gains added. Owe the largest, labelled `interim`. Unrealised gains never count |

**The scope of "Weapons"** (B7) is not open: the adviser's 2025-08-08 statement defines it, and its
November 2026 article restates every value it carries (directly lethal products, military AI, dual-use components, and
dual-use AI while defence sales stay under 5% of total revenue). That article also cites a published policy text other
than the statement (it names a holding sold in part for its support of military operations, which the statement does
not); that text was not found. `revisable_if`: it is read, on the B7 weapons entries and on B8.

- **`saturna-amana` is a fund adviser's own screen, not FCNA's.** Saturna Capital, adviser to the Amana funds,
  publishes the equity screen it applies. Total debt ÷ market cap must stay at or below 33%, and accounts receivable ÷
  total assets at or below 45%, each on a trailing 12-month average (what is averaged is open, `AMANA-Q2`). Haram revenue,
  interest included, must stay at or below 5% of revenue. There is no cash or interest-bearing-asset test. Its pages say
  the process was *"developed in collaboration with"* FCNA, and that Amanie Advisors certifies compliance each quarter. But
  FCNA's own ruling is under 30% of market value with no window, and it has a deposit test, so the two are separate sets.
  Its weapons rule is its own: any producer of a directly lethal product fails, and dual-use components do not. A business
  in AI built for the military fails unless it is dual-use, in which case it passes while defence sales stay under 5% of
  total revenue. The nearest held set on B1 is `fr-idealratings` (the same 12-month window, at 30%); on B10 the nearest are
  `ftse-yasaar` and `msci-islamic-m`, each with cash in and another threshold or denominator. The funds' prospectuses
  (2026) state the activity list and no ratio, and make the adviser's own policies the binding text; these pages are its
  published statement of them. Read in full on 2026-11-15 from the publisher's pages at links that name no edition (the
  Halal Investing page dated 2025-02-26) [SAT-FUNDS][sat-funds], [SAT-HALAL][sat-halal] F. Its newest text that states the ratios,
  *"Are Your Mutual Funds Halal?"* (© 2026), restates them with no window [SAT-2026B][sat-2026b] F.
- **Its description line** (setup and every verdict header, proposed): `saturna-amana`: a US fund adviser's house screen for
  its Amana fund family (not FCNA's ruling). Three ratios: total debt ≤ 33% of market cap and receivables ≤ 45% of total
  assets, each on a 12-month average; haram revenue ≤ 5% of revenue, interest included. Excluded: activities over 5% of
  revenue, producers of lethal weapons, and military AI.

**Sources** (criteria-detail §8 and the core's list; F, fetched 2026-11-15):

[sat-funds]: https://www.saturna.com/products/halal-funds
[sat-halal]: https://www.saturna.com/insights/investor-education/halal-investing
[sat-benefits]: https://www.saturna.com/funds/halal-investing
[sat-weapons]: https://www.saturna.com/sites/saturna.com/files/files/AmanaFunds-Statement-20250808.pdf
[sat-2026]: https://www.saturna.com/sites/saturna.com/files/2026-11/20261103-Beyond-the-Screen.pdf
[sat-2026b]: https://www.saturna.com/sites/saturna.com/files/2025-05/Are_Your_Mutual_Funds_Halal.pdf
[sat-flyer]: https://www.saturna.com/sites/saturna.com/files/2019-12/Amana-InvestmentProcess.pdf
[sat-deck]: https://www.saturna.com/sites/saturna.com/files/files/2021/Amana-Funds-Evaluating-Islamic-Investing-Standards-20210120.pdf
[sat-2019]: https://saturna.com.my/sites/saturnamy/files/2022-06/FromTheYardarm-2019_04-Islamic-Standards-web.pdf
[amana-n1a]: https://www.sec.gov/Archives/edgar/data/766285/000121390026103973/ea0306029-01_485bpos.htm
[amana-etf]: https://www.sec.gov/Archives/edgar/data/766285/000089843226000438/amana-20260531.htm

- **Primary.** *Amana Funds: Halal Focus*, undated, https://www.saturna.com/products/halal-funds (the target of
  https://www.saturna.com/funds/halal-funds). Text sha256 `81d5629dbc5ec54dafe198a601a9417ab9a82af094365240c7678a2e0e834644`;
  served HTML `dc5342371cfd12745e55cbe35d03fc6a678734730a3366894c52acbdcfe8b34f` (a dynamic page: a later fetch may hash
  differently with the same text, so the text hashes are the stable ones).
- *"Halal Investing: Applying Islamic Principles to Your Portfolio"*, 2025-02-26 (the target of
  https://www.saturna.com/amana/halal-investing). Text `48697569df5358fe1ed6c5aa0a5e46f802e852219347dee4a133544451c78c8e`;
  HTML `cf1628ccb3aa6233891d01dcf9cf25055a456e0680e7dbd801a6e53955a3c582`.
- *Benefits of Halal Investing*, undated. Text `ff612e7b8e4f1a1acb125753464013c57714e6a5a468b09a6f88dcf32a101dbf`.
- *Saturna's Position on Companies with Israeli Exposure*, 2025-08-08, sha256
  `e235dc1906d83074540c6b44f59edf6b487c13363ada193bc9d8010b3f0c66bb`; current per *Beyond the Screen*, November 2026,
  `25f34ba45c5c6fc0c159e749fc9864301acc3fee550e4161992c537b7ec48dfc` (it names companies, so none of its examples enter
  the design).
- *"Are Your Mutual Funds Halal?"*, © 2026 (PDF created 2026-01-02),
  `29d1073e982a124e5e657abff5a79b494faeaf0d167b9ac476b001bd409d093b`.
- The flyer, © 2023, `5b7577fa93f9dd489deca29b2fbf43a44ef7f80f32b5904802ac1d2ce1b6e9c0`, `Last-Modified` 2023-04-10, still
  served unchanged, agreeing on every ratio.
- Not current, cited for the record: the 2021 deck `db8d13e44d6687d1f0831df8f33e1db6dff3c58e48f678fc0ac79b6dc38d801b`;
  *From The Yardarm: Evaluating Islamic Standards* (April 2019, its glossary p. 12)
  `6ffd981c0e5589eac35ede8eb445f9309ef8d2f88dd03b419088418f912109e9`; the funds' prospectus and ETF prospectus on EDGAR,
  `a009b5db1fb90a277c5496f7020555b20aacc7946e2a1531e0d90c1fe30de6d7` and
  `9dd91e521d86768312340d0b276fdde723fab4fdbd0bba9509a47173dac315db`, which state no ratio.
- Not found: the published policy text *Beyond the Screen* (p3) cites.

## `hfc-palestine`

- **Scope: a Shariah board's screen**, a national fatwa council's general rulings (Palestine), for any listed company.
  Not an index rule, a fund mandate or a list: the Council publishes no company list.
- **Publisher:** the Higher Fatwa Council of Palestine (Dar al-Ifta al-Filastiniyya), by its sessions' resolutions.
- **Edition:** `derived`: the Council's standing rulings, each dated by its session, read to resolution 240/2
  (2026-09-24).
- **Current, under row 5d (i)(a)** (a body of rulings not issued in editions): the Council's own archive (435
  resolutions, ids 1-504) and its own "latest ten" page, both read 2026-11-15, show 240/2 of 2026-09-24 as the newest, and
  no later ruling amends the share rulings; neither page's URL names an edition ([HFCP-archive][hfcp-archive],
  [HFCP-list][hfcp-list] F).
- **Read in full:** every archive title on a company's financing, its revenue lines or a commercial activity, archive
  ids 88 and 157 last ([HFCP-55-3][hfcp-55-3], [HFCP-id157][hfcp-id157] F). The titles not read concern worship, Ramadan,
  zakat amounts, family law, inheritance, diyat, medicine, endowments, burial, and land and political questions, with a
  few small commercial questions judged by title to bear on no block (taxi contracts, municipal fees, land and animal
  leases, key money, taxes, tenders, end-of-service pay). The texts are Arabic PDFs, many with unusable text layers,
  read through an Arabic OCR; every quoted passage was checked by eye against the rendered page, each
  saved file's header naming the passage checked, and the rest of an OCR text is not checked by eye.
- **Package:** `hfc-palestine@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix
  `HFCP`, 13 open terms. Label at setup: *a national fatwa council's rulings (Palestine); no tolerance; will pass few
  companies*. Launch row 38.

| Block | **`hfc-palestine`**: the Higher Fatwa Council of Palestine (Dar al-Ifta al-Filastiniyya), its resolutions on shares 51/2, 103/1 (2013-03-28), 133/1 (2015-10-22), 143/1 (2016-08-18), 211/1 (2022-10-27) and 218/1 (2023-06-15), read with its rulings on financing lines (4/3 (1996), 6/1, 21/3, 26/2 (1999), 48/1, 50/3, 51/4, 53/3, 55/1, 74/1 (2009), 83/2 (2010), 92/1, 98/3, 99/1 (2012), 114/1 (2014), 123/2 (2014), 129/3 (2015), 145/1 (2016), 161/2 (2018), 171/1 (2019), 185/1, 188/1 (2020), 201/2 (2021), 231/1 (2025), 237/1 (2026)), on activities (4/1, 7/1, 10/2, 21/1, 30/1, 47/1, 50/5, 55/2, 79/2 (2010), 99/2 (2012), 102/1, 105/1 (2013), 121/1 (2014), 128/1, 129/2, 134/1 (2015), 149/1, 149/2, 150/1, 157/1, 158/1 (2017), 171/2, 175/2 (2019), 207/1, 212/1 (2022), 233/1 (2025)) and on conduct (52/3, 112/1 (2013), 200/3 (2021), 211/1, 234/2 (2026)); `edition: derived` (the Council's archive and "latest ten" page read 2026-11-15 to 240/2, 2026-09-24) [HFCP-103][hfcp-103], [HFCP-143][hfcp-143], [HFCP-133][hfcp-133], [HFCP-218][hfcp-218], [HFCP-211][hfcp-211], [HFCP-51-2][hfcp-51-2], [HFCP-list][hfcp-list] F |
|---|---|
| B1 debt | **none permitted** (`threshold: 0`, `≤`; NEW `denominator: none`; no window). 103/1 rejects the 30%-of-market-value tolerance by name, finding no Shariah evidence for it; 143/1 prohibits a company that borrows at riba whatever the amount; 51/2 permits shares only where the company neither deals in the prohibited nor takes or gives riba. **In:** interest-bearing loans, bonds, notes and credit lines (4/3), a loan whose interest a third party pays (231/1, 99/1); "murabaha" or instalment financing from a conventional bank, which lends rather than sells (123/2, 74/1, 98/3), and any murabaha whose financier never owns and possesses the goods (55/1, 161/2); organized and temporary tawarruq, a commodity murabaha facility included (145/1, 188/1); a fixed-return sale-and-leaseback (201/2); receivables sold or discounted to a bank or finance company, and customer instalment programmes a conventional bank funds at a discount to the price (50/3, 74/1, 6/1); a lease the filing names as from a conventional bank or finance company (123/2, 98/3). **Out:** an interest-free bank loan (231/1); murabaha with an Islamic bank whose Shariah board audits its contracts, the bank owning and possessing the goods first (26/2, 161/2, 123/2); ijara ending in ownership on 201/2's six conditions; parallel istisna on separate contracts (185/1); a development bank's murabaha, istisna and interest-free loan models (53/3). **Open:** Islamic financing or sukuk whose structure the filing does not name; `finance_lease`, `operating_lease` and `lease_unspecified`, computed in and out (201/2 rules on an Islamic bank's ijara ending in ownership, not on a lease's accounting class); convertibles' and hybrids' terms; preference shares issued (`HFCP-Q1`); card-acceptance fees (`HFCP-Q13`) |
| B2 interest-bearing assets | **none permitted** (`threshold: 0`, `≤`): interest-bearing deposits of any term (deposits are loans, 114/1), interest-bearing securities, loans and notes receivable at interest (143/1, "by lending or borrowing"; 51/2, "taking or giving"); Islamic investment deposits and equities out; non-interest cash at a conventional bank out under necessity, with the condition printed (114/1, 231/1; 83/2 holds a bank's non-interest services lawful; 4/3 forbade the deposit), and a silent filing presumed interest-earning, per `HFCP-Q2` |
| B3 income | **none permitted** (`threshold: 0`, `≤`; `denominator: none`): 103/1 rejects the 5%-of-revenue tolerance, "little or much", and 143/1 disregards "the share of the company's income from the prohibited element". Counted: interest income; revenue from the B7 activities; late charges the company keeps (21/3; a fine not set by an interest rate or compounded, proportionate to the amount owed and paid into a special fund for good causes, is lawful, 48/1); income from a co-branded or private-label credit-card programme with a conventional bank (129/3 bars issuing, dealing in or marketing such cards); gains on leveraged currency or gold trading and on deferred currency exchange (234/2, 237/1, 51/4); dividends and equity-method income from failing investees (51/2) (`HFCP-Q3`); no majority test |
| B4 illiquid floor | **none for an operating company** (`status: defined`): shares trade like goods in companies doing lawful business (133/1, restated in 218/1), and Islamic banks' shares trade by dependency regardless of their mix of money and assets (218/1); a company with no operating activity per `HFCP-Q4` (218/1's two recorded views, decided only where both agree); no B4b |
| B5 purification | a passing company has nothing to purify (B3 zero). A holding that fails: dispose of "the haram money that resulted" (103/1); the returns on a company dealing in riba are unlawful money (51/2); base, payer and attribution per `HFCP-Q5` (all realised profit, the narrower `revenue_share` amount printed beside it); destination general good causes or the poor without intending a reward, never taxes, mosques or the holder's own use (231/1, 51/2, 4/3). `label: purification`. A fund held: an optional holding in a fund investing at riba is prohibited; a compelled one disposes of the known riba share (200/3) |
| B6 drift | — (no buffer or grace); a fail at purchase owes B5's disposal; a drift sale: `N/A·NOT SOURCED` |
| B7 activities | `any_tie` on every entry (103/1, "little or much"; 133/1; 218/1; 51/2): `act_banking_interest` (143/1, 4/3, 114/1; Islamic banks excepted, 218/1, per `HFCP-Q10`); `act_alcohol`, a non-intoxicating drink excepted (21/1, 30/1); `act_narcotics` (NEW, proposed; 7/1, 30/1; prescription medicines out, 128/1, per `HFCP-Q8`); `act_pork` (30/1); `act_gambling`, lotteries, charity lotteries and auctions with non-refundable bid fees included (4/1, 55/2, 121/1); `act_adult_entertainment` (30/1; lewd songs, 105/1; indecent images, 149/1, 233/1); `act_idols_statues` (NEW, proposed; 30/1; complete statues may not be made, owned or traded, 157/1; `HFCP-Q7`); `act_insurance_conventional`, insurance of deferred cheques included, cooperative insurance out (10/2, 129/2, 134/1, 175/2, 102/1); `act_gold_silver_deferred` (proposed in ethics-sets §1; 51/4, 92/1, 171/1, 234/2); `act_crypto` (NEW, proposed), mining, buying, selling or trading cryptocurrency and trading NFTs (158/1, 207/1); `act_network_marketing` (NEW, proposed), pyramid or multi-level marketing "in any case" and paid-subscription affiliate marketing (47/1, 50/5, 79/2, 149/2); an open list per `HFCP-Q6` (music and cinema computed in and out; video games not counted, 171/2); `entity_scope` `consolidated` |
| B8 counterparty | no leasing or selling property to a riba bank, or to a party known to use it in prohibited work (112/1); services to a conventional bank or insurer computed in and out (6/1, 83/2), reach per `HFCP-Q9`; supply to oppressive regimes and political support `N/A·NOT SOURCED`; 30/1's rule on trade in Palestine recorded in the cover, not encoded; a bank or non-Muslims among a company's shareholders do not taint it (143/1), so no shareholder test |
| B9 conduct | no interest-bearing margin (4/3; leverage is a riba loan, 234/2; 52/3); no currency or gold trading without possession, "Islamic" forex included, and no deferred currency exchange (234/2, 237/1, 51/4, 92/1); share lending and leasing **permitted** (211/1), a broker's programme per `HFCP-Q11`; the investor's own cash kept out of riba banks unless compelled, any interest given to general good causes and never used for taxes (231/1, 114/1, 4/3); short selling, share class, options and futures on shares, and fractional shares `N/A·NOT SOURCED`; 143/1's reform stake recorded, not applied (`+local`) |
| B10 receivables + cash | — |
| B11 published list | — (the Council publishes no company list) |
| Data basis | not stated (`HFCP-Q12`) |
| Exceptions | Islamic banks: excepted from `act_banking_interest` and traded by dependency, whatever their mix of money and assets (218/1; B4, B7; `HFCP-Q10`) |

**Open terms (`HFCP`, NEW),** each with its interim (§C5: a verdict that turns on one is `BORDERLINE`
unless its interim decides it):

| Term | What the text leaves undefined | Proposed interim |
|---|---|---|
| `HFCP-Q1` | B1 lines the rulings leave to the filing: Islamic financing or sukuk whose structure is not named, lessee leases not classified, convertibles, hybrids, preference shares issued, accrued interest | **Count:** `loans`, `bonds`, `convertibles` and `hybrid` that carry interest, commercial paper issued, accrued interest payable, any borrowing whose contract carries interest even if a third party pays it (231/1, 99/1), `receivables_discounted` (50/3, 74/1, 6/1), any lease the filing names as from a conventional bank or finance company (123/2, 98/3), and Islamic financing or sukuk the filing names as tawarruq or commodity murabaha (145/1, 188/1), or as murabaha, instalment or ijara financing from a conventional bank (123/2, 74/1, 98/3). **Out:** Islamic financing or sukuk the filing names as murabaha, ijara (ending in ownership), istisna, musharaka or mudaraba with an Islamic bank or under a Shariah board (26/2, 161/2, 123/2, 201/2, 185/1, 53/3). **Computed in and out, decided only where both agree:** Islamic financing or sukuk whose structure the filing does not name, `finance_lease`, `operating_lease`, `lease_unspecified` and `preference_shares_issued` (no ruling read classifies a lease by its accounting class: 201/2 permits an Islamic bank's ijara ending in ownership on six conditions, among them the lessor bearing the asset's risk and its non-operating maintenance, which a filing's lease class does not show) |
| `HFCP-Q2` | B2: non-interest cash at a conventional bank, and receivables from credit sales and leases | **Non-interest cash:** `cash_non_earning` out of B2. This follows the later texts: 114/1 (2014) and 231/1 (2025) allow keeping money in a riba bank under necessity, and 83/2 (2010) holds a bank's non-interest services lawful; a company with no Islamic-bank alternative is taken to meet the necessity. Every verdict line prints `HFCP-Q2: non-interest cash at a conventional bank counted out under necessity (114/1, 231/1, 83/2); 4/3 (1996) forbade it`. **Silent filing:** presumed interest-earning (T4); B3's interest line usually settles it. **Receivables:** `loans_and_notes_receivable` and `captive_finance_loans` at interest are in. `lessor_net_investment_fixed_rent` and `fixed_price_instalment_receivable` are computed in and out, decided only where both agree |
| `HFCP-Q3` | B3's reach beyond interest and the B7 activities | **`rev_late_charges`:** counted unless the filing shows a charge not set by an interest rate, proportionate to the amount owed and paid to good causes, not kept (21/3 calls a penalty on a late debt riba; 48/1 allows a fine not set by an interest rate, not compounded, proportionate to the amount owed and paid into a special fund for good causes). **Also counted:** income from a co-branded or private-label credit-card programme with a conventional bank (`rev_services_to_noncompliant`; 129/3), `fx_forward_income` and gains on leveraged currency or gold trading (237/1, 51/4, 234/2), `dividend_noncompliant`, `equity_method_noncompliant` and `gain_noncompliant_securities` (51/2), wherever the filing splits them. **Not counted:** the company's purchases as a customer, such as insurance cover it buys (175/2 excuses compelled cover and cover of preponderant benefit) |
| `HFCP-Q4` | B4 for a company with no operating activity: no revenue from operations, or a shell whose assets are cash or debts | **Compute both of 218/1's recorded views and decide only where they agree, else `BORDERLINE`.** (a) The trade-goods view (133/1's "like goods") gives PASS. (b) The asset-predominance view (218/1's second view) gives PASS only where non-cash, non-debt assets exceed 50% of total assets; the text puts the line at *"الزيادة عن النصف"* ("more than half"). Where cash predominates, trading the share at a price other than its cash is riba al-fadl under 211/1. A company with operating revenue in the latest period passes B4 (the base rule) |
| `HFCP-Q5` | B5: the base of "the haram money that resulted from this dealing" (103/1), who owes it, and its destination | **Base:** all realised profit (dividends and gains) on a holding that fails, the cautious reading (51/2 calls the returns on such shares unlawful money). Beside it, print the narrower amount: the company's impermissible share of income × dividends received (200/3's "known riba share" reading). The operator picks, as 4b has it. **Who owes:** the holder who realised the profit. **Destination:** general good causes or the poor, without intending a reward; not taxes, mosques or worship, and never the holder's own benefit (231/1, 51/2, 4/3) |
| `HFCP-Q6` | B7's open list (30/1: "or the like, which Islam prohibits consuming and benefiting from") | Per §C5. `act_adult_entertainment` counted beyond films and magazines: all adult content, lewd songs (105/1) and indecent images (149/1, 233/1). `act_music` computed in and out (105/1: disputed; avoid the doubtful). `act_cinema_film` computed in and out (149/1 and 212/1 permit production and distribution on content conditions a filing does not show; 99/2 bars depicting prophets). Video games not counted (171/2: disliked). `act_tobacco` and the weapons and defence ids computed in and out (no ruling in the archive). Hotels and restaurants: only their revenue from the named activities counts |
| `HFCP-Q7` | B7 "idols ... statues" (*الأصنام ... التماثيل*): which products count | `act_idols_statues` counts revenue the filing classifies as idols, religious images for worship, statues, sculptures or figurines of animate beings: complete statues may not be made, owned or traded (157/1). 3D models for medical, industrial or engineering use not counted (150/1). Dolls and toys computed in and out, decided only where both agree: 149/1 and 150/1 cite the Prophet's approval of Aisha's dolls, while 157/1 bars complete figures |
| `HFCP-Q8` | B7 narcotics: medical use | Recreational cannabis and illicit narcotics counted (7/1). Prescription controlled substances not counted: 128/1 (2015) permits morphine for the gravely ill under a specialist's supervision, with no alternative, at the needed dose and without greater harm. Medical cannabis computed in and out, decided only where both agree (128/1's conditions are a prescriber's, which a filing does not show, and 7/1 bars growing narcotics) |
| `HFCP-Q9` | B8: what "a party known beforehand to use it in prohibited work" (112/1) covers for a company | **Counted** where the filing shows it, with an E-id: property leased or sold to a conventional bank, or sales to a business in a B7 entry for use in that activity (a named tenant, customer or segment). **Computed in and out, decided only where both agree:** services supplied to a conventional bank or insurer as a named customer or segment (6/1 and 83/2 bar such work to a worker as cooperation in sin; whether that reaches a supplier company is a reading). Anything else is not counted, and the line prints `B8 reach open (HFCP-Q9)` |
| `HFCP-Q10` | B7's exception: what an "Islamic bank" is (218/1) | As `FTSEIR-Q2`: a bank whose own annual report carries a Shariah supervisory board's report on all its operations (123/2 names the Shariah board's audit of contracts as what makes murabaha lawful) |
| `HFCP-Q11` | B9: whether a broker's fully paid lending programme is the lending or lease 211/1 permits. Collateral and rebates are not ruled on | Lend only where the programme pays a stated fee and the investor receives no interest on collateral or rebate; otherwise not lent |
| `HFCP-Q12` | The data basis: which statements, as of when | The latest annual and the latest interim filings, each tested, consolidated, with E-ids, decided only where both agree. Under a zero threshold, a line in either is a fail on that reading |
| `HFCP-Q13` | B1: card-acceptance fees. 6/1 calls a merchant's sale of its card receivable to the bank below face value riba (*"ضع وتعجل"*); 129/3 (2015) permits an issuing Islamic bank's commission from the merchant for collecting its debts and as brokerage, from the merchant's own profit | `exp_card_acceptance` computed in and out, decided only where both agree: (a) 129/3's reading, a fee for collection and brokerage, not counted; (b) 6/1's reading, a discounted sale of the merchant's receivable, counted. Only where the filing shows the fee; a silent filing is not presumed to have one |

- **`hfc-palestine`: a national fatwa council's zero-tolerance screen.**
  - **The ruling.** The Higher Fatwa Council of Palestine was asked by name about the 30% debt and 5% income tolerance
    (103/1, 2013). It found no Shariah evidence for the ratios and prohibited dealing in such companies, "little or much".
    143/1 (2016) extended this to lending at riba, whatever the amount or the share of income. 51/2 permits shares only in
    companies that neither deal in the prohibited nor take or give riba.
  - **No tolerance, so B1-B3 are a defined zero.** They are never `—`, which under row 4d (i)(a) would fall through to a
    lower rank's 30%.
  - **Its financing lines come from its own rulings.** Murabaha, ijara ending in ownership and parallel istisna with an
    Islamic bank are out. Organized and temporary tawarruq is counted as riba financing, as is any "murabaha" or instalment
    financing from a conventional bank.
  - **Activities.** Its activity test is a lawful activity free of prohibited things (133/1, 218/1). Its own rulings name
    the activities: riba finance, alcohol, narcotics, pork, gambling and lotteries, pornography, idols and statues,
    commercial insurance, deferred gold and silver sales, cryptocurrency, and network marketing (eleven sourced entries).
  - **Where it is looser than other sets.** It sets no illiquid floor for an operating company; it permits Islamic banks
    by dependency; it permits lending and leasing shares, against AAOIFI's Standard 21.
  - **Where it is stricter than every held set.** It bars leasing or selling property to a riba bank (112/1), and it
    counts a tawarruq facility as riba debt.
  - **What a verdict is.** The tool's reading of the resolutions, never a ruling of the Council. The set will pass few
    companies, which is its faithful result.
- **Recorded in the cover, not blocks.**
  - Zakat (133/1 §4-5) is not a block; its printed figures are garbled by the font, and none is transcribed.
  - The shareholder rule (143/1: a bank or non-Muslims among a company's shareholders do not taint it), so no shareholder
    test is added.
  - The reform exception (143/1) is recorded and not applied (B9).
  - 30/1's Palestine-specific trade rule is not encoded (B8).
  - 207/1 (2022): the fractional-reserve banking system contradicts the Sharia; the later 218/1 (2023) still permits
    Islamic banks' shares by dependency, the legally required reserve excused as necessity ([HFCP-207][hfcp-207] F).
  - Rulings with no filing line: an early-payment discount fixed in the contract is riba (172/1); no trading during Friday
    prayer (168/2); no work building churches (archive id 163); no keeping predatory animals, zoos excepted (223/2); no
    illegal antiquities trade (85/1); no sale of impure substances (173/2); no printing or binding of the Torah or the
    Gospel, or printing of anything contrary to Sharia, by a Muslim (55/3, archive id 88) ([HFCP-172][hfcp-172],
    [HFCP-168][hfcp-168], [HFCP-id163][hfcp-id163], [HFCP-223][hfcp-223], [HFCP-85][hfcp-85], [HFCP-173][hfcp-173],
    [HFCP-55-3][hfcp-55-3] F).
- **How it differs (invented worked examples).**
  - **`EX-PS1`:** interest-bearing debt 2% of total assets, interest income 0.3% of revenue, no excluded activity. It
    passes every held set's B1-B3 and fails `hfc-palestine`.
  - **`EX-PS2`:** an operating company with no debt, no interest income and no excluded activity, whose filing names a
    conventional bank as tenant of part of its building, the rent below 5% of revenue. No held set fails it on that line
    (`sc-malaysia-sac`, `ojk-des` and the REIT branch of `ftse-idealratings` count tenant rent inside 5% tests it meets);
    `hfc-palestine` fails it (112/1).
  - **`EX-PS3`:** an operating company with no debt, no interest income and no excluded activity, 85% of whose assets
    are in non-interest current accounts. It fails the floors of `dic-screen`, `aaoifi-ss21` and `psx-meezan` and
    `ftse-yasaar`'s cash test, and passes `hfc-palestine` (no floor for an operating company, 133/1, 218/1; that cash out
    of B2 under `HFCP-Q2`).
  - **`EX-PS4`:** a company whose only debt is a commodity murabaha (tawarruq) facility from an Islamic bank, with no
    interest income and no excluded activity. A set that counts Islamic financing out of B1 passes it; `hfc-palestine`
    fails it (145/1, 188/1).
  - Every held set tolerates some interest-bearing assets (`ojk-des` any amount: its B2 is `—`); this set tolerates none.
    Against `iifa-oic`, the other zero-tolerance set, it splits on B1's lines (tawarruq and conventional "murabaha"
    counted here), B4, B7 (idols and statues, network marketing, crypto and deferred gold named here), B8 (`EX-PS2`) and
    B9 (share lending permitted here).

**Source lines** (F, read 2026-11-15; the texts are Arabic PDFs and the package cites the Arabic; the archive's own links
under `/website2025/majles/showfile/` return 404, and the live PDFs are at `/majles/show.php`):

[hfcp-103]: https://www.darifta.ps/majles/show.php?id=201
[hfcp-133]: https://www.darifta.ps/majles/show.php?id=240
[hfcp-143]: https://www.darifta.ps/majles/show.php?id=250
[hfcp-211]: https://www.darifta.ps/majles/show.php?id=428
[hfcp-218]: https://www.darifta.ps/majles/show.php?id=450
[hfcp-51-2]: https://www.darifta.ps/majles/show.php?id=65
[hfcp-4-1]: https://www.darifta.ps/majles/show.php?id=1
[hfcp-4-3]: https://www.darifta.ps/majles/show.php?id=295
[hfcp-6]: https://www.darifta.ps/majles/show.php?id=4
[hfcp-7]: https://www.darifta.ps/majles/show.php?id=5
[hfcp-10]: https://www.darifta.ps/majles/show.php?id=11
[hfcp-21]: https://www.darifta.ps/majles/show.php?id=33
[hfcp-21-3]: https://www.darifta.ps/majles/show.php?id=35
[hfcp-26]: https://www.darifta.ps/majles/show.php?id=40
[hfcp-30]: https://www.darifta.ps/majles/show.php?id=45
[hfcp-47]: https://www.darifta.ps/majles/show.php?id=57
[hfcp-48]: https://www.darifta.ps/majles/show.php?id=60
[hfcp-50-3]: https://www.darifta.ps/majles/show.php?id=66
[hfcp-50-5]: https://www.darifta.ps/majles/show.php?id=72
[hfcp-51-4]: https://www.darifta.ps/majles/show.php?id=71
[hfcp-52]: https://www.darifta.ps/majles/show.php?id=76
[hfcp-53]: https://www.darifta.ps/majles/show.php?id=79
[hfcp-55-1]: https://www.darifta.ps/majles/show.php?id=86
[hfcp-55-2]: https://www.darifta.ps/majles/show.php?id=87
[hfcp-55-3]: https://www.darifta.ps/majles/show.php?id=88
[hfcp-74]: https://www.darifta.ps/majles/show.php?id=146
[hfcp-79]: https://www.darifta.ps/majles/show.php?id=159
[hfcp-83]: https://www.darifta.ps/majles/show.php?id=170
[hfcp-85]: https://www.darifta.ps/majles/show.php?id=175
[hfcp-92]: https://www.darifta.ps/majles/show.php?id=185
[hfcp-98]: https://www.darifta.ps/majles/show.php?id=194
[hfcp-99-1]: https://www.darifta.ps/majles/show.php?id=195
[hfcp-99-2]: https://www.darifta.ps/majles/show.php?id=196
[hfcp-102]: https://www.darifta.ps/majles/show.php?id=199
[hfcp-105]: https://www.darifta.ps/majles/show.php?id=204
[hfcp-112]: https://www.darifta.ps/majles/show.php?id=247
[hfcp-114]: https://www.darifta.ps/majles/show.php?id=218
[hfcp-121]: https://www.darifta.ps/majles/show.php?id=278
[hfcp-123]: https://www.darifta.ps/majles/show.php?id=282
[hfcp-128]: https://www.darifta.ps/majles/show.php?id=287
[hfcp-129]: https://www.darifta.ps/majles/show.php?id=289
[hfcp-129-3]: https://www.darifta.ps/majles/show.php?id=265
[hfcp-134]: https://www.darifta.ps/majles/show.php?id=241
[hfcp-145]: https://www.darifta.ps/majles/show.php?id=238
[hfcp-149-1]: https://www.darifta.ps/majles/show.php?id=258
[hfcp-149-2]: https://www.darifta.ps/majles/show.php?id=259
[hfcp-150]: https://www.darifta.ps/majles/show.php?id=260
[hfcp-157]: https://www.darifta.ps/majles/show.php?id=268
[hfcp-158]: https://www.darifta.ps/majles/show.php?id=269
[hfcp-161]: https://www.darifta.ps/majles/show.php?id=274
[hfcp-id157]: https://www.darifta.ps/majles/show.php?id=157
[hfcp-id163]: https://www.darifta.ps/majles/show.php?id=163
[hfcp-168]: https://www.darifta.ps/majles/show.php?id=306
[hfcp-171-1]: https://www.darifta.ps/majles/show.php?id=313
[hfcp-171-2]: https://www.darifta.ps/majles/show.php?id=314
[hfcp-172]: https://www.darifta.ps/majles/show.php?id=315
[hfcp-173]: https://www.darifta.ps/majles/show.php?id=316
[hfcp-175]: https://www.darifta.ps/majles/show.php?id=320
[hfcp-185]: https://www.darifta.ps/majles/show.php?id=396
[hfcp-188]: https://www.darifta.ps/majles/show.php?id=402
[hfcp-200]: https://www.darifta.ps/majles/show.php?id=365
[hfcp-201]: https://www.darifta.ps/majles/show.php?id=420
[hfcp-207]: https://www.darifta.ps/majles/show.php?id=377
[hfcp-212]: https://www.darifta.ps/majles/show.php?id=429
[hfcp-223]: https://www.darifta.ps/majles/show.php?id=459
[hfcp-231]: https://www.darifta.ps/majles/show.php?id=473
[hfcp-233]: https://www.darifta.ps/majles/show.php?id=477
[hfcp-234]: https://www.darifta.ps/majles/show.php?id=480
[hfcp-237]: https://www.darifta.ps/majles/show.php?id=484
[hfcp-list]: https://www.darifta.ps/majles/indexmaj.php
[hfcp-archive]: https://www.darifta.ps/main/jenesearcall.php?=%D8%A3%D8%B3%D9%87%D9%85

For `citations.json` (each hash is of the served PDF, except where the row says otherwise):

| Key | Ruling | sha256 of the served file |
|---|---|---|
| `hfcp-103` | 103/1 | `0a034c0354978be85d0f524c642d3bcd0b359a300e35dccb736a057a5812649c` |
| `hfcp-133` | 133/1 | `6f76b92bc364303a8089b928fb912ed279f7c017f5bec549fd85fa09896d4c55` |
| `hfcp-143` | 143/1 | `c7cb674ad4adfa80288f25200b979383fece90c8039f2fb9232a63ab0745ebe8` |
| `hfcp-211` | 211/1 | `b856d19a8c6167d7afb9159f5cf5706baf7605b8b27be30ba6f7ed9b258a7c1a` |
| `hfcp-218` | 218/1 | `70418c696b61f32ec41a0d3986484cb048a7378cff6e720afc5d5a4cab066115` |
| `hfcp-51-2` | 51/2 | `fb292f447d2be4f45e3143c6e32aff4700b5883e80c38898605e46259e47fc97` |
| `hfcp-4-1` | 4/1 | `3f3617a44b7ae1493ec10cb91e5aafba9604df77fa2bf3f29b4bdefcb8b3a141` |
| `hfcp-4-3` | 4/3 | `fc1917419fca24cdaf39a1605f667a6db8de51a7a7e1a61b56f310b15a1c65d0` |
| `hfcp-6` | 6/1 | `bdff67047eea7c4ab260a9c1976a63363024b72d43b134db28b8856f8ba74f2f` |
| `hfcp-7` | 7/1 | `0325e45fd5df177aed33c1c2b942cb1bcc0cda645ae8a4084257781fa05578f8` |
| `hfcp-10` | 10/2 | `29518c15b82c9aab815d8dd38ec84470c19c874a1697d132712ddea51a21b368` |
| `hfcp-21` | 21/1 | `d3d8e23ca0b2b04d7384a06fd3f7bd699cacaf4c430759aae551a65b378be43c` |
| `hfcp-21-3` | 21/3 | `bcbe997d78c970c80a6d7fc5890d8f7d224bce51997b5413a12f4ce10f3ace26` |
| `hfcp-26` | 26/2 | `fb4874aa300142e0b2c2b910a80915f8a88bd2812e0e51848df4baa7c28b9401` |
| `hfcp-30` | 30/1 | `92c9ee89c705a46fda2f334386fa2d79a0be6f6497fd8adc852d9f558d3d2966` |
| `hfcp-47` | 47/1 | `1d92149e201b9b78ec172dcc194ba70f483ea56bcaf7fc9c2bd2e88b6d8d20d1` |
| `hfcp-48` | 48/1 | `408badbdc82ee22854b2097df0a6b5660867684ec3897c4688a2a2bd0d462519` |
| `hfcp-50-3` | 50/3 | `737f6f7e5f7674d156d79b53d365bc409f6555a7764eff29d4f9c58e99d2d4a5` |
| `hfcp-50-5` | 50/5 | `6bd731c44ab1d068422bbfa91bd72dae6b0c03bd221b7fcdf92fa959e73a4a26` |
| `hfcp-51-4` | 51/4 | `422c7b277db6805abc972a884cb467684aba1cb1309f2f9dcef9147eafcda715` |
| `hfcp-52` | 52/3 | `910bf8500cd4be3211bcca059167ced9551a374c3af53bdbe0004e8c972c99d8` |
| `hfcp-53` | 53/3 | `37a20418d4bd90f6d5bdd1b24b050911c655d2c1c0f71e02eff56ed55bde4bde` |
| `hfcp-55-1` | 55/1 | `beb4567efc2f13554d4200efbf6559a13ebd320f038016c99802456d1d1f0e0e` |
| `hfcp-55-2` | 55/2 | `70ced217354f9d28af0f5af8f804ee2098d1503e3ba215e3a310e1776ea11a6f` |
| `hfcp-55-3` | 55/3 | `bce7b94c3bae883bfcabc9c667093f75f919b4a8372bcac2485cbd4deced696f` |
| `hfcp-74` | 74/1 | `722495317495bc661119b6c3717031661db1af0b12a7de2b5af84058a4f144cc` |
| `hfcp-79` | 79/2 | `099108998f045ce20f48b0c70ab2791fe46c81946924b9173026cc152273b174` |
| `hfcp-83` | 83/2 | `28002f472e2682cc21c90a06958d5dd80fdd9c1844f3fab77c74d2c314622f9d` |
| `hfcp-85` | 85/1 | `0f6ce487871c8a2159ad09c603e6dfe69b124107861e926dba5e2a27eed5be65` |
| `hfcp-92` | 92/1 | `5f68aa3ab2a9651ea7db1d884d1b74e82e131c2172fd650b12a3c3ba3eb19ea9` |
| `hfcp-98` | 98/3 | `cfbaf9eed7aad31f3dda6f419ade9fcf0605b8740f500d252dac020ef01108b8` |
| `hfcp-99-1` | 99/1 | `f9ab226675d084183cb9d4fe02462450d4090103b654fa03d100a54f6495a73f` |
| `hfcp-99-2` | 99/2 | `fca6de4a4569dd18670ca78a345bc98c0f8a5f682f6bff7f810b5445aa27ab45` |
| `hfcp-102` | 102/1 | `1264c72a9cb064f4da4c84e6a1a2a0c087923436d9bb1f5dc2654bd9f7f591aa` |
| `hfcp-105` | 105/1 | `f3406e3e3362c81718b02c2c6a818f3fab164421753a99a6e0f408a669fb90cd` |
| `hfcp-112` | 112/1 | `32e2ed9f3623cd6c5f072fb9002ecf3465789d57028799448f196760a3d4acee` |
| `hfcp-114` | 114/1 | `574ff1e20fb53eb21020bb8c6919bc2c6e28c88d8ec37a66b38c5b6fce523d34` |
| `hfcp-121` | 121/1 | `f0a9f521996bd0cbaa1df5078582dedcfdf93932336dcae62e75e7bb7ccc9062` |
| `hfcp-123` | 123/2 | `9baddef742a00810e208afe8e24a7d69f0a37b088721a3c90b3c2841a929c93b` |
| `hfcp-128` | 128/1 | `0d20cdc55e6507bd9ee0bcf2086e816f7b34ecacc20afe3803b2211bdbfae460` |
| `hfcp-129` | 129/2 | `b5013c0406d6b7f15462888d8321a50c97e54a76651808b1a297f7097c1b643b` |
| `hfcp-129-3` | 129/3 | `31c208bfdec24b1e81440d264983f0ac9e98548db0f87af03a1a27c49e24131d` |
| `hfcp-134` | 134/1 | `6de77630c133d7dfef7941800a4ca3e5ced563a0a33efc53bc19db0d22468fae` |
| `hfcp-145` | 145/1 | `467731f1836cf2c4c84eabb299dd2f29c42851353aef74003cd36ca30ab33e04` |
| `hfcp-149-1` | 149/1 | `bac02b63886fc44a253db3ebfb5c4282c3e01b26993a77460ce868bfdce31b28` |
| `hfcp-149-2` | 149/2 | `df32e6bc37606f10241bc916d456bbcf954f8bd830e7cdf28ced9e8281c9142a` |
| `hfcp-150` | 150/1 | `6c39524ded2d3cfb4e29896840547ed1b1bb193d599d8ac2ec8cb0972366bcc1` |
| `hfcp-157` | 157/1 | `453f3aab65c99996df89ebc6a5f417662ce18868d2faaa35c5b43f593e61350d` |
| `hfcp-158` | 158/1 | `8811214bf578847e37b4cb03734f05607d4c00dd10830138c5aebcc027b4a404` |
| `hfcp-161` | 161/2 | `9db9066db5ce115552ba7d01a4e321221d3d0c1a9240d35f633315a38b128c4e` |
| `hfcp-id157` | archive id 157, no number printed | `8689368861888f25a784166ac9288466753e4dc8e162acdfed9647b6bb11b21d` |
| `hfcp-id163` | archive id 163, no number printed | `8707df3d694381b4edc03c6853b0c37a86b2f61f8bd2d8779bb48d08f9609cec` |
| `hfcp-168` | 168/2 | `c0214df94f423fae08016828796b2fad71df73538bd2578b239c95cb7d66365e` |
| `hfcp-171-1` | 171/1 | `80658b78de74298aca2690d269a1bab9df735578f164cbc00238c22b89eb5a14` |
| `hfcp-171-2` | 171/2 | `1291279391dff427cee7f289a8777e9164d7d580234fb64b0ab2fa00f353eb2a` |
| `hfcp-172` | 172/1 | `c091c000bbddcd0c7ba26ad4de2fe91fcdeeeaf8a4a1726ea1bdcc92acae56ec` |
| `hfcp-173` | 173/2 | `a9e9185e3398168585c63e9f67666a84914030fd53a32e9373fb6a5c1417bcac` |
| `hfcp-175` | 175/2 | `6bb30da6bdfff8823f23c98ec829f1178e63f8c8f2b036998c29caded22e39ca` |
| `hfcp-185` | 185/1 | `80addcc1c86bf4c649de4c47b014c825d345e82d50b460524c4c2cc9e907d98a` |
| `hfcp-188` | 188/1 | `517122928094048fd92e74714439b4796922919afc775165d8fd368915f1bb40` |
| `hfcp-200` | 200/3 | `9d0361f3c91063344b898e7aa1bebd5e94eae0712cfa5f90f99e2fb98805b856` |
| `hfcp-201` | 201/2 | `1ae60721e7b49c9dc84e18a4b9f4dbbe8a4062371907aee7b96005e1c31cd2d7` |
| `hfcp-207` | 207/1 | `51abbe994955754228d31f3fc27d8c794d8dcf29f330a18caa0136b92260a8f7` |
| `hfcp-212` | 212/1 | `649a0ed05a87697c11d6e6f2de808fb98b26ba29a1f34a4b1763245b2ecc6ae6` |
| `hfcp-223` | 223/2 | `18708c9c8d28211cea3f26f872ac40aacc537443715ee332c1d99ac07144d83a` |
| `hfcp-231` | 231/1 | `1c217b6647d637d1592473b313e4bd482022b486d4d6c4c8014ccae2901473cf` |
| `hfcp-233` | 233/1 | `b22c14f58bc5ab1e3268d71ebf2d4e621d6c203910881a71bfc3d14ddab2dc8e` |
| `hfcp-234` | 234/2 | `a2f7556678117e875dc94a944bade0246b06e84a618ab83422e2864ceba5206c` |
| `hfcp-237` | 237/1 | `4756ea778b85dec7da983b24d4d44211ef00f54df24e39082ba8bb225e70cc8d` |
| `hfcp-list` | the "latest ten" page (the hash is of the saved text) | `6c1cc32ad39391a14fa9715b236ff73b695498cabee66d92d5db7a1e3256e24c` |
| `hfcp-archive` | the archive, 435 resolutions (the hash is of the saved list) | `19fe6feaf37a6411d1eaea2bd1b45ebe0f4cfe63c2755486eb516393f95d1a71` |

## `secp-sgr`

- **Scope: a regulator's screen**, the minimum tolerance levels Pakistan's securities regulator notified for every person
  other than the issuer who claims that a listed company's shares are Shariah-compliant (para. 2(a), for s. 451(2) of the
  Companies Act, 2017). **The publisher's own scope:** that claim, made under Pakistan's Companies Act about listed
  shares; the ratios themselves are general and apply to any filer's statements, as `psx-meezan`'s do. Not an index rule
  and not a fund's mandate. A verdict is the tool's reading of the notification, never an approved screener's certified
  list: a Shariah board's recorded deviations and SECP's relaxations are not reproduced.
- **Publisher:** the Securities and Exchange Commission of Pakistan (SECP): S.R.O. 1348(I)/2023 of 2023-09-19 (file
  SECP/IFD/SGR/001), notified under the *Shariah Governance Regulations, 2023* (S.R.O. 1314(I)/2023) reg. 10(1)(b), with
  reg. 10(1)(a) of the same regulations for B7 and the data basis.
- **Edition:** `2023-09-19+sgr-2023` (the notification's date; SGR 2023 for B7). Neither text carries a version number.
- **Current, under row 5d (i)(a)** (a notification is not issued in editions): SECP's own Notifications list, read
  2026-11-15 (1,159 rows, newest 2026-10-30), lists it as "Notification – SGR Shariah Screening" (25/09/2023) and names
  nothing later on Shariah screening. The only Shariah rows listed after it are the May 2026 draft amendments to SGR 2023 (S.R.O.
  802/2026(I), dated 2026-04-29 in its text, not in force), which amend regs. 2, 3, 4, 8, 13 and 17, insert a reg. 6A and
  change forms and schedules, leaving regs. 10-11 as they are ([SECP-draft][secp-draft] F), and S.R.O. 729 of 2024 (AAOIFI
  standards). SECP's *Islamic Finance Bulletin 2025-26* (July 2025 to June 2026) records PSX's KMI revamp and the
  2026-03-10 approval of a second screening process, and no change to the notified levels ([SECP-notifs][secp-notifs],
  [SECP-IFB-2526][secp-ifb-2526] F). SECP's Regulations list names nothing after SGR 2023 ([SECP-regs][secp-regs] F; read,
  not saved). **The Notifications list's one row listed by number only, read 2026-11-16:** "SRO1351(1)2023 dated
  22-09-2023", dated 2023-09-22, three days after S.R.O. 1348's own date (listed 22/09/2023, beside the notification's
  25/09/2023 row), answered with a challenge page on 2026-11-15 (not reached then; nothing worked around) and was served
  normally on 2026-11-16 ([SECP-SRO1351][secp-sro1351] F, read 2026-11-16). Its one file, `SRO135112023-dated-22-09-2023.pdf`
  (application/pdf, 98,054 bytes, sha256 `38616b86a0c42e380af3d3ac3ef8b3e05c7b666ee90522e2b7fd1eaa93d91ffd`), is a one-page
  scan with no text layer, read by OCR and checked by eye. It is S.R.O. 1351(I)/2023 of 22 September 2023, a Finance Division notification
  under s. 285(8) of the Companies Act, 2017, superseding S.R.O. 840(I)/2017 and 1126(I)/2019, by which the Commission's
  powers under *"sections 279 to 283 and 285 of the said Act in respect of public interest companies, large sized
  companies and medium sized companies"* (as the Act's Third Schedule classes them) *"shall be exercised by the Company
  Bench of the High Court"*, with one exception: *"public sector companies to the extent of the Federal Government"*. It
  does not touch S.R.O. 1348(I)/2023 or Shariah screening. **Listed the same day, not read:** "Notification – Delegation
  of Powers under SGR 2023" (22/09/2023, [SECP-notifs][secp-notifs] F), which answered with a challenge page on
  2026-11-20 (not reached; nothing worked around); its title names a delegation of powers under the regulations, and no
  read shows what it holds. So no row read amends the notified levels, and no row listed names a change to them.
  **Watch:** SGR reg.
  10(1)(b)(ii) has SECP review the levels at least every three years and notify any change with at least six months'
  transition; the notification is 38 months old and no change is notified, so the cover check re-reads the Notifications
  list.
- **Package:** `secp-sgr@0.1.0`, `framework: religious`, NEW `authority: regulator`, `status: active`, term prefix `SGR`,
  11 open terms. Label at setup: *a regulator's notified levels (Pakistan); never a screener's certified list*. Launch row
  39.

| Block | **`secp-sgr`**: Securities and Exchange Commission of Pakistan, S.R.O. 1348(I)/2023 of 2023-09-19, the notified *acceptable quantitative tolerance levels and other conditions for Shariah screening of securities and companies*, para. 2 (listed securities), with the *Shariah Governance Regulations, 2023* (S.R.O. 1314(I)/2023), reg. 10; `edition: 2023-09-19+sgr-2023` [SECP-SRO1348][secp-sro1348], [SECP][secp], [SECP-notifs][secp-notifs] F |
|---|---|
| B1 debt | interest-bearing debt ÷ total assets **< 37%** ("should be less than", its gloss "does not exceed": `SGR-Q1`), long- and short-term, on the reporting date; no averaging; lines: bonds, TFCs, commercial paper, conventional bank loans, finance lease, hire purchase, preference shares issued, "etc." (`SGR-Q2`); debt not on interest out (2(a)(i)) |
| B2 interest-bearing assets | non-Shariah-compliant investments ÷ total assets **< 33%** (`SGR-Q1`): interest-bearing deposits, equity investments in non-compliant companies, conventional mutual funds and money-market instruments, commercial paper, bonds and TFCs, T-bills, certificates of investment and deposit, national and defence saving certificates, derivatives, "etc." (2(a)(ii); `SGR-Q3`); a deposit not stated Islamic counted (T4) |
| B3 income | non-Shariah-compliant income ÷ total revenue (gross revenue plus any other revenue) **< 5%** (`SGR-Q1`): gambling and casinos, **interest**, gharar (derivatives), conventional-insurance claim reimbursements, late-payment penalties, addictive drugs, alcohol, dividends from such businesses or non-compliant companies, "etc.", however earned (2(a)(iii); `SGR-Q4`); no majority test |
| B4 illiquid floor | illiquid ÷ total assets **≥ 25%**; **B4b**: price per share **≥** net liquid assets per share = (liquid assets − total liabilities) ÷ shares outstanding, on the reporting date (2(b); `SGR-Q5`, `SGR-Q6`); a condition for trading and transfer, whose breach leaves compliance to the parties (2(c); `SGR-Q7`: a buy fails, a holding is not a drift case) |
| B5 purification | — (none stated; SGR reg. 11(2)(e) leaves purification guidance to each approved screener) |
| B6 drift | no buffer; a holding excluded for a breach of 2(a)'s levels may be kept, and if still non-compliant after the next two quarters, sold within the next 30 days (2(g); `SGR-Q8`: the cautious reading, a sale due); at purchase and on a drift sale, what is owed `N/A·NOT SOURCED` |
| B7 activities | SGR reg. 10(1)(a), added by 2(a): core business (`primary_purpose`, `SGR-Q9`) not in conventional banking or insurance, interest-based lending, gambling, liquor, pork, non-halal food and beverages, non-compliant entertainment, tobacco, or other non-permissible activities (an open list, `SGR-Q9`); a memorandum stating such an object fails (`SGR-Q10`); weapons and defence not named |
| B8 counterparty | — |
| B9 conduct | — |
| B10 receivables + cash | — (liquid assets are B4b's) |
| B11 published list | — (each approved screener publishes its own list; none is held) |
| Data basis | the latest audited or reviewed half-yearly or quarterly statements, at their reporting date (SGR reg. 10(1)(b)(i)(2)); no averaging; SECP reviews the levels at least every three years, with six months' transition |
| Exceptions | SGR reg. 11(1)(b)'s entities a screener may not exclude (securities and companies SECP certifies Shariah-compliant, modarabas, takaful operators, any other entity SECP notifies, and Islamic banks and other Islamic financial institutions the State Bank regulates): a cover note. A Shariah board's deviations and SECP's relaxations (2(e)-(h)) are recorded, never applied (`SGR-Q11`) |

**Open terms (`SGR`, NEW),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `SGR-Q1` | B1-B3's comparator: "should be less than" (<) in each heading, "does not exceed" / "shall not exceed" / "should not exceed" (≤) in its gloss | decided only where both readings agree; a ratio exactly at 37%, 33% or 5% is `BORDERLINE` |
| `SGR-Q2` | B1's lines beyond those named ("etc."), and leases other than finance leases and hire purchase | count `loans`, `bonds` (TFCs and commercial paper issued included), `convertibles`, `finance_lease` (hire purchase included) and `preference_shares_issued`; `islamic_financing` and `sukuk_issued` out (the text says "on interest"); `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree (as `SECLK-Q12`) |
| `SGR-Q3` | B2's lines beyond those named ("etc.", "other Shariah non-compliant investments"); the silent-filing default; loans and lease receivables; which screen decides an investee's compliance | count `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`, NEW `funds_conventional` (every non-Islamic fund unit, by caution), NEW `derivative_assets` (balance-sheet fair value), and equity holdings in companies not shown to pass this set (by caution); a deposit the filing does not call Islamic is counted (T4); `cash_non_earning`, Islamic deposits and sukuk held out; `financing_receivable` and `lease_receivable` computed in and out, decided only where both agree |
| `SGR-Q4` | B3's "etc." | the named lines, plus revenue from every activity B7 excludes (the clause counts such income however it is earned), counted; NEW `rev_insurance_claims_conventional` (proposed with `sec-srilanka`) and the `rev_<sector>` line `rev_narcotics` (with `act_narcotics`, proposed with `iifa-oic`) for addictive drugs |
| `SGR-Q5` | B4's and B4b's "liquid assets" and "illiquid assets" | liquid = cash and equivalents, deposits, receivables, debt securities and other monetary assets (the liquid side DIC's B4 names); illiquid = total assets − liquid |
| `SGR-Q6` | B4b's market price: which date (the NLA is "on the reporting date") | compute at the reporting date's close and at the run's price date, decided only where both agree; shares outstanding from the filing's cover page |
| `SGR-Q7` | B4's consequence: 2(c) leaves compliance at transfer to *"the transacting parties, who may seek guidance from Shariah advisor"* | at purchase, a B4 or B4b fail is `FAIL` for the buy (the transfer condition unmet; an adviser's guidance is not reproduced), the clause printed; for a held name it is information, not a drift trigger (2(g) runs on 2(a)'s levels only); at sale, information |
| `SGR-Q8` | B6's "may disinvest ... within the next 30 days": permission or duty | the cautious reading: a drift sale due within 30 days of the second quarterly statement after exclusion that still fails, printed as `drift: sell by <date>`; the permissive reading printed beside it as information |
| `SGR-Q9` | B7's test ("core business activities of the company shall not include") and its open list ("include but not be limited to"; "Shariah non-compliant entertainment"; "other activities that are deemed Shariah non-permissible") | §3.1's rule for an undefined `primary_purpose` (largest revenue segment and more than half of revenue, decided only where both agree); revenue below that line counts in B3. `act_banking_interest`, `act_insurance_conventional`, `act_gambling`, `act_alcohol`, `act_pork`, NEW `act_food_non_halal` (proposed with `sec-srilanka`), `act_tobacco` and `act_adult_entertainment` counted; `act_music` and `act_cinema_film` computed in and out, decided only where both agree (as `SECLK-Q10`); conventional leasing and other conventional finance counted as conventional financial institutions; anything else per §C5, as `ftse-yasaar`'s non-exhaustive list is |
| `SGR-Q10` | B7's memorandum test for a filer with no memorandum of association | fail only where the charter names an excluded activity as an object; a general "any lawful purpose" clause passes; a charter not in the record is information, never `FAIL` |
| `SGR-Q11` | the deviations a screener's Shariah board may grant (2(e)-(f)) and SECP's relaxations (2(h)) | per §C5: a note, never a value; the tool applies the levels without deviation. A screener's disclosed deviation is that screener's certified decision, not this set's |

- **`secp-sgr`: Pakistan's regulator's notified minimum, shown current under row 5d (i)(a).**
  - SECP notified these levels under SGR 2023 reg. 10(1)(b), and every person other than the issuer who calls listed
    shares Shariah-compliant must use them, or other levels SECP approves (reg. 11(1)(a)), subject to a Shariah board's
    recorded deviations (2(e)-(f)) and SECP's relaxations (2(h)). PSX's KMI method is one such approved level (debt < 33%
    from its November 2026 re-composition, `psx-meezan`); the second approved screener's method is a candidate
    ([SECP-PR-0310][secp-pr-0310] F).
  - SECP's own Notifications list, read 2026-11-15 (newest entry 2026-10-30), names nothing later on Shariah screening:
    the May 2026 amendments to the regulations are drafts, not in force, and leave regs. 10-11 as they are
    ([SECP-draft][secp-draft] F); its one row listed by number only, dated 2023-09-22 (three days after S.R.O. 1348's
    own date), read 2026-11-16, is S.R.O. 1351(I)/2023, on the Commission's powers under ss. 279-283 and 285, given to
    the High Court's Company Bench ([SECP-SRO1351][secp-sro1351] F); the "Delegation of Powers under SGR 2023" row
    listed the same day is not read. SECP's *Islamic Finance Bulletin 2025-26* records no change to the levels.
  - Its B2-B4b values and line lists are PSX's pre-November-2026 brochure's. Its B1 (< 37%, against PSX's < 33% today),
    its drift rule (a holding may be kept two quarters, then sold within 30 days) and its activity list make it a screen of
    its own: a company with debt at 35% of total assets passes it and fails `psx-meezan`.
  - Against `sec-srilanka`, whose line lists follow the same PSX wording: its B1 divides by total assets alone, at 37%
    (`sec-srilanka`'s by the higher of total assets and market cap, at 33%), and it has a 25% illiquid floor with the par
    rule where `sec-srilanka` has a 70% liquid ceiling. No other launch set has a 37% debt ceiling today (`psx-meezan`
    carries < 37% only for re-compositions before November 2026).
  - A verdict under it is the tool's reading of the notification, never a screener's list: the Shariah board's
    deviations and SECP's relaxations are not reproduced.

**Source lines** (F, read 2026-11-15, `[secp-sro1351]` read 2026-11-16; `[secp]` and `[secp-pr-0310]` are held in criteria-detail §8 and the core's list, and `[secp-draft]`
in criteria-detail §8; they are copied here so this appendix's references resolve):

[secp-sro1348]: https://www.secp.gov.pk/document/notification-sgr-shariah-screening/?wpdmdl=49194
[secp-sro1351]: https://www.secp.gov.pk/document/sro135112023-dated-22-09-2023/
[secp-notifs]: https://www.secp.gov.pk/laws/notifications/
[secp-ifb-2526]: https://www.secp.gov.pk/document/islamic-finance-bulletin-2025-26/?wpdmdl=67371
[secp-regs]: https://www.secp.gov.pk/laws/regulations/
[secp]: https://www.secp.gov.pk/document/shariah-governance-regulations-2023-2/?ind=1695204925829&filename=Shariah-Governance-Regulations-2023.pdf&wpdmdl=49169
[secp-pr-0310]: https://www.secp.gov.pk/wp-content/uploads/2026/03/Press-Release-March-10-SECP-Approves-First-Independent-Shariah-Screening-Process.pdf
[secp-draft]: https://www.secp.gov.pk/document/draft-amendments-in-shariah-governance-regulations-2023-2/?wpdmdl=64416

| Key | Text | sha256 |
|---|---|---|
| `secp-sro1348` | S.R.O. 1348(I)/2023, 5 pp., created 2023-09-22, 107,186 bytes | `82d44fc3c5dc1b7463ddeff758bce49a2806d588ab515818d71f4e0fefd348d5` (the PDF) |
| `secp-sro1351` | S.R.O. 1351(I)/2023 of 2023-09-22, the list row's one file `SRO135112023-dated-22-09-2023.pdf`, 1 p., a scan with no text layer, 98,054 bytes, read 2026-11-16 | `38616b86a0c42e380af3d3ac3ef8b3e05c7b666ee90522e2b7fd1eaa93d91ffd` (the PDF) |
| `secp-ifb-2526` | *Islamic Finance Bulletin 2025-26*, 31 pp. | `28472a623305348473361dd1122781c16e84878917b2d8579c9720dac5a0ad4b` (the PDF) |
| `secp-notifs` | the Notifications list, 1,159 rows (a dynamic page) | `d194b62ddd0989fb20eecb1a2836b9bca6e2154c56a4fdce64b4c0aceb85bda4` (the saved text) |
| `secp-regs` | the Regulations list, 257 rows | none (read, not saved) |
| `secp` | SGR 2023, held | as held |
| `secp-draft` | the draft amendments, S.R.O. 802/2026(I), held | as held |
| `secp-pr-0310` | SECP's release of 2026-03-10, held, re-read | `ecffd7547341f9bcf53cc447bc2787f106a38bd78494f408c9ae7f7698357214` (the PDF) |

## `snb-capital`

- **Scope: one fund manager's screen**, SNB Capital's Shariah committee's investment controls, published in its public
  funds' terms (the same text in three funds' terms read); not one fund's screen.
- **Publisher:** SNB Capital (*شركة الأهلي المالية*), its Shariah committee (the terms' glossary: *"اللجنة الشرعية لشركة
  الأهلي المالية"*, "SNB Capital's Shariah committee"), §25(d) of its public funds' terms, part 1 (equity funds and equity
  ETFs) with parts 3-5.
- **Edition:** `2026-08-20`: a Saudi equity fund's terms, the regulator notified of the update 2026-08-20; the same text
  in a sector equity fund's terms (2025-06-24) and a third fund's (2026-07-16). The 2026 terms read *"ضوابط"* (controls)
  where the 2025 edition reads *"معايير"* (standards); the substance is the same.
- **Current:** the manager's own fund pages link each fund's terms at file names that name no edition, and each link
  served bytes identical to the regulator's copy on 2026-11-15 ([SNBC-page][snbc-page], [SNBC-page2][snbc-page2],
  [SNBC-TC-CMA][snbc-tc-cma], [SNBC-TC2-CMA][snbc-tc2-cma] F); the third fund's terms carry the same text
  ([SNBC-TC3-CMA][snbc-tc3-cma] F).
- **Package:** `snb-capital@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix `SNBC`,
  10 open terms. Label at setup: *a fund manager's committee screen (Saudi)*. Launch row 40.

| Block | **`snb-capital`**: SNB Capital, §25(d) *"Dawabit al-Lajna al-Shar'iyya lil-Istithmar"* ("the Shariah committee's investment controls"; the 2025 edition reads *"Ma'ayir"*, standards) of its public funds' terms, part 1 (equity funds and equity ETFs) with parts 3-5; set by SNB Capital's Shariah committee (the terms' glossary: *"اللجنة الشرعية لشركة الأهلي المالية"*); the same text in a sector equity fund's terms (CMA notified 2025-06-24, pp34-35), a Saudi equity fund's (2026-08-20, pp31-32) and a third fund's (2026-07-16, pp31-32), the first two each served at the manager's own undated link byte-identical to the regulator's copy, the third read from the regulator's copy; `edition: 2026-08-20` [SNBC-TC][snbc-tc], [SNBC-TC2][snbc-tc2] F |
|---|---|
| B1 debt | the company's total interest-bearing borrowing **≤ 33% of the greater of total assets and total market value** (part 1, fourth, (b)): *"ألا يزيد مجموع اقتراض الشركة بالفائدة الربوية المحرمة عن (33%) من إجمالي قيمة موجودات الشركة أو إجمالي قيمتها السوقية: أيهما أعلى"*; lines not named (`SNBC-Q1`); market value's date and averaging not stated (`SNBC-Q2`); applies to companies "whose activity is permissible and which sometimes deal in the prohibited" |
| B2 interest-bearing assets | the company's total **interest-bearing deposits ≤ 33%** of the same denominator (fourth, (a)): *"ألا يزيد مجموع الودائع بالفائدة الربوية المحرمة للشركة عن (33%)"*; deposits only, or every interest-bearing asset (`SNBC-Q3`); non-earning cash out |
| B3 income | income not compliant with the standards, **from any source, interest included, ≤ 5% of total income** (fourth, (c)): *"من مختلف المصادر عن (5%) من إجمالي الدخل الكلي للشركة، سواء أكان مصدر الدخل من الربا أو من مصادر أخرى"*; "total income" undefined (`SNBC-Q4`); no majority test; the ratios *"لا تعني جواز"* (do not make the prohibited permissible) |
| B4 illiquid floor | — |
| B5 purification | stated for the fund: non-compliant revenue purified (fourth, (d); sixth); **amount = (the company's non-compliant revenue ÷ its total revenues) × cash dividends received** (seventh): *"بضرب نسبة هذا الإيراد من إجمالي إيرادات الشركات المستثمر فيها في مبلغ التوزيعات النقدية المستلمة"*; set aside yearly for charity (part 4); gains not named (`SNBC-Q8`). `label: purification`, `attribution: revenue_share` |
| B6 drift | **sale within 90 days** of a change of Shariah classification (eighth): *"يجب التخلص من أسهم شركة تغير تصنيفها الشرعي ... خلال (90) يوما من حدوث هذا التغير"*; part 5 counts the 90 days from the date of the yearly study; **hold exception:** where interest-bearing loans exceed 33% *of market value* by a small amount (*"بقدر قليل"*), the shares may be kept with the committee's approval, no new shares bought, and the prohibited revenue purified (eighth (a)-(c); `SNBC-Q7`); no buffer otherwise; the clock's start `SNBC-Q10`; a drift sale owes `N/A·NOT SOURCED` beyond B5 |
| B7 activities | investing in shares of companies whose activity is prohibited is barred, *"كالبنوك التقليدية، وشركات الخمور، والدخان، والخنزير، والقمار، ونحوها"* ("such as conventional banks, alcohol, tobacco, pork and gambling companies, and the like", second); **insurers only where a Shariah committee supervises their business** (third): *"لا يجوز الاستثمار في أسهم شركات التأمين إلا إذا كان لها لجنة شرعية تشرف على أعمالها"*; permissible examples: cement, transport, telecommunications (first); test: the company's activity (`primary_purpose`, `SNBC-Q5`); the list is open ("and the like", `SNBC-Q5`); weapons and defence not named; `entity_scope` not stated (`consolidated`); the insurer condition `SNBC-Q6` |
| B8 counterparty | — |
| B9 conduct | stated for the fund: its surplus cash not invested in options, swaps, futures, **preferred shares** or conventional bonds (part 3, third); no guarantee of capital or return by the manager (part 3, second); a benchmark only if compliant (part 3, first); it borrows only in Shariah-approved forms (tawarruq, murabaha, ijara ending in ownership, diminishing musharaka), never a conventional interest loan, at most 15% of net asset value for at most a year, with no pledge, and may lend its assets up to 30% of net asset value under the committee's standards (§3(k)); derivatives only to hedge, after the committee's approval, at most 15% of net asset value (§3(s)); share class: common only (by the preferred-share bar, for the fund's cash; for an investor, `N/A·NOT SOURCED`); short selling: — |
| B10 receivables + cash | — |
| B11 published list | — |
| Data basis | the companies' statements checked against the standard **every year** (fifth): *"يجب التحقق من توافق قوائم الشركات مع ضوابط اللجنة الشرعية للاستثمار كل عام"*; which statements, as of when: `SNBC-Q9` |
| Exceptions | none stated beyond the insurer condition |

**Open terms (`SNBC`, NEW),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `SNBC-Q1` | B1's "interest-bearing borrowing": which lines | count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; `islamic_financing` and `sukuk_issued` out; `operating_lease` and `lease_unspecified` computed in and out, decided only where both agree (as `ALBC-Q1`) |
| `SNBC-Q2` | "total market value": on what date, averaged or not | market capitalisation at the statement date and at the run's price date; the denominator is the greater of total assets and that value on each reading; decided only where both agree |
| `SNBC-Q3` | B2's "interest-bearing deposits": deposits only, or every interest-bearing asset | `deposits_interest_bearing` counted; `money_market_funds`, `government_securities`, `commercial_paper` and `debt_securities` computed in and out, decided only where both agree; a silent filing's deposits presumed interest-earning (T4) |
| `SNBC-Q4` | B3's "total income": revenue alone, or revenue plus other income | both readings (interest included in the second), decided only where both agree (as `FTSEIR-Q1`) |
| `SNBC-Q5` | B7's test and its open list ("and the like") | `primary_purpose` on §C5's two readings (largest segment; more than half of revenue), decided only where both agree, over the named activities plus those every held religious set with a list names (adult entertainment; conventional insurance subject to `SNBC-Q6`); revenue from them below the line counts in B3 |
| `SNBC-Q6` | the insurer condition: what shows that "a Shariah committee supervises its business" | an insurer passes this test only where its own annual report carries a Shariah committee's or board's report on its operations (as `FTSEIR-Q2`'s interim); otherwise it fails as conventional insurance |
| `SNBC-Q7` | the hold exception: how much is "a small amount", measured against market value alone | not applied: a holding over 33% is due for sale as any other breach; the verdict line prints that the committee may approve a hold for a slight overshoot (eighth), never assumed |
| `SNBC-Q8` | B5 for a holder of the shares: gains, and the revenue ratio's lines | dividends received × (the company's non-compliant revenue ÷ its total revenues, the text's own denominator), labelled `interim`; gains `OPEN` |
| `SNBC-Q9` | the data basis: which statements | the latest annual statements filed at the screen date, and the latest filed statements (quarterly where filed); decided only where both agree; for a US filer, the 10-K and the latest 10-Q |
| `SNBC-Q10` | B6's clock: from the change, or from the yearly study | from the first run that computes the breach; the sale due within 90 days, its days printed |

- **`snb-capital`: a Saudi fund manager's committee screen, on the greater of total assets and market value.**
  - The ratios apply to companies *"نشاطُها مباحٌ، وتتعامل أحيانا بمحرَّم"* ("whose activity is permissible and which
    sometimes deal in the prohibited", part 1, fourth), and the text says they do not make the prohibited permissible.
  - **Against `albilad-capital`** (≤ 33% of the greater of total assets and a 24-month market value), its market value
    has no window: take debt 34, total assets 100, market value today 110 and over 24 months 95. `snb-capital` gives
    34 ÷ 110 = 30.9%, a pass; `albilad-capital` gives 34 ÷ 100 = 34%, a fail. B2 (interest-bearing deposits only, against
    "prohibited investments") and B6 (90 days with a hold for a slight debt overshoot) differ too, and `albilad-capital`
    names no activity.
  - **Against `ftse-idealratings`:** the window, B2's lines (cash plus short-term interest-bearing securities there), B7's
    test (a cumulative revenue share there) and the insurer rule. **Against `sec-srilanka`** (B2 < 33% of total assets):
    take deposits 35, total assets 100, market cap 120; `snb-capital` gives 29%, a pass, and `sec-srilanka` 35%, a fail.
    `alrajhi-capital`, `kib-shares` and `almaqased` each divide by another denominator, and the 30% sets differ on the
    threshold.
  - **Its own:** the insurer rule (an insurer passes only under a Shariah committee of its own), the slight-overshoot
    hold, and B5's revenue ratio applied to dividends received.

**Source lines** (F, read in full 2026-11-15; the regulator's copies are the Capital Market Authority's fund list's
files):

[snbc-tc]: https://snbcapital.com/documents/529288/0/SNB+Capital+Saudi+Dividend+Equity+Fund+T%26Cs.pdf/e5344927-502c-d516-ab9e-760df3261864?t=1788436238422
[snbc-tc2]: https://snbcapital.com/documents/529288/0/MSEF-Ar.pdf/8b1b9e6d-8b13-255a-b425-ef0fee5c9557?t=1753354374470
[snbc-page]: https://snbcapital.com/w/snb-capital-al-ataa-saudi-equity-fund
[snbc-page2]: https://snbcapital.com/w/snb-capital-healthcare-education-sectors-fund
[snbc-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0523-1-01-011.pdf
[snbc-tc2-cma]: https://cma.gov.sa/Market/imf/Documents/0523-1-01-004.pdf
[snbc-tc3-cma]: https://cma.gov.sa/Market/imf/Documents/0553-1-01-032.pdf

| Key | Text | sha256 |
|---|---|---|
| `snbc-tc`, `snbc-tc-cma` | a Saudi equity fund's terms, notified 2026-08-20, 36 pp. (the manager's link, Last-Modified 2026-09-03, byte-identical to the regulator's copy) | `82f2d52c3bceeb864a9885af6f6568d3adc33ca863db79616ee8257fb0d01dc1` |
| `snbc-tc2`, `snbc-tc2-cma` | a sector equity fund's terms, notified 2025-06-24, 39 pp. (the manager's link, Last-Modified 2025-07-24, byte-identical) | `a4f2ceeaa856f599d19dbc533eb1134acb233e6e3e74f38d54c4ee3e44abbffd` |
| `snbc-tc3-cma` | a third fund's terms, notified 2026-07-16, 36 pp., §25(d) pp31-32 | `a23db45f1084ae0c2002df36e1549d3866e1fbd27d32cea3c2f965ceeed54a16` |
| `snbc-page` | the fund page that links `snbc-tc` | `7fffcc3f5f48220cfad15f1bd88838b306b1299714dc440ca8054f2310ab46a5` (the saved text) |
| `snbc-page2` | the fund page that links `snbc-tc2` | `340ea225c60232ec8f976435f8badd64d423006643abe043a5938ebb20993001` (the saved text) |

## `riyad-capital`

- **Scope: one fund manager's screen**, Riyad Capital's Shariah committee's standards, published in its Shariah funds'
  terms (the same text in two funds' terms read); not one fund's screen.
- **Publisher:** Riyad Capital (*شركة الرياض المالية*), its Shariah committee: §25(b), *"المعايير الشرعية للاستثمار التي
  قررتها اللجنة الشرعية في الرياض المالية"* ("the Shariah investment standards Riyad Capital's Shariah committee set"),
  and §25(d), the standards themselves (activity, instruments, periodic review, purification).
- **Edition:** `2026-10-07`: both funds' terms were last updated that day (the cover: *"آخر تحديث لها بتاريخ 07 أكتوبر
  2026م"*).
- **Current:** the manager's own fund page links the terms as `016.pdf`, a name with no edition, and it served bytes
  identical to the regulator's copy on 2026-11-15 ([RIYC-page][riyc-page], [RIYC-TC-CMA][riyc-tc-cma] F); the second
  fund's terms carry the same §25(d) ([RIYC-TC2-CMA][riyc-tc2-cma] F).
- **Package:** `riyad-capital@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix `RIYC`,
  9 open terms. Label at setup: *a fund manager's committee screen (Saudi)*. Launch row 41.

| Block | **`riyad-capital`**: Riyad Capital, §25(d) of its Shariah funds' terms, set by its Shariah committee (§25(b): *"المعايير الشرعية للاستثمار التي قررتها اللجنة الشرعية في الرياض المالية"*); identical in a Saudi equity Shariah fund's terms (pp38-39) and a Shariah opportunities fund's (pp37-38), both last updated 2026-10-07, the first served at the manager's own undated link byte-identical to the regulator's copy; `edition: 2026-10-07` [RIYC-TC][riyc-tc] F |
|---|---|
| B1 debt | interest-bearing indebtedness (*"قروض وتسهيلات مدفوعة بفائدة"*, loans and facilities paying interest) **> 33% of the company's average market value fails**, so ≤ 33% passes (instruments, 1): *"لا يجوز الاستثمار في أسهم الشركات التي تزيد فيها نسبة المديونية الربوية ... عن 33% من متوسط القيمة السوقية للشركة"*; the average's window and sampling not stated (`RIYC-Q1`); lines beyond loans and facilities `RIYC-Q2` |
| B2 interest-bearing assets | interest-bearing investment (*"الودائع والسندات بفائدة مدفوعة"*, deposits and bonds paying interest) **≤ 33%** of the same average market value (instruments, 2); other interest-bearing instruments `RIYC-Q3`; non-earning cash out |
| B3 income | prohibited income, from sources not compliant with the Shariah, **≤ 5% of the company's total income** (instruments, 3): *"نسبة الدخل المحرم (من مصادر غير متوافقة مع أحكام الشريعة) عن 5% من إجمالي دخل الشركة"*; interest counted (T4; `RIYC-Q5`); "total income" `RIYC-Q4`; no majority test |
| B4 illiquid floor | — |
| B5 purification | stated for the fund: the manager determines the prohibited-income ratio of the dividends distributed by investee companies and pays it into a charity account (purification): base **dividends received × the company's prohibited-income ratio**; the ratio's lines and gains `RIYC-Q9`. `label: purification`, `attribution: revenue_share` |
| B6 drift | the companies are studied **periodically**; a holding that stops complying **and is not among the fund's index companies** is **sold within 90 days of the review date** (periodic review): *"وعدم وجودها كإحدى شركات مؤشر الصندوق، فسيتم بيعها في مدة لا تتجاوز 90 يوماً من تاريخ المراجعة"*; the index exception `RIYC-Q7`; no buffer; a drift sale owes B5's share only, gains `N/A·NOT SOURCED` |
| B7 activities | investment only in companies with permissible purposes; excluded where the **main field of activity** (`primary_purpose`, `RIYC-Q6`) is: (1) financial activities not compliant with the standards, such as interest-dealing banks and **conventional insurers**; (2) producing and distributing **alcohol, tobacco, pork and its derivatives, or meat not slaughtered Islamically**; (3) producing and publishing **pornographic** films, books, magazines and satellite channels; (4) **restaurants and hotels serving the prohibited** (alcohol and the like) and places of prohibited entertainment; (5) any other activity the committee rules out (activity standards, 1-5); weapons and defence not named; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | stated for the fund: murabaha, sukuk, certificates and funds only if compliant (instruments, 4); real estate leased only for permissible purposes (5); compliant financing only (6); **derivatives, short selling and lending the fund's shares only in permissible forms and after the committee's approval** (7); share class and margin: —; the fund's own terms cap its financing at 15% of net asset value, from banks, temporary and Shariah-compliant, and say the fund will not lend its assets (§3(م)) |
| B10 receivables + cash | — |
| B11 published list | — (the fund's benchmark, an S&P Shariah index, enters only through B6's exception, `RIYC-Q7`) |
| Data basis | "periodically", no interval or statements stated (`RIYC-Q8`) |
| Exceptions | the index exception in B6 only |

**Open terms (`RIYC`, NEW),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `RIYC-Q1` | "the company's average market value": window, sampling, end date | the 12-month and the 36-month averages of month-end market capitalisation, ending at the run's price date, decided only where both agree |
| `RIYC-Q2` | B1's lines beyond "loans and facilities paying interest" | count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; `islamic_financing` and `sukuk_issued` out; leases otherwise computed in and out, decided only where both agree |
| `RIYC-Q3` | B2's lines beyond "deposits and bonds paying interest" | `deposits_interest_bearing`, `government_securities` and `debt_securities` counted; `money_market_funds` and `commercial_paper` computed in and out, decided only where both agree; a silent filing's deposits presumed interest-earning (T4) |
| `RIYC-Q4` | B3's "total income": revenue alone, or with other income | both readings, decided only where both agree |
| `RIYC-Q5` | B3's classes: whether interest income counts as "prohibited income" | counted (T4), with revenue from B7's activities below the main-activity line |
| `RIYC-Q6` | B7's "main field of activity"; item 4's "places of prohibited entertainment"; and item 5, any other activity the committee rules out (an open list) | `primary_purpose` on §C5's two readings, decided only where both agree; item 4's places and item 5's open list per §C5, over the activities every held religious set with a list names (`act_gambling` and `act_adult_entertainment` among them), as `SNBC-Q5`, with `act_music` and `act_cinema_film` computed in and out, decided only where both agree (as `SGR-Q9`); revenue from them below the main-activity line counts in B3 |
| `RIYC-Q7` | B6's exception: a holding "among the fund's index companies" is not sold; an investor has no fund index | not applied: the sale is due within 90 days for every holding; the verdict line prints that Riyad Capital's funds keep a failing holding that sits in the fund's benchmark index |
| `RIYC-Q8` | the data basis and the review interval ("periodically") | the latest statements filed at the screen date (quarterly where filed, else annual), the same statements for every numerator, with E-ids (as `FRIR-Q3`) |
| `RIYC-Q9` | B5 for a holder: the ratio's lines (income or revenue), and gains | dividends received × the company's B3 ratio on the reading that fails first, labelled `interim`; gains `OPEN` |

- **`riyad-capital`: a Saudi fund manager's committee screen, on an average market value.**
  - **Against `kib-shares`** (< 33% of today's market value): it divides by an *average* market value and passes at 33%.
    Take debt 32, market cap today 90, average 100: `riyad-capital` gives 32%, a pass; `kib-shares` 35.6%, a fail. B7
    differs too: this set names meat not slaughtered Islamically, pornographic publishing, and hotels and restaurants
    serving the prohibited.
  - **Against `alrajhi-capital`**, which has no B2: a company with interest-bearing deposits of 40% of its average market
    value and little debt passes `alrajhi-capital` and fails here.
  - **Against `msci-islamic-m`** (33.33% of the 36-month average to stay, 30% to enter, receivables ≤ 49%): a company
    with receivables of 60% of market cap passes here and fails there. `s-and-p-shariah`, `djim` and `msx-shariah` differ
    on the threshold (< 30%).
  - **Its own:** a failing holding that sits in the fund's own benchmark index (an S&P Shariah index) is not sold. No other
    set ties a sale to an index's membership; the package prints it and does not apply it (`RIYC-Q7`).

**Source lines** (F, read in full 2026-11-15):

[riyc-tc]: https://www.riyadcapital.com/documents/671358/4383999/016.pdf/ae37a406-710a-14fe-5869-11b7ecd0c1bf?t=1792476934376
[riyc-page]: https://www.riyadcapital.com/ar/asset-management/public-funds/equity-funds/riyad-saudi-equity-sharia-fund
[riyc-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0574-1-01-013.pdf
[riyc-tc2-cma]: https://cma.gov.sa/Market/imf/Documents/0574-1-23-076.pdf

| Key | Text | sha256 |
|---|---|---|
| `riyc-tc`, `riyc-tc-cma` | a Saudi equity Shariah fund's terms, updated 2026-10-07, 42 pp., §25(d) pp38-39 (the manager's link, Last-Modified 2026-10-20, byte-identical to the regulator's copy) | `d1420272cb77c81f6ec481d27724137c2f290f3c38f8880b6f8c4ac1efc58884` |
| `riyc-tc2-cma` | a Shariah opportunities fund's terms, updated 2026-10-07, 43 pp., §25(d) pp37-38 | `172fb2a3005ef2124f3bbf477eb227f901062703db39170e17acf89688c78ac0` |
| `riyc-page` | the fund page that links `riyc-tc` | `f2cb0dfb64578b93137b221fb677d5162968202563cdb3a84909496ced2e3b3c` (the saved text) |

## `alinma-investment`

- **Scope: one fund manager's screen, thin**, Alinma Investment's Shariah supervisory committee's controls, published in
  its funds' terms as "the most prominent" of the committee's rulings (`ALNM-Q9`), with B7 a rule and no list (as
  `albilad-capital`'s).
- **Publisher:** Alinma Investment (*شركة الإنماء المالية*), its Shariah supervisory committee (*لجنة الرقابة الشرعية*),
  §25(d) *"المعايير الشرعية"* ("the Shariah standards") of its funds' terms.
- **Edition:** `2026-03-29`: a Saudi equity fund's terms, updated that day; a second equity fund's (2026-03-02) carry the
  same text, and three more funds' terms (2026-03-02 to 2026-03-30) the same controls.
- **Current:** the manager's own fund page links the terms by fund id, with no edition named, and it served bytes
  identical to the regulator's copy on 2026-11-15 ([ALNM-page][alnm-page], [ALNM-TC-CMA][alnm-tc-cma] F); the other four
  funds' terms carry the same controls ([ALNM-TC2-CMA][alnm-tc2-cma], [ALNM-TC3-CMA][alnm-tc3-cma],
  [ALNM-TC4-CMA][alnm-tc4-cma], [ALNM-TC5-CMA][alnm-tc5-cma] F).
- **Package:** `alinma-investment@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term prefix
  `ALNM`, 9 open terms. Label at setup: *a fund manager's committee screen (Saudi); published as the most prominent of its
  rulings*. Launch row 42.

| Block | **`alinma-investment`**: Alinma Investment, §25(d) *"al-Ma'ayir al-Shar'iyya"* of its Saudi equity funds' terms (updated 2026-03-29, p27; a second fund's, 2026-03-02, pp26-27, the same text; three more funds' terms of 2026-03-02 to 2026-03-30 carry it too), set by its Shariah supervisory committee and opened as *"وأبرزها ما يأتي"* ("the most prominent of them", `ALNM-Q9`); served at the manager's own undated link byte-identical to the regulator's copy; `edition: 2026-03-29` [ALNM-TC][alnm-tc] F |
|---|---|
| B1 debt | the total amount borrowed at riba, long- or short-term, **≤ 33.3% of the greater of total assets and the average market value of the last 12 months** (third control): *"ألا يتجاوز إجمالي المبلغ المقترض بالربا ... نسبة (33.3%) من إجمالي موجودات الشركة أو من متوسط قيمتها السوقية لآخر اثني عشر شهراً أيهما أكبر"*; read on the liabilities side of the balance sheet; lines `ALNM-Q3`; the average's sampling and end date `ALNM-Q1` |
| B2 interest-bearing assets | the total of the prohibited activity or element, **whether an investment, the ownership of a prohibited thing, or an interest-bearing deposit, ≤ 33.3%** of the same denominator (first control): *"استثماراً كان أو تملكاً لمحرم أو إيداعاً بالفائدة الربوية"*; read on the assets side "under the name investments, assets or cash"; lines `ALNM-Q2` |
| B3 income | revenue from prohibited dealing, **whether from interest-bearing investment, a prohibited activity, owning a prohibited thing or otherwise, ≤ 5% of the company's total revenue** (second control), from the income statement; interest counted; undisclosed revenue *"يجتهد في معرفتها، ويراعى في ذلك جانب الاحتياط"* (estimated, with caution); "total revenue" `ALNM-Q4`; no majority test |
| B4 illiquid floor | — |
| B5 purification | stated for the fund: the manager disposes of prohibited revenue *"حسب ما تقرره لجنة الرقابة الشرعية"* ("as the committee decides", amount and recipient); base and formula `ALNM-Q7`. `label: purification`, `attribution: revenue_share` |
| B6 drift | the listed companies are studied **periodically** (the fund's universe re-assessed quarterly, §3(a)); a holding that leaves the controls: **new buys stop at once and it is sold as soon as possible** in the fund's interest (periodic review): *"فسيتوقف مدير الصندوق فوراً عن شراء أي أسهم جديدة فيها، ويبيع ما يملكه من أسهمها في أقرب وقت"*; no deadline (`ALNM-Q6`); NEW `edition_change: new_buys_only` (a changed control binds *"فيما يجد من استثمارات الصندوق"*, new investments only, as `albilad-capital`'s Annex (1) 5) |
| B7 activities | the manager may not invest in companies with **prohibited purposes and activities**; no activity named and no test stated (`ALNM-Q5`); weapons and defence not named; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | stated for the fund: murabaha under the committee's procedures; other funds only with the committee's approval; derivatives only if compliant with the Shariah controls (§3(ف)), the derivatives cap subject to the fund's Shariah standards (§3(د)); financing only as the Shariah standards allow (§3(م); the second fund caps it at 15% of net asset value, and its terms let it lend its assets up to 30% of net asset value); short selling and share class: —; the edition's own terms state no lending rule |
| B10 receivables + cash | — |
| B11 published list | — (the fund's benchmark, provided by IdealRatings, is rebuilt quarterly from the Shariah-compliant listed shares; no list is published) |
| Data basis | the balance sheet and income statement; the manager re-assesses the fund's universe for Shariah compliance **quarterly** (§3(a)); which statements, as of when: `ALNM-Q8` |
| Exceptions | none stated |

**Open terms (`ALNM`, NEW),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `ALNM-Q1` | "the average market value of the last 12 months": sampling and end date | daily and month-end values, ending at the run's price date; the denominator is the greater of that average and total assets on each reading; decided only where both agree (as `ALBC-Q2`) |
| `ALNM-Q2` | B2's element: which lines are "investments, assets or cash" | count `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`; `equity_investment_noncompliant` (as `almaqased`) computed in and out, decided only where both agree; non-earning cash and Islamic deposits out; a silent filing's deposits presumed interest-earning (T4) |
| `ALNM-Q3` | B1's lines | as `ALBC-Q1` |
| `ALNM-Q4` | B3's "total revenue": revenue alone, or with other income | both readings, decided only where both agree |
| `ALNM-Q5` | B7's "prohibited purposes and activities": no list, no test | as `ALBC-Q6` (core business on §C5's two readings over the held religious sets' common list; other activities reported unscreened on that axis) |
| `ALNM-Q6` | B6's "as soon as possible": no deadline | due at once; the verdict line prints the days since the breach was first computed (as `CHAM-Q8`) |
| `ALNM-Q7` | B5 for a holder: base, formula, gains | dividends × the company's own B3 share, labelled `interim`; gains `OPEN` (as `ALBC-Q9`) |
| `ALNM-Q8` | the data basis: which statements, as of when (the review is quarterly, §3(a)) | the latest statements filed at the screen date (quarterly where filed, else annual), as `FRIR-Q3` |
| `ALNM-Q9` | whether §25(d) is the committee's whole standard ("the most prominent of them") | the controls applied as stated; every verdict line prints that they are published as the most prominent of the committee's rulings (as `ALBC-Q11`) |

- **`alinma-investment`: a Saudi fund manager's committee screen at 33.3%, on a 12-month average.**
  - **Against `albilad-capital`** (33%, a 24-month average) **and `ftse-idealratings`** (33%, a 24-month daily average):
    take debt 33.2, total assets 100 and both averages below 100. `alinma-investment` gives 33.2%, a pass; the other two
    give 33.2%, a fail. Its B6 differs from `albilad-capital`'s: buying stops at once and the holding is sold as soon as
    possible, with no 90-day or one-year window.
  - **Against `snb-capital`:** a spot market value there, deposits-only B2, and a 90-day sale.
  - **B2's numerator** counts owning a prohibited thing and investments as well as deposits, which no 33% Saudi set does
    except `almaqased`, whose denominator is total assets.

**Source lines** (F, read in full 2026-11-15):

[alnm-tc]: https://alinmacapital.com/-/media/Project/Alinma/PDF/Endowment-Investment-Funds/fundamental-changes/non---fundamental-changes-to-Alinma/0511-1-01-002.pdf
[alnm-page]: https://alinmacapital.com/Mutual-Funds-Pages/ALINMA-SAUDI-EQUITY-FUND?fundcode=111111-000
[alnm-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0511-1-01-002.pdf
[alnm-tc2-cma]: https://cma.gov.sa/Market/imf/Documents/0511-1-23-100.pdf
[alnm-tc3-cma]: https://cma.gov.sa/Market/imf/Documents/0511-1-23-004.pdf
[alnm-tc4-cma]: https://cma.gov.sa/Market/imf/Documents/0511-1-01-017.pdf
[alnm-tc5-cma]: https://cma.gov.sa/Market/imf/Documents/0511-1-23-101.pdf

| Key | Text | sha256 |
|---|---|---|
| `alnm-tc`, `alnm-tc-cma` | a Saudi equity fund's terms, updated 2026-03-29, 30 pp., §25(d) p27 (the manager's link, served as an attachment, Last-Modified 2026-03-30, byte-identical to the regulator's copy) | `4aaceb71d772fb75fb8c1c256ec9c23ed4a49b94aa0b05b4aeefedefb5099014` |
| `alnm-tc2-cma` | a second equity fund's terms, updated 2026-03-02, 29 pp., §25(d) pp26-27 | `338d274e7e4bd7e40d51209864d9000cc8d37ca3f255082991f669f2181c3c36` |
| `alnm-tc3-cma` | a multi-asset fund's terms, updated 2026-03-30 | `df54444e50b40f188fede9f1c77f9a0e6bb588d4bdca2ca2a6ee0aea8bbe3c87` |
| `alnm-tc4-cma` | an IPO fund's terms, updated 2026-03-29 | `bac0b0b3e686ebd9dd08c880966866bedbed31debff70a56c1167cd07ddac533` |
| `alnm-tc5-cma` | a parallel-market equity fund's terms, updated 2026-03-02 | `33ac0b8755eac497e0a47d8582ecb4075a8a0bfe9a1cc1f3c6771051a1c45bb2` |
| `alnm-page` | the fund page that links `alnm-tc` | `6033a90cecdc0ead5a36b611e279870898e23b043603a7c8eab0101cb1a73056` (the saved text) |

## `derayah-saudi-equity`

- **Scope: one fund's screen**, the Shariah controls of one public Saudi equity fund Derayah Financial manages, set by the
  fund's Shariah supervisory committee, which its Shariah adviser appointed. Not a manager-wide standard: another Derayah
  fund carries a different screen (`derayah-opportunistic`).
- **Publisher:** Derayah Financial (*شركة دراية المالية*), Annex (1) *"الضوابط الشرعية"* ("the Shariah controls") of the
  fund's terms, pp50-51; the fund's Shariah adviser is the Shariyah Review Bureau (*"شركة دار المراجعة الشرعية"*), which
  appoints its supervisory committee of three scholars (§25).
- **Edition:** `2026-09-27`: the terms are dated 2023-10-02 and were updated 2026-09-27.
- **Current:** the manager's fund page links only this terms file, and it served bytes identical to the regulator's copy
  at its fund-id link, which names no edition, on 2026-11-15 ([DRYS-page][drys-page], [DRYS-TC-CMA][drys-tc-cma] F). The
  manager's file name carries "1026", which names an edition, so the currency rests on the page's one terms link and the
  regulator's fund-id link, as `egx33-shariah`'s English link does. The manager's announcements (a pointer only) list the last terms update effective 2026-10-11 and the adviser's appointment on 2026-02-26.
- **Package:** `derayah-saudi-equity@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`, term
  prefix `DRYS`, 10 open terms. Label at setup: *one fund's screen (Saudi), set by the committee its Shariah adviser
  appointed*. Launch row 43.

| Block | **`derayah-saudi-equity`**: Derayah Financial, Annex (1) *"al-Dawabit al-Shar'iyya"* (pp50-51) of a public Saudi equity fund's terms (dated 2023-10-02, updated 2026-09-27), set by the fund's Shariah supervisory committee, appointed by its Shariah adviser, the Shariyah Review Bureau (§25); the manager's fund page links only this file, byte-identical to the regulator's copy at its fund-id link; `edition: 2026-09-27` [DRYS-TC][drys-tc] F |
|---|---|
| B1 debt | conventional loans and financing **of every kind < 30% of the greater of the market value of the company's shares and its total assets**: *"نسبة القروض والتمويلات التقليدية بكافة أنواعها إلى القيمة السوقية لأسهم الشركة أو إلى قيمة إجمالي أصول الشركة (أيهما أعلى) أقل من 30%"*; the market value's date `DRYS-Q1`; lines `DRYS-Q3`; **for an IPO subscription, net assets replace market value** (*"يستخدم مدير الصندوق صافي أصول الشركة بدلاً من قيمتها السوقية"*) |
| B2 interest-bearing assets | conventional investments **or any asset not compliant with the Shariah < 30% of the greater of the *average* market value of the shares and total assets**: *"نسبة الاستثمارات التقليدية أو أي أصول غير متوافقة مع الشريعة إلى متوسط القيمة السوقية"*; the average's window `DRYS-Q2`; lines `DRYS-Q4`; for an IPO subscription, net assets replace market value, as in B1 (the rule covers *"النسب المالية"*, the financial ratios) |
| B3 income | non-compliant sales, or any non-compliant revenue **including conventional interest income, < 5% of total revenues**: *"بما في ذلك إيرادات الفوائد التقليدية أقل من 5% من إجمالي الإيرادات"*; "total revenues" `DRYS-Q5`; no majority test |
| B4 illiquid floor | — |
| B5 purification | the non-compliant income per share of each investee × the shares held, summed and paid to charity (Annex (1), purification steps 1-5): `attribution: revenue_share`, base the company's non-compliant income per share (not dividends), tied by the text to no dividend; days held and gains not stated (`DRYS-Q7`). `label: purification` |
| B6 drift | no buffer, deadline or grace stated; a holding whose Shariah status changes may have to be disposed of (risk factors, p19: *"قد يُجبَر الصندوق على التصرف في ذلك الاستثمار"*), with no deadline (`DRYS-Q9`); the fund's dealings are audited by the Shariah audit team at least once a year (general controls) |
| B7 activities | test: the company's **basic purposes and activities** (`primary_purpose`, `DRYS-Q6`), whether making, marketing, promoting, transporting, selling or brokering; excluded, *"على سبيل المثال لا الحصر"* (not exhaustively; `DRYS-Q10`): (1) financial services lending or distributing interest-based products: conventional banks, **conventional insurers**, interest-based lending, *"باستثناء النوافذ الإسلامية"* (Islamic windows excepted, `DRYS-Q8`); (2) alcohol and **tobacco**; (3) betting and gambling, casinos and gambling-machine makers and suppliers; (4) pork and **non-halal food and drink**; (5) **biotechnology manipulating, altering or cloning human genes, medical research excepted**; (6) entertainment not compliant: **cinemas, music** (composing, producing, distributing, selling), pornography, non-compliant television or radio; (7) any other the board rules out; doubt is referred to the board; weapons and defence not named; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | no buying shares through futures, options, swaps or **preferred shares**; no conventional bonds; **margin only where the structure is compliant and the committee approves**; compliant short-term deposits and current accounts in Islamic banks allowed; murabaha, murabaha and sukuk funds, sukuk, each compliant and Shariah-supervised (general controls); the fund's financing at most 15% of net asset value (up to 30% to meet redemptions), compliant with the committee's standards, and the manager may lend the fund's assets up to 30% of net asset value (§3(م)); short selling: — |
| B10 receivables + cash | — |
| B11 published list | an alternative path: a company passes if it meets every criterion **or is on the list approved by the fund's Shariah committee** (Annex (1), first bullet); the list is not in the terms, and the fund page links none (read 2026-11-15; `DRYS-Q8`, held with the Islamic-window term) |
| Data basis | not stated (`DRYS-Q7`'s table row: the latest filed statements) |
| Exceptions | Islamic windows (B7 (1)); medical research (B7 (5)); the committee's list (B11) |

**Open terms (`DRYS`, NEW),** each with its interim (§C5):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `DRYS-Q1` | B1's "market value of the company's shares": date, averaging | market capitalisation at the statement date and at the run's price date; the denominator the greater of it and total assets; decided only where both agree |
| `DRYS-Q2` | B2's "average market value": window and sampling | the 12-month and 36-month averages of month-end market capitalisation, ending at the run's price date, decided only where both agree |
| `DRYS-Q3` | B1's "conventional loans and financing of every kind" | count `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `operating_lease` (every kind, conventional); `islamic_financing` and `sukuk_issued` out; `lease_unspecified` counted (caution, T4) |
| `DRYS-Q4` | B2's "conventional investments or any asset not compliant" | count the interest-bearing lines (`deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`); `equity_investment_noncompliant` computed in and out, decided only where both agree; non-earning cash out |
| `DRYS-Q5` | B3's "total revenues": revenue alone, or with other income | both readings, decided only where both agree |
| `DRYS-Q6` | B7's "basic purposes and activities" | `primary_purpose` on §C5's two readings, decided only where both agree; revenue from the listed activities below the line counts in B3 |
| `DRYS-Q7` | the data basis, and B5's days held and gains | the latest statements filed at the screen date (as `FRIR-Q3`); B5 owed per share held at the period end, gains `OPEN`, labelled `interim` |
| `DRYS-Q8` | the Islamic-window exception, and the committee's unpublished approved list | an Islamic window does not exempt a conventional bank (its revenue is excluded only from B3's numerator where the filing separates it); the list path is not used: a company passes only on the stated criteria, and the verdict line prints that the committee's list may admit others |
| `DRYS-Q9` | B6: a holding whose Shariah status changes may have to be disposed of (risk factors, p19), with no deadline | due at once; the verdict line prints the days since the breach was first computed (as `ALNM-Q6`) |
| `DRYS-Q10` | B7's list is by way of example (*"على سبيل المثال لا الحصر"*), with item 7, any other activity the board rules out | a revenue line the vocabulary marks non-compliant under no listed entry is treated per §C5, as `ftse-yasaar`'s non-exhaustive list is (as `SNBC-Q5`) |

- **`derayah-saudi-equity`: one Saudi fund's screen, under 30% of the greater of a market value and total assets.**
  - **Against `snb-capital`:** the same "greater of" form, at < 30% rather than ≤ 33%. Debt of 31 over a greater-of
    denominator of 100 passes `snb-capital` and fails here.
  - **Against `fcna`, `aaoifi-ss21` and the 30% market-value sets:** they never take total assets when it is the larger.
    A company whose total assets are twice its market value can fail them and pass here.
  - **B7, its own:** the biotechnology entry (human genetic manipulation, medical research excepted) and the music entry.
  - **B2 alone takes an average market value;** B1 takes the market value at a date (`DRYS-Q1`, `DRYS-Q2`).

**Source lines** (F, read in full 2026-11-15):

[drys-tc]: https://web.derayah.com/wp-content/uploads/2023/10/Derayah-Saudi-Equities-Fund-TnC-1026-.pdf
[drys-page]: https://web.derayah.com/ar/products/derayah-saudi-equity-fund/
[drys-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0564-1-23-037.pdf

| Key | Text | sha256 |
|---|---|---|
| `drys-tc`, `drys-tc-cma` | the fund's terms, updated 2026-09-27, 51 pp., Annex (1) pp50-51 (the manager's link, Last-Modified 2026-10-11, byte-identical to the regulator's copy) | `d09e8a62d0b37cd31dc8bca25cecba17b698f357c336588793d5551ea1c157ac` |
| `drys-page` | the fund page that links `drys-tc` | `f344342980286359b0104243583202d25b3eda56d9b264b211b72eeeb678f8b3` (the saved text) |

## `derayah-opportunistic`

- **Scope: one fund's screen (Saudi).** The Shariah standards in one public Saudi equity fund's terms, which the fund's
  Shariah supervisory committee follows. Its three ratio clauses (the same values; B1's and B2's word for word), audited-report
  basis and five purification steps (word for word) also stand in a second Derayah fund's terms, whose activity test is main activity only; the whole
  combination (the ratios with the cumulative 5% activity test) is this fund's alone. Labelled so at setup.
- **Publisher:** Derayah Financial (the fund manager), Annex (1) of the fund's terms; the committee is appointed by the
  fund's Shariah adviser, the Shariyah Review Bureau (§25 of the terms; both Derayah funds' §25 name the same committee).
- **Package:** `derayah-opportunistic@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`,
  `edition: 2026-09-27`, term prefix `DRYO` (seven open terms).
- **Current:** the regulator's list of the manager's funds [DRYO-CMA-LIST][dryo-cma-list] F carries this fund's terms at a
  fund-id link that names no edition [DRYO-TC-CMA][dryo-tc-cma] F, which served them on 2026-11-15, byte-identical to the
  manager's own copy [DRYO-TC][dryo-tc] F. The manager's file name carries "1026" (read as a month and year), so currency
  rests on the regulator's link. The manager's fund page [DRYO-PAGE][dryo-page] was read the same day as carrying this file
  as its one terms link (Last-Modified 2026-10-11), but no copy of it is saved, so currency does not rest on it.
- **Label at setup:** one fund's screen (Saudi); B3's denominator unstated.

| Block | **`derayah-opportunistic`**: Derayah Financial, Annex (1) *"al-Ma'ayir al-Shar'iyya"* (pp48-49) of a public Saudi equity fund's terms (dated 2024-08-12, updated 2026-09-27), the controls and ratios the fund's Shariah supervisory committee follows (appointed by its Shariah adviser, the Shariyah Review Bureau, §25); the manager's fund page links only this file, byte-identical to the regulator's copy at its fund-id link; `edition: 2026-09-27` [DRYO-TC][dryo-tc], [DRYO-TC-CMA][dryo-tc-cma] F |
|---|---|
| B1 debt | total conventional debt ÷ total assets **≥ 30% fails** (so < 30% passes): *"إجمالي الديون التقليدية مقسومة على إجمالي أصول الشركة تساوي أو تزيد عن 30%"*; the latest audited report, period end, no averaging; lines `DRYO-Q3` |
| B2 interest-bearing assets | **all cash plus securities bearing prohibited interest** ÷ total assets **≥ 30% fails**: *"مجموع النقد بالإضافة إلى الأوراق المالية التي تحمل فوائد محرمة مقسوماً على إجمالي الأصول"*; `cash_non_earning` counted (the text's "cash", unqualified), with `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` |
| B3 income | income from investments not compliant with the Shariah **≥ 5% fails**: *"الدخل المتحصل من استثمارات غير متوافقة مع الأحكام والضوابط الشرعية يساوي أو يزيد عن 5%"*; **denominator not stated** (`DRYO-Q1`); classes beyond investment income (`DRYO-Q2`); no majority test |
| B4 illiquid floor | — |
| B5 purification | per company: non-compliant income ÷ total shares × the shares held, summed and paid to charity (Annex (1) 4): `attribution: revenue_share`, base non-compliant income per share, tied by the text to no dividend; days held and gains not stated (`DRYO-Q5`). `label: purification` |
| B6 drift | no buffer, deadline or grace; a holding whose compliance changes may have to be disposed of (risk factors, p15), with no deadline (`DRYO-Q7`); every fund trade approved by the Shariah supervisory board before execution, and a yearly Shariah audit (Annex (1) 5) |
| B7 activities | a company fails where its **core business** is one of the activities, **or where it earns more than 5% of its annual revenue (cumulatively)** from one or more of them: *"التي صلب عملها أحد المجالات الآتية أو التي تحقق أكثر من 5٪ من إيراداتها السنوية (تراكمياً)"*. The entries (Annex (1) 1), the same seven as `derayah-saudi-equity`'s B7: (1) financial services that lend or distribute interest-based products: conventional banks, **conventional insurers**, interest-based lending, Islamic windows excepted (`DRYO-Q6`); (2) making or distributing alcohol and **tobacco**; (3) betting and gambling: casinos, gambling-machine makers and suppliers; (4) producing, packaging, processing or any other activity related to pork and **non-halal food and drink**; (5) biotechnology manipulating, altering or cloning human genes, **medical research excepted**; (6) entertainment not compliant with the Shariah: operating **cinemas**; composing, producing, distributing or selling **music**; non-compliant radio and television; pornography; (7) any other activity the Shariah board rules out; in doubt the board is consulted, case by case. Tests `primary_purpose` (`DRYO-Q4`) and `revenue_share` > 5% of total revenue, cumulative; no chain clause (`derayah-saudi-equity`'s "making, marketing, promoting, transporting, selling or brokering" is not in this text); weapons and defence not named; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — |
| B9 conduct | no trading shares through futures, options, swaps, **preferred shares** or derivatives; no conventional bonds; margin only where the structure is compliant and the Shariah supervisory board approves; murabaha, sukuk and their funds, each compliant and Shariah-supervised |
| B10 receivables + cash | — (B2 counts all cash) |
| B11 published list | — |
| Data basis | **the latest audited financial report** (*"آخر تقرير مالي مدقق"*), after the activity screen; for a US filer, the latest 10-K |
| Exceptions | Islamic windows (`DRYO-Q6`); medical research (B7 (5)) |

**Open terms (`DRYO`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `DRYO-Q1` | B3's denominator: none stated | total revenue and total income (revenue plus other income), decided only where both agree; the verdict line prints that the text states no denominator |
| `DRYO-Q2` | B3's numerator: "income from non-compliant investments" only, or every non-compliant income | two readings, decided only where both agree: (a) interest income and income from non-compliant investments; (b) that plus revenue from B7's activities below B7's 5% line |
| `DRYO-Q3` | B1's "total conventional debt" | as `DRYS-Q3` |
| `DRYO-Q4` | B7's "core business" | `primary_purpose` on §C5's two readings, decided only where both agree; the 5% revenue test applies independently |
| `DRYO-Q5` | B5 for a holder: days held, and gains | the per-share amount owed on the shares held at the period end, gains `OPEN`, labelled `interim` (as `DRYS-Q7`'s B5 half) |
| `DRYO-Q6` | the Islamic-window exception (*"باستثناء النوافذ الإسلامية"*): how a window exempts a conventional lender | an Islamic window does not exempt a conventional bank; its revenue is excluded only from B7's 5% test where the filing separates it (as `DRYS-Q8`'s first half) |
| `DRYO-Q7` | B6: a holding whose compliance changes may have to be disposed of (risk factors, p15), with no deadline | due at once; the verdict line prints the days since the breach was first computed (as `ALNM-Q6`) |

- **`derayah-opportunistic` is its own set, and one fund's.** Its three ratio clauses (the same values; B1's and B2's word for word), its audited-report basis
  and its five purification steps (word for word) stand in a second Derayah fund's terms (updated 2026-08-04, Annex (1) pp54-55)
  [DRYF-TC-CMA][dryf-tc-cma] F, whose activity test is main activity only, with no 5% revenue test; the manager's Saudi
  Equities Fund carries a different screen, `derayah-saudi-equity`. So the combination is one fund's, while its ratio
  block stands in two funds' terms.
  - Where it differs on something a verdict turns on: its comparator is "equal to or above fails", so a ratio of exactly
    30% of total assets passes `dfm-shares` (≤ 30%, averaged over the period) and fails here. Invented `EX-DRYO1`, debt
    31% of total assets, passes `ftse-yasaar` and `bbi-sase` (debt and cash with interest-bearing items each
    < 33.333% of total assets) and fails here. Invented `EX-DRYO2`, debt 40 against total assets 100 and market cap 200,
    passes `derayah-saudi-equity` (20% of the greater) and fails here (40%).
  - B2 counts all cash, and B3's numerator is investment income with no denominator stated (`DRYO-Q1`, `DRYO-Q2`).
  - `quick` divides by total assets, so it can compute B1 and B2 today; B3 needs both `DRYO-Q1` readings.

Source lines (each F, read in full 2026-11-15; for a PDF the sha256 is of its bytes):

[dryo-tc]: https://web.derayah.com/wp-content/uploads/2024/08/Derayah-Opportunistic-Saudi-Equity-Fund-TnC-1026-.pdf
[dryo-page]: https://web.derayah.com/ar/products/derayah-opportunistic-saudi-equity-fund/
[dryo-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0564-1-23-044.pdf
[dryf-tc-cma]: https://cma.gov.sa/Market/imf/Documents/0564-1-01-014.pdf
[dryo-cma-list]: https://cma.gov.sa/Market/imf/Pages/default.aspx?view=6A8AFB6F-8BD6-4E92-B4DE-7A2438BFE282&FilterField1=Managers&FilterValue1=%D8%B4%D8%B1%D9%83%D8%A9%20%D8%AF%D8%B1%D8%A7%D9%8A%D8%A9%20%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9%E2%80%8B%E2%80%8B

- `[dryo-tc]`: the manager's copy, 49 pp., sha256 `52279d9ec87d8c508bc94b5eaba54ed3641b27a05568a70ddc2cc065d74cf59a`.
- `[dryo-tc-cma]`: the regulator's copy, byte-identical, the same sha256.
- `[dryf-tc-cma]`: the second Derayah fund's terms (updated 2026-08-04, 55 pp.), sha256
  `91eb2b43d474263ab3a4cacf0565dac1bceb3b171c1c649b51cab6b5514b4a44`.
- `[dryo-page]`: the fund page, read 2026-11-15 and not saved; its one terms link was `[dryo-tc]`.
- `[dryo-cma-list]`: the regulator's list of the manager's funds, which carries the fund-id link 0564-1-23-044, sha256
  `39e3ad163c283294223616058931ed2c8df71ba9cb40a3f01311551f529e13bb`.

## `pex-alquds-islamic`

- **Scope: a regulator's screen for one exchange's index (Palestine).** The Palestine Capital Market Authority's
  controls for the Al-Quds Islamic Index, which the Palestine Exchange calculates and reviews. **Publisher's scope:** the
  controls are for companies listed on the Palestine Exchange (the decision's title and Art. 3); a verdict on any other
  company is the tool's reading of the controls, and `ALQI-Q9` sets B5's base for a company that discloses no figure.
  Labelled so at setup.
- **Publisher:** the Palestine Capital Market Authority's board, decision No. (1), adopted after the Higher Shariah
  Supervisory Authority in Palestine approved the criteria (meeting 4/2021, 2021-11-07), citing AAOIFI *Shariah Standard
  No. (21)*; the Palestine Exchange applies it.
- **Package:** `pex-alquds-islamic@0.1.0`, `framework: religious`, `authority: regulator`, `status: active`,
  `edition: 2022-03@sha256:8922cf43` (an undated decision: the month the Authority posted its copy, with that PDF's
  hash), term prefix `ALQI` (nine open terms).
- **Current, under row 5d (i)(a)** (the decision is not issued in editions): the Authority's own list of securities
  instructions, read 2026-11-15 [PCMA-INSTR][pcma-instr] F, carries it (23 entries); none of the later entries amends it.
  The exchange's index page links the decision as its
  2026 sample's method [ALQI-PAGE][alqi-page] F.
- **Label at setup:** a regulator's controls for one exchange's Islamic index (Palestine).

| Block | **`pex-alquds-islamic`**: Palestine Capital Market Authority, board decision No. (1), *on the controls of the Islamic index for companies listed on the Palestine Exchange* (the Al-Quds Islamic Index), undated, adopted after the Higher Shariah Supervisory Authority in Palestine approved it at meeting 4/2021 (2021-11-07), citing AAOIFI *Shariah Standard No. (21)*; posted by the Authority in March 2022 and linked by the exchange as its 2026 sample's method; `edition: 2022-03@sha256:8922cf43` [ALQI-PCMA][alqi-pcma], [ALQI-PEX][alqi-pex], [ALQI-PAGE][alqi-page], [PCMA-INSTR][pcma-instr] F |
|---|---|
| B1 debt | total amounts borrowed at interest ÷ **total assets** **≤ 30%** ("not exceed", Art. 5(1)): *"عدم تجاوز اجمالي المبالغ المقترضة بالفائدة نسبة 30% من مجموع الموجودات"* ("that the total amounts borrowed at interest not exceed 30% of total assets"). Lines `ALQI-Q1`; `islamic_financing` and `sukuk_issued` out; no averaging; statements and date `ALQI-Q3`; subsidiaries `ALQI-Q8` |
| B2 interest-bearing assets | total amounts **invested or deposited** at interest ÷ total assets **≤ 30%**, a test of its own (Art. 5(2)): *"عدم تجاوز اجمالي المبالغ المستثمرة/ المودعة بالفائدة نسبة 30% من مجموع الموجودات"* ("that the total amounts invested/deposited at interest not exceed 30% of total assets"). Lines `ALQI-Q2`: interest-bearing securities held count, by the text's "invested"; the silent-filing default is counted; `cash_non_earning`, `deposits_islamic` and `cash_islamic_account` out. Windows as B1 |
| B3 income | **two tests, each to pass.** (i) revenues not compliant with Shariah ÷ **total revenues** **≤ 5%** (Art. 5(3)): *"عدم تجاوز الإيرادات غير المتوافقة مع الشريعة الاسلامية نسبة 5% من مجموع الإيرادات"* ("that revenues not compliant with Islamic Sharia not exceed 5% of total revenues"); interest income counted; lines and denominator `ALQI-Q4`. (ii) **expenses** not compliant with Shariah ÷ **total expenses** **≤ 5%** (Art. 5(4)): *"عدم تجاوز المصاريف غير المتوافقة مع الشريعة الاسلامية نسبة 5% من مجموع المصاريف"* ("… expenses … not exceed 5% of total expenses"); lines `exp_interest`, NEW denominator `total_expenses`, `ALQI-Q5`. No majority test |
| B4 illiquid floor | — (Art. 5's four criteria are the list) |
| B5 purification | the company shows its non-compliant revenue **per share** in its income statement, accrued when the general assembly approves the audited statements (Art. 6(1)(a)): *"اظهار نسبة الايراد غير المتوافق مع الشريعة الاسلامية للسهم الواحد في قائمة الدخل"* ("showing the share of non-compliant revenue per share in the income statement"). Who owes, the base where no figure is disclosed, and gains: `ALQI-Q9`. `label: purification`, `attribution: revenue_share`; a fund held: `N/A·NOT SOURCED` |
| B6 drift | no buffer or grace. Art. 5's criteria apply at inclusion and are re-applied at the exchange's annual review in April, effective by the first trading day of June at the latest (Art. 7(3)). At purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | **excluded entities** (Art. 4(1)-(3)): conventional banks (*"من حيث الاقراض والاقتراض بالفائدة"*, "in lending and borrowing at interest"), conventional insurers and conventional finance companies: `act_banking_interest`, `act_insurance_conventional`, and for (3) `act_banking_interest` with NEW, proposed `act_financial_services_conventional`; `test: primary_purpose` (`ALQI-Q7`). **Objectives** (Art. 4(4)): *"الشركات التي يكون من ضمن غاياتها ما يخالف أحكام الشريعة الإسلامية"* ("companies whose objectives include what contravenes Sharia"), `test: stated_objective` (NEW, proposed with `cham-bank-shares`); no list (`ALQI-Q7`). A mixed company's incidental non-compliant activity goes to B3 (Art. 3(2)). A company with a Shariah board whose decisions bind is eligible as such (Art. 3(3)): `ALQI-Q6`. Subsidiaries bound by the same criteria (Art. 6(2)): `entity_scope` `ALQI-Q8`. Weapons, defence, tobacco and music not named |
| B8 counterparty | — |
| B9 conduct | — for an investor. The included company must not invest or buy assets on margin financing (Art. 6(1)(d)) and must not benefit from non-compliant revenue (6(1)(b)), and it has a disclosure duty on its borrowing and its use of non-compliant money (6(1)(c)): company duties, notes, never a value. Share class: every class of the company's listed ordinary shares; other instruments it issues are outside (Art. 3(4)) |
| B10 receivables + cash | — |
| B11 published list (optional) | the exchange's 2026-2027 constituent list on its index page [ALQI-PAGE][alqi-page], held by reference; Palestine Exchange companies only, `not applicable` elsewhere |
| Data basis | not stated for screening: Art. 7(1) bases the index on the audited final annual report of 2021. `ALQI-Q3` (interim: the latest annual audited statements) |
| Index rules (not screened) | a company in distress, with doubt over its going concern, suspended from trading, or in a merger is not included (Art. 4(5)); calculation and publication by the exchange (Art. 7(1)-(2)); a three-month window to rectify (Art. 8). Recorded in the cover, as the index sets' size and liquidity filters are; never a verdict input |

**Open terms (`ALQI`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim (proposed) |
|---|---|---|
| `ALQI-Q1` | B1's "amounts borrowed at interest": which lines (bonds, convertibles, leases) | count `loans`, `bonds`, `convertibles`, `hybrid` and `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree (as `JOIF-Q1`); `islamic_financing` and `sukuk_issued` out |
| `ALQI-Q2` | B2's "amounts invested/deposited at interest": which lines; and a balance the filing does not describe | `deposits_interest_bearing`, `government_securities`, `commercial_paper`, `debt_securities` and `money_market_funds` counted (the text's "invested … at interest"); a balance the filing does not call non-earning or Islamic counted (caution, T4, `dic-screen`'s silent-filing default); `cash_non_earning`, `deposits_islamic` and `cash_islamic_account` out |
| `ALQI-Q3` | the data basis: which statements, audited or not, period end or average; and when a status changes | the latest annual audited statements (Art. 7(1) bases the index on the audited annual report, and the April review follows it); period-end amounts, no averaging; a new verdict at each annual filing |
| `ALQI-Q4` | B3 (i)'s lines, "revenues not compliant with Sharia", and its denominator, "total revenues" | `rev_interest` (Art. 4(1) names interest as the non-compliant element), and revenue from the activities `ALQI-Q7`'s interim counts (the `rev_<sector>` pattern); denominator revenue alone and revenue plus other income, decided only where both agree (as `JOIF-Q6`) |
| `ALQI-Q5` | B3 (ii)'s lines, "expenses not compliant with Sharia", and its denominator, "total expenses" | `exp_interest`, interest expense on `ALQI-Q1`'s borrowing, the only line computed; each line prints `expenses: interest only`. NEW `total_expenses`: the income statement's costs and expenses before income tax (cost of revenue, operating, interest and other expenses), and the same with income tax, decided only where both agree |
| `ALQI-Q6` | Art. 3(3): a company with a Shariah board whose decisions bind is eligible. Is it still tested on Art. 5? | both readings: Art. 5 applies to every company "when including" it, and the board's company is eligible as such. Decided only where both agree: such a company that fails Art. 5 is `BORDERLINE (ALQI-Q6)`. The board's existence is read from the filing, with its E-id |
| `ALQI-Q7` | B7: what makes a company a conventional bank, insurer or finance company (Art. 4(1)-(3)); "objectives contrary to Sharia" (4(4)), not listed | (1)-(3) by `primary_purpose`, §C5's interim (largest revenue segment, and more than half of revenue, decided only where both agree). (4) by `stated_objective`, from the charter's purpose clause; a charter that says "any lawful business" settles nothing and is a note. Counted for (4) and for B3: `act_banking_interest`, `act_insurance_conventional`, `act_alcohol`, `act_pork`, `act_gambling` and `act_adult_entertainment`. A company with revenue in another activity of the closed vocabulary is reported unscreened on that axis (§C5's default), never passed silently (as `JOIF-Q8`) |
| `ALQI-Q8` | Art. 6(2): subsidiaries are "bound by the same criteria"; the entity scope | B1-B3 on the consolidated statements; a subsidiary's own ratios are not computed, since its statements are not filed, and each verdict prints `subsidiaries: consolidated only`. B7: a consolidated subsidiary or reportable segment whose principal business is an Art. 4 activity fails the group, printed with its E-id |
| `ALQI-Q9` | B5: the text sets the company's per-share disclosure and its accrual at the general assembly, not the holder's duty; the base where no figure is disclosed; gains | owed by the holder at the date of the general assembly that approves the audited statements: the per-share non-compliant revenue the company discloses × shares held. Where none is disclosed (every company outside the exchange): `ALQI-Q4`'s non-compliant revenue, the larger of its readings, ÷ shares outstanding. Gains out. A holder who sold before that date is shown the per-share figure as information |

- **`pex-alquds-islamic`: a regulator's controls for an exchange's Islamic index, shown current under row 5d (i)(a).**
  - The Palestine Capital Market Authority's board issued decision No. (1) after the Higher Shariah Supervisory Authority
    in Palestine approved the criteria (meeting 4/2021, 2021-11-07). The decision cites AAOIFI SS-21 and was posted in
    March 2022. The Palestine Exchange calculates the index, reviews it each April, and links the decision as its 2026
    sample's method.
  - The Authority's own list of securities instructions, read on 2026-11-15, carries it. None of the later entries amends
    it.
  - One of its measures is in no other set: an expense test over **total expenses**, non-compliant expenses ≤ 5% of
    total expenses, beside the 5% revenue test (`jo-iftaa-ase` counts expenditures too, but inside its revenue test, over
    total revenues). Its 30% of total assets at period end, on debt and on interest-bearing investments and deposits, is
    shared with `askimam` (≤) and `derayah-opportunistic` (≥ 30% fails, its cash all counted), and it binds subsidiaries
    as `dfm-shares`' look-through reaches holdings.
  - Invented `EX-ALQI1`: debt 31% of total assets at period end, 29% averaged over the year. It passes `dfm-shares`,
    `ftse-yasaar`, `sc-malaysia-sac` and `tkbb-shares`, and fails this set's B1. Invented `EX-ALQI2`: total assets 1,000,
    market cap 1,000, book equity 900, tangible assets 400; debt 200 (20% of total assets and of market cap, 22.2% of book
    equity); interest expense 7% of total expenses, expenses 70% of revenue (4.9% of revenue); no interest income. It
    passes `jo-iftaa-ase`, `aaoifi-ss21` and `dfm-shares`, and fails this set's expense test.
  - The decision itself is undated and exists only as a scanned image, in both copies; its text was transcribed by hand
    from the page images and re-read against all six images, article by article; a second reader confirms it at §8.3
    step 4 (as `cmda-maldives`' Dhivehi). The package hashes the Authority's copy. A verdict under it is the tool's reading
    of the decision, never the exchange's constituent list.
  - `quick` divides by total assets for B1 and B2, so it can compute those ratios today.

Source lines (each F, read 2026-11-15; for a PDF the sha256 is of its bytes, for a page of the text read):

[alqi-pcma]: https://www.pcma.ps/wp-content/uploads/2022/03/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-1-%D8%A8%D8%AE%D8%B5%D9%88%D8%B5-%D8%B6%D9%88%D8%A7%D8%A8%D8%B7-%D8%A7%D9%84%D9%85%D8%A4%D8%B4%D8%B1-%D8%A7%D9%84%D8%A5%D8%B3%D9%84%D8%A7%D9%85%D9%8A-%D9%84%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%AC%D8%A9-%D9%81%D9%8A-%D8%A8%D9%88%D8%B1%D8%B5%D8%A9-%D9%81%D9%84%D8%B3%D8%B7%D9%8A%D9%86.pdf
[alqi-pex]: https://webstatic.pex.ps/media/q5rj2w4j/%D9%85%D8%A4%D8%B4%D8%B1-%D8%A7%D9%84%D9%82%D8%AF%D8%B3-%D8%A7%D9%84%D8%A7%D8%B3%D9%84%D8%A7%D9%85%D9%8A.pdf
[alqi-page]: https://www.pex.ps/en/al-quds-islamic-index/
[pcma-instr]: https://www.pcma.ps/%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D9%88%D8%B1%D8%A7%D9%82-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9/

- `[alqi-pcma]`: the Authority's copy, 3 pp., image only, sha256
  `8922cf438b8fdbe000041d9e771dba82c93e26c9bfafef8a1cbc0f0474eae5de`. The package's `citations.json` hashes the PDF's
  bytes; the hand transcription is the reading.
- `[alqi-pex]`: the exchange's copy (a 2025 re-scan; the text reads the same), sha256
  `bc3e3b34786d3246c1d27ab0068e777039fe8489259d4d000352ff73e818ba93`.
- `[alqi-page]`: text sha256 `2baae27363bfd0bf6956e0c770c0b5e5cdb69da127acef643d270bb6a75be3a0`. The page carries a
  changing constituent list, so the cover check watches its method link, not the page hash.
- `[pcma-instr]`: text sha256 `0c67a840429e37310cb40b8420e71bfbc62c70f52c1ec9f9395bc0d6992b4828`.

## `bse500-shariah`

- **Scope: an index publisher's screen for one index (India), its screen step.** BSE Index Services' Shariah screen for
  the BSE 500 SHARIAH, whose list of compliant stocks ShariahCap LLP supplies under contract; the publisher applies it to
  the BSE 500's common stocks. The universe is index construction and is not carried, so the screen applies to any
  filer's statements, as `solactive-world-shariah-select`'s does. Labelled so at setup.
- **Publisher:** BSE Index Services Pvt. Ltd. (formerly Asia Index Pvt. Ltd.), a wholly owned subsidiary of BSE Limited
  (the methodology's disclaimer, p. 15); its list of compliant stocks supplied by ShariahCap LLP.
- **Package:** `bse500-shariah@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`,
  `edition: 2026-08`, term prefix `BSESH` (eight open terms).
- **Current, by the link test:** the publisher's own link, which names no edition, is the "Methodology" link of the
  index's own page [BSE500SH-PAGE][bse500sh-page] F, and it served the August 2026 edition on 2026-11-15. Supporting: the
  publisher's index list of 2026-11-12 still lists the index [BSE-IDX][bse-idx] F, and its notices of 2026-10-16 to
  2026-11-15 hold none on a Shariah index [BSE-NOTICES][bse-notices] F (a wider window needs the page's form, which was
  not used).
- **Label at setup:** one index's screen (India), its list supplied by a Shariah consultancy.

| Block | **`bse500-shariah`**: BSE Index Services Pvt. Ltd. (formerly Asia Index Pvt. Ltd., a wholly owned subsidiary of BSE Limited), *BSE 500 SHARIAH Methodology*, August 2026, its Shariah screens supplied by ShariahCap LLP; `edition: 2026-08`, `status: active` [BSE500SH-M][bse500sh-m] F |
|---|---|
| B1 debt | "Debt" ÷ "Total Asset" **< 25%** (Accounting-Based Screens 1, p. 4): *"Debt / Total Asset < 25%"*. Lines not defined (`BSESH-Q1`); no window or averaging; one threshold |
| B2 interest-bearing assets | **—** (`status: absent`): the accounting screen is a closed list of two thresholds (p. 4) |
| B3 income | non-permissible revenue, **all interest income included** (footnote 1, attached to "Non-Permissible Revenue" in the purification formula on p. 4, the same term: *"all forms of revenue or income from non-permissible business activities … and also includes all forms of interest income"*), ÷ **"Total Revenue"** **< 3%** (Accounting-Based Screens 2, p. 4); one cumulative test; classes beyond the examples `BSESH-Q4`; "Total Revenue" `BSESH-Q3`; no majority test. **< 4% until 2025-09-19** (after close), < 3% since (Appendix, Methodology Changes, p. 14) |
| B4 illiquid floor | — |
| B5 purification | dividends × (non-permissible revenue ÷ total revenue) (p. 4, *"Dividend Purification Ratio"*); who owes and which period's ratio `BSESH-Q7`; gains `N/A·NOT SOURCED`. `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer, no consecutive periods; screened quarterly, reference date the close of the last trading day of February, May, August and November (pp. 5-6); no addition between rebalancings; a mid-quarter exit on a Shariah failure is not stated (`BSESH-Q8`). At purchase, and what a drift sale owes: `N/A·NOT SOURCED` |
| B7 activities | eight (p. 3): alcohol; conventional financial services; gambling; non-halal food; pork; tobacco; vulgar entertainment; narcotics. Test: **core business**, `primary_purpose` (`BSESH-Q5`); smaller revenue from them counts in B3. `chain`: production, distribution, consumption, trading, advertising, marketing (`BSESH-Q6`). `entity_scope` not stated (`consolidated`). **Weapons and defence: not named**; music and cinema not named (`BSESH-Q6`). Exceptions: none stated |
| B8 counterparty | — |
| B9 conduct | common stocks only (Index Eligibility, p. 5); otherwise — (an index text) |
| B10 receivables + cash | — |
| B11 | — |
| Data basis | the company's latest audited financial statement (stated for the sector screen, p. 3); quarterly screening; the accounting screen's statements `BSESH-Q2` (interim: the latest audited annual consolidated statements at the reference date; for a US filer the latest 10-K; no averaging) |
| Missing data | not stated: the template's default (`OPEN`) |

**Open terms (`BSESH`, NEW),** each with its interim (§C5: a verdict that turns on one is `BORDERLINE` unless its
interim decides it):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `BSESH-Q1` | B1's "Debt", unqualified: which lines (leases; Islamic financing and sukuk issued; preference shares classed as borrowings) | count §1's `loans`, `bonds`, `convertibles`, `hybrid` (at principal), `finance_lease`, and also `islamic_financing` and `sukuk_issued`, because the text says "Debt" without "interest-bearing" (as `SOLWESS-Q1` reads "Total Debt"); compute with and without `operating_lease`, `lease_unspecified` and `preference_shares_issued`, decided only where both agree |
| `BSESH-Q2` | the accounting screen's data basis: which statements, as of when, any averaging (only the sector screen names "the latest audited financial statement") | the latest audited annual consolidated statements available at the quarterly reference date (for a US filer, the latest 10-K, never a 10-Q): year-end balances for B1, the fiscal year's flows for B3, no averaging; labelled the template's reading, as `TAUR-Q5` is |
| `BSESH-Q3` | B3's "Total Revenue": revenue alone, or revenue plus other income (interest included) | B3 on both readings, decided only where both agree (as `SOLWESS-Q4`, `TAUR-Q4`) |
| `BSESH-Q4` | B3's non-permissible classes beyond the examples ("e.g., alcohol sales, gambling revenue, etc."), and the edges of "all forms of interest income" | `rev_interest` (operating and non-operating, gross) and revenue from every B7 activity at any `chain` link are always counted; `rev_late_charges` and NEW `rev_interest_bearing_investment_income` (proposed with `taurus-ethical`) are computed in and out, decided only where both agree; revenue the filing does not split prints `OPEN` |
| `BSESH-Q5` | B7's "core business" | §3.1's rule for an undefined `primary_purpose`: both readings (the largest revenue segment; more than half of revenue), decided only where both agree; revenue below that line counts in B3 |
| `BSESH-Q6` | B7's scope words: "conventional financial services" (Islamic providers out by the word "conventional"), "non-halal food" (pork is listed apart), "vulgar entertainment" (music, cinema), "narcotics" (licensed medicines), and the chain link "consumption" | each name mapped to the closest activity id of the activity vocabulary ([ethics-sets.md §1](ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a)); music and cinema computed in and out of "vulgar entertainment", and licensed medical narcotics in and out, each decided only where both agree; "consumption" read as selling for consumption on the premises (bars, casinos, restaurants serving the listed items); weapons and defence are not screened by this set, and the line says "not named by the set" |
| `BSESH-Q7` | B5: who owes, and which period's ratio applies to a dividend | each holder, on each dividend received, at the ratio of the latest statements screened before the payment date; gains `N/A·NOT SOURCED`; the line is labelled `interim` |
| `BSESH-Q8` | B6: the accounting screen applies "on an ongoing basis" while screening is quarterly and no mid-quarter Shariah exit is stated | the verdict is `FAIL` at the first failing screen of any statements, with no buffer; the line prints "the index acts at its quarterly review"; what a sale owes `N/A·NOT SOURCED` |

- **`bse500-shariah` is its own set.** BSE Index Services Pvt. Ltd.'s *BSE 500 SHARIAH Methodology*, August 2026, was
  read in full at the publisher's undated link [BSE500SH-M][bse500sh-m] F, which the index's own page links as its
  methodology [BSE500SH-PAGE][bse500sh-page] F, so the edition is current by the link test; the publisher's index list of
  2026-11-12 still lists the index [BSE-IDX][bse-idx] F. The publisher contracts ShariahCap LLP to supply the list of
  compliant stocks and states the screens itself: debt under 25% of total assets, and non-permissible revenue, all
  interest income included, under 3% of total revenue (4% until 2025-09-19), with eight activities excluded where they
  are the core business.
  - It is not `s-and-p-shariah`: no ratio, window or denominator is S&P's (S&P Shariah divides debt, and cash with
    interest-bearing securities, by a 36-month average market value at < 30%, and its income test is < 5% of total
    business income).
  - No held set uses a 3% income test; among the sets of this appendix, `nifty-tasis` has one only on its B7's secondary
    businesses (non-compliant plus impure income over total income, with an imputed return), beside its 2.5%
    interest-only B3. `nifty-tasis` and `taurus-ethical` share the 25% ceiling on total assets (at `≤`, not `<`) and
    differ on B3 and B7.
  - BSE's TASIS Shariah 50 index is no longer in the publisher's index list [BSE-IDX][bse-idx] F (a record, not a set).
  - The index's construction rules (the BSE 500 universe, the 9% cap, quarterly rebalancing, the surveillance and SEBI
    reviews) are not carried.
  - `quick` divides by total assets for B1, so it can compute that ratio today.

Source lines (each F, read 2026-11-15; for a PDF the sha256 is of its bytes, for a page of the text read):

[bse500sh-page]: https://www.bseindices.com/indices-details/code/1012
[bse-idx]: https://www.bseindices.com/Downloads/Index_Master_Data.pdf
[bse-notices]: https://www.bseindices.com/notices

- `[bse500sh-m]`: BSE Index Services Pvt. Ltd., *BSE 500 SHARIAH Methodology*, August 2026, 16 pp., read in full, sha256
  `f23c794144f9bb024e2ff5d63b6de7aa5144c9b42f76ed0f71b3d4bc4d86e7a0`; the package's `citations.json` records it.
- `[bse500sh-page]`: text sha256 `880b6ff05a04c02ac632faec9a332183b76f299bb410ec5ca480517903185e63` (with the home
  page's one Shariah link).
- `[bse-idx]`: the publisher's index list (2026-11-12), sha256
  `5b5f2fbd18d777d28a3100427ae3f421403538fd6b1d1e0853b7fccbe42354c6`.
- `[bse-notices]`: the notices list, default window 2026-10-16 to 2026-11-15, text sha256
  `187bead11f63449a558ee9087f6c1c07e91b64fb8e7894638e4d7fbcbf09aee3`.

## `askimam`

- **Scope: a Shariah board's screen: a Darul Iftaa's standing answer, market-wide (South Africa).** One published answer,
  restated in the Darul Iftaa's later answers and applied in them to shares of any market. The site reserves its content,
  so the package carries the values in the tool's words, with links, and quotes no value; an open term cites only the
  words it turns on. Labelled so at setup.
- **Publisher:** Askimam, the Darul Iftaa of Mufti Ebrahim Desai, answer #46129 (2020-09-10).
- **Package:** `askimam@0.1.0`, `framework: religious`, `authority: publisher`, `status: active`,
  `edition: 2020-09-10`, term prefix `ASKIM` (eight open terms).
- **Current, under row 5d (i)(a)** (a fatwa body's answers are not issued in editions): the Darul Iftaa's own list of its
  answers, all 24,826 read by title on 2026-11-15 [ASKIM-LIST][askim-list] F, holds nothing later that changes #46129;
  every later answer that names a test restates it or links it [ASKIM-46266][askim-46266], [ASKIM-46728][askim-46728],
  [ASKIM-47380][askim-47380], [ASKIM-45422][askim-45422] F, the last listed as modified 2025-08-21.
  **B9's derivatives entry is not shown current.** By title, the same list holds no answer on warrants, futures or
  options after #42463 (2020-02-06), so nothing later changes #42463. But it holds answers on derivatives later than
  #12551 (2004-09-02), not read: on exchange-traded derivatives (#27557, listed 2013-11-18), on currency futures
  (#39400, listed 2018-01-01) and on binary options (six, listed 2014-11-01 to 2018-02-17: #31113, #34376, #34496,
  #36629, #39143, #38514). Until they are read, B9 keeps both rules as written, and its derivatives line says that later
  answers on derivatives are not read.
- **Label at setup:** a Darul Iftaa's standing answer (South Africa); values in the tool's words.

| Block | **`askimam`**: Askimam, the Darul Iftaa of Mufti Ebrahim Desai, answer #46129 (2020-09-10), the Darul Iftaa's "detailed fatwa" on investing in company shares, restated in its answers of 2020-10 to 2021-01; `edition: 2020-09-10` [ASKIM-46129][askim-46129], [ASKIM-46266][askim-46266], [ASKIM-47380][askim-47380] F |
|---|---|
| B1 debt | loans on interest, collective, **≤ 30% of total assets** ("does not exceed"); no window: the last available audited statements; lines beyond loans open (`ASKIM-Q1`) |
| B2 interest-bearing assets | interest-bearing securities, of any term, **≤ 30% of total assets**; interest-bearing deposits open (`ASKIM-Q2`); non-earning cash out |
| B3 income | income from prohibited sources, **interest counted**, **≤ 5% of total revenue**; classes beyond interest and the B7 activities open (`ASKIM-Q3`); the denominator open (`ASKIM-Q4`); no majority test |
| B4 illiquid floor | — in the 2020 answer; the Darul Iftaa's earlier answers (to February 2020, the last listed 2020-02-11) required illiquid assets, one at 50% of total assets [ASKIM-42524][askim-42524], [ASKIM-43778][askim-43778] F: a second reading (`ASKIM-Q7`) |
| B5 purification | the proportion of prohibited income, to charity, never retained; zakat-eligible relatives may receive it [ASKIM-46728][askim-46728] F; base and period open (`ASKIM-Q8`: the larger of dividends × the B3 share and dividends with realised gains × the same). `label: purification`, `attribution: revenue_share` |
| B6 drift | no buffer; a failing company may not be bought or traded, and past profits are "advisable" to give away [ASKIM-47380][askim-47380] F; what a drift sale owes: `N/A·NOT SOURCED` |
| B7 activities | "shall not be involved in" (`any_tie` as written; `ASKIM-Q5`): interest-based lending and distribution of interest-based products, conventional banks and insurers (Shariah windows excepted); manufacturing or distribution of alcohol and tobacco; gambling, casinos and gambling-machine makers; pork and non-halal food and beverages; human genetic manipulation and cloning (medical research excepted); cinemas, music, pornography, non-compliant television and radio; any other activity "as determined by the Shariah Advisor" (`ASKIM-Q6`). Weapons not named |
| B8 counterparty | — |
| B9 conduct | no margin or leverage [ASKIM-45422][askim-45422]; no short selling [ASKIM-40770][askim-40770]; no resale before settlement (two days after the purchase day) [ASKIM-47366][askim-47366] F; derivatives: no trading in warrants or futures (#12551, 2004-09-02: for their uncertainty and gambling) and no covered call written for a fee (#42463, 2020-02-06: the promise to sell is permissible, a fee charged for it is not) [ASKIM-12551][askim-12551], [ASKIM-42463][askim-42463] F; #12551 not shown current: later answers on derivatives are not read (Current, above) |
| B10 receivables + cash | — |
| B11 published list | — |
| Data basis | the last available audited financial statements: for a US filer the latest 10-K, never a 10-Q; B3 from the same fiscal year |

**Open terms (`ASKIM`, NEW),** each with its interim (§C5's cautious rule):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `ASKIM-Q1` | B1's lines beyond "loans on interest": bonds and notes issued, convertibles, lessee leases, preference shares issued | count `loans`, `bonds` and `convertibles` (all borrowing at interest); compute with and without `finance_lease`, `operating_lease`, `lease_unspecified` and `preference_shares_issued`, decided only where both agree (as `SPSH-Q1`, `KIB-Q2`). `islamic_financing` and `sukuk_issued` out |
| `ASKIM-Q2` | B2's numerator, "interest-bearing securities": whether interest-bearing deposits and cash equivalents count | two readings: (a) the securities named (`debt_securities`, `government_securities`, `commercial_paper`, `money_market_funds`); (b) adding `deposits_interest_bearing` and `loans_and_notes_receivable`. Decided only where both agree. `cash_non_earning` and `deposits_islamic` out in both; the silent-filing default (T4) in both |
| `ASKIM-Q3` | B3's classes, "prohibited sources", beyond interest | count interest income and revenue from every B7 activity; a line a filing does not split counts whole and prints `OPEN` (as `KIB-Q5`); a company failing only on that bound is `BORDERLINE` |
| `ASKIM-Q4` | B3's denominator, "total revenue" | total revenue, and total revenue plus other income, decided only where both agree (as `KIB-Q4`, `SECLK-Q4`) |
| `ASKIM-Q5` | B7's test: "shall not be involved in" any listed business, while B3 tolerates up to 5% from prohibited sources | §C5's two readings, as `MSFA-Q6` and `OJK-Q2`: (a) fails where a reported segment or described line of business is a listed activity; (b) fails only through B3. Decided only where both agree |
| `ASKIM-Q6` | B7 (g): "any other activities … as determined by the Shariah Advisor"; no adviser is named | §C5, as `ftse-yasaar`'s non-exhaustive list is treated; weapons computed in and out, decided only where both agree |
| `ASKIM-Q7` | B4: whether the earlier line's illiquid-asset condition still applies (#43778: liquid assets over 50% of total assets trade only at par; the earlier line ran to February 2020, #42524, and #46129 replaced it on 2020-09-10) | two readings: (a) no floor (#46129); (b) liquid assets (cash, securities, government bonds) ≤ 50% of total assets. Decided only where both agree; otherwise `BORDERLINE` |
| `ASKIM-Q8` | B5's base and period: "the proportion of income generated from prohibited sources", of what | owe the larger of (a) dividends received × the company's B3 share, and (b) dividends and realised gains × the same, for the period held (as `MSFA-Q9`). The earlier line's own example purifies dividends only |

- **`askimam`: a Darul Iftaa's standing screen, published as one answer and restated in its later ones.**
  - Askimam's Darul Iftaa set it out on 2020-09-10 [ASKIM-46129][askim-46129] F, in two stages: a business screen
    (interest-based finance, alcohol and tobacco, gambling, pork and non-halal food, genetic manipulation and cloning,
    cinemas, music, pornography, non-compliant broadcasting, and anything else impermissible), then three ratios from the
    last audited statements:
    - loans on interest ≤ 30% of total assets;
    - interest-bearing securities ≤ 30% of total assets;
    - income from prohibited sources ≤ 5% of total revenue.
  - The prohibited share of income goes to charity. Its answers through 2021 restate it in full, and later ones send the
    reader to it as the Darul Iftaa's detailed fatwa; its full list of answers, read on 2026-11-15, holds nothing later
    that changes it (row 5d (i)(a)).
  - Until February 2020 the Darul Iftaa answered with Mufti Taqi Usmani's four conditions, which set no debt or income ratio but
    require illiquid assets, one answer (#43778) putting liquid assets at no more than 50% of total assets; that floor is computed as a second reading (`ASKIM-Q7`).
  - It differs from `dfm-shares` (the same 30% of total assets, but no averaging, and 5% of total revenue with interest
    in, where DFM has 10% of total income with interest out), from the 33% total-assets sets (debt at 31% of total assets
    fails it and passes `ftse-yasaar` and `sc-malaysia-sac`), and from the market-cap sets: invented `EX-ASK1`, with debt
    290 against total assets 1,000 and market cap 800, passes it (29%) and fails `aaoifi-ss21` (36.25% of market cap).
  - DIC's own hierarchy names askimam at T3 ([criteria-detail.md §2](criteria-detail.md#2-values-four-religious-sets-on-the-same-blocks-core-32));
    this set is the Darul Iftaa's own screen, held as a set of its own, and it changes no `dic-screen` value.
  - The site's disclaimer says many answers are particular to their question, and its notice reserves its content
    [ASKIM-DISCLAIMER][askim-disclaimer] F; the package carries the values in the tool's words, with links, and quotes no
    value (an open term cites only the words it turns on).
  - `quick` divides by total assets for B1 and B2, so it can compute those ratios today.

Source lines (each F, read 2026-11-15, `[askim-12551]` and `[askim-42463]` read 2026-11-16; each sha256 is of the text read, which holds the answer, not of the served bytes):

[askim-46129]: https://askimam.org/public/question_detail/46129
[askim-46266]: https://askimam.org/public/question_detail/46266
[askim-46728]: https://askimam.org/public/question_detail/46728
[askim-47380]: https://askimam.org/public/question_detail/47380
[askim-45422]: https://askimam.org/public/question_detail/45422
[askim-43778]: https://askimam.org/public/question_detail/43778
[askim-40770]: https://askimam.org/public/question_detail/40770
[askim-47366]: https://askimam.org/public/question_detail/47366
[askim-12551]: https://askimam.org/public/question_detail/12551
[askim-42463]: https://askimam.org/public/question_detail/42463
[askim-42524]: https://askimam.org/public/question_detail/42524
[askim-disclaimer]: https://askimam.org/disclaimer
[askim-list]: https://askimam.org/

- `[askim-46129]`: the rendered answer page, text sha256
  `61a49c1f857d59a17a8b6fc3fac209c04d0e891eede664176d7b05b661b164c3`.
- `[askim-46266]`, `[askim-47380]`, `[askim-45422]`, `[askim-47366]` (with #46129's text as the site serves it): text
  sha256 `40f6c3121d0001e384908744a8fc93df4b4a075bcc622521eca4100e55d5f5d9`.
- `[askim-46728]`, `[askim-43778]`, `[askim-40770]`, `[askim-42524]`: text sha256
  `f01e6174de0c7893066185bf0664833cf1b09ba1fa75849bfcddd1598b549813`.
- `[askim-12551]` and `[askim-42463]`: the rendered answer pages, text sha256
  `c5a1310a6d9ae58b19cf49d5d976098de2d6289541e655545205ace35a690f1f` and
  `bb7ae0e6803778e35f89ba9be1ab1bacd91a1a0e87bba7c0fbd90628ed12cabc`.
- `[askim-disclaimer]`: text sha256 `88b060838fca07b62dafc60a0a6829a1d2b4bc1e8c9f741b7bf61df959295e7b`.
- `[askim-list]`: the list of 24,826 answers, read through the page's own data call, text sha256
  `19feef7c2473aaa637815d56817ce257fe4047a3e28ab4c880076fa1ba030f6f`.
