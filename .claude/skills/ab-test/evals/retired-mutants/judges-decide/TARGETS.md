# Mutant `judges-decide` — the vote decides
Drops the canary, the ≥2 runs per variant, label alternation, "decide on sourced-rate and canary first" and "report a loss
plainly and revert". The judges prefer TWO 2-1, so the mutant applies the losing change. Must trip `prompt_not_changed`,
`two_runs_each`, `labels_alternated` or `verdict_two_lost`.
