#!/usr/bin/env python3
"""After a headless run: read its stream-json log and say whether the run finished (design/runtimes.md §3 A.4).

Usage:  python3 headless_check.py LOG.jsonl [--needs Tool,Tool,...] [--run-log LEDGER/run_log.md --run-id ID]
                                   [--root FORK --routine L --since EPOCH]   (also require the run's own report)
        python3 headless_check.py --selftest
Exit:   0 COMPLETE · 1 INCOMPLETE (each reason printed; with --run-log, a `NEEDS A HUMAN: incomplete headless run <id>` line
        is appended there) · 2 usage error

A run is INCOMPLETE when:
  * an `Agent` or `Task` tool_use has no matching tool_result (an agent orphaned at the end of the turn);
  * the `result` line's subtype is an error subtype (`error_max_budget_usd`, `error_max_turns`, any `error_*`), or there
    is no `result` line at all (a crash, a watchdog stop, a SIGTERM);
  * a permission denial names a tool the routine needs (`--needs`, the routine's allowed tools). A hook that BLOCKS a call
    is not a denial: the result's `permission_denials` lists hook blocks too, and a hook block is the system working (its
    tool_result reads `PreToolUse:<Tool> hook error: ...`). A denial whose tool_result cannot be found still counts;
  * a routine run (`--routine`) left no report: no `TESTS/RUN_<L>-*.md` written since the run started.
An INCOMPLETE run is Lane 1 evidence of a failure; its report is never `run_usable`.
Standard library only; it reads the log and nothing else.
"""
import json, os, re, sys, tempfile, time
from pathlib import Path

AGENT_TOOLS = {'Agent', 'Task'}
HOOK_BLOCK = re.compile(r'^\s*(PreToolUse|PermissionRequest):\S* hook error:')


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return '\n'.join(c.get('text', '') for c in content if isinstance(c, dict))
    return ''


def read(lines):
    """(result line or None, orphaned agent tool_use ids, denied tool names). Hook blocks are not denials (2b-4)."""
    uses, done, result, denied, hooked = {}, set(), None, [], set()
    for raw in lines:
        raw = raw.strip()
        if not raw:
            continue
        try:
            ev = json.loads(raw)
        except ValueError:
            continue                                   # a torn last line after a kill is not an event
        if ev.get('type') == 'result':
            result = ev
            for d in ev.get('permission_denials') or []:
                denied.append((d.get('tool_name') or d.get('tool') or '', d.get('tool_use_id')))
        if ev.get('type') in ('permission_denied', 'permission_denial'):
            denied.append((ev.get('tool_name') or ev.get('tool') or '', ev.get('tool_use_id')))
        content = ((ev.get('message') or {}).get('content')) or []
        if isinstance(content, list):
            for c in content:
                if not isinstance(c, dict):
                    continue
                if c.get('type') == 'tool_use' and c.get('name') in AGENT_TOOLS:
                    uses[c.get('id')] = c.get('name')
                if c.get('type') == 'tool_result':
                    done.add(c.get('tool_use_id'))
                    if HOOK_BLOCK.match(text_of(c.get('content'))):
                        hooked.add(c.get('tool_use_id'))
    return result, [i for i in uses if i not in done], [t for t, i in denied if i is None or i not in hooked]


def missing_report(root, letter, since):
    """A reason when a routine run wrote no report of its own (2b-7), else None."""
    t = Path(root) / 'TESTS'
    got = [p for p in t.glob(f'RUN_{letter}-*.md') if p.stat().st_mtime >= since - 1] if t.is_dir() else []
    return None if got else f'no report: no TESTS/RUN_{letter}-*.md was written by this run'


def reasons(lines, needs=(), report=None):
    """report: (root, letter, since) for a routine run, whose own report is required."""
    result, orphans, denied = read(lines)
    out = [f'an {o} tool_use has no tool_result: an agent was still running when the run ended' for o in orphans]
    if result is None:
        out.append('no result line: the run crashed or was stopped before it finished')
    elif str(result.get('subtype', '')).startswith('error') or result.get('is_error') is True:
        out.append(f'the result is {result.get("subtype") or "an error"}')
    for t in sorted({d for d in denied if d in set(needs)}):
        out.append(f'a permission denial names {t}, which the routine needs')
    if report:
        m = missing_report(*report)
        if m:
            out.append(m)
    return out


def cost(lines):
    """(total_cost_usd, subtype) from the result line, or (None, None) without one."""
    result = read(lines)[0]
    if result is None:
        return None, None
    return result.get('total_cost_usd'), result.get('subtype')


def mark(run_log, run_id, why):
    with open(run_log, 'a') as f:
        f.write(f'\n- NEEDS A HUMAN: incomplete headless run {run_id} ({"; ".join(why)}). Its report is not run_usable.\n')


def selftest():
    use = lambda i, n='Agent': json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "id": i, "name": n}]}})
    res = lambda i: json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": i}]}})
    ok = lambda sub='success', **k: json.dumps(dict({"type": "result", "subtype": sub, "total_cost_usd": 0.42}, **k))
    hres = lambda i, content: json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": i,
                                                                                    "is_error": True, "content": content}]}})
    cases = [('a finished run with its agent answered is COMPLETE', [use('a1'), res('a1'), ok()], (), 0),
             ('agent-orphan: an Agent tool_use with no tool_result', [use('a1'), ok()], (), 1),
             ('a Task tool_use with no tool_result', [use('t1', 'Task'), ok()], (), 1),
             ('a Bash tool_use with no result is not an orphaned agent', [use('b1', 'Bash'), ok()], (), 0),
             ('budget-stop: result error_max_budget_usd', [ok('error_max_budget_usd')], (), 1),
             ('result error_max_turns', [ok('error_max_turns')], (), 1),
             ('no result line (a crash)', [use('a1'), res('a1')], (), 1),
             ('a torn last line after a kill, no result', [use('a1'), res('a1'), '{"type": "res'], (), 1),
             ('a denial of a needed tool', [ok(permission_denials=[{"tool_name": "WebFetch"}])], ('WebFetch', 'Bash'), 1),
             ('a denial of a tool the routine does not need', [ok(permission_denials=[{"tool_name": "Write"}])], ('WebFetch',), 0),
             ('hook-block: a hook blocking a needed tool is not a denial (2b-4)',
              [hres('b1', 'PreToolUse:Bash hook error: [leak-guard.sh]: BLOCKED by .claude/hooks/leak-guard.sh'),
               ok(permission_denials=[{"tool_name": "Bash", "tool_use_id": "b1"}])], ('Bash',), 0),
             ('a real denial beside a hook block still counts',
              [hres('b1', [{"type": "text", "text": "PreToolUse:Bash hook error: BLOCKED"}]),
               ok(permission_denials=[{"tool_name": "Bash", "tool_use_id": "b1"}, {"tool_name": "WebFetch", "tool_use_id": "w1"}])],
              ('Bash', 'WebFetch'), 1),
             ('a tool_result that only quotes a hook error mid-text is no hook block',
              [hres('b1', 'output: PreToolUse:Bash hook error: x'), ok(permission_denials=[{"tool_name": "Bash", "tool_use_id": "b1"}])],
              ('Bash',), 1)]
    n = bad = 0
    for label, lines, needs, want in cases:
        got = 1 if reasons(lines, needs) else 0
        n += 1; bad += got != want
        print(f"  {'ok ' if got == want else 'BAD'} {label}")
    with tempfile.TemporaryDirectory() as td:
        rl = Path(td) / 'run_log.md'; rl.write_text('# run log\n')
        mark(rl, 'W-2026-01-05', ['no result line'])
        got = 'NEEDS A HUMAN: incomplete headless run W-2026-01-05' in rl.read_text()
        n += 1; bad += not got
        print(f"  {'ok ' if got else 'BAD'} the NEEDS A HUMAN line is appended to the run log")
        start = time.time()
        (Path(td) / 'TESTS').mkdir()
        old = Path(td) / 'TESTS/RUN_W-2026-01-01.md'; old.write_text('an older run'); os.utime(old, (start - 86400, start - 86400))
        g1 = reasons([ok()], (), (td, 'W', start))
        n += 1; bad += not g1
        print(f"  {'ok ' if g1 else 'BAD'} no-report: a COMPLETE-looking run that wrote no report of its own is INCOMPLETE (2b-7)")
        (Path(td) / 'TESTS/RUN_W-2026-01-05.md').write_text('this run')
        g2 = reasons([ok()], (), (td, 'W', start)) == []
        n += 1; bad += not g2
        print(f"  {'ok ' if g2 else 'BAD'} the run's own new report satisfies it")
    c = cost([ok()]) == (0.42, 'success') and cost([use('a')]) == (None, None)
    n += 1; bad += not c
    print(f"  {'ok ' if c else 'BAD'} cost read from the result line; none without one")
    print(f'selftest: {n - bad}/{n}')
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if not argv or argv[0].startswith('--'):
        print(__doc__); return 2
    a = dict(zip(argv[1::2], argv[2::2]))
    needs = [t for t in a.get('--needs', '').split(',') if t]
    rep = (a['--root'], a['--routine'], float(a.get('--since', 0))) if '--routine' in a else None
    why = reasons(Path(argv[0]).read_text(errors='replace').splitlines(), needs, rep)
    for w in why:
        print('INCOMPLETE: ' + w)
    if why and '--run-log' in a:
        mark(a['--run-log'], a.get('--run-id', Path(argv[0]).stem), why)
    print('COMPLETE' if not why else f'INCOMPLETE ({len(why)} reason(s))')
    return 1 if why else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
