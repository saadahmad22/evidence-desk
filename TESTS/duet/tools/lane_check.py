#!/usr/bin/env python3
"""Check the Duet lanes against their contract, TESTS/duet/LANES.json (a Duet lane is a cloud agent on its own credit; RUNNERS/duet_runner.md).

Reads LANES.json and every lane's queue whole, from a git ref (default origin/main), or fails closed.
Checks:
  L1  LANES.json: exact fields, typed values, no email (no @ anywhere), no duplicate JSON field;
  L2  each lane's id, label, branch prefix, queue and message prefix are unique, and no branch prefix
      is the start of another;
  Q1  every queue line that starts with '|' sits in a known table (the queue table or the Done table)
      under a separator row, with the table's cell count; every state is READY, HELD, IN PR, DONE or
      PAUSED; every task cell reads as a task id;
  Q2  no task id sits twice, in one queue or across two;
  Q3  every READY row names a kit (a backticked path, or `same` for the row above) that exists at
      the ref; a note that names a batch anywhere, in any case ('batch X', 'batches X, Y') must have each id as a row
      of that kit's batch table ('| `X` |'), and a note that says 'batch' with no id read whole fails;
  P1  every open PR with a lane label is on that lane's branch prefix and carries one lane label at
      most, and every open PR on a lane's prefix carries that lane's label;
  P2  an open lane PR's task is in no other lane's queue.

Usage:
  lane_check.py [--repo DIR] [--ref origin/main] [--prs-json FILE | --no-prs]
  lane_check.py --selftest [--no-mutants]   (the cases; then every planted mutant must be caught)
Exit: 0 PASS; 1 FAIL (findings listed); 2 an input could not be read whole (fail closed; also a FAIL).
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile

LANES_PATH = 'TESTS/duet/LANES.json'
DUET_DIR = 'TESTS/duet/'
QUEUE_HDR = ['#', 'Task', 'State', 'Kit', 'Feeds']
DONE_HDR = ['Task', 'PR', 'Result']
STATES = ('READY', 'HELD', 'IN PR', 'DONE', 'PAUSED')
LANE_FIELDS = {'id', 'duet_account', 'coordinator_account', 'branch_prefix', 'label', 'queue',
             'message_prefix', 'credit', 'coordinator_brief', 'status'}
CREDIT_FIELDS = {'weekly_usd', 'stop_usd', 'reading_from'}
TOP_FIELDS = {'version', 'about', 'lanes'}
LANE_STATUS = {'live', "waiting on the operator's sign-in", 'paused'}
NAME = r'[a-z0-9][a-z0-9-]*'                       # ids, accounts, labels; a prefix is NAME + '/'
TASK_RE = re.compile(r'([A-Za-z0-9][A-Za-z0-9._-]*)(?: \([^()]*\))?')
SEP_RE = re.compile(r':?-{3,}:?')
STATE_RE = re.compile('(' + '|'.join(STATES) + ')(?![A-Za-z])')
KIT_PATH_RE = re.compile(r'`([^`]+)`(?:\s+\((.*)\))?')
KIT_SAME_RE = re.compile(r'same(?:\s+\((.*)\))?')
BATCH_WORD_RE = re.compile(r'\bbatch(?:es)?\b', re.I)
BATCH_ID = r'[A-Za-z0-9._-]+'


def batch_ids(note):
    """The batch ids a Kit-cell note names: None when the note says nothing of a batch; [] when it says 'batch' but no id
    can be read whole (the caller fails that closed). Read wherever the word sits, in any case: 'batch 03r', '(Batch 03r)',
    'batches 03r, 03s', 'batches 03r and 03s', 'new; batch 03r', 'batch 03r, 12 names' (a list item must be followed by a
    comma, 'and', '&', ';' or the end, so '12 names' is prose, not an id)."""
    if not BATCH_WORD_RE.search(note):
        return None
    ids = []
    for m in BATCH_WORD_RE.finditer(note):
        rest = note[m.end():]
        first = re.match(rf'\s+({BATCH_ID})', rest)
        if not first:
            continue
        ids.append(first.group(1))
        rest = rest[first.end():]
        while True:
            nxt = re.match(rf'\s*(?:,|\band\b|&)\s*({BATCH_ID})(?=\s*(?:,|\band\b|&|;|\)|$))', rest)
            if not nxt:
                break
            ids.append(nxt.group(1))
            rest = rest[nxt.end():]
        # fail closed: a plural list must run to a terminator, and a single id must end at a space, ',', ';', ')' or
        # the end; anything else ('03a/03z', '03a or 03z', '03a, then 03z') is a note not read whole
        plural = m.group(0).lower().endswith('es')
        if (plural and not re.match(r'\s*(?:;|\)|$)', rest)) or (not plural and not re.match(r'(?:\s|,|;|\)|$)', rest)):
            return []
    return ids


def batch_named(kit_text, b):
    """A batch is named only as a row of the kit's batch table: a line that opens '| `<id>` |'."""
    return re.search(rf'(?m)^\|\s*`{re.escape(b)}`\s*\|', kit_text) is not None


class Unreadable(Exception):
    pass


class DictSource:
    """Files held in a dict (the selftest's cases)."""

    def __init__(self, files, ref='HEAD'):
        self.files, self.ref = files, ref

    def read(self, path):
        if self.files.get(path) is None:
            raise Unreadable(f'{path} not readable at {self.ref}')
        return self.files[path]

    def is_file(self, path):
        return self.files.get(path) is not None


class Source:
    """Files at a git ref of a repo."""

    def __init__(self, repo, ref):
        self.repo, self.ref = repo, ref

    def read(self, path):
        r = subprocess.run(['git', '-C', self.repo, 'show', f'{self.ref}:{path}'], capture_output=True)
        if r.returncode != 0:
            raise Unreadable(f'{path} not readable at {self.ref}: {r.stderr.decode(errors="replace").strip()}')
        try:
            return r.stdout.decode('utf-8')
        except UnicodeDecodeError:
            raise Unreadable(f'{path} at {self.ref} is not UTF-8')

    def is_file(self, path):
        r = subprocess.run(['git', '-C', self.repo, 'cat-file', '-t', f'{self.ref}:{path}'],
                           capture_output=True, text=True)
        return r.returncode == 0 and r.stdout.strip() == 'blob'


def _no_dupes(pairs):
    seen = {}
    for k, v in pairs:
        if k in seen:
            raise Unreadable(f'duplicate JSON field {k!r}')
        seen[k] = v
    return seen


def _is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def check_lanes(text, out):
    """Validates LANES.json; returns (all lanes, the lanes whose queue path may be read)."""
    try:
        data = json.loads(text, object_pairs_hook=_no_dupes)
    except ValueError as e:
        raise Unreadable(f'LANES.json does not parse: {e}')
    if '@' in text:
        out.append('L1 LANES.json holds an @ (an email is never written here; name the account a or b)')
    if not isinstance(data, dict) or set(data) != TOP_FIELDS:
        raise Unreadable(f'LANES.json top fields must be exactly {sorted(TOP_FIELDS)}')
    if data['version'] != 1:
        raise Unreadable('LANES.json version must be 1')
    lanes = data['lanes']
    if not isinstance(lanes, list) or not lanes:
        raise Unreadable('LANES.json lanes must be a non-empty list')
    readable = []
    for i, ln in enumerate(lanes):
        if not isinstance(ln, dict):
            raise Unreadable(f'lane {i} is not an object')
        if set(ln) != LANE_FIELDS:
            raise Unreadable(f'lane {i} fields differ: missing {sorted(LANE_FIELDS - set(ln))}, '
                             f'unknown {sorted(set(ln) - LANE_FIELDS)}')
        for k in sorted(LANE_FIELDS - {'credit'}):
            if not isinstance(ln[k], str) or not ln[k].strip():
                raise Unreadable(f'lane {i} {k} must be a non-empty string')
        name = ln['id']
        for k in ('id', 'duet_account', 'coordinator_account', 'label'):
            if not re.fullmatch(NAME, ln[k]):
                out.append(f'L1 lane {name}: {k} {ln[k]!r} is not a plain name (a, b, duet-b)')
        if not re.fullmatch(NAME + '/', ln['branch_prefix']):
            out.append(f'L1 lane {name}: branch_prefix {ln["branch_prefix"]!r} must be like duet/ or duet-b/')
        q = ln['queue']
        if q.startswith(DUET_DIR) and q.endswith('.md') and '..' not in q:
            readable.append(ln)
        else:
            out.append(f'L1 lane {name}: queue {q!r} must be a .md under {DUET_DIR}')
        if ln['status'] not in LANE_STATUS:
            out.append(f'L1 lane {name}: status {ln["status"]!r} not in {sorted(LANE_STATUS)}')
        cr = ln['credit']
        if not isinstance(cr, dict) or set(cr) != CREDIT_FIELDS:
            raise Unreadable(f'lane {name} credit fields must be exactly {sorted(CREDIT_FIELDS)}')
        w, s = cr['weekly_usd'], cr['stop_usd']
        if not (_is_num(w) and _is_num(s) and 0 < s < w):
            out.append(f'L1 lane {name}: credit needs 0 < stop_usd < weekly_usd (got {s!r}, {w!r})')
        if not isinstance(cr['reading_from'], str) or not cr['reading_from'].strip():
            out.append(f'L1 lane {name}: credit.reading_from is empty')
    for k in ('id', 'label', 'branch_prefix', 'queue', 'message_prefix'):
        vals = [ln[k] for ln in lanes]
        for v in sorted({v for v in vals if vals.count(v) > 1}):
            out.append(f'L2 {k} {v!r} is used by more than one lane')
    prefixes = sorted({ln['branch_prefix'] for ln in lanes})
    for a in prefixes:
        for b in prefixes:
            if a != b and b.startswith(a):
                out.append(f'L2 branch prefix {a!r} is the start of {b!r}')
    return lanes, readable


def parse_queue(text, qpath, src, out):
    """Returns [(task, state, kit, line)] for every row of every table, in order."""
    rows, block = [], []
    for n, line in enumerate(text.split('\n'), 1):
        if line.lstrip().startswith('|'):
            block.append((n, line.strip()))
            continue
        if block:
            rows.extend(_parse_table(block, qpath, src, out))
        block = []
    if block:
        rows.extend(_parse_table(block, qpath, src, out))
    return rows


def _cells(line):
    if not (line.startswith('|') and line.endswith('|')):
        return None
    return [c.strip() for c in line[1:-1].split('|')]


def _parse_table(block, qpath, src, out):
    lineno, head = block[0]
    hdr = _cells(head)
    if hdr == QUEUE_HDR:
        kind = 'queue'
    elif hdr == DONE_HDR:
        kind = 'done'
    else:
        out.append(f'Q1 {qpath}:{lineno} table header {head!r} is not the queue or Done table')
        return []
    sep = _cells(block[1][1]) if len(block) > 1 else None
    if sep is None or len(sep) != len(hdr) or not all(SEP_RE.fullmatch(c) for c in sep):
        out.append(f'Q1 {qpath}:{lineno} table has no separator row under its header')
        return []
    rows, last_kit = [], None
    for ln, line in block[2:]:
        c = _cells(line)
        if c is None or len(c) != len(hdr):
            out.append(f'Q1 {qpath}:{ln} row has {0 if c is None else len(c)} cells, the table has {len(hdr)}')
            last_kit = None
            continue
        rec = dict(zip(hdr, c))
        m = TASK_RE.fullmatch(rec['Task'])
        if not m:
            out.append(f'Q1 {qpath}:{ln} task cell {rec["Task"]!r} is not a task id')
            last_kit = None
            continue
        task = m.group(1)
        if kind == 'done':
            rows.append((task, 'DONE', None, ln))
            continue
        sm = STATE_RE.match(rec['State'])
        if not sm:
            out.append(f'Q1 {qpath}:{ln} {task}: state {rec["State"]!r} is not one of {", ".join(STATES)}')
            last_kit = None
            continue
        state = sm.group(1)
        kit, note = None, None
        km, ks = KIT_PATH_RE.fullmatch(rec['Kit']), KIT_SAME_RE.fullmatch(rec['Kit'])
        if km:
            kit, note = km.group(1), km.group(2)
            if not kit.startswith('TESTS/'):
                kit = DUET_DIR + kit
        elif ks:
            kit, note = last_kit, ks.group(1)
        if state == 'READY':
            if kit is None:
                out.append(f'Q3 {qpath}:{ln} READY {task}: kit cell {rec["Kit"]!r} names no kit')
            elif '..' in kit or not src.is_file(kit):
                out.append(f'Q3 {qpath}:{ln} READY {task}: kit {kit} is not a file at {src.ref}')
            elif note is not None and batch_ids(note) is not None:
                ids = batch_ids(note)
                if not ids:
                    out.append(f'Q3 {qpath}:{ln} READY {task}: batch note {note.strip()!r} is not read whole')
                for b in ids:
                    if not batch_named(src.read(kit), b):
                        out.append(f'Q3 {qpath}:{ln} READY {task}: batch {b} is not named in {kit}')
        rows.append((task, state, kit, ln))
        last_kit = kit
    return rows


def check(src, prs):
    out = []
    lanes, readable = check_lanes(src.read(LANES_PATH), out)
    where = {}   # task -> [(lane id, queue, line)]
    for ln in readable:
        q = ln['queue']
        for task, state, kit, lineno in parse_queue(src.read(q), q, src, out):
            where.setdefault(task, []).append((ln['id'], q, lineno))
    for task, places in sorted(where.items()):
        if len(places) > 1:
            at = ', '.join(f'{q}:{n}' for _, q, n in places)
            out.append(f'Q2 task {task} sits {len(places)} times ({at})')
    if prs is None:
        return out
    by_label = {ln['label']: ln for ln in lanes}
    for pr in prs:
        if not isinstance(pr, dict):
            raise Unreadable(f'PR record unreadable: {pr!r}')
        n, head, labels = pr.get('number'), pr.get('headRefName'), pr.get('labels')
        if not isinstance(n, int) or not isinstance(head, str) or not isinstance(labels, list) \
                or not all(isinstance(lb, dict) and isinstance(lb.get('name'), str) for lb in labels):
            raise Unreadable(f'PR record unreadable: {pr!r}')
        names = [lb['name'] for lb in labels]
        lane_labels = [lb for lb in names if lb in by_label]
        if len(lane_labels) > 1:
            out.append(f'P1 PR {n} carries two lane labels {lane_labels}')
        for lb in lane_labels:
            pre = by_label[lb]['branch_prefix']
            if not head.startswith(pre):
                out.append(f'P1 PR {n} has label {lb} but branch {head!r} is not on {pre}')
        for ln in lanes:
            if not head.startswith(ln['branch_prefix']):
                continue
            if ln['label'] not in names:
                out.append(f'P1 PR {n} is on {ln["branch_prefix"]} but lacks label {ln["label"]}')
            task = head[len(ln['branch_prefix']):]
            other = [p for p in where.get(task, []) if p[0] != ln['id']]
            if other:
                out.append(f'P2 PR {n} ({head}) works task {task}, which sits in lane '
                           f'{other[0][0]}\'s queue {other[0][1]}')
    return out


def gh_prs(repo):
    r = subprocess.run(['gh', 'pr', 'list', '--state', 'open', '--limit', '1000',
                        '--json', 'number,headRefName,labels'], cwd=repo, capture_output=True, text=True)
    if r.returncode != 0:
        raise Unreadable(f'gh pr list failed: {r.stderr.strip()}')
    prs = json.loads(r.stdout)
    if not isinstance(prs, list) or len(prs) >= 1000:
        raise Unreadable('gh pr list gave no list, or hit its limit (the PR list may be cut)')
    return prs


def run(src, prs):
    try:
        findings = check(src, prs)
    except Unreadable as e:
        print(f'FAIL (unreadable, fail closed): {e}')
        return 2
    if findings:
        print(f'FAIL: {len(findings)} finding(s)')
        for f in findings:
            print('  ' + f)
        return 1
    print('PASS')
    return 0


# ---------------------------------------------------------------- selftest

SELFTEST_MARK = '# ' + '-' * 64 + ' selftest\n'

GOOD_LANES = {
    'version': 1, 'about': 'test',
    'lanes': [
        {'id': 'a', 'duet_account': 'a', 'coordinator_account': 'a', 'branch_prefix': 'duet/',
         'label': 'duet', 'queue': 'TESTS/duet/QUEUE.md', 'message_prefix': 'For lane a, from the coordinator',
         'credit': {'weekly_usd': 500, 'stop_usd': 450, 'reading_from': 'Settings > Usage'},
         'coordinator_brief': 'brief-a', 'status': 'live'},
        {'id': 'b', 'duet_account': 'b', 'coordinator_account': 'b', 'branch_prefix': 'duet-b/',
         'label': 'duet-b', 'queue': 'TESTS/duet/QUEUE-b.md', 'message_prefix': 'For lane b, from the coordinator',
         'credit': {'weekly_usd': 500, 'stop_usd': 450, 'reading_from': 'Settings > Usage'},
         'coordinator_brief': 'brief-b', 'status': "waiting on the operator's sign-in"},
    ]}
HDR = '| # | Task | State | Kit | Feeds |\n|---|---|---|---|---|\n'
GOOD_QA = ('# queue a\n\n' + HDR +
           '| 1 | 02-recall | DONE (PR 1) | `02-recall/KIT.md` | x |\n'
           '| 2 | 03a-sweep | READY | `03-sweep/KIT.md` (batch 03a) | x |\n'
           '| 3 | 03b-sweep | READY | same (batch 03b) | x |\n'
           '| 4 | 05-writer | HELD until sec.gov | (written then) | x |\n'
           '| 5 | 06-x | PAUSED for credit | `TESTS/duet/02-recall/KIT.md` | x |\n'
           '\n## Done\n\n| Task | PR | Result |\n|---|---|---|\n| 00-smoke | 9 | ok |\n'
           '| 01-acm (self-started) | 10 | ok |\n')
GOOD_QB = '# queue b\n\n' + HDR + '| 1 | 07-b-task | READY | `07-b-task/KIT.md` | x |\n'
KITS = {'TESTS/duet/02-recall/KIT.md': 'k', 'TESTS/duet/03-sweep/KIT.md': '## Batches\n\n| Batch | Names |\n|---|---|\n| `03a` | x |\n| `03b` | y |\n',
        'TESTS/duet/07-b-task/KIT.md': 'k'}
GOOD_PRS = [{'number': 10, 'headRefName': 'duet/03a-sweep', 'labels': [{'name': 'duet'}]},
            {'number': 11, 'headRefName': 'duet-b/07-b-task', 'labels': [{'name': 'duet-b'}, {'name': 'x'}]},
            {'number': 12, 'headRefName': 'b/other', 'labels': []},
            {'number': 13, 'headRefName': 'duet/02-recall', 'labels': [{'name': 'duet'}]}]


def _lanes(edit):
    d = json.loads(json.dumps(GOOD_LANES))
    edit(d)
    return json.dumps(d, indent=2)


def _set(i, key, val):
    def f(d):
        d['lanes'][i][key] = val
    return f


def _credit(i, **kv):
    def f(d):
        d['lanes'][i]['credit'].update(kv)
    return f


def _qa(old, new):
    assert old in GOOD_QA, old
    return {'TESTS/duet/QUEUE.md': GOOD_QA.replace(old, new)}


def _qb(old, new):
    assert old in GOOD_QB, old
    return {'TESTS/duet/QUEUE-b.md': GOOD_QB.replace(old, new)}


L, QA, QB = LANES_PATH, 'TESTS/duet/QUEUE.md', 'TESTS/duet/QUEUE-b.md'


def P(n, head, *labels):
    return {'number': n, 'headRefName': head, 'labels': [{'name': x} for x in labels]}


# (name, file overrides {path: text, or None to delete}, prs, exit, substring wanted, substring not wanted)
CASES = [
    ('good', {}, GOOD_PRS, 0, 'PASS', None),
    ('good, PR checks skipped', {}, None, 0, 'PASS', None),
    ('odd but valid names', {L: _lanes(lambda d: d['lanes'][1].update(
        id='9', duet_account='b-2', coordinator_account='0', label='x9-y', branch_prefix='9-x/'))}, [], 0, 'PASS', None),
    ('dup label', {L: _lanes(_set(1, 'label', 'duet'))}, [], 1, "L2 label 'duet'", None),
    ('dup prefix', {L: _lanes(_set(1, 'branch_prefix', 'duet/'))}, [], 1, "L2 branch_prefix 'duet/'", 'is the start'),
    ('prefix nests', {L: _lanes(_set(1, 'branch_prefix', 'duet/b/'))}, [], 1, 'is the start of', None),
    ('prefix nests the other way', {L: _lanes(_set(0, 'branch_prefix', 'duet-b/x/'))}, [], 1, "'duet-b/' is the start", None),
    ('dup queue', {L: _lanes(_set(1, 'queue', QA))}, [], 1, 'L2 queue', None),
    ('dup id', {L: _lanes(_set(1, 'id', 'a'))}, [], 1, "L2 id 'a'", None),
    ('dup message prefix', {L: _lanes(_set(1, 'message_prefix', 'For lane a, from the coordinator'))}, [], 1, 'L2 message_prefix', None),
    ('email', {L: _lanes(_set(1, 'message_prefix', 'mail someone@example.com'))}, [], 1, 'holds an @', None),
    ('id not a name', {L: _lanes(_set(1, 'id', 'B'))}, [], 1, "id 'B' is not a plain name", None),
    ('duet account not a name', {L: _lanes(_set(1, 'duet_account', 'b x'))}, [], 1, 'duet_account', None),
    ('coordinator not a name', {L: _lanes(_set(1, 'coordinator_account', '-b'))}, [], 1, 'coordinator_account', None),
    ('label not a name', {L: _lanes(_set(1, 'label', 'duet_b'))}, [], 1, "label 'duet_b'", None),
    ('label trailing newline', {L: _lanes(_set(1, 'label', 'duetb\n'))}, [], 1, 'label', None),
    ('prefix no slash', {L: _lanes(_set(1, 'branch_prefix', 'duetb'))}, [], 1, 'branch_prefix', None),
    ('prefix two slashes', {L: _lanes(_set(1, 'branch_prefix', 'duetb//'))}, [], 1, 'branch_prefix', None),
    ('queue outside duet', {L: _lanes(_set(1, 'queue', 'TESTS/QUEUE-b.md'))}, [], 1, 'queue', None),
    ('queue not md', {L: _lanes(_set(1, 'queue', 'TESTS/duet/QUEUE-b.txt'))}, [], 1, 'must be a .md', None),
    ('queue escapes', {L: _lanes(_set(1, 'queue', 'TESTS/duet/../QUEUE-b.md'))}, [], 1, 'must be a .md', None),
    ('missing field', {L: _lanes(lambda d: d['lanes'][1].pop('status'))}, [], 2, 'fields differ', None),
    ('unknown field', {L: _lanes(_set(0, 'extra', 'x'))}, [], 2, 'fields differ', None),
    ('value not a string', {L: _lanes(_set(0, 'label', 5))}, [], 2, 'label must be a non-empty string', None),
    ('value blank', {L: _lanes(_set(0, 'coordinator_brief', '  '))}, [], 2, 'coordinator_brief must be', None),
    ('dup json key', {L: '{"version": 1, "version": 1, "about": "", "lanes": []}'}, [], 2, 'duplicate JSON field', None),
    ('bad json', {L: '{"version": 1,'}, [], 2, 'does not parse', None),
    ('top not an object', {L: '[]'}, [], 2, 'top fields', None),
    ('top field missing', {L: _lanes(lambda d: d.pop('about'))}, [], 2, 'top fields', None),
    ('version 2', {L: _lanes(lambda d: d.update(version=2))}, [], 2, 'version must be 1', None),
    ('lanes empty', {L: _lanes(lambda d: d.update(lanes=[]))}, [], 2, 'non-empty list', None),
    ('lanes not a list', {L: _lanes(lambda d: d.update(lanes={'a': 1}))}, [], 2, 'non-empty list', None),
    ('lane not an object', {L: _lanes(lambda d: d['lanes'].append('x'))}, [], 2, 'lane 2 is not an object', None),
    ('credit not an object', {L: _lanes(_set(0, 'credit', 450))}, [], 2, 'credit fields', None),
    ('credit field missing', {L: _lanes(lambda d: d['lanes'][0]['credit'].pop('reading_from'))}, [], 2, 'credit fields', None),
    ('stop over week', {L: _lanes(_credit(0, stop_usd=600))}, [], 1, 'stop_usd', None),
    ('stop equals week', {L: _lanes(_credit(0, stop_usd=500))}, [], 1, 'stop_usd', None),
    ('stop zero', {L: _lanes(_credit(0, stop_usd=0))}, [], 1, 'stop_usd', None),
    ('stop one ok', {L: _lanes(_credit(0, stop_usd=1))}, [], 0, 'PASS', None),
    ('stop float ok', {L: _lanes(_credit(0, stop_usd=449.5))}, [], 0, 'PASS', None),
    ('stop a bool', {L: _lanes(_credit(0, stop_usd=True))}, [], 1, 'stop_usd', None),
    ('week a string', {L: _lanes(_credit(0, weekly_usd='500'))}, [], 1, 'stop_usd', None),
    ('stop a string', {L: _lanes(_credit(0, stop_usd='450'))}, [], 1, 'stop_usd', None),
    ('reading blank', {L: _lanes(_credit(0, reading_from=' '))}, [], 1, 'reading_from is empty', None),
    ('reading not a string', {L: _lanes(_credit(0, reading_from=5))}, [], 1, 'reading_from is empty', None),
    ('bad status', {L: _lanes(_set(1, 'status', 'maybe'))}, [], 1, 'status', None),
    ('queue missing', {QB: None}, [], 2, 'not readable', None),
    ('task in two queues', {QB: GOOD_QB + '| 2 | 03a-sweep | HELD x | (later) | x |\n'}, [], 1,
     'Q2 task 03a-sweep sits 2 times (TESTS/duet/QUEUE.md:6, TESTS/duet/QUEUE-b.md:6)', None),
    ('task twice in one queue', _qa('| 00-smoke |', '| 02-recall |'), [], 1, 'Q2 task 02-recall', None),
    ('task id with note collides', _qa('| 00-smoke |', '| 05-writer (again) |'), [], 1, 'Q2 task 05-writer', None),
    ('READY kit missing', _qb('07-b-task/KIT.md', '08-none/KIT.md'), [], 1,
     'QUEUE-b.md:5 READY 07-b-task: kit TESTS/duet/08-none/KIT.md is not a file', None),
    ('READY full kit path', _qb('`07-b-task/KIT.md`', '`TESTS/duet/07-b-task/KIT.md`'), [], 0, 'PASS', None),
    ('READY batch not in kit', _qa('(batch 03b)', '(batch 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY batch with spaces', _qa('(batch 03b)', '( batch 03b )'), [], 0, 'PASS', None),
    ('READY other note', _qa('(batch 03b)', '(see the KIT)'), [], 0, 'PASS', None),
    ('READY kit cell unreadable', _qa('| READY | `03-sweep/KIT.md` (batch 03a) |', '| READY | the sweep kit |'),
     [], 1, 'READY 03a-sweep: kit cell', None),
    ('READY same after unreadable', _qa('`03-sweep/KIT.md` (batch 03a)', 'see above'), [], 1,
     'READY 03b-sweep: kit cell', None),
    ('READY same after cell-count error', _qa('| 2 | 03a-sweep | READY | `03-sweep/KIT.md` (batch 03a) | x |',
                                              '| 2 | 03a-sweep | READY | `03-sweep/KIT.md` | x | y |'),
     [], 1, 'READY 03b-sweep: kit cell', None),
    ('READY same after bad task', _qa('| 2 | 03a-sweep |', '| 2 | 03a sweep |'), [], 1, 'READY 03b-sweep: kit cell', None),
    ('READY same after bad state', _qa('| 2 | 03a-sweep | READY |', '| 2 | 03a-sweep | WAIT |'), [], 1,
     'READY 03b-sweep: kit cell', None),
    ('READY same as first row', _qb('`07-b-task/KIT.md`', 'same'), [], 1, 'names no kit', None),
    ('READY kit with text after', _qb('`07-b-task/KIT.md`', '`07-b-task/KIT.md` and more'), [], 1, 'names no kit', None),
    ('READY kit path escapes', _qb('`07-b-task/KIT.md`', '`../duet/07-b-task/KIT.md`'), [], 1, 'is not a file', None),
    ('HELD kit missing is fine', _qa('`02-recall/KIT.md` | x |', '`nope/KIT.md` | x |'), [], 0, 'PASS', None),
    ('unknown state', _qa('| HELD until', '| WAITING until'), [], 1, 'state', None),
    ('READYISH state', _qa('| 05-writer | HELD', '| 05-writer | READYish'), [], 1, 'state', None),
    ('state not at start', _qa('| 05-writer | HELD', '| 05-writer | now HELD'), [], 1, 'state', None),
    ('row cell count', {QA: GOOD_QA + '| 9 | 09-x | READY | `a|b` | x |\n'}, [], 1, 'row has 6 cells', 'Q3'),
    ('row cell count hides a dup', {QA: GOOD_QA + '| 9 | 02-recall | DONE | x | x | x |\n'}, [], 1, 'cells', 'Q2'),
    ('row no closing pipe', _qb('| x |\n', '| x\n'), [], 1, 'row has 0 cells', None),
    ('indented row read', _qb('| 1 | 07', '  | 1 | 07'), [], 0, 'PASS', None),
    ('indented READY row read', {QB: GOOD_QB + '   | 2 | 08-x | READY | `none/KIT.md` | x |\n'}, [], 1, 'QUEUE-b.md:6', None),
    ('no trailing newline', {QB: GOOD_QB.rstrip('\n')}, [], 0, 'PASS', None),
    ('table at end without newline, bad', {QB: (GOOD_QB + '| 2 | 08-x | READY | `none/KIT.md` | x |')}, [], 1,
     'QUEUE-b.md:6', None),
    ('bad task cell', _qa('| 00-smoke |', '| the smoke |'), [], 1, 'task cell', None),
    ('task with nested note', _qa('| 00-smoke |', '| 00-smoke (a (b)) |'), [], 1, 'task cell', None),
    ('task odd but valid', _qa('| 00-smoke |', '| X1.y_z |'), [], 0, 'PASS', None),
    ('stray table', {QA: GOOD_QA + '\n| A | B |\n|---|---|\n| 1 | 2 |\n'}, [], 1, 'QUEUE.md:18 table header', None),
    ('header without closing pipe', _qb('| Feeds |\n', '| Feeds\n'), [], 1, 'table header', None),
    ('no separator', {QB: '| # | Task | State | Kit | Feeds |\n| 1 | x | READY | `07-b-task/KIT.md` | y |\n'}, [], 1,
     'no separator', None),
    ('header only', {QB: '| # | Task | State | Kit | Feeds |\n'}, [], 1, 'no separator', None),
    ('separator too short', _qb('|---|---|---|---|---|', '|---|---|---|---|'), [], 1, 'no separator', None),
    ('separator one bad cell', _qb('|---|---|---|---|---|', '|---|---|-x-|---|---|'), [], 1, 'no separator', None),
    ('separator two dashes', _qb('|---|---|---|---|---|', '|---|---|--|---|---|'), [], 1, 'no separator', None),
    ('separator aligned ok', _qb('|---|---|---|---|---|', '|:---|---:|:---:|----|---|'), [], 0, 'PASS', None),
    ('empty queue ok', {QB: '# b\n\n' + HDR}, [], 0, 'PASS', None),
    ('pr wrong prefix', {}, [P(13, 'b/x', 'duet')], 1, "P1 PR 13 has label duet but branch 'b/x'", None),
    ('pr lane-b label on lane-a branch', {}, [P(14, 'duet/x', 'duet-b')], 1, 'P1 PR 14 has label duet-b', None),
    ('pr unlabelled on prefix', {}, [P(15, 'duet-b/y')], 1, 'lacks label duet-b', None),
    ('pr other label on prefix', {}, [P(15, 'duet/y', 'other')], 1, 'lacks label duet', None),
    ('pr two lane labels', {}, [P(16, 'duet/z', 'duet', 'duet-b')], 1, 'two lane labels', None),
    ('pr task in other lane', {}, [P(17, 'duet-b/03a-sweep', 'duet-b')], 1,
     "P2 PR 17 (duet-b/03a-sweep) works task 03a-sweep, which sits in lane a's queue TESTS/duet/QUEUE.md", None),
    ('pr number not int', {}, [{'number': '18', 'headRefName': 'duet/x', 'labels': []}], 2, 'PR record unreadable', None),
    ('pr head missing', {}, [{'number': 18, 'labels': []}], 2, 'PR record unreadable', None),
    ('pr labels missing', {}, [{'number': 18, 'headRefName': 'duet/x'}], 2, 'PR record unreadable', None),
    ('pr label not an object', {}, [{'number': 18, 'headRefName': 'duet/x', 'labels': ['duet']}], 2,
     'PR record unreadable', None),
    ('pr label name missing', {}, [{'number': 18, 'headRefName': 'duet/x', 'labels': [{}]}], 2, 'PR record unreadable', None),
    ('pr not an object', {}, ['duet/x'], 2, 'PR record unreadable', None),
    ('lanes a JSON list of the keys', {L: '["about", "lanes", "version"]'}, [], 2, 'top fields', None),
    ('status paused ok', {L: _lanes(_set(1, 'status', 'paused'))}, [], 0, 'PASS', None),
    ('task one char ok', _qa('| 00-smoke |', '| 7 |'), [], 0, 'PASS', None),
    ('task mixed case ok', _qa('| 00-smoke |', '| x1.Y_z |'), [], 0, 'PASS', None),
    ('task note close then text', _qa('| 00-smoke |', '| 00-smoke (a) b) |'), [], 1, 'task cell', None),
    ('task note unclosed open', _qa('| 00-smoke |', '| 00-smoke (a (b) |'), [], 1, 'task cell', None),
    ('task empty note ok', _qa('| 00-smoke |', '| 00-smoke () |'), [], 0, 'PASS', None),
    ('state IN PR ok', _qa('| 05-writer | HELD until sec.gov |', '| 05-writer | IN PR 830 (fix requested) |'), [], 0,
     'PASS', None),
    ('state glued capital', _qa('| 05-writer | HELD', '| 05-writer | HELDX'), [], 1, 'state', None),
    ('READY kit empty note ok', _qb('`07-b-task/KIT.md`', '`07-b-task/KIT.md` ()'), [], 0, 'PASS', None),
    ('READY kit note glued', _qb('`07-b-task/KIT.md`', '`03-sweep/KIT.md`(batch 03z)'), [], 1, 'names no kit', None),
    ('READY kit empty path', _qb('`07-b-task/KIT.md`', '``'), [], 1, 'names no kit', None),
    ('READY kit note two spaces', _qb('`07-b-task/KIT.md`', '`03-sweep/KIT.md`  (batch 03z)'), [], 1,
     'batch 03z is not named', None),
    ('READY same plain ok', _qa('same (batch 03b)', 'same'), [], 0, 'PASS', None),
    ('READY same empty note ok', _qa('same (batch 03b)', 'same ()'), [], 0, 'PASS', None),
    ('READY same note glued', _qa('same (batch 03b)', 'same(batch 03z)'), [], 1, 'names no kit', None),
    ('READY same note two spaces', _qa('same (batch 03b)', 'same  (batch 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY same with words', _qa('same (batch 03b)', 'same kit as above'), [], 1, 'names no kit', None),
    ('READY batch on a path row', _qa('(batch 03a)', '(batch 03y)'), [], 1, 'READY 03a-sweep: batch 03y is not named', None),
    ('READY batch padded', _qa('(batch 03b)', '( batch 03z )'), [], 1, 'batch 03z is not named', None),
    ('READY batch then words', _qa('(batch 03b)', '(batch 03z, 12 names)'), [], 1, 'batch 03z is not named', None),
    ('READY batch not first', _qa('(batch 03b)', '(after batch 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY batch odd chars', _qa('(batch 03b)', '(batch 0-3.z_Q)'), [], 1, 'batch 0-3.z_Q is not named', None),
    ('READY batch empty', _qa('(batch 03b)', '(batch )'), [], 1, 'is not read whole', None),
    ('READY batch no id', _qa('(batch 03b)', '(batch , x)'), [], 1, 'is not read whole', None),
    # PR 840 advisory (B, 12-12): a batch note is read wherever it sits in the note, in any case, lists included
    ('READY Batch capital', _qa('(batch 03b)', '(Batch 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY batches list', _qa('(batch 03b)', '(batches 03b, 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY batches and', _qa('(batch 03b)', '(batches 03b and 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY batch after words', _qa('(batch 03b)', '(new; batch 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY two batch phrases', _qa('(batch 03b)', '(batch 03b; then batch 03z)'), [], 1, 'batch 03z is not named', None),
    ('READY batches list ok', _qa('(batch 03b)', '(batches 03a, 03b)'), [], 0, 'PASS', None),
    ('READY BATCH upper ok', _qa('(batch 03b)', '(BATCH 03b, 12 names)'), [], 0, 'PASS', None),
    ('READY batching word', _qa('(batch 03b)', '(no batching here)'), [], 0, 'PASS', None),
    ('READY rebatch word', _qa('(batch 03b)', '(rebatch 03z later)'), [], 0, 'PASS', None),
    ('READY batch colon', _qa('(batch 03b)', '(batch: 03b)'), [], 1, 'is not read whole', None),
    ('READY batches slash', _qa('(batch 03b)', '(batches 03a/03z)'), [], 1, 'is not read whole', None),
    ('READY batches space', _qa('(batch 03b)', '(batches 03a 03z)'), [], 1, 'is not read whole', None),
    ('READY batches or', _qa('(batch 03b)', '(batches 03a or 03z)'), [], 1, 'is not read whole', None),
    ('READY batches plus', _qa('(batch 03b)', '(batches 03a + 03z)'), [], 1, 'is not read whole', None),
    ('READY batches then', _qa('(batch 03b)', '(batches 03a, then 03z)'), [], 1, 'is not read whole', None),
    ('READY batch slash', _qa('(batch 03b)', '(batch 03a/03z)'), [], 1, 'is not read whole', None),
    ('READY batches then semicolon ok', _qa('(batch 03b)', '(batches 03a, 03b; 12 names)'), [], 0, 'PASS', None),
    ('READY BATCHES upper list', _qa('(batch 03b)', '(BATCHES 03a 03z)'), [], 1, 'is not read whole', None),
    ('READY batches then paren ok', _qa('(batch 03b)', '(batches 03a, 03b) (see PR 9)'), [], 0, 'PASS', None),
    ('READY batch then paren ok', _qa('(batch 03b)', '(batch 03b) (see PR 9)'), [], 0, 'PASS', None),
    # ... and a batch counts as named only as a row of the kit's batch table, never in its prose
    ('READY batch in prose only', {**_qa('(batch 03b)', '(batch 03q)'),
                                   'TESTS/duet/03-sweep/KIT.md': '| `03a` | x |\nsee also `03q` in prose\n'}, [], 1,
     'batch 03q is not named', None),
    ('state PAUSED ok', _qa('| 05-writer | HELD until sec.gov |', '| 05-writer | PAUSED for credit |'), [], 0, 'PASS', None),
    ('state DONE ok', _qa('| 05-writer | HELD until sec.gov |', '| 05-writer | DONE (PR 2) |'), [], 0, 'PASS', None),
    ('state HELD ok', _qa('| 06-x | PAUSED for credit |', '| 06-x | HELD |'), [], 0, 'PASS', None),
    ('READY batch named ok', {**_qa('(batch 03b)', '(batch 0-3.z_Q)'), 'TESTS/duet/03-sweep/KIT.md': '| `03a` | x |\n| `0-3.z_Q` | y |\n'},
     [], 0, 'PASS', None),
    ('READY kit dotdot that exists', {**_qb('`07-b-task/KIT.md`', '`../x/KIT.md`'), 'TESTS/duet/../x/KIT.md': 'k'}, [], 1,
     'is not a file', None),
    ('separator cell with tail', _qb('|---|---|---|---|---|', '|---|---|---x|---|---|'), [], 1, 'no separator', None),
    ('finding count printed', {L: _lanes(_set(1, 'label', 'duet'))}, [], 1, 'FAIL: 1 finding(s)\n  L2', None),
]

# Planted mutants: each rewrites one check in this file's own source; the cases must catch every one.
MUTANTS = [
    ('skip unique', "        for v in sorted({v for v in vals if vals.count(v) > 1}):",
     "        for v in []:"),
    ('skip cross queue', "        if len(places) > 1:\n            at", "        if False:\n            at"),
    ('skip kit exists', "            elif '..' in kit or not src.is_file(kit):", "            elif False:"),
    ('skip pr prefix', "            if not head.startswith(pre):", "            if False:"),
    ('lenient kit cell', "            if kit is None:\n", "            if False:\n"),
    ('lenient keys', "        if set(ln) != LANE_FIELDS:", "        if not set(ln) >= LANE_FIELDS - {'status'}:"),
    ('batch in prose', "    return re.search(rf'(?m)^\\|\\s*`{re.escape(b)}`\\s*\\|', kit_text) is not None",
     "    return f'`{b}`' in kit_text"),
    ('batch first only', "    for m in BATCH_WORD_RE.finditer(note):", "    for m in list(BATCH_WORD_RE.finditer(note))[:1]:"),
    ('batch list off', "            nxt = re.match(", "            nxt = None and re.match("),
    ('batch unread ok', "                if not ids:\n", "                if False:\n"),
    ('batch tail unread ok', "            return []\n    return ids", "            pass\n    return ids"),
]


def _files(overrides):
    files = {LANES_PATH: json.dumps(GOOD_LANES, indent=2), QA: GOOD_QA, QB: GOOD_QB, 'README.md': 'r', **KITS}
    files.update(overrides)
    return files


def _git_cases():
    """The git reader on a real repo. Returns the names of the checks that failed."""
    bad = []
    tmp = tempfile.mkdtemp(prefix='lane_check.')
    try:
        files = _files({'TESTS/duet/02-recall/KIT.md': None,
                        'TESTS/duet/02-recall/KIT.md/x': 'tree'})
        subprocess.run(['git', 'init', '-q', tmp], check=True)
        for p, t in files.items():
            if t is None:
                continue
            fp = os.path.join(tmp, p)
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            with open(fp, 'w') as f:
                f.write(t)
        env = dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t', GIT_COMMITTER_NAME='t',
                   GIT_COMMITTER_EMAIL='t')
        subprocess.run(['git', '-C', tmp, 'add', '-A'], check=True)
        subprocess.run(['git', '-C', tmp, 'commit', '-q', '-m', 't', '--no-gpg-sign'], check=True, env=env)
        src = Source(tmp, 'HEAD')
        if src.read('README.md') != 'r':
            bad.append('git read')
        if not src.is_file('TESTS/duet/03-sweep/KIT.md'):
            bad.append('git is_file blob')
        if src.is_file('TESTS/duet/08-none/KIT.md'):
            bad.append('git is_file missing')
        if src.is_file('TESTS/duet/02-recall/KIT.md'):
            bad.append('git is_file tree')
        try:
            src.read('TESTS/duet/none.md')
            bad.append('git read missing')
        except Unreadable:
            pass
        with open(os.path.join(tmp, QA), 'wb') as f:
            f.write(b'\xff\xfe')
        subprocess.run(['git', '-C', tmp, 'commit', '-qam', 'u', '--no-gpg-sign'], check=True, env=env)
        try:
            src.read(QA)
            bad.append('git read non-utf8')
        except Unreadable:
            pass
        if Source(tmp, 'HEAD~1').read(QA) != GOOD_QA:
            bad.append('git read at ref')
        bad += _cli_cases(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return bad


GH_ARGS = ['pr', 'list', '--state', 'open', '--limit', '1000', '--json', 'number,headRefName,labels']


def _cli_cases(tmp):
    """gh_prs through a fake gh on PATH, and main()'s options, on the repo the git cases built (HEAD
    holds a non-UTF-8 QUEUE.md, so the checks run at HEAD~1). Returns the names of the checks that failed."""
    import io, contextlib
    bad = []
    bindir = os.path.join(tmp, 'bin')
    os.makedirs(bindir)
    with open(os.path.join(bindir, 'gh'), 'w') as f:
        f.write('#!/bin/sh\nprintf "%s\\n" "$@" > "$FAKE_GH_ARGS"\ncat "$FAKE_GH_OUT"\nexit "$FAKE_GH_CODE"\n')
    os.chmod(os.path.join(bindir, 'gh'), 0o755)
    args_f, out_f = os.path.join(tmp, 'gh.args'), os.path.join(tmp, 'gh.out')
    old_env = dict(os.environ)
    os.environ.update(PATH=bindir + os.pathsep + old_env.get('PATH', ''), FAKE_GH_ARGS=args_f, FAKE_GH_OUT=out_f)

    def gh(out, code=0):
        with open(out_f, 'w') as f:
            f.write(out)
        os.environ['FAKE_GH_CODE'] = str(code)

    def unreadable(fn):
        try:
            fn()
        except Unreadable:
            return True
        return False

    def cli(*argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = main(['--repo', tmp, '--ref', 'HEAD~1', *argv])
        return code, buf.getvalue()

    try:
        gh(json.dumps(GOOD_PRS))
        if gh_prs(tmp) != GOOD_PRS:
            bad.append('gh list read')
        with open(args_f) as f:
            if f.read().split('\n')[:-1] != GH_ARGS:
                bad.append('gh arguments')
        gh('[]', 1)
        if not unreadable(lambda: gh_prs(tmp)):
            bad.append('gh exit 1 is unreadable')
        gh('{}')
        if not unreadable(lambda: gh_prs(tmp)):
            bad.append('gh object is unreadable')
        gh(json.dumps([{}] * 1000))
        if not unreadable(lambda: gh_prs(tmp)):
            bad.append('gh at its limit is unreadable')
        gh(json.dumps([{}] * 999))
        if unreadable(lambda: gh_prs(tmp)):
            bad.append('gh under its limit is read')
        gh(json.dumps(GOOD_PRS))
        if cli() != (0, 'PASS\n'):
            bad.append('main with gh')
        gh(json.dumps([P(13, 'b/x', 'duet')]))
        if cli()[0] != 1:
            bad.append('main with gh finds a PR')
        if cli('--no-prs') != (0, 'PASS\n'):
            bad.append('main --no-prs')
        gh('[]', 1)
        if cli()[0] != 2 or 'FAIL (unreadable, fail closed): gh pr list failed' not in cli()[1]:
            bad.append('main gh failure is exit 2')
        with open(out_f, 'w') as f:
            f.write(json.dumps([P(13, 'b/x', 'duet')]))
        if cli('--prs-json', out_f)[0] != 1:
            bad.append('main --prs-json read')
        with open(out_f, 'w') as f:
            f.write('[')
        if cli('--prs-json', out_f)[0] != 2:
            bad.append('main --prs-json bad JSON is exit 2')
        if cli('--prs-json', os.path.join(tmp, 'none.json'))[0] != 2:
            bad.append('main --prs-json missing is exit 2')
        if cli('--no-prs', '--ref', 'HEAD')[0] != 2:
            bad.append('main non-UTF-8 queue at HEAD is exit 2')
    finally:
        os.environ.clear()
        os.environ.update(old_env)
    return bad


def _run_cases(ns, quiet):
    import io, contextlib
    bad = []
    for name, over, prs, want_code, want_sub, not_sub in CASES:
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                code = ns['run'](ns['DictSource'](_files(over)), prs)
        except Exception as e:          # a crash is a failed case (and a caught mutant)
            code = f'crash {type(e).__name__}'
        got = buf.getvalue()
        if code != want_code or want_sub not in got or (not_sub is not None and not_sub in got):
            bad.append((name, code, want_code, got.strip()))
    if not quiet:
        for name, code, want, got in bad:
            print(f'  CASE FAILED {name}: exit {code}, wanted {want}; output: {got[:300]}')
    return bad


def selftest(mutants=True):
    bad = _run_cases(globals(), quiet=False)
    gbad = _git_cases()
    for g in gbad:
        print(f'  GIT CASE FAILED {g}')
    print(f'cases: {len(CASES) - len(bad)}/{len(CASES)} pass; git reader and CLI: {21 - len(gbad)}/21 pass')
    caught = 0
    if mutants:
        with open(os.path.abspath(__file__)) as f:
            code, cut, rest = f.read().partition(SELFTEST_MARK)
        for name, old, new in MUTANTS:
            if code.count(old) != 1:
                print(f'  mutant {name}: its target is not in the checker once')
                continue
            ns = {'__name__': 'lane_check_mutant'}
            exec(compile(code.replace(old, new) + cut + rest, __file__, 'exec'), ns)
            mb = _run_cases(ns, quiet=True)
            if mb:
                caught += 1
                print(f'  mutant {name}: caught by {", ".join(b[0] for b in mb[:3])}')
            else:
                print(f'  mutant {name}: SURVIVED')
        print(f'mutants: {caught}/{len(MUTANTS)} caught')
    ok = not bad and not gbad and (not mutants or caught == len(MUTANTS))
    print('SELFTEST PASS' if ok else 'SELFTEST FAIL')
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description='Check the Duet lanes against TESTS/duet/LANES.json.')
    ap.add_argument('--repo', default=os.getcwd())
    ap.add_argument('--ref', default='origin/main')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--prs-json', help='a saved `gh pr list --json number,headRefName,labels` reply')
    g.add_argument('--no-prs', action='store_true', help='skip the open-PR checks (P1, P2)')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--no-mutants', action='store_true', help='selftest cases only (for mutsweep.py)')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest(mutants=not a.no_mutants)
    try:
        if a.no_prs:
            prs = None
        elif a.prs_json:
            with open(a.prs_json) as f:
                prs = json.load(f)
        else:
            prs = gh_prs(a.repo)
    except (Unreadable, OSError, ValueError) as e:
        print(f'FAIL (unreadable, fail closed): {e}')
        return 2
    return run(Source(a.repo, a.ref), prs)


if __name__ == '__main__':
    sys.exit(main())
