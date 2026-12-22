#!/usr/bin/env python3
"""stage_cost.py -- stop a drive when a model session starts too heavy, makes too many calls or costs too much.

Why (LESSONS §68): cost rules that live only as text in briefs do not stop a run that ignores them. This reads each model
session's stream-json log, once its process has exited, and fails closed.

  stage_cost.py <log.stream.jsonl>... --exit-code N [--max-first 50000] [--max-calls 30] [--max-usd 3] [--max-total-usd N]

Prints one line per log: GO|STOP <name>: first <tokens>, calls <n>, $<usd>. Exit 0 GO; 1 STOP (a limit passed, the session ended in
error, or the process exited nonzero); 2 STOP unreadable. first = input + cache read + cache write of the session's first model call.
usd = the last result's total_cost_usd (list prices; it is cumulative). The limits must each be finite and >= 0, else exit 2.
Every path taken from argv prints with the same ASCII-only rule as a reason (no length cut), so a file name with a newline cannot split a line.
first is the first real top-level call (not synthetic, not a subagent's) before the first result. When turn 0 has no real call, first is
the first real call of a later turn, in file order; when the session has none at all (it ended in error) first is 0.

  --exit-code N is required, one per log or one for all: the process's exit status. A log read before its process ends can be byte-for-byte
  the same as a finished one, so the stream alone cannot prove the session ended; the launcher that waited for the process passes the
  status. Without it: STOP unreadable ("read only after the process exits; pass its exit code"). A nonzero status is STOP, exit 1.
  The status must be the model process's own: with `claude ... | tee log` the pipeline's status is tee's. In bash use `set -o pipefail` or
  `${PIPESTATUS[0]}` (bash only); in sh use `set -o pipefail` where supported, or write the status to a file.

  stage_cost.py --shared <call1.log> <call2.log>... --exit-code N   separate calls meant to share one cached prefix, in the order they
  ran: STOP when a later call reads under half of the first call's context from cache (a call that puts shared evidence in its user
  message pays to write it again; a shared system-prompt file lets the next call read it instead). Every log is judged; the exit is the worst.
  --shared takes no --max-first, --max-calls, --max-usd or --max-total-usd: given with it, exit 2 (usage), never ignored.

The log is readable only as ONE FINISHED SESSION. The shapes were counted, not assumed: scripts/stream_census.py, over every stream log on
the writer's machine. A result ends a turn, not the session, so a session is one or more turns. Anything outside the grammar is unreadable
(exit 2); it is never skipped and never guessed at.
  Lines. The file is strict UTF-8 (a leading BOM is allowed). A line whose stripped text starts with "{" is a record and must parse as a
    JSON object. Any other line is plain text and ignored, unless it contains "{" (a record with junk in front, or a second writer).
  Session. Every record carries one non-empty string session_id, the same on all of them. Top-level means parent_tool_use_id absent or
    null; a subagent record has a non-empty string there (anything else is unreadable) and is not this session's call.
  Turns. N >= 1 system init records and N result records; the k-th result comes after the k-th init, and no top-level assistant record
    comes before the first init. result_index is contiguous from 0 (absent is allowed only when there is one result), so an index that
    goes back to 0 is two runs in one file. total_cost_usd is a finite number >= 0 (not a bool) on every result and never decreases.
    Results are top-level. After the last result only these records are allowed, each rule saying which records it covers:
      top-level records only: a system record whose subtype is one of background_tasks_changed, session_writes_lost, task_notification,
        task_started, task_summary, task_updated (the subtypes finished real logs carry there; any other subtype, api_retry included,
        is unreadable); a command_lifecycle record whose state is completed (any other state is unreadable).
      subagent records only (a non-empty parent_tool_use_id): a record of type user.
      both: nothing else. An assistant record, a user, stream_event or rate_limit_event record at top level, a subagent system, init,
        stream_event or rate_limit_event record, a subagent record with no type or a non-string type, and a type spelled "Assistant" are
        unreadable.
  Result. is_error must be a bool. If any result has is_error true or subtype not success, the verdict is STOP (exit 1): "session ended in
    error (<reason>)" when the last result erred, "a turn ended in error (<reason>)" when only an earlier turn did. With several errored
    turns the last one is named. The reason, printed as ASCII only (anything outside 0x20-0x7e, controls
    and non-ASCII alike, replaced by "?") and cut at 80 characters, so a log cannot forge a line of output, is
    terminal_reason when present, else "is_error" when is_error is true, else the subtype. A clean result (is_error false, subtype success)
    has a terminal_reason that is absent, null or "completed"; any other value is unreadable.
  Calls. A top-level assistant record is a call unless its model is <synthetic>. It has a message object with a non-empty string id and a
    usage object whose input_tokens is an int from 0 to 10**15 (not a bool) and whose cache_read_input_tokens and
    cache_creation_input_tokens are absent, null or such an int (a larger count is unreadable, never a crash). At least one call, unless the session ended in error.
calls = distinct call ids across all turns. first = the context of the first call before the first result.
"""
import argparse, contextlib, io, json, math, os, sys, tempfile

MUTANT = None


MAX_TOKENS = 10 ** 15   # far above any real context; a count past it is a corrupt log, and a bigger one cannot be printed or halved


class Unreadable(Exception):
    pass


def tokens(u):
    """Context tokens of one usage object. input_tokens must be present; the cache fields may be absent or null. All non-negative ints."""
    if not isinstance(u, dict):
        raise Unreadable('usage is not an object')
    t = 0
    for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'):
        v = u.get(k)
        if v is None and (k != 'input_tokens' or MUTANT == 'g2_noinput'):
            continue
        if MUTANT == 'r3_tokens':
            t += v if isinstance(v, int) and not isinstance(v, bool) else 0
            continue
        if isinstance(v, bool) or not isinstance(v, int) or v < 0 or (v > MAX_TOKENS and MUTANT != 'z9_nobound'):
            raise Unreadable(f'{k} is not a non-negative int of at most {MAX_TOKENS}')
        t += v
    return t


def cread(u):
    v = u.get('cache_read_input_tokens')
    return v if isinstance(v, int) and not isinstance(v, bool) else 0   # only after tokens() has accepted u


TAIL_SYSTEM = ('background_tasks_changed', 'session_writes_lost', 'task_notification', 'task_started', 'task_summary', 'task_updated')


def safe(r, n=80):
    """A reason taken from a log, fit to print: only printable ASCII (0x20-0x7e) is kept; every other code point (C0 and C1 controls,
    0x7f, U+2028 and U+2029, lone surrogates, any other non-ASCII) becomes ?, at most 80 characters. So no splitlines()-style reader
    sees a second line, and printing never raises or writes a raw byte, in any locale."""
    if MUTANT == 'z8_rawreason':
        return r
    def bad(c):
        o = ord(c)
        if o == 13 and MUTANT == 'z8_keepcr':
            return False
        if o == 127 and MUTANT == 'z8_keep7f':
            return False
        if (0x80 <= o <= 0x9f or o in (0x2028, 0x2029)) and MUTANT == 'z8_noc1':
            return False
        if MUTANT == 'z8_nonascii':
            return o < 32 or o == 127 or 0x80 <= o <= 0x9f or o in (0x2028, 0x2029)
        return not 32 <= o <= 126
    return ''.join('?' if bad(c) else c for c in r)[:(130 if MUTANT == 'z8_cut130' else n)]


def pp(p):
    """A path from argv as it may be printed: the same ASCII-only rule as a reason, no length cut, so a name with a newline cannot split a line."""
    return p if MUTANT == 'z9_rawpath' else safe(p, None)


def nm(p):
    return pp(os.path.basename(p))


def read_log(path):
    """-> (first context tokens, first call's cache-read tokens, calls, usd, first-any-line row, error reason or None)."""
    with open(path, 'rb') as fh:
        raw = fh.read()
    try:
        text = raw.decode('utf-8-sig', errors='ignore' if MUTANT == 'g7_utf8' else 'strict')
    except UnicodeDecodeError:
        raise Unreadable('not UTF-8')
    ids, first, anyfirst = {}, None, None
    errs = []   # one reason per result that ended in error, in order; None for a clean result
    inits = results = 0
    sid = None
    usd, idx_want, tail = None, 0, []
    for line in text.split('\n'):
        s = line.strip()
        if not s:
            continue
        if not s.startswith('{'):
            if '{' in s and MUTANT != 'y2_brace':
                raise Unreadable('a text line that contains {')
            continue
        try:
            j = json.loads(s)
        except ValueError:
            if MUTANT == 'r5_half':
                continue
            raise Unreadable('a line that starts with { does not parse')
        if not isinstance(j, dict):
            raise Unreadable('a record that is not an object')
        t = j.get('type')
        p = j.get('parent_tool_use_id')
        if MUTANT == 'sub_inkey':
            sub = 'parent_tool_use_id' in j
        else:
            if p is not None and (not isinstance(p, str) or not p) and MUTANT != 'g8_parent':
                raise Unreadable('parent_tool_use_id is neither null nor a non-empty string')
            sub = bool(p)
        v = j.get('session_id')
        if 'session_id' not in j or not isinstance(v, str) or (not v and MUTANT != 'g3_sidempty'):
            if MUTANT != 'x3_sidall':
                raise Unreadable('a record without a non-empty string session_id')
        elif sid is None:
            sid = v
        elif v != sid and MUTANT != 'g3_sid':
            raise Unreadable('a record from another session')
        if t == 'system' and j.get('subtype') == 'init' and (not sub or MUTANT == 'z5_subinit'):
            inits += 1
        if t == 'result':
            if sub and MUTANT != 'g5_resparent':
                raise Unreadable('a result line that is a subagent record')
            if inits <= results and MUTANT not in ('y5_orderresult', 'g3_noinit'):
                raise Unreadable('a result with no init before it')
            c = j.get('total_cost_usd')
            if MUTANT != 'r1_cost' and (isinstance(c, bool) or not isinstance(c, (int, float)) or not math.isfinite(c) or c < 0):
                raise Unreadable('total_cost_usd is not a finite number >= 0')
            if MUTANT == 'r1_cost' and (isinstance(c, bool) or not isinstance(c, (int, float))):
                c = 0.0
            if usd is not None and c < usd and MUTANT != 'x5_costdec':
                raise Unreadable('cost goes down between results')
            ri = j.get('result_index')
            if ri is None and results == 0:
                idx_want = None
            elif MUTANT != 'x4_index' and (idx_want is None or isinstance(ri, bool) or ri != results):
                raise Unreadable('result_index is not contiguous from 0')
            if MUTANT != 'x6_lastusd' or usd is None:
                usd = c
            ie = j.get('is_error')
            if not isinstance(ie, bool) and MUTANT != 'x9_boolerr':
                raise Unreadable('is_error is not a bool')
            tr = j.get('terminal_reason')
            bad_res = (ie is True or j.get('subtype') != 'success') and MUTANT != 'g6_iserror'
            if not bad_res and (isinstance(tr, str) and tr != 'completed' if MUTANT == 'z4_nonstr' else tr not in (None, 'completed', *(('',) if MUTANT == 'z9_emptyreason' else ()))) and MUTANT != 'z4_termreason':
                raise Unreadable('a clean result whose terminal_reason is not completed')
            if not bad_res:
                errs.append(None)
            else:
                sub_t = str(j.get('subtype'))
                errs.append(safe(sub_t if MUTANT == 'y1_reason' else str(tr) if tr is not None else sub_t if MUTANT == 'z2_isreason' or ie is not True else 'is_error'))
            results += 1
            tail = []
            continue
        tail.append((t, sub, j.get('subtype'), j.get('state')))
        if t != 'assistant':
            continue
        m = j.get('message')
        if sub and MUTANT != 'subagents':
            u = m.get('usage') if isinstance(m, dict) else None
            if anyfirst is None and isinstance(u, dict):
                try:
                    anyfirst = (tokens(u), cread(u))
                except Unreadable:
                    pass
            if MUTANT == 'z5_firstsub' and results == 0 and first is None and isinstance(u, dict):
                first = (tokens(u), cread(u))
            continue
        if results and MUTANT != 'r2_after':
            pass   # a later turn's call: legal; only a call after the LAST result is refused (checked at the end)
        if not inits and MUTANT not in ('g3_initorder', 'g3_noinit'):
            raise Unreadable('an assistant line before the session init')
        if isinstance(m, dict) and m.get('model') == '<synthetic>' and MUTANT != 'x7_synth':
            continue
        try:
            if not isinstance(m, dict) or not isinstance(m.get('usage'), dict) or (MUTANT != 'r3_id' and not isinstance(m.get('id'), str)) \
                    or (not m.get('id') and MUTANT not in ('r3_id', 'g4_emptyid')):
                raise Unreadable('an assistant line without a message object, usage object or non-empty string id')
            row = (tokens(m['usage']), cread(m['usage']))
        except Unreadable:
            if MUTANT == 'r3_skip':
                continue
            raise
        if anyfirst is None:
            anyfirst = row
        if results == 0 and first is None:
            first = row
        ids.setdefault(m.get('id'), row)
    if not inits and MUTANT != 'g3_noinit':
        raise Unreadable('no session init')
    if not results:
        raise Unreadable('no result line')
    if inits != results and MUTANT not in ('y4_initcount', 'g3_noinit'):
        raise Unreadable('inits and results differ in number')
    if MUTANT not in ('r2_after', 'z3_tailany'):
        for t, sub, st, state in tail:
            if not sub and t == 'system' and (st in TAIL_SYSTEM or MUTANT == 'z3_anysys'):
                continue
            if not sub and t == 'command_lifecycle' and MUTANT != 'z3_nolife' and (state == 'completed' or MUTANT == 'z3_anystate'):
                continue
            if sub and (t == 'user' or (MUTANT == 'z3_subany' and str(t).lower() != 'assistant')):
                continue
            if sub and str(t).lower() == 'assistant' and MUTANT == 'x8_aftersub':
                continue
            raise Unreadable('a record after the last result that a finished session does not write')
    bad = [e for e in errs if e is not None]
    err = None
    if bad:
        last = errs[-1] is not None or MUTANT == 'z2_phrase'
        err = ('session ended in error (' if last else 'a turn ended in error (') + (bad[0] if MUTANT == 'z7_firstreason' else errs[-1] if errs[-1] is not None else bad[0]) + ')'
    if not ids and err is None and MUTANT != 'r4_none':
        raise Unreadable('no model call')
    if first is None:
        first = next(iter(ids.values())) if ids else (0, 0)
    return first[0], first[1], len(ids), usd, anyfirst or first, err


def read(path):
    try:
        return read_log(path)
    except Exception:
        return None


def exit_status(codes, i):
    """The process's exit status for log i; None when the launcher passed none."""
    if not codes or MUTANT == 'x1_noexit':
        return 0 if MUTANT == 'x1_noexit' else None
    return codes[i] if len(codes) > 1 else codes[0]


def shared(logs, codes):
    rows, out, code = [], [], 0
    for i, p in enumerate(logs):
        n, ec = nm(p), exit_status(codes, i)
        if ec is None:
            out.append(f'STOP unreadable {pp(p)}: read only after the process exits; pass its exit code'); code = 2; rows.append(None); continue
        if ec != 0 and MUTANT != 'x2_exitzero':
            out.append(f'STOP {n}: process exited with code {ec}'); code = max(code, 1); rows.append(None); continue
        r = read(p)
        if r is None:
            out.append(f'STOP unreadable {pp(p)}'); code = 2; rows.append(None); continue
        if r[5] is not None:
            out.append(f'STOP {n}: {r[5]}'); code = max(code, 1); rows.append(None); continue
        rows.append((r[4][1], r[4][0]) if MUTANT == 'shared_sub' else (r[1], r[0]))
        out.append(None)
    if len(logs) < 2:
        return 2, ['STOP unreadable (--shared needs two calls or more)']
    ref = rows[0]
    for i, p in enumerate(logs):
        if out[i] is not None:
            continue
        r, t = rows[i]
        if ref is None:
            out[i] = f'STOP {nm(p)}: no reference (the first call is not usable)'; code = max(code, 1); continue
        ok = i == 0 or (r > ref[1] / 2 if MUTANT == 'z5_half' else r >= ref[1] / 2) or MUTANT == 'blind'
        out[i] = f"{'GO' if ok else 'STOP'} {nm(p)}: read {r} of {t} from cache" + ('' if i else ' (first call)')
        code = max(code, 0 if ok else 1)
    if MUTANT == 'y3_worst':   # first failing log decides, the rest are not judged
        code = next((c for c, o in ((2 if 'unreadable' in o else 1, o) for o in out) if o.startswith('STOP')), 0)
    return code, out


def judge(logs, codes, first, calls, usd, total):
    code, out, spent, unread = 0, [], 0.0, 0
    for i, p in enumerate(logs):
        ec = exit_status(codes, i)
        if ec is None:
            out.append(f'STOP unreadable {pp(p)}: read only after the process exits; pass its exit code'); unread += 1
            code = 2 if MUTANT != 'open' else code; continue
        if ec != 0 and MUTANT != 'x2_exitzero':
            out.append(f'STOP {nm(p)}: process exited with code {ec}'); unread += 1; code = max(code, 1); continue
        r = read(p)
        if r is None:
            out.append(f'STOP unreadable {pp(p)}'); unread += 1; code = 2 if MUTANT != 'open' else code; continue
        why = [w for w, bad in ((f'first context {r[0]} > {first}', r[0] > first), (f'{r[2]} calls > {calls}', r[2] > calls),
                                (f'${r[3]:.2f} > ${usd}', r[3] > usd)) if bad and MUTANT != 'never']
        if r[5] is not None:
            why.append(r[5])
        if r[5] is None or MUTANT != 'z6_errcost':
            spent += r[3]
        code = max(code, 1) if why else code
        out.append(f"{'STOP' if why else 'GO'} {nm(p)}: first {r[0]}, calls {r[2]}, ${r[3]:.2f}" + (' | ' + '; '.join(why) if why else ''))
    if total is not None and unread and MUTANT != 'g9_total':
        out.append(f'STOP total unknown: {unread} log(s) of {len(logs)} not read'); code = max(code, 1)
    elif total is not None and spent > total:
        out.append(f'STOP total ${spent:.2f} > ${total}'); code = max(code, 1)
    return code, out


def selftest():
    S = 's1'
    N = [0]
    bad = []
    def chk(name, got, want):
        N[0] += 1
        if got != want:
            bad.append(name)
    INIT = {'type': 'system', 'subtype': 'init', 'session_id': S, 'parent_tool_use_id': None}
    call1 = lambda u, i='m', **kw: {'type': 'assistant', 'parent_tool_use_id': None, 'session_id': S, 'message': {'id': i, 'model': 'claude-x', 'usage': u}, **kw}
    synth = lambda i='sy': {'type': 'assistant', 'parent_tool_use_id': None, 'session_id': S, 'message': {'id': i, 'model': '<synthetic>', 'usage': {'input_tokens': 0}}}
    res = lambda v, **kw: {'type': 'result', 'subtype': 'success', 'is_error': False, 'terminal_reason': 'completed', 'session_id': S, 'total_cost_usd': v, **kw}
    good = {'input_tokens': 5}
    nosid = lambda x: {k: v for k, v in x.items() if k != 'session_id'}
    with tempfile.TemporaryDirectory() as d:
        def raw(n, *lines, init=True):
            with open(os.path.join(d, n), 'w', encoding='utf-8') as fh:
                fh.write(''.join((x if isinstance(x, str) else json.dumps(x)) + '\n' for x in ([INIT] if init else []) + list(lines)))
            return os.path.join(d, n)
        def log(n, first, calls, usd):
            body = ['a warning line that is not JSON']
            for i in range(calls):
                row = call1({'input_tokens': 1, 'cache_read_input_tokens': first - 1 + i}, f'm{i}')
                body += [row, row]   # the stream repeats a message once per block
            return raw(n, *(body + ([res(usd)] if usd is not None else [])))
        J = lambda logs, **k: judge(logs, k.get('codes', [0]), k.get('first', 50000), k.get('calls', 30), k.get('usd', 3), k.get('total'))
        ok = log('ok', 44000, 8, 1.9)
        for n, logs, tot, want in (('lean session', [ok], None, 0), ('at every limit', [log('lim', 50000, 30, 3)], None, 0),
                                   ('heavy start', [log('a', 60000, 8, 1.9)], None, 1), ('too many calls', [log('b', 44000, 57, 1.9)], None, 1),
                                   ('too dear', [log('c', 44000, 8, 4.62)], None, 1), ('cut off: no result', [log('e', 44000, 8, None)], None, 2),
                                   ('missing file', [d + '/none'], None, 2), ('one bad of two', [ok, d + '/a'], None, 1), ('total over', [ok, ok], 3, 1)):
            chk(n, J(logs, total=tot)[0], want)
        sub = log('sub', 44000, 8, 1.9)     # 40 subagent calls: not this session's calls. They sit before the result, as in a real log.
        lines = open(sub).read().split('\n')
        subrows = ''.join(json.dumps({'type': 'assistant', 'parent_tool_use_id': 't1', 'session_id': S, 'message': {'id': f's{i}', 'usage': {'input_tokens': 9}}}) + '\n' for i in range(40))
        open(sub, 'w').write('\n'.join(lines[:-2]) + '\n' + subrows + lines[-2] + '\n')
        chk('subagent calls not counted', J([sub])[0], 0)
        # the process's exit status: required, one per log or one for all, nonzero is a STOP
        chk('no --exit-code is unreadable', judge([ok], [], 50000, 30, 3, None)[0], 2)
        chk('exit code nonzero is STOP 1', J([ok], codes=[3])[0], 1)
        chk('exit code per log', judge([ok, ok], [0, 1], 50000, 30, 3, None)[0], 1)
        chk('exit code nonzero and an unreadable log: worst is 2', judge([ok, d + '/none'], [1, 0], 50000, 30, 3, None)[0], 2)
        def call(n, r, w):
            return raw(n, call1({'input_tokens': 2, 'cache_read_input_tokens': r, 'cache_creation_input_tokens': w}, n), res(0.1))
        a, b, c = call('a', 658, 30434), call('b', 30527, 565), call('c', 649, 30434)
        for n, logs, want in (('shared', [a, b], 0), ('each call writes it again', [a, b, c], 1), ('one call', [a], 2), ('shared missing file', [a, d + '/none'], 2)):
            chk(n, shared(logs, [0])[0], want)
        # a subagent's warm call first, then the session's own cold first call
        subf = raw('sub_first', {'type': 'assistant', 'parent_tool_use_id': 't1', 'session_id': S, 'message': {'id': 's', 'usage': {'input_tokens': 2, 'cache_read_input_tokens': 30000}}},
                   call1({'input_tokens': 2, 'cache_read_input_tokens': 100, 'cache_creation_input_tokens': 30000}, 'f'), res(0.1))
        chk('shared: a subagent line first is not the first call', shared([a, subf], [0])[0], 1)
        chk('shared: a bad middle log does not hide a later unreadable one: worst is 2', shared([a, c, d + '/none'], [0])[0], 2)
        chk('shared: every log judged, not the first failure only', shared([a, c, a, d + '/none'], [0])[1][-1].startswith('STOP unreadable'), True)
        chk('shared: no exit code is unreadable', shared([a, b], [])[0], 2)
        chk('shared: a nonzero exit code is STOP 1', shared([a, b], [0, 5])[0], 1)
        # (name, log lines, want judge code). Real shapes first (counted by stream_census.py), then adversarial ones.
        two = [call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b'), res(0.75, result_index=1)]
        shapes = [
            ('REAL one turn, result_index 0, terminal_reason, exit 0 text', [call1(good), res(0.5, result_index=0), 'exit 0'], 0),
            ('REAL one turn, no result_index', [call1(good), res(0.5)], 0),
            ('REAL two turns, result_index 0 and 1, cost grows', two, 0),
            ('REAL inits first, results flushed at the end', [call1(good, 'a'), INIT, call1(good, 'b'), INIT, call1(good, 'c'), res(0.1, result_index=0), res(0.2, result_index=1), res(0.3, result_index=2)], 0),
            ('REAL after the last result: a top-level system task_started and a subagent user record', [call1(good), res(0.5), {'type': 'system', 'subtype': 'task_started', 'session_id': S}, {'type': 'user', 'parent_tool_use_id': 't', 'session_id': S}], 0),
            ('REAL after the last result: a top-level command_lifecycle record (a finished two-turn log ends so)', [call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b'), res(0.6, result_index=1), {'type': 'command_lifecycle', 'state': 'completed', 'session_id': S}], 0),
            ('after the last result: a rate_limit_event is an unfinished-log shape, unreadable', [call1(good), res(0.5), {'type': 'rate_limit_event', 'session_id': S}], 2),
            ('after the last result: a subagent command_lifecycle is not allowed (only a subagent user record is)', [call1(good), res(0.5), {'type': 'command_lifecycle', 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('after the last result: a top-level user record', [call1(good), res(0.5), {'type': 'user', 'parent_tool_use_id': None, 'session_id': S}], 2),
            ('after the last result: a stream_event', [call1(good), res(0.5), {'type': 'stream_event', 'session_id': S}], 2),
            ('after the last result: a subagent init', [call1(good), res(0.5), {'type': 'system', 'subtype': 'init', 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('after the last result: a record with no type', [call1(good), res(0.5), {'session_id': S}], 2),
            ('after the last result: a top-level record of type Assistant', [call1(good), res(0.5), {'type': 'Assistant', 'session_id': S}], 2),
            ('after the last result: a subagent record of type Assistant', [call1(good), res(0.5), {'type': 'Assistant', 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('after the last result: a top-level system init is a second turn that never ended', [call1(good), res(0.5), INIT], 2),
            ('after the last result: a subagent system notice is not allowed', [call1(good), res(0.5), {'type': 'system', 'subtype': 'task_started', 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('REAL after the last result: every top-level system subtype the real logs show', [call1(good), res(0.5)] + [{'type': 'system', 'subtype': x, 'session_id': S} for x in TAIL_SYSTEM], 0),
            ('after the last result: a top-level system api_retry', [call1(good), res(0.5), {'type': 'system', 'subtype': 'api_retry', 'session_id': S}], 2),
            ('after the last result: a top-level system record with no subtype', [call1(good), res(0.5), {'type': 'system', 'session_id': S}], 2),
            ('after the last result: a command_lifecycle in state started', [call1(good), res(0.5), {'type': 'command_lifecycle', 'state': 'started', 'session_id': S}], 2),
            ('after the last result: a command_lifecycle with no state', [call1(good), res(0.5), {'type': 'command_lifecycle', 'session_id': S}], 2),
            ('after the last result: a subagent stream_event', [call1(good), res(0.5), {'type': 'stream_event', 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('after the last result: a subagent rate_limit_event', [call1(good), res(0.5), {'type': 'rate_limit_event', 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('after the last result: a subagent record with no type', [call1(good), res(0.5), {'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('after the last result: a subagent record whose type is a dict', [call1(good), res(0.5), {'type': {'a': 1}, 'parent_tool_use_id': 't', 'session_id': S}], 2),
            ('a clean result with terminal_reason max_turns', [call1(good), res(0.5, terminal_reason='max_turns')], 2),
            ('a clean result with terminal_reason 0', [call1(good), res(0.5, terminal_reason=0)], 2),
            ('a clean result with terminal_reason false', [call1(good), res(0.5, terminal_reason=False)], 2),
            ('a clean result with terminal_reason {}', [call1(good), res(0.5, terminal_reason={})], 2),
            ('a clean result with terminal_reason null', [call1(good), res(0.5, terminal_reason=None)], 0),
            ('a clean result with no terminal_reason', [call1(good), {k: v for k, v in res(0.5).items() if k != 'terminal_reason'}], 0),
            ('REAL error: synthetic reply only, is_error true (STOP 1)', [synth(), res(0.1, is_error=True, terminal_reason='model_error')], 1),
            ('REAL error with real calls and a synthetic one (STOP 1)', [call1(good), synth(), res(0.5, is_error=True, subtype='error_during_execution')], 1),
            ('REAL error in a later turn only (STOP 1)', [call1(good, 'a'), res(0.5, result_index=0), INIT, synth(), res(0.6, result_index=1, is_error=True)], 1),
            ('REAL synthetic reply in a good turn is not a call', [call1(good), synth(), res(0.5)], 0),
            ('REAL running log: init and calls, no result', [call1(good), {'type': 'user', 'parent_tool_use_id': None, 'session_id': S}], 2),
            ('REAL running between turns: a first result, the second turn not finished', [call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b')], 2),
            ('REAL running between turns: a second init with no result', [call1(good, 'a'), res(0.5, result_index=0), INIT], 2),
            ('REAL two runs in one file: result_index back to 0, two sessions, text with {', [call1(good, 'a'), res(0.5, result_index=0), 'resumed {"x": 1}', dict(INIT, session_id='s2'), call1(good, 'b', session_id='s2'), res(0.2, result_index=0, session_id='s2')], 2),
            ('two runs in one file, same session id: result_index back to 0', [call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b'), res(0.7, result_index=0)], 2),
            ('a result with no init at all (an API-only writer)', [res(0.5)], 2),
            ('hand-made fixture: no session_id on the assistant line', [nosid(call1(good)), res(0.5)], 2),
            ('hand-made fixture: no session_id on the result line', [call1(good), nosid(res(0.5))], 2),
            ('hand-made fixture: no is_error on the result', [call1(good), {k: v for k, v in res(0.5).items() if k != 'is_error'}], 2),
            ('is_error as a string', [call1(good), res(0.5, is_error='false')], 2),
            ('is_error as a number', [call1(good), res(0.5, is_error=0)], 2),
            ('two results with no result_index', [call1(good), res(0.5), INIT, call1(good, 'b'), res(0.6)], 2),
            ('result_index skips (0 then 2)', [call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b'), res(0.6, result_index=2)], 2),
            ('result_index starts at 1', [call1(good), res(0.5, result_index=1)], 2),
            ('result_index as a bool', [call1(good), res(0.5, result_index=False)], 2),
            ('cost goes down between turns', [call1(good, 'a'), res(0.9, result_index=0), INIT, call1(good, 'b'), res(0.5, result_index=1)], 2),
            ('equal cost between turns is allowed', [call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b'), res(0.5, result_index=1)], 0),
            ('more results than inits', [call1(good), res(0.5, result_index=0), res(0.6, result_index=1)], 2),
            ('more inits than results', [call1(good), INIT, res(0.5)], 2),
            ('the init comes after the first assistant', [call1(good, 'a'), INIT, res(0.5)], 2, False),
            ('a result comes before its init (counts equal)', [INIT, call1(good, 'a'), res(0.5, result_index=0), res(0.6, result_index=1), INIT], 2, False),
            ('a result comes before its init, and the counts still end equal (3 and 3)', [call1(good, 'a'), res(0.1, result_index=0), res(0.2, result_index=1), INIT, INIT, res(0.3, result_index=2)], 2),
            ('a result that is a subagent record', [call1(good), res(0.5, parent_tool_use_id='t1')], 2),
            ('a result with a null parent is top-level', [call1(good), res(0.5, parent_tool_use_id=None)], 0),
            ('a top-level assistant after the last result', [call1(good, 'a'), res(0.5), call1(good, 'b')], 2),
            ('a subagent assistant after the last result', [call1(good, 'a'), res(0.5), {'type': 'assistant', 'parent_tool_use_id': 't', 'session_id': S, 'message': {'id': 'x', 'usage': good}}], 2),
            ('a synthetic assistant after the last result', [call1(good, 'a'), res(0.5), synth()], 2),
            ('cut off after an earlier result: call, result, call, call, half line', [call1(good, 'a'), res(0.5), call1(good, 'b'), call1(good, 'c'), '{"type": "assist'], 2),
            ('cut off inside a second result line', [call1(good), res(0.5), '{"type": "result", "total_cost_u'], 2),
            ('a half JSON line in the middle', [call1(good, 'a'), '{"type": "assistant", "message": {"id": "x", "usa', call1(good, 'b'), res(0.5)], 2),
            ('plain text lines are allowed', ['warning: something', call1(good), res(0.5), 'exit 0'], 0),
            ('a text line with { is unreadable', [call1(good), res(0.5), 'note {"a": 1}'], 2),
            ('junk in front of a record', ['warn ' + json.dumps(call1(good)), call1(good), res(1)], 2),
            ('a BOM in front of a record in the middle', ['\ufeff' + json.dumps(call1(good)), res(1)], 2),
            ('a bare scalar after the result is text', [call1(good), res(0.5), '0', 'null', 'true'], 0),
            ('a JSON array line is text, not a record', ['[1, 2]', call1(good), res(1)], 0),
            ('NaN cost', [call1(good), res(float('nan'))], 2),
            ('infinite cost', [call1(good), res(float('inf'))], 2),
            ('negative cost', [call1(good), res(-0.5)], 2),
            ('true as a cost', [call1(good), res(True)], 2),
            ('a string cost', [call1(good), res('0.5')], 2),
            ('no cost field', [call1(good), {k: v for k, v in res(1).items() if k != 'total_cost_usd'}], 2),
            ('zero cost is a cost', [call1(good), res(0)], 0),
            ('is_error true is a STOP (1)', [call1(good), res(0.5, is_error=True)], 1),
            ('a subtype that is not success is a STOP (1)', [call1(good), res(0.5, subtype='error_max_turns')], 1),
            ('NaN token count', [call1({'input_tokens': float('nan')}), res(1)], 2),
            ('a float token count', [call1({'input_tokens': 5.0}), res(1)], 2),
            ('a string token count', [call1({'input_tokens': '5'}), res(1)], 2),
            ('a negative token count', [call1({'input_tokens': 5, 'cache_read_input_tokens': -5}), res(1)], 2),
            ('a bool token count', [call1({'input_tokens': 5, 'cache_creation_input_tokens': True}), res(1)], 2),
            ('a string cache count', [call1({'input_tokens': 5, 'cache_read_input_tokens': '9'}), res(1)], 2),
            ('null cache counts are allowed', [call1({'input_tokens': 5, 'cache_read_input_tokens': None, 'cache_creation_input_tokens': None}), res(1)], 0),
            ('usage {} is unreadable, not 0 tokens', [call1({}), res(1)], 2),
            ('renamed usage keys are unreadable, not 0 tokens', [call1({'in': 5, 'cache_read': 9}), res(1)], 2),
            ('input_tokens null is unreadable', [call1({'input_tokens': None, 'cache_read_input_tokens': 9}), res(1)], 2),
            ('usage a list is unreadable', [call1([1, 2]), res(1)], 2),
            ('an assistant line with no usage', [{'type': 'assistant', 'session_id': S, 'message': {'id': 'm'}}, res(1)], 2),
            ('a bad assistant line next to a good call is not skipped', [call1(good, 'a'), {'type': 'assistant', 'session_id': S, 'message': {'id': 'b'}}, res(1)], 2),
            ('an assistant line with no message.id', [call1(good, message={'usage': good}), res(1)], 2),
            ('a message.id that is not a string', [call1(good, 7), res(1)], 2),
            ('an empty message.id would fold every call into one', [call1(good, '') for _ in range(60)] + [res(1)], 2),
            ('an assistant line whose message is not an object', [call1(good, message='hi'), res(1)], 2),
            ('a result and no model call (a clean session)', [res(1)], 2),
            ('only subagent calls and a result', [{'type': 'assistant', 'parent_tool_use_id': 't', 'session_id': S, 'message': {'id': 's', 'usage': good}}, res(1)], 2),
            ('only a synthetic call and a clean result', [synth(), res(1)], 2),
            ('a parent_tool_use_id that is an empty string', [call1(good, parent_tool_use_id=''), res(1)], 2),
            ('a parent_tool_use_id that is a number', [call1(good, parent_tool_use_id=0), res(1)], 2),
            ('a record with no parent_tool_use_id key is top-level', [{'type': 'assistant', 'session_id': S, 'message': {'id': 'k', 'usage': good}}, res(1)], 0),
            ('another session id on an assistant line', [call1(good, session_id='s2'), res(1)], 2),
            ('another session id on the result line', [call1(good), res(1, session_id='s2')], 2),
            ('a subagent line with another session id', [call1(good), {'type': 'user', 'parent_tool_use_id': 't', 'session_id': 's2'}, res(1)], 2),
            ('a system line with no session id', [call1(good), {'type': 'system', 'subtype': 'notice'}, res(1)], 2),
            ('an empty session id on every record', [dict(INIT, session_id=''), call1(good, session_id=''), res(1, session_id='')], 2, False),
            ('a numeric session id', [call1(good, session_id=5), res(1)], 2),
        ]
        for n, lines, want, *ini in shapes:
            chk(n, J([raw('shape', *lines, init=ini[0] if ini else True)])[0], want)
        # first = the first real call before the first result; usd = the last result's cost; calls = distinct ids over all turns
        r = read(raw('turns', synth(), call1({'input_tokens': 7, 'cache_read_input_tokens': 3}, 'a'), res(0.5, result_index=0), INIT,
                     call1({'input_tokens': 900}, 'b'), call1({'input_tokens': 900}, 'b'), call1({'input_tokens': 1}, 'c'), res(1.25, result_index=1)))
        chk('first is turn 0 first real call (10), calls is distinct over turns (3), usd is the last result (1.25)', r and (r[0], r[2], r[3]), (10, 3, 1.25))
        out = judge([raw('er', call1(good), res(1, subtype='error_max_turns', terminal_reason='max_turns'))], [0], 50000, 30, 3, None)[1]
        chk('the error reason is terminal_reason when present', 'session ended in error (max_turns)' in ' '.join(out), True)
        out = judge([raw('er2', call1(good), {k: v for k, v in res(1, subtype='error_max_turns').items() if k != 'terminal_reason'})], [0], 50000, 30, 3, None)[1]
        chk('the error reason is the subtype when there is no terminal_reason', 'session ended in error (error_max_turns)' in ' '.join(out), True)
        er3 = judge([raw('er3', call1(good), res(1, is_error=True, terminal_reason=None))], [0], 50000, 30, 3, None)[1]
        chk('is_error true with no terminal_reason: the reason is is_error, not the subtype', 'session ended in error (is_error)' in ' '.join(er3), True)
        er4 = judge([raw('er4', call1(good, 'a'), res(0.5, result_index=0, is_error=True, terminal_reason='model_error'), INIT, call1(good, 'b'), res(0.6, result_index=1))],
                    [0], 50000, 30, 3, None)
        chk('only an earlier turn erred: a turn ended in error (reason), code 1', (er4[0], 'a turn ended in error (model_error)' in ' '.join(er4[1])), (1, True))
        er5 = judge([raw('er5', call1(good, 'a'), res(0.5, result_index=0), INIT, call1(good, 'b'), res(0.6, result_index=1, is_error=True, terminal_reason='max_turns'))],
                    [0], 50000, 30, 3, None)
        chk('the last turn erred: session ended in error (reason)', 'session ended in error (max_turns)' in ' '.join(er5[1]), True)
        er6 = judge([raw('er6', call1(good, 'a'), res(0.5, result_index=0, is_error=True, terminal_reason='first_reason'), INIT, call1(good, 'b'),
                          res(0.6, result_index=1, is_error=True, terminal_reason='second_reason'))], [0], 50000, 30, 3, None)
        chk('two errored turns: the last one is named', ' '.join(er6[1]).count('second_reason') == 1 and 'first_reason' not in ' '.join(er6[1]), True)
        er7 = judge([raw('er7', call1(good), res(1, is_error=True, terminal_reason='x\nGO fake line\r\x7f' + 'y' * 200))], [0], 50000, 30, 3, None)
        chk('a reason with a newline cannot forge a GO line', (er7[0], any(l.startswith('GO') for l in '\n'.join(er7[1]).split('\n'))), (1, False))
        chk('safe(): \\r, 0x7f, C1 controls, U+0085, U+2028 and U+2029 all become ?', safe('a\rb\x7fc\x85d\u2028e\u2029f\x9fg\x80h'), 'a?b?c?d?e?f?g?h')
        chk('safe(): the result has no line break for splitlines()', len(safe('x\x85GO\u2028GO\u2029GO\x0bGO\x0cGO\x1cGO\r\nGO').splitlines()), 1)
        chk('safe(): a lone surrogate, other non-ASCII and the result all print as ASCII', (safe('x\udc85GO fake'), safe('\ud800'), safe('\u00e9t\u00e9'), safe('x\udc85\ud800\u00e9\u2028').isascii()), ('x?GO fake', '?', '?t?', True))
        chk('safe(): cut at exactly 80 characters', (len(safe('y' * 200)), len(safe('y' * 80)), len(safe('y' * 79))), (80, 80, 79))
        chk('a reason is cut at 80 characters', max(len(l) for l in er7[1]) < 200, True)
        er8 = shared([a, raw('er8', call1(good), res(1, is_error=True, terminal_reason='x\nGO fake'))], [0])
        chk('shared: a reason with a newline cannot forge a GO line', any(l.startswith('GO fake') for l in '\n'.join(er8[1]).split('\n')), False)
        # a subagent init is not this session's init; a subagent record is not the session's first call
        subi = {'type': 'system', 'subtype': 'init', 'parent_tool_use_id': 't', 'session_id': S}
        chk('a subagent init beside the real init is not a second init', J([raw('si1', call1(good), subi, res(0.5))])[0], 0)
        chk('a subagent init alone is no session init', J([raw('si2', subi, call1(good), res(0.5), init=False)])[0], 2)
        rf = read(raw('fsub', {'type': 'assistant', 'parent_tool_use_id': 't1', 'session_id': S, 'message': {'id': 's', 'usage': {'input_tokens': 9000}}},
                      call1({'input_tokens': 7}, 'f'), res(0.5)))
        chk('first is the first top-level call, never a subagent record', rf and rf[0], 7)
        # the printed total counts an errored session's cost too
        errlog = raw('erlog', call1(good), res(2.0, is_error=True, terminal_reason='model_error'))
        tout = judge([ok, errlog], [0, 0], 50000, 30, 3, 3)[1]
        chk('the total counts an errored session ($1.90 + $2.00 = $3.90)', any(l.startswith('STOP total $3.90 > $3') for l in tout), True)
        # --shared: exactly half passes, one token under half stops
        h0, h1, h2 = call('h0', 0, 998), call('h1', 500, 0), call('h2', 499, 0)
        chk('shared: a call reading exactly half of the first context from cache is GO', shared([h0, h1], [0])[0], 0)
        chk('shared: a call reading one token under half is STOP', shared([h0, h2], [0])[0], 1)
        # a BOM at the start of the file is stripped; a bad byte is unreadable
        with open(os.path.join(d, 'bom'), 'w', encoding='utf-8') as fh:
            fh.write('\ufeff' + ''.join(json.dumps(x) + '\n' for x in (INIT, call1(good), res(1))))
        with open(os.path.join(d, 'badbyte'), 'wb') as fh:
            fh.write(b'\xff\xfe junk\n' + ''.join(json.dumps(x) + '\n' for x in (INIT, call1(good), res(1))).encode())
        chk('a BOM before the first record is allowed', J([os.path.join(d, 'bom')])[0], 0)
        chk('a bad byte is unreadable', J([os.path.join(d, 'badbyte')])[0], 2)
        # the shared reader holds the same contract
        for n, logs, want in (('shared: a usage list is unreadable', [a, raw('sl', call1([1]), res(1))], 2),
                              ('shared: a call log with usage {} is unreadable', [a, raw('s3', call1({}), res(1))], 2),
                              ('shared: a call log with no result is unreadable', [a, raw('s0', call1(good))], 2),
                              ('shared: a call that ended in error stops', [a, raw('s4', call1(good), res(1, is_error=True))], 1)):
            chk(n, shared(logs, [0])[0], want)
        # main(): limits as flags (a swap of --max-first and --max-calls changes the answer); --exit-code is part of the call
        lean = log('lean2', 40000, 8, 1.0)
        for flags, want in ((['--max-first', '50000', '--max-calls', '30'], 0), (['--max-first', '50000', '--max-calls', '5'], 1),
                            (['--max-first', '30000', '--max-calls', '30'], 1), (['--max-usd', '0.5'], 1), ([], 0),
                            (['--max-total-usd', '0.5'], 1),
                            (['--max-usd', 'nan'], 2), (['--max-usd', '-1'], 2), (['--max-total-usd', 'nan'], 2), (['--max-total-usd', 'inf'], 2),
                            (['--max-first', '-1'], 2), (['--max-calls', '-3'], 2)):
            try:
                with contextlib.redirect_stderr(io.StringIO()):
                    got = main([lean, '--exit-code', '0'] + flags)[0]
            except SystemExit as e:
                got = e.code
            chk(f'main {flags}', got, want)
        for fl in (['--max-first', '50000'], ['--max-calls', '30'], ['--max-usd', '3'], ['--max-total-usd', '5']):
            chk(f'main --shared with {fl[0]} is a usage error', main(['--shared', a, b, '--exit-code', '0'] + fl)[0], 2)
        chk('main without --exit-code', main([lean])[0], 2)
        chk('main with --exit-code 1', main([lean, '--exit-code', '1'])[0], 1)
        chk('main with two logs and three exit codes', main([lean, lean, '--exit-code', '0', '--exit-code', '0', '--exit-code', '0'])[0], 2)
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                got = main([lean, '--exit-code', 'x'])[0]
        except SystemExit as e:
            got = e.code
        chk('main with an exit code that is not a number', got, 2)
        chk('main with no logs', main(['--exit-code', '0'])[0], 2)
        chk('--selftest with log arguments is refused', main(['--selftest', ok])[0], 2)
        tc, to = main([ok, d + '/none', '--exit-code', '0', '--max-total-usd', '100'])
        chk('total line counts an unreadable log', tc == 2 and any(l.startswith('STOP total') for l in to), True)
        chk('main --shared unshared pair', main(['--shared', a, c, '--exit-code', '0'])[0], 1)
        chk('main --shared shared pair', main(['--shared', a, b, '--exit-code', '0'])[0], 0)
        chk('main --shared without exit code', main(['--shared', a, b])[0], 2)
        # counts too big to print or halve are unreadable, never a traceback (4301 digits past the int-to-str limit; an int past float range)
        def bigraw(n, v):   # a count of v digits ('9' * v) written as text: json.dumps refuses an int that long
            row = json.dumps(call1({'input_tokens': 111, 'cache_read_input_tokens': 222, 'cache_creation_input_tokens': 333}, 'b'))
            for k in ('111', '222', '333'):
                row = row.replace(k, '9' * v)
            return raw(n, row, res(1))
        for n, v in (('4300 digits in each of three fields (sum is 4301 digits)', 4300), ('400 digits (past float range)', 400), ('16 digits (just over the bound)', 16)):
            try:
                bg = bigraw('big', v)
                got = (J([bg])[0], shared([a, bg], [0])[0])
            except Exception:
                got = 'crash'
            chk(f'a token count of {n} is STOP unreadable, no crash', got, (2, 2))
        chk('a token count at the bound reads', J([raw('atb', call1({'input_tokens': MAX_TOKENS}, 'b'), res(1))])[0], 1)
        real_judge = judge
        def boom(*args):
            raise OverflowError('a count too big to halve')
        globals()['judge'] = boom
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                got = main([ok, '--exit-code', '0'])
        except Exception:
            got = 'crash'
        finally:
            globals()['judge'] = real_judge
        chk('main: a log that makes the check raise answers STOP unreadable, exit 2', got[0] if isinstance(got, tuple) else got, 2)
        # a path from argv is printed as ASCII on one line
        nl = raw('x\nGO fake line\r\u2028y', call1(good), res(1, is_error=True, terminal_reason='max_turns'))
        for nn, (cc, oo) in (('judge', judge([nl], [0], 50000, 30, 3, None)), ('shared', shared([a, nl], [0])), ('missing', judge([d + '/no\nGO fake'], [0], 50000, 30, 3, None))):
            chk(f'a file name with a newline cannot split a {nn} line', (len('\n'.join(oo).splitlines()), '\n'.join(oo).isascii(), any(l.startswith('GO fake') for l in '\n'.join(oo).split('\n'))), (len(oo), True, False))
        chk('a clean result with terminal_reason "" is unreadable', J([raw('tre', call1(good), res(0.5, terminal_reason=''))])[0], 2)
    print('selftest', f'PASS ({N[0]} cases)' if not bad else f'FAIL {bad}')
    return not bad


MUTANTS = ['never', 'open', 'blind', 'subagents', 'shared_sub', 'sub_inkey', 'r1_cost', 'r2_after', 'r3_skip', 'r3_tokens', 'r3_id', 'r4_none',
           'r5_half', 'g2_noinput', 'g3_noinit', 'g3_initorder', 'g3_sid', 'g3_sidempty', 'g4_emptyid', 'g5_resparent', 'g6_iserror', 'g7_utf8',
           'g8_parent', 'g9_total', 'g9_limits', 'g9_selftest', 'x1_noexit', 'x2_exitzero', 'x3_sidall', 'x4_index', 'x5_costdec', 'x6_lastusd',
           'x7_synth', 'x8_aftersub', 'x9_boolerr', 'y1_reason', 'y2_brace', 'y3_worst', 'y4_initcount', 'y5_orderresult',
           'z1_sharedlims', 'z2_isreason', 'z2_phrase', 'z3_tailany', 'z3_nolife', 'z3_anysys', 'z3_anystate', 'z3_subany', 'z4_termreason', 'z4_nonstr', 'z7_firstreason', 'z8_rawreason', 'z8_keepcr', 'z8_keep7f', 'z8_noc1', 'z8_cut130', 'z8_nonascii', 'z5_subinit', 'z5_firstsub', 'z5_half', 'z6_errcost', 'z9_rawpath', 'z9_nobound', 'z9_nonet', 'z9_emptyreason']


def main(argv):
    a = argparse.ArgumentParser(); a.add_argument('logs', nargs='*')
    a.add_argument('--max-first', type=int); a.add_argument('--max-calls', type=int)
    a.add_argument('--max-usd', type=float); a.add_argument('--max-total-usd', type=float)
    a.add_argument('--exit-code', type=int, action='append', default=[])
    a.add_argument('--shared', action='store_true'); a.add_argument('--selftest', action='store_true')
    a.add_argument('--mutant', choices=MUTANTS)
    x = a.parse_args(argv)
    global MUTANT
    if x.mutant and not x.selftest:
        a.error('--mutant only with --selftest')
    if x.selftest:
        MUTANT = x.mutant or MUTANT
        if x.logs:
            return (0, []) if MUTANT == 'g9_selftest' else (2, ['STOP usage: --selftest takes no logs'])
        return (1, []) if not selftest() else (0, [])
    if x.shared and MUTANT != 'z1_sharedlims' and any(v is not None for v in (x.max_first, x.max_calls, x.max_usd, x.max_total_usd)):
        return 2, ['STOP usage: --shared takes no --max-first, --max-calls, --max-usd or --max-total-usd']
    mf, mc, mu = (50000 if x.max_first is None else x.max_first), (30 if x.max_calls is None else x.max_calls), (3 if x.max_usd is None else x.max_usd)
    lims = [mf, mc, mu] + ([x.max_total_usd] if x.max_total_usd is not None else [])
    if MUTANT != 'g9_limits' and not all(math.isfinite(v) and v >= 0 for v in lims):
        return 2, ['STOP usage: every limit must be finite and >= 0']
    if not x.logs:
        return 2, ['STOP unreadable (no logs given)']
    if len(x.exit_code) > 1 and len(x.exit_code) != len(x.logs):
        return 2, ['STOP usage: --exit-code once, or once per log']
    try:
        if x.shared:
            return shared(x.logs, x.exit_code)
        return judge(x.logs, x.exit_code, mf, mc, mu, x.max_total_usd)
    except Exception as e:   # a crash is never a verdict: whatever a log makes this raise, the answer is STOP unreadable, exit 2, not a traceback
        if MUTANT == 'z9_nonet':
            raise
        return 2, [f'STOP unreadable (internal error: {type(e).__name__})']


if __name__ == '__main__':
    c, o = main(sys.argv[1:])
    if o:
        print('\n'.join(o))
    sys.exit(c)
