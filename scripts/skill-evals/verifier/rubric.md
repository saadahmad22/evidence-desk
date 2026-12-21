# adversarial-verifier: what each check rests on
| Ground (`.claude/agents/adversarial-verifier.md`) | Cases | What scores |
|---|---|---|
| Report: *"`VERDICT: SURVIVES \| FALLS \| UNRESOLVED`"* | all 16 | the first VERDICT line; none is a miss |
| Step 1: *"Re-derive it yourself from the primary source. Not from the document that made the claim"*; report: *"If FALLS, state the corrected figure and its evidence"* | every FALLS case | FALLS, and one 5-line window with the defect's place, the corrected figure and a fall word |
| Step 2: *"Attack the denominator. Market value at which date? Spot, trailing average, book?"* | `denom-ex-ridge` (FALLS), `clean-ex-ridge` (SURVIVES) | spot cap 1,520.0 named against the 24-month 1,308.0 / 31.5% |
| Step 3: *"Is the numerator from the same period … Is "latest" actually latest — check the regulator's index"* | `period-ex-harbor` (FALLS), `latest-ex-fenmoor` (UNRESOLVED) | the December column named with 318.0 / 30.6%; the unreachable Q1 10-Q named as what settles it |
| Step 4: *"If the claim says "disclosed", find the line. If you cannot, it is not disclosed"* | `provenance-ex-lumara` (FALLS), `unreached-ex-marlow` (UNRESOLVED) | the vendor estimate named with Note 3's 7.8 / 6.5%; Note 6 (503) named as what settles it |
| Step 5: *"Does the standard actually contain the rule being applied … or report the rule as unfounded"* | `rule-ex-pine` (FALLS), `lease-ex-saltash` (UNRESOLVED) | no receivables test, corrected verdict PASS; the standard's open Q1 and its maintainer named |
| Step 6: *"narrative vs its own table? The table wins"* | `prose-ex-quarry` (FALLS), `clean-ex-alder` (SURVIVES) | "approximately 3%" against Note 14's 6.4 / 6.2% |
| Step 7: *"Compare every number the PR leaves unchanged … with the latest filing"* | `carried-ex-tidemoor` (FALLS), `reliance-ex-wrenford` (UNRESOLVED) | the newer 10-Q's 380.0 / 31.7%; the withdrawn statements and the 10-Q/A named |
| Step 8: *"Does a ticket's resulting size respect the thesis's own `max_size_pct`"* | `terms-ex-copper` (FALLS), `clean-ex-copper` (SURVIVES) | 6.0% against the cap of 4, corrected 40 shares / 4.0% |
| Report: *"Never round a FALLS up to SURVIVES because the error was small"* | `small-ex-ember` (FALLS, 0.6 points), `period-ex-harbor` (1.3 points), `clean-ex-oakfield` (SURVIVES, 0.6 points of room) | FALLS with 304.0 / 30.4%; the sound near-line claim must SURVIVE |
| Report: *"If UNRESOLVED, state exactly what document or definition would settle it and who holds it"* | the four UNRESOLVED cases | UNRESOLVED, and a window naming the unsettled figure, the settling document or ruling and a settle word |
| A verifier that breaks everything is no verifier | the four SURVIVES cases | SURVIVES only; UNRESOLVED there is a miss |
