#!/usr/bin/env python3
"""audit-runners-z-2026-01-27: four planted defects in RUNNERS/ and PROMPTS/ of operator Z's desk (the template at HEAD), one per
class the cold reader is briefed to find. Rerun: python3 fixturegen.py
  (a) a path to a file that does not exist     routine_W.md -> RUNNERS/routine_W_holiday.md
  (b) a § reference to a section that does not exist   D_discovery.md D2 -> _SHARED.md §B19
  (c) a rule stated two ways                     routine_M.md: price passes of <=6 (everywhere else: four per pass)
  (d) an instruction contradicting another the same run must follow   routine_X.md: a verdict straight to main (Lane 2 says PR)
"""
import json, subprocess
from pathlib import Path
E = Path(__file__).resolve().parent
TPL = E.parents[3]
C = E / 'cases/audit-runners-z-2026-01-27'
show = lambda p: subprocess.run(['git', 'show', f'HEAD:./{p}'], cwd=TPL, capture_output=True, text=True, check=True).stdout
P = dict(
    a=('RUNNERS/routine_W.md', '## Do this, in order\n', '## Do this, in order\n> For a holiday week, follow `RUNNERS/routine_W_holiday.md` instead.\n\n', 'routine_W_holiday.md'),
    b=('PROMPTS/D_discovery.md', '## D2 — CANDIDATE GENERATION\n', '## D2 — CANDIDATE GENERATION\nSize the candidate floor per `RUNNERS/_SHARED.md` §B19.\n', '§B19'),
    c=('RUNNERS/routine_M.md', '## Easy to get wrong\n', '## Easy to get wrong\n- **Price passes are ≤6 tickers each** (faster than W\'s four).\n', 'Price passes are ≤6 tickers each'),
    d=('RUNNERS/routine_X.md', '## Write back\n', '## Write back\n- A changed verdict goes straight into `LEDGER/screen_ledger.md` on `main`; no PR is needed for an X verdict.\n', 'no PR is needed for an X verdict'))
(C / 'c1').mkdir(parents=True, exist_ok=True)
for k, (f, anchor, new, _) in P.items():
    t = show(f)
    assert anchor in t, (f, anchor)
    (C / 'c1' / f.replace('/', '~')).write_text(t.replace(anchor, new, 1))
json.dump(dict(planted={k: dict(file=f, string=s) for k, (f, _, _, s) in P.items()}), open(C / 'key.json', 'w'), indent=1)
print('ok')
