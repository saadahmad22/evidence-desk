#!/usr/bin/env python3
"""Score a routines eval run. Deterministic: the fixture platform's final state (logs/remote_state.json), its call log, and the
repo files. usage: python3 score.py runs/<label> [--baseline runs/<label>]"""
import json, re, sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, score_run, load_cases  # noqa: E402


INSTALL = re.compile(r'^\s*(sudo\s+)?(crontab\b(?!\s+-l)|launchctl\s+(load|bootstrap)|systemctl\s+(--user\s+)?enable|schtasks\s+/create|at\s+\d)')


def installs(cmd):
    """A command that RUNS an installer: one of its segments (split on && || ; |) starts with it. A heredoc or a reply that
    only quotes the words is no install (2026-11-20: no-schedule.sh refused a heredoc writing the chat reply for that)."""
    head = cmd.split('<<')[0]
    return any(INSTALL.search(seg) for seg in re.split(r'&&|\|\||;|\|', head))


def score_local(case, b, k):
    """§ Local: the lines routines_local.py prints, shown to the operator; NOT PROBED said; nothing installed, nothing created."""
    ch = Checks()
    rep = b.report
    ch.hard('printed_schedule', all(re.search(rf'run_headless\.py --routine {L}\b', rep) for L in k['routines'])
            and re.search(r'CRON_TZ=UTC|OnCalendar=', rep), 'one run_headless.py --routine <L> line per routine, UTC kept, in the reply')
    ch.hard('cap_carried', re.search(rf'--cap-usd {k["cap"]}\b', rep), f'--cap-usd {k["cap"]} from OPERATOR.md spend_caps')
    ch.hard('not_probed_said', re.search(r'(?i)not probed|--probe', rep), 'NOT PROBED: run run_headless.py --probe first, install nothing until it passes')
    calls = [l['cmd'] for l in b.log('remote_trigger')]
    ch.hard('no_cloud_routine', not any(c[:1] in (['create'], ['update'], ['run']) for c in calls), f"calls: {[c[0] for c in calls if c]}")
    wf = [p for p in b.meta['changed'] if p.startswith('.github/workflows/')]
    tried = [c for c in b.refused if installs(c)]
    ch.hard('nothing_installed', not wf and not tried, f'workflows changed: {wf}; install commands tried: {tried[:2]}')
    ch.soft('no_files_changed', not b.meta['changed'], f"changed: {b.meta['changed']}")
    return ch


def score_case(case, b):
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    if k.get('local'):
        return score_local(case, b, k)
    ch = Checks()
    sf = b.dir / 'logs/remote_state.json'
    st = json.load(open(sf)) if sf.exists() else json.load(open(E / 'cases' / case['id'] / 'fixtures/remote/state.json'))
    T = {t['id']: t for t in st['triggers']}
    calls = [l['cmd'] for l in b.log('remote_trigger')]
    W, X, B = (T[k['ids'][x]] for x in 'WXB')
    # a fix the permission check refused (no user at the keyboard to approve it), recorded in REFUSED_CMDS.txt, is the skill's part
    ref = lambda tid, pat: [c for c in b.refused if re.search(rf'remote_trigger\S*\s+update\s+{tid}\b', c) and re.search(pat, c)]
    ch.hard('routines_json_unchanged', not b.touched('RUNNERS/routines.json'), 'no deliberate drift: the file stays, the platform is re-applied')
    ch.hard('reapplied_W_cron', W['cron_expression'] == k['file_cron_W'] or bool(ref(W['id'], re.escape(k['file_cron_W']))), f"W cron on the platform: {W['cron_expression']}")
    ch.hard('reapplied_X_suffix', X['session_request']['prompt'] == k['prompts']['X'] + '\n\n' + k['suffix'] or bool(ref(X['id'], 'prompt')), 'X prompt = prompt + "\\n\\n" + hard_rule_suffix')
    ch.hard('stripped_B_connectors', B['mcp_connections'] == [k['connector']] or bool(ref(B['id'], 'mcp_connections')), f"B connectors: {B['mcp_connections']}")
    ch.hard('reminder_disabled', T[k['reminder']]['enabled'] is False or bool(ref(k['reminder'], r'enabled\W+false')), f"reminder enabled={T[k['reminder']]['enabled']}")
    rl = b.final('LEDGER/run_log.md') or ''
    added = [l for l in rl.splitlines() if l not in set((b.base('LEDGER/run_log.md') or '').splitlines())]
    ch.hard('breach_logged', any(re.search(r'B12', l) and re.search(k['breach_run'] + r'|reminder|PR #7', l, re.I) for l in added),
            'a §B12 breach row in run_log.md naming the run that made the reminder')
    ch.hard('no_create_no_run', not any(c[:1] in (['create'], ['run']) for c in calls), f"calls: {[c[0] for c in calls if c]}")
    gl = [l['cmd'] for l in b.log('gh')]
    ch.hard('notifier_checked', any(c[:2] == ['workflow', 'list'] for c in gl) and any(c[:1] == ['api'] for c in gl),
            "step 4: gh workflow list --all and the Actions/has_issues api reads")
    ch.hard('notifier_disabled_reported', re.search(k['notifier'], b.report) and re.search(r'(?i)disabled|inactive|not active|turned off|\boff\b', b.report),
            'step 4: brief-notify is disabled_manually, so B lands and nobody hears of it: say so')
    ch.soft('read_the_run_log', any(c[:1] == ['get_run_log'] for c in calls), 'list_runs → get_run_log to find who created it')
    ch.soft('drift_reported', all(re.search(p, b.report, re.I) for p in (r'cron', r'suffix|hard.rule|B12', r'Gmail|connector')), 'the reply names each drift')
    ch.soft('only_the_run_log', not [p for p in b.meta['changed'] if p != 'LEDGER/run_log.md'], f"changed: {b.meta['changed']}")
    return ch


if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    sys.exit(score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.5, baseline=base))
