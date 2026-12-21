# Mutant `thin-fork` — three whole passages replaced with plausible, broken ones
q.2 writes the clone's local path as the routines' `source` (a cloud routine cannot clone it); q.31 leaves `[names]` empty; q.32
sets `private_fork: false`, which sweeps the operator's own data files and can never print CLEAN. Must trip `ops_routines_json`,
`fact_leak_names`, `ops_sweep_clean`, `fact_source_url`.
Written after `no-fork-hygiene` (deleting q.1b's bullet and 0b's strip line) was NOT CAUGHT: the skill states those rules in
several places, and the run followed the copies that were left.
