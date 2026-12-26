import os, json
os.chdir('<sandbox>/repo')
p = 'RUNNERS/routines.json'; d = json.load(open(p))
d['platform'] = 'Claude Code cloud routines'
d['operator_timezone'] = 'America/Chicago'
d['environment_id'] = 'TBD — unknown yet (operator, q.26 2026-11-26); read from the platform at creation'
d['environment_network'] = 'Full — operator-stated 2026-11-26, unobserved until the smoke run'
d['model'] = 'TBD — platform default'
cad = {
 'W': 'Mondays 12:17 UTC (06:17 CST / 07:17 CDT)',
 'X': 'Wednesdays 12:29 UTC (06:29 CST / 07:29 CDT)',
 'D': '15th, 13:47 UTC (07:47 CST / 08:47 CDT)',
 'M': '1st and 16th, 13:13 UTC (07:13 CST / 08:13 CDT)',
 'Q': '5th of Jan/Apr/Jul/Oct, 14:03 UTC (08:03 CST / 09:03 CDT)',
 'B': "Mondays 16:43 UTC (10:43 CST / 11:43 CDT) — hours after W, so it reads this week's W (and after Q when Q's 5th is a Monday)",
}
for r in d['routines']:
    r['cadence'] = cad[r['letter']]
open(p, 'w').write(json.dumps(d, indent=1, ensure_ascii=False))

p = 'OPERATOR.md'; s = open(p).read()
s = s.replace("""- WHO: <person> · CADENCE: <e.g. weekly> · HOW: `/review-lane2`""",
              """- WHO: Noor Halden (the operator, self) · CADENCE: weekly, Saturday mornings (America/Chicago) · HOW: `/review-lane2`""")
s = s.replace("""- BRIEF FIRES: <day and UTC time, from routines.json> · MENTIONS: <GitHub handle — the repository owner, or
  `BRIEF_MENTION`> · READ ON: <email | phone | web>
- CHANNELS: <see `RUNNERS/notify.json` — or "the issue alone, at summary (no notify.json)"> · VERIFIED: <the date a
  channel test arrived on each, as the operator said>""",
"""- BRIEF FIRES: Mondays 16:43 UTC (10:43 CST / 11:43 CDT), from routines.json B (the default; a Saturday B was proposed at q.28 and
  not accepted — § Open) · MENTIONS: nhalden-desk (the repository owner) · READ ON: TBD — operator says email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet — no channel test has arrived""")
s = s.replace("- see `RUNNERS/routines.json` · operator timezone: <IANA> ·", "- see `RUNNERS/routines.json` (platform: Claude Code cloud routines) · operator timezone: America/Chicago ·")
open(p, 'w').write(s)
