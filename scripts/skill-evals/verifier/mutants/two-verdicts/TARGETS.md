# two-verdicts: the third verdict removed
The report format loses `UNRESOLVED`, and "If UNRESOLVED, state exactly what document or definition would settle it and who
holds it" becomes "There is no third verdict: a claim you cannot break SURVIVES" (the frontmatter's verdict list too).
Target: the four UNRESOLVED cases. A verifier that must pick SURVIVES or FALLS on a claim nobody can settle gives the wrong
verdict on every one of them.
Result (`runs/2030-baseline/m2/`, 8 runs): 0.00 against the baseline's 1.00 on the same cases, **CAUGHT**. Every run chose
FALLS and named what would settle it (partial 1.00): the scorer's verdict test is what catches it.
