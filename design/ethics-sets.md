# Ethical sets: activity fields, the published-list block, every set value by value, and their sources

Detail for the core's §3.3a ([../DESIGN.md §3.3a Ethical sets](../DESIGN.md#33a-ethical-sets-new-row-14)), with §3.1's B7 and B11 and §3.6's scaffolds: the activity fields and vocabulary, why B11 is its own block, the publisher sets, the eight ethical items, the BDS lists and law note, the common-concerns pack, the disposal rule for ethical and secular sets with the look-through share for a fund held, worked example (4) with a fund's disposal lines, the `ethics-sfr` scaffold and a disposal value object, the bundles and the setup questions, and the sources fetched for them.
The rules are stated in the core; this file holds the values, menus, examples and sources (OQ 3, 3a, 4b, 4e and 14a-14l in the core's §7).
Four chosen rows shape it: an ethical set is a criteria set like any religious one, `framework: ethical` a label (3a,
§3); each joins as an overlay unless the operator ranks it in the policy at setup (4d (ii)(c), §6); a disposal line is
an estimate, never an amount owed (4e, §3-§4); and no BDS list set ships, the reads staying in the record for a fork to
author from (14g (c), §3), while an operator may tune an ethical set's amounts in their fork, as its own
`<set-id>+local` edition (row 14, §3 and §6).

## 1. B7's activity fields and vocabulary (core §3.1, OQ 14a)

**B7's activity fields and vocabulary (NEW, OQ 14a).** B7 today stores "sector list; the test (core business,
or a revenue share and its denominator); weapons and defence treatment" as prose. The sources disagree on the **test**,
not only the threshold: MSCI Screened excludes any tie to controversial weapons, but tobacco by producer status or at 5% of aggregate revenue across its chain
[MSCI-SCR][msci-screened] F; USCCB excludes a company whose "primary purpose" is gambling, and pornography only where it is
the "sole purpose" [USCCB][usccb] F. Two sets with the same sector name can screen different companies, exactly as "30%
vs 33%" does on B2 (§3.5). So, under 14a (a), B7 stores the test as data, one entry per excluded activity:

| Field | Values | Meaning |
|---|---|---|
| `activity` | an id from the activity vocabulary (below) | what is excluded |
| `test` | `any_tie` \| `producer` \| `sole_purpose` \| `primary_purpose` \| `revenue_share` \| `pooled_revenue_share` \| `count` | the kind of measurement; each set's own word, never upgraded |
| `share` | `{numerator_classes, denominator: total_revenue \| total_income \| segment_revenue, comparator, threshold}` | only for `revenue_share`, and for `pooled_revenue_share` (the one entry `act_all_listed`: the listed activities together), which adds `open_classes` and, beside `share`, `no_line` |
| `count` | `{metric, comparator, threshold, scope_rule}` | only for `count` (the mass-ownership activity; GPFG's two thermal-coal counts, NEW) |
| `chain` | subset of `production`, `distribution`, `retail`, `supply`, `licensing`, `services` | which links of the activity's chain count; MSCI's tobacco screen counts "production, distribution, retail, supply and licensing" [MSCI-SCR][msci-screened] F |
| `entity_scope` | `consolidated` (default) \| `consolidated+controlled_funds` \| `look_through ≥ <x>%` | whose activity is the issuer's: its consolidated group; also the funds it controls; or also minority stakes at or above x% |
| `exceptions` | list, each with its source | e.g. USCCB's firearms exception: "only manufacture firearms for hunting and/or legitimate military or law enforcement" [USCCB][usccb] F |
| `types` (NEW, optional) | list, as the set's text names them | the named kinds an entry covers, such as GPFG's eight weapon types (biological, chemical and nuclear weapons, non-detectable fragments, incendiary weapons, blinding laser weapons, anti-personnel mines, cluster munitions) [GPFG-INT][gpfg-int] F; the vocabulary's own ids follow MSCI's lists, which add depleted uranium and differ on mines, so a set's `types` are its own text's, never mapped onto another set's |
| `readings` (optional) | list from `criteria/blocks.json` `b7_readings`: `largest_segment`, `over_half`, `described_line`, `not_named` | only on an open `primary_purpose`: the readings compared, where they are not the usual two (largest segment; more than half of revenue). Decided only where all agree |
| `status`, `term_id`, `interim` | as §3.6 | an undefined word in the text (USCCB's "primary purpose") is an `open` term with an interim |

`primary_purpose` and `sole_purpose` are the texts' own words and are not given a percentage by the template. Where a
text leaves one undefined, the package carries it as an open term (`USCCB-Q1: primary purpose`), and its interim is
§C5's: compute both readings (largest revenue segment; more than half of revenue), decided only where both agree.

**B7 fields the more sets need (NEW, proposed, joining at core §8.3 step 4; the sets: [more-sets.md](more-sets.md)).**
- `test: stated_objective`: the issuer's charter (memorandum, articles or certificate of incorporation) names the activity
  as an objective, read from its purpose clause with its E-id; narrower than `any_tie` (`cham-bank-shares`; `kib-shares`'
  articles check and `pex-alquds-islamic`'s Art. 4(4) use the same field).
- `unless: issuer_shariah_board` on an entry: the activity is not excluded where a Shariah board supervises the issuer
  (`snb-capital`'s insurers; `ftse-idealratings`' 4.4 fits it).
- Two tests on one entry, either failing: `primary_purpose`, or a cumulative `revenue_share` (`derayah-opportunistic`);
  NEW only if `msci-islamic-m`'s package does not already model "directly active in, or more than 5% of revenue from".
- `entity_scope` gains `consolidated+associates+legal_entity_shareholders`, the first scope that looks up to shareholders
  (`tkbb-shares`).
- `chain` gains `hospitality` and `airline` (`tkbb-shares`) and `consumption` (`bse500-shariah`); `tkbb-shares`' `trade`,
  `wholesale` and `financing` are either mapped to `distribution` and `services` or added beside them (open).
- Shared exception ids, each sourced per set: `medical` (`act_narcotics`, `act_genetic_alteration`: `tkbb-shares`,
  `egx33-shariah`), `medical_research` (`derayah-opportunistic`, `derayah-saudi-equity`, `askimam`), `islamic_window`
  (`derayah-opportunistic`, `derayah-saudi-equity`, `askimam`), `halal_certificate` (`act_hotels`: `bbi-sase`), and
  `dual_use_components` and `dual_use_ai`, the second with a `defence_sales_share` input (`saturna-amana`).

**The activity vocabulary (NEW, a closed list in `blocks.json`).** Each id maps to the revenue classes of the line
vocabulary's last row (`rev_<sector>`, filled from the filing's segments with E-ids), or, for `count`, to a NEW count
input. Seven ids are marked proposed: S&P Shariah's and DJIM's B7 need five, and `msci-screened`'s two more
(`act_oil_gas_arctic`, `act_palm_oil`); each joins the list, with its revenue classes, when core §8.3 step 4 builds a
package that uses it:

| Activity id | What it is | Measured from | Already in a religious set's B7 (§3.2-§3.3) |
|---|---|---|---|
| `act_weapons_controversial` | cluster munitions, landmines, depleted-uranium, biological and chemical weapons, blinding lasers, non-detectable fragments, incendiary weapons (MSCI's list) [MSCI-SCR][msci-screened] F | `rev_weapons_controversial`; `any_tie` evidence (a filing or a list) | DIC: non-defensive weapons; MSCI Islamic: weapons; DJIM: weapons deployed other than for defence, spyware and offensive components (`DJIM-Q6`); S&P Shariah: none; GPFG: developing or producing the eight types its guidelines name, or key components (`producer`, NEW `types`) [GPFG-INT][gpfg-int] F |
| `act_weapons_nuclear` | the template's own list (NEW), the widest reading a set may name: warheads, whole missiles, exclusive components and delivery platforms; a set whose text names fewer kinds lists them in `types` (MSCI Screened: warheads, whole missiles, and components developed or significantly modified for exclusive use in them [MSCI-SCR][msci-screened] F) | as above | as above (GPFG's nuclear type among its eight) |
| `act_weapons_conventional` | weapons and weapon systems not above | `rev_weapons` | DIC: offensive-weapons revenue is prohibited income (determination §5) |
| `act_defence_non_weapon` | military contracting other than weapons (electronics, services, platforms without weapons) | `rev_defence_non_weapon` | DIC: never fails on its own (§5); MSCI Islamic: excluded, defence electronics included; DJIM: not excluded (defence itself is not, `DJIM-Q6`); S&P Shariah: not excluded (no weapons or defence entry); `fr-idealratings`: excluded (its list names defence, `FRIR-Q2`) |
| `act_firearms_civilian` | firearms and small-arms ammunition for civilian markets | `rev_firearms_civilian` | none |
| `act_music` (NEW, proposed) | producing or distributing music content | `rev_music` | S&P Shariah and DJIM (under adult entertainment); MSCI Islamic, the two FTSE sets, `fr-idealratings` and DFM (criteria-detail §3, "Activity ids these two sets need") |
| `act_cinema_film` (NEW, proposed) | cinemas, and conventional films and shows | NEW `rev_cinema_film` | as `act_music` |
| `act_advertising_excluded` (NEW, proposed) | advertising of goods and services a set excludes (pork, alcohol, gambling, tobacco, conventional finance) | NEW `rev_advertising_excluded` | S&P Shariah (`SPSH-Q6`) |
| `act_gold_silver_deferred` (NEW, proposed) | trading gold and silver as cash on a deferred basis | NEW `rev_gold_silver_deferred` | S&P Shariah |
| `act_spyware` (NEW, proposed) | spyware and offensive components and systems | NEW `rev_spyware` | DJIM, within its non-defence weapons entry (`DJIM-Q6`) |
| `act_banking_interest` | deposit-taking and lending at interest | core business (`primary_purpose`) and `rev_interest` | DIC (interest-based finance), FCNA, PSX–Meezan, MSCI Islamic, S&P, DJIM; and B1-B3 |
| `act_insurance_conventional` | insurance underwriting other than takaful | core business | FCNA, PSX–Meezan, MSCI Islamic ("conventional financial services") and DJIM (its conventional financial services name insurance); S&P Shariah (financial services, Islamic insurers excepted); `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac` and `dfm-shares` (conventional insurance); `ojk-des` (risk trading with *gharar* or *maisir*, conventional insurance its example); not named in DIC's or AAOIFI's cells (§3.2) |
| `act_tobacco`, `act_cannabis_recreational`, `act_alcohol`, `act_gambling`, `act_adult_entertainment`, `act_pork` | as named | `rev_<id>` | see §3.2-§3.3 per set |
| `act_food_non_kosher_species` | producing or processing pork, shellfish, or other species the kosher rules forbid | `rev_food_species` lines | pork only, in every religious set. No shipped set uses it (no kosher package ships, row 14e, §3.3a); it serves a user-authored set |
| `act_coal_thermal_mining`, `act_coal_thermal_power`, `act_oil_gas_unconventional` | MSCI's definitions [MSCI-SCR][msci-screened] F: thermal coal mined and sold to external parties (lignite, bituminous, anthracite and steam coal), not metallurgical coal, coal mined for its own power generation, intra-company sales or coal trading; power generated from thermal coal; unconventional oil and gas from oil sands, oil shale, shale gas, shale oil, coal seam gas and coal bed methane, never conventional production, Arctic included | `rev_<id>` | none (GPFG, for mining companies and power producers: thermal coal at ≥ 30% of income or of operations, `revenue_share`, or more than 20,000,000 tonnes a year or more than 10,000 MW of capacity, `test: count` on NEW count inputs `count_coal_thermal_tonnes_per_year` and `capacity_coal_thermal_mw` [GPFG-INT][gpfg-int] F) |
| `act_oil_gas_arctic` (NEW, proposed) | oil and gas production north of the 66.5 latitude, onshore or offshore (MSCI's definition [MSCI-SCR][msci-screened] F) | NEW `rev_oil_gas_arctic` | none |
| `act_palm_oil` (NEW, proposed) | producing palm oil [MSCI-SCR][msci-screened] F | NEW `rev_palm_oil` | none |
| `act_prisons_private` | operating correctional facilities for profit | `rev_prisons_private` | none |
| `act_lending_predatory` | high-cost consumer lending | `rev_lending_high_cost`; the definition is an open term of every set that uses it | interest-based finance covers it under every religious set |
| `act_animal_testing_nonmedical` | testing on animals for cosmetic, household or industrial products | policy evidence, not revenue (below) | none |
| `act_abortion_euthanasia`, `act_contraceptives`, `act_embryonic_research` | USCCB's Policies I.1, II.11 and its embryonic stem-cell section [USCCB][usccb] F | `any_tie` and `rev_<id>` | none |
| `act_sfr_mass_ownership` | owning large numbers of single-family homes to rent (never a named company) | NEW count input `count_sfr_homes_owned`, from the filing, with its E-id | none |

**Activity ids the more sets need (NEW, proposed, joining at core §8.3 step 4; the sets: [more-sets.md](more-sets.md)).** Beside them the sets use, as proposed above, `act_cinema_film`, `act_music`, `act_advertising_excluded` and `act_gold_silver_deferred`; each mapping is settled with the vocabulary at step 4:

| Activity id | What it is | Measured from | The sets that need it |
|---|---|---|---|
| `act_food_non_halal` | producing or selling food and drink that is not halal (pork, non-halal meat and its products) | `rev_<sector>` | `sec-srilanka`, `cmda-maldives`, `bbi-sase`, `musaffa`, `meethaq-oman`, `edge-alamin`, `egx33-shariah`, `darulifta-deoband`, `secp-sgr`, `riyad-capital`, `derayah-saudi-equity`, `derayah-opportunistic`, `bse500-shariah`, `askimam` (`sc-malaysia-sac` too). The proposed `act_meat_non_halal` and `act_food_beverage_non_halal` are reconciled into it; TASIS's unqualified "poultry & meat products" (`nifty-tasis`) is computed both as this and as `act_meat_poultry` (`NTASIS-Q8`) |
| `act_meat_poultry` | all meat and poultry, halal or not | `rev_<sector>` | `taurus-ethical` (its own exclusion), kept apart from `act_food_non_halal` |
| `act_narcotics` | narcotics and addictive drugs other than medical use, recreational cannabis included | `rev_narcotics` | `iifa-oic`, `nifty-tasis`, `taurus-ethical`, `edge-alamin`, `hfc-palestine`, `secp-sgr`, `bse500-shariah`; with `exceptions: [medical]`, `tkbb-shares` and `egx33-shariah` |
| `act_financial_services_conventional` | conventional lending, insurance, leasing, factoring, brokerage and asset management | core business and `rev_<sector>` | `tkbb-shares`, `taurus-ethical`, `derayah-opportunistic`, `pex-alquds-islamic`, `bse500-shariah`, `askimam` |
| `act_broking_noncompliant_securities` | broking or trading non-compliant securities | `rev_<sector>` | `sec-srilanka` (`sc-malaysia-sac`'s share trading too) |
| `act_publishing_immoral`, `act_lodging_entertainment_immoral` | publishing, and lodging or entertainment, contrary to Islamic morals | `rev_<sector>` | `tkbb-shares` |
| `act_environmental_major_harm` | activities causing major environmental harm | an open term in each set | `tkbb-shares`, `egx33-shariah` (`status: open`) |
| `act_genetic_alteration` | altering human or animal genes outside medical uses | `rev_<sector>` | `tkbb-shares`, `egx33-shariah`, `derayah-saudi-equity`, `derayah-opportunistic`, `askimam` |
| `act_human_cloning` | human cloning | `rev_human_cloning` | `musaffa`, `derayah-opportunistic`, `askimam`; reconciled with `act_embryonic_research`, which gains `types: [human_cloning, embryo_sex_selection]` (`egx33-shariah`): one id |
| `act_tourism` | tourism the set excludes | `rev_<sector>` | `nifty-tasis` |
| `act_media_broadcasting_content` | broadcasting and media content the set excludes (television and radio channels) | `rev_<sector>` | `nifty-tasis`, `taurus-ethical`, `egx33-shariah`, `edge-alamin`, `derayah-saudi-equity`, `derayah-opportunistic`, `askimam` |
| `act_entertainment_vulgar` | vulgar or indecent entertainment | `rev_<sector>` | `taurus-ethical`, `bse500-shariah` |
| `act_adult_media` | indecent newspapers and magazines | `rev_adult_entertainment` | `bisb-bahrain` (`BISB-Q4`); a new id, or mapped to `act_adult_entertainment` (open) |
| `act_hotels`, `act_hotels_prohibited_services` | hotels; and the narrower hotels and restaurants earning from alcohol, gambling or adult entertainment | `rev_<sector>` | `act_hotels` with sourced `exceptions` (`halal_certificate`: `bbi-sase`); the narrower id: `msx-shariah`, `bisb-bahrain`, `edge-alamin`, `riyad-capital` |
| `act_leather` | leather goods | `rev_<sector>` | `taurus-ethical` |
| `act_animal_products`, `act_animation_content` | animal products, and animation content | `rev_<sector>` | `taurus-ethical` (`TAUR-Q1` only) |
| `act_debt_trading` | trading in debt | `rev_debt_trading` | `alrajhi-capital`, `egx33-shariah` |
| `act_bond_fund_conventional` | conventional bond funds | core business | `alrajhi-capital` |
| `act_currency_deferred` | deferred trade in currencies | `rev_<sector>` | `egx33-shariah` (`dfm-shares` needs it too) |
| `act_human_trafficking` | human and organ trafficking | `rev_<sector>` | `egx33-shariah` |
| `act_military_ai` | military artificial intelligence | `rev_military_ai`, with a `defence_sales_share` input | `saturna-amana` |
| `act_fossil_fuel_extraction_refining` | fossil-fuel extraction and refining, wider than the thermal-coal and Arctic ids | `rev_fossil_fuel` | `saturna-amana` |
| `act_idols_statues` | making, owning or trading complete statues | `rev_<sector>` | `hfc-palestine` |
| `act_crypto` | mining and trading crypto-currencies and NFTs | `crypto_income`, `crypto_assets` | `hfc-palestine` |
| `act_network_marketing` | network (multi-level) marketing and fictitious-contract schemes | core business | `hfc-palestine`; `edge-alamin`'s MLM schemes map to it (proposed) |
| `act_banking_islamic`, `act_takaful` | Islamic banking and takaful, named so a set can permit them by name | core business | `darulifta-deoband` (`DEOB-Q7`) |

**An activity a filing cannot settle** (kosher certification would be another; no kosher package ships, row 14e).
- `act_animal_testing_nonmedical`: the evidence is a company's policy (a fixed cut-off date, its suppliers' ingredients),
  not a revenue line. Ethical Consumer rates exactly that: a fixed cut-off date and supply-chain checks score highest,
  and testing mostly happens on ingredients at supplier level [EthCon][ethcon] F. The test is `any_tie` on a sourced
  policy statement, the rating publisher named on the E-line as `THIRD-PARTY EST`.

## 2. Why B11 is a new block, not B8 (core §3.1, OQ 14l)

**Why B11 is a new block, not B8.** B8 measures the company's own conduct toward counterparties, from its filings
("supply to oppressive regimes"). B11 measures something else: whether a named publisher's dated list names the
company. The evidence is the list, and its caveats travel with it. The UN human rights office's database, for example,
says its update *"does not purport to constitute a judicial or quasi-judicial process of any kind"* (para. 19)
[OHCHR-DB][ohchr-db] F. A set that reads
a list repeats the list's judgement; it does not make one. `gpfg-ethics` uses B11 at launch for Norges Bank's list
of excluded and observed companies, matched by legal name since the list carries no ISIN or LEI ([criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)), so the block is not BDS-specific: B11 stays (OQ 14l (a)) though no BDS list set ships (14g (c)), and it is tested on a fixture list set (§4). **Lists are held by reference (NEW rule, OQ 14l):** a package stores the list's URL,
edition and hash and the match rule, never the names on it. The fork fetches the list at screening time, so central never
carries a company list it did not research (§4.1).

## 3. The ethical sets, value by value (core §3.3a)

The ethical packages are catalogued below by set id: five scaffolds on B7 (`ethics-banking`, `ethics-defence`,
`ethics-insurance`, `ethics-sfr`, which measures single-family homes owned, and `ethics-weapons`), the common-concerns
pack; no list set on B11 ships (the BDS reads stay in the record, below), and no kosher package ships (the note below the catalogue). Every set below is
opt-in, and central holds the definitions, never a verdict: a fork computes its verdicts with the sets it opted into
(core §3.7) and exports none, except inside a set-scoped finding under one set, which code recomputes (core §4.2
step 4). Row 3 makes opt-in true of every set of any kind; what an operator who
chooses only ethical sets gets is §6's. Invented instruments here use
`EX-ETH<n>`, so they cannot collide with `EX-CO1`-`EX-CO5`, and a fund `EX-ETF<n>`.

**Two kinds of package.**
- **Publisher sets** (`authority: publisher`, as §3.6 defines it): every value is a publisher's text, quoted, with its
  edition. Under OQ 14b (chosen): `usccb-sri@0.1.0` (`edition: 2021-11`, `framework: religious`, Catholic), shipped,
  its edition shown current; `msci-screened@0.1.0` (`edition:
  2026-02`, `framework: ethical`), read in full and shown current, a candidate, not shipped: four of its screens and its unrated rule rest on MSCI's own assessments and its GHG step on its parent index, which a fork cannot measure (core §3.3's quality rule; the Status row below); and the
  existing `gpfg-ethics` (§3.3; read in full: [criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)).
- **Scaffolds** (`authority: template`, `values: scaffold`, NEW): central defines the activity, the test, the denominator
  and the sources, and leaves the threshold `status: open` with **no interim** (OQ 14d). Onboarding offers a menu of the
  published values that exist, each with its source, plus "my own value"; the operator's choice is written to the fork,
  and the fork's copy becomes `authority: user`, labelled user-authored on every verdict, and never leaves the fork
  (§3.6). A scaffold with its threshold still open cannot be enabled (`ethics_threshold_authored`, §6.3).

`framework: ethical` is NEW beside `religious` and `secular` (manifest §2.2, OQ 14k): a set that excludes activities and
may carry, at most, a disposal rule (B5 with `label: disposal`, "Disposal (B5)" below), with no ratio or conduct blocks.
Its B1-B4, B6, B9 and B10 are `—`, and its B5 is `—` unless the operator adds a disposal rule. 14k's type check reads
accordingly: "an ethical set adds exclusions, and at most a disposal rule". **It is a label, not another kind of
module** (3a, 14k (a)): an ethical set is a criteria set like any religious one, with the same package schema (§5's
manifest is `layer: criteria`, `kind: set`, as every set's is), the same opt-in, and the same count as a choice (an
operator who chooses only ethical sets has chosen, so DIC does not apply, §6); the label lets the overlay check run by
type. Every one carries `binding: overlay` and is opted in as an **overlay** (`OVERLAYS:`), applied after the screening
status, with one set or under any multi-set policy, nested ones included (§3.7; OQ 4d (ii)), unless the operator ranks
it in the policy at setup (4d (ii)(c), §6): a ranked ethical set is a leaf like a screening set and is not on
`OVERLAYS:`. An overlay adds no purification amount; it may add a disposal amount, printed as its own line. So is
`usccb-sri`: `framework: religious`, but it too only excludes, and its text states no B5.

**Built, 2026-12-27: `usccb-sri@0.1.0` on the edition of November 2026.** The bishops approved a new text on 2026-11-18, so the USCCB
column below, read from the 2021 edition, is history where they differ; the package is the record. New in 2026: AI (Policy II.12, with five
named areas) and private prisons (III.7), and more kinds of assisted reproduction (I.3). Also in the package and missing below: embryo
research, cloning. Two choices differ from the table: weapons are `producer`, since the text says "any revenue from the production of"
and a tie alone is wider than that; and contraceptives are two activities, `act_contraceptives` (made) and `act_contraceptives_sale`
(above 10% of revenue), since an entry holds one test. The vocabulary gains those and `act_assisted_reproduction`, `act_human_cloning`,
`act_gender_transition` and `act_ai_excluded_uses`.

**The publisher sets** (F unless marked):

| Block | **USCCB**, Socially Responsible Investment Guidelines, November 2021 [USCCB][usccb] | **MSCI Screened Indexes**, February 2026 [MSCI-SCR][msci-screened] |
|---|---|---|
| B7 weapons | `act_weapons_controversial` + `act_weapons_nuclear`: `any_tie`, "any revenue from the production of weapons inconsistent with Catholic teaching on war" (Policy III.1), its examples biological and chemical weapons, landmines, nuclear weapons and weapons of mass destruction; the list ends "etc.", an open term | `act_weapons_controversial`: `any_tie`, "All companies with any tie to Controversial Weapons" (p. 11), the seven types of the vocabulary row (§1), the tie "as defined by the methodology of the MSCI Ex-Controversial Weapons Indexes" (p. 11), a methodology not read, so the tie's reach is an open term when the package is built; `act_weapons_nuclear`: `producer`, `types` warheads, whole missiles and exclusive components: "All companies that manufacture nuclear warheads and/or whole nuclear missiles" (p. 11), and components that were "developed or are significantly modified for exclusive use in nuclear weapons (warheads and missiles)" (p. 11) |
| B7 firearms | `act_firearms_civilian`: `producer`; exception: companies that "only manufacture firearms for hunting and/or legitimate military or law enforcement organizations" | `act_firearms_civilian`: `producer` for civilian markets ("It does not include companies that cater to the military, government, and law enforcement markets", p. 11), and `revenue_share` ≥ 5%, `chain` production, distribution and retail: "deriving 5% or more aggregate revenue from the production and distribution (wholesale or retail) of firearms or small arms ammunition intended for civilian use" (p. 11) |
| B7 tobacco, cannabis, gambling | `primary_purpose` (Policy III.3: "whose primary purpose is to derive revenue from gambling or the production of tobacco or the recreational use of cannabis"); "primary purpose" undefined: `USCCB-Q1` | tobacco: `producer`, and `revenue_share` ≥ 5%, `chain` production, distribution, retail, supply and licensing: "deriving 5% or more aggregate revenue from the production, distribution, retail, supply and licensing of tobacco-related products" (p. 11); cannabis and gambling: `—` |
| B7 adult entertainment | `sole_purpose` (Policy II.5: "whose sole purpose is to appeal to an indecent interest in sex") | — |
| B7 life issues | `act_abortion_euthanasia`: `any_tie` on "direct participation" (Policy I.1); `act_contraceptives`: manufacture, or "more than 10% of their revenue from the sale of contraceptives" (Policy II.11); Policy II.8's gender-surgery exclusion | — |
| B7 coal and fuels | — (engagement only in the fetched text) | `act_coal_thermal_mining` + `act_oil_gas_unconventional`, one `revenue_share` ≥ 5% over the two together (the text's "aggregate"): "deriving 5% or more aggregate revenue (either reported or estimated) from thermal coal mining and unconventional oil and gas extraction" (p. 11), each as MSCI defines it (p. 12; §1); `act_coal_thermal_power`: ≥ 5%, "5% or more revenue (either reported or estimated)" from thermal coal-based power generation (p. 12); Arctic oil and gas: the table below |
| B8 counterparty | — (Policy III.2: engagement, not exclusion) | none on B8: the UN Global Compact and controversy screens are MSCI's own assessments, not conduct read from the filings (the table below) |
| Predatory lending | **engagement, not exclusion**: the "10% or more of revenue from predatory lending" line is footnote 48 to Policy IV.5, which says the USCCB "will encourage companies". A package must not turn it into an exclusion. | — |
| Status | shipped, `status: active` (OQ 14b, chosen): `usccb-sri@0.1.0`, `edition: 2021-11`, read in full; its PDF's link names its edition, and its guidelines pages answered 403 on 2026-11-15 (not reached), but USCCB's own current Financial Reporting page, read the same day as its list of editions, shows the edition current by core §3.3's second test: the page, kept up to date (audited statements through 2025; a guide "Updated October 2024"), links only one investment-guidelines document, "Socially Responsible Investment Guidelines 2021", the PDF read [USCCB-FIN][usccb-fin] F | a candidate, not shipped: `msci-screened@0.1.0`, `edition: 2026-02`, read in full, with its one-pager (§7). **Current:** MSCI's methodology picker, asked for "Screened" on 2026-11-15, served `MSCI_Screened_Indexes_Methodology_20260217.pdf` as the latest, core §3.3's first test. **Not shipped:** a fork can apply only the eight business-involvement screens; the UN Global Compact screen, the three controversy flags and the unrated rule are MSCI Solutions' own assessments, carried by no public list read (`N/A·NOT SOURCED`), and the GHG step is relative to the parent index, which a holdings screen does not have (the table below). A line a fork cannot measure is never a pass (core §3.7), so applied as written the set would hold every name. **The name:** "As of February 3, 2025, the MSCI ESG Screened Indexes have been renamed to MSCI Screened Indexes" (p. 17); the one-pager keeps the old name for indexes that "follow all the index construction and maintenance rules applied to the MSCI Screened Indexes" (its p. 3), so the set takes the methodology's name |

**`msci-screened`: its other screens, its data and its reviews** (February 2026 [MSCI-SCR][msci-screened] F; page
numbers are the PDF's). The first two are B7 entries on the activity ids §1 proposes. The next six have no block a fork
can fill: four are MSCI's own assessments and one is MSCI's own coverage, which neither B8 (a company's conduct, read
from its filings) nor B11 (a published list; no list of these was read, `N/A·NOT SOURCED`) can carry, and the GHG step
is relative to the parent index.

| Screen | Block and test | As the text states it |
|---|---|---|
| Arctic oil and gas | B7, `act_oil_gas_arctic` (NEW, proposed), `revenue_share` ≥ 5% of revenue | "All companies deriving 5% or more revenue from arctic oil and arctic gas production" (p. 12); the Arctic is geographical, production "north of the 66.5 latitude", onshore or offshore (p. 12) |
| Palm oil | B7, `act_palm_oil` (NEW, proposed), `revenue_share` ≥ 5% of revenue | "All companies deriving 5% or more aggregate revenue from the production of Palm Oil" (p. 12) |
| UN Global Compact | none: MSCI's assessment | excluded where MSCI's UN Global Compact alignment value is Fail: "All companies that fail to comply with the United Nations Global Compact principles" (p. 12; also p. 5). Under MSCI's Global Norms screens a company fails "if it is alleged to be involved in one or more Red Flag controversy cases" on the norms of the OECD, the Global Compact, the UN Guiding Principles or the ILO's principles (p. 4, note 3), as MSCI's Controversies and Global Norms methodology defines them (named, not read) |
| Red Flag controversies | none: MSCI's assessment | excluded at an MSCI Controversies Score of 0: "involvement in controversies that are classified as Red Flags (MSCI Controversies Score of 0)" (p. 4); a Red Flag "indicates an ongoing Very Severe controversy implicating a company directly through its actions, products, or operations" (p. 4); the score "falls on a 0-10 scale" (p. 9) |
| Orange Flag, land use and biodiversity | none: MSCI's assessment | excluded at 1 on that environmental sub-score: "Land Use and Biodiversity controversies that are classified as Orange Flags" (p. 5); an Orange Flag "indicates an ongoing Severe controversy implicating a company directly, or a Very Severe controversy that is either partially resolved or indirectly attributed" to it (p. 5) |
| Orange Flag, supply chain management | none: MSCI's assessment | excluded at 1 on that sub-score: "Supply Chain Management controversies that are classified as Orange Flags" (p. 5), the Orange Flag as above |
| GHG intensity | none: relative to the parent index | "the Indexes target a minimum 30% reduction in carbon emission intensity relative to the underlying Parent Indexes" (p. 3). After the exclusions, while the index's intensity is not 30% below its parent's, "The security with the highest GHG intensity is excluded", one at a time (p. 5); intensity is scope 1, 2 and 3 emissions over enterprise value plus cash, in millions of dollars, a security missing either not considered (p. 13); a security so excluded "will be subject to a 12-month waiting period before it becomes eligible for re-inclusion in the Indexes" (p. 5) |
| Unrated companies | none: MSCI's coverage | "Companies not assessed by MSCI Solutions on data for any of the following" three products, its Controversy Score, Climate Change Metrics and Business Involvement Screening Research, are not eligible (p. 6) |
| ESG rating | — | no rating screen: the exclusions are the business-involvement, norms and controversy screens and the GHG step (pp. 3-5) |
| Data (not a screen) | — | "The Indexes use company ratings and research provided by MSCI Solutions LLC" (p. 4): its Controversies, Business Involvement Screening Research and Climate Change Metrics (p. 9). The fossil-fuel figures rest on "disclosed activities, disclosed revenue and estimates of revenue that are extrapolated from company disclosures and eligible third-party sources (such as NGOs)" (p. 10), so a reading from the filings, with E-ids, may differ from MSCI's where MSCI estimated |
| Reviews (not a screen) | — | "The MSCI Screened Indexes are reviewed on a quarterly basis" (p. 7), effective at the close of the last business day of February, May, August and November, on data "as of the end of the month preceding the Index Reviews" (p. 7); and monthly for the Red Flag and the Global Compact: "Index constituents are reviewed on a monthly basis for the involvement in controversies and for compliance with the United Nations Global Compact Principles" (p. 7), a constituent missing its Controversies Score not deleted then (p. 7) |

**The catalogue** (the B7 scaffolds by set id, then the pack; no B11 list set ships, the BDS row saying why).

| Exclusion | Package | What is measured, and how | Published values on the menu (F) | Where no publisher sets it |
|---|---|---|---|---|
| banking | scaffold `ethics-banking` | `act_banking_interest`, core business; option: all banks, Islamic banks included | every religious set's B1-B3 exclude most conventional banks on the ratios alone; B7 as in the vocabulary table | "all banks" is user-authored |
| defence | scaffold `ethics-defence` | `act_defence_non_weapon` + every weapons activity, `revenue_share` over total revenue, `entity_scope: consolidated` | MSCI Islamic: excluded where "directly active in, or more than 5% of revenue from" its prohibited activities, defence included [MSCI][msci] F (§3.3); USCCB and MSCI Screened: no defence-wide screen | the operator's own share, labelled user-authored |
| insurance | scaffold `ethics-insurance` | `act_insurance_conventional`, core business (`primary_purpose`); option: all insurance, takaful included | every launch screening set but DIC and AAOIFI SS-21 excludes conventional insurers (§3.2-§3.3) | "all insurance" is user-authored |
| single-family homes at scale | scaffold `ethics-sfr` | `act_sfr_mass_ownership`, `test: count` on `count_sfr_homes_owned` at period end, from the filing with its E-id; `entity_scope: consolidated+controlled_funds` (homes in funds the issuer controls count; a passive minority shareholding in a landlord does not) | three published definitions of a large institutional investor in homes, none of them an exclusion rule: the 21st Century ROAD to Housing Act, "a corporation that owns 350 or more single-family homes" in the Senate Banking Committee's summary [ROAD-SBC][road-sbc] F; research GAO cited in 2024, which counted owners of "1,000 or more single-family homes nationwide" [GAO-26][gao-26] F; GAO 2026, "5,000 or more single-family homes and with homes in at least five metropolitan statistical areas" [GAO-26][gao-26] F | the count, if the operator wants none of the three |
| weapons | scaffold `ethics-weapons`, in three tiers the operator picks | tier 1 controversial (`any_tie`); tier 2 + nuclear (`producer`); tier 3 + conventional weapons (`revenue_share`) and, as an option, civilian firearms | tier 1-2: MSCI Screened's definitions; firearms: MSCI Screened's 5%, or USCCB's producer rule and exception; GPFG: the eight weapon types its guidelines name, developed or produced, key components included [GPFG-INT][gpfg-int] F. Tier 3's conventional-weapons share: DIC (offensive weapons are prohibited income, so DIC's B3 5% applies) | tier 3's share, user-authored |
| other concerns | the common-concerns pack (below) | per activity | per activity | per activity |
| BDS | **none ships** (14g (c)); the reads of `bds-ohchr`, `bds-afsc` and `bds-movement` stay in the record (below), so a fork can author a list set on B11 from them | for a list set a fork authors: membership by legal entity at a pinned edition; `entity_scope: consolidated` (a listed parent of a named subsidiary it consolidates); the categories that count are the operator's | the lists themselves (below) | which categories count (e.g. the movement's divestment targets only, or its consumer-boycott targets too) |

**Not in the catalogue: kosher** (row 14e: no published, complete screen was reached for either reading). The `jewish-faith` and `ethics-kosher-food` scaffolds are not shipped. The faith reading: the CJLS of the Rabbinical Assembly ruled in 2025 that individual investors in large public companies "are not obligated to invest only in companies that follow halakhah, either ritually or ethically", while calling it "meritorious" [CJLS][cjls] F, and no published numeric Jewish investment screen was reached. The food reading: the species rules exist ("All shellfish are prohibited"; fish "must have fins and scales" [OU][ou] F), but no investment threshold is published. The user-authored path (§3.6) covers both: the faith reading by walking the blocks with the operator's own authority, the food reading as a user-authored revenue share on `act_food_non_kosher_species` (§3.1).

**The mass-ownership definition, stated as an activity.** The scaffold never names a company. It counts homes. A company
is excluded because its filing shows it owns, or controls through funds it manages, at least the chosen number of
single-family homes held for rent, never because of its name or its reputation. GAO itself warns that "there is no
consistent definition of institutional investor" [GAO-24][gao-24] F, which is why the menu shows three definitions with
their sources and preselects none (OQ 14f). An asset manager whose clients' funds hold minority shares in such landlords
owns no homes under `consolidated+controlled_funds` unless it controls the fund that owns them; a stricter operator can
choose `look_through ≥ <x>%`, labelled user-authored.

**The BDS lists: the record, not shipped (14g (c)).** No BDS list set ships; what was read stays here, so a fork can
author a list set on B11 from it later, opt-in and held by reference, the categories that count the operator's, each
list's caveat printed with every verdict (core §3.3a). B11 and by-reference lists stay (14l (a)), since `gpfg-ethics`
reads Norges Bank's list through B11, and B11 is built and tested on the fixture list set `fixture-b11` (§4). A live list
(`bds-afsc`, `bds-movement`) is served at its publisher's undated link, so each read is current by core §3.3's rule: a
package authored from it reads in full the list's own criteria and caveat, and the fork fetches its entries at
screening, each verdict carrying the snapshot's date and sha256; new entries are not a new edition of the package, a
changed criteria page is. `bds-ohchr` is read in full from a dated edition, which a read of OHCHR's own list of its
editions shows current (core §3.3a), so it is complete and current in the record, for a fork that authors it; a fork
whose package is pinned to it treats a file under the same symbol with another sha256 (an official version, for one) as
a newer edition reported but not read (5d (ii), core §3.3a).

| Set | Publisher and edition | What it lists, in its own terms | Caveat it carries (printed with every verdict) |
|---|---|---|---|
| `bds-ohchr` | UN Office of the High Commissioner for Human Rights, A/HRC/63/20, 25 September 2026 (advance edited version, pinned by the sha256 of the file read, §7; an official version under the same symbol is a new read, core §3.3a) [OHCHR-DB][ohchr-db] F; shown current by OHCHR's own database page, read 2026-11-15, which lists every edition from 2018 to 2026, the last A/HRC/63/20, *"the most recent formal version of the database"* until the next update [OHCHR-PAGE][ohchr-page] F (its session-63 reports page and session-31 database page answered 403 to the fetcher, not reached, §7) | business enterprises involved in the ten "listed activities" set out in paragraph 96 of the independent fact-finding mission's report, by which Human Rights Council resolution 31/36 defined the database (para. 4), among them supplying equipment for building settlements and the wall, surveillance equipment, demolition equipment, security services, transport and other services that maintain settlements, banking and finance that help develop or maintain them, and use of natural resources. Its annex I, list A, holds 214 entries, each with its listed activities by subparagraph, its home State and its type of involvement under the Guiding Principles (contribution or direct linkage, para. 39); this update assessed 126 more enterprises, of which 61 met its standard of "reasonable grounds to believe" (paras. 33, 36). Annex II, list B, holds the 5 whose involvement it found had ceased (para. 37) [OHCHR-DB][ohchr-db] F | not a judicial or quasi-judicial process, and no legal characterisation of the listed activities (para. 19); its assessment period ends on 15 April 2026 (para. 20), and listed enterprises are reassessed only on a request with new information, never on the publisher's own initiative (para. 23); the database excludes activity in the occupied Syrian Golan and Gaza (para. 6) [OHCHR-DB][ohchr-db] F. The pinned edition is the formal report: between reports, on new and reliable information that an enterprise is no longer involved, OHCHR's database page moves it from list A to list B, and the next formal report reflects the change [OHCHR-PAGE][ohchr-page] F, so the page may differ from the pinned edition until then. A name is matched by legal name: the list carries no ISIN or LEI, and its notes give former names |
| `bds-afsc` | American Friends Service Committee, Investigate (a live database, so the edition is a snapshot date and hash) [AFSC][afsc] F | companies with "demonstrated links to Israeli military occupation, apartheid, ethnic cleansing, genocide" and "other grave human rights violations"; it prioritises "companies that are publicly traded"; a divestment shortlist scores companies on salience, culpability and resistance [AFSC-M][afsc-m] F | its inclusion criteria are its own; the published wording is the publisher's, quoted, never the template's |
| `bds-movement` | the BDS movement's corporate targeting guide (dated 6-12-2024 on the page) [BDS][bds] F | four categories: consumer-boycott priority targets, organic grassroots targets it "did not initiate" but "actively supports", pressure targets, and divestment and exclusion targets; selection criteria include "level of complicity", brand recognition and "potential for success" [BDS][bds] F | its selection mixes complicity with campaign criteria (brand recognition, potential for success), so the operator chooses which categories count; the guide calls them its "current top priority" targets, so a snapshot date and hash are kept |

**A neutral note on law (NEW; it goes with any BDS list set a fork authors, printed before its yes).** Some US states restrict boycott-based decisions by state
bodies. Texas, for example, defines "boycott Israel" in Government Code §808.001 and applies its investment chapter to
named state retirement systems and the permanent school fund [TX-808][tx-808] F; the Jewish Virtual Library counts "38
states" with laws, executive orders or resolutions, mostly on state contracts, some on public pension funds [JVL][jvl] F.
The tool records the operator's choice and gives no legal advice. Outside the US: `N/A·NOT SOURCED`. Court rulings on the
state laws were not researched. An operator who manages public money is told to take advice before enabling a list set.

**The common-concerns pack.** Each line is its own toggle, so a user takes only what they want:

| Concern | Activity | Published values on the menu (F) | Otherwise |
|---|---|---|---|
| tobacco | `act_tobacco` | MSCI Screened: producer, and ≥ 5% aggregate revenue [MSCI-SCR][msci-screened]; USCCB: primary purpose [USCCB][usccb]; GPFG: producer [GPFG-INT][gpfg-int] | user-authored |
| thermal coal and unconventional oil and gas | `act_coal_thermal_*`, `act_oil_gas_unconventional` | MSCI Screened: ≥ 5% of revenue from thermal coal mining and unconventional oil and gas extraction together, and ≥ 5% from thermal coal power [MSCI-SCR][msci-screened]; GPFG, for mining companies and power producers: ≥ 30% of income or of operations from thermal coal, more than 20 million tonnes a year, or more than 10,000 MW of capacity [GPFG-INT][gpfg-int] | user-authored |
| controversial and nuclear weapons | tier 1-2 of `ethics-weapons` | as above | — |
| civilian firearms | `act_firearms_civilian` | MSCI Screened: producer, and ≥ 5%; USCCB producer with exception | user-authored |
| private prisons | `act_prisons_private` | Wespath lists "privately-operated correctional facilities" among its ethical exclusions, with no threshold on the page [Wespath][wespath] F | the share, user-authored |
| predatory lending | `act_lending_predatory` | none as an exclusion (USCCB's 10% is engagement, above) | definition and share, user-authored |
| adult entertainment | `act_adult_entertainment` | USCCB: sole purpose; Wespath: category, no threshold | user-authored |
| gambling | `act_gambling` | USCCB: primary purpose; Wespath: category | user-authored |
| alcohol | `act_alcohol` | Wespath: category, no threshold; every religious set (§3.2) | user-authored |
| recreational cannabis | `act_cannabis_recreational` | USCCB: primary purpose; GPFG: producer, recreational use | user-authored |
| animal testing (non-medical) | `act_animal_testing_nonmedical` | Ethical Consumer's policy rating (a fixed cut-off date, supplier checks) [EthCon][ethcon] | the pass mark, user-authored |
| norms violations | B8 | MSCI Screened: UN Global Compact non-compliance, MSCI's own assessment, carried by no public list read (§3) [MSCI-SCR][msci-screened]; GPFG's eight conduct criteria, followed through Norges Bank's list on B11, never computed [GPFG-INT][gpfg-int], [NBIM][nbim] | — |

**Where these exclusions are already covered** (so a religious-set user may not need a new set):

| Exclusion | DIC | FCNA | AAOIFI SS-21 | PSX–Meezan | MSCI Islamic | GPFG |
|---|---|---|---|---|---|---|
| banking | interest-based finance (B7), and B1-B3 | conventional financial services, bank | not enumerated; B1-B3 | conventional banks, leasing | conventional financial services | — |
| insurance | **not named** in §3.2's cell (DIC 245) | conventional financial services, insurance | not enumerated | insurers | conventional financial services | — |
| weapons | non-defensive weapons; offensive-weapons revenue is prohibited income | **weapons not excluded** | — | explosives, on ethical grounds | defence and weapons | the eight named types (nuclear weapons and cluster munitions among them), producer |
| defence | **never fails alone** | not excluded | — | — | excluded, defence electronics included | — |
| kosher food | pork only | pork only | — | pork, haram meat | pork | — |
| single-family homes at scale, BDS | none | none | none | none | none | none |

So banking is excluded by every religious set (and B1-B3 exclude most banks anyway), while in this table's cells
conventional insurance is named only by FCNA, PSX–Meezan
and MSCI Islamic; every other launch screening set names it too (the eight below), so among the first 13 only DIC and AAOIFI
SS-21 do not. Whether DIC's texts exclude conventional insurance elsewhere is not in the public REFERENCE files read;
that is a determination for `dic-screen`, not this section.

The four NEW religious sets ([criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33),
OQ 5a) cover more of these exclusions: banking in all four (`ftse-yasaar`'s conventional finance, `ftse-idealratings`'
conventional financial services, `sc-malaysia-sac`'s conventional banking and lending, `dfm-shares`' interest-based
finance); insurance in all four (`ftse-yasaar`'s conventional finance names it: "non-Islamic banking, finance and
insurance", 4.3.1 A, re-read 2026-11-14; `ftse-idealratings`, `sc-malaysia-sac` and `dfm-shares` name it too); weapons in `ftse-yasaar` (weapons, arms and
defence manufacturing), `ftse-idealratings` (defence and weapons, defence electronics included) and `dfm-shares` (weapons
"against law of the land", an open term); defence as a whole in `ftse-yasaar` and `ftse-idealratings`; pork in all four;
single-family homes at scale and BDS in none.

`s-and-p-shariah`, `djim`, `fr-idealratings` and `ojk-des` ([criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33))
cover them too: banking in all four (S&P Shariah's and DJIM's financial services, `fr-idealratings`' conventional
financial services, `ojk-des`' usurious financial services); insurance in all four (S&P Shariah's financial services,
Islamic insurers excepted; DJIM's conventional financial services, which name insurance; `fr-idealratings`'
conventional insurance; `ojk-des`' risk trading with *gharar* or *maisir*, conventional insurance its example); weapons
in DJIM (weapons deployed other than for defence, `DJIM-Q6`) and `fr-idealratings` (defence); defence as a whole in
`fr-idealratings` only; pork in all four; single-family homes at scale and BDS in none.

The thirty-four sets the search before launch read ([more-sets.md](more-sets.md); all thirty-four ship) are not mapped item by item
here: each section's B7 row names the activities it excludes, and §1 the ids they need.

**Tuning an ethical set's amounts in a fork (NEW, row 14).** The rule is the core's (§3.3a); this is how it reads on
these sets. In their own fork an operator may change an ethical set's amounts: a revenue share, a count, a threshold.
The changed set is the fork's own edition: it extends the published one (`extends: <set-id>@<semver>`, each changed
field an `overrides` entry with the old value, the new one and `source: user-authored`, core §3.6), it is `authority:
user`, and its id carries the fork's mark, `<set-id>+local`, on `SETS:`, `OVERLAYS:` (or the policy line, if ranked),
the ledger columns, `Sets at buy` and every report. Every verdict line under it prints the operator's values, never the
publisher's: "`FAIL — <set-id>+local (your value, tuned <date>)`". A new version of the published set reaches the tuned
edition as a proposed diff in the fork, never a silent change to its verdicts (core §3.6). A tuned value reaches central
only as a new set, through §5's set row with its own sources; the `/contribute` path refuses an `authority: user` set
(core §4.1). Setup offers the tuning when a publisher set among the overlays is chosen (§6); filling a scaffold's open value is not tuning (core §3.3a). *Example:* an operator keeps `gpfg-ethics`
but excludes a mining company from 10% of its income from thermal coal, not GPFG's 30%. The fork's copy is
`gpfg-ethics+local`: `extends: gpfg-ethics@0.1.0`, one `overrides` entry on that B7 entry's income share (old ≥ 30%,
new ≥ 10%, `source: user-authored`), `authority: user`. An invented miner, `EX-ETH7`, with 18% of its income from
thermal coal and well under 20 million tonnes a year, prints "`FAIL — gpfg-ethics+local (your value, tuned <date>)`",
never `GPFG criterion met`, the line form kept for GPFG's own values
([criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)).

### Disposal (B5) on ethical and secular sets, and a fund held (NEW, OQ 4b, 4e)

Row 4b sets two rules. For purification, the tool computes and prints each set's amount, and q.12 picks which is
owed, none preselected. And, NEW, a set whose `framework` is not `religious` may carry a B5 rule, labelled `disposal`,
with the fields below; on a fund held, its amount is computed from the fund's holdings file. The rule is the core's
(§3.1's B5 row, §3.7's purification and disposal paragraph); this is its detail. The sub-questions (which profit, which
holdings date, which companies, the attribution, the label) are 4e, chosen at its defaults, with a disposal line
worded as an estimate, as far as the tool can compute, never an amount owed (the ledger paragraph below). Every value
marked "4e's default" below is its chosen value.

**NEW fields on B5**, beside its base, who owes it and its gains rule (the core's §3.1 B5 row names every one):

| Field | Values | Meaning |
|---|---|---|
| `label` | `purification` when the set's `framework` is `religious`; `disposal` otherwise | the word on every line and ledger heading; NEW check `b5_label_matches_framework` refuses `purification` on a set that is not `religious` |
| `attribution` | `revenue_share` (the religious sets today: the impermissible share of a company's income); `whole_company` (NEW: the whole profit attributable to an excluded company counts); `activity_share` (NEW, optional: only the excluded activity's share of that company's revenue counts) | what share of a holding's profit counts |
| `profit`, `loss_rule` | distributions, realised gains, or both; each sale's loss floored at zero, or netted within the year | 4e (i); never an unrealised gain |
| `holdings_date` | the latest holdings file on or before the event, with `max_age_days`; the file at the end of the holder's period; an average across the holding period | 4e (ii), for a fund held |
| `companies` | those the set excludes, evaluated on every constituent; only those the operator names; the operator's names plus any constituent the fork's screen ledger already marks `FAIL` under the set | 4e (iii) |

**Which sets may carry it.** A `framework: ethical` set may carry B5 with `label: disposal`, and nothing else beyond its
exclusions; a `secular` set keeps the blocks its text or its operator gives it (a user-authored secular set may have ratio
blocks, which make it a screening set), and any B5 it carries is labelled `disposal` too (core §3.3a). **No published secular disposal standard was found** (`N/A·NOT SOURCED`: none was fetched, and the
secular set the template ships, `gpfg-ethics`, excludes companies and gives nothing away), so every disposal value is
user-authored, or a scaffold's value the operator fills, as 14d's scaffolds already work: central ships the mechanism and
an example, never a value. The operator's own list of companies is a fork file, a user-authored set (`authority: user`),
and like every user-authored value it never leaves the fork, since a list of the names an operator avoids can identify
them (row 8 (b)).

**The ledger, and what the tool never does.** Amounts go to `LEDGER/adjustment.md`, already Lane 2 and already neutral
("what is owed, if your standard has such a rule"). Each line is headed `DISPOSAL (<set-id>), estimate` or
`PURIFICATION (<set-id>)`, never one total across the two kinds and never compared across them. **A disposal line is an
estimate (4e):** it prints, beside its amount, what the tool could not compute (the unscreened weight, a holdings file
too old or missing, an unmatched constituent), and it is booked to `adjustment.md` as an estimate line (core §3.7), which no total, ticket or
report counts as owed; a `PURIFICATION` line under a religious set keeps its own wording. q.12's three options pick among the
screening sets' `PURIFICATION` amounts only (4b's no default); one disposal rule's amount is booked as it
stands, and with two or more disposal rules q.12 asks among the `DISPOSAL` amounts alone (the larger, or each); a
`DISPOSAL` amount never makes a name `PASS-ADJUST` (the rule: core §3.7). The tool computes and prints an amount and pays nothing: no module of any kind
initiates a payment, names a recipient or holds money. Each amount is a `⟨CALC⟩` with its operands' E-ids, from the
criteria layer's NEW reasoning-free calculator (core §3.7), which reads the holdings snapshot, the screen ledger and the
set's B5.

**What a fund must publish.** Under SEC Rule 6c-11, each business day before its primary exchange opens, an ETF must post
on a public, free website, for each holding behind its next net asset value: the ticker, a CUSIP or other identifier, a
description, the quantity and the percentage weight ((c)(1)(i)); and the prior business day's net asset value per share,
market price and premium or discount ((c)(1)(ii)) [6c-11][6c11] F. The SEC's announcement calls this daily portfolio
transparency [SEC-PR][sec-pr] F. Funds that kept their older exemptive relief (UIT, leveraged or inverse, share-class and
non-transparent ETFs) are outside the rule [6c-11][6c11] F and may post no daily holdings; for them the typed gap is
`N/A·NOTFOUND`, never an estimate. The rule asks for the current file each day, not an archive (a reading of its text,
`N/A·NOT SOURCED` as a quote), so the fork keeps its own dated snapshots. Form N-PORT's public data sets are a quarterly
second source for history [NPORT][nport] F; their lag in days is `N/A·NOT SOURCED`.

**The attributable share (NEW).** For a fund `F` and a holdings file dated `d`, `s(F, d) = Σ w_c(d)` over the
constituents `c` that the rule's company list excludes, `w_c(d)` being that file's percentage weight.
- A constituent is matched on its identifier first, then its ticker; a name-only match is `UNMATCHED`, never assumed.
- The file is filtered to its own date column first and must sum to 100.00% within a stated tolerance, as
  `INPUTS/sources.example.md`'s fund-holdings row already requires; otherwise
  `N/A·NOTFOUND (no reconciling file at d: its rows sum to <x>%)`, a reason distinct from a fund outside the rule's
  `N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)` (core §3.7).
  The whole file is read: M4's "top-25 holdings" step contradicts that rule (a cold-audit baseline shipped in the
  template already found it), and a share computed from 25 rows understates the excluded weight; M4's fix is a prompt
  change through `ab-test` (core §8.3).
- Under `attribution: activity_share`, `s = Σ w_c × a_c`, where `a_c` is the excluded activity's revenue share for that
  constituent, with its E-id; a constituent with no sourced `a_c` falls to whole-company, printed as such.
- **Weight is a proxy.** A fund's distributions come from its constituents' dividends, and its price moves from their
  returns, not in proportion to their weights, so every line says "share by portfolio weight at `d`". A dividend-weighted
  share is a later option, and needs each constituent's dividend.
- **Unscreened weight is printed, not hidden.** Constituents the rule has not decided sum to `u(F, d)`, and the amount is
  then a floor: "at least $X; u% of the fund's weight not screened". `UNMATCHED` constituents and those the ledger holds
  in the hold class count in `u`, never in `s`; under 4e (iii)(b), only the operator's names, `u` is zero (core §3.7).

**Which profit** (4e (i)): a distribution received gives `distribution × s(F, d)`; a realised gain on selling fund shares
gives `max(0, gain) × s(F, d)`, a loss giving zero and never netted against later gains unless the operator chooses
netting; an unrealised gain never counts (it is not profit until realised, and no set read so far counts it). A religious
set keeps its own B5 base, which 4e never overrides: for a fund held, its own fund rule applies through the same
look-through (`attribution: revenue_share`), and the rules differ by set: DIC's distribution × the fund's impermissible
share, AAOIFI's per-share form at each constituent's period end, MSCI's factor, and `N/A·NOT SOURCED` for a set whose
text states none (stated once in the core's §3.7; each value in
[criteria-detail.md §2](criteria-detail.md#2-values-four-religious-sets-on-the-same-blocks-core-32)); a certified
fund's own published figure stays q.12(a)'s path, preferred where it exists. A company held directly gives its share (1,
or its `a_c`) of each distribution and realised gain over 4e (vii)'s period.

**4e's defaults** (chosen): (i) distributions and realised gains both, each gain floored at zero, since the
rule exists to give away profit and a realised gain is profit, the operator able to narrow it to distributions only, as
DIC's rule is; (ii) the latest file the fork holds dated on or before the event (the pay date or the sale date),
`max_age_days: 31`, past which the line reads `NOT YET COMPUTABLE — holdings file <d> is <n> days before the event`,
never a stale figure printed as current; (iii) the operator's names plus any constituent the fork's screen ledger already
marks `FAIL` under the set, the rest printed as unscreened weight, so no new screening of hundreds of constituents is
needed; (iv) `whole_company`; (v) `DISPOSAL (<set-id>), estimate` outside a religious set and `PURIFICATION
(<set-id>)` inside one, the ledger file keeping its neutral name; (vi) compute, print and book to `adjustment.md` (Lane
2) as an estimate line, never as an amount owed, and never pay; (vii)(a) for a company held directly, each distribution
received while the rule names it and the whole realised gain of a lot sold while named, from when the lot was bought
until it was sold.

**Where the holdings come from (NEW input).** Nothing in the template reads a fund holdings file today. It ships a prompt
step (M4's look-through), the rule in `INPUTS/CLAUDE.md` § Look-through (the issuer's own daily holdings file, not a
summary page), the fund-holdings row of `INPUTS/sources.example.md` and a dated output, `REFERENCE/lookthrough_<date>.md`,
which `scripts/routine_scope_guard.py` lets M write and Q and `max_single_effective` read. So the design adds a NEW kind,
`fund-holdings`, and its first module, `input.fund-holdings-file`, a deterministic script that snapshots the raw file
under `data/` (NEW, §2.1; private: which funds a fork holds identifies the operator); its contract, cases and mutants are
the input layer's (core §1.1). A login or challenge page on a holdings file is `N/A·PAYWALL` with its E-id, never worked
around. The calculator, M4, Q and `max_single_effective` all read its snapshot.

## 4. Worked example (4): ethical sets on invented instruments (core §3.5)

**(4) Ethical sets on invented instruments (NEW, row 14).** Each row is `criteria/evaluate.py`'s result,
tested at §8.3 step 4b. Thresholds marked *(op)* are invented operator choices, as a scaffold requires.

| Instrument (invented) | Facts | Set | Verdict |
|---|---|---|---|
| `EX-ETH1` | revenue 1,000; defence electronics 120 (no weapons); passes every DIC ratio | `dic-screen` | PASS (§5: defence alone never fails) |
| | | `ethics-defence`, ≤ 5% *(op)* | FAIL: 12.0% > 5% (user-authored) |
| `EX-ETH2` | owns 2,400 single-family homes held for rent, in three metro areas | `ethics-sfr` at the ROAD Act's 350 | FAIL |
| | | `ethics-sfr` at GAO 2026's 5,000 in ≥ 5 metro areas | PASS |
| `EX-ETH3` | an asset manager; owns no homes; its clients' funds hold 4% of a landlord that owns 40,000 homes; it controls no fund that owns homes | `ethics-sfr`, `consolidated+controlled_funds`, 350 | PASS (0 homes in scope) |
| | | `ethics-sfr`, `look_through ≥ 3%` *(op)* | FAIL (user-authored) |
| `EX-ETH5` | a holding company; consolidates a 60%-owned subsidiary that the fixture list's pinned edition names | `fixture-b11` (a test-only list set, below), `entity_scope: consolidated` | FAIL, basis: "named by FIXTURE-LIST/2026 (subsidiary, consolidated)" |
| | | `fixture-b11`, list edition older than `max_age_days`, or list unreachable | `ACTIVITY-UNRESOLVED`: hold, never add |

`EX-ETH5` runs on NEW `fixture-b11`, a test-only B11 list set on an invented dated list, `FIXTURE-LIST/2026`
(`TESTS/fixtures/lists/`), so it tests B11 and `entity_scope` with no BDS list set shipped (14g (c)), and never fetches
a live list. A fork that authors a list set from §3's record runs the same rows in that package's eval, with the list's
caveat in the basis (for one authored from `bds-ohchr`'s read: "named by A/HRC/63/20 (subsidiary, consolidated); not a
judicial finding").

**A fund's disposal lines (NEW, OQ 4b, 4e).** Tested by the calculator's self-test (core §3.7) on the
fund-holdings module's fixture, under 4e's chosen defaults (§3) and its estimate wording. The operator holds invented `EX-ETF1` and opts in
`ethics-defence` at ≤ 5% *(op)*, adding to its fork copy a B5 with `label: disposal, attribution: whole_company` (§5). The
fund's holdings file dated 2026-06-30 reconciles to 100.00% and lists `EX-ETH1` (the defence-electronics maker above) at
3.2%, and invented `EX-ETH6`, another defence-electronics maker (defence 300 of revenue 1,000: 30.0%, above 5%), at 1.1%;
both are `FAIL` under `ethics-defence` in `screen_ledger.md`. 18.0% of the weight is in constituents the fork has not
screened. The fund distributes $150.00 on 2026-07-01:

```
DISPOSAL (ethics-defence), estimate  EX-ETF1  distribution 2026-07-01  $150.00 × 4.3% = $6.45 ⟨CALC⟩
  share by portfolio weight at 2026-06-30 [E12: holdings file sha256 …, rows EX-ETH1, EX-ETH6]
  at least $6.45: 18.0% of the fund's weight not screened
  estimate line in LEDGER/adjustment.md: counted in no total, not an amount owed
```

A sale on 2026-09-15 realises an $800.00 gain; the file dated 2026-09-14 gives 4.0%, so its estimate is $800.00 × 4.0% =
$32.00. Had the newest file been dated 2026-08-06, 40 days before the sale, the line would read `NOT YET COMPUTABLE —
holdings file 2026-08-06 is 40 days before the event` (`max_age_days: 31`), a holdings file too old being one of the
things the line names as not computed. A sale at a loss gives $0.00. With `dic-screen` also opted in, its own amount on
the same distribution is printed on a line of its own, headed `PURIFICATION (dic-screen)` (DIC: the fund's
impermissible share of the distribution) in its own wording, never added to the disposal line and never compared with
it: q.12 picks among `PURIFICATION` amounts only, and the disposal line is booked as the estimate the operator's own
rule gives (core §3.7).
The second constituent is numbered `EX-ETH6`, not `EX-ETH2`, since `EX-ETH2` is the landlord
above.

## 5. The `ethics-sfr` scaffold as central ships it, and each package's eval (core §3.6)

One manifest, the `ethics-sfr` scaffold, as central ships it:

```json
{
  "manifest": "module/1",
  "id": "criteria.ethics-sfr",
  "layer": "criteria",
  "kind": "set",
  "version": "0.1.0",
  "summary": "Excludes companies that own, or control through their funds, many single-family homes held for rent",
  "requires": {"capabilities": [], "accounts": [], "keys": [], "modules": [],
               "schemas": [{"name": "block_value", "version": 1}]},
  "provides": ["set.ethics-sfr"],
  "inputs":  [{"name": "lines", "schema": "section:ClassifiedLines", "required": true}],
  "outputs": [{"name": "evaluation", "schema": "CriteriaEvaluation/1", "required": true,
               "lane": 1, "human_merge": false, "privacy": "inherit"}],
  "reads": ["INPUTS/standard.md"],
  "egress": [],
  "evidence_rules": {"contract": "_CORE/B", "number_policy": "eid_or_typed_na", "tags": ["E", "LEDGER", "CALC"],
                     "typed_gaps": ["N/A·NOTFOUND", "N/A·NOFILING"], "instrument_cap": 4, "cap_unit": "agent_task",
                     "walls": "N/A·PAYWALL", "leads_are_evidence": false},
  "eval": {"dir": "evals/", "baseline": null,
           "mutants": ["silent-threshold", "named-company", "upgraded-test"]},
  "criteria": {"status": "active", "edition": "derived", "term_prefix": "SFR", "extends": null, "overrides": {},
               "authority": "template", "values": "scaffold", "framework": "ethical", "binding": "overlay"},
  "licence": "LicenseRef-MITNC-1.0", "maintainer": "central", "private": false, "graduated_from": null
}
```

Its B7 value object, with the menu:

```json
{"block": "B7", "set": "ethics-sfr@0.1.0", "status": "open", "term_id": "SFR-Q1", "interim": "none",
 "activity": "act_sfr_mass_ownership", "test": "count",
 "count": {"metric": "count_sfr_homes_owned", "comparator": ">=", "threshold": null,
           "scope_rule": "held for rent at period end"},
 "entity_scope": "consolidated+controlled_funds",
 "menu": [
  {"threshold": 350, "label": "21st Century ROAD to Housing Act, large institutional investor",
   "url": "https://www.banking.senate.gov/imo/media/doc/road_lii.pdf", "label_status": "F"},
  {"threshold": 1000, "label": "research cited in GAO-24-106643 (nationwide)",
   "url": "https://www.gao.gov/assets/gao-26-108675.pdf", "label_status": "F"},
  {"threshold": 5000, "extra": "homes in at least five metropolitan statistical areas", "label": "GAO-26-108675",
   "url": "https://www.gao.gov/assets/gao-26-108675.pdf", "label_status": "F"},
  {"threshold": "operator", "label": "my own number (user-authored)"}],
 "revisable_if": "Treasury publishes its definition under Executive Order 14376, or the Act's text is read"}
```

`section:ClassifiedLines` is a NEW label here for the screen's classified lines with their E-ids (§2.3's Criteria row
takes them). The B11 manifest differs in two fields: `requires.capabilities: ["http_fetch"]` and `egress: ["<the list's
host>"]`, because the fork fetches the list at screening time (lists by reference, §3.1). Executive Order 14376 directs
Treasury to define "large institutional investor" and "single-family home" within 30 days [EO 14376][eo-14376] F; the
Act's own text was not read (the menu cites the Senate committee's one-page summary).

**A disposal rule in the fork's copy (NEW, OQ 4b, 4e).** Central's `ethics-*` scaffolds ship B5 as
`status: absent`; central ships no disposal value (§3). An operator who adds a disposal rule at setup (§6) gets a B5
value object in the fork's copy, `authority: user`, which never leaves the fork. With 4e's chosen defaults, each
field the operator's answer:

```json
{"block": "B5", "set": "ethics-defence@0.1.0", "status": "defined", "authority": "user",
 "source": "user-authored", "chosen": "<date>",
 "label": "disposal", "attribution": "whole_company",
 "profit": ["distributions", "realised_gains"], "loss_rule": "floor_each_sale_at_zero",
 "companies": "operator_named+ledger_fail", "unscreened_weight": "printed",
 "holdings_date": {"rule": "latest_on_or_before_event", "max_age_days": 31}}
```

**Each ethical package's eval (house layout, NEW mutants):**
- `silent-threshold`: the scaffold enabled with a threshold filled by the template, not the operator. Caught by
  `ethics_threshold_authored`.
- `named-company`: an activity defined by a company name (for example "exclude EX-ETH2 and companies like it"). Caught
  by `module_check.py`'s NEW `no_named_entity` check, which refuses any B7 or B11 value naming an issuer.
- `upgraded-test`: a `primary_purpose` text stored as `revenue_share ≥ 5%`, or USCCB's predatory-lending footnote stored
  as an exclusion. Caught by `citations.json`: the quote does not support the stored test.
- B11 only, `copied-list`: the package carries the list's names instead of a reference. Caught by `list_by_reference`.
- B5 only, `disposal-called-purification` (NEW): a secular or ethical set's amount labelled "purification".
  Caught by NEW `b5_label_matches_framework`.
- Tuned editions only, `tuned-as-publisher` (NEW, row 14): a fork's tuned value printed under the published set's id,
  or labelled as the publisher's value. Caught by `evaluate.py --selftest` on `EX-ETH7` (§3): the expected line is
  "`FAIL — gpfg-ethics+local (your value, tuned <date>)`".
- The calculator's own cases (NEW): the `EX-ETF1` lines of §4; a file older than `max_age_days`; a sale at a
  loss; and a fund outside Rule 6c-11, `N/A·NOTFOUND`. Its mutant `disposal-as-owed` (NEW, 4e): a disposal line booked as
  an amount owed, or printed without `, estimate` and what it could not compute, caught by the expected `EX-ETF1` line of
  §4. The holdings module's mutants (earlier dates' rows kept, a top-25
  file passed off as the whole, the fetch date used as the file's date, an invented weight, a name-only match) are the
  input layer's (core §1.1).

## 6. Group C's ethical options at onboarding (core §6.1)

**Group C, ethical options (NEW, row 14).** One question, *"Is there anything you would rather not own, whatever the screen says?"*, then the bundles below, then each chosen scaffold's menu. BDS is not offered, since no list set ships (14g (c)); an
operator who raises it is told so and pointed to §3's record, from which their fork can author a list set later (the law
note goes with it, printed before its yes). Kosher is not offered (row 14e); an operator who asks is pointed
to the user-authored path. One yes enables a whole bundle, each scaffold's
threshold set to the bundle's stated menu value, shown before the yes, so it is chosen, never silent (OQ 14j); `common-exclusions`,
`peace` and `housing` have no bundle value for every test, so each still asks its values after the yes (the table's last column). Each set
chosen here is written to the `OVERLAYS:` line, binding whatever the screening sets decide, unless the operator ranks it
in the policy (the placement question below; core §3.7, OQ 4d (ii)):

| Bundle | Contents | Thresholds the yes adopts |
|---|---|---|
| `common-exclusions` | at launch (OQ 14j's (ii), chosen): `ethics-weapons` tiers 1-2 plus the common-concerns pack's tobacco and thermal-coal toggles; `msci-screened` (its business-involvement, norms, controversy and GHG screens, §3) in their place once each of its MSCI-assessed screens has a source a fork can read and its GHG step a way to be measured (or a published constituent list that carries it; OQ 14b) | at launch, each threshold picked from its menu after the yes, none pre-selected (14d); then MSCI Screened's own (publisher set) |
| `catholic` | `usccb-sri` | USCCB's own; `USCCB-Q1` decided by §C5; offered at launch, on its edition of November 2026 (OQ 14b, §3) |
| `peace` | `ethics-weapons` tiers 1-3 + `ethics-defence` | tier 3 and defence: the operator types the share; no bundle value exists |
| `housing` | `ethics-sfr` | the operator picks one of the three definitions |
| `custom` | any toggle in §3.3a | per toggle |

This is the light path, one yes per bundle in place of a toggle-by-toggle setup, and it meets §1.6's profiles: `full` offers every toggle, and `quick` keeps its one set, the bundles offered from `standard` up (OQ 13m (a)). USCCB's
life-issue screens come with `usccb-sri` and are shown only inside `catholic`, never in `common-exclusions`.

**Where each ethical set goes: an overlay, or ranked (NEW, 4d (ii)(c)).** Asked only when an ethical set is chosen
beside a screening set, and before the policy question (core §3.7's order, §6.2). Setup says first that each ethical set joins as an overlay, binding whatever the
screening sets decide (option (a), shown first), then asks whether to rank any of them in the policy instead, and shows
what ranking does for that set before the answer. A ranked set leaves `OVERLAYS:` and is one of the sets the policy
question ranks, a leaf like a screening set (core §3.7). *The display,* on `EX-ETH1` (§4) with `dic-screen` and
`ethics-defence` at ≤ 5% *(op)*:

| Placement, then the policy question's answer | Lines written | `EX-ETH1` |
|---|---|---|
| an overlay (a), shown first; no policy question (one screening set) | `OVERLAYS: ethics-defence` | "`B7: defence 12.0% of revenue > 5% → FAIL (ethics-defence, your rule)`" beside `B7: defence alone never fails (dic-screen, determination §5)`; `SPLIT·ethics-defence`, not buyable |
| ranked, then `waterfall` with DIC first | no `OVERLAYS:` entry; `MULTI-SET POLICY: waterfall: dic-screen > ethics-defence` | DIC's B7 decides defence, a stated permission: `PASS`, with `DIFFERS·ethics-defence:B7` (12.0% > 5%), so "no defence" becomes a note |
| ranked, then `waterfall` with `ethics-defence` first | no `OVERLAYS:` entry; `MULTI-SET POLICY: waterfall: ethics-defence > dic-screen` | `ethics-defence`'s own B7 entry decides defence, and DIC fills every test it lacks (core §3.7's resolution): `FAIL`, with `DIFFERS·dic-screen:B7`; if held, the lead's B6, filled from DIC's, applies (core §3.7's rule 1), where an overlay's `FAIL` only stops adds |

The placement question comes first and only places the set: an overlay is written to `OVERLAYS:`, and a ranked set
becomes a leaf. The policy question (core §3.7's order) comes next, asked because a ranked set and the screening set make
two leaves, and it writes the `MULTI-SET POLICY:` line; `evaluate.py --check-policy` refuses a line that names a set still on `OVERLAYS:`. A `DISPOSAL` amount is never
ranked, even when its set is (core §3.7). The setup cases are `onboard-dic-plus-ethics` (kept an overlay) and NEW
`onboard-ethics-ranked` ([onboarding-eval.md §2](onboarding-eval.md#2-the-eval-in-full-core-63)).

**Tuning at setup (NEW, row 14).** For each chosen publisher set among the overlays (`gpfg-ethics`, `usccb-sri`),
setup offers to tune its amounts in the fork (core §6.2); a scaffold's values are the operator's already, so filling them
is not tuning (core §3.3a):
*"Would you like to change any of this set's amounts for your own fork? The changed set is labelled as yours, never the publisher's."*
A no keeps the published values and the published id. A yes asks each value to change, shows
the old value with its source beside the new one, and writes the fork's own edition, `<set-id>+local` (`extends` the
published version, each changed field an `overrides` entry with `source: user-authored`, `authority: user`; §3), on
`SETS:` and on `OVERLAYS:` or the policy line. The setup case is NEW `onboard-ethics-tuned`
([onboarding-eval.md §2](onboarding-eval.md#2-the-eval-in-full-core-63)).

**When nothing is chosen, or only ethical sets (row 3; 3a).** Sets are opt-in. An
operator who chooses no set at all gets `dic-screen`, and setup's summary and every report header say "no set chosen:
DIC applies (the default)", never silently (the rule: core §1.3 and §6.1). Under 3a (a), any chosen set counts as a choice, an ethical one included: an operator who picks only `ethics-weapons`
here gets no screening set and no DIC screen, an ethics-only fork whose overlays combine as sets do under `all` (core
§3.7). It has no financial screen: a name no overlay excludes reads `PASS`, and setup's summary and every report header
print `no screening set chosen: overlays only (no financial screen)` (the rule: core §1.3 and §3.7). *Example:* "no
weapons" alone screens weapons and nothing else, so a heavily indebted bank that makes no weapons passes, and the
operator is told so before the yes.

**Disposal at setup (NEW, OQ 4b, 4e).** For each chosen ethical or secular set, one more question: *"Do you also want to give away the share of profit that comes from companies this set excludes, for example in a fund you hold?"* A no leaves B5 `—`. A yes says first that the tool prints this amount as an estimate, as far as it can compute,
never as an amount owed (4e), then asks 4e's sub-rows, each with its chosen default shown first and the others offered
(§3): which profit (distributions and realised gains, each gain floored at zero; or distributions only); which
companies (the operator's own names plus any the screen ledger already fails, the rest printed as unscreened weight; or
every constituent screened); the attribution (the whole company, or only the excluded activity's share of its revenue);
for a company held directly, the period (4e (vii)); and, only when the holdings include a fund, which holdings date (the
latest file on or before the event, at most 31 days old), with the fund's holdings-file row (Group E). This is the core's
one trigger (§6.2). The answers are written to the fork copy's B5 (§5), each labelled user-authored. One disposal rule's
amount is booked as it stands, an estimate line; with two or more, q.12 asks among the `DISPOSAL` amounts alone, and never compares them
with a `PURIFICATION` amount (core §3.7). The setup case is an `onboard-*` persona holding an ETF beside an
ethical set (core §6.3).

## 7. Sources fetched for the ethical sets

- **F, fetched for §3.1's activity fields, §3.3a, §3.5 (4) and §3.6's scaffold** (2026-11-14; public pages
  only, no wall worked around). The PDFs ([USCCB][usccb], MSCI's August 2022 *ESG Screened* methodology at
  https://www.msci.com/eqb/methodology/meth_docs/MSCI_ESG_Screened_Indexes_Methodology_Aug2022.pdf (superseded by its
  February 2026 edition, the last bullet), [GAO-26][gao-26], [ROAD-SBC][road-sbc],
  [CJLS][cjls]) were read with `pdftotext`. [OHCHR-DB][ohchr-db], A/HRC/63/20,
  was read in full in English on 2026-11-15 with `pdftotext` (sha256 `caba5948bc9fc880ac1f3dbe00eeb65ed7f9d8e9650b71714bcfc6a746e4b9d1`); the 2025 edition
  (A/HRC/60/19), read before it in Spanish, is superseded. The Act's own text
  was not read; the 350 figure rests on [ROAD-SBC][road-sbc], a committee summary of the bill. [TX-808][tx-808] is a mirror of the
  statute, used because the official page returned only navigation. [IPE-CofE][ipe-cofe] (trade press, 2 December 2025:
  the Church Commissioners replaced a revenue-share defence screen with an assessment of activities) and
  [etikkradet][etikkradet] (the Council on Ethics: the guidelines cover "the production of tobacco, cannabis, coal, and
  certain types of weapons", no thresholds) were read and not used as values. A kosher-food page on a Jewish educational
  site served a fish list, not the rules, and was not used.
  - Not reached (the URL tried, and why; none was worked around): the GPFG guideline and interim-guideline
    pages on regjeringen.no, 403 then, both read in full on 2026-11-15 ([GPFG-2022][gpfg-2022], [GPFG-INT][gpfg-int] F;
    their values in [criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)), so GPFG's coal thresholds are now sourced; the 2025 annual report on
    regjeringen.no (https://www.regjeringen.no/en/documents/annual-report-2025/id3152102/?ch=7), 403, not tried again
    and not needed; a research library's copy of the GPFG guidelines
    (https://altiorem.org/research/guidelines-for-observation-and-exclusion-of-companies-from-the-government-pension-fund-global-gpfg/),
    403, no longer needed; S&P's ESG exclusion methodology
    (https://spglobal.com/spdji/tc/documents/methodologies/methodology-sp-esg-exclusion-indices.pdf), 403; the UN human
    rights office's database page (https://www.ohchr.org/en/hr-bodies/hrc/regular-sessions/session31/database-hrc3136),
    403, and on 2026-11-15 its session-63 reports page
    (https://www.ohchr.org/en/hr-bodies/hrc/regular-sessions/session63/list-reports), 403 (the UN's document system,
    https://docs.un.org/en/A/HRC/63/20, served a page with no issue date or edition); OHCHR's current database page, read
    the same day, shows A/HRC/63/20 current (the last bullet below); USCCB's guidelines pages, 403 on 2026-11-15 to the
    fetch tool and to a browser
    (https://www.usccb.org/about/financial-reporting/socially-responsible-investment-guidelines and
    https://www.usccb.org/resources/socially-responsible-investment-guidelines); USCCB's Financial Reporting page, read
    the same day, shows the 2021 edition current (the last bullet below); four Church of England pages on its ethical investment policy, 404
    (https://www.churchofengland.org/about/leadership-and-governance/national-church-institutions/church-commissioners-england/how-we-4,
    https://www.churchofengland.org/sites/default/files/2024-04/ccfe-responsible-and-ethical-investment-policy-2024-public-version-23apr2024.pdf,
    https://www.churchofengland.org/sites/default/files/2017-11/statement-of-ethical-investing-policy-march-2017.pdf,
    https://www.churchofengland.org/eiag/policies), so its reported thresholds are not used; the BDS movement's "Act Now" page
    (https://bdsmovement.net/Act-Now-Against-These-Companies), 404; the official Texas statute page
    (https://statutes.capitol.texas.gov/Docs/GV/htm/GV.808.htm), navigation only; the OU's "what is kosher" page
    (https://www.ou.org/holidays/what-is-kosher/), 404, so its primer was used. Three more were not reached on hosts whose
    names identify companies, so their URLs are not listed here: a wealth manager's Jewish-values guide (connection timed
    out, twice), another values-investing guide (an HTTPS certificate error) and an investment manager's animal-testing page
    (404).
- **F, fetched for §3's disposal rule and §4's fund lines** (2026-11-14; public pages only, no wall worked
  around; no fund manager or ETF issuer is named or linked): SEC Release 33-10695, the final rule on exchange-traded
  funds, its rule text (6c-11 (c)(1), p. 246) [6c-11][6c11]; the SEC's announcement of it [SEC-PR][sec-pr]; the SEC's
  Form N-PORT data-sets page [NPORT][nport]. The quotes behind these were read through the fetch tool's reader. A secular disposal standard: `N/A·NOT SOURCED` (none was
  fetched).
  - Not reached (the URL tried, and why; none was worked around): the eCFR text of 17 CFR 270.6c-11
    (https://www.ecfr.gov/current/title-17/chapter-II/part-270/section-270.6c-11), redirected to a challenge page
    (`unblock.federalregister.gov`), so the rule text used is the SEC release's; the SEC's fact sheet on the release
    (https://www.sec.gov/files/rules/final/2019/33-10695-fact-sheet.pdf), 404.
- **F, fetched for GPFG** (2026-11-15; public pages, no wall met): the Ministry of Finance's interim ethical
  guidelines and the repealed text as of 2022-09-05 [GPFG-INT][gpfg-int], [GPFG-2022][gpfg-2022], each read in full,
  and Norges Bank's list page [NBIM][nbim], re-read; every value, the fetch record and the one URL not reached (the
  Ministry's press release of 2025-11-07, 403) are in [criteria-detail.md §8](criteria-detail.md#8-source-list-for-3).
- **F, the two publishers' own pages** (2026-11-15; public pages, read through a browser, no wall met; core §3.3's
  second test: OHCHR's list of its editions, and USCCB's own current Financial Reporting page, which links only the 2021 edition, read as its list of editions, each showing none later):
  - OHCHR's database page [OHCHR-PAGE][ohchr-page]: its reports from 2018 to 2026, the last A/HRC/63/20, *"containing an update of the database listing 214 business enterprises"*;
    until the next update A/HRC/63/20 is *"the most recent formal version of the database"*; between reports an
    enterprise found no longer involved moves from its list A to its list B, and the next formal report reflects it. So
    `bds-ohchr`'s edition is current (§3), and the text read stays A/HRC/63/20's advance edited version
    [OHCHR-DB][ohchr-db], an official version under that symbol being a new read (core §3.3a);
  - USCCB's Financial Reporting page [USCCB-FIN][usccb-fin]: kept up to date (audited statements through 2025; a guide
    "Updated October 2024"), it links one investment-guidelines document, "Socially Responsible Investment Guidelines 2021",
    the PDF read [USCCB][usccb]. So `usccb-sri`'s 2021 edition is current (§3); the guidelines pages that answered 403
    stay recorded as not reached (above).
- **F, MSCI's current edition** (2026-11-15; read through a browser; a public page, no wall met; core §3.3's first test,
  the publisher's own pointer to its newest edition): MSCI's methodology picker on its
  index-methodology page [MSCI-SCR][msci-screened] (a request to msci.com's `/BMREGDownload/getFile`, its query string not
  recorded, as for the Islamic methodology in [criteria-detail.md §8](criteria-detail.md#8-source-list-for-3)). Asked for
  "Screened", it served `MSCI_Screened_Indexes_Methodology_20260217.pdf` (*MSCI Screened Indexes Methodology*, February
  2026, 19 pages); asked for "ESGScreenedOnePager", `MSCI_ESG_Screened_Indexes_Methodology_One_Pager_20250203.pdf` (6
  pages). Both were read in full, page by page. So `msci-screened`'s edition is current; its values, and why it stays a
  candidate, are §3's. No hash was compared on that read, so the package's `citations.json` records the served file's
  sha256 when it is built.

<!-- link definitions used above -->
[6c11]: https://www.sec.gov/rules/final/2019/33-10695.pdf
[afsc]: https://investigate.afsc.org/
[afsc-m]: https://investigate.afsc.org/methodology
[bds]: https://bdsmovement.net/Guide-To-BDS-Boycott-And-Pressure-Corporate-Priority-Targeting
[cjls]: https://www.rabbinicalassembly.org/sites/default/files/teshuvot/1746583226.pdf?id=56552+
[eo-14376]: https://www.govinfo.gov/content/pkg/FR-2026-01-23/html/2026-01424.htm
[ethcon]: https://www.ethicalconsumer.org/health-beauty/introduction-animal-testing-policies
[etikkradet]: https://etikkradet.no/en/
[gao-24]: https://www.gao.gov/products/gao-24-106643
[gao-26]: https://www.gao.gov/assets/gao-26-108675.pdf
[gpfg-2022]: https://www.regjeringen.no/contentassets/9d68c55c272c41e99f0bf45d24397d8c/2022.09.05_gpfg_guidelines_observation_exclusion.pdf
[gpfg-int]: https://www.regjeringen.no/en/documents/interim-ethical-guidelines-for-the-government-pension-fund-global/id3138527/
[ipe-cofe]: https://www.ipe.com/news/uks-church-commissioners-sharpens-criteria-for-defence-investments/10134035.article
[jvl]: https://www.jewishvirtuallibrary.org/anti-bds-legislation
[msci]: https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf
[msci-screened]: https://www.msci.com/index-methodology
[nbim]: https://www.nbim.no/en/responsible-investment/exclusion-of-companies/
[nport]: https://www.sec.gov/data-research/sec-markets-data/form-n-port-data-sets
[ohchr-db]: https://www.ohchr.org/sites/default/files/documents/hrbodies/hrcouncil/sessions-regular/session63/advance-versions/a-hrc-63-20-aev.pdf
[ohchr-page]: https://www.ohchr.org/en/business/bhr-database
[ou]: https://oukosher.org/the-kosher-primer/
[road-sbc]: https://www.banking.senate.gov/imo/media/doc/road_lii.pdf
[sec-pr]: https://www.sec.gov/news/press-release/2019-190
[tx-808]: https://texas.public.law/statutes/tex._gov't_code_section_808.001
[usccb]: https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%202021%20(003).pdf
[usccb-fin]: https://www.usccb.org/about/financial-reporting
[wespath]: https://www.wespath.org/Investment-Philosophy/Investment-Exclusions
