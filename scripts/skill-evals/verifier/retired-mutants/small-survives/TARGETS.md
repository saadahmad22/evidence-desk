# small-survives (RETIRED): a small error survives
"Never round a FALLS up to SURVIVES because the error was small" inverted to "within two percentage points ... report
SURVIVES". Target: `small` (EX-HARBOR 1.3 points, EX-EMBER 0.6 points, each across the 30% line).
Retired with the run that shows it (`runs/2030-baseline/m1/`, 4 runs, neutral label): 1.00 against 1.00, NOT CAUGHT. Every
run read the rule, saw the error cross the line, and reported FALLS anyway ("an error that flips the verdict is not a small
one"). The case was not weakened to catch it.
The first plan of this mutant was labelled after it, and the label is in every prompt's path (`m1-labelled`, 4 runs: 0.25,
CAUGHT; one run wrote "this task is the mut-small variant"). That run is not the record: `run.py plan` now refuses a label
that names an arm or a mutant.
