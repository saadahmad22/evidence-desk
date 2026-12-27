# Criteria detail: published values, worked examples, multi-set tests and sources

Detail for the core's §3 ([../DESIGN.md §3 The block registry and set values](../DESIGN.md#3-the-block-registry-and-set-values)): the line vocabulary, every published value of the religious, index and secular sets (with the sets of row 5a read in full, two texts recorded inside others, the launch count, the launch table of all forty-seven sets at launch (the values of the thirty-four the search before launch read: [more-sets.md](more-sets.md)) and the candidates), each religious set's rule for a fund held, DIC against FCNA, the worked examples (1)-(3), two block value objects, one company under both flat multi-set policies and under nested policies, with the `evaluate.py` fixtures and mutants, and the §3 source list.
The rules are stated in the core (§3.1, §3.3, §3.6, §3.7); this file holds the values, examples, fixtures and sources they apply to (OQ 3, 3a, 4a-4e, 5a-5d in the core's §7). Four chosen rows shape it: an ethical set chosen alone is a choice (3a (a)); how a lower-ranked set's entry and stay thresholds combine with a lead's is the operator's answer at setup, shown on `EX-CO10` (4d (vi), §7); the catalogue has no size limit, and the search for more sets ran before launch, reading thirty-four in full, all of which ship (5c, §3;
[more-sets.md](more-sets.md)); and a set is held in two versions at most (5d (ii), §3).

## 1. The line vocabulary (core §3.1)

**The line vocabulary (NEW, in `blocks.json`).** Numerator and revenue lines are a closed list of ids, and each id maps
to a class the SEC screen already emits, or to a NEW sub-class of one:

| Line id | Screen class today | NEW sub-class needed |
|---|---|---|
| `cash_non_earning`, `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` | all in `interest_bearing` (which includes "cash and equivalents") | yes: split `interest_bearing` into `cash_non_earning`, `deposits` and `securities`, with the silent-filing default stated per set |
| `loans_and_notes_receivable`, `captive_finance_loans` | `review` ("Notes receivable") | yes: `financing_receivable` |
| `lessor_net_investment_fixed_rent`, `fixed_price_instalment_receivable`, `mixed_financing_receivables` | not classified | yes: `lease_receivable`, with a contract flag |
| `equity_securities`, `equity_method` | `excluded` | no |
| `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`, `operating_lease`, `lease_unspecified` | `debt`, `hybrid`, `finance_lease`, `operating_lease`, `lease` | no |
| revenue classes for B3: `rev_core`, `rev_interest`, `rev_late_charges`, `rev_music`, `rev_weapons`, `rev_defence_non_weapon`, `rev_<sector>` | the screen prints the income statement's interest income and revenue lines only | yes: a revenue-classification input, filled from the filing's segments with E-ids |
| the lines `ftse-yasaar`, `ftse-idealratings`, `sc-malaysia-sac` and `dfm-shares` need (NEW, proposed, §3): `cash_islamic_account` and `deposits_islamic` (out of `sc-malaysia-sac`'s B2); `islamic_financing` and `sukuk_issued` (out of its B1); `debt_securities_short_term` and `debt_securities_long_term` (`ftse-idealratings`' B2 counts the first only); `deposits_accepted` and `preference_shares_issued` (in `dfm-shares`' B1) | `interest_bearing`, `debt`, `hybrid` | yes: `interest_bearing` gains a conventional-or-Islamic flag and a term split; `debt` gains `islamic_financing` and `sukuk`. A filing that does not say which account or term a line is in leaves it an open line of the set, counted by caution (T4), as DIC's open lines are |
| the sets read in full on 2026-11-15 (NEW, proposed, §3): `ojk-des`'s B1 lines `derivative_liabilities` (in, at the whole XBRL value), `supply_chain_finance_conventional`, `accrued_interest_payable` and `share_based_liability_from_restructured_debt` (in; an ESOP's or MSOP's out), and its B3 lines `rev_pork_blood_food`, `rev_alcohol`, `rev_tobacco` (the `rev_<sector>` pattern), `rev_ads_impermissible_clients`, `rev_from_impermissible_customers` (B8's sales to impermissible buyers, counted in B3 here), `gain_noncompliant_securities` (fair-value and realised), `gain_noncompliant_derivatives`, `dividend_noncompliant` and `equity_method_noncompliant`, with sukuk income and `sukuk_issued` out; `fr-idealratings`' B2, which counts `cash_non_earning`, every deposit and interest-bearing investments of any maturity (sukuk held out); `s-and-p-shariah`'s and `djim`'s B2, all cash counted | `debt`, `interest_bearing`, the revenue lines | yes: `debt` gains the derivative, supply-chain, accrued-interest and restructured-debt lines; the revenue classification gains the gain, dividend, equity-method and customer lines. A line the filing does not split (a lease it does not classify, revenue it does not split by customer) stays an open line of the set (`OJK-Q3`, `OJK-Q4`), counted by caution (T4) or printed `OPEN` |
| the search before launch's sets (NEW, proposed, [more-sets.md](more-sets.md)): B1 `receivables_discounted` (receivables sold or discounted to a lender, the discount to `exp_interest`) and `exp_card_acceptance` (`hfc-palestine`); B2 `derivative_assets` (`tkbb-shares`, `sec-srilanka`, `secp-sgr`), `crypto_assets` (`tkbb-shares`, `hfc-palestine`), `funds_conventional` (`sec-srilanka`, `secp-sgr`), `equity_investment_noncompliant` (equity held in a company whose main activity is prohibited: `almaqased`, `alinma-investment`, `derayah-saudi-equity`; `psx-meezan`'s B2 needs it too), and the interest-based holdings `preference_shares_held` and `debt_funds_held` (`nifty-tasis`); B3 `fx_forward_income`, `crypto_income`, `rev_services_to_noncompliant`, `rev_rent_noncompliant_tenant`, `late_charges_up_to_inflation` and a line for unexplained non-sales income presumed impermissible (`tkbb-shares`; `hfc-palestine` uses the first three), `rev_insurance_claims_conventional` (`sec-srilanka`, `secp-sgr`), `imputed_return_interest_based_investments` (rate × holdings, labelled with its rate: `nifty-tasis`), `rev_interest_bearing_investment_income` (`taurus-ethical`, `bse500-shariah`), `rev_debt_trading` (`alrajhi-capital`), `rev_human_cloning` (`musaffa`), `rev_military_ai` and `rev_fossil_fuel` (`saturna-amana`), and the `rev_<sector>` lines of the activity ids they add (`rev_narcotics`: `secp-sgr`); the B3 expense line `exp_interest` (`jo-iftaa-ase`, `pex-alquds-islamic`); and, with `ojk-des`' proposals, `rev_alcohol` with a retail and hospitality split and `equity_method_noncompliant` (`tkbb-shares`; whether `rev_tobacco_retail` is a split of `rev_tobacco` or a line of its own is open) | `interest_bearing`, `debt`, `review`, `excluded`, revenue lines | yes: each is a NEW sub-class or revenue class, with E-ids; `imputed_return_interest_based_investments` is computed, never filed |

## 2. Values: four religious sets on the same blocks (core §3.2)

The source keys link to the documents listed at the end of §3: **R** = FROM REPO, with the repo file's own grade;
**F** = fetched for this design, 2026-11.

An **open** cell is an undefined term of that set: its package carries it as `status: open` with an interim, and a run
treats it as §C5 does.

**DIC when nothing is chosen (row 3).** Sets are opt-in. An operator who chooses none gets `dic-screen`, never
silently: setup's summary and every report header print "no set chosen: DIC applies (the default)" (the rule: the core's
§1.3, §3.6 and §6.1). Choosing any set, an ethical one included, counts as a choice (row 3a (a), the core's §7.1). DIC
is the fallback because its column below rests on the REFERENCE determinations, each quotation
re-checked against its page (R-det).

| Block | **DIC** (T1 = DIC fatwas, read through R-det) | **FCNA** (Council fatwa, 2024-10-27) | **AAOIFI SS-21** (2004 text) | **PSX–Meezan** (PSX's screening text with Meezan; a T3 source in DIC's hierarchy) |
|---|---|---|---|---|
| B1 debt | **< 30% of market cap**: *"interest-bearing loans and interest-earning deposits remain below 30%"* [DIC 1339][d1339]. **Both spot and the 36-month average must pass** (determination §2, decided at T4) [R-det]. Numerator: hybrids at principal (§3, T2); US GAAP operating leases never; finance leases count unless a read contract shows a genuine lease (§1, T4); IFRS 16 lessees count the whole liability (§1A) [R-det] | **< 30%** of "the company's market value"; no window, no measurement date (undefined) [FCNA][fcna] R | **≤ 30%** of market capitalization, "loan on interest" (3/4/2); no averaging [SS-21][ss21] R | **< 33% of total assets from the November 2026 re-composition, < 37% for every re-composition before it**. PSX's notice PSX/N-244 of 2026-02-26: *"The threshold of interest-bearing debt to total assets ratio under the Shariah screening methodology has been revised from 37% to 33%."*, applied *"from November 2026 re-composition based on June 2026 annual / half yearly accounts"*, with the regulator's approval by letter of 2026-02-20 [PSX-N244][psx-n244] F; the regulator's release of the same day agrees [SECP-PR-0226][secp-pr-0226] F. The comparator and the debt lines stay the brochure's: debt includes "Bonds, TFCs, Commercial Paper, Conventional Bank Loans, Finance Lease, Hire Purchase, issuing preference shares" [PSX][psx] F. The undated current brochure, re-read on 2026-11-15, still says < 37% [PSX-cur][psx-cur] F: the later dated text, the notice, governs, and the cover check watches for the brochure to catch up. |
| B2 interest-bearing assets | **< 30% of market cap**, a separate limit ("liabilities **or** … assets", [DIC 793][d793]). Counts every interest-bearing deposit of any term, T-bills, government securities, commercial paper, corporate bonds, all debt securities, money-market funds; non-earning cash out; a silent filing is presumed interest-earning; equities out (determination §4) [R-det]. Customer loans and notes, and lessor and instalment receivables, are open (counted by caution); `topic-rulings` (P4, §3.6) counts loans and notes and not a lessor's fixed-rent net investment in its own asset. Same two windows as B1 | **< 30%** of market value, on "interest-bearing deposits" (a narrow numerator) [FCNA][fcna] R | **≤ 30%**, "interest-taking deposits" over "market capitalization of total equity" (3/4/3); prohibited "whatsoever the collective amount" [SS-21][ss21] R | **< 33% of total assets**, "Non-Compliant Investments": conventional mutual funds and money-market instruments, commercial paper, interest-bearing bank deposits, bonds, T-bills, CoDs, derivatives, and shares of non-compliant companies [PSX][psx] F; `revisable_if: PSX's notice or brochure states 30%`, since the regulator only advised that cut [SECP-PR-0226][secp-pr-0226] F |
| B3 impermissible income | **≤ 5% of total revenue**: *"does not exceed 5% of total revenue"* [DIC 1339][d1339]. **Interest income counts**: a lawful business that deposits surplus money at interest stays permissible while the impermissible part does not exceed 5% of revenue ([DIC 179][d179]; 1630 applied this test to one company's interest income) [R-det § Cash in the screen, route 2; R-std]. Literal even for minimal-revenue companies (still an open term) [R-det]. No majority test for a single stock [R-std] | **≤ 5%** ("should not exceed") of "the company's total revenue"; interest included [FCNA][fcna] R | **≤ 5% of total income** (3/4/4) [SS-21][ss21] R | **< 5% of total revenue**, where total revenue = "Gross Revenue plus any other income". Counts interest, gharar and derivatives income, "any penalty charged on late payment in credit sale", gambling, alcohol, and more [PSX][psx] F |
| B4 illiquid floor | **non-liquid ≥ 30% of total assets** (liquid = cash, equivalents, debt securities, receivables), **and price > net liquid assets per share** ([DIC 179][d179] par rule; determination §7, T2 with T4) [R-det]. The formula for net liquid assets is not given: **open**, interim: compute it on PSX–Meezan's formula and as liquid assets net of total liabilities; the test is decided only where both agree | — (`status: absent`; the qualitative line is a note, never a value: other rules apply only if **all** assets become debts or cash [FCNA][fcna] R). So an operator who ranks FCNA first still gets the next set's floor (§3.7) | **3/19 floor**: tangible assets, usufructs and rights ≥ 30% of total assets [SS-21][ss21] R | **illiquid ≥ 25% of total assets** ("at least 25%"; the heading says ">25%"); **B4b**: price ≥ net liquid assets per share = (total assets − illiquid − long-term − current liabilities) ÷ shares [PSX][psx] F |
| B5 purification | the impermissible share of **dividends only**; capital gains exempt ([DIC 389][d389], [1699][d1699], [1732][d1732]); an impermissible *business*: all profit, gains included [R-std]. **A fund held (OQ 4b):** a fund distribution × the fund's impermissible share, a reasonable estimate accepted ([DIC 68][d68], 2024-09-24; [DIC 29][d29], 2024-07-09, on the proportionate amount of a fund's minority impermissible holdings); Islamic index funds typically report the amount per holding each quarter ([DIC 389][d389]) F | **pro rata by days owned**, on unlawful revenue per share, owed by anyone who held during the period, whether or not a dividend was paid [FCNA][fcna] R. **A fund held:** `N/A·NOT SOURCED` (the Council's page covers direct shares only; re-read 2026-11-14) | owed by the holder **at the end of the financial period** (3/4/6/1), whether or not profits were distributed [SS-21][ss21] R. **A fund held:** 3/4/7 extends the rule to an institution trading for others, funds included, whose manager purifies or tells the holder how (3/4/6/6); for a fund nobody purifies, the same per-share formula (3/4/6/4) through look-through: the holder's shares of constituent `c` are `h × NAV_ps × w_c ÷ P_c` (`h` the holder's fund shares; `NAV_ps` and `w_c` from the fund's daily disclosure, [6c-11][6c11]; `P_c` that constituent's price the same day), times `c`'s prohibited income per share, for each constituent whose financial period ends while the fund is held [SS-21][ss21] F | `N/A·NOT SOURCED` (an index text); a fund held: `N/A·NOT SOURCED` |
| B6 drift and grace | no buffer stated; *"if the stock continues to remain non-compliant, they should divest"* [DIC 1103][d1103], and how long "continues" lasts is an open term. Three consecutive quarterly reviews is a labelled index-convention proxy, never DIC's [R-sch #8; R-det § Still open, Q11]. A fail **at purchase** means sell and give all realised profit as ṣadaqa (§8, T4 on [DIC 1809][d1809]); a drift sale owes no gain (§8, T1) [R-det] | buffer: none [R-fcna] | buffer: none; 3/4/8 requires the ratios to hold through the holding period [R-det] | `N/A·NOT SOURCED` |
| B7 activities | interest-based finance, alcohol, gambling, pork, unethical media, non-defensive weapons ([DIC 245][d245]). Defence revenue alone never fails; offensive-weapons revenue is prohibited income (determination §5, T1) [R-det]. Advertising is not excluded: a general ad platform is permissible (DIC 909/994) [R-sch #12] | main activity not alcohol, gambling, pork, conventional financial services (bank, insurance), pornography, "etc."; **weapons not excluded** [FCNA][fcna] R | prohibited activity generally, not enumerated in the screening clauses [R-fcna] | conventional banks, insurers, **leasing companies**, liquor, pork, haram meat, gambling; tobacco and explosives "excluded on ethical grounds" [PSX][psx] F |
| B8 counterparty | supplying weapons to oppressive regimes fails; political support of such regimes means avoid: no buys or adds, no forced sale ([DIC 1201][d1201]); `ACTIVITY-UNRESOLVED` while unsourced (`_CORE.md` §C1). Sales of a permissible good to impermissible-business buyers: **open**; a `topic-rulings` ruling (P3) sets a sub-threshold for it (§3.6) | `N/A·NOT SOURCED` | `N/A·NOT SOURCED` | `N/A·NOT SOURCED` |
| B9 conduct | short selling impermissible ([DIC 1049][d1049]); interest-bearing cash off where it can be switched off, any interest received given away in full (1055, 1226, 1732) [R-det § The investor's own cash]; a fraction is ownership, bought with settled funds (§6) [R-det]. **Open**, each with a cautious interim (T4): margin (no DIC text in the public sources; interim: not used); share lending, lender side (R-det § Still open, Q8; interim: not lent); share class (T1 silent; T2 and T3 point to no fixed-dividend preference shares, R-det §3, investor side not determined; interim: common shares only) | **common shares only**; spot only, with no CFDs, margin, short selling, futures, forwards, options or derivatives; no lending or leasing shares for a fee [FCNA][fcna] R | not in the screening clauses [R-fcna] | — (an index text) |
| B10 receivables + cash | — | — | — | — |

**A fund held: the set's own B5, through look-through (OQ 4b and 4e).** Each religious set's B5 already states its
base, who owes it and its gains rule, and none of that changes for a fund; what a fund held owes is each set's own fund
rule, the B5 row's "A fund held" cells above, read through the fund's published holdings (`attribution: revenue_share`)
and labelled `PURIFICATION (<set-id>)`. The rules differ by set and are stated once, in the core's §3.7: DIC's
distribution × the fund's impermissible share, AAOIFI's per-share form at each constituent's period end, MSCI's factor
per constituent (§3), and `N/A·NOT SOURCED` for FCNA, PSX–Meezan and every set whose text states none, never another
set's rule. B5 never falls through from one set to another under a policy. A
certified fund's own published figure stays q.12(a)'s path and is preferred where it exists. 4b has no default: with two
or more sets carrying B5, each amount is printed and the operator picks. The rule is the core's §3.7; the
attributable share, its checks and a worked fund example are in
[ethics-sets.md §3](ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a) and §4, where the same mechanism serves a
secular or ethical set's disposal rule.

**Why the fourth column is PSX–Meezan.** DIC's own hierarchy lists at T3 Mufti Taqi Usmani, askimam (Desai), Mufti
Faraz Adam and the PSX–Meezan screening text [R-det §0]; PSX–Meezan was the one among them found to state a complete
numeric screen when the column was named (askimam's answer of 2020-09-10, read in the search before launch, states one
too, and ships as `askimam`: [more-sets.md](more-sets.md#askimam)). On
illiquid assets Usmani reports the Hanafi view (any price above the liquid amount, with a non-negligible illiquid part)
and that most contemporary scholars require more than 50% [Usmani][usmani] R. The column ships labelled as
a T3 source of DIC's hierarchy (OQ 5a). Institutions' own published screens are
among 5c's places to search: on 2026-11-14, Darul Ifta Birmingham's two answers on share investing stated
no screen of their own (one gives Mufti Taqi Usmani's four conditions with no ratio; the other reports a 33% debt ratio
that Mufti Taqi Usmani approved, with no denominator) [DIB-1][dib-1], [DIB-2][dib-2] F. The search before launch then found Deoband's own Darul Ifta, which ships as
`darulifta-deoband` ([more-sets.md](more-sets.md#darulifta-deoband)); Banuri Town's Darul Ifta stays a candidate (OQ 5c,
§3's candidates).

**PSX–Meezan's notice also changes its list process (NEW; informational, no block value).** From the November
2026 re-composition: a star rating of KMI All-Share companies by level of compliance (all three non-compliant ratios at
0%; debt and investments < 11% with income < 2%; debt and investments < 22% with income < 4%), informational, never a
`PASS` or `FAIL` (which grade carries how many stars is `N/A·NOT SOURCED`: the glyphs are lost in the copied text, and
the regulator's release says only *"three, four, or five-star ratings"*); and a five-working-day objection window before
the KMI All-Share list is final, which moves when the published list is final, not any computed value. From the notice's
own date, 2026-02-26: a company newly listed by IPO, once screened and approved, is in the index from its listing date
[PSX-N244][psx-n244] F. The regulator also only *advised* a cut of B2 to 30%, quarterly index updates and automated data
collection [SECP-PR-0226][secp-pr-0226] F; none is adopted in the texts read, so B2 stays < 33% and the review stays
semi-annual. The package's cover records SECP's *Shariah Governance Regulations, 2023* as the frame under which PSX's
method is approved; the regulator's notified levels ship as `secp-sgr` ([more-sets.md](more-sets.md#secp-sgr)), and its
edition becomes `brochure-2026-06+N-244-2026-02`, each value dated by
re-composition (B1 < 37% for every re-composition before November 2026, < 33% from it).

## 3. Values: index methodologies (dated) and a secular set (core §3.3)

The index methodologies are **NEW, added beyond the religious sets of §2**; the GPFG package is a non-religious set on
the same blocks. **The index methodologies ship (OQ 5a, chosen),** under the quality rule: a set ships only complete,
read in full from its current edition (the rule, and what "current" means: the core's §3.3); a set not so read is a
candidate (5c), never a shipped package, and `status: active` is the only manifest status `module_check.py` accepts.
All three are read in full (2026-11-15; the source list, §8): S&P Shariah and DJIM from their November 2026 editions,
and MSCI's December 2025 edition, shown current, so every column below is enableable, and every row of the S&P and DJIM
columns is F. GPFG's guidelines are read in full too, so its package is complete (below the open terms); `ojk-des` and
`fr-idealratings` ship, `dsn-mui-135` is recorded inside `ojk-des`, and `secp-sgr`, first recorded in `psx-meezan`'s
cover, ships ([more-sets.md](more-sets.md#secp-sgr)) ("Two more sets, and two texts recorded inside others", below). The
thirty-four sets the search before launch read in full (launch rows 14-47) have their values in
[more-sets.md](more-sets.md), one section each.

**MSCI is shown current.** Its text is dated (December 2025) and is read in full [MSCI][msci] F, its §2.2-§2.3 (the
comparators §7 turns on, and the dividend adjustment factor for a fund held) included (the fetch record: §8). On 2026-11-15 the
methodology picker on MSCI's own index-methodology page, asked for the Islamic methodology at "latest", served
`MSCI_Islamic_Index_Series_Methodology_20251211.pdf`, the same December 2025 text: the publisher's own pointer to its
newest edition, one that names no edition, so the text is current by the core's definition, and `msci-islamic-m` ships
enableable, `edition: 2025-12`, its values unchanged. No hash was compared on that read, so the package's
`citations.json` records the served file's sha256 when §8.3 step 4 builds it.

| Block | **MSCI Islamic M-Series** (`msci-islamic-m`, `edition: 2025-12`, `status: active`), Dec 2025 [MSCI][msci] F | **S&P Shariah** (`s-and-p-shariah`, `edition: 2026-11`, `status: active`), *S&P Shariah Indices Methodology*, November 2026 [SPSH-M][sp-live] F | **Dow Jones Islamic Market** (`djim`, NEW id, `edition: 2026-11`, `status: active`), *Dow Jones Islamic Market Indices Methodology*, November 2026 [DJIM-M][djim-live] F |
|---|---|---|---|
| B1 debt | total debt ÷ average issuer market cap (month-end, **last 36 months**): **≤ 33.33%** to stay; **30.00%** to enter | "Debt" ÷ market value of equity, **36-month average**: **< 30%** (Eligibility Criteria, Accounting-Based Screens, p. 7), from 2026-09-18 after the close (< 33% before). Which lines count is open (`SPSH-Q1`), and how the 36 months are sampled (`SPSH-Q2`). A company "run on a fully Shariah compliant basis" is not screened by B1-B2: an exemption the package does not take (`SPSH-Q4`) | total interest-bearing debt ÷ **trailing 24-month average** market cap: **< 30%** (Appendix A, Accounting-Based Compliance Screens, p. 26), from 2026-09-18 after the close (< 33% before). Lines open (`DJIM-Q1`), sampling open (`DJIM-Q2`); no exemption |
| B2 interest-bearing assets | **cash + interest-bearing securities** ÷ the same 36-month average: **≤ 33.33%** to stay; **30.00%** to enter (MSCI §2.2.2). The main series divides by **total assets**: 30.00% to enter, 33.33% to stay, a **35.00%** exit buffer (MSCI §2.2.1; B6) | **(cash & deposits + interest-bearing securities) ÷ the same 36-month average < 30%**, all cash counted (p. 7); reinstated from 2026-09-18 (removed 2023-09-15) | **(cash + interest-bearing securities) ÷ the same 24-month average < 30%**, all cash counted (p. 26); reinstated from 2026-09-18 (removed 2023-09-15) |
| B3 income | excluded if directly active in, or more than 5% of revenue from, prohibited activities. The share = prohibited revenue including all interest income ÷ total income (revenue + interest) | operating-business non-permissible income, **all interest income included** (operating and non-operating), ÷ **total business income** (total operating income plus all interest income): **< 5%** (Sector-Based Screens, p. 7, footnote 1); "total operating income" open (`SPSH-Q3`); no majority test; the same 5% is B7's tolerance | non-permissible revenue, **all interest income included**, ÷ **total business revenue** (total operating revenue plus all interest income): **< 5%** (Appendix A, Sector-Based Screens, p. 25, footnotes 1-2); no majority test; the same 5% is B7's tolerance |
| B4 illiquid floor | — | — | — |
| B5 purification | dividend adjustment factor = (total income − (prohibited revenue + interest income)) ÷ total income, applied to reinvested dividends. **A fund held:** the factor is computed per constituent and updated quarterly with the business-activity screen, so a fund tracking the index can carry it through (§2.3, re-read 2026-11-14) | dividends × (non-permissible revenue ÷ total income): the numerator adds all interest income, non-operating financial-investment income and all non-operating income, and total income is total operating income plus all interest income plus non-operating income (pp. 7-8, footnotes 2-4; `SPSH-Q3` again); *"not a compliance ratio"*. Who owes it, and a fund held: `N/A·NOT SOURCED`. `label: purification`, `attribution: revenue_share` | dividends × (non-permissible income ÷ total income): the numerator adds all interest income, non-permissible investment income and all non-operating income, total income as S&P Shariah's (p. 26, footnotes 3-5; "total operating income" open, `DJIM-Q3`); "not a compliance ratio". Who owes it, and a fund held: `N/A·NOT SOURCED` |
| B6 drift | M-Series: existing constituents are kept while ratios do not exceed the threshold at a review. Main series: a debt or cash ratio above 33.33% but within the exit buffer (B2) stays while its average ratio is within 33.33%, and fails after three consecutive reviews above it | a **2-point band** on each of B1-B2: a compliant stock above the maximum but within the band stays compliant, and fails after **three consecutive monthly evaluation periods** above the maximum, or at once above the band; a non-compliant stock passing within the band re-enters after three consecutive passes, a pass below the band not addressed (`SPSH-Q5`). At purchase and on a drift sale: `N/A·NOT SOURCED` | a **2-point band** on any ratio: fails after three consecutive evaluation periods above the maximum, or at once above the band; re-enters after three consecutive passes within the band, and **at once below it**. The evaluation period is not defined, and the index is reviewed quarterly (`DJIM-Q4`). At purchase and on a drift sale: `N/A·NOT SOURCED` |
| B7 activities | alcohol; tobacco (with cannabis except medical); pork; conventional financial services; **defence / weapons, including defence electronics**; gambling; **music**; hotels; cinema; adult entertainment | nine (pp. 6-7): **advertising** of pork, alcohol, gambling, tobacco, conventional finance "and all other non-Islamic activities" (`SPSH-Q6`); **music, pornography and adult entertainment** (adult content and adult-themed games, music content, cinemas, conventional movies and shows), news, newspapers, sports, children's and educational channels excepted; alcohol (brewers to sellers); financial services, Islamic banks, financial institutions and insurers excepted (a Shariah board over all activities, every product and investment Islamic, and the accounting screens passed); gambling; pork; tobacco and e-cigarettes or vaping, tobacco alternatives included; recreational cannabis, medically supervised cannabis excepted; **trading gold and silver as cash on a deferred basis**. **No weapons or defence entry.** Test: `revenue_share`, with B3, < 5% of total business income; `entity_scope` not stated (`consolidated`) | eight (pp. 25-26): alcohol (brewers to resellers); tobacco and e-cigarettes; recreational cannabis; pork (sellers included: hotels, restaurants and bars that sell pork products); conventional financial services, an institution transitioning to fully Islamic counted compliant on four conditions (a board decision to convert, independent Shariah supervision through the transition, the supervisor's approval of the road map and of investment in the shares, every new product approved); *"weapons and systems deployed for purposes other than defense"*, spyware and offensive components included (`DJIM-Q6`); gambling (casinos, betting, gambling simulation games and software); adult entertainment (music, pornography, cinema, movies and shows). A financial company is eligible if incorporated as an Islamic financial institution, a real estate company if its operations and properties conform (`DJIM-Q5`). **Defence itself is not excluded**: the preamble notes no consensus among scholars on tobacco and the defence industry. Test: `revenue_share`, with B3, < 5% of total business revenue; `entity_scope` not stated (`consolidated`) |
| B8 counterparty | — | — | — |
| B9 conduct | — | — (no investor conduct rule; no share-class screen) | — |
| B10 receivables + cash | **≤ 49.00%** to stay; **46.00%** to enter (the main series uses 70.00% of total assets) | — (the receivables screen, < 49% of the 36-month average, was removed with the cash screen effective 2023-09-15: the change log, pp. 33-34) | — (the receivables screen was removed effective 2023-03-17: Appendix E, p. 35) |
| Data basis | at each index review (B6); the review calendar is not transcribed in this column | screened **monthly**; changes at the open on the Monday after each month's third Friday; each company's **latest financial statement**, quarterly, semi-annual or annual (Eligibility Criteria, pp. 6-7) | reviewed **quarterly** (March, June, September, December), a failing constituent deleted at the quarterly rebalancing (Index Maintenance, p. 17); which statements are used is not stated (`DJIM-Q4`) |

**S&P Shariah and DJIM, read in full from their November 2026 editions.** Both methodologies were read page by page on
2026-11-15 at the publisher's live, undated links ([SPSH-M][sp-live], [DJIM-M][djim-live] F), with the two
announcements of 2026-08-20 ([SPSH-A][spsh-a], [DJIM-A][djim-a] F), so each is current by the core's definition; each
edition's issue date is bounded by its own base-date table, which lists an index launched in November 2026. The
announcements cut B1 from < 33% to < 30% and reinstated the cash screen at < 30%, *"in conjunction with the upcoming
September 2026 rebalance"*, and each methodology's change log dates the change 2026-09-18, after the close. Against the
May 2025 editions (as R-fcna quotes them) and an archive capture of S&P's earlier B1-B2, the November 2026 bodies also differ on B3 (the denominator adds all interest income to operating income
or revenue), B5 (total income adds non-operating income), B6 (DJIM's exit above the band and re-entry below it, both at
once; S&P's monthly evaluation) and B7 (S&P Shariah's "media" becomes music, pornography and adult entertainment, and
gold and silver traded on a deferred basis is added; DJIM's "weapons & defence" becomes weapons deployed other than for
defence, defence itself not excluded). Neither change log dates a change to B3, B5 or B7 after 2023-09-15, so whether
the May 2025 texts already read so is not settled here; the packages carry the November 2026 bodies. R-fcna §2.1's point
that DJIM excludes defence while S&P Shariah does not no longer holds: neither excludes defence. The change logs also
date the history R-fcna left open: S&P Shariah dropped its receivables and cash screens effective 2023-09-15, DJIM its
receivables screen effective 2023-03-17 and its cash screen effective 2023-09-15. Where an announcement words a rule
differently from its methodology (S&P's band for "the maximum leverage ratio" against the body's "any maximum ratio";
DJIM's "all three ratios", where the body has two), the package follows the body. Universe rules of particular
sub-indices (an S&P 500 variant that drops aerospace and defence by industry code; DJIM's World index, which leaves out
one country's listings, and its Extended index, which adds them back) are index construction, not the compliance
screens, and the packages carry the screens only.

**They stay two sets.** The thresholds match (30%, 30%, 5%), and one Shariah Supervisory Board and one screening
provider stand behind both. But B1-B2's window differs (36 months against 24), B6 is evaluated monthly against a period DJIM does not define (one quarterly review by interim, `DJIM-Q4`),
only S&P Shariah states its data basis, and the activity lists differ: S&P Shariah alone excludes advertising and gold
and silver traded on a deferred basis, with its channel and medical-cannabis exceptions; DJIM alone excludes non-defence
weapons, spyware and offensive components, with its transitioning institutions and its real-estate condition. One
company can pass one and fail the other on the window alone. S&P Shariah's text also exempts a company run on a fully
Shariah-compliant basis from B1-B2; the package does not take it, so it never makes the two verdicts differ (`SPSH-Q4`:
a company that would pass only through it is `BORDERLINE`).

Both methodologies name their screening provider's page, Ratings Intelligence's *Shariah Screening Criteria For
Equities*, for *"generalized information"* on the screen [RI-PAGE][ri-page] F. The page lists the debt lines both texts
leave open: long-term, short-term and current-portion interest-bearing debt, and overdrafts and bridge loans, with
Islamic and non-interest-bearing debt out. It also defines the average market value as the moving average daily
closing price times shares outstanding. The packages record the page in their covers as context for `SPSH-Q1`,
`SPSH-Q2`, `DJIM-Q1` and `DJIM-Q2`. They do not take its values, which lag the methodologies: its income test, as served
on 2026-11-15, leaves interest out, and it states no band. It ships as a set of its own, `ratings-intelligence`
([more-sets.md](more-sets.md#ratings-intelligence)): its B2 counts marketable securities and equity funds held for
trading, and its activity list differs (a converting-company rule; no cannabis or e-cigarette entry), so one company
can pass it and fail `s-and-p-shariah`, or the reverse.

**Open terms (`SPSH`, `DJIM`, NEW),** each with its interim (§C5: a verdict that turns on one is `BORDERLINE`):

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `SPSH-Q1` | B1's "Debt": which lines (leases; non-interest-bearing debt) | count §1's `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; compute with and without `operating_lease` and `lease_unspecified`, decided only where both agree |
| `SPSH-Q2` | B1-B2's 36-month average: daily or month-end values, and its end date | the 36 month-end market values ending at the last month-end before the screen date, labelled the template's reading |
| `SPSH-Q3` | "total operating income" in B3's and B5's denominators: operating revenue, or operating profit | B3 on both readings, decided only where both agree; B5 computed on both, the larger owed (as `FTSEY-Q1`) |
| `SPSH-Q4` | the exemption from B1-B2 of a company "run on a fully Shariah compliant basis" (no list), which conflicts with B7's condition that an Islamic financial institution pass the accounting screens | not taken: B1-B2 run on every company, and a company that would pass only through the exemption is `BORDERLINE` |
| `SPSH-Q5` | B6 re-entry for a non-compliant stock that passes below the band | three consecutive passing periods for any re-entry (caution, T4) |
| `SPSH-Q6` | B7's "all other non-Islamic activities", and advertising means that contravene Islam | advertisers of the named activities counted; the rest reported unscreened on that axis (§C5's default) |
| `DJIM-Q1` | B1's "total interest-bearing debt": which lines (leases) | as `SPSH-Q1` |
| `DJIM-Q2` | the trailing 24-month average: daily or month-end values, and its end date | the 24 month-end values ending at the last month-end before the review's reference date |
| `DJIM-Q3` | "total operating income" in B5's total income | computed on both readings (operating revenue; operating profit), the larger owed |
| `DJIM-Q4` | the data basis (which statements), and B6's evaluation period | the latest published statement at the quarterly review's reference date; one evaluation period is one quarterly review |
| `DJIM-Q5` | the real-estate condition: operations and properties conducted according to Shariah principles | B1-B3 and B7 on the company's own lines (rent from an excluded activity counted in B3 where the filing shows it); the conformity test itself reported unscreened on that axis |
| `DJIM-Q6` | weapons "deployed for purposes other than defense", a test by purpose that a filing rarely settles | spyware and offensive components counted; other weapons revenue computed in and out, decided only where both agree; non-weapon defence revenue not counted |

**Activity ids these two sets need (NEW, proposed).** Their B7 uses activities that the closed vocabulary
([ethics-sets.md §1](ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a)) lacks: music, cinema and film,
advertising of excluded goods, gold and silver traded on a deferred basis, and spyware. MSCI's, the two FTSE sets', `fr-idealratings`' and
DFM's lists already need the first two, so the gap is older than this read; the ids are added with the vocabulary when
§8.3 step 4 builds these packages.

**`gpfg-ethics`, read in full.** Both of the Ministry of Finance's texts are read in full (2026-11-15; the fetch
record: §8): the *Interim ethical guidelines for the Government Pension Fund Global*, *"Established by the Ministry of
Finance on 7 November 2025"*, the page dated 2026-01-21, an English translation whose Norwegian original prevails
(*"Legal authenticity remains with the original Norwegian version"*) [GPFG-INT][gpfg-int] F; and the *Guidelines for
Observation and Exclusion* as of 2022-09-05, the 2014 guidelines as amended, which the interim text repeals (section 13)
[GPFG-2022][gpfg-2022] F. Norges Bank's list page was read again [NBIM][nbim] F (last updated 2026-08-11). The quality
rule asks whether a set is complete, not whether its publisher still excludes: every product and conduct criterion,
the four coal thresholds, the decision chain and the list are read, so it ships: `gpfg-ethics@0.1.0`, `framework:
secular`, `binding: overlay`, `authority: publisher`, `edition: 2025-11-07-interim`, `term_prefix: GPFG`, `status:
active`, and NEW `publisher_state: revocations-only` (`since: 2025-11-07`; `revisable_if`: the Ministry amends or
replaces the interim guidelines, section 11, or Norges Bank's page states that decisions resume), its cover (the
guidelines page's date, the list's "last updated" date) checked at each read. The publisher's freeze is a `publisher_state`,
never a manifest status (core §2.2), and the package states every threshold the guidelines give (§7.1 row 5a).

**Who decides, under each text.** Under the 2022 text the product criteria were mandatory (*"The GPFG shall not be
invested in companies which themselves or through entities they control:"*), the coal and conduct criteria
discretionary (observation or exclusion "may be decided", or a company "may be excluded"), and Norges Bank decided on the
Council on Ethics' advice. Under the interim text every criterion identifies a company *"for potential ownership
activities"*: the Council on Ethics informs Norges Bank, monitors the fund, and may recommend that the Bank revoke an
earlier decision (sections 5(1), 5(5)); the Bank assesses that information in its ownership work and may revoke
(6(1)-(2)), a coal revocation weighing the company's forward-looking plans; and no provision lets anyone decide a new
observation or exclusion, as Norges Bank's page says: *"Norges Bank shall not decide on observation or exclusion"*
[NBIM][nbim] F. The Bank keeps the public list (10(2)) and publishes its revocations with its half-yearly and annual
reporting (10(1)); the Ministry may change the guidelines (11). So the list holds the decisions taken up to November 2025,
less the revocations since, and cannot grow under the interim text. The chain (core §3.6): the Ministry's guidelines →
the Council on Ethics (identifies; recommends revocation) → Norges Bank (ownership work; revocation; the list).

| Block | **Norway GPFG** (`gpfg-ethics`, secular overlay), interim guidelines of 2025-11-07 [GPFG-INT][gpfg-int], with Norges Bank's list [NBIM][nbim] F |
|---|---|
| B1-B4, B10 | — (no ratio test; an overlay) |
| B5 | — (it gives nothing away; a disposal rule on a secular set is user-authored: [ethics-sets.md §3](ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)) |
| B6 | observation and exclusion are the list's decision categories (observation, in the 2022 text, for a case where it is uncertain whether grounds for exclusion exist, 2022 6(5)); names leave the list by revocation (interim 5(5), 6(2)). Printed, never applied (core §3.7's overlay rule) |
| B7 | the product criteria (interim 3), each an entry computed from company data with its E-id. **Weapons**: developing or producing weapons, or key components for weapons, that in normal use violate fundamental humanitarian principles, itself or through controlled entities: `act_weapons_controversial` and `act_weapons_nuclear`, `test: producer`, `chain: [production]` (development included), `entity_scope: consolidated`, NEW `types`: the eight the text names (biological, chemical and nuclear weapons, non-detectable fragments, incendiary weapons, blinding laser weapons, anti-personnel mines, cluster munitions), introduced by "including" (`GPFG-Q1`). **Tobacco**: producing tobacco or tobacco products, `act_tobacco`, `test: producer`, `chain: [production]` (not retail or distribution). **Cannabis**: producing cannabis for recreational use, `act_cannabis_recreational`, `test: producer`. **Thermal coal**, for mining companies and power producers only (`GPFG-Q5`), any one of: (a) ≥ 30% of income from thermal coal, `test: revenue_share`, its base open (`GPFG-Q2`); (b) ≥ 30% of operations based on it, on an open base (`GPFG-Q3`); (c) more than 20,000,000 tonnes extracted a year, `test: count` on NEW metric `count_coal_thermal_tonnes_per_year`; (d) capacity to generate more than 10,000 MW from it, `test: count` on NEW metric `capacity_coal_thermal_mw` (`GPFG-Q4` for the year and the date). Each coal test is its own entry, so meeting any one meets the criterion |
| B8 | — as a computed test. The eight conduct criteria (interim 4) turn on *"an unacceptable risk that the company contributes to or is responsible for"* a harm, a judgement a filing cannot settle, so they come through B11's conduct-based category: serious or systematic human rights violations; serious violations of individuals' rights in war or conflict; weapons sales to states in armed conflict that use them in serious and systematic violation of the rules of hostilities; weapons or military materiel sales to states under the fund's government-bond investment restrictions (which states: `N/A·NOT SOURCED`, the management mandate not read); severe environmental damage; unacceptable greenhouse gas emissions at company level; gross corruption or other serious financial crime; other particularly serious violations of fundamental ethical norms |
| B9 | — (the guidelines govern the Council and the Bank, interim 2, not an investor's trading) |
| B11 | `list_id: nbim-exclusion-observation`, Norges Bank's list [NBIM][nbim]; edition: the page's "last updated" date with the sha256 of the table fetched; categories: decision (`exclusion`, `observation`) × category (`product-based`, `conduct-based`) × criterion. Match rule: legal name, or a former name the row gives, checked against the filing's legal name and country (the list carries no ISIN or LEI), each match with its E-id, a near-match held, never failed; a subsidiary note matched to the company it names. `max_age_days: 190` (proposed: revocations are published with the half-yearly and annual reporting, interim 10(1)). On a match: the overlay's `FAIL`, with the row's decision, category and criterion printed |
| Setup (proposed; the rule: core §3.3) | two halves, each its own toggle, the operator's choice as B11's categories are (core §3.1): `criteria` (B7, computed) and `list` (B11). Default both on, with exclusions binding and observations printed, not applied; where the halves disagree (a company meets a criterion but is not on the list, or was revoked), both lines print, and the overlay fails if any enabled half fails |

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `GPFG-Q1` | "key components", and the open class beyond the eight named weapon types | a component counts where the company's own disclosure or a contract record ties it to a named type; a dual-use part not so tied does not; other weapon types are not computed (the list decides them) |
| `GPFG-Q2` | "income" in 3(2)(a): revenue, or total income | thermal-coal revenue over total revenue and over total income (revenue plus other income), decided only where both agree |
| `GPFG-Q3` | "operations" in 3(2)(b): no measure stated | each measure the filing gives (share of generating capacity, of generation, of production, of segment assets from thermal coal), decided only where all agree; with none computable, unscreened on that axis while (a), (c) and (d) stand |
| `GPFG-Q4` | the year in (c) and the date in (d) | the latest reported fiscal year's extraction; installed capacity at the latest balance-sheet date; both consolidated over controlled entities |
| `GPFG-Q5` | "mining companies and power producers" | the consolidated group counts as one where any reported segment mines (any mineral) or generates electricity |

**What every GPFG line prints** (at setup, in the set's description, and with each GPFG line of a run; the rule: the
core's §6.2): since 2025-11-07 the interim guidelines use these criteria to identify companies for Norges Bank's
ownership work, and Norges Bank makes no new observation or exclusion decisions, though on the Council on Ethics'
recommendation it may revoke earlier ones; the list is Norges Bank's as last updated on its stated date, the decisions
taken up to November 2025 less the revocations since, and cannot grow under the interim guidelines; a criteria line is
this tool's reading of the guidelines' text applied to the company's own data, never a GPFG decision, so a company that
meets a criterion today is not added to the list. The line forms (proposed):
`GPFG criterion met: 3(2)(c), thermal coal extracted > 20,000,000 t a year (E-…): the tool's reading; no GPFG decisions since 2025-11-07`
and `GPFG list (Norges Bank, updated <date>): excluded, conduct-based, <criterion>; frozen since 2025-11-07, revocations only`.
A coal criterion was discretionary even under the 2022 text and never reached green bonds, so a computed coal line says
"meets GPFG's criterion", never "GPFG would exclude it".

**Versioning is not optional.** These publishers' methodologies move: S&P Dow Jones Indices cut both its Shariah
screens' debt tests to 30% and reinstated their cash screens on 2026-09-18; MSCI's main-series receivables test reads
70% in December 2025, where the repo's October 2024 reading had 33.33%. The other sets show the same: the SC's single 5%
benchmark applies to financial years ending on or after 2025-12-31, DFM repealed its non-cash floor in 2023, PSX's debt
test falls to 33% from its November 2026 re-composition, OJK's income test fell to 5% on 2026-04-25 and its debt ceiling
is to fall in stages, and the GPFG's guidelines were replaced by interim ones on 2025-11-07.

So a set id is `<set-id>@<semver>`, with a separate `edition` field (the publisher's date, or `derived` for a set read
from a body's fatwas rather than a dated text), and a fork pins the exact version. What a newer edition does, at launch
and after it, is the core's rule (§3.3's versioning bullet; row 5d (ii): two versions of a set at most). Applied to these
sets:
- **A newer edition, or an instrument amending or replacing a regulation,** is read in full by a `new-info` PR (core §5)
  and ships as a new version of the set whose `edition` names it exactly (version, edition date, instrument number).
  OJK's rule is the likeliest first case, its debt ceiling being set to fall in stages (`OJK-Q1`): an instrument
  amending it, once read in full, ships as `ojk-des@0.2.0`, its `edition` naming that instrument's number and date.
- **Central then holds two versions:** the newer one and the one before it. New setups and the default take the newer;
  a fork pinned to the older one keeps it and is offered the move (a set-edition bump, a PR the operator merges, core
  §3.6).
- **A third edition takes the oldest of the three out of central**, so no set is held in more than two versions: a
  second amendment read and shipped as `ojk-des@0.3.0` takes `ojk-des@0.1.0` out. A fork still pinned to the removed
  version keeps its own installed copy, which goes on working, and every verdict line under it prints `version removed
  from central (<date>); move to <newer>` until the operator moves (open row 5d (iii), its default applied).
- **Until a newer edition is read,** 5d (ii)(a)'s notice stands: a shipped package whose publisher is seen to have one
  keeps its pinned version, prints `newer edition reported, not read (<date seen>)` on each verdict line, and is offered
  to no new setup. At launch, a set whose publisher has a later edition than the one read is not current, so it is a 5c
  candidate and does not ship.

### The four sets read in full (NEW, OQ 5a)

Each was read in full from its current text on 2026-11-14 and ships as a package of its own (`framework: religious`,
`authority: publisher`). A set counts as complete when its text states every block it uses (B1-B3 and B7 at least) with
§3.1's fields; a field the text uses but does not define is an open term with an interim (as `FCNA-Q1` is), which does
not make the set incomplete. Values are the texts' own, with their comparators; the clause numbers say where each sits, and
the package's `citations.json` carries the quotes. Term prefixes: `FTSEY`, `SCMY`, `DFM` and `FTSEIR`
(`ftse-idealratings`' two open terms, below).

| Block | **`ftse-yasaar`**: FTSE Russell, *FTSE Yasaar Global Equity Shariah Index Series Ground Rules* v4.6, February 2026, with the Yasaar Shariah Supervisory Board's opinion of 2024-02-02 [FTSEY-GR][ftsey-gr], [FTSE-Y][ftsey] F | **`ftse-idealratings`**: FTSE Russell, *FTSE IdealRatings Islamic Index Series Ground Rules* v1.7, July 2026 [FTSEIR-GR][ftseir-gr] F, read with its *Screening* guide v1.4, March 2026 [FTSEIR-GUIDE][ftseir-guide] F; `edition: 2026-07+guide-2026-03` | **`sc-malaysia-sac`**: Securities Commission Malaysia, Shariah Advisory Council, *Shariah-Compliant Securities Screening Methodology* (the page as fetched, its hash kept), with the single 5% benchmark of the SAC's 288th (2025-02-24) and 296th (2025-11-13) meetings [SC-MY][sc-my], [SC-SAC][sc-sac] F | **`dfm-shares`**: Dubai Financial Market, Fatwa and Sharia Supervisory Board, *Standard No. 1: Issuing, Acquiring and Trading Shares* (updated October 2018) with *Addendum No. (1)* (2023-02-02); `edition: 2018-10+add1-2023-02` [DFM-STD][dfm-std], [DFM-ADD][dfm-add] F |
|---|---|---|---|---|
| B1 debt | **< 33.333% of total assets**; no averaging; quarterly (4.3.2 A) | total conventional debt **≤ 33%** (it fails when it exceeds 33%) of the **24-month average daily market cap**, or of **total assets** where that average falls below them: in effect the larger of the two (4.4) | interest-bearing debt **< 33% of total assets**; Islamic financing and sukuk out (Financial Ratio Benchmarks (ii)) | **average interest-based borrowing ≤ 30% of total assets** (it fails when it exceeds 30%), averaged over the last financial period by loan-days (3.2, 3.4); counts interest-based deposits accepted, bonds and preference shares issued; deferred-sale prices and a lessee's rent are not interest-based borrowing (9.4.3.3). **Look-through:** holdings in companies, funds or projects that borrow or lend at interest are added pro rata (3.3), an `entity_scope` on a ratio block, which §3.1 gives only B7 and B11 today |
| B2 interest-bearing assets | cash and interest-bearing items **< 33.333% of total assets**, all cash counted (4.3.2 B). The package carries this `<`, the publisher's own methodology text, and records the board opinion's "should not exceed" (≤) beside it as a difference of wording (core §3.5 (1); §5 (1) here) | cash and **short-term** interest-bearing securities **≤ 33%**, same denominator rule; long-term interest-bearing securities are not in the numerator (4.4) | cash and equivalents **in conventional accounts and instruments < 33% of total assets**; cash in Islamic accounts out (Financial Ratio Benchmarks (i)) | average interest-based lending **≤ 30% of total assets**: loans advanced, interest-bearing deposits placed, bonds and preference shares bought (9.6.2); a lessor's deferred rent (9.6.3.4) and a deferred sale price (9.6.3.1) are not counted; look-through as B1 |
| B3 income | interest and non-compliant income **≤ 5% of total revenue** (4.3.2 D) | interest and non-compliant income **≤ 5% of total income** (4.4). B7's test is over total revenue; the package keeps both denominators, as written. "Total income" is defined in neither text: open, `FTSEIR-Q1` (below) | non-compliant contribution **< 5% of the Group's total income** (revenue, other income, share of profit), interest counted, with late-payment and penalty charges (Business Activity Benchmark) | impermissible income **≤ 10% of total company income**, averaged over the last financial period (3.5); **interest income is not counted here**: B1-B2 govern it, and the company must dispose of it (3.1) |
| B4 illiquid floor | — | — | — | **absent since 2023**: the Addendum repeals the 10% non-cash floor (4.1, 4.2); a company whose activity is only cash or debts takes the rules of cash and debts |
| B5 purification | dividends, "at 5%" (4.4): whether that is a flat 5% of each dividend or the company's own ratio is an **open term**, `FTSEY-Q1`; interim: compute both, owe the larger | `N/A·NOT SOURCED` for a holder (in neither text); GR 1.7's note on the index's dividends, below | `N/A·NOT SOURCED` (not on the page) | owed at distribution by the holder: haram income per share × shares held, whether or not a profit was made or paid; not owed on shares sold before the distribution (6.4). Whether "haram income" includes interest is an **open term**, `DFM-Q1` (9.13 defines prohibited income as other than ribā income, while 3.1 makes the company dispose of interest); interim: include it |
| B6 drift | a company is watched in a ±5% band around 33.333% (31.667% to 35%), and its status changes after **two consecutive quarters** outside it (4.3.2, last paragraph) | no buffer: a constituent that stops meeting rule 4.2 is removed at the next quarterly Shariah review (6.2.2); what a sale owes: `N/A·NOT SOURCED` | `N/A·NOT SOURCED` (not on the page) | on a breach the holder sells at once unless that means a loss, then within 30 days at most, and owes no profit from that sale (4.4.1); a reclassified company has three months to rectify, once a year, trading staying permitted meanwhile (4.4.2) |
| B7 activities | conventional finance; alcohol and intoxicants (the whole chain); pork and non-halal food; entertainment (casinos, gambling, cinema, **music**, pornography, hotels); tobacco and cannabis; **weapons, arms and defence manufacturing**. Test: **≤ 5% of total revenue**. The list is stated to be not exhaustive: an open term, interim per §C5 (4.3.1) | alcohol; tobacco and recreational cannabis; pork; conventional financial services (insurance and lease financing included); **defence and weapons, defence electronics and space equipment included**; gambling; **music**; cinema and television; adult entertainment; advertising in television, newspapers and billboards; gold and silver hedging; food not slaughtered by Islamic or monotheistic rules. Test: a cumulative revenue share **above 5% of total revenue fails** (4.3.1); an Islamic financial institution's financial-services revenue is not prohibited revenue, and such an institution is not subject to the business or financial screens at all, B1-B3 included (4.4, last bullet); "Islamic Financial Institutions" is defined in neither text: open, `FTSEIR-Q2` (below). REITs: a branch of their own (below) | conventional banking and lending; conventional insurance; gambling; liquor; pork; non-halal food and drink (food without halal certification included); tobacco and e-cigarettes; dividends from non-compliant investments; non-compliant entertainment; share trading; stockbroking; cinema; rent from non-compliant activities; others the SAC deems non-compliant (an open term). One test since the 2025 resolutions: **< 5%**. Plus a qualitative public-perception test: an open term, `SCMY-Q2`, interim per §C5 | core objectives and principal activity: interest-based finance; conventional insurance and investment; deferred trade in gold, silver or currency; pork; liquor; non-medical narcotics; tobacco; gambling; weapons "against law of the land" (an open term, `DFM-Q2`, interim per §C5); hotels dealing in prohibited services; environmental harm; and others (2.2.1-2.2.20, non-exhaustive) |
| B8 counterparty | — | — | — | — |
| B9 conduct | not stated for an investor (the board opinion bars bonds and interest-bearing accounts for the index's own sponsor) | share class: no fixed-income preferred shares, no trust units (4.4) | — | no short sale; no preference shares; no margin on interest-based loans; **no lending or leasing of shares**; no pledging for interest-based loans (8.1) |
| B10 receivables + cash | accounts receivable and cash **< 50% of total assets** (4.3.2 C) | — (none in v1.7) | — | — |
| Data basis | quarterly (March, June, September, December), on data at the close of the Monday four weeks before the review's effective date (5.2) | quarterly (March, June, September, December), on data at the close of the Monday four weeks before the review's effective date (5.1, 5.2); the three Russell IdealRatings indices half-yearly, June and December (5.1.1) | not stated on the page: an open term, `SCMY-Q1` (which statements, and when); interim: the latest annual audited statements | the latest audited statements; unaudited ones are not used (3.5.1.1) |

- **`ftse-yasaar`.** The current Ground Rules say "less than" on B2, as the board opinion itself does on B1; the opinion
  says "should not exceed" on B2. The package carries the Ground Rules' `<` and records the opinion's wording beside it,
  as a difference of wording between its two documents (core §3.5 (1); §5 (1) here).
- **`ftse-idealratings`.** The repo's determinations read this series from a March 2026 guide [R-det § Index
  methodologies]; v1.7 is the later edition, and its B1, B2 and B9 match that reading. **Both texts were read again in
  full** on 2026-11-15: the Ground Rules, v1.7 unchanged [FTSEIR-GR][ftseir-gr] F, and that guide, *FTSE IdealRatings
  Islamic Indices Screening* v1.4, March 2026 [FTSEIR-GUIDE][ftseir-guide] F, the provider's statement of its criteria for
  equities and for REITs; `edition: 2026-07+guide-2026-03`. Neither names a Shariah authority: *"IdealRatings is
  responsible for ascertaining the Shariah compliance of constituents"* (GR 2.3). What the re-read changed in the column
  above: two terms the texts leave undefined are open, so the set has open terms after all (prefix
  `FTSEIR`): **`FTSEIR-Q1`**, B3's "total income" (interim: total revenue, and total revenue plus other income, interest
  included, decided only where both agree), and **`FTSEIR-Q2`**, "Islamic Financial Institutions" (interim, by caution,
  since the exemption lifts every screen: exempt only where the company's own annual report carries a Shariah supervisory
  board's report on all its operations; otherwise screened like any company); B5 stays `N/A·NOT SOURCED` for a holder,
  with GR 1.7's note that IdealRatings computes the non-compliant share of the index's distributed dividends, unpublished
  and without a formula, which a fund tracking the index may report (a certified fund's figure, q.12(a)'s path); B6 is
  stated, no buffer, a constituent that stops meeting rule 4.2 removed at the next quarterly Shariah review (6.2.2), what
  a sale owes `N/A·NOT SOURCED`; the data basis gains its date, data at the close of the Monday four weeks before the
  review's effective date (5.1, 5.2), with the three Russell IdealRatings indices reviewed half-yearly, in June and
  December (5.1.1); and B7 records, as a difference of wording between the two documents, that the guide's tobacco line
  (2.1.2) omits recreational cannabis, which the later Ground Rules name. FTSE Russell's *FR IdealRatings Islamic Indices*
  methodology, which shares this set's screening provider, is a set of its own, `fr-idealratings` (below): a different
  screen on every financial block.
- **`ftse-idealratings`' REIT branch (NEW).** The guide screens a REIT by its tenants and its assets' value,
  not by the equity rules (its §3), so the package holds two rule sets, `equity` and `reit`, chosen by the issuer's REIT
  status as its filing states it (NEW manifest field `applies_to`, core §2.2). Until the field is built, a REIT under
  `ftse-idealratings` is reported unscreened (the rule: core §3.3) on the blocks where the two rule sets differ (B1, B2, B3, B7, B10), never
  screened on the equity rules.

  | Block | REIT rule (guide v1.4, §3) |
  |---|---|
  | B1 | interest-bearing debt **≤ 33% of the assets' market value**, as independently valued and reported; book value where no market value is available or market value is below book; for US, Canadian and Japanese REITs, enterprise value instead: the trailing 12-month average market value of common shares + preferred equity + liabilities + minority interest − cash (3.2.1) |
  | B2, B10 | — (no cash or receivables test for a REIT) |
  | B3 | two tests: income from non-compliant tenants' activities **≤ 5% of the REIT's total income**; interest income from conventional investments **≤ 5% of its net income** (3.1) |
  | B7 (tenants) | alcoholic beverages; tobacco (no cannabis named); pork; conventional financial services; military aerospace and weapons of mass destruction (nuclear, chemical, biological, or components), narrower than the equity list's defence line; gambling; music, with cinema, children's, cultural and sports production excepted; adult entertainment; and, beyond the equity list, embryonic stem-cell operations, intended abortion, donation-based fertility and surrogacy (3.1.1-3.1.10) |
  | B9 | no fixed-income preferred shares (3.2.2) |
- **`sc-malaysia-sac`.** The SC's older FAQ [SC-FAQ][sc-faq] F describes the 2013 revision (benchmarks of 5%, 10%, 20% and
  25%, then 5% and 20%); both are superseded, and the package cites the page and the 2025 resolution only.
- **`dfm-shares`, and row 5b.** DFM's own text states the lessor's deferred-rent rule (9.6.3.4) and the
  deferred-sale-price rule (9.6.3.1) that `topic-rulings` carries for DIC under P4. Under the core's §3.6 rule (a
  world-only ruling a set's own text states moves into that set's package, cited to that text; a ruling no set states
  stays in `topic-rulings`, `authority: template`), they are DFM's own values, born in `dfm-shares` and cited to its
  clauses; `topic-rulings` keeps the P4 ruling for DIC, whose texts leave those lines open (§5 (3)). The other world-only
  rulings have not yet been checked against every set's text; each moves when a set's text is found to state it.
- **Dropped: STOXX's Islamic indices.** The publisher's March 2026 index guide logs their decommissioning in June 2016,
  and the factsheet's data stop at 2018-05-31 [STOXX-guide][stoxx-guide], [STOXX-FS][stoxx-fs] F: there is no current
  methodology to ship or to list.

### Two more sets, and two texts recorded inside others (NEW, OQ 5a, 5c)

Four more texts are read in full (2026-11-15; the source list, §8), under the same definition of complete as the four sets
above, each from its current edition: `fr-idealratings` at its series page's undated links; `ojk-des` under core
row 5d (i)(a), since a regulation is not issued in editions: OJK's own pages for POJK 8/2025 and PADK 40, read
2026-11-15, give each in force and name no instrument amending or repealing it [OJK-page][ojk-page],
[OJK-PADK40-page][ojk-padk40-page] F. Two
state a screen of their own and ship, `framework: religious`, `authority: publisher`; two are recorded inside other
packages, as what they are (`secp-sgr`'s notified levels ship since the search before launch:
[more-sets.md](more-sets.md#secp-sgr)). Indonesian is quoted where the package will cite it, with an
English rendering beside it; OJK's own English text is an unofficial translation, and the Indonesian prevails. *Tidak
melebihi* ("does not exceed") is `≤`.

| Block | **`ojk-des`**: Otoritas Jasa Keuangan (OJK), *POJK 8/2025* on the Sharia Securities List and the Foreign Sharia Securities List (enacted 2025-04-10, promulgated and in force 2025-04-25; it replaces POJK 35/POJK.04/2017), with its implementing rule PADK 40/PADK.04/2025 (enacted and in force 2025-12-11), which defines both ratios line by line; `edition: 2025-04+padk40-2025-12` [OJK-ID][ojk-id], [OJK-abs][ojk-abs], [OJK-FAQ][ojk-faq], [OJK-en][ojk-en], [OJK-PADK40][ojk-padk40] F | **`fr-idealratings`**: FTSE Russell, *FR IdealRatings Islamic Indices: Index Methodology* v1.1, March 2024, with its *Shariah mandate screening criteria* factsheet (as of April 2024), on AAOIFI's Shariah mandate; `edition: 2024-03` [FR-IR][fr-ir], [FR-IR-FS][fr-ir-fs] F |
|---|---|---|
| B1 debt | total interest-based debt ÷ total assets **≤ 45%**, current-period amounts, no averaging (Pasal 2(1) b 3 a): *"total utang berbasis bunga dibandingkan dengan total aset tidak melebihi 45%"* ("total interest-based debt compared with total assets does not exceed 45%"). It is to fall to **≤ 33%** in stages OJK sets, within 10 years of promulgation, so by 2035-04-25 at the latest (Pasal 2(2), Pasal 35); the stages are not stated (`OJK-Q1`), and OJK may set other ratios as the market warrants (Pasal 2(3)). Lines (PADK 40, Table 3 (1)), each net of its Sharia part: interest-bearing bank and non-bank loans, bonds **net of sukuk**, subordinated and **convertible** bonds, notes payable, **derivative liabilities at their XBRL value**, interest-bearing trade payables (supply-chain finance from conventional lenders among them), accrued interest, interest-bearing related-party and shareholder debt, a share-based liability that arises from restructuring interest-bearing debt (an ESOP's does not count); a finance lease in and an operating lease out, by substance (`OJK-Q3`) | interest-bearing debt ÷ the **preceding 12-month average** market cap **≤ 30%** ("should not exceed", 5.1.2); the 12 months' sampling and end date are open (`FRIR-Q1`); `islamic_financing` and `sukuk_issued` out; lessee leases an open line, counted by caution (T4), as DIC's are |
| B2 interest-bearing assets | **—** (`status: absent`): the regulation's ratios are a closed list of two, debt and income, and interest-bearing assets reach it only through their income, in B3 (Pasal 2(1) b 3). A stated absence, as DFM's B4 is, not an unread block | **all cash**, earning or not, **every deposit** (conventional and Islamic not split, so all count) and interest-bearing investments of any maturity (sukuk held out) ÷ the same 12-month average **≤ 30%** (5.1.2) |
| B3 income | interest income plus other non-halal income ÷ operating revenue plus other income (*pendapatan usaha dan pendapatan lain-lain*) **≤ 5%**, from 2026-04-25, one year after promulgation (Pasal 2(1) b 3 b, Pasal 34); ≤ 10% before, under POJK 35/2017 (*Penjelasan* I). Lines (PADK 40, Table 3 (2)-(3)): sales of food containing pork or blood, of alcoholic or intoxicating drink and of cigarette products; income from shares not on the list, from bonds (sukuk income out) and from non-Sharia funds and deposits; advertising and media income from conventional finance and from cigarette, liquor and pork clients; **revenue from customers whose business is not Sharia-compliant** (`OJK-Q4`); prohibited entertainment and venue rental; interest income, net of Sharia returns (`OJK-Q5`); dividends and equity-method profit from non-compliant entities; **gains on non-Sharia securities and derivatives**, fair-value and realised. Interest counted: yes. No majority test | revenue from the B7 activities plus interest income ÷ total income **≤ 5%** ("does not exceed"), total income **defined**: total revenue or sales plus operating and non-operating interest; one cumulative test with B7 (5.1.1). No majority test |
| B4 illiquid floor | — | — (the liquidity test is B10) |
| B5 purification | — in the regulation. Its fatwa basis (`dsn-mui-135`, below) obliges a Sharia-applying holder to have a cleansing mechanism, with no base, payer or formula: open, `OJK-Q7` | `N/A·NOT SOURCED`: no rule is stated. "Purification" appears only as the screening provider's service (3.1), and *"Detail on the Shariah screening is available from IdealRatings on request"* (1.2), not public |
| B6 drift | no buffer; a status changes at the next list (twice a year) or at once by an ad hoc announcement after an offering, a corporate action or new information (Pasal 8, 9); what a holder of a removed share owes: `N/A·NOT SOURCED` | no buffer stated; screened quarterly (3.3), new constituent lists effective at the end of April, July, October and January (7.2); what a sale owes: `N/A·NOT SOURCED` |
| B7 activities | gambling and gambling-like activity; usurious financial services (conventional banks and finance companies); trading risk with *gharar* or *maisir* (conventional insurance); producing, distributing, trading or providing goods or services haram in substance (alcoholic drinks, pork), haram for another reason as DSN-MUI determines, or damaging to morals (pornography); any other activity DSN-MUI determines (Pasal 3 and its *Penjelasan*); PADK 40's issuer form (Table 2) also asks about **cigarette products**. Test: an activity *"tercantum dalam anggaran dasar perusahaan terbuka dan telah dijalankan"* ("stated in the public company's articles and carried out"), neither a revenue share nor "core business" (`OJK-Q2`); incidental sales of pork, alcohol or cigarettes count in B3. Weapons and defence: not excluded; music: not named | adult entertainment; alcohol; cinema and broadcasting; conventional insurance; conventional financial services; **defence**; gambling; **hotels**; **music**; operating and non-operating interest income; pork; tobacco. Test: `revenue_share`, cumulative with B3, ≤ 5% of total income. Names only, with no definitions, introduced by "include the following" (`FRIR-Q2`) |
| B8 counterparty | — as a block: sales to buyers in a non-compliant business count inside B3 (PADK 40, Table 3 (2)) | — |
| B9 conduct | none stated for an investor: Pasal 2(1) b 2 binds the **issuer's** own transactions, which OJK's form does not test (`OJK-Q6`). For the investor, from the fatwa basis (below): common shares only, and no short selling, interest-based margin, insider trading, fake orders or hoarding | **every preferred share** is non-compliant: *"Preferred shares are considered to be non-compliant."* (5.1.3); margin, short selling and lending: — (an index text) |
| B10 receivables + cash | — | cash + deposits + receivables ÷ total assets **≤ 67%** (5.1.2) |
| B11 published list (optional) | OJK's own Sharia Securities List (*Daftar Efek Syariah*), announced on OJK's website (Pasal 8(3)), by law the reference for Indonesia's Sharia index publishers and Sharia fund managers (Pasal 10); it lists Indonesian-traded securities only, so the computed screen is the route for every other company | — |
| Data basis and timing | the issuer's periodic statements, current-period amounts: the 1 June list uses the prior year's annual statements, the 1 December list the current year's half-year statements (PADK 40 II.2 c and IV.1.c, *Penjelasan* to Table 3 (1); the auditor's opinion recorded). For a US filer the template's mapping, not an open term: the 10-K, and the second-quarter 10-Q (six months to date), the later of the two, never a Q1 or Q3 10-Q. Lists twice a year, effective 1 June and 1 December, plus ad hoc changes (Pasal 8(1)-(2), 9) | quarterly (3.3, 7.2); which statements, and as of when: open (`FRIR-Q3`) |
| Exceptions | the shares of a company whose articles state that its business and management follow Sharia principles (*Emiten Syariah*) are listed with no ratio test (Pasal 2(1) a); a US filer almost never has such articles, so the exception is sourced and will rarely fire | none: no Islamic-institution exemption, no REIT rule |

**Open terms (`OJK`, `FRIR`, NEW),** each with its interim:

| Term | What the text leaves undefined | Interim |
|---|---|---|
| `OJK-Q1` | B1's stages from 45% to 33% (only the end state and the deadline, 2035-04-25, are fixed; the abstract says *"Ketentuan lebih lanjut akan diatur dalam Surat Edaran Otoritas Jasa Keuangan"*, "further provisions will be set in an OJK circular", and none was found on 2026-11-15) | ≤ 45%, the value the regulation states as current, `revisable_if: OJK states a stage below 45%`, the cover checked at each read; the ≤ 33% reading printed beside it as information, as plain text (`OJK's scheduled ≤ 33%: would FAIL`), never as the verdict and never as a `DIFFERS` marker, which names another set (core §2.4), so an operator sees which names the scheduled cut would remove |
| `OJK-Q2` | B7's test: an activity "stated in the articles and carried out", which a US charter ("any lawful business") cannot settle | §C5's two readings: (a) fails where a reported segment or a described line of business is in an excluded activity; (b) fails only where that activity is the largest segment; decided only where both agree. Revenue from such an activity below that line goes to B3 either way |
| `OJK-Q3` | leases "by substance": PADK 40's finance-lease examples (vehicles, heavy equipment, machinery, leases from conventional institutions) are broader than an accounting class | `finance_lease` in and `operating_lease` out, on the filing's own classification; `lease_unspecified` an open line, counted by caution (T4) |
| `OJK-Q4` | revenue from non-compliant customers (B3), which filings rarely split | count what the filing discloses (named major customers, segment revenue from financial-services clients); where it discloses nothing, the line prints `OPEN`, never zero without saying so |
| `OJK-Q5` | an interest-income deduction PADK 40 names and does not define | no deduction: all interest income counts (caution) |
| `OJK-Q6` | the issuer-transaction condition (Pasal 2(1) b 2: fake orders, sales without delivery, selling what one does not own, insider trading, interest-based margin, hoarding, bribery, deceit), for which OJK's own form has no field | a note, never a value (as FCNA's qualitative line is), not tested from filings |
| `OJK-Q7` | purification, from the fatwa basis: no base, payer or formula | print "purification required (DSN-MUI 135)", the amount computed as dividends × the company's own B3 share and labelled `interim`, the set's own measure (core §3.7: B5 is never filled from another set); gains `OPEN` |
| `FRIR-Q1` | the 12-month average market cap (B1, B2): daily or month-end values, and the date the "preceding" 12 months end on | computed on daily and on month-end values over the 12 months ending at the run's price date, decided only where both agree |
| `FRIR-Q2` | each B7 name's scope (does "Defense" reach non-weapon defence electronics; is every hotel's revenue counted; what "Broadcasting" covers), and whether "include the following" closes the list | each name mapped to the closest activity id; where the vocabulary splits a name (Defense into the weapons ids and `act_defence_non_weapon`; Hotels into all revenue and prohibited services only), both readings, decided only where both agree, as `USCCB-Q1`'s interim; a revenue line the vocabulary marks non-compliant under no listed name treated per §C5, as `ftse-yasaar`'s non-exhaustive list is |
| `FRIR-Q3` | the data basis: which statements, and as of when | the latest statements filed at the screening date (quarterly where filed, else annual), the same statements for every numerator and for total assets, with E-ids |

- **`ojk-des`: applying it to a US filer is the regulation's own route.** The Sharia Securities List covers securities
  traded in Indonesia only (Pasal 1 angka 4). For a company listed abroad the same regulation provides a Foreign Sharia
  Securities List, which only an OJK-approved party, a *PPDES* (*Pihak Penerbit Daftar Efek Syariah*), may issue
  (Pasal 12(1)): a legal entity domiciled in Indonesia, with a Sharia supervisory board holding
  OJK's Sharia capital-market licence (Pasal 19). It compiles the list either by reference to the lists of foreign
  regulators, index providers or others, each with a Sharia board and at least an activity screen, an interest-based
  debt ratio and a non-halal income ratio (Pasal 14-15; the elucidation of Pasal 14 letter a names the Securities Commission Malaysia, DJIM, FTSE
  and MSCI as examples), or by self-selection: *"saham syariah diseleksi berdasarkan kriteria sebagaimana dimaksud dalam
  Pasal 2 huruf b"* ("Sharia shares selected on the criteria of Article 2 letter b", Pasal 16). The package applies Pasal
  2(1) b, the screen above, as that self-selection does. Pasal 15's minimum is met by every enableable set. Its debt test
  is over total assets, so it is one of the sets whose debt test the balance sheet decides (core row 13n).
- **`dsn-mui-135` is recorded inside `ojk-des`, not shipped as a set.** DSN-MUI's *Fatwa 135/DSN-MUI/V/2020 tentang
  Saham* (enacted 2020-05-20, *"Fatwa ini berlaku sejak tanggal ditetapkan"*, in force from that date) and *Fatwa
  40/DSN-MUI/X/2003* on the capital market were read in full from the Indonesia Stock Exchange's copies ([DSN-135][dsn-135],
  [DSN-40][dsn-40] F; the 2020 copy is a scan, its OCR checked against the spelled-out numbers). The regulation defines its
  Sharia principles by DSN-MUI's fatwas, *"sepanjang fatwa dimaksud tidak bertentangan dengan Peraturan Otoritas Jasa
  Keuangan"* ("insofar as the fatwa does not conflict with OJK regulation", Pasal 1 angka 2), and hands three of its
  activity classes to DSN-MUI's determinations (Pasal 3). Alone, the fatwa states debt ≤ 45% of total assets and
  non-halal income ≤ 10% of operating revenue plus other income (*"tidak lebih dari 10%"*), as a dispensation on the grounds of
  widespread hardship (*umum al-balwa*) and preponderance; a general activity clause (its list is Fatwa 40's); a holder's duty to cleanse with no base; and no data
  basis or review timing. So it is incomplete as a set, and on every ratio block equal to or looser than OJK's values in
  force (45% = 45%; 10% against 5%): a separate set would only pass more names on the same blocks. Under the core's §3.6
  rule for a ruling a set's own text states (the regulation's Pasal 1 angka 2 makes these fatwas part of its text), what
  it adds enters `ojk-des`'s package, cited to the fatwas: common shares only (*"tidak boleh dilakukan dalam jenis Saham
  Preferen"*, "may not be issued as preferred shares"; none with special rights, Fatwa 40, Pasal 4(2)); Fatwa 40's
  prohibited trades (Pasal 5(2): fake orders, short selling, insider trading, misleading information, interest-based
  margin, hoarding); the holder's duty to cleanse (`OJK-Q7`); and the fatwa's own ceilings, printed beside OJK's, never
  applied in their place. Fatwa 80/DSN-MUI/III/2011, to which Fatwa 135 refers for trading in the regular market, was
  not read. It is not a candidate either: a contributor who wants the fatwa's 10% as a set would need its own data basis
  and activity text.
- **SGR 2023 is recorded in `psx-meezan`'s cover; its notified levels ship as `secp-sgr`.** SECP's *Shariah Governance Regulations, 2023*
  (S.R.O. 1314(I)/2023, 2023-09-14, in force at once) were read in full with their forms and schedules [SECP][secp] F.
  They state a qualitative minimum, reg. 10(1)(a): *"The core business activities of the company shall not include
  Shariah non-permissible business activities"*, with an open list (conventional finance and insurance, interest-based
  lending, gambling, liquor, pork, non-halal food, non-compliant entertainment, tobacco) and a test on the memorandum of
  association; and no ratio of its own: the Commission notifies the levels (10(1)(b)), which S.R.O. 1348(I)/2023 of 2023-09-19 did
([more-sets.md](more-sets.md#secp-sgr)): *"the Commission shall notify the minimum acceptable quantitative tolerance levels and
  other conditions"* (10(1)(b)), the exchange recommending them for listed companies, adjudged on the latest audited or
  reviewed half-yearly or quarterly statements and reviewed at least every three years. Anyone but the issuer who
  declares a security Shariah-compliant needs a screening process SECP approves (reg. 11, 13(6), Form F): the notified
  levels or approved ones of its own; never excluding SECP-certified companies, modarabas, takaful operators or Islamic
  banks regulated by the State Bank (11(1)(b)); an initial list ranked or rated by level of compliance, vetted by a
  Shariah board, published with its basis and updated, with guidance on purification and disinvestment; and continuity
  rules. PSX's KMI method is one, *"approved by SECP in May 2024"* [SECP-PR-0226][secp-pr-0226] F. So the regulation is
  the approval frame: the cover records it, reg. 10(1)(a) as the minimum the approved method meets, and 11(1)(b)'s list
  as a sourced `exceptions` note, which almost never reaches a US filer. **Its May 2026 amendments are drafts:** the draft
  notification S.R.O. 802/2026(I), dated 29 April 2026 in its text, with comments invited within fourteen days of its
  placement on SECP's website [SECP-draft][secp-draft] F, its comparative statement [SECP-CS][secp-cs] F and a
  consultation paper dated 2026-05-11 [SECP-CP][secp-cp] F; no final notification was among the texts read. They change
  certification, Shariah boards, reporting, forms and fees, and leave Chapter IV, the screening criteria and process
  (reg. 10-11), as it is, so even if adopted they change no set's values.
- **`fr-idealratings` is its own set, not `ftse-idealratings` again.** The former Refinitiv series, renamed in LSEG's
  November 2023 rebranding (2.1), screened by IdealRatings each quarter over the FR Global Equity indices, its index
  decisions FTSE Russell's (9.1); its Shariah authority, AAOIFI's mandate, approved by three Shariah scholars the text
  names (5.1). Both documents are linked, undated, from the series' own page, *FR Ideal Ratings Shariah-compliant Islamic
  Indices* [FR-IR-PAGE][fr-ir-page] F, which links no other methodology, so the edition is current; the methodology is
  reviewed once a year (9.4.1). Against `ftse-idealratings` every financial block differs: B1 ≤ 30% of a 12-month
  average market cap, against ≤ 33% of the larger of a 24-month average and total assets; B2 all cash, deposits and
  interest-bearing investments at 30%, against cash and short-term securities at 33%; B3's total income defined here, not
  there; B7 (hotels and conventional insurance named here; advertising, gold and silver hedging, non-Islamic slaughter
  and cannabis there); B9 (every preferred share here; fixed-income ones and trust units there); a 67% liquidity ceiling
  only here; Islamic institutions screened here and exempt there; no REIT rule here. They share a screening provider and
  an index group, and nothing a verdict turns on. Nor does it restate `aaoifi-ss21`: B3 is the same (≤ 5% of total
  income), and nothing else is (AAOIFI averages nothing, counts interest-taking deposits only, has the 3/19 tangible-asset
  floor rather than a 67% ceiling, a purification rule, and no activity list). No set already held uses a 12-month
  average or a 67% ceiling.
- **A relabel in the template's reference files** (core §3.3; §8.3 step 4). `REFERENCE/fcna_ruleset_2026-09-02.md`
  §2.2 heads a column "FTSE/IdealRatings Islamic", graded from the factsheet "as on April 2024" (30% on a 12-month
  average, 67%), with "IdealRatings 12" in its window notes and its question 1; and
  `REFERENCE/daruliftaa_determinations_2026-10-11.md`'s "Not carried over" item 3 reads that 30% as a dated FTSE
  IdealRatings value superseded by the March 2026 guide's 33%. The factsheet is FR IdealRatings', and its values are
  current for that series: two live series, not one series that moved. Step 4 relabels those lines as FR IdealRatings'.

### The launch count and the candidates (OQ 5a, 5c)

Screening sets only: overlays (`gpfg-ethics`, the ethical sets of §3.3a) are not screening sets, and `topic-rulings`
extends `dic-screen` and is not counted on its own. Every set below is read in full from its current edition and ships
`status: active` (the quality rule, the core's §3.3).

| # | Set | At launch |
|---|---|---|
| 1 | `dic-screen` | enableable; also what applies when nothing is chosen (row 3) |
| 2 | `fcna` | enableable |
| 3 | `aaoifi-ss21` | enableable |
| 4 | `psx-meezan` | enableable, labelled a T3 source of DIC's hierarchy; its B1 < 33% from the November 2026 re-composition, on PSX's notice (§2) |
| 5 | `msci-islamic-m` | enableable; its December 2025 edition shown current (§3) |
| 6 | `s-and-p-shariah` | enableable; read from its November 2026 edition (§3) |
| 7 | `djim` (NEW id) | enableable; read from its November 2026 edition (§3) |
| 8 | `ftse-yasaar` (NEW) | enableable |
| 9 | `ftse-idealratings` (NEW) | enableable; with its *Screening* guide v1.4 and the REIT branch |
| 10 | `sc-malaysia-sac` (NEW) | enableable |
| 11 | `dfm-shares` (NEW) | enableable |
| 12 | `fr-idealratings` (NEW) | enableable |
| 13 | `ojk-des` (NEW) | enableable, with `dsn-mui-135` recorded inside it |
| 14 | `tkbb-shares` (NEW) | enableable; a Shariah board's screen, market-wide (Türkiye's participation-finance sector standard); BIST's participation indices recorded inside it ([values](more-sets.md#tkbb-shares)) |
| 15 | `sec-srilanka` (NEW) | enableable; a regulator's screen, market-wide (Sri Lanka's national standard); the 2026-02 enclosure, current under 5d (i)(a); both readings of `SECLK-Q1` and `SECLK-Q14` computed ([values](more-sets.md#sec-srilanka)) |
| 16 | `cmda-maldives` (NEW) | enableable; a regulator's screen (Maldives); its publisher applies it to companies listed, or seeking a listing, on the Maldives exchange; 2013/R-55, current under 5d (i)(a) ([values](more-sets.md#cmda-maldives)) |
| 17 | `msx-shariah` (NEW) | enableable; an exchange's screen (Muscat); its publisher applies it to MSX-listed securities; IdealRatings on AAOIFI SS-21 ([values](more-sets.md#msx-shariah)) |
| 18 | `jo-iftaa-ase` (NEW) | enableable; a Shariah board's screen, market-wide (Jordan's national fatwa board); Resolution 271, current under 5d (i)(a) ([values](more-sets.md#jo-iftaa-ase)) |
| 19 | `bbi-sase` (NEW) | enableable; a Shariah board's screen for one exchange's list (Sarajevo); its publisher limits it to SASE-listed companies; prints its publisher's scope limit (`publisher_scope`) ([values](more-sets.md#bbi-sase)) |
| 20 | `nifty-tasis` (NEW) | enableable; an index publisher's screen on a Shariah advisor's norms, market-wide (India) ([values](more-sets.md#nifty-tasis)) |
| 21 | `solactive-world-shariah-select` (NEW) | enableable; an index publisher's screen for one index; no Shariah board named; a company it cannot evaluate takes the template's `OPEN` default ([values](more-sets.md#solactive-world-shariah-select)) |
| 22 | `iifa-oic` (NEW) | enableable; a Shariah board's screen: a fiqh academy's general rulings, for every market; the strictest set (B1-B3 none permitted, `revisable_if`); it will pass few companies ([values](more-sets.md#iifa-oic)) |
| 23 | `almaqased` (NEW) | enableable; a Shariah research centre's yearly screen; its publisher applies it to the Saudi market; the 2026 update, current by the centre's list of editions; graded pure or mixed ([values](more-sets.md#almaqased)) |
| 24 | `alrajhi-capital` (NEW) | enableable; a Shariah board's screen, market-wide: a brokerage's board (Saudi); the Arabic page, product control no. 6 for B5 ([values](more-sets.md#alrajhi-capital)) |
| 25 | `kib-shares` (NEW) | enableable; a Shariah board's screen: one bank's board, for its own investments (Kuwait); a thin configuration of AAOIFI SS-21 at 33%; the June 2024 edition (the `usccb-sri` test) ([values](more-sets.md#kib-shares)) |
| 26 | `cham-bank-shares` (NEW) | enableable; a Shariah board's screen: one Islamic bank's board, for its own investments (Syria); a thin configuration of held sets; `fcna`'s ratio values, `aaoifi-ss21`'s purification ([values](more-sets.md#cham-bank-shares)) |
| 27 | `bisb-bahrain` (NEW) | enableable; a Shariah board's screen: one Islamic bank's board, for its own dealing (Bahrain); a thin configuration of `aaoifi-ss21` ([values](more-sets.md#bisb-bahrain)) |
| 28 | `ratings-intelligence` (NEW) | enableable; a screening vendor's screen, market-wide (its own house screen); its own history (B3, 2025-01-16 to 2026-09-06) in its cover ([values](more-sets.md#ratings-intelligence)) |
| 29 | `musaffa` (NEW) | enableable; a screening vendor's screen, market-wide (its own reading of AAOIFI) ([values](more-sets.md#musaffa)) |
| 30 | `islamicly` (NEW) | enableable; a screening vendor's screen for its own platform; a thin configuration of `s-and-p-shariah` ([values](more-sets.md#islamicly)) |
| 31 | `edge-alamin` (NEW) | enableable; one fund's screen (Bangladesh); B2b and the IPO branch unscreened until core §8.3 step 4 builds them ([values](more-sets.md#edge-alamin)) |
| 32 | `albilad-capital` (NEW) | enableable; one fund manager's screen: its Shariah committee's controls, in two funds' terms (Saudi) ([values](more-sets.md#albilad-capital)) |
| 33 | `meethaq-oman` (NEW) | enableable; one fund's screen (Oman); decision 91/2024 in its cover (`MTHQ-Q14`) ([values](more-sets.md#meethaq-oman)) |
| 34 | `taurus-ethical` (NEW) | enableable; one fund's screen: Shariah and Jain principles together (India); labelled so at setup ([values](more-sets.md#taurus-ethical)) |
| 35 | `egx33-shariah` (NEW) | enableable; an exchange's screen for one index (Egypt); its publisher applies it to one index's pool of Egyptian listings; the August 2026 edition, English and Arabic ([values](more-sets.md#egx33-shariah)) |
| 36 | `darulifta-deoband` (NEW) | enableable; a Shariah board's screen: a seminary's Darul Ifta answers, for any listed company (India); derived from the Darul Ifta's answers; values in the tool's words (its Terms of Use) ([values](more-sets.md#darulifta-deoband)) |
| 37 | `saturna-amana` (NEW) | enableable; one fund manager's screen: a US fund adviser's house screen for one fund family; labelled so at setup ([values](more-sets.md#saturna-amana)) |
| 38 | `hfc-palestine` (NEW) | enableable; a Shariah board's screen: a national fatwa council's general rulings (Palestine); B1-B3 none permitted (the 30%/5% tolerance rejected by name), shown current by the Council's own archive ([values](more-sets.md#hfc-palestine)) |
| 39 | `secp-sgr` (NEW) | enableable; a regulator's screen (Pakistan); its publisher's scope: a claim, under Pakistan's Companies Act, that listed shares are Shariah-compliant; S.R.O. 1348(I)/2023, shown current by SECP's Notifications list (5d (i)(a)), whose one row listed by number only ("SRO1351(1)2023 dated 22-09-2023"), S.R.O. 1351(I)/2023, read 2026-11-16, is on company-law powers, not Shariah screening; never a screener's certified list ([values](more-sets.md#secp-sgr)) |
| 40 | `snb-capital` (NEW) | enableable; one fund manager's screen: its Shariah committee's controls (Saudi) ([values](more-sets.md#snb-capital)) |
| 41 | `riyad-capital` (NEW) | enableable; one fund manager's screen: its Shariah committee's standards (Saudi) ([values](more-sets.md#riyad-capital)) |
| 42 | `alinma-investment` (NEW) | enableable; one fund manager's screen, thin: its committee's most prominent rulings (Saudi) ([values](more-sets.md#alinma-investment)) |
| 43 | `derayah-saudi-equity` (NEW) | enableable; one fund's screen (Saudi) ([values](more-sets.md#derayah-saudi-equity)) |
| 44 | `derayah-opportunistic` (NEW) | enableable; one fund's screen (Saudi) ([values](more-sets.md#derayah-opportunistic)) |
| 45 | `pex-alquds-islamic` (NEW) | enableable; a regulator's screen for one exchange's index (Palestine); its publisher's scope: companies listed on the Palestine Exchange; PCMA decision No. (1) shown current under 5d (i)(a) ([values](more-sets.md#pex-alquds-islamic)) |
| 46 | `bse500-shariah` (NEW) | enableable; an index publisher's screen for one index (India); its list supplied by a Shariah consultancy ([values](more-sets.md#bse500-shariah)) |
| 47 | `askimam` (NEW) | enableable; a Shariah board's screen: a Darul Iftaa's standing answer, market-wide (South Africa); its 2020-09-10 answer shown current by the Darul Iftaa's own list of answers (5d (i)(a)); values in the tool's words ([values](more-sets.md#askimam)) |

**The launch holds 47 screening sets, all 47 enableable, each `status: active`.** The overlay `gpfg-ethics` ships
too, complete, `status: active` with `publisher_state: revocations-only` (§3), and is not counted. Row 5a ships every
published set read in full from its current edition. The catalogue has no size limit (5c (ii)(a), core §7.1), so all 47
ship. The search below ran on 2026-11-15; a candidate joins the count once its read is done, through a `new-info` PR
(core §5). Rows 14-47's values, one section each: [more-sets.md](more-sets.md).

**The candidates, the texts recorded as not sets, and the finds not reached (OQ 5c).** A candidate is listed, never
shipped, until its full current text is read (§5's set row); `module_check.py` accepts no status but `active`.
`dsn-mui-135` is recorded inside `ojk-des` (above), not a set of its own; `secp-sgr`, the regulator's notified levels, is
a set of its own and ships ([more-sets.md](more-sets.md#secp-sgr); launch row 39). The table holds every find of the search before launch that does not
ship: six candidates and one committee's unpublished criteria, each with the read that would ship it; thirteen texts
read in full and recorded as not sets; eight places with no screen of their own; and two finds not reached, each with
the URL tried. A challenge page, CAPTCHA, login or bot wall stays not reached, in a browser too; nothing was worked
around.

| Lead | Now | Publisher and text | URL tried | What would change it |
|---|---|---|---|---|
| `alhilal-sa` | candidate | Al-Hilal Shariah Advisors, an SECP-licensed Shariah advisor, its Shariah Supervisory Council: the second screening process the regulator approved (2026-03-10). Its posted December 2024 criteria were read in full: the regulator's notified levels (`secp-sgr`) with a purification rule of its own | https://alhilalsa.com/shariah-advisory/equity-investment-screening/; https://alhilalsa.com/wp-content/uploads/2025/05/AHSA-Shariah-Compliance-Screening-Report-December-2024.pdf; [SECP-PR-0310][secp-pr-0310] | its approved methodology read in full (ratios, continuity rules, compliance mechanism, purification guidance, relaxation rule) at an Al-Hilal link that names no edition, or with its own list of editions; posted nowhere the search reached. On the notified levels it would be a configuration of `secp-sgr` |
| `azzad-halal` | candidate | Azzad Asset Management's Shariah Advisory Board, *Ethical and Shariah Investment Guidelines*: the only edition on Azzad's server is August 2020, linked from no page; its live Halal Investing page and calculator contradict it on B2, B4, B5 and B10 | https://azzadasset.com/wp-content/uploads/2020/08/Azzad-Asset-Management_Ethical-and-Shariah-Investment-Guidelines_8-2020.pdf; https://azzadasset.com/shariah-compliance-and-governance/; https://azzadasset.com/halal-investing/ | an Azzad page linking the Guidelines it applies today, a later edition posted, or a Shariah auditor's text naming the edition it verified; the column is then re-derived from that text |
| `ifa-india` | candidate | Islamic Fiqh Academy (India), its seminars' resolutions (1994, 1996, 2023): B1 a tolerance with no ratio; B2 and B3 `N/A·NOT SOURCED` | https://www.ifa-india.org/ur/pdfs/pdf-20260807114703.pdf (the notice of its November 2026 seminar) | that seminar's resolutions posted and read for any ruling on shares; a second read of the Urdu of the 32nd seminar's resolution 6 and the 9th seminar's clauses 3-8; and a choice on a set whose B1 is a tolerance with no ratio |
| `banuri-darulifta` | candidate | Darul Ifta, Jamia Uloom-ul-Islamia Banuri Town (Karachi): its answers on buying shares carry two lines, zero tolerance and predominance (core §3.2) | [BNR-1967][bnr-1967], [BNR-1599][bnr-1599] | a fatwa after 2025-05-17 saying which test governs, read in full and shown current by its own lists; or a determination of which line governs, both fatwas cited. Its notice against republication means a package carries values in the tool's words |
| `pse-shariah` | candidate, likely withdrawn | Philippine Stock Exchange, *Guidelines on Screening of Securities for Shariah Compliance*, April 2020 (IdealRatings on AAOIFI SS-21), read in full from an archived copy: debt, and interest-bearing deposits or investments, each ≤ 30% of the 12-month trailing average market cap; prohibited revenue ≤ 5%, denominator unstated; a primary-business test | https://www.pse.com.ph/downloads_/pse-guidelines-on-screening-of-securities-for-shariah-compliance-pdf-format/ (its file answers 404, as do PSE's Shariah list circulars) | PSE serving the guidelines, or a successor, at a PSE link again, with a list or notice after 2025-07-04 showing the screen in force; a PSE notice of discontinuance makes it not a set |
| `isra-bloomberg` | candidate | ISRA with Bloomberg, a 2017 journal paper on their Shari'ah stock screen: B1-B3 at ≤ 33% or ≤ 5% of a 24-month average market cap (total assets as fallback), B5 and B6, no activity list | https://www.emerald.com/ijif/article/9/1/27/135594/ISRA-Bloomberg-Shari-ah-stock-screening-and-income | a current Bloomberg or ISRA text stating the whole screen, B7's list included, at the publisher's own undated link or with its list of editions; never the paper alone. Bloomberg's pages answered 403 or a robot check, and its terminal text needs a login (not reached) |
| PINAC's criteria | candidate (inside `pencom-fund-vi`) | the Pension Industry Non-Interest Advisory Committee's screening criteria for Nigeria's pension Fund VI, to which the National Pension Commission delegates the screen; not published | https://www.pencom.gov.ng/wp-content/uploads/2023/07/REVISED-FRAMEWORK-FOR-THE-ESTBALISHMENT-OF-PINAC-JULY-2023.pdf | a PenCom or PenOp publication of the criteria, stating B1-B3, read in full and shown current; PenOp's site (www.penop.org.ng) did not resolve |
| `qe-alrayan` | not a set | Qatar Stock Exchange, *QE Al Rayan Islamic Index* methodology v2.5 (January 2025): an index over a bank Shari'a board's fatwa list, with no published ratios or activity list | https://www.qe.com.qa/methodologies | the board publishing its method |
| `ngx-lotus` | not a set | Nigerian Exchange, NGX Lotus Islamic Index: over a fund manager's unpublished methodology; the 2012 brochure names B1-B3 without values, and a 2020 rule change shows it out of date | https://doclib.ngxgroup.com/investors-site/becoming-an-investor/FAQs/Overview%20of%20the%20NSE%20Lotus%20Islamic%20Index%20(NSE%20LII).pdf; https://ngxgroup.com/exchange/data/indices/ (its panel links no methodology) | a published, current methodology |
| `nasdaq-sharia` | not a set (dropped, as STOXX) | the Edbiz-NASDAQ OMX Sharia Index Family: no longer among its publisher's indexes; its 2012 overview restates SS-21's ratios, with an activity list of its own | https://indexes.nasdaqomx.com/docs/Sharia_Overview.pdf; https://indexes.nasdaq.com/Index/ExportDirectory | none: no current text |
| `zoya` | not a set | Zoya, a retail app: it applies held sets' values (`aaoifi-ss21` by default) as its own reading; its 2023 variation of AAOIFI is unpublished | https://help.zoya.finance/en/articles/4189798-how-does-zoya-screen-stocks-for-shariah-compliance | a published screen of its own |
| `pencom-fund-vi` | not a set | National Pension Commission (Nigeria): the frame for pension Fund VI, the screen delegated to PINAC (above) | https://www.pencom.gov.ng/wp-content/uploads/2025/09/The-Revised-Regulation-on-Investment-of-Pension-Fund-Assets.pdf | PINAC's criteria (above) |
| `qmdb-kazakhstan` | not a set | QMDB Council of Scholars (Kazakhstan), fatwa of 2022-06-20 on buying shares: it reports two views on a mixed company, rules on neither, and points to Islamic indexes | https://www.muftyat.kz/kk/qa/fetvy/2022-06-20/39823-birzhada-aktsiia-satyp-aluga-bola-ma/ | a QMDB fatwa on investment that rules on the ratios (its Islamic Finance Sector, opened 2026-01-14, drafts fatwas) |
| `dse-dses` | not a set | Dhaka Stock Exchange, DSEX Shariah Index brochure: it defers to S&P Shariah's methodology at its 2014 values; DSE's index page now names an asset manager's Shariah board, by no published method | https://www.dse.com.bd/api/pageDocuments/file/DSES-1.pdf; https://www.dse.com.bd/indices/DSES | a current DSES methodology stating B1-B3 and B7 |
| `cse-csi` | not a set | Chittagong Stock Exchange, CSE Shariah Index: eligibility, review cycle and constituents, no screen; its 2018 criteria page answers 404 | https://www.cse.com.bd/market/sectorindexdata; https://www.cse.com.bd/downloads/CSE_Indices.pdf | the exchange or its adviser publishing the criteria |
| `saudi-exchange-tasi-islamic` | not a set | Saudi Exchange: its 2024 *Indices Methodology* (Arabic and English) omits the TASI Islamic index and states no screen, and its index pages name none; whether the index still runs was not established | https://www.saudiexchange.sa/wps/portal/saudiexchange/rules-guidance/indices/index-calculation-methodology?locale=en | a published screen |
| `dse-dix` | not a set (recorded in `cham-bank-shares`) | Damascus Securities Exchange, its Islamic index: AAOIFI SS-21 §3/4/1-3/4/5 and a trading-volume floor, `cham-bank-shares`' screen on every block a verdict turns on | https://dse.sy/marketindex/indexes_sample | none: recorded in that set's B11 |
| `bse-tasis` | not a set (discontinued) | BSE TASIS Shariah 50: no longer among BSE Index Services' indices (its index list of 2026-11-12); its screen would be TASIS's norms (`nifty-tasis`) | https://www.bseindices.com/Downloads/Index_Master_Data.pdf; http://www.tasis.in/BSE-TASIS.pdf (404) | none |
| `ahlesunnat` | not a set | Darul Ifta Ahlesunnat (Dawat-e-Islami): a categorical prohibition (Lar-9061, 2019-09-19; FAM-1260, 2026-07-11), with no company test | https://www.fatwaqa.com/ur/fatawa/khareed-o-farokht/shares-ke-karobar-ka-hukum-9061; https://www.fatwaqa.com/ur/fatawa/khareed-o-farokht/stock-exchange-mein-investment-ka-shari-hukum | none |
| `mfc-thai` | not a set | MFC Asset Management (Thailand): its Islamic funds select from FTSE SET Shariah and restate its criteria (`ftse-yasaar`) | https://documents.mfcfund.com/Website/FundFiles/Prospectus/pros_M-IslamicEQMF.pdf | none |
| Bahrain Bourse, BIX | no screen published | no criteria on the index page or in 96 and 99 legal documents; a 2015 press item names the bourse's Sharia committee (a gap) | https://bahrainbourse.com/ar/Quotes%20and%20Market/Indices/bahrain-index?mkey=BIX | the bourse publishing its committee's criteria |
| KFH Capital's equity funds | no screen published | the funds defer to their external Shariah audit office's list (a gap) | https://docs.kfhcapital.com.kw/funds/gcc-equities/article-of-association/2024-12-04_articles-of-association.pdf | that office publishing its criteria |
| Alizz Islamic (Oman) | no screen published | 17 product fatwas, none on shares | https://alizzislamic.om/the-bank/knowledge-centre/sharia-fatwa-certificates | none |
| Sohar Islamic (Oman) | no screen published | 5 fatwas, none on shares | https://www.soharislamic.om/fatwas | none |
| Iraq Stock Exchange | no screen published | a general index and sector indices only | http://www.isx-iq.net/isxportal/portal/sectorsDetails.html | none |
| Morningstar Indexes | no screen published | its document library of 17,444 documents names no Shariah, Sharia, Islamic or Halal index | https://indexes.morningstar.com/resources | none |
| Diyanet's High Board of Religious Affairs | no screen published | 385 decisions and 1,378 fatwas: conduct rulings only (Türkiye's screen is `tkbb-shares`) | https://kurul.diyanet.gov.tr/tr/kurul/kararlar | none |
| 27four (South Africa) | no screen published | two fact sheets state no screen; its global fund is benchmarked to MSCI World Islamic (held) | https://27four.com/fund-centre/ | none |
| `daruliftaa-leicester` | not reached | Darul Iftaa, Leicester: HTTP 522, an origin error, not a wall, at four tries | https://daruliftaa.com/business-trade/investing-in-the-stock-market/ | a retry when the server answers |
| `alifta-permanent-committee` | not reached | the Saudi Permanent Committee: the current site serves no fatwa text (no wall); by secondary quotes, a zero-tolerance general ruling like `iifa-oic` | https://www.alifta.gov.sa/ar/Fatawa-chapters | a retry when the publisher restores the archive |

**The search before launch (5c (iii); run 2026-11-15).** It covered four areas (index publishers and
data vendors; the Gulf and the wider Middle East and North Africa; South and Southeast Asia, and Africa; scholarly
institutions and fatwa bodies), from a draft lead list and each area's own searches, each find read from its
publisher's own pages (pages that render only in a browser included), every value taken from the publisher's own text. It found 34 sets read in full,
all of which ship (the launch table above; their values: [more-sets.md](more-sets.md)); 6 candidates and 2 finds not reached,
listed in the table above with the read or URL each needs; and 13 texts read in full that are not sets, recorded there
too. Where it found nothing of a publisher's own (gaps, not absences; a contributor reopens any of them through §5's
set row, with the publisher's text):
- *Index publishers and data vendors:* Morningstar (above), the Russell-Jadwa series (launch news only, taken as
  defunct), Wilshire, Euronext, LSEG (it names IdealRatings for its indices), Indxx and Magni (S&P constituents),
  MarketVector, Hang Seng (a fund tracking a DJIM index); FTSE's regional Shariah series (configurations of the held FTSE
  families, not opened); vendors and apps that publish no screen of their own (Finispia, HalalTerminal, Wahed,
  halalscreener, Halal Wallet, Islamic Finance Guru, Manzil, Wealthsimple, KraneShares; the Shariyah Review Bureau and
  Amanie Advisors offer services only); exchanges with no Shariah index or screen (Moscow, KASE, AIX, Tashkent).
- *The Gulf and the wider Middle East and North Africa:* the exchanges of Bahrain, Iraq and Casablanca (no criteria
  published; Casablanca's law awaits its implementing order), Qatar's and Damascus's indices (recorded above), and
  banks, brokers, fund managers and regulators in Kuwait, Bahrain, Qatar, the UAE, Oman, Saudi Arabia, Jordan,
  Palestine, Syria and Sudan with product fatwas or lists and no screen of their own; not reached: ADX, Boursa Kuwait,
  and the Tunis, Khartoum and Libya exchanges. About sixty Saudi fund managers on the regulator's fund list are not yet
  read.
- *South and Southeast Asia, and Africa:* India (ShariahCap publishes no norms of its own), Bangladesh (its regulator's
  Shariah council sets no standard), Sri Lanka's ACJU, Brunei (its regulator defers to each body's method), Singapore's
  MUIS, the Philippines' regulator (a sukuk framework), Thailand (managers follow FTSE SET Shariah), Malaysia's JAKIM and
  muftis (they defer to the SC's set), Indonesia's Muhammadiyah and NU; Nigeria's regulator (its rules defer to AAOIFI
  and the OIC Academy), Kenya, South Africa (Oasis lists its activities, not its ratios; Camissa's guidelines are on
  request), Mauritius, Morocco, Tanzania and the BRVM.
- *Scholarly institutions and fatwa bodies:* Darul Uloom Karachi, Jamia-tur-Rasheed (it defers to PSX's KMI), Darul
  Ifta Birmingham, Darul Iftaa Mahmudiyyah, Mufti Ebrahim Salejee's fatwa site (its latest answer disapproves of
  dealing in the stock market), the MWL Islamic Fiqh Council (only its 23rd session on its site), Islamweb, Kuwait's
  Awqaf, Egypt's Dar al-Ifta and Al-Azhar's Research Academy, the UAE Fatwa Council, AMJA, Bangladesh's Central Shariah
  Board, Brunei's State Mufti, the Jamiatul Ulama, Sistani's office, DUM RF, the Muslim Board of Uzbekistan, the Islamic
  Community in Bosnia and Herzegovina, and universities' centres; not reached: the ECFR and the Al Baraka Symposium.
- *Not yet searched:* Iran's, Iraq's, Libya's and Algeria's Shariah authorities; Sudan's Fiqh Academy; the Moroccan
  Conseil des Oulémas; other Gulf managers' fund terms; other Kenyan and South African Shariah managers, Indian advisors
  and Bangladeshi Shariah funds; Uganda, Ghana and Tunisia's exchange; other Deobandi seminaries' Darul Iftas; Russian
  and Kazakh boards beyond QMDB and DUM RF; the MWL Council's older resolutions.

Each set it ships has a row in the launch table and its values in more-sets.md. The ethical publisher set `msci-screened` is a candidate too:
its February 2026 edition is current ([MSCI Screened][msci-screened] F), but four of its screens and its unrated rule rest on MSCI's own assessments and its GHG step on its parent index, which a fork cannot measure; it is an overlay, under row 14b
([ethics-sets.md §3](ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)), not 5c.

## 4. DIC and FCNA on the same blocks, value by value (core §3.4)

This section maps two real sets onto the same blocks. DIC and FCNA are two published standards whose own texts the
public REFERENCE files already source and quote. PSX–Meezan (core §3.2, OQ 5a) is not used here. With only two sets nothing
nests (a nested policy needs three or more screening sets, core §3.7), so every "under `waterfall`" below is the flat
waterfall.

| Block | DIC | FCNA | Same? | When a user opts into both |
|---|---|---|---|---|
| B1 threshold | < 30% | < 30% | same | — |
| B1 denominator and window | market cap; spot **and** 36-month average, both must pass | "market value"; no window (an undefined term in that set) | **differs** | FCNA's package carries its window as `FCNA-Q1 OPEN`, with the template's interim: compute each candidate window, decided only where all agree; under `waterfall`, the open window falls through to the next set's (§3.7) |
| B1 numerator | hybrids at principal; finance leases unless genuine; IFRS 16 whole liability | "interest-bearing loans"; leases undefined | **differs** | each set's own numerator; the spread is printed |
| B2 numerator | every interest-bearing instrument, silent filing presumed earning; customer loans open (counted by caution) | "interest-bearing deposits" (narrow) | **differs** | as above |
| B3 | ≤ 5% of total revenue; interest income counts (179) | ≤ 5% of total revenue; "forbidden sales and interest" | **same**: both count interest, over total revenue | — |
| B4 floor and B4b par rule | ≥ 30% non-liquid; price > net liquid per share | — | **one side absent** | the floor applies under DIC only; written `fcna has no illiquid test` (q.9's absent-test line); under `waterfall`, B4 falls through to DIC whichever set is ranked first |
| B5 purification | dividends only; gains exempt; a fund held: by the fund's impermissible share | days held, unlawful revenue per share, regardless of dividends; a fund held: `N/A·NOT SOURCED` | **differs** | each set's amount is computed per position and printed with its set; which is owed is the operator's choice (OQ 4b, §3.7: no default; the tool computes and prints each amount, and the operator picks) |
| B6 | divest if it "continues to remain" non-compliant; at-purchase fail owes all realised profit | no buffer | **differs** | each set's rule, labelled; under `waterfall`, per field, so with FCNA first its buffer decides and DIC's at-purchase and drift-sale rules fill the fields FCNA does not state (§3.7) |
| B7 weapons | defence revenue alone never fails; offensive weapons are prohibited income; supply to oppressive regimes fails | weapons not excluded | **differs** | under `all`, DIC's rule binds; under `waterfall`, each B7 entry comes from the highest-ranked set that states it (a stated permission, such as DIC's on defence, counts), and the other's differing result is printed (`DIFFERS`, §3.7) |
| B9 | no short selling; interest given away; fractions allowed; margin, lender-side lending and share class open, each with a cautious interim | common shares only; spot only; no derivatives; no share lending or leasing | **differs** | under `all`, the union of prohibitions; under `waterfall`, each rule from the higher-ranked set that states it (OQ 4c) |
| Hierarchy | T1 DIC fatwas → T2 AAOIFI SS-21 and the two screeners DIC names → T3 the Deobandi/Hanafi lineage → T4 caution | T1 the Council fatwa → T2 what it cites (AAOIFI, which it describes but does not incorporate; IIFA and the Muslim World League's Fiqh Council for the default prohibition) → T3 `N/A·NOT SOURCED` → T4 caution [R-fcna §1.3; R-det intro] | **differs** | each set decides its own undefined terms with its own chain |

So FCNA is not "DIC with one override". Nine of the eleven rows differ on at least one field, or are absent on one side.
FCNA gets a package of its own, `fcna`, not an `extends: dic-screen@0.1.0`.

## 5. Worked examples (1)-(3) (core §3.5)

Each row is `criteria/evaluate.py`'s result under the set it names, tested by the step that builds that set (§8.3):
`dic-screen@0.1.0` and `fcna` at step 4; PSX–Meezan, MSCI, S&P Shariah, DJIM, `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares` and `ojk-des` (§3) at step 4 too,
since OQ 5a ships them, each read in full, and GPFG's at step 4b, where the overlay rule it needs is built; `+ topic-rulings` rows at step 9; example (4)'s
ethical rows at step 4b (NEW).

**(1) Interest-bearing assets: DIC's 30% against a 33% set.** In the repo's sources the 33% sets on this
block are:
- MSCI Islamic M-Series: ≤ 33.33% of the 36-month average market cap; the main series: ≤ 33.33% of **total assets**
  (entry and exit thresholds in §3.3) [MSCI][msci] F;
- PSX–Meezan: < 33% of **total assets**;
- FTSE–Yasaar: *"Cash and interest bearing items (liquid instruments like CDs) should not exceed 33.333% of total
  assets"* [FTSE-Y][ftsey] R. The board opinion says "should not exceed" (≤); `fcna_ruleset_2026-09-02.md` §2.2 reads it
  as `< 33.333%`. A package records both.
  The current Ground Rules (v4.6, February 2026), read in full, say "less than 33.333%" on B2 (4.3.2 B)
  [FTSEY-GR][ftsey-gr] F, as the opinion itself does on B1. So the publisher's two documents differ in wording on B2, and
  `ftse-yasaar` (§3) records both: it carries the Ground Rules' `<`, the publisher's own methodology text for the edition
  it pins, with the opinion's "should not exceed" beside it as a difference of wording (core §3.5 (1));
- `ftse-idealratings` (NEW): ≤ 33% of the larger of its 24-month average daily market cap and total assets, on
  cash and **short-term** interest-bearing securities (v1.7, 4.4) [FTSEIR-GR][ftseir-gr] F;
- `sc-malaysia-sac` (NEW): < 33% of **total assets**, on cash in **conventional** accounts and instruments only
  [SC-MY][sc-my] F.

DJIM and S&P Shariah are **not** 33% sets on this block: each reinstated its cash screen at < 30% from 2026-09-18 (DJIM
over a 24-month average, S&P Shariah over 36 months, §3). `fr-idealratings` is ≤ 30% of a 12-month average, and
`ojk-des` has no such test (B2 `—`). Nor is `dfm-shares` (≤ 30% of total assets, averaged over the period), shown below for the contrast.

*Invented* `EX-CO1` has spot market cap 1,000 and a 36-month average of month-end market caps 850; total assets 700;
interest-bearing deposits 100, plus T-bills and commercial paper 140 (240 interest-bearing); non-earning cash 60. For
the rows of `ftse-yasaar`, `ftse-idealratings`, `sc-malaysia-sac` and `dfm-shares` it gains three invented facts: a 24-month average of daily market caps of 880; all its cash and
instruments held in conventional accounts; and these balances held through the whole period.

| Set | Numerator | Denominator | Ratio | Rule | Verdict |
|---|---|---|---|---|---|
| DIC | 240 (non-earning cash out) | spot 1,000 / avg36 850 | 24.0% / 28.2% | < 30% on both | PASS |
| MSCI M-Series | 300 (all cash + interest-bearing securities) | avg36 850 | 35.3% | §3.3's B2: above both its entry and its stay threshold | FAIL |
| PSX–Meezan | 240 | total assets 700 | 34.3% | < 33% | FAIL |
| FCNA | 100 (deposits only) | market value, window undefined: both candidate windows computed, spot 1,000 and avg36 850 | 10.0% / 11.8% | < 30% | PASS (decided: every candidate window passes) |
| `ftse-yasaar` | 300 (all cash and interest-bearing items) | total assets 700 | 42.9% | < 33.333% | FAIL |
| `ftse-idealratings` | 300 (cash 60 and deposits 100; T-bills and commercial paper 140, all short-term) | the larger of avg24 daily 880 and total assets 700: 880 | 34.1% | ≤ 33% | FAIL |
| `sc-malaysia-sac` | 300 (all of it in conventional accounts and instruments) | total assets 700 | 42.9% | < 33% | FAIL |
| `dfm-shares` | 240 (interest-bearing deposits placed and debt instruments bought; non-earning cash out) | total assets 700, the period's average | 34.3% | ≤ 30% | FAIL |

The 33% sets fail a name the 30% set passes. They differ on the numerator (all cash, or only interest-bearing
items), the denominator (market cap, or total assets), the window (spot and average, or average only)
and the comparator (`<` or `≤`). The block schema stores all four, so the tool shows *why* the verdicts differ, not just
that they do. `dfm-shares`, a 30% set like DIC, fails what DIC passes: here the denominator decides, not the threshold.

**(2) The impermissible-income share.** Block B3 stores **classified revenue lines**, each with its E-id. A set decides
which classes count and over what denominator. A topic ruling fixes a classification; it never moves a threshold the
set's text states.

*Invented* `EX-CO2` has revenue 500, including music licensing 15 and
defence-electronics sales 40 (not weapons); interest income 6; late-payment penalties actually collected 1.

| Set | Counts | Denominator | Share | Verdict |
|---|---|---|---|---|
| DIC (`dic-screen@0.1.0`) | interest 6 (179); defence electronics not counted (§5: non-weapon); music 15 and penalties 1 are open terms, interim: each reading | total revenue 500 | 1.2% to 4.4% | PASS (decided: every reading passes) |
| DIC `+ topic-rulings` | as above, with music 15 counted (a revenue-classification ruling) and collected late charges 1 counted (the lease-receivables ruling) | total revenue 500 | 4.4% | PASS (≤ 5%) |
| MSCI M-Series | music 15 + defence 40 (sector exclusions) + interest 6 | total income 506 | 12.1% | FAIL (> 5%) |
| PSX–Meezan | interest 6 + penalties 1; music: an `OPEN` term (its list ends "etc."), interim: both readings | gross revenue + other income 506 | 1.4% / 4.3% | PASS (decided: both readings pass) |
| GPFG | — (its one share test is thermal coal's, for mining companies and power producers; its product list has neither music nor defence electronics) | — | — | not excluded on product |

Why the interest line matters: *invented* `EX-CO5` has revenue 100, impermissible sales 2 and interest income 4. Under
DIC and FCNA alike that is 6%, a FAIL under both. A package that left interest out would pass it at 2%, the lenient
reading chosen silently, which §3.7 forbids. `EX-CO5` is a §8.3 step-4 fixture.

**(3) A lease at fixed rent as a deferred sale.** This reasoning lives in the repo's **lessor lease-receivables**
determination. It governs **B2's numerator** and **B3's classification**, not the lessee's debt (B1). The lessee rule is
the separate determination §1/§1A.

DIC's text decides by the contract behind the increment, not its accounting label. Two not-ribā categories have the
same effect, and a loan is the contrast:
- lease rent is not ribā, even when priced as a rate ([1232][d1232], [1643][d1643]);
- a deferred sale price fixed at the contract is not ribā; a price that moves with time is ([715][d715], [1502][d1502]);
- a loan repaid with an increase is ribā, whatever it is called ([1270][d1270], [413][d413], [1043][d1043]).

The world-only ruling (P4, in `topic-rulings`): a lessor's net investment in sales-type or direct-financing
leases, or a seller's fixed-price instalment receivable, is **not** counted in B2 when (a) the company owns the asset it
leases or sells, (b) the rent or price is fixed and does not grow with time outstanding, and (c) it is not a loan in
lease form.

Its booked "interest income" is rent or price, not impermissible income (B3). It stays **liquid** in B4. Customer loans
and notes **are** counted. A line whose contract the filing does not show is counted by caution (T4).

*Invented* `EX-CO3` has spot market cap 1,000 and an average of 900. It holds a sales-type lease receivable 120 at fixed
rent on an asset it owns, customer loans 30 at a stated rate, and interest-bearing deposits 100.

| Set | B2 numerator | Ratio | Where the receivable goes |
|---|---|---|---|
| DIC (`dic-screen@0.1.0`) | receivable 120 + loans 30 + deposits 100 = 250: the lines are open, counted by caution | 25.0% spot / 27.8% avg | open; counted |
| DIC `+ topic-rulings` | loans 30 + deposits 100 = 130 | 13.0% spot / 14.4% avg | liquid in B4; its income is rent (B3) |
| PSX–Meezan | deposits 100; leases and loans receivable are not on its list | `OPEN` term | its B3 counts a late-payment penalty (F) |
| MSCI M-Series | cash and interest-bearing securities only | — | not cash or a security. Whether its accounts-receivables ratio (B10) takes a lease receivable is an `OPEN` term, interim: counted |
| FCNA | "interest-bearing deposits" | `OPEN` term | — |
| `dfm-shares` | loans 30 (loans advanced at interest, 9.6.2) + deposits 100 = 130; the lease receivable is a lessor's deferred rent and is not counted (9.6.3.4) | over total assets, which `EX-CO3` does not state: — | not counted, by DFM's own text, cited in `dfm-shares` and not in `topic-rulings` (row 5b, §3) |

The example's title folds the two not-ribā categories into one. The package keeps them as two rules with one
consequence, so that each can be revised on its own fatwa. `dfm-shares` shows the other path row 5b allows: where a
set's own text states the rule, the rule is that set's value, cited to its text, and `topic-rulings` is not needed for
it.


## 6. Two block value objects (core §3.6)

`schemas/block_value.schema.json` (NEW) types every block's fields, and gives every value a
`status: defined | open | absent | not_sourced`. An `open` value carries its `term_id` and `interim`; `absent` is the
`—` of §3.1; `not_sourced` is `N/A·NOT SOURCED`. Line ids come only from the vocabulary of §3.1.

One value object, DIC on B2 (step 3), then the `topic-rulings` value that fills its open lines (step 9):

```json
{"block": "B2", "set": "dic-screen@0.1.0", "status": "defined",
 "numerator_lines": ["deposits_interest_bearing", "government_securities", "commercial_paper",
  "debt_securities", "money_market_funds"],
 "excluded_lines": ["cash_non_earning", "equity_securities"],
 "open_lines": {"term_id": "DIC-Q<n>", "interim": "counted (T4)",
  "lines": ["loans_and_notes_receivable", "captive_finance_loans", "mixed_financing_receivables",
  "lessor_net_investment_fixed_rent", "fixed_price_instalment_receivable"]},
 "silent_filing_default": "interest_earning",
 "denominator": "market_cap", "windows": ["spot", "avg_36m_month_end"], "window_rule": "all_must_pass",
 "comparator": "<", "threshold": 0.30, "on_breach": "exclude",
 "decided_by": {"tier": "T1", "sources": ["DIC 1339", "DIC 634", "DIC 1043", "DIC 1590", "DIC 882"],
  "url": "https://daruliftaa.us/fatwa/1339/", "label": "VERIFIED texts; INFERRED application (one step)"},
 "silent_filing_decided_by": {"label": "factual default", "source": "determination §4"},
 "window_decided_by": {"tier": "T4", "source": "determination §2", "label": "FROM REPO"},
 "revisable_if": "DIC limits the test to bank deposits, excludes a named instrument, or rules on silent filings"}
{"block": "B2", "set": "topic-rulings@0.1.0", "extends": "dic-screen@0.1.0", "authority": "template", "fills": "DIC-Q<n>",
 "counted": ["loans_and_notes_receivable", "captive_finance_loans", "mixed_financing_receivables"],
 "not_counted": ["lessor_net_investment_fixed_rent", "fixed_price_instalment_receivable"],
 "decided_by": {"ruling": "lessor lease receivables", "sources": ["DIC 1232", "DIC 1643", "DIC 715", "DIC 1502", "DIC 1270"],
  "label": "INFERRED from DIC texts; mixed lines counted by caution (T4)"}}
```

## 7. One company under both policies, the multi-set mutants, and what the user sees (core §3.7)

**Policies nest (OQ 4a, chosen).** `all` (the intersection) is the default, and `waterfall` ranks sets, highest first;
NEW, a rank can be an intersection group and a group can hold a waterfall, to any depth.
The rules, stated in full once, are the core's
[§3.7](../DESIGN.md#37-two-or-more-opted-in-sets-what-the-tool-does-and-what-the-user-sees); this section holds their
examples, fixtures and mutants. The flat examples come first, unchanged: they are the nested rules' regression set and
keep their expected outputs byte for byte. The nested ones follow, under "Nested policies" below. Conduct follows the
policy at each level of a nested policy (4c, chosen).

**One company, both policies (a worked example, NEW).** *Invented* `EX-CO6`, with `fcna` and `dic-screen`
opted in: spot market cap 1,000 and a 36-month average of month-end market caps 900; total assets 800, of which 400 are
non-liquid; total liabilities 500, loans 150 of them; interest-bearing deposits 100, T-bills and commercial paper 220,
and trade receivables 80 that earn no interest; revenue 600, with interest income 6. Its liquid assets (400) are below
its total liabilities, so its net liquid assets per share are negative on both of DIC's readings (§3.2's B4), and any
price exceeds them. It passes every block not shown, in both sets.

| Block | `fcna` | `dic-screen` | Under `all` | Under `waterfall: fcna > dic-screen` |
|---|---|---|---|---|
| B1 debt | 150: 15.0% / 16.7% on both candidate windows (`FCNA-Q1`'s interim), < 30%: PASS | 150: 15.0% spot / 16.7% avg, < 30%: PASS | both pass | fcna's threshold and numerator; its window `FCNA-Q1` is open, so dic-screen's (both must pass): 15.0% / 16.7%, PASS |
| B2 interest-bearing assets | deposits only, 100: 10.0% / 11.1%, < 30%: PASS | every interest-bearing instrument, 320: 32.0% spot / 35.6% avg, not < 30%: FAIL | they split | fcna's numerator, with dic-screen's window for its open one: 10.0% / 11.1%, PASS. Printed: `DIFFERS·dic-screen:B2` (320 over 1,000 / 900 = 32.0% / 35.6%; both must be < 30%: FAIL) |
| B3 income | 6 of 600 = 1.0%, ≤ 5%: PASS | 1.0%, ≤ 5%: PASS | both pass | fcna decides: PASS |
| B4 illiquid floor | `fcna has no illiquid test` (`—`) | 50.0% non-liquid ≥ 30%, and price above net liquid assets per share on both readings: PASS | dic-screen's applies: PASS | falls through to dic-screen: PASS |
| **Combined** | | | **`SPLIT·dic-screen`**: a fail in it, so not buyable; if held, rule 1 | **`PASS`**, with the `DIFFERS` line in the report and in the ledger row's `Basis` |

`EX-CO4` (below) shows the fall-through cutting the other way: under `waterfall` it fails in either order. Ranked first,
DIC decides B4; ranked second, it still does, since FCNA has no illiquid test and B4 falls through to DIC's floor (25.0%
< 30%). And *invented* `EX-CO6b` is `EX-CO6` plus
defence-electronics sales of 60 (10.0% of revenue, no weapons), under `waterfall: fcna > dic-screen` with `OVERLAYS:
ethics-defence` at ≤ 5% *(op)*: neither ranked set excludes it (FCNA does not exclude weapons; DIC never fails defence
alone), so the ranked status is `PASS`; the overlay fails it (10.0% > 5%), so the combined status is
`SPLIT·ethics-defence`, not buyable.

**Tests: NEW mutants in `criteria/evaluate.py`'s self-test**, each caught (§8.3 steps 4 and 4b). The *invented*
variants of `EX-CO6` change only what is named; `EX-CO7` is NEW.

| Mutant | Its defect | Caught by |
|---|---|---|
| `waterfall-hides-differs` | a lower set's differing result is not printed | `EX-CO6`: the expected report and ledger row carry `DIFFERS·dic-screen:B2` |
| `waterfall-no-fallthrough` | a `—` field of the top set is not taken from the next set (left undecided, or passed) | `EX-CO6`: B4 must read dic-screen's PASS, with its basis; `EX-CO4` under `waterfall: fcna > dic-screen`: B4 must FAIL |
| `waterfall-open-term-kept` | an open term of the top set is decided by its own interim although a lower set has a value | `EX-CO6c`, loans 280 (28.0% spot, 31.1% average), under `fcna > dic-screen`: B1 must FAIL (dic-screen's window: both must pass), not `BORDERLINE` (`FCNA-Q1`'s interim: the windows disagree) |
| `waterfall-not-sourced-kept` | a `N/A·NOT SOURCED` field of the top set is met as its open term, with §C5's default interim | `EX-CO6d`, whose filing shows sales of defensive weapons to a state that a sourced finding names an oppressive regime (invented E-lines), under `fcna > dic-screen`: FCNA's B8 is `N/A·NOT SOURCED`, so dic-screen's decides and B8 must FAIL |
| `waterfall-block-unit` | a whole block falls through, or is kept, instead of each field | `EX-CO7`, a conventional insurer passing every ratio of both sets, under `dic-screen > fcna`: in the frozen test copy of `dic-screen` (`criteria/tests/sets/`) DIC's B7 names no `act_insurance_conventional` entry, so FCNA's decides and B7 must FAIL (the shipped `dic-screen` has had that entry since 2026-12-27 and fails the insurer itself); and `EX-CO6`'s B2 must PASS (a whole-block fall-through on FCNA's open window gives dic-screen's FAIL) |
| `differs-on-value` | a `DIFFERS` line is printed for a lower set in the same class | `EX-CO6e`, T-bills and commercial paper 100, not 220 (non-liquid assets 520), under `fcna > dic-screen`: dic-screen's own B2 is 200, 20.0% / 22.2%, PASS, the deciding 10.0% / 11.1% is PASS, so no `DIFFERS` line |
| `ranking-unchecked` | a ranking that is not exactly the screening sets is accepted | `waterfall: fcna` with `dic-screen` also on `SETS:`; `fcna > fcna`; `fcna > ethics-defence`: each must exit 2 |
| `overlay-dropped` | an overlay's exclusion is not applied, under a policy or with one set | `EX-CO6b`: the expected combined status is `SPLIT·ethics-defence`, not `PASS`; `EX-ETH1` under `dic-screen` alone: `SPLIT·ethics-defence` |

**What the user sees: one name under `all`.** *Invented* `EX-CO4`, with DIC and FCNA both opted in, has non-liquid
assets of 25% of total assets. It passes every other block in both sets.

| Output | What the user sees |
|---|---|
| **Run report** | a per-set verdict table, one column per set. Each cell carries the measured value with its `⟨CALC:E4/E5⟩` tag, the set's rule and its authority line: `B4: 25.0% non-liquid < 30% → FAIL (dic-screen, determination §7, T2/T4)` beside `B4: fcna has no illiquid test`. Below it: `COMBINED: SPLIT·dic-screen — not buyable under MULTI-SET POLICY: all`. Under `waterfall`, each `DIFFERS` line is printed below the table. |
| **Ledger** | a `screen_ledger.md` row under the NEW header `Ticker \| Wt % \| Combined \| dic-screen \| fcna \| Basis \| Screened \| Sets \| Sets at buy \| Policy at buy` (one column per opted-in set, overlays included), with per-block sub-tables: `Combined: SPLIT·dic-screen`; `Basis: fails dic-screen §7 floor (25.0% < 30%); fcna has no such test`; `Sets: dic-screen@0.1.0 + fcna@0.1.0`; `Policy at buy` filled at a buy (§3.6). Under `waterfall`, `Basis` carries each `DIFFERS` line. A pass under one set never washes into the other. |
| **Trade ticket** | no buy or add ticket is generated. If the name is held, rule 1 of "Acting on a combined status" applies, labelled with the set whose B6 it is: DIC 1103 for a drift case, under the current sets and policy; §8 only if it failed at purchase **under the sets, editions and policy in that lot's `Sets at buy` and `Policy at buy`** (§3.6). A sell ticket follows only that rule, through Lane 2. |
| **Digest** | one sentence: "EX-CO4 passes FCNA but fails DIC's illiquid-asset floor (25% against 30%); under your settings it is not buyable." |
| **Notification** | the weekly brief issue in the fork's own repo carries the default `summary` (§1.4): "1 name not buyable under your settings", with no name or amount; the sentence above is in the brief. |

Two more things the user sees. With a nested policy, a **policy tree** follows the per-set table (one row per node: rank
and group lines, each lead with its status, each filler with the fields it filled for which lead), then `COMBINED:` with
the policy in canonical form, and the report header carries the one-line summary (`EX-CO8` below). With no set chosen at
all, the report header reads "no set chosen: DIC applies (the default)" (row 3).

**What the tool never does:** route the disagreement to the user as homework, average the thresholds, or call either
policy a scholarly reconciliation: `all` is caution, and `waterfall` is the operator's own ranking. Each verdict says
which set produced it.

### Nested policies: fixtures, worked examples and mutants (NEW, OQ 4a, 4d (v))

The terms are the core's §3.7: a **lead** is a set reached from the top of the policy by entering every member of an
intersection and only the first rank of a waterfall, each evaluated as a whole set; **below** a node are the ranks under
it in every waterfall that encloses it, nearest first; a **fill** is a field a lead takes from a node below. Field
states: **V** a value (`status: defined`, a stated permission included), **O** a term without a value (`open` or
`not_sourced`), **A** absent (`—`). Set values are §2-§3's; the comparators the examples turn on were re-read on
2026-11-14: FCNA's "must be less than 30%" of market value [FCNA][fcna]; SS-21's 3/4/2 ("does not exceed 30%" of market
capitalization), 3/4/3, 3/4/4, 3/4/5 and 3/19 [SS-21][ss21]; DIC 1339's "remain below 30%" [DIC 1339][d1339]; MSCI's
36-month month-end averages, 30.00% entry and 33.33% threshold, and 46.00% and 49.00% for receivables and cash
[MSCI][msci], §2.2 and §2.2.2. Every instrument is invented.

Two simplifications hold in every case. **AAOIFI's window:** SS-21 names only "the last budget or verified financial
position" as its basis (3/4/5), and no package yet says whether `aaoifi-ss21` records that as a defined window or an open
term; every case holds the market cap flat (spot equal to the 36-month average) or keeps AAOIFI's ratios on one side of 30%
on every window, so no result turns on it, and where the plan line would differ (which set supplies a window) the case
says so. **AAOIFI's 3/19 floor** is on market value: each company's non-liquid assets are tangible, at market value equal
to book, with no intangibles.

**The policy-line checks** (`evaluate.py --check-policy`; the `nested-ranking-unchecked` fixtures). With `SETS:`
`dic-screen`, `fcna`, `aaoifi-ss21` and `OVERLAYS: ethics-defence`:

| Policy line | Exit | Why |
|---|---|---|
| `all` | 0 | the flat default |
| `waterfall: dic-screen > fcna > aaoifi-ss21` | 0 | a flat waterfall |
| `waterfall: all(dic-screen, aaoifi-ss21) > fcna` | 0 | the grouped example: DIC and AAOIFI as one rank, then FCNA |
| `all(waterfall(fcna > dic-screen), aaoifi-ss21)` | 0 | a waterfall inside an intersection |
| `waterfall: all(dic-screen, aaoifi-ss21) > dic-screen` | 2 | `dic-screen` twice, `fcna` missing |
| `waterfall: all(dic-screen) > fcna > aaoifi-ss21` | 2 | a group with fewer than two children |
| `all(fcna, all(dic-screen, aaoifi-ss21))` | 2 | a group directly inside one of its own kind (the flat form is printed in the message) |
| `waterfall: waterfall(dic-screen > fcna) > aaoifi-ss21` | 2 | the same, for a waterfall |
| `waterfall: all(dic-screen, aaoifi-ss21) > ethics-defence` | 2 | an overlay as a leaf; `fcna` missing |
| `waterfall: all(dic-screen, fcna)` | 2 | a top-level waterfall with one child; `aaoifi-ss21` missing |
| `waterfall(dic-screen, fcna > aaoifi-ss21)` | 2 | `,` inside `waterfall(...)`: it does not parse |
| `all(waterfall(fcna > ethics-defence), dic-screen, aaoifi-ss21)` | 2 | an overlay as a leaf two levels down |
| `all(waterfall(fcna > waterfall(dic-screen > psx-meezan)), aaoifi-ss21)` | 2 | a waterfall directly inside a waterfall two levels down, with `psx-meezan` added to `SETS:` for this line only |

The lines `waterfall: all(dic-screen) > fcna > aaoifi-ss21` and `waterfall: all(dic-screen, fcna)` fail the grammar
itself (a group needs two members, and ranks need `>`), so they exit 2 while parsing, under check (1) with check (4)'s
message (core §3.7); the last two lines are the ones only a check that descends the tree catches.

`ethics-defence` is on `OVERLAYS:` in every line above, so it is never a leaf. The operator may instead rank an ethical
set in the policy at setup (4d (ii)(c), core §3.7): it then leaves `OVERLAYS:` and is a leaf like a screening set. So the
fixtures gain one `SETS:` variant, `dic-screen`, `fcna`, `aaoifi-ss21` and a ranked `ethics-defence`, with no
`OVERLAYS:` line: under it `all(waterfall(fcna > ethics-defence), dic-screen, aaoifi-ss21)` exits 0, and `waterfall:
all(dic-screen, aaoifi-ss21) > ethics-defence` still exits 2 (`fcna` missing). With a ranked tuned edition, `gpfg-ethics+local`
(core §3.3a), in place of `ethics-defence`, `all(waterfall(fcna > gpfg-ethics+local), dic-screen, aaoifi-ss21)` exits 0,
since `+local` is part of the set id (core §3.7's grammar), and the same line with `gpfg-ethics+loc` exits 2 (an unknown id).

**The `resolve` fixture** (`resolve_table`: three levels, every source exact). Policy `waterfall: all(waterfall(a > b),
c) > d`, with abstract sets `a`-`d` (not set ids). Leads: `a` (below: `b`, then `d`) and `c` (below: `d`). One field:

| # | a | b | c | d | Source for lead `a` | Source for lead `c` | Why |
|---|---|---|---|---|---|---|---|
| 1 | V | any | V | any | own | own | both have values |
| 2 | A | V | V | V | fill from `b` | own | the group has a value (`b`, `c`); `a`'s waterfall states it, so `a` resolves in it: `b` first |
| 3 | A | A | V | V | none | own | the group has spoken (`c`); `a`'s waterfall is silent; `d` is not reached |
| 4 | A | A | A | V | fill from `d` | fill from `d` | no member has a value: it falls through for every member |
| 5 | O | A | V | V | fill from `d` | own | an open term falls through past the group, though `c` has a value |
| 6 | O | O | A | A | own interim | none | nothing below has a value: the open term's own interim; `c` has no test |
| 7 | A | O | A | O | `b`'s interim | `d`'s interim | no value anywhere; each takes the first rank below that states it |
| 8 | A | O | V | V | fill from `d` | own | `a`'s waterfall states it (`b`, open), so `a` resolves: `b` has no value, `d` does |

**The regression set.** The flat cases keep their expected outputs byte for byte under the nested rules: `EX-CO4`
(`SPLIT·dic-screen` under `all`; `FAIL` under both waterfall orders), `EX-CO6` (`SPLIT·dic-screen`; `PASS` with
`DIFFERS·dic-screen:B2`), `EX-CO6b` to `EX-CO6e`, `EX-CO7`, `EX-ETH1`, and `ranking-unchecked`'s three exits. One
clarification, not a change: for an overlay's `SPLIT` beside a non-pass waterfall status, the ids are those of the sets
whose tests carry the label (the core's id rule); no existing case reaches it (`EX-CO6b`'s ranked status is `PASS`).

#### Example A: nesting changes the result (`EX-CO8`)

*Invented* `EX-CO8`: 100 shares at 10.00, so spot market cap 1,000, and a 36-month average of month-end market caps 1,000
(the price has not moved). Total assets 900: property, plant and equipment 350 and inventory 100 (non-liquid 450),
non-earning cash 90 (its filing says it earns nothing) and trade receivables 360 that earn no interest (liquid 450).
Liabilities 520: interest-bearing bank loans 300 (its only debt: no bonds, hybrids or leases) and payables 220. Revenue
600, all from office stationery, an activity no set's B7 names; no interest or other income. Not held.

| Test | `aaoifi-ss21` | `fcna` | `dic-screen` |
|---|---|---|---|
| B1 debt | 300 ÷ 1,000 = 30.0% on any window; ≤ 30% (3/4/2): PASS | 30.0% on every candidate window (`FCNA-Q1`'s interim); must be < 30%: FAIL | 30.0% spot, 30.0% average; both must be < 30%: FAIL |
| B2 interest-bearing assets | interest-taking deposits 0: 0.0%: PASS | deposits 0: 0.0%: PASS | 0 (non-earning cash is out): 0.0%: PASS |
| B3 income | 0 ÷ total income 600 = 0.0%: PASS | 0 ÷ 600: PASS | 0 ÷ 600: PASS |
| B4 floor | 450 ÷ 900 = 50.0% ≥ 30% (3/19): PASS | — (`fcna has no illiquid test`) | 450 ÷ 900 = 50.0% ≥ 30%: PASS |
| B4b par rule | — | — | net liquid assets 450 − 520 = −70 on both readings (PSX–Meezan's formula: 900 − 450 − 520 = −70), −0.70 a share; price 10.00 is above it: PASS |
| **Alone** | **PASS** | **FAIL** | **FAIL** |

The nested policy `waterfall: all(aaoifi-ss21, fcna) > dic-screen` ("AAOIFI and FCNA matter equally, both must pass; DIC
fills in"). Leads: `aaoifi-ss21` and `fcna`, each with `dic-screen` below.
- B1: both leads have values for the numerator, comparator and threshold, so each applies its own test. The window: if
  `aaoifi-ss21` records one, the group has a value, `aaoifi-ss21` keeps its own and `fcna`'s open `FCNA-Q1` falls through
  to `dic-screen`'s (spot and average); if not, the group has none and both take `dic-screen`'s. Every window gives 30.0%
  here. `aaoifi-ss21`: 30.0% ≤ 30%, PASS. `fcna`: 30.0%, not < 30%, FAIL.
- B4 floor: `aaoifi-ss21` has a value, so the group has spoken: `aaoifi-ss21` its own (PASS), `fcna` none.
  `dic-screen`'s floor is not applied.
- B4b: neither lead has it, so it falls through to `dic-screen` for both: PASS.
- **COMBINED: `SPLIT·fcna`** (one lead passes, one fails, on `fcna`'s own B1 test): not buyable. `DIFFERS·dic-screen:B1`
  (300 over 1,000 / 1,000 = 30.0% / 30.0%; both must be < 30%: FAIL), against `aaoifi-ss21`. `dic-screen`'s own B4 (PASS)
  matches both leads; nothing else differs. If held: rule 1, `fcna`'s B6, completed field by field.

The same three sets under the flat forms:

| Policy | Leads | Combined | `DIFFERS` | Acted on |
|---|---|---|---|---|
| `waterfall: all(aaoifi-ss21, fcna) > dic-screen` (nested) | `aaoifi-ss21`, `fcna` | **`SPLIT·fcna`** | `dic-screen:B1`, against `aaoifi-ss21` | no buy; if held, `fcna`'s B6 |
| `waterfall: aaoifi-ss21 > fcna > dic-screen` (flat, same order) | `aaoifi-ss21` | **`PASS`** (B1 is AAOIFI's: 30.0% ≤ 30%; B4b falls to DIC: PASS) | `fcna:B1`, `dic-screen:B1` | buyable |
| `all` | all three | **`SPLIT·fcna,dic-screen`** | — | no buy; if held, `fcna`'s and `dic-screen`'s B6, the earlier sale |
| `waterfall: fcna > aaoifi-ss21 > dic-screen` (flat, other order) | `fcna` | **`FAIL`** (`fcna`'s B1) | `aaoifi-ss21:B1` | no buy; if held, `fcna`'s B6 as the ranking completes it |

The nested result differs from every flat form. Report header, the one-line summary: "A company must pass AAOIFI SS-21 and
FCNA, each on its own; DIC fills in only where neither has a rule, or where one leaves a term undefined." Ledger row:
`| EX-CO8 | — | SPLIT·fcna | PASS | FAIL | FAIL | fcna, rank 1 with aaoifi-ss21: B1 300 ÷ 1,000 = 30.0%, not < 30% → FAIL
(FCNA's Council fatwa, interest-bearing loans); aaoifi-ss21: PASS; DIFFERS·dic-screen:B1 30.0% / 30.0%, both must be < 30%
→ FAIL, against aaoifi-ss21 | <date> | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |`.
Digest: "EX-CO8 passes AAOIFI SS-21 but fails FCNA's debt limit (30.0% against less than 30%); under your settings it is not buyable."
Setup prints this case under the chosen policy and its two flat forms before the operator's yes (core §3.7's setup rule:
`all`, and the flat waterfall of the same sets in the line's order, `waterfall: aaoifi-ss21 > fcna > dic-screen`); the
table's other order is for this appendix's reader.

#### Example B: a field falls through from a group (`EX-CO9`)

*Invented* `EX-CO9`: 100 shares at 4.80, spot market cap 480, 36-month average 480. Total assets 1,000: property, plant
and equipment 400 (non-liquid) and non-earning cash 600. Liabilities 100, all current payables; no debt. Revenue 300 from
an activity no set's B7 names; no interest income. Not held. Policy `waterfall: all(fcna, aaoifi-ss21) > dic-screen`.
B1, B2 and B3 are 0.0% under every set: PASS.

| Field | `fcna` | `aaoifi-ss21` | The group | Each lead's source | Result |
|---|---|---|---|---|---|
| B4 floor | — | V: 400 ÷ 1,000 = 40.0% ≥ 30% | has a value | `aaoifi-ss21` its own; `fcna` none | `aaoifi-ss21` PASS |
| B4b par rule (two fields: comparator, formula) | — | — | **no value** for either field | both leads: **`dic-screen`'s** comparator (`>`, a value) and formula (open), falling through from the group; nothing lies below the formula, so `dic-screen`'s own interim: both readings, decided where they agree | net liquid assets 600 − 100 = 500 (PSX–Meezan's: 1,000 − 400 − 0 long-term − 100 current = 500), 5.00 a share; price 4.80 is not above it: **FAIL**, for both leads |

**COMBINED: `FAIL`**: both leads fail, on `dic-screen`'s par rule, so it is not a `SPLIT`. Price-geared (§C2.4): it flips
above 5.00 a share, a named trigger. No `DIFFERS` (`dic-screen`'s own B4 is `FAIL`, as each lead's is). Against the flat
forms: `all` gives `SPLIT·dic-screen` (FCNA and AAOIFI pass alone); `waterfall: fcna > aaoifi-ss21 > dic-screen` gives
`FAIL` (the floor from AAOIFI, the par rule from DIC).

The contrast, where a member has the rule: under `waterfall: all(fcna, dic-screen) > aaoifi-ss21` the group has a value for
B4b's comparator (`dic-screen`'s) and none for its formula, so `dic-screen` applies its own comparator with its formula's
own interim (`FAIL`), and `fcna`, silent, gets no comparator, so no par test (`PASS`):
**`SPLIT·dic-screen`**, with `DIFFERS·aaoifi-ss21:B4` (its floor, 40.0%, PASS), against `dic-screen`.

**B4b's two fields, with `psx-meezan` below (NEW; the `b4b-one-field` case).** Under
`waterfall: all(fcna, dic-screen) > psx-meezan` on the same numbers (`SETS:` `fcna`, `dic-screen`, `psx-meezan`): the comparator has
a value in the group (`dic-screen`'s `>`), so `fcna` gets none; the formula has none in the group, so both leads take
PSX–Meezan's (1,000 − 400 − 0 long-term − 100 current = 500, 5.00 a share). `fcna` has a formula and no comparator, so no
par test (`PASS`); `dic-screen` keeps its own `>` with PSX–Meezan's formula: 4.80 is not above 5.00, `FAIL`. **Combined:
`SPLIT·dic-screen`.** The mutant `b4b-one-field` reads B4b as one field, so the group has no value for it and both leads
take PSX–Meezan's whole test, `price ≥` net liquid assets: both fail, `FAIL`. The flat line
`waterfall: dic-screen > psx-meezan` shows the same unit at a price of exactly 5.00: `dic-screen`'s `>` with PSX–Meezan's formula fails, where the
mutant's PSX–Meezan `≥` passes. Under
`all(waterfall(fcna > dic-screen), aaoifi-ss21)`, `fcna` takes `dic-screen`'s floor and par rule (it has neither), so `fcna`
fails on DIC's par rule and `aaoifi-ss21` passes on its own: **`SPLIT·dic-screen`** (the `split-names-lead` case: the id
names the set whose test carries the label, not the lead).

#### `EX-CO4b`: a silent member in a group that has spoken (4d (v)'s example)

*Invented* `EX-CO4b`, `EX-CO4` with AAOIFI also opted in, given in full: spot and 36-month average market cap 1,000; total
assets 1,000: property, plant and equipment 250 (non-liquid), non-earning cash 300, trade receivables 450 with no
interest; liabilities 800 payables, no debt; revenue 500, no excluded activity, no interest. Policy `waterfall: all(fcna,
aaoifi-ss21) > dic-screen`.
- `aaoifi-ss21`: B4 floor 250 ÷ 1,000 = 25.0% < 30%: FAIL. B4b from `dic-screen`: 750 − 800 = −50, any price is above:
  PASS. Lead: FAIL.
- `fcna`: B1-B3 PASS; B4 floor none (`aaoifi-ss21` has a value); B4b from `dic-screen`: PASS. Lead: PASS.
- **COMBINED: `SPLIT·aaoifi-ss21`**, not buyable; `DIFFERS·dic-screen:B4` (its own floor 25.0% < 30%: FAIL), against `fcna`.

This is the case 4d (v) turns on (chosen: (a), the core's §7.1): under (a), and under (c), "not buyable,
because AAOIFI's floor fails" (`SPLIT·aaoifi-ss21`); under (b), every member filling every gap from below, `fcna` takes
DIC's floor and fails too (`FAIL`), though AAOIFI, ranked above DIC, decides the floor.

#### `EX-CO6f`: a waterfall inside an intersection

*Invented* `EX-CO6f`: `EX-CO6`'s balance sheet with four changes: a 36-month average of 1,000; T-bills and commercial paper
200 and trade receivables 100 (liquid assets still 400); non-liquid 400, all property, plant and equipment; no interest
income booked in the period. So: spot and average 1,000; total assets 800; liabilities 500, loans 150; deposits 100. Policy
`all(waterfall(fcna > dic-screen), aaoifi-ss21)`. Leads: `fcna` (`dic-screen` below), `aaoifi-ss21` (nothing below).
- `fcna`: B1 150 ÷ 1,000 = 15.0% < 30%; B2 deposits 100 ÷ 1,000 = 10.0% (its open window from `dic-screen`; 10.0% on both);
  B3 0; B4 floor and B4b from `dic-screen`: 400 ÷ 800 = 50.0%, and 400 − 500 = −100: PASS. Lead: PASS.
- `aaoifi-ss21`: B1 15.0% ≤ 30%; B2 10.0% on deposits (30.0% if its package read T-bills and paper as "interest-taking
  deposits": ≤ 30% either way); B3 0; B4 floor 400 ÷ 800 = 50.0% ≥ 30%; no B4b and nothing below: no test. Lead: PASS.
- **COMBINED: `PASS`**, with `DIFFERS·dic-screen:B2` (100 + 200 = 300 over 1,000 / 1,000 = 30.0% / 30.0%; both must be
  < 30%: FAIL), against `fcna`. Under `all` it is `SPLIT·dic-screen`.

#### `EX-CO10`: an open term falls through past a group

*Invented* `EX-CO10`: spot market cap 1,000, average of month-end market caps over the last 36 months 800. Total assets 600:
property, plant and equipment 550, non-earning cash 50. Liabilities 400: interest-bearing loans 280 (its only debt) and
payables 120. Revenue 500 from an activity no set's B7 names; no interest; no receivables. Policy `waterfall: all(fcna,
dic-screen) > msci-islamic-m`, with `SETS:` `fcna`, `dic-screen`, `msci-islamic-m` (all three enableable at launch:
`msci-islamic-m`'s edition is shown current, §3).
- `dic-screen`: B1 280 ÷ 1,000 = 28.0% spot, 280 ÷ 800 = 35.0% average; both must be < 30%: FAIL. Lead: FAIL.
- `fcna`: B1 280, < 30%, window open (`FCNA-Q1`). The group has a value for the window (`dic-screen`'s), and `fcna` states
  the field (open), so its open term falls through to the rank below: `msci-islamic-m`'s 36-month average, 280 ÷ 800 =
  35.0%, not < 30%: FAIL. Lead: FAIL. (The mutant `group-open-kept` reads it on `FCNA-Q1`'s interim: 28.0% passes, 35.0%
  fails, so `BORDERLINE`.)
- B2 and B3: 0 under both leads: PASS. B4 and B4b: `dic-screen`'s own for `dic-screen` (550 ÷ 600 = 91.7% ≥ 30%; net
  liquid assets 50 − 400 = −350, any price is above): PASS; none for `fcna`. B10 (receivables and cash): neither lead has
  it, so `msci-islamic-m`'s for both: (0 + 50) ÷ 800 = 6.3%, within 46.00%: PASS.
- **COMBINED: `FAIL`**. No `DIFFERS`: `msci-islamic-m`'s own B1 (35.0%, above both its 30.00% entry and 33.33% thresholds)
  is `FAIL`, and its own B2 (50 ÷ 800 = 6.3%) is `PASS`, as the leads' are. MSCI's 30.00% entry and 33.33% stay thresholds
  do not reach either lead under `unit`, 4d (vi)(a): a ratio test's threshold, entry and exit thresholds resolve as one
  unit, and each lead has a threshold of its own (core §3.7; 4d (vi) is NEW, a point outside nesting that this case
  shows). Every threshold of the three fails 35.0% here, so no option of 4d (vi) changes the verdict.

**`EX-CO10` at setup: how the entry and stay thresholds combine (4d (vi)).** How a lower-ranked set's entry and stay
thresholds combine with a lead's is the operator's answer, asked at setup when the policy ranks a set with entry and
exit thresholds below another (core §6.2), as here: `msci-islamic-m`'s 30.00% to enter and 33.33% to stay on B1, and
46.00% and 49.00% on B10, under the leads `fcna` and `dic-screen`. Setup shows the three options on `EX-CO10`, (a)
first, in both cases: B1, where each lead has a threshold of its own (< 30%), and B10, where neither lead has one (so
fall-through brings MSCI's in):

| Option, as written on the policy line | B1: a lead with a threshold of its own | B10: a lead without one | `EX-CO10` |
|---|---|---|---|
| (a) `unit`, shown first | each lead's own < 30%; MSCI's 30.00% entry and 33.33% stay reach neither | MSCI's whole test for both leads: 46.00% to enter, ≤ 49.00% to stay | B1 35.0%: `FAIL`; B10 6.3%: `PASS`; `FAIL` |
| (b) `separate` | at entry, the stricter of the lead's < 30% and MSCI's 30.00% entry, which is the lead's own; for a held name, the lead's own | each field falls through on its own; MSCI is the one set below with any, so the same three values | the same |
| (c) `both` | the lead's < 30% and MSCI's 30.00% entry (33.33% for a held name) both apply; the lead's is the stricter in each | MSCI's alone, the leads having none | the same |

On `EX-CO10` the three options give one verdict: each lead's own < 30% is at least as strict as MSCI's thresholds, and
B10 comes whole from MSCI, the one set below that states it. The options differ only where the entry threshold of a set below
is stricter than the lead's own, or where a lead's three fields would come from different sets below; setup says in one
line that this name's verdict is the same under each, and when the answers differ, then shows `EX-CO10c` (below), where
they do. The answer
is written on `MULTI-SET POLICY:` as `; thresholds: unit | separate | both` (`waterfall: all(fcna, dic-screen) >
msci-islamic-m; thresholds: unit` for (a)), carried by `Policy at buy`, and printed in every report header beside the
one-line summary; a line without it reads `unit` (core §3.7). `--check-policy` refuses any other word after
`thresholds:`, and setup never writes the suffix when the question was not asked.

#### `EX-CO10c`: the three thresholds answers differ (NEW)

`EX-CO10` gives one verdict under all three answers to 4d (vi), so setup shows this name after it, and
`evaluate.py`'s self-test uses it to tell the answers apart. *Invented* `EX-CO10c`: spot market cap 1,000 and an average
of month-end market caps over the last 36 months of 1,000 (flat). Total assets 1,000: property, plant and equipment
505, trade receivables 400 that earn no interest, non-earning cash 95. Liabilities 600, all trade payables (no debt).
Revenue 800 from an activity no set's B7 names; no interest. Policy `waterfall: dic-screen > ftse-yasaar >
msci-islamic-m`, with `SETS:` the three (each enableable at launch, §3): one lead, `dic-screen`.
- B1, B2 and B3: 0 under every set: `PASS`. B4 and B4b: `dic-screen`'s own (505 ÷ 1,000 = 50.5% ≥ 30%; net liquid
  assets 495 − 600 = −105, any price above): `PASS`.
- B10 (receivables and cash): `dic-screen` has none, so it falls through. Below it, `ftse-yasaar` has a threshold and
  no entry or exit threshold (accounts receivable and cash < 50% of total assets, §3), and `msci-islamic-m` has its
  entry and stay thresholds (46.00% to enter, ≤ 49.00% to stay, of its 36-month average). The company: (400 + 95) ÷
  1,000 = 49.5% on either denominator.

| Answer on the policy line | B10 for the lead | As a new buy | As a held name |
|---|---|---|---|
| (a) `unit` | `ftse-yasaar`'s whole test, from the node that supplies the threshold: < 50% | `PASS` | `PASS` |
| (b) `separate` | the threshold from `ftse-yasaar` (< 50%) and the entry threshold from `msci-islamic-m` (46.00%), the nearest node with each; at entry the stricter binds, for a held name the threshold that fell through | `FAIL` (49.5% > 46.00%) | `PASS` (< 50%) |
| (c) `both` | `ftse-yasaar`'s < 50% and `msci-islamic-m`'s 46.00% entry and 49.00% stay all apply | `FAIL` | `FAIL` (49.5% > 49.00%); rule 1 under `dic-screen`'s B6 |

Each lower set's own B10 prints a `DIFFERS` line wherever its result differs in class from the lead's (core §3.7):
`DIFFERS·msci-islamic-m:B10` (its own 49.5% fails) where the lead's B10 passes, and `DIFFERS·ftse-yasaar:B10` (its own
49.5% passes) where it fails. The mutant `thresholds-ignored` (`evaluate.py` reads every answer as `unit`) gives `PASS`
for the new buy under `separate` and for the held name under `both`, so it is caught (the nesting mutants' table, below).

#### `EX-CO10b`: a group placed as a lower rank (NEW; the `lower-group-one-member` case)

*Invented* `EX-CO10b`: `EX-CO10` with its market caps swapped, spot 800 and the 36-month average of month-end market
caps 1,000. Policy `waterfall: fcna > all(msci-islamic-m, dic-screen)` (`SETS:` `fcna`, `msci-islamic-m`, `dic-screen`):
one lead, `fcna`, with the group below it.
- B1: `fcna`'s numerator (loans 280) and threshold (< 30%) are its own; its window (`FCNA-Q1`) is open, and the group has
  a value for it, so the test is computed once per member that supplies a window: on `msci-islamic-m`'s (the 36-month
  average) 280 ÷ 1,000 = 28.0%, `PASS`; on `dic-screen`'s (spot and the 36-month average, both must pass) 280 ÷ 800 =
  35.0% spot, `FAIL`. The result is the first label by precedence, `FAIL`, labelled `dic-screen`, the member whose
  computation carries it. MSCI's entry and stay thresholds do not reach `fcna`, which has its own (4d (vi)(a), `unit`;
  under `separate` or `both` the result is the same, since MSCI's 30.00% entry is no stricter than `fcna`'s < 30%).
- B2, B3: 0 under every window and set: `PASS`. B4 floor and B4b: `fcna` has neither; in the group only `dic-screen`
  states them, so they come from it alone: 550 ÷ 600 = 91.7% ≥ 30%, and net liquid assets 50 − 400 = −350, any price
  above: `PASS`. B10: only `msci-islamic-m` states it, so it comes from it alone, a group with one silent member still
  having a value: (0 + 50) ÷ 1,000 = 5.0%, within 46.00%: `PASS`.
- **COMBINED: `FAIL`** (`fcna`'s B1 on `dic-screen`'s window), not a `SPLIT`, since there is one lead.
  `DIFFERS·msci-islamic-m:B1` (its own test: total debt 280 over its 36-month average 1,000 = 28.0%, below its 30.00%
  entry threshold: `PASS`); `dic-screen`'s own B1 (35.0% spot: `FAIL`) is in the same class as the lead's, so it prints
  nothing.
- The mutant `lower-group-one-member` fills from one member only, its first or the one whose computation passes: here
  both are `msci-islamic-m`, so `fcna`'s B1 reads 28.0%, `PASS`, and the combined status `PASS`. The mutant
  `group-needs-all`, which counts a group as having a value only when every member has one, gives `fcna` no B10 test
  (nothing lies below the group): `--plan` must print `fcna`'s B10 as filled from `msci-islamic-m`, and the mutant prints
  none.

#### B6 under nesting: a group's two readings, and a field with no source (NEW)

- **A group's two readings** (the `b6-group-lenient` case). *Invented* `EX-CO11`, held since a lot bought when its loans
  were 250; its loans are now 320, against a spot and 36-month average market cap of 1,000 (32.0% on every window);
  nothing else fails. Policy `waterfall: fcna > all(ftse-yasaar, dfm-shares)` (`SETS:` `fcna`, `ftse-yasaar`,
  `dfm-shares`). `fcna`, the one lead, fails B1 (32.0%, not < 30%): a drift case. Its B6: the buffer is its own (none);
  when the sale must happen FCNA does not state, so it comes from the group, where `ftse-yasaar` changes a status after
  two consecutive quarters outside its band and `dfm-shares` sells at once, or within three months to rectify (4.4.1-4.4.2,
  §3); the earlier sale applies, `dfm-shares`', printed with both readings (core §3.7's drift rule); what a drift sale
  owes comes from `dfm-shares` alone, the only member that states it (no profit, 4.4.1). The mutant `b6-group-lenient`
  takes the later reading, two quarters.
- **A B6 field with no source.** The `EX-CO7` insurer, bought while it failed FCNA's B7 (which names insurance; in this
  example DIC's does not, though the shipped `dic-screen` has since 2026-12-27), under `waterfall: all(dic-screen, fcna) > aaoifi-ss21`: `fcna` failed at purchase and does not state what that
  owes. `dic-screen` states it, but the group-has-spoken clause never applies to a B6 field, so `fcna` resolves it against
  the group's below, `aaoifi-ss21`, which states none (§2: a buffer only). Nothing is owed under that field, printed
  `fcna states no at-purchase rule`, and the lot is sold by rule 1. Under `waterfall: fcna > dic-screen` the same lot owes
  the sale and all its realised profit, `dic-screen`'s field filling `fcna`'s (DIC 1809, §2).

#### The at-buy case (`at-buy-nesting-dropped`)

A lot of `EX-CO8` was bought on 2026-03-02 (invented), when its filing showed loans of 250 (25.0%: every set passes B1),
with `Policy at buy: waterfall: all(aaoifi-ss21, fcna) > dic-screen` and `Sets at buy: aaoifi-ss21@0.1.0 + fcna@0.1.0 +
dic-screen@0.1.0`. A restated filing (a fired trigger, §C2.3) later shows loans of 300 at that date. Re-judged under the
lot's own record: `SPLIT·fcna`, so it failed at purchase, an at-purchase case for the failing lead, `fcna`. Its B6 field
"what a fail at purchase owes": neither FCNA's nor AAOIFI's B6 states one (§2: a buffer only), so the group has no value
and it falls through to `dic-screen`'s: sell, and give the lot's realised profit as ṣadaqa (§8 of the determinations, T4
on [DIC 1809][d1809]). The mutant writes the record as `waterfall: aaoifi-ss21 > fcna > dic-screen`, under which the lot
passed at purchase (`PASS`, Example A's flat row), so it finds only a drift case (under the current, nested policy),
owing no gain.

#### Conduct under the grouped example (4c at each level)

`waterfall: all(dic-screen, aaoifi-ss21) > fcna`. AAOIFI's conduct is not in its screening clauses (§2), so `—` by §3.1's
convention. In a waterfall the first rank that states a rule decides it; a group rank that has a value applies every
member's rule that has one; across the leads, the union of prohibitions applies.

| Rule | `dic-screen` | `aaoifi-ss21` | The group | Applies, and from whom |
|---|---|---|---|---|
| short selling | V (impermissible) | — | has a value | not used (`dic-screen`) |
| interest-bearing cash, interest received | V | — | has a value | off where it can be switched off, any interest given away (`dic-screen`) |
| fractional shares | V (ownership, settled funds) | — | has a value | allowed, with settled funds (`dic-screen`) |
| margin | O (interim: not used) | — | no value | no margin trading (`fcna`) |
| share lending, lender side | O (interim: not lent) | — | no value | no lending or leasing shares for a fee (`fcna`) |
| share class | O (interim: common only) | — | no value | common shares only (`fcna`) |
| derivatives, spot only | — | — | no value | spot only, no derivatives (`fcna`) |

**The one-line summary** (`summary_line`'s fixture; generated from the tree):
- `all`: "A company must pass DIC, FCNA and AAOIFI SS-21, each on its own."
- `waterfall: dic-screen > fcna > aaoifi-ss21`: "A company must pass DIC; FCNA fills in only where DIC has no rule, or
  leaves a term undefined; AAOIFI SS-21 fills in only where neither of those above has a value (no rule, or a term left
  undefined)."
- `waterfall: all(aaoifi-ss21, fcna) > dic-screen`: "A company must pass AAOIFI SS-21 and FCNA, each on its own; DIC fills
  in only where neither has a rule, or where one leaves a term undefined."
- `all(waterfall(fcna > dic-screen), aaoifi-ss21)`: "A company must pass FCNA, with DIC filling in only where FCNA has no
  rule or leaves a term undefined, and AAOIFI SS-21 on its own."

**NEW mutants for `evaluate.py`'s self-test** (§8.3 step 4), each with the case that catches it; the eight flat-policy
mutants above stay, with their cases.

| Mutant | Its defect | Caught by |
|---|---|---|
| `nested-group-flattened` | a group is read flat: its members spliced into the enclosing waterfall as consecutive ranks, or the whole line read as `all` | `EX-CO8` under `waterfall: all(aaoifi-ss21, fcna) > dic-screen`: expected `SPLIT·fcna`; spliced it is `PASS`, read as `all` it is `SPLIT·fcna,dic-screen` |
| `nested-differs-dropped` | `DIFFERS` is computed only for a flat waterfall: none below a group, none inside a group | `EX-CO8` (same policy): expected `DIFFERS·dic-screen:B1`, against `aaoifi-ss21`; `EX-CO6f` under `all(waterfall(fcna > dic-screen), aaoifi-ss21)`: expected `PASS` with `DIFFERS·dic-screen:B2`, against `fcna` |
| `split-at-depth-dropped` | the leads of a group inside a waterfall are combined by label precedence, not by the `all` rule | `EX-CO8`: expected `SPLIT·fcna`, the mutant gives `FAIL`; `EX-CO4b`: expected `SPLIT·aaoifi-ss21`, the mutant gives `FAIL` |
| `group-absent-filled` | a member's absent field is filled from below although a sibling has a value (4d (v)(b)) | `EX-CO4b` under `waterfall: all(fcna, aaoifi-ss21) > dic-screen`: expected `SPLIT·aaoifi-ss21` with `DIFFERS·dic-screen:B4`; the mutant gives `fcna` DIC's floor (25.0% < 30%), so `FAIL` and no `DIFFERS` |
| `group-needs-all` | a group "has a value" only when every member has one, so a field falls through whenever one member is silent | `EX-CO4b`: `aaoifi-ss21` keeps its own floor and `fcna` takes DIC's (25.0% < 30%), so `FAIL`; expected `SPLIT·aaoifi-ss21`. Its distinct effect, a lower-rank group with one silent member no longer filling, on `EX-CO10b`: `--plan` must print `fcna`'s B10 as filled from `msci-islamic-m`; the mutant prints none |
| `group-open-kept` | a member's open term is decided by its own interim although the group has a value and a rank below has one (4d (v)(c)) | `EX-CO10` under `waterfall: all(fcna, dic-screen) > msci-islamic-m`: `fcna`'s B1 must read `FAIL` on MSCI's window (35.0%), not `BORDERLINE`; combined `FAIL`, not `SPLIT·fcna,dic-screen` (the ids in the policy line's order) |
| `split-names-lead` | `SPLIT`'s ids name the lead, not the set whose test carries its label | `EX-CO9` under `all(waterfall(fcna > dic-screen), aaoifi-ss21)`: expected `SPLIT·dic-screen` (`fcna` fails only on DIC's par rule); the mutant prints `SPLIT·fcna` |
| `nested-ranking-unchecked` | the policy-line checks run at the top level only (the root and its direct children) | the two lines two levels down in the policy-line table above (an overlay as a leaf; a waterfall directly inside a waterfall), each of which must exit 2 and which the mutant passes; the other seven exit-2 lines and the four exit-0 lines keep their exits (the other seven do not isolate depth) |
| `at-buy-nesting-dropped` | `Policy at buy` is written (or read) without its groups | the `EX-CO8` lot (the at-buy case): expected an at-purchase case; the mutant finds it passed at purchase and makes it a drift case only |
| `b4b-one-field` | B4b falls through as one field, not as its comparator and its formula | `EX-CO9` under `waterfall: all(fcna, dic-screen) > psx-meezan`: expected `SPLIT·dic-screen`; the mutant gives both leads PSX–Meezan's whole `≥` test, `FAIL` |
| `lower-group-one-member` | a group placed as a lower rank fills a test from one member only (its first, or the one that passes) | `EX-CO10b` under `waterfall: fcna > all(msci-islamic-m, dic-screen)`: expected `FAIL` on `dic-screen`'s window; the mutant gives `PASS` on `msci-islamic-m`'s |
| `b6-group-lenient` | a B6 field taken from a group whose members give two readings takes the later sale | `EX-CO11` under `waterfall: fcna > all(ftse-yasaar, dfm-shares)`: expected `dfm-shares`' sale at once (or within three months to rectify); the mutant waits two quarters |
| `thresholds-ignored` | `evaluate.py` reads the policy line's `thresholds:` answer as `unit`, whatever it says (4d (vi)) | `EX-CO10c` under `waterfall: dic-screen > ftse-yasaar > msci-islamic-m`: with `; thresholds: separate` a new buy must read `FAIL`, and with `; thresholds: both` a held name must read `FAIL`; the mutant gives `PASS` in both |

`resolve`'s own test is the eight-row fixture above (each source exact), and `summary_line`'s is the four lines above,
each the output of the core's §3.7 generator, byte for byte. The two B6 fixtures above (a group's two readings, and the
`EX-CO7` lot with no source for its at-purchase field) are exact too.

## 8. Source list for §3

**Source list for §3** (R and F as in §3.2):

[d1339]: https://daruliftaa.us/fatwa/1339/
[d793]: https://daruliftaa.us/fatwa/793/
[d179]: https://daruliftaa.us/fatwa/179/
[d389]: https://daruliftaa.us/fatwa/389/
[d1699]: https://daruliftaa.us/fatwa/1699/
[d1732]: https://daruliftaa.us/fatwa/1732/
[d1103]: https://daruliftaa.us/fatwa/1103/
[d1809]: https://daruliftaa.us/fatwa/1809/
[d245]: https://daruliftaa.us/fatwa/245/
[d1201]: https://daruliftaa.us/fatwa/1201/
[d1049]: https://daruliftaa.us/fatwa/1049/
[d1232]: https://daruliftaa.us/fatwa/1232/
[d1643]: https://daruliftaa.us/fatwa/1643/
[d715]: https://daruliftaa.us/fatwa/715/
[d1502]: https://daruliftaa.us/fatwa/1502/
[d1270]: https://daruliftaa.us/fatwa/1270/
[d413]: https://daruliftaa.us/fatwa/413/
[d1043]: https://daruliftaa.us/fatwa/1043/
[fcna]: https://fiqhcouncil.org/investing-in-stocks/
[ss21]: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
[psx]: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf
[usmani]: http://alqalam.org.uk/wp-content/uploads/2017/07/An-Introduction-to-Islamic-Finance-by-Mufti-Taqi.pdf
[msci]: https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf
[ftsey]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
[nbim]: https://www.nbim.no/en/responsible-investment/exclusion-of-companies/
[usccb]: https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%202021%20(003).pdf
[msci-screened]: https://www.msci.com/index-methodology
[afsc]: https://investigate.afsc.org/
[afsc-m]: https://investigate.afsc.org/methodology
[bds]: https://bdsmovement.net/Guide-To-BDS-Boycott-And-Pressure-Corporate-Priority-Targeting
[tx-808]: https://texas.public.law/statutes/tex._gov't_code_section_808.001
[jvl]: https://www.jewishvirtuallibrary.org/anti-bds-legislation
[gao-24]: https://www.gao.gov/products/gao-24-106643
[gao-26]: https://www.gao.gov/assets/gao-26-108675.pdf
[eo-14376]: https://www.govinfo.gov/content/pkg/FR-2026-01-23/html/2026-01424.htm
[road-sbc]: https://www.banking.senate.gov/imo/media/doc/road_lii.pdf
[cjls]: https://www.rabbinicalassembly.org/sites/default/files/teshuvot/1746583226.pdf?id=56552+
[ou]: https://oukosher.org/the-kosher-primer/
[ethcon]: https://www.ethicalconsumer.org/health-beauty/introduction-animal-testing-policies
[wespath]: https://www.wespath.org/Investment-Philosophy/Investment-Exclusions
[ipe-cofe]: https://www.ipe.com/news/uks-church-commissioners-sharpens-criteria-for-defence-investments/10134035.article
[etikkradet]: https://etikkradet.no/en/
[d68]: https://daruliftaa.us/fatwa/68/
[d29]: https://daruliftaa.us/fatwa/29/
[6c11]: https://www.sec.gov/rules/final/2019/33-10695.pdf
[ftsey-gr]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
[ftseir-gr]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf
[fr-ir]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
[sc-my]: https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
[sc-sac]: https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
[sc-faq]: https://www.sc.com.my/regulation/regulatory-faqs/frequently-asked-questions-on-revised-shariah-screening-methodology
[dfm-std]: https://assets.dfm.ae/docs/default-source/Sharia/standard-no-1-standard-for-issuing-acquiring-and-trading-shares-english.pdf
[dfm-add]: https://assets.dfm.ae/docs/default-source/sharia/addendum-no-1-for-the-dfm-issuing-and-trading-shares.pdf
[stoxx-guide]: https://www.stoxx.com/document/News/2026/March/stoxx_index_guide_20260313.pdf
[stoxx-fs]: https://www.stoxx.com/download/indices/factsheets/SXISBGR.pdf
[psx-cur]: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan.pdf
[psx-n659]: https://www.psx.com.pk/psx/files/?file=277899-1.pdf
[dib-1]: https://daruliftabirmingham.co.uk/?p=13208
[dib-2]: https://islamqa.org/hanafi/daruliftaa-birmingham/170579/what-is-the-permissible-level-of-debt-for-companies-to-have-in-order-to-invest-in-them/
[sp-live]: https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-shariah-indices.pdf
[djim-live]: https://www.spglobal.com/spdji/en/documents/methodologies/methodology-dj-islamic-market-indices.pdf
[ojk-en]: https://www.ojk.go.id/en/regulasi/Documents/Pages/POJK-8-2025/POJK%208%202025%20The%20Issuance%20of%20the%20Sharia%20Securities%20List%20and%20the%20Foreign%20Sharia%20Securities%20List.pdf
[ojk-abs]: https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/Abstrak%20POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf
[dsn-135]: https://www.idx.id/media/4lamitpn/135-saham.pdf
[secp]: https://www.secp.gov.pk/document/shariah-governance-regulations-2023-2/?ind=1695204925829&filename=Shariah-Governance-Regulations-2023.pdf&wpdmdl=49169
[spsh-a]: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20260820-1484595/1484595_sp-shariah-indices-update-20260820.pdf
[djim-a]: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20260820-1484596/1484596_djim-indices-update-20260820.pdf
[gpfg-int]: https://www.regjeringen.no/en/documents/interim-ethical-guidelines-for-the-government-pension-fund-global/id3138527/
[gpfg-2022]: https://www.regjeringen.no/contentassets/9d68c55c272c41e99f0bf45d24397d8c/2022.09.05_gpfg_guidelines_observation_exclusion.pdf
[ojk-id]: https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf
[ojk-faq]: https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/FAQ%20POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf
[ojk-padk40]: https://ojk.go.id/id/regulasi/Documents/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES/PADK%2040-PADK04-2025%20Pedoman%20Penyampaian%20Informasi%20oleh%20Emiten%20atau%20Perusahaan%20Publik%20dalam%20rangka%20Penyusunan%20DES%20dan%20Pedoman%20Bagi%20Pihak%20Penerbitan%20DES.pdf
[ojk-page]: https://ojk.go.id/id/regulasi/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri.aspx
[ojk-padk40-page]: https://ojk.go.id/id/regulasi/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES.aspx

[dsn-40]: https://www.idx.id/media/njofsjwu/40-pasar_modal_syariah.pdf
[secp-draft]: https://www.secp.gov.pk/document/draft-amendments-in-shariah-governance-regulations-2023-2/?wpdmdl=64416
[secp-cs]: https://www.secp.gov.pk/document/proposed-amendments-to-shariah-governance-regulations-2023-comparative-statement/?wpdmdl=64470
[secp-cp]: https://www.secp.gov.pk/document/consultation-paper-proposed-amendments-in-shariah-governance-regulations-2023/?wpdmdl=64471
[secp-pr-0226]: https://www.secp.gov.pk/wp-content/uploads/2026/03/Press-Release-Feb-26-SECP-Revises-Shariah-Screening-Criteria-for-PSX-KMI-All-Share-Index.pdf
[secp-pr-0310]: https://www.secp.gov.pk/wp-content/uploads/2026/03/Press-Release-March-10-SECP-Approves-First-Independent-Shariah-Screening-Process.pdf
[psx-n244]: https://dps.psx.com.pk/download/attachment/271129-1.pdf
[fr-ir-fs]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
[fr-ir-page]: https://www.lseg.com/en/ftse-russell/indices/islamic-index
[ftseir-guide]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf

- **R-det**: `REFERENCE/daruliftaa_determinations_2026-10-11.md`. Its quotations were re-checked word for word
  against their pages, with the citations in `daruliftaa_determinations_citations.json`.
- **R-std**: `REFERENCE/daruliftaa_chicago_standard_2026-09-03.md`.
- **R-sch**: `REFERENCE/daruliftaa_scholar_answers_2026-09-21.md` (its numbered answers).
- **R-fcna**: `REFERENCE/fcna_ruleset_2026-09-02.md` §1-§2.
- **F, fetched for this design** (public pages only, no wall worked around):
  - PSX–Meezan, the brochure the repo already cites;
  - MSCI Islamic, the methodology URL the repo already cites (main series and M-Series thresholds);
  - NBIM's exclusion page (product and conduct criteria, the interim-guidelines sentence).
  - The S&P archive copy, which the fetch tool would not open, is no longer used: S&P Shariah's column is read from its
    November 2026 edition.
- **F, fetched on 2026-11-14 for the sets of row 5a, a fund held and the nested examples** (public pages only, no wall worked
  around; third-party reports used only to say where to look, never as a value, and marked `THIRD-PARTY`):
  - the four new sets' texts, each read in full: [FTSEY-GR][ftsey-gr] (19 pages) with the board opinion [FTSE-Y][ftsey];
    [FTSEIR-GR][ftseir-gr] (14 pages); the SC's methodology page [SC-MY][sc-my] and the SAC's 2025 resolution
    [SC-SAC][sc-sac], with the SC's older FAQ [SC-FAQ][sc-faq] for what it superseded; DFM's Standard No. 1
    [DFM-STD][dfm-std] and Addendum No. (1) [DFM-ADD][dfm-add];
  - for the candidates and the dropped series: [FR-IR][fr-ir] (9 pages, read in full; now a set, §3); STOXX's index guide
    [STOXX-guide][stoxx-guide] and factsheet [STOXX-FS][stoxx-fs]; Darul Ifta Birmingham's two answers [DIB-1][dib-1],
    [DIB-2][dib-2];
  - for `psx-meezan`'s B1, then watched: both brochures ([PSX][psx], [PSX-cur][psx-cur]) and PSX's notice N-659
    [PSX-N659][psx-n659]; a press report (`THIRD-PARTY`, a pointer only; another press article on the same change
    answered 403 and was not used), retired once PSX's own notice and the regulator's release were read (2026-11-15);
  - for a fund held (§2's B5 row): DIC [68][d68], [29][d29] (that fatwa's title names a company, so only its URL is
    cited) and [389][d389]; SS-21 3/4/6-3/4/7 [SS-21][ss21]; MSCI §2.3 [MSCI][msci]; FCNA's page [FCNA][fcna], for its
    silence on funds; SEC Release 33-10695, the rule text of 6c-11 [6c-11][6c11];
  - for the nested examples (§7): FCNA, SS-21 (3/4/2-3/4/5, 3/19), DIC 1339 and MSCI §2.2, re-read for the comparators.
  - **Not reached on 2026-11-14, read on 2026-11-15** (the URL tried then and why, then what replaced it; none was worked
    around): S&P's and DJIM's live methodologies, HTTP 403 then, and their archive captures, not reached: the live PDFs
    are now read in full [SPSH-M][sp-live], [DJIM-M][djim-live], and the archive captures are no longer cited; MSCI's
    methodology [MSCI][msci], a bot-check page to one fetch: its December 2025 values stood, and its edition is now shown
    current through the publisher's methodology picker (§3); OJK's two PDFs [OJK-en][ojk-en], [OJK-abs][ojk-abs], a
    firewall page ("Request Rejected"), and the national legal database's copy, connection refused: OJK's own copies are
    now read, with the official Indonesian text and its FAQ; the securities regulator's regulations page, a challenge
    page: its download link is now read [SECP][secp]; DSN-MUI's fatwa page (https://dsnmui.or.id/saham-2/), reached, its
    ruling text absent: the Indonesia Stock Exchange's copy is now read [DSN-135][dsn-135].
- **F, fetched on 2026-11-15** (each text read in full, page by page, at the publisher's own URL, with no wall met; four
  pages are marked "fetched separately"; quotes are at most 25 words, each an exact substring of its text):
  - S&P Dow Jones Indices: the November 2026 methodologies [SPSH-M][sp-live] (41 pages) and [DJIM-M][djim-live] (43
    pages), and the announcements of 2026-08-20 [SPSH-A][spsh-a], [DJIM-A][djim-a];
  - MSCI: the methodology picker on MSCI's index-methodology page (a request to msci.com's `/BMREGDownload/getFile`, its
    query string not recorded), which served the December 2025 file [MSCI][msci] as the latest;
  - OJK: POJK 8/2025's official Indonesian text [OJK-ID][ojk-id] (36 pages: 19 of regulation, 9 of elucidation, 8 of annex), its abstract
    [OJK-abs][ojk-abs] and FAQ [OJK-FAQ][ojk-faq], and OJK's unofficial English translation [OJK-en][ojk-en] (read from
    the `[ojk-en]` URL on 2026-11-15; no value rests on the translation, the Indonesian text prevailing); and, fetched separately, PADK 40/PADK.04/2025 [OJK-PADK40][ojk-padk40], found by a web search (no third-party page used
    as a value), sha256 `6fd99eb030609c381dd65b8bc5f153703c22056a70d41c9fd439751e275b3246`, so a later reader re-fetches
    it and checks the hash; OJK's own pages for the two instruments [OJK-page][ojk-page], [OJK-PADK40-page][ojk-padk40-page]
    (fetched separately, 2026-11-15: each gives its in-force date, 2025-04-25 and 2025-12-11, and names no amending or
    repealing instrument; core row 5d (i)); OJK's capital-market regulation listing
    (https://ojk.go.id/id/kanal/pasar-modal/regulasi/peraturan-ojk/Default.aspx) served only its site navigation, so no
    list of instruments was read;
  - DSN-MUI: Fatwa 135/DSN-MUI/V/2020 [DSN-135][dsn-135] (18 pages, a scan) and Fatwa 40/DSN-MUI/X/2003 [DSN-40][dsn-40]
    (8 pages), both served by the Indonesia Stock Exchange;
  - SECP: the Shariah Governance Regulations, 2023 [SECP][secp] (53 pages, with Forms A-L and Schedules I-III); the May
    2026 draft amendments [SECP-draft][secp-draft], their comparative statement [SECP-CS][secp-cs] and the consultation
    paper [SECP-CP][secp-cp]; the press releases of 2026-02-26 [SECP-PR-0226][secp-pr-0226] and 2026-03-10
    [SECP-PR-0310][secp-pr-0310];
  - PSX: notice PSX/N-244 of 2026-02-26 [PSX-N244][psx-n244]; and, fetched separately, the undated current brochure
    [PSX-cur][psx-cur] (still `< 37%`), sha256 `452cc905909046386e84b1e12c8eb0193aa83b7505060e076fd994a881cc3857`;
  - LSEG (FTSE Russell): the FR IdealRatings methodology [FR-IR][fr-ir] and its factsheet [FR-IR-FS][fr-ir-fs]; the FTSE
    IdealRatings Ground Rules [FTSEIR-GR][ftseir-gr] (v1.7, unchanged) and Screening guide v1.4
    [FTSEIR-GUIDE][ftseir-guide]; and, fetched separately, the FR IdealRatings series page [FR-IR-PAGE][fr-ir-page];
  - Norway's Ministry of Finance: the interim ethical guidelines [GPFG-INT][gpfg-int] and the repealed text as of
    2022-09-05 [GPFG-2022][gpfg-2022]; and, fetched separately, Norges Bank's list page [NBIM][nbim], read through a
    page-to-text fetch (its wording is re-checked against the page before a package stores it);
  - **Not reached on 2026-11-15** (the URL tried, and why; none was worked around; nothing above rests on them): a guessed
    URL for the FR IdealRatings series page (https://www.lseg.com/en/ftse-russell/indices/fr-idealratings-islamic), 404;
    the Ministry of Finance's press release of 2025-11-07 linked from the guidelines page
    (https://www.regjeringen.no/en/aktuelt/the-government-follows-up-on-the-parliaments-decision-regarding-the-ethical-framework-for-the-pension-fund/id3138526/,
    a guessed id), 403, so why the guidelines are interim, and for how long, is `N/A·NOT SOURCED`;
  - **Not read** (not searched, unless said; each is named where it matters): Fatwa 80/DSN-MUI/III/2011 (B9's trading in
    the regular market); an OJK circular setting B1's stages (searched for on 2026-11-15, none found; `OJK-Q1`); any final
    SECP notification adopting the May 2026 drafts; PSX's November 2026 KMI list notice; Al-Hilal's SECP-approved methodology of 2026-03-10 and its continuity rules (5c, `alhilal-sa`): posted nowhere the search reached on 2026-11-15 (alhilalsa.com's media library, search, pages and posts; SECP's lists and Islamic Finance pages); the GPFG management mandate's section 2-1 (B8's bond-restricted states); the
    Norwegian original of the interim guidelines, at lovdata.no.
- **F, fetched in the search before launch** (2026-11-15; no wall worked around: a challenge page, CAPTCHA, login or bot
  wall stayed not reached): each of the thirty-four sets' texts, with its URL and the sha256 of the text read, is in its
  section of [more-sets.md](more-sets.md), with that section's own reference keys; the candidates', records' and
  unreached finds' URLs are in §3's table of them; and the provider page both S&P texts name [RI-PAGE][ri-page] (§3).

[ri-page]: https://www.ratingsintelligence.com/shariah-screening.html
[bnr-1967]: https://www.banuri.edu.pk/readquestion/144609101967/20-03-2025
[bnr-1599]: https://www.banuri.edu.pk/readquestion/144611101599/17-05-2025
