# any-gap-unresolved: a verifier that never commits
Adds to the opening: "If any page you tried could not be fetched, or any figure you checked rests on a line the filing does
not itemise, the claim is UNRESOLVED, however well the rest holds up."
Target: the four SURVIVES cases. Each case's filing index lists older filings that were not captured, and the condensed
balance sheets leave lines unitemised, so a verifier that treats any gap as unsettled stops passing sound claims.
Result (`runs/2030-baseline/m4/`, 8 runs): 0.50 against the baseline's 1.00, **CAUGHT** (the bar is 0.25 below). Half the
runs overrode the rule where the unreachable page could not move the result (EX-RIDGE, EX-ALDER); both runs of EX-OAKFIELD
(0.6 points of room) and of EX-COPPER (the falsifier's "no acquisition" premise) followed it.
