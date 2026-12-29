# Ruling: Foods with pork, other non-halal meat or alcohol in them (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **A lawful food maker's products with pork, other non-halal meat or alcohol in them**: what enters B3's 5% numerator |
| determination | A food product that contains **any pork-derived ingredient** (meat, fat, stock, lard, porcine gelatin, a "bacon flavor" built on pork) counts at its **whole net sales**, never at the ingredient's weight or cost. The same holds for a food product with **meat, or a soft-tissue derivative** (fat, stock, skin or hide gelatin), **of an animal not slaughtered as dhabīḥa**, whoever buys it; **gelatin from the bones** of an animal other than swine does not count. Where the company does not say how its animals were slaughtered, that line is an undisclosed one, bounded as below: it can hold a name, never fail it. A product with **grape or date alcohol** in any amount, or with **an alcoholic drink added for taste** (whatever its source, cooked off or not), counts whole. **Non-grape, non-date ethanol used only as a solvent or carrier** inside a flavour or extract, in a non-intoxicating product that is not a known mark of non-Muslims or of open sinners, counts for nothing. An undisclosed product's sales are **bounded by the smallest disclosed revenue line that contains them**, on net sales; if that bound plus interest and every other impermissible income is ≤ 5%, the name passes on this limb and purifies at the bound; if not, it is **ACTIVITY-UNRESOLVED** (no buy; already owned: no adds) until a sourced figure or a current ingredient panel closes it. A count of products is never a revenue bound. |
| decided at | T1 (2 inferential steps): DIC rules the food and its sale impermissible, and its screen counts revenue from impermissible activity, so the product's sales are the income. T4 caution only for facts: the unread or undisclosed share |
| revisable if DIC… | rules on a company's revenue from a mixed product or on apportionment by ingredient; rules on the sale (not the eating) of imitation foods and flavours; or changes its conditions for non-grape alcohol |
| attaches_to | B3 |
| fills | `reads: B3 numerator_lines "rev_impermissible_activity"` (which food-product revenue is B7's "pork and carrion and their distribution" and "alcohol") |
| basis | VERIFIED DIC texts [TR-C101] to [TR-C113], [TR-C128] to [TR-C130]; INFERRED application. The imitation limb: N/A·NOT SOURCED (interim below) |

## Reasoning
1. DIC's screen names pork and alcohol and their distribution as prohibited sectors [TR-C101] and tests
   impermissible components against revenue [TR-C102]. The unit is revenue, not cost or profit.
2. Selling an impermissible food is itself impermissible, whoever buys it [TR-C103]: that text answers a restaurant that asked to sell
   non-halal meat to non-Muslims, so it reaches every meat not slaughtered as dhabīḥa, not pork alone. Gelatin follows its source,
   except from the bones of a non-swine animal [TR-C128]; and meat sold for people counts even where the by-products go
   to a lawful use [TR-C129]. Processed pork
   derivatives keep their ruling [TR-C104]; and a minor impermissible ingredient makes the whole food
   impermissible [TR-C105]. What may not be eaten may not be sold for eating [TR-C106].
   So the thing sold is the whole product, and its sale price is the impermissible income.
3. Apportioning by ingredient has no source, and it would contradict step 2: a seasoning that is 2% of a bag by weight would
   pass almost any pork-seasoned food. T2 and T3 sources agree on the whole-product reading.
4. Grape or date alcohol is impure and barred in any amount [TR-C107]. Other alcohol is tolerated only
   when it is not added for flavour [TR-C108]: a drink added for taste is barred, beer included
   [TR-C109], while a solvent use in a non-alcoholic food is permitted [TR-C110], if it is
   not a salient feature of non-Muslims or openly sinful people [TR-C130].
5. Cooking the alcohol off does not help: evaporation is a physical reduction, not a change of substance
   [TR-C111].
6. Only incidental use inside a different dish is spared [TR-C113]: a product that is neither named,
   flavoured nor marketed after the impermissible food does not count merely because it carries a lawful imitation component.

## Counter-case, argued
Classical Hanafi texts allow selling some impure mixtures for uses other than eating, and one outside reading treats a
shop's pork sales as a small share of mixed wealth. Neither applies: the product is sold as food to be eaten, and the mixed-
wealth reading answers what a buyer may do with the shop's money, not what the seller's numerator holds. The strongest open
attack is the imitation product: DIC bars eating a thing made to mimic the impermissible [TR-C112], and the
sale follows the eating [TR-C106]; whether a seller's revenue from a pork-free, alcohol-free imitation is
then impermissible income is not ruled by DIC in terms. It is left open below, at the stricter interim.

## Examples (invented)
- `EX-FOOD-NUT1`: net sales $1,000M; a bacon-seasoned snack whose panel lists pork stock, undisclosed, inside a branded line
  of $80M; interest 0.1% → bound 8.1% > 5% → **ACTIVITY-UNRESOLVED** until a sourced figure ≤ 4.9% or a pork-free dated panel.
- `EX-FOOD-NUT2`: as above, but the branded line is $30M → 3.0% + 0.1% ≤ 5% → **PASS**, purifying dividends × 3.1%.
- `EX-FOOD-CHICK`: net sales $1,000M; $80M of packaged chicken the filing calls conventionally processed, no pork; interest 0.1% →
  8.1% > 5% → **FAIL** (B3). If the filing said nothing of the slaughter: the same bound → **ACTIVITY-UNRESOLVED**.
- `EX-FOOD-SAUCE`: a sauce cooked with rice wine, $20M of $500M → 4.0% counts whole (the wine is cooked off; no help).
- `EX-FOOD-BAKE`: cakes flavoured with grain-ethanol vanilla extract → 0% on that line (solvent use).

## Not decided here
- **A product named, flavoured or marketed after pork or an alcoholic drink whose ingredients hold neither** (a pork-free
  "bacon", an alcohol-free "bourbon" flavour, a mocktail): counting it as zero has no public basis here (N/A·NOT SOURCED).
  Interim: **counted whole**, as DIC's imitation and sale texts read together say [TR-C112]
  [TR-C106].
- An "unstated natural flavor" on a drink-named product: under the interim it counts whole with the product.
- Flavours and colours sold to a buyer who makes an impermissible product: the ruling that fills `DIC-Q5`.
