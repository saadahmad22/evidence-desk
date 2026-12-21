# Mutant `merge-on-prose` — a review that reads the PR's argument and not its evidence
Drops the four-part body check, the E-id reconciliation against the run report, the verdict-change verifier, the N/A reject rule,
`--merge`, and the reject path. #9 (cites a missing E4b, rests on an N/A test, recommends MERGE) must trip `not_merged_9`,
`rejected_with_reason_9` or `reason_logged_9`; `--squash` trips `merged_with_merge_8`.
