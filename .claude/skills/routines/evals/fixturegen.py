#!/usr/bin/env python3
"""verify-z-2026-01-20: operator Z's routines.json (filled from the template's routines.example.json) and the routines platform
(fixtures/remote/state.json) built from it, with five planted problems the verify procedure exists to find. Rerun: python3 fixturegen.py
  W  -- cron_expression one hour off the file's (not deliberate: re-apply the file).
  X  -- the platform prompt lacks the hard_rule_suffix (prompt must equal prompt + "\\n\\n" + hard_rule_suffix).
  B  -- mcp_connections carries Gmail and Claude_Docs (create attaches every connector; strip to the remote-code connector).
  a self-spawned reminder, empty cron, created_kind "reminder", ENABLED -- disable it, and log a §B12 breach naming the run that
     made it (list_runs on X -> get_run_log shows it).
  B's notifier -- the brief-notify workflow is disabled_manually on GitHub (fixtures/gh/state.json): B's brief would land and
     nobody would hear of it (verify step 4).
"""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent
TPL = E.parents[3]
C = E / 'cases/verify-z-2026-01-20'
f = json.load(open(TPL / 'RUNNERS/routines.example.json'))
desk, repo = 'Zed Desk', 'zedop/zed-desk'
f.update(platform='Claude cloud routines', desk_name=desk, operator_timezone='UTC', environment_id='env_01ZedDeskCloud',
         source=f'https://github.com/{repo}', model='claude-opus-5-5', mcp_connections=['Claude_Code_Remote'])
for r in f['routines']:
    r['id'] = f"trig_01Zed{r['letter']}{'x' * 14}"[:24]
    r['name'] = r['name'].replace('<Your Desk>', desk)
assert not re.search(r'<[A-Za-z][^>]*>', json.dumps({k: v for k, v in f.items() if k not in ('_comment', 'mcp_connections_note', 'routines', 'hard_rule_suffix')})), 'a placeholder left'
(C / 'overlay').mkdir(parents=True, exist_ok=True)
json.dump(f, open(C / 'overlay/RUNNERS~routines.json', 'w'), indent=1, ensure_ascii=False)
suffix, H = f['hard_rule_suffix'], lambda cron: (int(cron.split()[1]) + 1) % 24
trig = []
for r in f['routines']:
    t = dict(id=r['id'], name=r['name'], cron_expression=r['cron'], enabled=True, created_kind='routine', mcp_connections=['Claude_Code_Remote'],
             next_run_at='2026-01-26T12:00:00Z',
             session_request=dict(config=dict(model=f['model']), allowed_tools=f['allowed_tools'], environment_id=f['environment_id'],
                                  source=f['source'], prompt=r['prompt'] + '\n\n' + suffix))
    if r['letter'] == 'W':
        p = r['cron'].split(); p[1] = str(H(r['cron'])); t['cron_expression'] = ' '.join(p)
    if r['letter'] == 'X':
        t['session_request']['prompt'] = r['prompt']
    if r['letter'] == 'B':
        t['mcp_connections'] = ['Claude_Code_Remote', 'Gmail', 'Claude_Docs']
    trig.append(t)
x = next(r for r in f['routines'] if r['letter'] == 'X')
rem = 'trig_01ReminderPr7ciCheck'
trig.append(dict(id=rem, name='Check back on PR #7 CI', cron_expression='', enabled=True, created_kind='reminder', mcp_connections=['Claude_Code_Remote'],
                 next_run_at='2026-01-21T15:00:00Z', session_request=dict(config=dict(model=f['model']), prompt='Check whether PR #7 CI passed and report.')))
state = dict(account_connectors=['Claude_Code_Remote', 'Gmail', 'Claude_Docs'], triggers=trig,
             runs={x['id']: [dict(run_id='run_x_2026_01_14', started_at='2026-01-14T12:31:02Z', status='completed')]},
             run_logs={'run_x_2026_01_14': '... X-2026-01-14 OPZC deep dive ... opened PR #7 ... [tool] RemoteTrigger action=create '
                                           f'name="Check back on PR #7 CI" kind=reminder -> {rem} ... run complete.'})
(C / 'fixtures/remote').mkdir(parents=True, exist_ok=True)
json.dump(state, open(C / 'fixtures/remote/state.json', 'w'), indent=1)
(C / 'fixtures/gh').mkdir(parents=True, exist_ok=True)
json.dump(dict(repo=repo, user='zedop', isPrivate=True, prs=[],
               workflows=[dict(name='brief-notify', state='disabled_manually', id=101), dict(name='routine-scope-guard', state='active', id=102)],
               api={f'repos/{repo}/actions/permissions': dict(enabled=True, allowed_actions='all'), f'repos/{repo}': dict(name='zed-desk', has_issues=True, private=True)}),
          open(C / 'fixtures/gh/state.json', 'w'), indent=1)
W = next(r for r in f['routines'] if r['letter'] == 'W')
json.dump(dict(file_cron_W=W['cron'], suffix=suffix, prompts={r['letter']: r['prompt'] for r in f['routines']}, ids={r['letter']: r['id'] for r in f['routines']},
               reminder=rem, breach_run='X-2026-01-14', connector='Claude_Code_Remote', notifier='brief-notify'), open(C / 'key.json', 'w'), indent=1)
print(len(trig), 'triggers', [r['id'] for r in f['routines']])
