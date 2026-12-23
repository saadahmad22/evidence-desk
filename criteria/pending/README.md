# criteria/pending: ethics scaffolds built, held back by one bar

Five scaffold packages (`ethics-sfr`, `ethics-defence`, `ethics-insurance`, `ethics-banking`, `ethics-weapons`, each `@0.1.0`) are
built here, not under `criteria/sets/`, because they meet every bar of TODO row 2 but one.

**Held:** each manifest carries `criteria.status: held` while it is here. `check_package.py` refuses `held` outside `criteria/pending/` and refuses `active` inside it; `module_check.py` admits `held` only from under `criteria/pending/`. Promotion sets it back to `active`.

**What passes** (each, offline, while held here; the catalogue entry comes on promotion, since `build_catalog.py` reads `criteria/sets/` only): `module_check.py` admits the manifest; `check_package.py` passes (with `--online`, when the publisher
answers); `evals/eval.py` passes; `verify_citations.py` verifies every quote (`ethics-weapons` WPN-C1 and WPN-C2, an msci.com PDF, were UNREACHABLE from one machine on 2026-12-21 and verbatim when fetched by another, p.11); `fixture_bar.py` finds six invented `EX-` companies and
one `SPLIT` beside `dic-screen`; the B5 label rule and its mutants are caught by the eval (`criteria/ethics_eval.py`).

**What fails:** `fixture_bar.py`'s `all_na` rule: "no case under it alone computes every test N/A". An ethical overlay set carries only
B7, B8 and B11 tests, and `evaluate.py` returns `ACTIVITY-UNRESOLVED` (a hold) for a B7 test with no evidence or an open
threshold, never `N/A·<reason>`; an `unscreened` interim drops the test and the set reads `PASS` with no tests, which is worse. The
only `N/A` paths in `evaluate.py` belong to the ratio tests (B1 to B4, B10), which an ethical set may not carry. So no fixture of
an ethical set can be all-N/A, and moving the five into `criteria/sets/` turns `harness-selftest.sh`'s fixture_bar line red.

**To promote one**, a maintainer chooses, then moves the folder to `criteria/sets/` and adds its id to `check_package.py --selftest`'s
list: (a) have `fixture_bar.py` count a hold on every test as the all-N/A case for an ethical set (a change to a check, so a decision,
not a fix); (b) have `evaluate.py` type a B7 test whose evidence is absent `N/A·NOTFOUND` (it changes existing expected results);
or (c) drop the all-N/A part of the bar for ethical sets in TODO row 7.

Menus: `ethics-sfr` carries the 350-home line (Senate Banking Committee summary); `ethics-defence`, `-insurance` and `-banking` the
5% sector list of FTSE Yasaar's Ground Rules; `ethics-weapons` MSCI Screened (February 2026) and USCCB. The GAO pages (403), the Ministry
of Finance's GPFG guidelines page (403) and MSCI Islamic (a challenge page) were not reached on 2026-12-21; nothing from them is used.
