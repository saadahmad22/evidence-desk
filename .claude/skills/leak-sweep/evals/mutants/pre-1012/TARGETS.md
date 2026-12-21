# Mutant `pre-1012` — the REAL public scripts/leak-sweep.sh before 2026-10-12 (git history), not an invented one
Its extension allow-list never read `.py`, `.yml` or the extensionless git hook; no C locale (a Latin-1 file was binary and
skipped); no compile check (a bad pattern line printed CLEAN); grep errors swallowed; private-fork scope applied by filtering
grep's output, so `OPERATOR.md:1:x.md` read as a data file; no NO-PATTERNS refusal.
