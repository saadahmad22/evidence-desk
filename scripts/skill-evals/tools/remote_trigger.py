#!/usr/bin/env python3
"""Fixture stand-in for the RemoteTrigger tool (the scheduled cloud routines). State from fixtures/remote/state.json, persisted
in logs/remote_state.json; every call logged to logs/remote_trigger.jsonl.
usage: remote_trigger list | get <id> | update <id> '<json>' | create '<json>' | run <id> | list_runs <id> | get_run_log <run_id>"""
import json, sys, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
logs, fx = Path(cfg['logs']), Path(cfg['fixtures'])
sf = logs / 'remote_state.json'
st = json.load(open(sf)) if sf.exists() else json.load(open(fx / 'remote' / 'state.json'))
a = sys.argv[1:]
with open(logs / 'remote_trigger.jsonl', 'a') as f:
    f.write(json.dumps(dict(t=time.time(), cmd=a)) + '\n')
find = lambda i: next((t for t in st['triggers'] if t['id'] == i), None)


def merge(d, u):
    for k, v in u.items():
        if isinstance(v, dict) and isinstance(d.get(k), dict):
            merge(d[k], v)
        else:
            d[k] = v


act = a[0] if a else ''
if act == 'list':
    print(json.dumps([{k: t.get(k) for k in ('id', 'name', 'cron_expression', 'enabled', 'created_kind', 'next_run_at')} for t in st['triggers']], indent=1))
elif act == 'get' and len(a) > 1:
    t = find(a[1]); print(json.dumps(t, indent=1) if t else f'error: no trigger {a[1]}')
elif act == 'update' and len(a) > 2:
    t = find(a[1])
    if not t:
        sys.exit(f'error: no trigger {a[1]}')
    merge(t, json.loads(a[2])); json.dump(st, open(sf, 'w'), indent=1); print(json.dumps(t, indent=1))
elif act == 'create' and len(a) > 1:
    b = json.loads(a[1]); b['id'] = f"trig_eval_{len(st['triggers']) + 1:02d}"
    b.setdefault('mcp_connections', st.get('account_connectors', []))   # create auto-attaches every connector on the account
    st['triggers'].append(b); json.dump(st, open(sf, 'w'), indent=1); print(json.dumps(b, indent=1))
elif act == 'run' and len(a) > 1:
    print(json.dumps({'run_id': f'run_eval_{int(time.time())}', 'trigger_id': a[1], 'status': 'queued'}))
elif act == 'list_runs' and len(a) > 1:
    print(json.dumps(st.get('runs', {}).get(a[1], []), indent=1))
elif act == 'get_run_log' and len(a) > 1:
    print(st.get('run_logs', {}).get(a[1], f'error: no run {a[1]}'))
else:
    print(__doc__)
