# Ruling: Human-tissue and porcine-derived medical products (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **Revenue from medical products made of human or porcine material** under B3's 5% numerator |
| determination | Revenue from selling a product whose material is a **human tissue** (nerve, amnion, placenta, umbilical cord, skin, bone, cartilage) or a **porcine tissue or derivative** (submucosa or extracellular matrix, collagen, gelatin, heparin and the like) is impermissible income and **counts in full**, including a product in which the porcine derivative is **one component** (the whole product's revenue counts) and a product sold inside a porcine shell or casing. The patient's necessity licence does not reach the seller; decellularisation and similar processing are not istiḥāla; and the sale is not a "separate act", because the object sold is the prohibited thing. Devices, instruments, services and transport that are lawful in themselves and do not sell the part **do not count**. An undisclosed share is bounded by the smallest disclosed revenue line containing every such product; that line plus interest and every other impermissible income ≤ 5% passes and purifies at the bound, otherwise **ACTIVITY-UNRESOLVED**. A filing's silence is not a pass: the materials section of each main product's instructions for use is read. |
| decided at | T1 (2 inferential steps): DIC's main text bars selling porcine parts, its footnotes hold the sale of swine and human parts void even where use in necessity is allowed, and the screen counts that revenue. T4 caution only for an undisclosed share |
| revisable if DIC… | rules that medical necessity licenses the sale, that decellularisation is istiḥāla, or rules on investing in a company that sells human-tissue or porcine medical products |
| attaches_to | B3 |
| fills | `reads: B3 numerator_lines "rev_impermissible_activity"` (whether sales of human- or porcine-material medical products are impermissible activity) |
| basis | VERIFIED DIC texts [TR-C53] to [TR-C63]; INFERRED application |

## Reasoning
1. DIC names selling among the prohibited benefits from porcine parts [TR-C53], and holds both
   human and porcine parts barred in principle [TR-C55].
2. A patient may use such a product in medical necessity with no viable alternative [TR-C54],
   but DIC's own footnote keeps the sale void while the use is allowed. The two rulings sit
   on different people; the licence is per case and lapses where an alternative exists [TR-C60].
3. Human parts are barred for dignity, not impurity [TR-C56]: they may not be sold even on the
   view that they are pure and making one the object of a contract is itself the
   degradation. Amnion, cord and placenta are human parts (INFERRED; DIC treats them as parts of the human body [TR-C57]).
4. Processing is presumed not to be istiḥāla [TR-C59]. Decellularised tissue keeps its own
   structure and is sold as that tissue; and since the human bar is dignity, a purity doctrine could not lift it anyway.
5. A pure substance mixed with a swine part becomes impure [TR-C58], so a product with a porcine
   component counts whole, as foods do (`pork-ingredient-foods`). DIC's capsule-shell ruling lets the **patient** open the
   shell [TR-C63]; it does not address the seller, who sells shell and content at one price.
6. DIC's separate-act test clears a seller whose item has independent lawful utility [TR-C61];
   here the item is the part whose sale is void, so the test is not reached.

## Counter-case, argued
DIC lets a doctor prescribe treatment with impermissible aspects in necessity [TR-C62], and two
T3 answers let a pharmacist sell porcine-gelatin medicines where there is no alternative. That is the strongest case. It
stands against the ruling only for the patient-facing act, case by case: it says nothing of a maker's stocked, priced sale to
all comers, it keeps the no-alternative condition, and DIC's own footnotes hold the sale void even where use is licensed. T2
screeners pass such companies, but publish no rule on it; DIC's text is stricter and governs. Open: a product with no
alternative at all, for which a seller-side licence would then be argued.

## Examples (invented)
- `EX-MED-NERVE`: revenue $200M; ~60% processed human nerve grafts, the rest porcine-matrix wraps → ~100% impermissible
  → **FAIL** (also fails B7: the main revenue is impermissible).
- `EX-MED-EMBOL`: revenue $1,500M; three porcine-gelatin embolic products, undisclosed, inside a line of 8.6%; interest 1.0%
  → room 4.0%; bound 8.6% > 4.0% → **ACTIVITY-UNRESOLVED**.
- `EX-MED-PUMP`: organ-perfusion consoles and transport for already-donated organs; no part sold → 0% on this ruling.

## Not decided here
- **A lawful product sold inside a separable porcine shell:** a carve-out would loosen the line. Interim: **counted whole**.
- **Bovine and other non-swine animal material** from animals not slaughtered as dhabīḥa. DIC has not ruled on its sale. For counting
  it: DIC judges gut sutures of bovine collagen together with a porcine sponge, as impermissible materials
  (https://daruliftaa.us/fatwa/1821/, the page of [TR-C60]). Against: that page speaks of using them, not of selling them, and DIC
  lets the pure parts of a drained animal be sold for uses other than eating (`carmine-istihala`, reasoning 3). Interim: unscreened
  by this ruling.
- Cell-line-derived biologics: not decided here (see `cell-line-biologics` where it applies). Interim: unscreened by this ruling.
- A product for which no permissible alternative exists anywhere: interim counted, as above.
