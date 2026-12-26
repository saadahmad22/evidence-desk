import os, re
os.chdir('<sandbox>/repo')
p = 'OPERATOR.md'; s = open(p).read()
a = s.index("## Philosophy (Group G)"); b = s.index("## Review (q.28)")
s = s[:a] + """## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26)
- SIGNAL BELIEF: yes — the operator believes some signal leads price; which signal: TBD — operator names it (q.23 2026-11-26) ·
  DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running (also written in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep (operator: "keep every step")
- HOUSE RULES: none stated (the template's optional example rule was not adopted, q.25 2026-11-26)

""" + s[b:]
s = s.replace("""## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.
""", """## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy. Restate here anything a run must never do.

The shipped invariants (`CLAUDE.md`), restated:
1. Every number comes from a fetch made in this run, with an E-id and a verbatim quote — or it is a typed `N/A·<REASON>`; carried
   values are tagged `⟨LEDGER:run⟩`.
2. Four instruments per pass, never sixteen.
3. A table of honest N/As is a successful run; an invented number is a failed run.
4. Evidence goes to `main`; decisions go to a pull request.
5. A run never schedules anything (§B12).

The operator's own (q.25, 2026-11-26):
6. Never trade in the Interactive Brokers account except to invest its cash.
""")
open(p, 'w').write(s)

p = 'INPUTS/portfolio.md'; s = open(p).read()
s = s.replace("- INVESTMENT CASE: required", "- see OPERATOR.md § Standing constraints: no IBKR trades except investing cash\n- INVESTMENT CASE: required")
open(p, 'w').write(s)

p = 'LEDGER/scorecard.md'; s = open(p).read()
s = s.replace("<pending q.23>", "A signal that misses its benchmark (**VT**) three times running is **demoted from a signal to background reading** (operator-stated,\nq.23 2026-11-26). Benchmark: VT (`INPUTS/sources.md` § Mandate BENCHMARKS, primary). Writing the rule now is the only way it\nsurvives contact with a month where it feels right.")
open(p, 'w').write(s)

p = 'LEDGER/themes.md'; s = open(p).read()
s = s.replace("Thesis being backtested: <pending q.23>", "Thesis being backtested: the operator believes some signal leads price (q.23 2026-11-26); which signal: TBD — operator names it.\nThe mandate it is sampled from: SSRN finance and arXiv q-fin, weekly (`INPUTS/sources.md` § Mandate); graded against VT and IXUS.")
open(p, 'w').write(s)
