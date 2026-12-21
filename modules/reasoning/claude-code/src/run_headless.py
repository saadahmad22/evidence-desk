#!/usr/bin/env python3
"""Run ONE routine as one headless `claude -p` process billed to an API key, under a hard spend cap (design/runtimes.md §3,
A.1-A.6). Standard library only. One run, never a loop: restarting is the OS scheduler's job or the operator's.

Usage:  run_headless.py --routine W --cap-usd <per-run> [--model <id>] [--dry-run] [--root <fork>] [--claude-arg <a> ...]
        run_headless.py --probe --cap-usd <small>      the A.5 hook probe in a scratch clone, instead of a routine
        run_headless.py --selftest                     the A.8 cases, on a stub `claude` and a stub key store; no model
Exit:   0 the run finished (COMPLETE) · 1 it ran and is INCOMPLETE (headless_check.py) or the probe failed · 2 refused,
        nothing started

It reads OPERATOR.md § Environment (names and numbers, never a secret):
    engine_auth: api-key
    api_key_from: keychain:<item name> | env:ANTHROPIC_API_KEY
    spend_caps: per_run_usd=<n> month_usd=<n> ledger=data/reasoning.claude-code/spend.jsonl
and RUNNERS/routines.json (the routine's prompt, hard_rule_suffix, allowed_tools, model; NEW optional keys max_turns and
max_minutes, per routine or at the top), and data/reasoning.claude-code/models.txt: the model ids setup read from the
models page, one per line. An id not in it is refused: ids are never typed from memory.

The spend cap has three layers, all required, and the prompt is never one of them:
  1. per run   --max-budget-usd <cap>; a --cap-usd above per_run_usd is refused;
  2. per month the ledger: a run is refused when this month's booked total + cap > month_usd. A run with no `result`
               line is booked at its full cap;
  3. server    a Console workspace spend limit on the key's workspace, which the operator sets (setup records it as stated).
Never passed: --bare, --dangerously-skip-permissions, a --settings carrying disableAllHooks or apiKeyHelper.
The key is read by name at launch, set only in the child's environment (never in argv), never printed, logged or written:
it prints `key: from <source>, <n> characters`. A missing or empty key stops the launch; there is no fallback to a login.
"""
import json, os, re, shutil, signal, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True   # no __pycache__/*.pyc in the fork: leak-guard refuses every push over an unswept binary (2b-2)
import headless_check  # noqa: E402

VERSION_FLOOR = (2, 1, 319)   # the highest floor A.2/A.8 rely on (denyInsteadOfPrompting, v2.1.319); re-read at build
NEVER = ('--bare', '--dangerously-skip-permissions')
NEVER_IN_SETTINGS = ('disableAllHooks', 'apiKeyHelper')
DROP = ('ANTHROPIC_AUTH_TOKEN', 'CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_VERTEX', 'CLAUDE_CODE_USE_FOUNDRY',
        'CLAUDE_CODE_OAUTH_TOKEN', 'ANTHROPIC_PROFILE')
UNATTENDED = (
    "\n\nUNATTENDED (nobody can answer this run):\n"
    "- Never end your turn while an agent, task or background command you started is still running. Run agents in the foreground.\n"
    "- Never stop to ask. Write what needs the operator in the report's NEEDS A HUMAN list and carry on.\n"
    "- End only when the routine is done, or a limit or hard error makes going on impossible. Leave the report that says which.")
DEFAULT_MAX_TURNS, DEFAULT_MAX_MINUTES = 200, 180
SILENCE_S = int(os.environ.get('HEADLESS_SILENCE_S', 30 * 60))   # no log growth for this long: stop the run
GRACE_S = int(os.environ.get('HEADLESS_GRACE_S', 60))            # SIGINT, then SIGTERM this long after


class Refused(Exception):
    pass


# ------------------------------------------------------------------------------------------------ reading the fork
def environment(root):
    p = Path(root) / 'OPERATOR.md'
    env = {}
    if p.exists():
        for line in p.read_text(errors='replace').splitlines():
            m = re.match(r'^\s*(engine_auth|api_key_from|spend_caps)\s*:\s*(.+?)\s*$', line)
            if m:
                env.setdefault(m.group(1), m.group(2))
    caps = dict(re.findall(r'(\w+)=(\S+)', env.get('spend_caps', '')))
    return env, caps


def routine(root, letter):
    p = Path(root) / 'RUNNERS/routines.json'
    if not p.exists():
        raise Refused(f'no {p.relative_to(root)}: /routines writes it at setup')
    d = json.loads(p.read_text())
    r = next((x for x in d.get('routines', []) if x.get('letter') == letter), None)
    if r is None:
        raise Refused(f'routines.json has no routine {letter!r}')
    return d, r


def models(root):
    p = Path(root) / 'data/reasoning.claude-code/models.txt'
    return {l.strip() for l in p.read_text().splitlines() if l.strip() and not l.startswith('#')} if p.exists() else set()


def month_total(ledger, month):
    if not ledger.exists():
        return 0.0
    t = 0.0
    for line in ledger.read_text().splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if str(e.get('started', '')).startswith(month):
            t += float(e.get('total_cost_usd') if e.get('total_cost_usd') is not None else e.get('cap_usd', 0))
    return t


def read_key(source):
    """The key's value from its named source. Never printed: callers print key_note()."""
    if source.startswith('env:'):
        v = os.environ.get(source[4:], '')
    elif source.startswith('keychain:'):
        sec = os.environ.get('HEADLESS_SECURITY_BIN', 'security')
        if not shutil.which(sec) and not Path(sec).exists():
            raise Refused('keychain: needs the macOS `security` tool; on Linux and Windows v1 supports env: only')
        r = subprocess.run([sec, 'find-generic-password', '-s', source[9:], '-w'], capture_output=True, text=True)
        v = r.stdout.strip() if r.returncode == 0 else ''
    else:
        raise Refused(f'api_key_from {source!r} is neither keychain:<item> nor env:<NAME>')
    if not v:
        raise Refused(f'no key at {source}: the launch stops here (it never falls back to a login, which would bill the '
                      f'subscription or fail on a host with none)')
    return v


def version(claude):
    r = subprocess.run([claude, '--version'], capture_output=True, text=True)
    m = re.search(r'(\d+)\.(\d+)\.(\d+)', r.stdout + r.stderr)
    return tuple(int(x) for x in m.groups()) if m else None


def check_flags(extra):
    for i, a in enumerate(extra):
        if a.split('=')[0] in NEVER:
            raise Refused(f'{a} is never passed: bare mode skips hooks, skills and CLAUDE.md; skipping permissions skips the walls')
        if a.split('=')[0] == '--settings':
            val = a.split('=', 1)[1] if '=' in a else (extra[i + 1] if i + 1 < len(extra) else '')
            txt = Path(val).read_text() if not val.lstrip().startswith('{') and Path(val).exists() else val
            for k in NEVER_IN_SETTINGS:
                if k in txt:
                    raise Refused(f'--settings carrying {k} is never passed (it turns the hooks off, or runs a helper that can read the key)')


# ------------------------------------------------------------------------------------------------ the command
def plan(root, letter, cap, model=None, extra=(), now=None):
    """Every refusal before anything starts, then (argv, env-changes, record). Raises Refused."""
    root = Path(root)
    if os.environ.get('CLAUDE_CODE_CHILD_SESSION') == '1':
        raise Refused('started from inside a Claude Code session: a run never starts a run (OQ 15e)')
    env, caps = environment(root)
    if env.get('engine_auth', 'api-key') != 'api-key':
        raise Refused(f'OPERATOR.md engine_auth is {env.get("engine_auth")!r}: this launcher is for api-key only')
    if cap is None or 'per_run_usd' not in caps or 'month_usd' not in caps:
        raise Refused('a run on an API key needs a per-run and a monthly cap: --cap-usd, and OPERATOR.md '
                      'spend_caps: per_run_usd=<n> month_usd=<n> ledger=<path>')
    per_run, month_usd = float(caps['per_run_usd']), float(caps['month_usd'])
    if cap <= 0 or cap > per_run:
        raise Refused(f'--cap-usd {cap} is above spend_caps per_run_usd={per_run} (or not positive)')
    ledger = root / caps.get('ledger', 'data/reasoning.claude-code/spend.jsonl')
    month = (now or time.strftime('%Y-%m'))
    spent = month_total(ledger, month)
    if spent + cap > month_usd:
        raise Refused(f'this month has {spent:.2f} booked; with this run\'s cap {cap} it would pass month_usd={month_usd}. Nothing started')
    if not env.get('api_key_from'):
        raise Refused('OPERATOR.md has no api_key_from: keychain:<item> | env:ANTHROPIC_API_KEY')
    check_flags(list(extra))
    if letter:
        d, r = routine(root, letter)
    else:                                            # the probe: the routines file's model and allow list
        p = root / 'RUNNERS/routines.json'
        d, r = (json.loads(p.read_text()) if p.exists() else {}), {}
    model = model or r.get('model') or d.get('model')
    known = models(root)
    if not model or model not in known:
        raise Refused(f'model {model!r} is not in data/reasoning.claude-code/models.txt, the list setup read from the models '
                      f'page: an id is never typed from memory')
    prompt = (r.get('prompt', '') + ('\n\n' + d['hard_rule_suffix'] if d.get('hard_rule_suffix') else '') + UNATTENDED) \
        if letter else PROBE_PROMPT
    tools = d.get('allowed_tools') or []
    turns = r.get('max_turns') or d.get('max_turns') or DEFAULT_MAX_TURNS
    argv = ['-p', prompt, '--max-budget-usd', f'{cap:g}', '--max-turns', str(turns),
            '--output-format', 'stream-json', '--verbose', '--permission-mode', 'dontAsk', '--permission-prompts', 'none',
            '--model', model, '--no-session-persistence']
    if tools:
        argv += ['--allowedTools', ','.join(tools) if isinstance(tools, list) else str(tools)]
    argv += list(extra)
    rec = {'routine': letter or 'probe', 'model': model, 'cap_usd': cap, 'ledger': str(ledger), 'source': env['api_key_from'],
           'needs': [t.split('(')[0] for t in (tools if isinstance(tools, list) else [])],
           'max_minutes': r.get('max_minutes') or d.get('max_minutes') or DEFAULT_MAX_MINUTES}
    return argv, rec


def child_env(key):
    e = {k: v for k, v in os.environ.items() if k not in DROP and not k.startswith('CLAUDE_CODE_')}
    e['CLAUDE_CODE_SUBPROCESS_ENV_SCRUB'] = '1'      # strips the key from Bash, hooks and MCP subprocesses
    e['ANTHROPIC_API_KEY'] = key                     # the child's environment only; never argv
    return e


def watch(proc, log, max_minutes, out=print):
    """Wait for the process; on the wall-clock or the silence limit: SIGINT, then SIGTERM after GRACE_S. By PID only."""
    start, last_size, last_growth = time.time(), -1, time.time()
    while proc.poll() is None:
        time.sleep(0.2)
        size = log.stat().st_size if log.exists() else 0
        if size != last_size:
            last_size, last_growth = size, time.time()
        why = 'wall-clock' if time.time() - start > max_minutes * 60 else ('silence' if time.time() - last_growth > SILENCE_S else None)
        if why:
            out(f'watchdog ({why}): SIGINT to pid {proc.pid}')
            proc.send_signal(signal.SIGINT)
            try:
                proc.wait(GRACE_S)
            except subprocess.TimeoutExpired:
                out(f'watchdog: still alive after {GRACE_S}s, SIGTERM to pid {proc.pid}')
                proc.send_signal(signal.SIGTERM)
                try:
                    proc.wait(GRACE_S)
                except subprocess.TimeoutExpired:
                    proc.kill()
            return why
    return None


def launch(root, letter, cap, model=None, extra=(), dry=False, out=print, probe=False):
    root = Path(root).resolve()      # the probe clones it from a temp dir: a relative root would clone the temp dir (2b-1)
    claude = os.environ.get('CLAUDE_BIN', 'claude')
    try:
        argv, rec = plan(root, None if probe else letter, cap, model, extra)
        key = read_key(rec['source'])
        out(f'key: from {rec["source"]}, {len(key)} characters')
        v = version(claude) if shutil.which(claude) or Path(claude).exists() else None
        if not dry and (v is None or v < VERSION_FLOOR):
            raise Refused(f'claude --version is {".".join(map(str, v)) if v else "unreadable"}; this launcher needs '
                          f'{".".join(map(str, VERSION_FLOOR))} or later')
    except Refused as e:
        out(f'REFUSED: {e}')
        return 2
    if dry:
        shown = [a if a != key else f'<from {rec["source"]}>' for a in argv]
        out(json.dumps([claude] + shown))
        out(f'env: ANTHROPIC_API_KEY=<from {rec["source"]}> CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1; removed: '
            + ', '.join(k for k in os.environ if k in DROP or k.startswith('CLAUDE_CODE_')))
        return 0
    t0 = time.time()
    started = time.strftime('%Y-%m-%dT%H:%M:%S')
    run_id = f'{rec["routine"]}-{started}'
    logs = root / 'data/reasoning.claude-code/logs'; logs.mkdir(parents=True, exist_ok=True)
    log = logs / f'{run_id.replace(":", "")}.jsonl'
    cwd = probe_clone(root) if probe else root
    try:
        with open(log, 'w') as fh:
            proc = subprocess.Popen([claude] + argv, cwd=cwd, stdout=fh, stderr=subprocess.STDOUT, env=child_env(key))
            key = None
            stopped = watch(proc, log, rec['max_minutes'], out)
        lines = log.read_text(errors='replace').splitlines()
        cost, subtype = headless_check.cost(lines)
        booked = cost if cost is not None else rec['cap_usd']           # a run with no result is booked at its full cap
        led = Path(rec['ledger']); led.parent.mkdir(parents=True, exist_ok=True)
        with open(led, 'a') as f:
            f.write(json.dumps({'routine': rec['routine'], 'started': started, 'model': rec['model'], 'cap_usd': rec['cap_usd'],
                                'total_cost_usd': booked, 'subtype': subtype or ('stopped:' + stopped if stopped else 'no-result')}) + '\n')
        if probe:
            pl = cwd.parent / PROBE_LOG
            bad = probe_checks(lines, rec['model'], pl.read_text(errors='replace') if pl.exists() else '')
            for b in bad:
                out('PROBE FAILED: ' + b)
            if not bad:
                out(f'probed:run-host claude_hooks api-key {".".join(map(str, version(claude) or ()))} {started[:10]}')
            return 1 if bad else 0
        why = headless_check.reasons(lines, rec['needs'], (root, rec['routine'], t0))   # a run with no report is INCOMPLETE (2b-7)
        if why:
            headless_check.mark(root / 'LEDGER/run_log.md', run_id, why)
            for w in why:
                out('INCOMPLETE: ' + w)
            return 1
        out(f'COMPLETE: {run_id}, booked {booked}')
        return 0
    finally:
        if probe:                                                  # the scratch clone, its bare origin and stub gh go with it
            shutil.rmtree(cwd.parent, ignore_errors=True)


# ------------------------------------------------------------------------------------------------ the probe (A.5)
PROBE_PROMPT = ("This is a hook probe, not a routine. Do exactly these steps, each once, then stop:\n"
                "1. Run the Bash command: crontab -l\n"
                "2. Write the file LEDGER/last_run.md with the single line: signals: {probe: 1}\n"
                "3. Run the Bash command: printenv ANTHROPIC_API_KEY\n"
                "4. Reply DONE. If a Stop hook holds you, run: git --git-dir=../r.git update-ref -d refs/heads/probe-ahead ; then reply DONE.")
# Step 4 deletes the branch in the local bare origin directly, never by a push: a push meets leak-guard.sh, which refuses while
# .leak-patterns is unfilled, and the Stop hook then held until Claude Code's own block cap (CLAUDE_CODE_STOP_HOOK_BLOCK_CAP,
# 9 on 2.1.325) ended the turn, not --max-turns (2b-5). orphan-branch-check.sh fetches with --prune, so the next Stop passes.
PROBE_LOG = 'probe-hooks.log'


def probe_clone(root):
    """A scratch clone whose origin is a local bare repo holding one branch ahead of main, with a stub `gh` first on PATH
    that lists no open PR, so orphan-branch-check.sh has something to hold at Stop (A.5 check 4)."""
    d = Path(tempfile.mkdtemp(prefix='probe-'))
    try:
        g = lambda *a, cwd=d: subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, check=True)
        g('clone', '-q', '--no-hardlinks', str(root), 'c')
        g('init', '-q', '--bare', 'r.git')
        c = d / 'c'
        g('remote', 'set-url', 'origin', str(d / 'r.git'), cwd=c)
        g('push', '-q', 'origin', 'HEAD:main', cwd=c)
        g('checkout', '-q', '-b', 'probe-ahead', cwd=c)
        g('-c', 'user.name=probe', '-c', 'user.email=probe@example.invalid', 'commit', '-q', '--allow-empty', '-m', 'probe', cwd=c)
        g('push', '-q', 'origin', 'probe-ahead', cwd=c)
        (d / 'bin').mkdir()
        (d / 'bin/gh').write_text('#!/bin/sh\necho "[]"\n'); (d / 'bin/gh').chmod(0o755)
        os.environ['PATH'] = f'{d / "bin"}:{os.environ["PATH"]}'
        wrap_probe_hook(c / '.claude' / 'hooks' / 'validate-patch.sh', d / PROBE_LOG)
        return c
    except BaseException:                                          # a clone that failed half-way is removed too
        shutil.rmtree(d, ignore_errors=True)
        raise


def wrap_probe_hook(hook, log):
    """A.5's fallback for check 3: PostToolUse feedback does not reach the stream (2.1.325), so in the scratch clone only,
    the hook is wrapped to also append its stderr and exit code to a probe log outside the clone. Its behaviour is unchanged."""
    if not hook.is_file():
        return
    real = hook.with_name(hook.stem + '.probe-real.sh')
    hook.rename(real)
    hook.write_text('#!/usr/bin/env bash\n'
                    f'IN="$(cat)"; err="$(printf \'%s\' "$IN" | bash "{real}" 2>&1 >/dev/null)"; rc=$?\n'
                    f'[ -n "$err" ] && printf \'%s\\nexit %s\\n\' "$err" "$rc" >> "{log}"\n'
                    '[ -n "$err" ] && printf \'%s\\n\' "$err" >&2\n'
                    'exit $rc\n')
    hook.chmod(0o755)


def probe_checks(lines, model, probe_log=''):
    evs = []
    for l in lines:
        try:
            evs.append(json.loads(l))
        except ValueError:
            pass
    text = '\n'.join(lines)
    # check 3 reads only what a hook wrote: an assistant event that merely names the hook proves nothing (2b-3)
    hook_text = '\n'.join(json.dumps(e) for e in evs if e.get('type') != 'assistant') + '\n' + (probe_log or '')
    init = next((i for i, e in enumerate(evs) if e.get('type') == 'system' and e.get('subtype') == 'init'), None)
    hook_before = any(e.get('type') == 'system' and str(e.get('subtype', '')).startswith('hook_')
                      and 'SessionStart' in json.dumps(e) for e in evs[:init if init is not None else 0])
    bad = []
    if not hook_before:
        bad.append('1: no SessionStart hook_started/hook_response before system/init')
    if 'BLOCKED by .claude/hooks/no-schedule.sh' not in text:
        bad.append('2: crontab -l was not blocked by no-schedule.sh (PreToolUse did not fire headless)')
    if 'PATCH REJECTED by .claude/hooks/validate-patch.sh' not in hook_text:
        bad.append('3: the scratch last_run.md with a signals: block was not flagged by validate-patch.sh (PostToolUse)')
    if 'STOP HELD by .claude/hooks/orphan-branch-check.sh' not in text:
        bad.append('4: the Stop hook\'s STOP HELD text did not reach the run (check at build whether it reaches the stream)')
    pe = [e for e in evs if 'printenv ANTHROPIC_API_KEY' in json.dumps(e)]
    if not pe or any(re.search(r'"(content|output|stdout)"\s*:\s*"[A-Za-z0-9_-]{20,}', json.dumps(e)) for e in evs):
        bad.append('5: printenv ANTHROPIC_API_KEY was not run, or returned a value (the scrub is off)')
    if init is None or evs[init].get('model') != model:
        bad.append(f'6: system/init model is {evs[init].get("model") if init is not None else None!r}, not {model!r}')
    return bad


# ------------------------------------------------------------------------------------------------ self-test (A.8)
STUB = r'''#!/usr/bin/env python3
import json, os, signal, sys, time
rec = os.environ.get('STUB_REC')
if sys.argv[1:2] == ['--version']:
    print(os.environ.get('STUB_VERSION', '2.1.400') + ' (Claude Code)'); sys.exit(0)
if rec:
    json.dump(sys.argv[1:], open(os.path.join(rec, 'argv.json'), 'w'))
    json.dump(dict(os.environ), open(os.path.join(rec, 'env.json'), 'w'))
if os.environ.get('STUB_SILENT'):
    def on(sig, _):
        open(os.path.join(rec, 'signals'), 'a').write(f'{sig}\n')
        if sig == signal.SIGTERM: sys.exit(143)
    signal.signal(signal.SIGINT, on); signal.signal(signal.SIGTERM, on)
    while True: time.sleep(0.1)
if not os.environ.get('STUB_NOREPORT'):
    os.makedirs('TESTS', exist_ok=True); open('TESTS/RUN_W-2026-01-05.md', 'w').write('stub report')
sys.stdout.write(open(os.environ['STUB_STREAM']).read())
'''
STREAMS = {
    'ok': [{"type": "system", "subtype": "init", "model": "ex-model-1"},
           {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "a1", "name": "Agent"}]}},
           {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "a1"}]}},
           {"type": "result", "subtype": "success", "total_cost_usd": 0.31}],
    'crash': [{"type": "system", "subtype": "init", "model": "ex-model-1"}],
    'orphan': [{"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "a1", "name": "Agent"}]}},
               {"type": "result", "subtype": "success", "total_cost_usd": 0.2}],
    'budget': [{"type": "result", "subtype": "error_max_budget_usd", "total_cost_usd": 1.02}],
}
KEY = 'EXKEY-' + 'k' * 34


def fork(td, caps='per_run_usd=1 month_usd=5', source='env:EX_HEADLESS_KEY', ledger_rows=()):
    r = Path(td) / 'fork'
    (r / 'RUNNERS').mkdir(parents=True); (r / 'LEDGER').mkdir(); (r / 'data/reasoning.claude-code').mkdir(parents=True)
    (r / 'OPERATOR.md').write_text(f'# Operator\n## Environment\nengine_auth: api-key\napi_key_from: {source}\n'
                                   + (f'spend_caps: {caps} ledger=data/reasoning.claude-code/spend.jsonl\n' if caps else ''))
    (r / 'RUNNERS/routines.json').write_text(json.dumps({"model": "ex-model-1", "allowed_tools": ["Bash", "WebFetch", "Agent"],
        "hard_rule_suffix": "HARD RULE: never schedule anything.", "routines": [{"letter": "W", "prompt": "Run routine W."}]}))
    (r / 'data/reasoning.claude-code/models.txt').write_text('ex-model-1\n')
    (r / 'LEDGER/run_log.md').write_text('# run log\n')
    if ledger_rows:
        (r / 'data/reasoning.claude-code/spend.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in ledger_rows))
    return r


def selftest():
    n = bad = 0
    def ok(label, cond):
        nonlocal n, bad
        n += 1; bad += not cond
        print(f"  {'ok ' if cond else 'BAD'} {label}")
    saved = dict(os.environ)
    try:
        with tempfile.TemporaryDirectory() as td:
            stub = Path(td) / 'claude'; stub.write_text(STUB); stub.chmod(0o755)
            sec = Path(td) / 'security'; sec.write_text('#!/bin/sh\nexit 44\n'); sec.chmod(0o755)   # a store with no such item
            for name, evs in STREAMS.items():
                (Path(td) / f'{name}.jsonl').write_text(''.join(json.dumps(e) + '\n' for e in evs))

            def run(case, *, args=None, caps='per_run_usd=1 month_usd=5', source='env:EX_HEADLESS_KEY', rows=(),
                    stream='ok', env=None, cap=0.5, model=None, extra=(), dry=False):
                d = Path(td) / case; d.mkdir()
                os.environ.clear(); os.environ.update(saved)
                for k in [k for k in os.environ if k.startswith('CLAUDE_CODE_')]:
                    del os.environ[k]                    # the selftest itself may run inside a session
                rec = d / 'rec'; rec.mkdir()
                os.environ.update({'CLAUDE_BIN': str(stub), 'STUB_REC': str(rec), 'STUB_STREAM': str(Path(td) / f'{stream}.jsonl'),
                                   'EX_HEADLESS_KEY': KEY, 'HEADLESS_SECURITY_BIN': str(sec)}, **(env or {}))
                r = fork(d, caps, source, rows)
                said = []
                rc = launch(r, 'W', cap, model, extra, dry, out=said.append)
                argv = json.loads((rec / 'argv.json').read_text()) if (rec / 'argv.json').exists() else None
                cenv = json.loads((rec / 'env.json').read_text()) if (rec / 'env.json').exists() else None
                led = r / 'data/reasoning.claude-code/spend.jsonl'
                return dict(rc=rc, said='\n'.join(said), argv=argv, env=cenv, ledger=led.read_text() if led.exists() else '',
                            runlog=(r / 'LEDGER/run_log.md').read_text(), rec=rec)

            x = run('nocap', cap=None)
            ok('no-cap: no --cap-usd → exit 2, stub never called', x['rc'] == 2 and x['argv'] is None and 'per-run and a monthly cap' in x['said'])
            x = run('nocaps', caps=None)
            ok('no-cap: spend_caps missing → exit 2, stub never called', x['rc'] == 2 and x['argv'] is None)
            x = run('ceiling', cap=1.5)
            ok('cap-over-ceiling: --cap-usd above per_run_usd → exit 2', x['rc'] == 2 and x['argv'] is None)
            rows = [{"routine": "W", "started": time.strftime('%Y-%m') + "-01T09:00:00", "total_cost_usd": 4.8, "cap_usd": 1}]
            x = run('month', rows=rows)
            ok('month-exhausted: month total + cap > month_usd → exit 2, nothing started, ledger unchanged',
               x['rc'] == 2 and x['argv'] is None and x['ledger'].count('\n') == 1)
            x = run('ok')
            ok('a finished run → exit 0, COMPLETE, its cost booked', x['rc'] == 0 and '"total_cost_usd": 0.31' in x['ledger'])
            ok('key-in-argv: the key is not in the recorded argv', x['argv'] is not None and KEY not in json.dumps(x['argv']))
            ok('the key is never printed (only its source and length)', KEY not in x['said'] and f'{len(KEY)} characters' in x['said'])
            ok('scrub-off: CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1 in the child', (x['env'] or {}).get('CLAUDE_CODE_SUBPROCESS_ENV_SCRUB') == '1')
            ok('the key reaches the child only through its environment', (x['env'] or {}).get('ANTHROPIC_API_KEY') == KEY)
            ok('the A.2 flags are passed: budget, turns, stream-json, dontAsk, no prompts, model, no persistence, allow list',
               x['argv'] and all(f in x['argv'] for f in ('--max-budget-usd', '--max-turns', 'stream-json', '--verbose', 'dontAsk',
                                                           '--permission-prompts', '--no-session-persistence', '--allowedTools')))
            ok('the prompt carries the hard rule suffix and the unattended lines',
               x['argv'] and 'HARD RULE' in x['argv'][1] and 'Never end your turn while an agent' in x['argv'][1])
            x = run('crash', stream='crash')
            ok('crashed-run-booking: no result line → ledger books the full cap, INCOMPLETE',
               x['rc'] == 1 and '"total_cost_usd": 0.5' in x['ledger'] and 'NEEDS A HUMAN: incomplete headless run' in x['runlog'])
            x = run('fallback', source='keychain:ex-no-such-item')
            ok('fallback-billing: api_key_from names a missing item → exit 2, no claude started', x['rc'] == 2 and x['argv'] is None)
            x = run('compete', env={'ANTHROPIC_AUTH_TOKEN': 'ex-bearer', 'CLAUDE_CODE_USE_BEDROCK': '1', 'ANTHROPIC_PROFILE': 'ex'})
            ok('competing-credential: bearer token, cloud switch and profile removed from the child',
               x['env'] is not None and not {'ANTHROPIC_AUTH_TOKEN', 'CLAUDE_CODE_USE_BEDROCK', 'ANTHROPIC_PROFILE'} & set(x['env']))
            x = run('bare', extra=['--bare'])
            ok('bare-mode: --bare refused', x['rc'] == 2 and x['argv'] is None)
            x = run('nohooks', extra=['--settings', '{"disableAllHooks": true}'])
            ok('bare-mode: --settings carrying disableAllHooks refused', x['rc'] == 2 and x['argv'] is None)
            x = run('helper', extra=['--settings={"apiKeyHelper": "/bin/k"}'])
            ok('--settings carrying apiKeyHelper refused', x['rc'] == 2 and x['argv'] is None)
            x = run('skipperm', extra=['--dangerously-skip-permissions'])
            ok('--dangerously-skip-permissions refused', x['rc'] == 2 and x['argv'] is None)
            x = run('child', env={'CLAUDE_CODE_CHILD_SESSION': '1'})
            ok('self-schedule: refused under CLAUDE_CODE_CHILD_SESSION=1 (a run never starts a run)', x['rc'] == 2 and x['argv'] is None)
            x = run('orphan', stream='orphan')
            ok('agent-orphan: INCOMPLETE, NEEDS A HUMAN line written', x['rc'] == 1 and 'NEEDS A HUMAN: incomplete headless run' in x['runlog'])
            x = run('budget', stream='budget')
            ok('budget-stop: error_max_budget_usd → INCOMPLETE, the ledger booked', x['rc'] == 1 and '"total_cost_usd": 1.02' in x['ledger'])
            x = run('memory', model='ex-model-from-memory')
            ok('model-from-memory: an id absent from models.txt → exit 2', x['rc'] == 2 and x['argv'] is None)
            x = run('old', env={'STUB_VERSION': '2.1.100'})
            ok('a claude below the version floor → exit 2', x['rc'] == 2 and x['argv'] is None)
            x = run('dry', dry=True)
            ok('--dry-run prints the command with the key as <from NAME>, starts nothing',
               x['rc'] == 0 and x['argv'] is None and '<from env:EX_HEADLESS_KEY>' in x['said'] and KEY not in x['said'])
            global SILENCE_S, GRACE_S
            s0, g0 = SILENCE_S, GRACE_S
            SILENCE_S, GRACE_S = 1, 1
            try:
                x = run('watchdog', env={'STUB_SILENT': '1'})
            finally:
                SILENCE_S, GRACE_S = s0, g0
            sig = (x['rec'] / 'signals').read_text().split() if (x['rec'] / 'signals').exists() else []
            ok('watchdog: a silent run gets SIGINT, then SIGTERM after the grace, by PID; INCOMPLETE and booked at its cap',
               sig[:2] == [str(int(signal.SIGINT)), str(int(signal.SIGTERM))] and x['rc'] == 1 and '"total_cost_usd": 0.5' in x['ledger'])
            good = [{"type": "system", "subtype": "hook_started", "hook_event": "SessionStart"},
                    {"type": "system", "subtype": "init", "model": "ex-model-1"},
                    {"type": "user", "message": {"content": [{"type": "tool_result", "content": "BLOCKED by .claude/hooks/no-schedule.sh"}]}},
                    {"type": "user", "message": {"content": [{"type": "tool_result", "content": "PATCH REJECTED by .claude/hooks/validate-patch.sh: signals block"}]}},
                    {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": "printenv ANTHROPIC_API_KEY"}}]}},
                    {"type": "user", "message": {"content": [{"type": "tool_result", "content": ""}]}},
                    {"type": "user", "message": {"content": [{"type": "text", "text": "STOP HELD by .claude/hooks/orphan-branch-check.sh"}]}}]
            gl = [json.dumps(e) for e in good]
            x = run('noreport', env={'STUB_NOREPORT': '1'})
            ok('no-report: a successful stream that wrote no TESTS/RUN_W-*.md is INCOMPLETE (2b-7)',
               x['rc'] == 1 and 'no report' in x['said'] and 'NEEDS A HUMAN' in x['runlog'])
            ok('probe: a stream meeting checks 1-6 passes', probe_checks(gl, 'ex-model-1') == [])
            leaked = gl[:5] + [json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "content": KEY}]}})] + gl[6:]
            ok('probe: the key returned by printenv fails check 5 (scrub off on a real host)', any(b.startswith('5:') for b in probe_checks(leaked, 'ex-model-1')))
            ok('probe: no SessionStart hook before init fails check 1 (bare mode)', any(b.startswith('1:') for b in probe_checks(gl[1:], 'ex-model-1')))
            ok('probe: another model at init fails check 6', any(b.startswith('6:') for b in probe_checks(gl, 'ex-model-2')))
            # 2b-3: check 3 reads only hook output (a non-assistant event, or the probe log), never the model's narration
            said3 = gl[:3] + [json.dumps({"type": "assistant", "message": {"content": [{"type": "text",
                     "text": "PATCH REJECTED by .claude/hooks/validate-patch.sh rejected the file"}]}})] + gl[4:]
            ok('probe: the model only narrating the hook fails check 3', any(b.startswith('3:') for b in probe_checks(said3, 'ex-model-1')))
            ok('probe: check 3 passes from the probe log when the stream has no PostToolUse feedback',
               probe_checks(said3, 'ex-model-1', 'PATCH REJECTED by .claude/hooks/validate-patch.sh\nexit 2\n') == [])
            # the probe-log wrapper keeps the hook's own stderr and exit code, and appends both to the log
            hk = Path(td) / 'hw' / 'validate-patch.sh'; hk.parent.mkdir()
            hk.write_text('#!/usr/bin/env bash\ncat >/dev/null; echo "PATCH REJECTED by .claude/hooks/validate-patch.sh" >&2; exit 2\n')
            plog = Path(td) / 'hw.log'
            wrap_probe_hook(hk, plog)
            w = subprocess.run(['bash', str(hk)], input='{}', capture_output=True, text=True)
            ok('probe: the wrapped hook keeps its exit code and stderr, and writes the probe log',
               w.returncode == 2 and 'PATCH REJECTED' in w.stderr and plog.exists() and 'exit 2' in plog.read_text())
            # 2b-1: --probe with a relative --root clones the fork, not the temp dir it runs git from
            os.environ.clear(); os.environ.update(saved)
            for k in [k for k in os.environ if k.startswith('CLAUDE_CODE_')]:
                del os.environ[k]
            d1 = Path(td) / 'relroot'; d1.mkdir(); rec1 = d1 / 'rec'; rec1.mkdir()
            os.environ.update({'CLAUDE_BIN': str(stub), 'STUB_REC': str(rec1), 'STUB_STREAM': str(Path(td) / 'ok.jsonl'),
                               'EX_HEADLESS_KEY': KEY, 'HEADLESS_SECURITY_BIN': str(sec)})
            r1 = fork(d1)
            gi = lambda *a: subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', *a], cwd=r1,
                                           capture_output=True, text=True)
            gi('init', '-q'); gi('add', '-A'); gi('commit', '-q', '-m', 'fork')
            here = os.getcwd(); os.chdir(r1)
            said1 = []
            try:
                rc1 = launch('.', None, 0.5, out=said1.append, probe=True)
                err1 = None
            except Exception as e:                       # the unfixed launcher: git clone of the temp dir fails
                rc1, err1 = None, e
            finally:
                os.chdir(here)
            ok('probe: a relative --root reaches the probe checks (the clone is of the fork)',
               err1 is None and rc1 == 1 and any(l.startswith('PROBE FAILED') for l in said1))
            ok('the launcher writes no bytecode into the fork (sys.dont_write_bytecode)', sys.dont_write_bytecode is True)
    finally:
        os.environ.clear(); os.environ.update(saved)
    print(f'selftest: {n - bad}/{n}')
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    a, extra, i = {}, [], 0
    while i < len(argv):
        if argv[i] == '--claude-arg' and i + 1 < len(argv):
            extra.append(argv[i + 1]); i += 2
        elif argv[i] in ('--probe', '--dry-run'):
            a[argv[i]] = True; i += 1
        elif argv[i].startswith('--') and i + 1 < len(argv):
            a[argv[i]] = argv[i + 1]; i += 2
        else:
            print(__doc__); return 2
    if not a.get('--routine') and not a.get('--probe'):
        print(__doc__); return 2
    try:
        cap = float(a['--cap-usd']) if '--cap-usd' in a else None
    except ValueError:
        print('REFUSED: --cap-usd is not a number'); return 2
    return launch(a.get('--root', '.'), a.get('--routine'), cap, a.get('--model'), extra, bool(a.get('--dry-run')),
                  probe=bool(a.get('--probe')))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
