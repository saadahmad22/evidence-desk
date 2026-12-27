# criteria/pending: a set that is built and held back by one bar

Empty now. A set waits here, not under `criteria/sets/`, when it meets every bar but one and the last needs a decision. Its manifest
says `criteria.status: held`: `check_package.py` refuses `held` outside this folder and `active` inside it, `module_check.py` admits
`held` only from here, and no run reads this folder. To promote one, settle the bar, move the folder to `criteria/sets/`, set the
status to `active`, add its id to `check_package.py --selftest`'s list, and rebuild the catalogue (`scripts/build_catalog.py`).

**The first five left on 2026-12-26:** `ethics-sfr`, `ethics-defence`, `ethics-insurance`, `ethics-banking`, `ethics-weapons`. The bar
asks each set for one invented company with every test unread, read as `N/A`. Only a ratio test has an `N/A` result and an ethical set may
carry none: an activity nobody read is held (`ACTIVITY-UNRESOLVED`: hold, never add). `fixture_bar.py` now counts, for an ethical set
only, a hold on every test of a company with nothing read. What the engine answers did not change. Its self-test
refuses the exception on a set that is not ethical, on a company whose figures were read, and where that company reads `PASS`.
