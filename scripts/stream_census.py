#!/usr/bin/env python3
"""stream_census.py -- count the shapes of `claude -p --output-format stream-json` logs. It prints counts and fixed words, never a string from a log.

  stream_census.py <log-or-glob>...      (a glob may use ** and is expanded here)

For each log it records a shape: the order of inits (I), top-level assistant runs (A) and results (R), collapsed; the result_index
sequence (none | 0..N-1 | other); whether the cost never decreases; which record types lack a session_id, and how many distinct ids there
are; whether synthetic model records occur; what follows the last result, by type and top-level|sub; whether text lines occur and
whether any contains "{"; error flags; and unreadable bytes or JSON. A file with no stream record is counted as "not a stream log".
Output: one line per shape with its count, a count of files that are not stream logs, a count of files that could not be read (an open or read
error: unreadable, never "not a stream log"), then the record types seen with the number of logs that carry each. Every word it prints
is one of its own fixed words, a number, or a record type or subtype taken from the allow-list KNOWN_TYPES and KNOWN_SUBTYPES (the
CLI's own record kinds, listed from real logs): any other value, a non-string included, prints as <other>. It never prints a path, a
session id, a cost, a message or a tab or newline from a log. A line that does not parse (too deep included: RecursionError) or whose
record breaks a reader rule is counted in badjson and skipped; the run goes on.
Why: stage_cost.py (LESSONS §68) accepts only shapes a real writer produces; this is how those shapes are found, not assumed.
"""
import builtins, collections, contextlib, glob, io, json, math, os, sys, tempfile

# The CLI's record types and subtypes, listed from the stream logs on the writer's machine (the two error result subtypes and
# stream_event are in the CLI's documented set but not in those logs).
MUTANT = None
KNOWN_TYPES = frozenset(('system', 'assistant', 'user', 'result', 'tool_progress', 'rate_limit_event', 'command_lifecycle', 'stream_event'))
KNOWN_SUBTYPES = frozenset(('init', 'success', 'error_max_turns', 'error_during_execution', 'api_retry', 'background_tasks_changed', 'code_change_published',
                    'commands_changed', 'compact_boundary', 'hook_progress', 'hook_response', 'hook_started', 'informational', 'notification',
                    'permission_check_status', 'permission_denied', 'status', 'task_notification', 'task_progress', 'task_started',
                    'task_summary', 'task_updated', 'thinking_tokens', 'vcs_state_changed'))


def lab(v, known):
    """A type or subtype value as it may be printed: itself when it is a string in the allow-list, '-' when absent, else '<other>'."""
    if MUTANT == 'rawlabel':
        return str(v)
    if v is None:
        return '-'
    if isinstance(v, str) and (v in known or MUTANT == 'noallow' or (MUTANT == 'casefold' and v.lower() in known) or (MUTANT == 'strip' and v.strip() in known)):
        return v
    return '<other>' if MUTANT != 'subraw' or known is KNOWN_TYPES else str(v)



def shape(path):
    try:
        raw = open(path, 'rb').read()
    except OSError:
        return (None if MUTANT == 'unreadasother' else 'UNREADABLE'), set()
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError:
        return 'badutf8', set()
    skel, types, sids, nosid, idx, costs, after, texts, brace = [], set(), set(), set(), [], [], [], 0, False
    synth = bad = iserr = nonbool = term = 0
    for line in text.split('\n'):
        s = line.strip()
        if not s:
            continue
        if not s.startswith('{'):
            texts += 1; brace = brace or '{' in s
            continue
        try:
            j = json.loads(s)
        except ValueError:
            bad += 1; continue
        except Exception:   # RecursionError (a line nested too deep) and anything else the parser raises
            if MUTANT == 'nocatch':
                raise
            bad += 1; continue
        if not isinstance(j, dict):
            bad += 1; continue
        try:
            t = j.get('type'); st = j.get('subtype')
            lt, ls = lab(t, KNOWN_TYPES), lab(st, KNOWN_SUBTYPES)
            sub = bool(j.get('parent_tool_use_id'))
            types.add(f'{lt}:{ls}' if t in ('system', 'result') else lt)
            if 'session_id' in j:
                sids.add(str(j['session_id']))
            else:
                nosid.add(lt)
            tok = None
            if t == 'system' and st == 'init' and not sub:
                tok = 'I'
            elif t == 'assistant' and not sub:
                tok = 'A'
                m = j.get('message')
                if isinstance(m, dict) and m.get('model') == '<synthetic>':
                    synth += 1
            elif t == 'result':
                tok = 'R'
                c = j.get('total_cost_usd')
                if isinstance(c, (int, float)) and not isinstance(c, bool) and MUTANT != 'lateinf':
                    math.isfinite(c)   # a 401-digit int raises OverflowError here: the line counts as bad, the file is still read
                idx.append(j.get('result_index', None)); costs.append(c)
                if j.get('is_error') is True or st != 'success':
                    iserr += 1
                if 'is_error' in j and not isinstance(j['is_error'], bool):
                    nonbool += 1
                term += 'terminal_reason' in j
            if tok and (not skel or skel[-1] != tok):
                skel.append(tok)
            if tok == 'R':
                after = []
            else:
                after.append(f'{lt}:{"sub" if sub else "top"}')
        except Exception:   # RecursionError included: a record that breaks a reader rule is counted and skipped
            if MUTANT == 'nocatch':
                raise
            bad += 1
    if not types & {'system:init', 'assistant', 'result:success'} and not any(x.startswith('result') for x in types):
        return None, types
    ri = 'none' if all(i is None for i in idx) else ('0..N-1' if idx == list(range(len(idx))) else 'other')
    num = [c for c in costs if isinstance(c, (int, float)) and not isinstance(c, bool) and math.isfinite(c)]
    mono = 'na' if not costs else ('mono' if len(num) == len(costs) and all(b >= a for a, b in zip(num, num[1:])) else 'notmono')
    parts = ['seq=' + ''.join(skel), f'results={len(idx)}', f'result_index={ri}', f'cost={mono}',
             f'sessions={len(sids)}', 'nosid=' + (','.join(sorted(nosid)) or '-'), f'synthetic={"yes" if synth else "no"}',
             'after_last_result=' + (','.join(sorted(set(after))) or '-'), f'text={"yes" if texts else "no"}', f'text_brace={"yes" if brace else "no"}',
             f'error_result={"yes" if iserr else "no"}', f'is_error_nonbool={"yes" if nonbool else "no"}',
             f'terminal_reason={"yes" if term else "no"}', f'badjson={"yes" if bad else "no"}']
    return ' '.join(parts), types


def census(paths):
    files, missing = [], 0
    for p in paths:
        got = [f for f in glob.glob(os.path.expanduser(p), recursive=True) if os.path.isfile(f)]
        files += got
        missing += not got and not glob.has_magic(p)        # a named log that is not there is unreadable, never silent
    shapes, tcount, other, unread = collections.Counter(), collections.Counter(), 0, missing
    for f in sorted(set(files)):
        if MUTANT == 'dbgpath':
            print('reading', f, file=sys.stderr)
        try:
            sh, types = shape(f)
        except Exception:
            if MUTANT == 'nocatch':
                raise
            unread += 1; continue
        if sh == 'UNREADABLE':
            unread += 1; continue
        if sh is None:
            other += 1; continue
        shapes[sh] += 1
        for t in types:
            tcount[t] += 1
    out = [f'{n}\t{s}' for s, n in shapes.most_common()]
    out += [f'{other}\tnot a stream log', f'{unread}\tunreadable file'] + [f'types\t{t}\t{n}' for t, n in sorted(tcount.items())]
    return out, sum(shapes.values())


def selftest():
    bad, N = [], [0]
    def chk(name, ok):
        N[0] += 1
        if not ok:
            bad.append(name)
    chk('lab(): a known word with whitespace around it, or a tab or newline inside, is <other>, never printed',
        [lab(v, KNOWN_TYPES) for v in (' system', 'system ', 'system\n', '\tsystem', 'sys tem', 'system\x00')] == ['<other>'] * 6 and lab('system', KNOWN_TYPES) == 'system')
    with tempfile.TemporaryDirectory() as d:
        def w(n, *lines):
            with open(os.path.join(d, n), 'w') as fh:
                fh.write(''.join((x if isinstance(x, str) else json.dumps(x)) + '\n' for x in lines))
        init = {'type': 'system', 'subtype': 'init', 'session_id': 's'}
        a = {'type': 'assistant', 'session_id': 's', 'message': {'id': 'm', 'model': 'x'}}
        r = lambda i, c: {'type': 'result', 'subtype': 'success', 'is_error': False, 'session_id': 's', 'result_index': i, 'total_cost_usd': c}
        w('one', init, a, r(0, 1), 'exit 0')
        w('two', init, a, r(0, 1), init, a, r(1, 2), {'type': 'assistant', 'parent_tool_use_id': 't', 'session_id': 's'})
        w('cut', init, a, 'half {"type"')
        w('plain', 'hello')
        w('dec', init, a, r(0, 2), init, a, r(1, 1))
        try:
            out, n = census([d + '/*'])
        except Exception as e:
            print('selftest FAIL', ['crashed on the plain fixtures: ' + type(e).__name__]); return False
        txt = '\n'.join(out)
        for name, want in (('one-turn', 'seq=IAR results=1 result_index=0..N-1 cost=mono'), ('two-turn', 'seq=IARIAR results=2'),
                           ('after-result sub assistant', 'after_last_result=assistant:sub'), ('cut-off', 'seq=IA results=0'),
                           ('text brace', 'text_brace=yes'), ('not monotonic', 'cost=notmono'), ('non-stream', '1\tnot a stream log'),
                           ('known types print', 'types\tassistant\t'), ('known subtypes print', 'types\tsystem:init\t')):
            chk(name, want in txt)
        chk('count of stream logs', n == 4)
        chk('prints content', 'hello' not in txt and 'half' not in txt)
    # A crafted log: no string from it may reach the output, whatever the field. EVIL marks every planted value.
    with tempfile.TemporaryDirectory() as d:
        deep = '{"type": "assistant", "session_id": "s", "x": ' + '[' * 200000 + ']' * 200000 + '}'
        lines = [{'type': 'system', 'subtype': 'init', 'session_id': 'EVIL_SID'},
                 {'type': {'EVIL_DICT': 1}, 'session_id': 'EVIL_SID'},
                 {'type': ['EVIL_LIST'], 'subtype': {'EVIL_SUBDICT': 1}},
                 {'type': 'EVIL\tTAB\nEVIL_NEWLINE', 'subtype': 'EVIL\tSUBTAB\nEVIL_SUBNL', 'session_id': 'EVIL_SID'},
                 {'type': 'system', 'subtype': 'EVIL_SUBTYPE', 'session_id': 'EVIL_SID'},
                 {'type': 'assistant', 'session_id': 'EVIL_SID', 'message': {'id': 'EVIL_ID', 'model': 'EVIL_MODEL'}},
                 deep,
                 {'type': 'result', 'subtype': 'EVIL_RESULT_SUB', 'is_error': 'EVIL_ERR', 'session_id': 'EVIL_SID', 'total_cost_usd': 'EVIL_COST'},
                 {'type': 'EVIL_AFTER', 'subtype': 'EVIL_AFTER_SUB', 'parent_tool_use_id': 'EVIL_PARENT', 'session_id': 'EVIL_SID'},
                 {'type': {'EVIL_AFTER_DICT': 1}, 'session_id': 'EVIL_SID'},
                 7, 'text EVIL_TEXT {"a": 1}']
        with open(os.path.join(d, 'EVIL_FILENAME'), 'w') as fh:
            fh.write(''.join((x if isinstance(x, str) else json.dumps(x)) + '\n' for x in lines))
        try:
            out, n = census([d + '/*'])
            txt = '\n'.join(out)
        except Exception as e:
            out, n, txt = [], 0, ''
            chk('crafted log: a line nested too deep, or any parse error, must not stop the run (' + type(e).__name__ + ')', False)
        else:
            chk('crafted log: it was read as a stream log', n == 1)
            chk('crafted log: no string from the log reaches the output', 'EVIL' not in txt)
            chk('crafted log: a type that is a dict, a tab, a newline or unknown prints as <other>', '<other>' in txt)
            chk('crafted log: a tab or newline from a log never splits a line', all(len(l.split('\t')) <= 3 or not l.startswith('types') for l in out))
            chk('crafted log: the too-deep line is counted as bad json', 'badjson=yes' in txt)
            chk('crafted log: allow-listed types still print', 'types\tassistant\t' in txt)
    # main() itself: stdout and stderr are both checked. Case variants of known types are not known types.
    with tempfile.TemporaryDirectory() as d:
        big = '1' + '0' * 400
        with open(os.path.join(d, 'EVILPATH_log'), 'w') as fh:
            fh.write('\n'.join([json.dumps({'type': 'system', 'subtype': 'init', 'session_id': 's'}), json.dumps({'type': 'SYSTEM', 'subtype': 'INIT', 'session_id': 's'}),
                                 json.dumps({'type': 'Assistant', 'session_id': 's'}), json.dumps({'type': 'assistant', 'session_id': 's'}),
                                 '{"type": "result", "subtype": "success", "is_error": false, "session_id": "s", "total_cost_usd": ' + big + '}',
                                 json.dumps({'type': 'result', 'subtype': 'success', 'is_error': False, 'session_id': 's', 'total_cost_usd': 1})]) + '\n')
        so, se = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
                main([d + '/*'])
            o, e = so.getvalue(), se.getvalue()
        except BaseException as ex:
            o, e = '', 'crashed ' + type(ex).__name__
            chk('main: it must not crash on the crafted log (' + type(ex).__name__ + ')', False)
        chk('main: stderr is empty (no path or debug print)', e == '')
        chk('main: no path and no case variant of a type is printed', 'EVILPATH' not in o and 'SYSTEM' not in o and 'Assistant' not in o and 'INIT' not in o)
        chk('main: case variants print as <other>', 'system:<other>' not in o and '<other>' in o and 'types\tassistant\t' in o)
        chk('main: a 401-digit cost is a bad line, and the file is still a stream log', 'badjson=yes' in o and '0\tnot a stream log' in o)
    # a file whose read raises is unreadable, not "not a stream log"
    with tempfile.TemporaryDirectory() as d:
        ok_line = json.dumps({'type': 'system', 'subtype': 'init', 'session_id': 's'}) + '\n' + json.dumps({'type': 'result', 'subtype': 'success', 'session_id': 's'}) + '\n'
        for nm in ('a_good', 'b_locked'):
            with open(os.path.join(d, nm), 'w') as fh:
                fh.write(ok_line)
        # the read is made to fail here, not by the file's mode: root reads a mode-000 file, and a cloud machine runs as root
        def locked(path, *a, **k):
            if os.path.basename(str(path)) == 'b_locked':
                raise PermissionError(13, 'Permission denied', str(path))
            return builtins.open(path, *a, **k)
        globals()['open'] = locked
        try:
            out, n = census([d + '/*'])
        finally:
            del globals()['open']
        chk('an unreadable file counts as unreadable, not as not a stream log', '1\tunreadable file' in out and '0\tnot a stream log' in out and n == 1)
    print('selftest', f'PASS ({N[0]} cases)' if not bad else f'FAIL {bad}')
    return not bad


def main(argv):
    if not argv:
        sys.exit('usage: stream_census.py <log-or-glob>... | --selftest')
    print('\n'.join(census(argv)[0]))


if __name__ == '__main__':
    if sys.argv[1:2] == ['--selftest']:
        if sys.argv[2:] not in ([], *(['--mutant', m] for m in ('rawlabel', 'subraw', 'nocatch', 'noallow', 'casefold', 'dbgpath', 'lateinf', 'unreadasother', 'strip'))):
            sys.exit('usage: stream_census.py --selftest [--mutant rawlabel|subraw|nocatch|noallow|casefold|dbgpath|lateinf|unreadasother|strip]')
        MUTANT = sys.argv[3] if sys.argv[2:] else None
        sys.exit(0 if selftest() else 1)
    main(sys.argv[1:])
