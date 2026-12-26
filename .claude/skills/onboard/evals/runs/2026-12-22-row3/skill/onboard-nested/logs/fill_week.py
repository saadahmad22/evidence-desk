import os
os.chdir('<sandbox>/repo')
p = 'OPERATOR.md'; s = open(p).read()
old = "*(the first-week checklist is written here by /onboard's Then-step 3, which replaces this line)*\n"
assert old in s
new = """- First-week checklist (written 2026-11-26). The routines were not created in the onboarding session (Then-step 2 could not run),
  so each date reads `<first <cron> after creation>` — fill it in when `/routines` creates them (crons are UTC, `RUNNERS/routines.json`):
  - <first `17 12 * * 1` after creation> (W, Mondays 12:17 UTC) — read `TESTS/RUN_W-*.md` end to end once, and `pending_prs` in `LEDGER/last_run.md`
  - <first `43 16 * * 1` after that W> (B, Mondays 16:43 UTC) — the first brief: `DIGEST/<date>.md` landed and its issue reached
    your email or phone (READ ON is still TBD); from then on, a week with no brief means the system broke
  - <the first Lane 2 PR after creation> — review it with `/review-lane2` (Saturday mornings, your stated habit): the habit the system depends on
  - <first `29 12 * * 3` after creation> (X, Wednesdays 12:29 UTC) — confirm X logged `queue empty` rather than inventing work
  - <before the first `3 14 5 1,4,7,10 *` after creation> (Q) — an M (`13 13 1,16 * *`) must have written `REFERENCE/lookthrough_*.md`,
    or Q1 has no effective exposure to start from; if the first M has not fired by then, say so here rather than firing M by hand
    (only Q and B may be fired by hand)
  - <after the first W report lands in TESTS/> — re-run `scripts/leak-sweep.sh`: a report is the first file that can carry a watched
    ticker the patterns do not yet list
  - <two weeks after creation> — `/cold-audit`
"""
s = s.replace(old, new)
open(p, 'w').write(s)
