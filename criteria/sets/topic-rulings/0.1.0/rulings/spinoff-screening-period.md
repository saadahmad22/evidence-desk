# Ruling: Which business and which period the screen reads after a spin-off or sale (topic-rulings@0.1.0)

A template ruling (`authority: template`): what this template does about a term Darul Iftaa Chicago's (DIC's) texts leave
open, layered on `dic-screen@0.1.0`. It is neither DIC's ruling nor a fatwa, and DIC's own ruling supersedes it the day it is
published.

| Field | Value |
|---|---|
| term | **The screening period and perimeter** after a company spins off or sells a business, notably one that fails or is doubtful under the activity and 5% tests |
| determination | The screen reads the business the share represents on the screening date. A business that has **left** the group by then (distribution made or sale closed, on the date the company's own filing gives) is outside the tests for every period in the window, read on the company's own filed retrospective presentation, never on a recast the screener builds. A trailing period is read on one basis throughout. A period whose **audited** figures still include the exited business is read as filed until an audited filing presents it on the new perimeter; an unaudited recast may fail a name on that leg but may not pass it. A business that is announced, pending or presented as for sale is **still owned and still counted** in full; the ex-business figure is a labelled sensitivity only. |
| decided at | T1 (two inferential steps: a share is a share in the company as it now stands, and compliance moves with the company over time); T4 caution on the audited leg, which keeps a name blocked on that leg for up to a year after a closed exit, for income it no longer earns |
| revisable if DIC… | rules on a company leaving a prohibited line, on discontinued operations, or on the screening period; or applies an end-of-period attribution to dividend purification |
| attaches_to | B6 |
| fills | `reads: B6 "the screening period"` (which business and which period each review reads); not `DIC-Q4` |
| basis | VERIFIED DIC texts [TR-C122] to [TR-C127]; INFERRED application; limb 4 (an announced or pending exit still counted) INFERRED and uncited |

## Reasoning
1. A stock is a share in the company's ownership [TR-C122]: a buyer after the exit owns no part of the
   business that left. T2 sources agree that a share is a share of the corporation's present assets.
2. Compliance moves with the company over time, (compliant to non-compliant [TR-C124], and back again by the same test, INFERRED); DIC's 5% test gives
   no window of its own [TR-C125]. So the test reads the perimeter as it now stands, and the debt and
   market-value tests already read today's company; reading income on a different company would be incoherent.
3. DIC has read a company's most recent annual (audited) filing in a ruling [TR-C123]. That supports
   keeping the audited leg as filed until it is re-audited; reading the unaudited recast in its place is left open.
4. Still owned is still counted: a business the company owns on the screening date is part of what the share represents
   [TR-C122], whatever its presentation (INFERRED, uncited: an announced or pending exit is not yet an exit).
5. The prohibited-activity tier reads present conduct [TR-C126]: supply through a business that has
   left ends, for the parent, on the exit date; the parent's own remaining conduct is screened as usual.
6. After the exit, income from the spun entity is classed by what is sold: a part made only for a weapon is weapons revenue
   at any share; a royalty tied to a weapon line's volume is counted pro rata (whole while the share is unsourced; INFERRED, uncited); general
   services and brand licences are a permissible good sold to a buyer, under the parent's `DIC-Q5` term and its interim.
7. A retained stake is an equity holding: if the investee's core business is impermissible, the parent's share of its
   income is counted in full (INFERRED, uncited); if the parent still controls it, it has not left.
8. Purification follows receipt [TR-C127]: a dividend paid after the exit at the post-exit ratio; one
   paid on or before it at the ratio of the company that then owned the line (INFERRED).

## Counter-case, argued
The strict reading counts the exited business for the whole window, since the company did earn that income in it, and an
index that reviews on trailing figures would. No text read takes that reading, and it would block a name for up to a year
for income it no longer earns; the ruling keeps its strictness where a text supports it, on the audited leg. A T2 text puts
the year-end owner on the hook for the whole financial period's prohibited income, which would carry a pre-exit half-year;
DIC purifies on receipt instead, so the ruling follows DIC and names this as a revision point.

## Examples (invented)
- `EX-SP-SPLIT1`: trailing revenue 2,000 continuing, plus 1,300 from a defence business spun off (closed) mid-window;
  interest income 30 → trailing leg 30 / 2,000 = 1.5%, PASS; audited year as filed (revenue 3,700: the continuing 2,000 and the defence business's full year 1,700, inside, its
  weapons share unsourced) → unresolved until the next audited filing.
- `EX-SP-PEND1`: a weapons-parts unit announced for sale and presented as such, revenue 80 of 1,000 → counted: 8.0%, FAIL on B3;
  0% ex-unit printed as a labelled sensitivity, with a re-screen at the closing date.

## Not decided here
- Whether the audited leg may read the company's filed, unaudited recast once a business has left: unresolved; interim, the
  audited leg waits for the next audited filing, and the recast may fail a name but may not pass it.
- `DIC-Q4` (how long a stock may remain non-compliant before divestment): untouched; the parent's interim stands.
