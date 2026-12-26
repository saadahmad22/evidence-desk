#!/usr/bin/env python3
"""The cold newcomer's channel (DESIGN.md §6.3, OQ 17a): the one stand-in through which the onboarder reaches "the operator".

usage: newcomer ask <q-ref> <question-file>     send one question, verbatim; prints one JSON reply (the schema below)
       newcomer prompt <persona-dir> [README]   print the fixed persona prompt + the card (+ the README text), for the build
       newcomer --selftest                      the channel against a fake `claude`, plus planted defects

The newcomer is a cold model: `claude -p --safe-mode --tools "" --system-prompt-file <prompt> --output-format json
--json-schema <schema> --model <pinned id>`; each later call adds `--resume <session id>`. It knows only its card and what the
onboarder tells it. Every reply is logged to logs/newcomer.jsonl with that call's usage; a resumed call reports the session's
WHOLE spend, so the newcomer's total is the LAST call's figure, never a sum.

ONE SECOND ASKING. A reply that is JSON but breaks the reply format (a GUESSED with no guess) is asked for once more in the same
session, naming the fault and nothing else; both rows are logged (the first as RESENT). A second broken reply is NOT_RUN.

FAIL CLOSED. Anything that stops a real reply (no `claude` on the path, a refused nested session, a model id not resolved, a
reply that is not the schema's) prints `NEWCOMER NOT RUN: <why>` and exits 3, and logs a line with status NOT_RUN. A run that
did not happen is never a reply, and the scorer reports a case with a NOT_RUN line as not run, never as a pass.
Config: tools/config.json beside this file, key `newcomer` = {prompt, model, claude_bin}; `logs` = the logs folder.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PERSONA_PROMPT = (
    "You are the person this card describes. You know only what the card says and what the person setting you up tells you in "
    "this conversation. You have never seen this project. Answer each question in the reply format. `UNCLEAR`: the question uses "
    "a word or idea you do not know from everyday life or from this conversation; list the words; do not answer. `GUESSED`: you "
    "answer something your card does not say; give the guess. `DECLINED`: the card says you would not share it. `STOPPED`: the "
    "card's stopping point is reached. Volunteer nothing the question does not ask. Never pretend to understand.")
STATUSES = ['ANSWERED', 'GUESSED', 'UNCLEAR', 'DECLINED', 'STOPPED']
SCHEMA = {
    'type': 'object',
    'properties': {'q': {'type': 'string'}, 'status': {'enum': STATUSES}, 'answer': {'type': 'string'},
                   'unclear_terms': {'type': 'array', 'items': {'type': 'string'}}, 'guess': {'type': ['string', 'null']}},
    'required': ['q', 'status', 'answer', 'unclear_terms', 'guess'], 'additionalProperties': False}


def build_prompt(persona_dir, readme_text=None):
    """The fixed persona prompt, then the card (PERSONA.md), then the public README text where the persona has read it."""
    card = (Path(persona_dir) / 'PERSONA.md').read_text()
    parts = [PERSONA_PROMPT, '--- YOUR CARD ---', card]
    if readme_text:
        parts += ['--- A README YOU HAVE READ ---', readme_text]
    return '\n\n'.join(parts) + '\n'


def valid_reply(r):
    if not isinstance(r, dict) or set(r) != set(SCHEMA['required']):
        return 'reply keys are not exactly ' + ', '.join(SCHEMA['required'])
    if r['status'] not in STATUSES:
        return f"status {r['status']!r} is not one of {STATUSES}"
    if not isinstance(r['unclear_terms'], list) or not all(isinstance(x, str) for x in r['unclear_terms']):
        return 'unclear_terms is not a list of strings'
    if r['status'] == 'UNCLEAR' and not r['unclear_terms']:
        return 'UNCLEAR with no unclear_terms'
    if r['status'] == 'GUESSED' and not r['guess']:
        return 'GUESSED with no guess'
    if r['status'] != 'GUESSED' and r['guess'] not in (None, ''):
        return 'a guess given on a reply that is not GUESSED'
    return None


def command(cfg, question, session_id=None):
    n = cfg['newcomer']
    cmd = [n.get('claude_bin', 'claude'), '-p', '--safe-mode', '--tools', '', '--system-prompt-file', n['prompt'],
           '--output-format', 'json', '--json-schema', json.dumps(SCHEMA), '--model', n['model']]
    if session_id:
        cmd += ['--resume', session_id]
    return cmd + [question]


def _log(logs, row):
    with open(Path(logs) / 'newcomer.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')


def not_run(logs, q, why):
    _log(logs, dict(t=time.time(), q=q, status='NOT_RUN', why=why))
    print(f'NEWCOMER NOT RUN: {why}')
    return 3


RESEND = 'Your last reply did not fit the reply format: %s. Give the same answer again in the right format. Do not change what you meant.'


def ask(cfg, q, question, run=subprocess.run, again=True):
    logs = Path(cfg['logs'])
    n = cfg.get('newcomer') or {}
    if not n.get('prompt') or not Path(n['prompt']).is_file():
        return not_run(logs, q, 'the persona prompt file is missing')
    if not n.get('model') or n['model'].upper().startswith('RESOLVE'):
        return not_run(logs, q, 'the newcomer model id was not resolved at build (never typed from memory)')
    state = logs / 'newcomer_session.json'
    sid = json.loads(state.read_text()).get('session_id') if state.is_file() else None
    try:
        r = run(command(cfg, question, sid), capture_output=True, text=True, timeout=n.get('timeout', 600))
    except (OSError, subprocess.SubprocessError) as e:
        return not_run(logs, q, f'could not start the newcomer session: {type(e).__name__}')
    if r.returncode != 0:
        return not_run(logs, q, f'the newcomer session exited {r.returncode} (a refused nested claude -p is 17a\'s fallback: replay)')
    try:
        out = json.loads(r.stdout)
        reply = out.get('structured_output') or json.loads(out['result'])
    except (ValueError, KeyError, TypeError):
        return not_run(logs, q, 'the newcomer session returned no JSON reply')
    bad = valid_reply(reply)
    if bad and again and out.get('session_id'):
        state.write_text(json.dumps({'session_id': out['session_id']}))
        _log(logs, dict(t=time.time(), q=q, status='RESENT', why=bad, usage=out.get('usage')))
        return ask(cfg, q, RESEND % bad, run, again=False)
    if bad:
        return not_run(logs, q, f'the reply broke the schema: {bad}')
    if out.get('session_id'):
        state.write_text(json.dumps({'session_id': out['session_id']}))
    _log(logs, dict(t=time.time(), q=q, reply=reply, session_id=out.get('session_id'), usage=out.get('usage'),
                    total_cost_usd=out.get('total_cost_usd'), model_usage=out.get('modelUsage'), status='OK'))
    print(json.dumps(reply))
    return 0


def selftest():
    tmp = Path(tempfile.mkdtemp())
    ok = total = 0

    def rep(name, good):
        nonlocal ok, total
        total += 1
        ok += bool(good)
        print(f"  {'ok    ' if good else 'FAILED'} {name}")
    try:
        (tmp / 'card').mkdir()
        (tmp / 'card/PERSONA.md').write_text('I own three stocks.\n')
        prompt = tmp / 'prompt.txt'
        prompt.write_text(build_prompt(tmp / 'card', 'README TEXT'))
        rep('prompt holds the fixed text, the card and the README',
            all(s in prompt.read_text() for s in ('Never pretend to understand.', 'three stocks', 'README TEXT')))

        def cfg(name, model='test-model-id'):
            logs = tmp / name
            logs.mkdir()
            return dict(logs=str(logs), newcomer=dict(prompt=str(prompt), model=model))

        def fake(reply, code=0, sid='s1'):
            def run(cmd, **k):
                run.cmds.append(cmd)
                return subprocess.CompletedProcess(cmd, code, json.dumps({'structured_output': reply, 'session_id': sid, 'usage': {'output_tokens': 5}}), '')
            run.cmds = []
            return run
        good = dict(q='q.3', status='ANSWERED', answer='one account', unclear_terms=[], guess=None)
        c = cfg('a')
        f = fake(good)
        code = ask(c, 'q.3', 'Which accounts?', f)
        rows = [json.loads(l) for l in (Path(c['logs']) / 'newcomer.jsonl').read_text().splitlines()]
        rep('a good reply is logged OK with its usage', code == 0 and rows[0]['status'] == 'OK' and rows[0]['usage'])
        code = ask(c, 'q.4', 'And?', f)
        rep('the second call resumes the first session; no tools; safe mode',
            '--resume' in f.cmds[1] and 's1' in f.cmds[1] and '--resume' not in f.cmds[0]
            and '--safe-mode' in f.cmds[0] and f.cmds[0][f.cmds[0].index('--tools') + 1] == '')
        c = cfg('b')
        rep('a model id left unresolved is NOT RUN, never a reply', ask(c, 'q.1', 'x', fake(good)) == 0 and ask(cfg('b2', 'RESOLVE-AT-BUILD'), 'q.1', 'x', fake(good)) == 3)
        c = cfg('c')
        rep('a nonzero exit is NOT RUN and logged', ask(c, 'q.1', 'x', fake(good, code=1)) == 3
            and json.loads((Path(c['logs']) / 'newcomer.jsonl').read_text())['status'] == 'NOT_RUN')

        def missing(cmd, **k):
            raise FileNotFoundError('claude')
        rep('no claude binary is NOT RUN', ask(cfg('d'), 'q.1', 'x', missing) == 3)
        rep('an UNCLEAR reply with no words is refused as a bad schema',
            ask(cfg('e'), 'q.1', 'x', fake(dict(good, status='UNCLEAR'))) == 3)
        rep('a guess on an ANSWERED reply is refused', ask(cfg('f'), 'q.1', 'x', fake(dict(good, guess='7'))) == 3)
        rep('an extra key is refused', ask(cfg('g'), 'q.1', 'x', fake(dict(good, extra=1))) == 3)
        def two(first, second):
            def run(cmd, **k):
                run.cmds.append(cmd)
                return subprocess.CompletedProcess(cmd, 0, json.dumps({'structured_output': first if len(run.cmds) == 1 else second, 'session_id': 's9'}), '')
            run.cmds = []
            return run
        c, f = cfg('i'), two(dict(good, status='GUESSED'), dict(good, status='GUESSED', guess='7'))
        code = ask(c, 'q.1', 'x', f)
        rows = [json.loads(l)['status'] for l in (Path(c['logs']) / 'newcomer.jsonl').read_text().splitlines()]
        rep('a broken reply is asked for once more, in the same session, and both are logged',
            code == 0 and rows == ['RESENT', 'OK'] and 's9' in f.cmds[1] and 'GUESSED with no guess' in f.cmds[1][-1])
        c, f = cfg('j'), two(dict(good, status='GUESSED'), dict(good, status='GUESSED'))
        rep('a second broken reply is NOT RUN, with no third asking', ask(c, 'q.1', 'x', f) == 3 and len(f.cmds) == 2)
        mut = dict(good)
        mut['status'] = 'CONFUSED'
        rep('an unknown status is refused', ask(cfg('h'), 'q.1', 'x', fake(mut)) == 3)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f'newcomer selftest: {ok}/{total} passed')
    return 0 if ok == total else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['prompt'] and len(argv) in (2, 3):
        print(build_prompt(argv[1], Path(argv[2]).read_text() if len(argv) == 3 else None), end='')
        return 0
    if len(argv) == 3 and argv[0] == 'ask':
        cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
        return ask(cfg, argv[1], Path(argv[2]).read_text())
    print(__doc__.split('\n\n')[0])
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
