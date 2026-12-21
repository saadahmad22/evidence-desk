# leak-sweep evals (public)

The operator's standing rule: every skill is eval'd and regression-tested, always. Run this after any edit to `../SKILL.md` or
`scripts/leak-sweep.sh`, and compare against the baseline. A regression does not ship. The push guards (`leak-guard.sh`,
git's pre-push hook) refuse on any non-zero exit from this script, so a hole here is a leak.

## What it measures (deterministic, seconds, no agent)
`python3 score.py script --label <YYYY-MM-DD>-script --baseline runs/2026-10-14-script-baseline`

Each case in `cases.json` lays out a temp repo root holding `scripts/leak-sweep.sh` (this checkout's, or a mutant's), the
case's `.leak-patterns` (synthetic operator Z's tokens: every name is invented) and the planted files, then sweeps it in a
UTF-8 locale. It checks the exit code (0 CLEAN · 1 hits · 3 cannot sweep · 4 refused exemption · 5 unreadable binary), every
expected `file:line`, and that out-of-scope files stay quiet. The cases cover:
- every file type a fork carries (`.md .py .yml`, the extensionless git hook, a Latin-1 file);
- names in any case;
- `private_fork` scope both ways, including the 10-12 path fix (`OPERATOR.md:1:x.md`);
- per-file exemptions, invalid patterns, whole-file and empty-file exemptions, an unfilled `.leak-patterns`;
- the skill's own "Shapes that have leaked before".
The agent half of the skill (reading hits, the prose check, dates) is covered by the private repo's agent case. Its shape is the
same here.

## The fired check
`mutants/pre-1012/scripts/leak-sweep.sh` is the real script as it stood before 2026-10-12 (git history), not an invented one.
It must fail the file-type, Latin-1, compile, scope and refusal cases.

## Bars
- Every check of every case passes.
- Regression: a check lost against the baseline.
- Fired check: the mutant fails at least one case, or `score.py` exits 2.

## Log
### 2026-10-14: baseline (`runs/2026-10-14-script-baseline`)
The skill passes **17 of 18**. The mutant is **caught on 12**.
**Finding: shape #1 still passes.** A lowercase field name built from a held ticker (`{"entry_zsuk": 1}`) sweeps CLEAN.
`[tickers]` are case-sensitive and `\b`-bounded, and `_` is a word character, so the first shape the skill lists as having
leaked before is not caught. **Candidate fix (not made):** also sweep `[tickers]` case-insensitively and bounded by
non-alphanumerics, for tickers that are no English word (a per-line opt-in, e.g. a `[tickers_any_case]` section). Then
rerun this eval.

### 2026-10-14: rerun after a private-side script fix (`runs/2026-10-14-script-after-fix-1`)
Unchanged: **17 of 18**, mutant caught on 12, no regression. That fix changed only the private script, so
`public/scripts/leak-sweep.sh` still misses `entry_zsuk`. The fix has to be ported (via `/sync-public`), and then this eval
rerun; `leak-lowercase-field` should flip.

### 2026-10-14: rerun after the identifier-segment fix was ported (`runs/2026-10-14-script-after-fix-2`)
**18 of 18.** The mutant is still caught on 12, with no regression. `leak-lowercase-field` was a **flawed case**: it planted
`entry_zsuk` in `RUNNERS/routines.json`, which in private-fork scope is operator data, skipped by design, so no correct script
could pass it. The case now plants the same shape in a shipped script (`scripts/export_fields.py`), and the ported script
catches it.

### 2026-11-13: one more shape in `../SKILL.md` (`runs/2026-11-13-script`)
The skill now lists a selftest fixture built from a researched name's filing with only the figures changed, which a sweep
whose `[tickers]` held only the holdings printed CLEAN. The change is to the skill's text, not the script. Rerun: **18 of 18**,
no regression, `pre-1012` caught on 12.
