# Ruling: Animal-cell-line biologics and human-plasma products (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Revenue from biologics expressed in non-edible-animal cell lines, and from human blood or plasma products, under the 5% test** |
| determination | (1) Revenue from a biologic whose active protein, or any protein component, is expressed in a hamster (CHO) or mouse (Sp2/0, NS0, hybridoma) cell line counts **in full** in B3's numerator; so do royalties and profit shares on it, and contract manufacture of its drug substance. (2) Revenue from a product made from human blood, plasma or serum (fibrin sealants, human thrombin, fibrinogen, immunoglobulins, albumin, plasma or serum calibrators and controls) counts **in full**, including where a plasma derivative is only an excipient. (3) Where the filing does not split the share: **FAIL** if the floor (individually disclosed products whose label or regulatory file names the cell line or plasma origin) plus all other impermissible income exceeds 5% in either period; **PASS** (purify on the ceiling) if the ceiling (the smallest disclosed lines holding every product that counts or may count) plus all other impermissible income is ≤ 5% in both periods; otherwise ACTIVITY-UNRESOLVED. Microbially expressed products (bacteria, yeast) and sellers of bioprocess goods (media, resins, filters, bioreactors) are not counted |
| decided at | Cell-line limb: **T4 caution** on a T1 character. DIC rules the material impermissible to use except in necessity, but no DIC text rules on its sale; T2 screeners and T3 lineage texts lean permissive on the sale, mostly on a no-alternative condition no screen can check. Caution costs most large biopharma names whose antibody franchises exceed 5% of sales. Plasma limb: **T1** (3 inferential steps); T3 agrees. Bounding rule: INFERRED |
| revisable if DIC… | rules on selling, or investing in a company that sells, medicines made in non-edible-animal cell lines; holds that the no-alternative licence reaches the seller; or rules that a processed plasma protein is no longer a human part |
| attaches_to | B3 |
| fills | `classifies: rev_biologic_nonedible_animal_cell_line, rev_human_blood_plasma_product` (new lines; dic-screen@0.1.0 neither counts nor excludes them) |
| basis | VERIFIED DIC texts [TR-C12], [TR-C14], [TR-C15]; INFERRED application |

## Reasoning
1. DIC holds that a hamster-cell protein in an injection is impermissible material, even at trace levels after purification [TR-C12]. The ground is that the source animal may not be eaten [TR-C14].
2. Mice are named among the creatures whose consumption is forbidden, so murine cell lines take the same ruling (one step).
3. DIC licenses use only for a patient with no feasible alternative, on a physician's advice [TR-C13]. That licence is per patient. A product's revenue pools every patient, and no filing shows which share went to patients in necessity, so the licence cannot clear revenue.
4. On the sale, DIC's nearest texts lean against selling a non-edible material for the very use that is barred [TR-C15], and treat a sale that is constitutive of the barred act as impermissible [TR-C16]. This is a principle applied, not a ruling on medicines. T2 screeners count none of this revenue, and T3 texts permit selling such medicines, mostly where no alternative exists. The tiers split, so caution counts the revenue.
5. Blood and plasma are human parts (INFERRED; DIC bars selling human parts [TR-C18]). A human part may not be sold, out of dignity, and the bar holds when the part is mixed into another product; a sale of blood is void.
6. Fractionation separates an existing protein, which DIC holds is not transformation [TR-C19]. Necessity licenses the recipient, not the seller's income (INFERRED from [TR-C20]). T3 agrees: the buyer in need is excused, the seller is not.
7. A seller of culture media, resins or bioreactors sells an item with independent lawful utility, and any later misuse is the buyer's [TR-C17]. A contract manufacturer of the drug substance delivers the material itself, so it counts.
8. Where the share is undisclosed, a named cell line on a product label or regulatory file is required for the floor; a label that says only "mammalian cell line" puts the product in the ceiling until the regulatory file is read. The 5% threshold is unchanged.

## Counter-case, argued
The strongest case against limb 1: a hamster is not impure in itself, as swine is, and the classical texts T3 relies on allow selling a medicine with a non-edible animal ingredient. A permissive screen would exclude this revenue. It is not adopted because DIC itself ruled the use impermissible absent necessity, its sale principle leans against selling for that use, and the permissive texts attach a no-alternative condition no public source can verify product by product. Limb 2 has no comparable counter-case: DIC and T3 agree.

## Examples (invented)
- `EX-CELL-MAB1`: revenue 1,000; one antibody whose label names CHO cells, 120 (12%); interest 8 (0.8%) → floor 12.8% > 5% → **FAIL**.
- `EX-CELL-PLASMA1`: revenue 1,000; a pooled surgical line of 40 that holds a human-thrombin sealant (sales not split); interest 5 → ceiling 4.5% ≤ 5% → **PASS**, purify on 4.5%.
- `EX-CELL-PLASMA2`: as above, but the pooled line is 80 → ceiling 8.5%, floor 0.5% → **ACTIVITY-UNRESOLVED** until the sealant's sales are sourced.
- `EX-CELL-MEDIA1`: sells cell-culture media and bioreactors to antibody makers → not counted (rev_core).

## Not decided here
- Human cell lines (e.g. HEK293, iPS-derived): a human-part question; interim ACTIVITY-UNRESOLVED where revenue rests on one.
- Autologous cell therapy (a patient's own cells, processed and returned): open; interim ACTIVITY-UNRESOLVED where it could move the result.
- Culture-medium inputs of animal origin (e.g. fetal bovine serum): governed by the source protein, not the medium; open.
- In-vitro reagents made from non-swine animals: the purity of the source is open; interim not counted.
- Biologics expressed in other non-edible animal lines (insect, primate): not decided here. Interim: counted, as (1), by caution.
