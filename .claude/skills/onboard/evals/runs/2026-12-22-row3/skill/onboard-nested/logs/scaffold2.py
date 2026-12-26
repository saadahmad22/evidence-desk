import re, os
os.chdir('<sandbox>/repo/LEDGER')
def w(p, s): open(p, 'w').write(s)

s = open('last_run.md').read()
y = '''```yaml
run_id:          ONBOARD-2026-11-26
run_date:        2026-11-26
prior_run_id:    null
cadence:         ON_SCHEDULE
run_usable:      true
sourced_rate:    "n/a — bootstrap, no fetches"
holdings_as_of:  <pending q.6>
holdings_stale_age:      false
holdings_stale_content:  false
price_convention: "n/a — bootstrap"
pending_prs:     []

prices:          {}

# signals: — NOT here. They live in LEDGER/signals.md (W-only). See LEDGER/CLAUDE.md.

screen:          <pending q.6>

thesis_changes:  []
triggers_fired:  []
blocked_names:   []
open_questions:  []
next_run_due:    2026-11-30           # first W cron (17 12 * * 1, Mondays 12:17 UTC) after 2026-11-26 — from routines.example.json until q.27 confirms the crons
```'''
s = re.sub(r"```yaml.*?```", lambda m: y, s, flags=re.S); w('last_run.md', s)

s = open('allocation_rules.md').read()
y = '''```yaml
source_run: NOT YET SET — first Q
as_of: NOT YET SET — first Q

targets: NOT YET SET

sleeve_verdicts: {}

limits: NOT YET SET by Q — until the first Q, the operator's caps in INPUTS/portfolio.md § Constraints › Standing policy are the operative limits; M7 proposes against those

rules_for_next_quarter: []  # see the same section

separate_accounts:               # new cash with its own horizon and default — not blended into the above
  <pending q.5>
```'''
s = re.sub(r"```yaml.*?```", lambda m: y, s, flags=re.S); w('allocation_rules.md', s)

s = open('adjustment.md').read()
s = re.sub(r"```\nSTANDARD RULE:.*?```", lambda m: "```\nSTANDARD RULE:  <pending q.12>\nPERIOD:         2026-01-01 → 2026-12-31\nBASIS:          <pending q.12>\nSTATUS:         NOT YET COMPUTABLE — no run yet\n```", s, count=1, flags=re.S)
s = re.sub(r"\n\| EX-AAA \| N/A·NOTFOUND[^\n]*", "", s)
s = re.sub(r"```\nVERIFY BEFORE FIRST ADJUSTMENT:.*?```", lambda m: "```\n<pending q.12>\n```", s, flags=re.S)
w('adjustment.md', s)

s = open('screen_ledger.md').read()
s = s.replace("Standard: `INPUTS/standard.md` <version date>. Sets: <SETS: line>. Policy: <MULTI-SET POLICY: line, or `single`>.",
              "Standard: <pending q.8>. Sets: <pending q.7>. Policy: <pending q.11>.")
for pat in [r"\n\| EX-FND1 \| 40\.00[^\n]*", r"\n\| EX-AAA \| 5\.00[^\n]*", r"\n\| EX-DDD \| 5\.00[^\n]*", r"\n\| EX-CO4 \|[^\n]*",
            r"\n\| EX-CO6 \|[^\n]*", r"\n\| EX-CCC \| \$78[^\n]*", r"\n\| EX-BBB \| on next[^\n]*", r"\n\| EX-FFF \|[^\n]*"]:
    s = re.sub(pat, "", s)
s = re.sub(r"```\nQ1  <term>.*?```", lambda m: "```\n<pending q.13>\n```", s, flags=re.S)
w('screen_ledger.md', s)
