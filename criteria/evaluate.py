#!/usr/bin/env python3
"""criteria/evaluate.py: one company under one or more opted-in criteria sets (DESIGN.md §3.5-§3.7).

Reasoning-free. Every result here is code over two things only: the set packages (criteria/sets/<id>/<semver>/blocks.json)
and a company's figures, each carried with the E-id of the fetch that produced it. It never reads a run, never fetches,
never decides an open term by itself: an open term resolves by the policy (§3.7) or by its set's own interim.

What it does (§3.7, stated once there; this file follows it):
  - parses MULTI-SET POLICY: `all` | `waterfall: a > b` | a nested line, to any depth, with `; thresholds: unit|separate|both`;
  - --check-policy: exit 2 on a line §3.7's six checks refuse, with the reason;
  - resolves every field for every lead (own value, own interim, a fill from a node below, or none) and prints it (--plan);
  - computes each test, a group fill once per supplying member, and combines: one set's tests by label precedence, the leads
    by the `all` rule (SPLIT·<ids> when classes differ), and DIFFERS·<set>:<block> for a lower set whose own result differs
    in class;
  - writes and reads `Policy at buy` (canonical form) and judges a lot under its own record;
  - resolves B6 for a failing lead (a group's two readings: the earlier sale) and B9 conduct (the union of prohibitions).

  - B7 by OQ 14a's entries (one per activity id of blocks.json's closed vocabulary: any_tie, producer, sole_purpose,
    primary_purpose, revenue_share, pooled_revenue_share, count, a stated permission; entity_scope, exceptions); B11, a published list held by
    reference, read from a snapshot the run fetched (never fetched here), dated and hashed, stale or missing -> hold;
  - overlays (`binding: overlay`, OVERLAYS:, §3.7): each judged alone after the screening status, which it never
    relabels; a fail or hold gives SPLIT·<screening ids, then the overlays not in the pass class>; with no screening set,
    the overlays combine as `all` and the header says no financial screen stands behind the result; a ranked ethical set
    is a leaf like any screening set and is never also applied as an overlay.

  - a layer (a package whose blocks.json says `extends`, `topic-rulings` on `dic-screen`): merged onto its parent's column
    (`dic-screen + topic-rulings`), deciding only the parent's open lines and the lines it leaves unclassified, never a
    threshold; each layered block is labelled the template's ruling in the lead's `layered` (merge_layer).

Not here yet (say so, never fake it): B5 amounts and disposal lines (step 4b's calculator); the tuned `+local` verdict
line; gpfg-ethics and the 14b packages (step 4b part 2); B8 only where a package carries `items` (the step-3 packages
carry their sets' own words).

Usage:
  evaluate.py --check-policy "<line>" --sets a,b,c [--overlays x,y] [--ranked e]   exit 0 or 2
  evaluate.py --plan --policy "<line>" --sets a,b,c [--root DIR]                    every lead, every field, its source
  evaluate.py --company FILE --policy "<line>" --sets a,b,c [--overlays x] [--ranked e] [--list FILE] [--today D]
              [--held] [--root DIR] [--removed FILE]                              the result, as JSON
  evaluate.py --summary "<line>" --sets a,b,c                                       the one-line summary
  evaluate.py --selftest                                                            tests/cases.json and every mutant
A pinned version central has removed (row 5d (iii), its default (a)): `--removed` (default catalog/removed.json, when
present) lists {set, version, removed, move_to}; the fork's own copy goes on working, and every verdict line under it reads
`version removed from central (<date>); move to <newer>`.
Mutants (selftest only): EVALUATE_MUTANT=<name>, or the selftest's loop over MUTANTS.
"""
import itertools
import json
import math
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MUTANT = os.environ.get('EVALUATE_MUTANT', '')

DISPLAY = {'dic-screen': 'DIC', 'fcna': 'FCNA', 'aaoifi-ss21': 'AAOIFI SS-21', 'psx-meezan': 'PSX–Meezan',
           'msci-islamic-m': 'MSCI Islamic M-Series', 'ftse-yasaar': 'FTSE–Yasaar', 'dfm-shares': 'DFM',
           'ftse-idealratings': 'FTSE IdealRatings', 'fr-idealratings': 'FR IdealRatings', 'sc-malaysia-sac': 'SC Malaysia SAC'}

# ---------------------------------------------------------------- labels
PREC = ['FAIL', 'N/A', 'ACTIVITY-UNRESOLVED', 'BORDERLINE', 'UNRATED', 'PASS']


def _base(lbl):
    return 'N/A' if lbl.startswith('N/A') else ('PASS' if lbl.startswith('PASS') else lbl)


def klass(lbl):
    b = _base(lbl)
    return 'pass' if b == 'PASS' else ('fail' if b == 'FAIL' else 'hold')


def first_label(labels):
    labels = list(labels)
    if not labels:
        return 'PASS'
    return min(labels, key=lambda l: PREC.index(_base(l)))


# ---------------------------------------------------------------- the policy grammar (§3.7)
ID = r'[a-z0-9]+(?:-[a-z0-9]+)*(?:\+local)?'
TOK = re.compile(r'\s*(waterfall\s*\(|waterfall\s*:|all\s*\(|all(?![a-z0-9+-])|' + ID + r'|[(),>])')


class PolicyError(Exception):
    pass


def tokenize(s):
    out, i = [], 0
    s = s.rstrip()
    while i < len(s):
        if s[i].isspace():
            i += 1
            continue
        m = TOK.match(s, i)
        if not m:
            raise PolicyError(f'(1) does not parse at {s[i:i + 12]!r}: an unknown word or character')
        out.append(re.sub(r'\s+', '', m.group(1)))   # spaces between tokens are ignored, inside a keyword too
        i = m.end()
    return out


def parse_policy(text):
    """-> (tree, thresholds). tree: ('leaf', id) | ('all', [nodes], bare?) | ('wf', [nodes], top?)."""
    body, thr = text, None
    m = re.search(r';\s*thresholds:\s*(\S*)\s*$', text)
    if m:
        body, thr = text[:m.start()], m.group(1)
        if thr not in ('unit', 'separate', 'both'):
            raise PolicyError(f'(1) `thresholds:` takes unit, separate or both, not {thr!r}')
    if ';' in body:
        raise PolicyError('(1) does not parse: only `; thresholds: <answer>` may follow the policy')
    toks = tokenize(body)
    if not toks:
        raise PolicyError('(1) an empty policy line')
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def take(t=None):
        x = peek()
        if x is None or (t and x != t):
            raise PolicyError(f'(1) does not parse: expected {t or "a set or a group"}, found {x!r}')
        pos[0] += 1
        return x

    def node():
        x = peek()
        if x == 'all(':
            take()
            kids = [node()]
            while peek() == ',':
                take(',')
                kids.append(node())
            if peek() == '>':
                raise PolicyError('(1) `>` inside all(...): an intersection lists its members with `,`')
            take(')')
            if len(kids) < 2:
                raise PolicyError('(4) a group needs two or more members: all(...) has one')
            return ('all', kids, False)
        if x == 'waterfall(':
            take()
            kids = [node()]
            while peek() == '>':
                take('>')
                kids.append(node())
            if peek() == ',':
                raise PolicyError('(1) `,` inside waterfall(...): a waterfall ranks with `>`')
            take(')')
            if len(kids) < 2:
                raise PolicyError('(4) a group needs two or more ranks: waterfall(...) has one')
            return ('wf', kids, False)
        if x and re.fullmatch(ID, x) and x not in ('all', 'waterfall'):
            take()
            return ('leaf', x)
        raise PolicyError(f'(1) does not parse: unexpected {x!r}')

    if toks[0] == 'all' and len(toks) == 1:
        return ('all', [], True), thr
    if toks[0] == 'waterfall:':
        take()
        kids = [node()]
        while peek() == '>':
            take('>')
            kids.append(node())
        if peek() is not None:
            raise PolicyError(f'(1) does not parse: {peek()!r} after the waterfall')
        if len(kids) < 2 and MUTANT != 'ranking-unchecked':
            raise PolicyError('(4) a top-level waterfall needs two or more ranks')
        return ('wf', kids, True), thr
    t = node()
    if peek() is not None:
        raise PolicyError(f'(1) does not parse: {peek()!r} after the policy')
    if t[0] == 'leaf':
        raise PolicyError('(1) a single set is not a policy: with one screening set no MULTI-SET POLICY line is written')
    return t, thr


def leaves(t):
    if t[0] == 'leaf':
        return [t[1]]
    return [x for k in t[1] for x in leaves(k)]


def expand_bare(t, sets):
    if t[0] == 'all' and t[2]:
        return ('all', [('leaf', s) for s in sets], True)
    return t


def check_policy(text, sets, overlays=(), ranked=()):
    """§3.7's validation: raise PolicyError with the check's number, or return (tree, thresholds)."""
    tree, thr = parse_policy(text)
    both = [s for s in ranked if s in overlays]
    if both and MUTANT != 'ranked-left-on-overlays':
        raise PolicyError(f'(2) {both[0]} is ranked in the policy and still on OVERLAYS: a ranked ethical set leaves OVERLAYS:')
    leafable = [s for s in sets if s not in overlays or (MUTANT == 'ranked-left-on-overlays' and s in ranked)] + \
        [r for r in ranked if r not in sets]
    if MUTANT == 'ranking-unchecked':
        return expand_bare(tree, leafable), thr
    if tree[0] == 'all' and tree[2]:
        return expand_bare(tree, leafable), thr

    def walk(t, depth, parent):
        if MUTANT == 'nested-ranking-unchecked' and depth > 1:
            return
        if t[0] == 'leaf':
            if t[1] in overlays and t[1] not in leafable:
                raise PolicyError(f'(2) {t[1]} is on OVERLAYS: an overlay is never a leaf of the policy')
            if t[1] not in leafable:
                raise PolicyError(f'(2) {t[1]} is not a screening set on SETS: (or an ethical set you ranked)')
            return
        if parent is not None and parent == t[0]:
            flat = flatten_same(tree)
            raise PolicyError(f'(5) a group directly inside one of its own kind means the flat form: write '
                              f'{canonical(flat) if flat[0] == "wf" else render(flat)}')
        for k in t[1]:
            walk(k, depth + 1, t[0])

    walk(tree, 0, None)
    ls = leaves(tree)
    for s in leafable:
        if ls.count(s) == 0:
            raise PolicyError(f'(3) {s} is on SETS: and missing from the policy')
        if ls.count(s) > 1:
            raise PolicyError(f'(3) {s} appears {ls.count(s)} times')
    if len(leafable) < 2 and tree[0] == 'wf':
        raise PolicyError('(6) a waterfall needs two or more screening sets')
    return tree, thr


def flatten_same(t):
    if t[0] == 'leaf':
        return t
    kids = []
    for k in t[1]:
        k = flatten_same(k)
        if k[0] == t[0]:
            kids.extend(k[1])
        else:
            kids.append(k)
    return (t[0], kids, t[2])


def render(t):
    if t[0] == 'leaf':
        return t[1]
    if t[0] == 'all':
        return 'all(' + ', '.join(render(k) for k in t[1]) + ')'
    return 'waterfall(' + ' > '.join(render(k) for k in t[1]) + ')'


def canonical(t, thr=None):
    if t[0] == 'wf':
        s = 'waterfall: ' + ' > '.join(render(k) for k in t[1])
    elif t[0] == 'all' and all(k[0] == 'leaf' for k in t[1]):
        s = 'all'
    else:
        s = render(t)
    return s + (f'; thresholds: {thr}' if thr else '')


def tree_key(t):
    """Two policies are the same when their trees are: an intersection's members as a set, a waterfall's ranks in order."""
    if t[0] == 'leaf':
        return t[1]
    if t[0] == 'all':
        return ('all', tuple(sorted(map(repr, (tree_key(k) for k in t[1])))))
    return ('wf', tuple(tree_key(k) for k in t[1]))


def splice(t):
    """The at-buy-nesting-dropped mutant: a group's members written as consecutive ranks."""
    return ('wf', [('leaf', s) for s in leaves(t)], True)


def policy_at_buy(tree, thr=None, overlays=(), n_screening=2):
    if n_screening == 0:
        s = 'none'
    elif n_screening == 1:
        s = 'single'
    else:
        if MUTANT == 'at-buy-nesting-dropped' and tree[0] != 'leaf' and any(k[0] != 'leaf' for k in tree[1]):
            tree = splice(tree)
        s = canonical(tree)
    if thr:
        s += f'; thresholds: {thr}'
    if overlays:
        s += '; overlays: ' + ', '.join(overlays)
    return s


def parse_policy_at_buy(text, sets_at_buy):
    m = re.fullmatch(r'(.*?)(?:; overlays: (' + ID + r'(?:, ' + ID + r')*))?', text.strip())
    head, ov = m.group(1), (m.group(2).split(', ') if m.group(2) else [])
    thr = None
    mt = re.search(r'; thresholds: (unit|separate|both)$', head)
    if mt:
        head, thr = head[:mt.start()], mt.group(1)
    if head in ('single', 'none'):
        return head, thr, ov
    if ';' in head:
        raise PolicyError(f'(1) Policy at buy does not parse: {text!r} (the production is "; thresholds: " and "; overlays: ")')
    tree, _ = check_policy(head, sets_at_buy, ov)
    return tree, thr, ov


# ---------------------------------------------------------------- the one-line summary (§3.7)
def _join_and(xs, oxford):
    if len(xs) == 1:
        return xs[0]
    return ', '.join(xs[:-1]) + (', and ' if oxford else ' and ') + xs[-1]


def phrase(t, name):
    if t[0] == 'leaf':
        return name(t[1])
    kids = t[1]
    if t[0] == 'all':
        if all(k[0] == 'leaf' for k in kids):
            return _join_and([name(k[1]) for k in kids], False) + ', each on its own'
        return _join_and([phrase(k, name) + (' on its own' if k[0] == 'leaf' else '') for k in kids], True)
    # a waterfall inside an intersection
    s = phrase(kids[0], name)
    for k in kids[1:]:
        s += f', with {phrase(k, name)} filling in only where {phrase(kids[0], name)} has no rule or leaves a term undefined'
    return s


def summary_line(tree, sets, name=lambda s: DISPLAY.get(s, s)):
    tree = expand_bare(tree, sets)
    if tree[0] != 'wf' or not tree[2]:
        return 'A company must pass ' + phrase(tree, name) + '.'
    r = tree[1]
    s = phrase(r[0], name)
    for i, k in enumerate(r[1:], 1):
        verb = 'fill' if k[0] != 'leaf' else 'fills'
        if i == 1:
            if r[0][0] == 'leaf':
                s += f'; {phrase(k, name)} {verb} in only where {phrase(r[0], name)} has no rule, or leaves a term undefined'
            else:
                w = 'neither' if len(r[0][1]) == 2 else 'none'
                s += f'; {phrase(k, name)} {verb} in only where {w} has a rule, or where one leaves a term undefined'
        else:
            w = 'neither' if i == 2 else 'none'
            s += f'; {phrase(k, name)} {verb} in only where {w} of those above has a value (no rule, or a term left undefined)'
    return 'A company must pass ' + s + '.'


# ---------------------------------------------------------------- packages -> field states
RATIO_FIELDS = ['numerator', 'open_lines', 'denominator', 'windows', 'comparator', 'threshold', 'entry_threshold',
                'exit_threshold']
B3_FIELDS = ['numerator', 'open_lines', 'denominator', 'comparator', 'threshold']
B6_FIELDS = ['buffer', 'sale_timing', 'drift_owes', 'at_purchase']
TESTED = ['B1', 'B2', 'B3', 'B4', 'B7', 'B8', 'B10', 'B11']
OWES = ['nothing', 'impermissible_portion', 'all_realised_profit']   # B6's amounts, smallest first


UNCLEAR = 'unclear'                                        # `main_activity` when the filing does not say which line of business is the main one


def main_of(co):
    m = co.get('main_activity')
    return m if isinstance(m, list) else [m]


def interim_rule(text):
    """The interims the engine applies mechanically. Anything else is `unapplied`: the verdict resting on it is BORDERLINE
    (§C5, §C2.5: hold, never add), never a dropped test. Only an interim that says `unscreened` (§C5's default for a term
    with no interim, and a set's own "unscreened on that axis") drops the test, and the axis is then listed, never hidden."""
    t = (text or '').lower()
    if 'candidate window' in t:
        return 'candidates'
    if 'both readings' in t or 'each reading' in t:
        return 'both_readings'
    if t.startswith('counted'):
        return 'counted'
    if not t or 'unscreened' in t:
        return 'unscreened'
    return 'unapplied'


class F:
    """One field of one set: state V (a value), O (a term with no value), A (absent, `—`)."""
    __slots__ = ('state', 'value', 'interim', 'term', 'not_sourced', 'raw')

    def __init__(self, state, value=None, interim=None, term=None, not_sourced=False, raw=None):
        self.state, self.value, self.interim, self.term, self.not_sourced = state, value, interim, term, not_sourced
        self.raw = raw


A_ = F('A')


class CSet:
    def __init__(self, sid, version, display, values, path=None, meta=None):
        self.id, self.version, self.display, self.path = sid, version, display, path
        self.meta = meta or {}
        self.values = {v['block']: v for v in values}
        self.f = {}
        self.quals = {}
        for b, v in self.values.items():
            self._load(b, v)
            self._qualify(b, v)
        # an interim that reads "as B1" is B1's interim for the same field
        for (b, f), x in list(self.f.items()):
            m = re.match(r'\s*as (B\d+)\b', x.raw or '')
            if x.state == 'O' and m and (m.group(1), f) in self.f:
                x.interim = self.f[(m.group(1), f)].interim

    def get(self, b, f):
        if MUTANT == 'b4b-one-field' and b == 'B4' and f in ('b4b_comparator', 'b4b_formula'):
            c, fo = self.f.get(('B4', 'b4b_comparator'), A_), self.f.get(('B4', 'b4b_formula'), A_)
            if c.state == 'V' and fo.state == 'V':
                return c if f == 'b4b_comparator' else fo
            if 'O' in (c.state, fo.state) or (c.state == 'V') != (fo.state == 'V'):
                st = 'O' if (c.state != 'A' or fo.state != 'A') else 'A'
                return F(st, None, fo.interim or c.interim or 'unscreened', fo.term or c.term)
            return A_
        return self.f.get((b, f), A_)

    def block_state(self, b):
        return (self.values.get(b) or {}).get('status', 'absent')

    def _load(self, b, v):
        st = v.get('status', 'absent')
        if st == 'absent':
            return
        if st == 'not_sourced':
            self.f[(b, '*')] = F('O', None, 'unscreened', 'N/A·NOT SOURCED', True)
            return
        opens = {o.get('field'): o for o in v.get('open_terms') or [] if isinstance(o, dict)}

        def put(f, key=None, value=None, present=None):
            key = key or f
            stated = key in v and v[key] is not None and v[key] != []
            if key in opens and not stated:
                # O is a term with no value; an open term beside a stated value qualifies a sub-case and the value stands
                o = opens[key]
                self.f[(b, f)] = F('O', None, interim_rule(o.get('interim')), o.get('term_id'), raw=o.get('interim'))
            elif present if present is not None else stated:
                self.f[(b, f)] = F('V', v[key] if value is None else value)

        if b in ('B1', 'B2', 'B10', 'B3'):
            put('numerator', 'numerator_lines')
            ol = v.get('open_lines')
            if isinstance(ol, dict):
                self.f[(b, 'open_lines')] = F('O', ol.get('lines', []), interim_rule(ol.get('interim')), ol.get('term_id'))
                if interim_rule(ol.get('interim')) in ('unscreened', 'unapplied'):
                    # lines the standard names that the engine does not count: the numerator is short of them (fail closed)
                    self.quals.setdefault(b, []).append((ol.get('term_id') or 'open', interim_rule(ol.get('interim')), 'open_lines', True))
            elif 'numerator_lines' in v:
                self.f[(b, 'open_lines')] = F('V', [])
            put('denominator')
            if b != 'B3':
                if 'windows' in opens:
                    o = opens['windows']
                    self.f[(b, 'windows')] = F('O', None, interim_rule(o.get('interim')), o.get('term_id'), raw=o.get('interim'))
                elif 'windows' in v:
                    # an empty window list with no open term: one measurement, at the statement date
                    w = v['windows'] or ['spot']
                    self.f[(b, 'windows')] = F('V', (w, v.get('window_rule', 'single')))
            put('comparator')
            put('threshold')
            put('entry_threshold')
            put('exit_threshold')
        elif b == 'B4':
            put('comparator')
            put('threshold')
            put('basis')        # `liquid`: the floor is read on the liquid share, 1 - non-liquid ÷ total assets (SECLK-Q1's interim)
            put('denominator')  # total assets (book), or market_value_plus_liabilities (dic-screen-plain)
            bb = v.get('b4b')
            if isinstance(bb, dict):
                if bb.get('comparator'):
                    self.f[(b, 'b4b_comparator')] = F('V', bb['comparator'])
                fo = bb.get('formula')
                if isinstance(fo, dict) and fo.get('term_id'):
                    self.f[(b, 'b4b_formula')] = F('O', None, interim_rule(fo.get('interim')), fo.get('term_id'))
                elif fo:
                    self.f[(b, 'b4b_formula')] = F('V', fo)
        elif b == 'B6':
            for f in B6_FIELDS:
                if f in opens:
                    put(f)
                elif v.get(f) not in (None, ''):
                    self.f[(b, f)] = F('V', v[f])
                elif st == 'open' and v.get('term_id') and f == 'sale_timing':
                    self.f[(b, f)] = F('O', None, 'unscreened', v.get('term_id'))
        elif b == 'B11':
            if st == 'open':
                self.f[(b, 'list')] = F('O', None, interim_rule(v.get('interim')), v.get('term_id'))
            else:
                self.f[(b, 'list')] = F('V', v)
        elif b in ('B7', 'B8', 'B9'):
            key = {'B7': 'entries', 'B8': 'items', 'B9': 'conduct'}[b]
            for k, e in (v.get(key) or {}).items():
                es = e.get('status', 'defined')
                if es == 'open':
                    # a B7 entry keeps its stated test beside the open word, so an interim of both readings can run
                    self.f[(b, k)] = F('O', e if b == 'B7' else None, interim_rule(e.get('interim')), e.get('term_id'))
                elif es == 'not_sourced':
                    self.f[(b, k)] = F('O', None, 'unscreened', 'N/A·NOT SOURCED', True)
                elif es == 'defined':
                    self.f[(b, k)] = F('V', e)

    def _qualify(self, b, v):
        """An open term whose field the block also states (or whose field the loader does not read, such as B7's `sectors`)
        qualifies the test (§C5): its interim says `unscreened` (the test cannot read PASS; the axis is listed) or is one the
        engine does not apply (`unapplied`, listed). An interim that applies the stated value literally (DIC-Q2) is no qualifier."""
        if v.get('status', 'absent') in ('absent', 'not_sourced') or MUTANT == 'open-beside-stated-ignored' and b != 'B7' \
                or MUTANT == 'b7-open-sector-ignored' and b == 'B7':
            return
        if v.get('no_id') and MUTANT != 'b7-no-id-silent':
            # what the set names and no activity id covers: listed, and B7 cannot read PASS
            self.quals.setdefault(b, []).append((f'no activity id for {"; ".join(v["no_id"])}', 'unscreened', 'no_id', False))
        for o in v.get('open_terms') or []:
            if not isinstance(o, dict):
                continue
            fld = o.get('field')
            key = {'numerator_lines': 'numerator'}.get(fld, fld)
            x = self.f.get((b, key))
            if x is not None and x.state == 'O':
                continue    # the field itself is open: handled as a term with no value
            rule = interim_rule(o.get('interim'))
            if rule not in ('unscreened', 'unapplied') or 'literally' in (o.get('interim') or '').lower():
                continue
            self.quals.setdefault(b, []).append((o.get('term_id') or 'open', rule, key, x is not None))

    def state(self, b, f):
        x = self.get(b, f)
        if x is A_ and (b, '*') in self.f:
            return self.f[(b, '*')]
        return x


def load_set(d):
    d = Path(d)
    j = json.loads((d / 'blocks.json').read_text())
    sid, ver = j['set'].split('@')
    meta = {k: j[k] for k in ('binding', 'authority', 'framework', 'values_kind') if k in j}
    mf = d.parent.parent / 'manifest.json' if not (d / 'manifest.json').exists() else d / 'manifest.json'
    if mf.exists():
        c = (json.loads(mf.read_text()).get('criteria') or {})
        for k in ('binding', 'authority', 'framework'):
            meta.setdefault(k, c.get(k))
    if j.get('extends') and not sid.endswith('+local'):   # `<id>+local` is an operator's own edition, whole (scripts/tune_set.py)
        # a layer (topic-rulings on dic-screen, DESIGN.md §3.6): several values per block, one per ruling, merged onto its
        # parent by layer_sets; it is never a lead of its own
        meta.update(extends=j['extends'], layer_values=j['values'], authority=j.get('authority', meta.get('authority')))
        return CSet(sid, ver, j.get('display') or DISPLAY.get(sid, sid), [], d, meta)
    return CSet(sid, ver, j.get('display') or DISPLAY.get(sid, sid), j['values'], d, meta)


LAYER_REFUSED = ('threshold', 'comparator', 'denominator', 'windows', 'window_rule', 'entry_threshold', 'exit_threshold')


def merge_layer(parent, layer):
    """-> a CSet with the parent's id whose open lines and unclassified lines the layer decides (DESIGN.md §3.6; design/
    criteria-detail.md §6). A layer value either `fills` one of the parent's open terms (its open_lines: counted lines join
    the numerator, not_counted lines leave it) or classifies lines the parent's block neither counts, excludes nor holds
    open. It never changes a threshold, a comparator, a denominator or a window the parent states: a value that carries one
    is refused. The column reads `<parent> + <layer>`, and each layered field is labelled the template's ruling."""
    import copy
    ext = layer.meta.get('extends', '')
    if ext != f'{parent.id}@{parent.version}':
        raise PolicyError(f'(2) {layer.id} extends {ext}, not {parent.id}@{parent.version}: a layer is pinned to one edition')
    vals = copy.deepcopy(parent.values)
    layered = {}
    for v in layer.meta.get('layer_values') or []:
        b = v.get('block')
        bad = [k for k in LAYER_REFUSED if k in v]
        if bad and MUTANT != 'layer-moves-threshold':
            raise PolicyError(f'(2) {layer.id} {b}: a layer never sets {", ".join(bad)} (a threshold the set\'s text states)')
        pv = vals.get(b)
        rul = (v.get('decided_by') or {}).get('ruling') or ', '.join(v.get('rulings') or [])
        counted, nc = list(v.get('counted') or []), list(v.get('not_counted') or [])
        if MUTANT == 'layer-fills-wrong-way':
            counted, nc = nc, counted
        if pv is not None and v.get('fills') and not (counted or nc):
            # a fill with no lines decides an open term in words (B8's DIC-Q5): the term closes, its answer replaces the interim
            ots = [t for t in pv.get('open_terms') or [] if isinstance(t, dict)]
            hit = [t for t in ots if t.get('term_id') == v['fills']]
            if not hit and not (pv.get('status') == 'open' and pv.get('term_id') == v['fills']):
                raise PolicyError(f'(2) {layer.id} {b} fills {v["fills"]}, which {parent.id} does not hold open on {b}')
            if MUTANT != 'layer-fill-ignored':
                pv['open_terms'] = [t for t in ots if t.get('term_id') != v['fills']]
                if not pv['open_terms']:
                    pv.pop('open_terms')
                pv.setdefault('decided_terms', {})[v['fills']] = {'decision': v.get('decision', ''), 'by': f'{layer.id}@{layer.version}'}
            layered.setdefault(b, []).append(f'{layer.id}@{layer.version} (the template\'s ruling): {rul}, fills {v["fills"]}: '
                                             f'{v.get("decision", "")}')
            continue
        if pv is None or not (counted or nc):
            layered.setdefault(b, []).append(f'{layer.id}@{layer.version} (the template\'s ruling): {rul}')
            continue
        for k in LAYER_REFUSED:
            if k in v and MUTANT == 'layer-moves-threshold':
                pv[k] = v[k]
        num = list(pv.get('numerator_lines') or [])
        exc = list(pv.get('excluded_lines') or [])
        ol = pv.get('open_lines') if isinstance(pv.get('open_lines'), dict) else None
        if v.get('fills'):
            if not ol or ol.get('term_id') != v['fills']:
                raise PolicyError(f'(2) {layer.id} {b} fills {v["fills"]}, which {parent.id} does not hold open on {b}')
            stray = [x for x in counted + nc if x not in ol.get('lines', [])]
            if stray:
                raise PolicyError(f'(2) {layer.id} {b}: {", ".join(stray)} not among {v["fills"]}\'s open lines')
            left = [x for x in ol['lines'] if x not in counted + nc]
            if left:
                ol['lines'] = left
            else:
                pv.pop('open_lines')
        else:
            held = set(num) | set(exc) | set((ol or {}).get('lines', []))
            stated = [x for x in counted + nc if x in held]
            if stated:
                raise PolicyError(f'(2) {layer.id} {b}: {", ".join(stated)} already classified by {parent.id}; a layer '
                                  'decides only what the parent leaves open')
        if MUTANT == 'layer-overwrites-parent':
            num = []
        pv['numerator_lines'] = num + [x for x in counted if x not in num]
        if nc or exc:
            pv['excluded_lines'] = exc + [x for x in nc if x not in exc]
        what = f'fills {v["fills"]}' if v.get('fills') else 'classifies'
        layered.setdefault(b, []).append(f'{layer.id}@{layer.version} (the template\'s ruling): {rul}, {what}: counted '
                                         f'{", ".join(counted) or "none"}; not counted {", ".join(nc) or "none"}')
    meta = dict(parent.meta, layers=[f'{layer.id}@{layer.version}'], layered=layered)
    return CSet(parent.id, parent.version, f'{parent.display} + {layer.id}', list(vals.values()), parent.path, meta)


def layer_sets(sets):
    """Merge every layer on the list onto its parent, which must be on the list too; the layer leaves the list."""
    if MUTANT == 'layer-ignored':
        return {k: s for k, s in sets.items() if not s.meta.get('extends')}
    out = dict(sets)
    for sid, s in sets.items():
        ext = s.meta.get('extends')
        if not ext:
            continue
        pid = ext.split('@')[0]
        if pid not in out:
            raise PolicyError(f'(2) {sid} extends {ext}, which is not on SETS: a layer is never applied alone')
        out[pid] = merge_layer(out[pid], s)
        del out[sid]
    return out


def find_sets(root, ids):
    out = {}
    for sid in ids:
        base = Path(root) / sid
        vs = sorted((p for p in base.iterdir() if (p / 'blocks.json').exists()), key=lambda p: [int(x) for x in p.name.split('.')]) \
            if base.exists() else []
        if not vs:
            raise SystemExit(f'evaluate.py: no package for {sid} under {root}')
        out[sid] = load_set(vs[-1])
    return layer_sets(out)


# ---------------------------------------------------------------- resolution (§3.7 "How any policy is evaluated")
class Ev:
    def __init__(self, sets, tree, thr='unit', held=False, blocks=None, overlays=None, lists=None, today=None, ranked=(),
                 removed=None):
        self.unscreened = []
        self.unapplied = []
        self.bad = {}                          # what `readable` could not read in the record being run
        self.removed = dict(removed or {})     # {'<set>@<version>': (date, move_to)}: 5d (iii)
        self.overlays = dict(overlays or {})
        self.lists, self.today, self.ranked = lists or {}, today, tuple(ranked)
        if MUTANT == 'ranked-left-on-overlays':
            for r in self.ranked:
                if r in sets:
                    self.overlays.setdefault(r, sets[r])
        self.sets, self.tree, self.thr, self.held = sets, tree, (thr or 'unit'), held
        self.blocks = blocks or TESTED
        if MUTANT == 'thresholds-ignored':
            self.thr = 'unit'
        if MUTANT == 'nested-group-flattened' and tree[0] == 'wf':
            self.tree = splice(tree)

    # ---- node predicates
    def st(self, sid, b, f):
        return self.sets[sid].state(b, f).state

    def has_value(self, n, b, f):
        if n[0] == 'leaf':
            return self.st(n[1], b, f) == 'V'
        if MUTANT == 'group-needs-all' and n[0] == 'all':
            return all(self.has_value(k, b, f) for k in n[1])
        return any(self.has_value(k, b, f) for k in n[1])

    def states(self, n, b, f):
        if n[0] == 'leaf':
            return self.st(n[1], b, f) in ('V', 'O')
        if MUTANT == 'group-needs-all' and n[0] == 'all':
            return all(self.states(k, b, f) for k in n[1])
        return any(self.states(k, b, f) for k in n[1])

    # ---- leads
    def leads(self, n=None, below=()):
        n = self.tree if n is None else n
        if n[0] == 'leaf':
            return [(n[1], list(below))]
        if n[0] == 'all':
            return [x for k in n[1] for x in self.leads(k, below)]
        return self.leads(n[1][0], list(n[1][1:]) + list(below))

    # ---- one field
    def resolve(self, n, below, b, f, b6=False, in_spoken=False):
        """-> {lead: [alternative]}; an alternative is (group_key, member, set, kind), kind own|interim."""
        if n[0] == 'leaf':
            return {n[1]: self.resolve_leaf(n[1], below, b, f, b6, in_spoken)}
        if n[0] == 'all':
            hv = self.has_value(n, b, f)
            out = {}
            for k in n[1]:
                if hv and not b6 and not self.states(k, b, f) and MUTANT != 'group-absent-filled':
                    for lead, _ in self.leads(k):
                        out[lead] = []
                else:
                    out.update(self.resolve(k, below, b, f, b6, hv and not b6))
            return out
        return self.resolve(n[1][0], list(n[1][1:]) + list(below), b, f, b6, in_spoken)

    def resolve_leaf(self, sid, below, b, f, b6=False, in_spoken=False):
        s = self.st(sid, b, f)
        x = self.sets[sid].state(b, f)
        if s == 'V':
            return [(None, None, sid, 'own')]
        if s == 'O':
            kept = MUTANT == 'waterfall-open-term-kept' or (MUTANT == 'group-open-kept' and in_spoken) or \
                (MUTANT == 'waterfall-not-sourced-kept' and x.not_sourced)
            if not kept:
                for i, n in enumerate(below):
                    if self.has_value(n, b, f):
                        return self.fill(n, below[i + 1:], b, f, b6)
            return [(None, None, sid, 'interim')]
        if MUTANT == 'waterfall-no-fallthrough':
            return []
        for i, n in enumerate(below):
            if self.has_value(n, b, f):
                return self.fill(n, below[i + 1:], b, f, b6)
        for i, n in enumerate(below):
            if self.states(n, b, f):
                return self.fill(n, below[i + 1:], b, f, b6)
        return []

    def fill(self, n, rest, b, f, b6):
        r = self.resolve(n, rest, b, f, b6)
        if n[0] == 'leaf':
            return r[n[1]]
        key = render(n)
        out = []
        for member, alts in r.items():
            for a in alts:
                out.append(a if a[0] is not None else (key, member, a[2], a[3]))
        if MUTANT == 'lower-group-one-member' and out:
            first = out[0][1]
            out = [a for a in out if a[1] == first]
        return out

    # ---- every field, for --plan
    def plan(self, blocks=TESTED):
        out = []
        for lead, below in self.leads():
            for b in blocks:
                for f in self.fields(b):
                    alts = self.src(lead, below, b, f)
                    out.append((lead, b, f, describe(lead, alts)))
        return out

    def fields(self, b):
        if b in ('B1', 'B2', 'B10'):
            return RATIO_FIELDS
        if b == 'B3':
            return B3_FIELDS
        if b == 'B4':
            return ['comparator', 'threshold', 'basis', 'b4b_comparator', 'b4b_formula']
        if b == 'B6':
            return B6_FIELDS
        keys = set()
        for s in self.sets.values():
            keys |= {k for (bb, k) in s.f if bb == b and k != '*'}
        return sorted(keys)

    def src(self, lead, below, b, f, b6=False):
        """The sources for one lead, one field, read off the whole tree (so the group-has-spoken clause applies)."""
        if MUTANT == 'waterfall-block-unit' and f not in ('entry_threshold', 'exit_threshold'):
            return self.block_unit(lead, below, b, f)
        return self.resolve(self.tree, [], b, f, b6).get(lead, [])

    def block_unit(self, lead, below, b, f):
        s = self.sets[lead]
        own_fields = [k for (bb, k) in s.f if bb == b]
        has_open = any(s.f[(b, k)].state == 'O' for k in own_fields) or s.block_state(b) in ('absent', 'not_sourced')
        if has_open:
            for n in below:
                for sid in leaves(n):
                    if self.sets[sid].block_state(b) == 'defined':
                        st = self.st(sid, b, f)
                        return [(None, None, sid, 'own' if st == 'V' else 'interim')] if st != 'A' else []
        st = self.st(lead, b, f)
        return [] if st == 'A' else [(None, None, lead, 'own' if st == 'V' else 'interim')]

    # ---- tests
    def tests_of(self, b):
        if b in ('B1', 'B2', 'B10', 'B3'):
            return [('ratio', self.fields(b))]
        if b == 'B4':
            return [('floor', ['comparator', 'threshold', 'basis']), ('b4b', ['b4b_comparator', 'b4b_formula'])]
        return [(k, [k]) for k in self.fields(b)]

    def lead_test(self, lead, below, b, tname, fields, co):
        """Every computation of one test for one lead: [(label, carrier, detail, signature)]."""
        alts = {f: self.src(lead, below, b, f) for f in fields}
        if b in ('B1', 'B2', 'B10') and self.thr == 'unit':
            alts['entry_threshold'] = alts['exit_threshold'] = [a for a in alts['threshold']]
        groups = []
        for f, al in alts.items():
            for a in al:
                if a[0] is not None and a[0] not in [g for g, _ in groups]:
                    groups.append((a[0], sorted({x[1] for x in al if x[0] == a[0]})))
        results = []
        combos = itertools.product(*[m for _, m in groups]) if groups else [()]
        for combo in combos:
            pick = dict(zip([g for g, _ in groups], combo))
            vals = {}
            for f, al in alts.items():
                ch = [a for a in al if a[0] is None or pick.get(a[0]) == a[1]]
                vals[f] = ch[0] if ch else None
            r = self.compute(b, tname, vals, co, lead)
            if r is None:
                continue
            label, detail = r[0], r[1]
            member = next((pick[g] for g in pick), None)
            states_it = any(self.st(lead, b, f) in ('V', 'O') for f in fields)
            # the set whose test carries the label: the failing check's own set where the compute names one
            supplier = r[2] if len(r) > 2 and r[2] else next((v[2] for v in vals.values() if v), lead)
            carrier = member if member else (lead if states_it else supplier)
            split_id = lead if states_it else (member or supplier)
            if MUTANT == 'split-names-lead':
                split_id = lead
            sig = tuple(sorted((f, v[2], v[3]) for f, v in vals.items() if v))
            results.append((label, carrier, split_id, detail, sig))
        return results

    def block_quals(self, lead, below, b):
        """The qualifiers of the sets that can speak for block b under this lead: [(set, term, rule, field, loaded)].
        Each is listed (unscreened or unapplied) here, once; `qualified` says whether a test is one it touches."""
        out = []
        sids = [lead]

        def walk(n):
            if isinstance(n, tuple) and n and n[0] == 'leaf':
                sids.append(n[1])
            elif isinstance(n, (tuple, list)):
                for k in (n[1] if n and n[0] in ('all', 'wf') else n):
                    walk(k)
            elif isinstance(n, str) and n != lead:
                sids.append(n)
        walk(list(below))
        sids = [x for i, x in enumerate(sids) if x in self.sets and x not in sids[:i]]
        for sid in sids:
            for term, rule, key, loaded in self.sets[sid].quals.get(b, []):
                if not loaded and sid != lead and self.sets[lead].block_state(b) == 'defined':
                    continue
                out.append((sid, term, rule, key, loaded))
                msg = f'{b} {key} ({sid}: {term}, {"unscreened on that axis" if rule == "unscreened" else "interim not applied by the engine"})'
                (self.unscreened if rule == 'unscreened' else self.unapplied).append(msg)
        return out

    def qualified(self, qs, rs, fields):
        """True when a result that would read PASS rests on a field an `unscreened` open term qualifies."""
        sig = {(f, sid) for r in rs for f, sid, _ in r[4]}
        for sid, term, rule, key, loaded in qs:
            if rule != 'unscreened':
                continue
            if not loaded or (key in fields and (key, sid) in sig) or (key == 'numerator' and ('numerator', sid) in sig):
                return True
        return False

    def numerator_held(self, qs, rs, fields):
        """True when a result that would read PASS rests on a numerator that holds a term the engine does not screen: an
        `open_lines` entry whose interim is `unscreened` or `unapplied`, or a numerator open term that says `unscreened`.
        Such a PASS reads BORDERLINE (fail closed); a FAIL never moves."""
        if MUTANT == 'numerator-open-passes':
            return False
        sig = {(f, sid) for r in rs for f, sid, _ in r[4]}
        for sid, term, rule, key, loaded in qs:
            if key == 'open_lines' and ('open_lines', sid) in sig:
                return True
            if key == 'numerator' and (rule == 'unscreened' or (rule == 'unapplied' and MUTANT != 'numerator-unapplied-passes')) and ('numerator', sid) in sig:
                return True
        return False

    def own_test(self, sid, b, tname, fields, co):
        vals = {}
        for f in fields:
            x = self.sets[sid].state(b, f)
            vals[f] = None if x.state == 'A' else (None, None, sid, 'own' if x.state == 'V' else 'interim')
        if b in ('B1', 'B2', 'B10') and self.thr == 'unit':
            vals['entry_threshold'] = vals['exit_threshold'] = vals.get('threshold')
        r = self.compute(b, tname, vals, co, sid, own=True)
        if r is None:
            return None
        return r[0], r[1], tuple(sorted((f, v[2], v[3]) for f, v in vals.items() if v))

    # ---- the arithmetic
    def val(self, a, b, f):
        if a is None:
            return None, None
        x = self.sets[a[2]].state(b, f)
        return (x.value, None) if a[3] == 'own' else (x.value, x.interim)

    def compute(self, b, tname, vals, co, lead, own=False):
        if b in ('B1', 'B2', 'B10', 'B3'):
            return self.read_ratio(b, vals, co)
        if b == 'B4':
            g = self.open_gap(b, vals, ['comparator', 'threshold'] if tname == 'floor' else ['b4b_comparator'])
            if g == 'drop':
                return None
            if g:
                return g
        if b == 'B4' and tname == 'floor':
            c, _ = self.val(vals['comparator'], b, 'comparator')
            t, _ = self.val(vals['threshold'], b, 'threshold')
            if not c or t is None:
                return None
            ta, nl = co.get('total_assets'), co.get('non_liquid')
            if ta is None or nl is None:
                return 'N/A·NOTFOUND', 'B4: non-liquid or total assets not in the filing'
            # the denominator, like the basis, belongs to the set that supplies the threshold
            if self.val(vals['threshold'], b, 'denominator')[0] == 'market_value_plus_liabilities' and MUTANT != 'b4-market-read-as-book':
                return self.floor_at_market(vals, co, c, t)
            if (ta <= 0 or not 0 <= nl <= ta) and MUTANT != 'b4-book-over-total-passes':
                return 'N/A·NOTFOUND', f'B4: non-liquid {nl} of total assets {ta}: not a base'
            r = nl / ta
            kind = 'non-liquid'
            # the basis belongs to the set that supplies the threshold: a floor never reads another set's basis (a waterfall's fill)
            bv = vals.get('basis') if MUTANT == 'b4-basis-leaks' else vals['threshold']
            if bv and self.val(bv, b, 'basis')[0] == 'liquid':
                r, kind = 1 - r, 'liquid'
            ok = cmp(r, c, t)
            src = vals['threshold'][2]
            return ('PASS' if ok else 'FAIL'), f'B4: {pct(r, t)} {kind} {c} {pct(t)} → {"PASS" if ok else "FAIL"} ({src})'
        if b == 'B4':
            c, _ = self.val(vals['b4b_comparator'], b, 'b4b_comparator')
            fo, fi = self.val(vals['b4b_formula'], b, 'b4b_formula')
            if not c:
                return None
            if vals['b4b_formula'] is None:
                return None
            if fi == 'unscreened':
                self.unscreened.append(f'B4b formula ({vals["b4b_formula"][2]}: unscreened on that axis)')
                return None
            if fi == 'unapplied':
                return 'BORDERLINE', 'B4b: the formula is open and its interim is not one the engine applies', vals['b4b_formula'][2]
            readings = nla_readings(co, fo, fi)
            if readings is None:
                return 'N/A·NOTFOUND', 'B4b: total assets, non-liquid assets or liabilities not in this run'
            price = co.get('price')
            sh = co.get('shares')
            if price is None or not sh:
                return 'N/A·NOTFOUND', 'B4b: price or share count not in this run'
            res = [cmp(price, c, x / sh) for x in readings]
            lab = 'PASS' if all(res) else ('FAIL' if not any(res) else 'BORDERLINE')
            return lab, f'B4b: price {price:.2f} {c} net liquid assets per share {", ".join(f"{x / sh:.2f}" for x in readings)} → {lab} ({vals["b4b_comparator"][2]})'
        # B7 / B8 entries (B9 is conduct, never a status)
        e = vals[tname]
        if e is None:
            return None
        v, interim = self.val(e, b, tname)
        if b == 'B7' and interim == 'both_readings' and v:
            return self.b7(tname, v, co, e[2], readings=True)
        if interim is not None:
            if interim == 'unscreened':
                self.unscreened.append(f'{b} {tname} ({e[2]}: unscreened on that axis)')
                return None
            return 'ACTIVITY-UNRESOLVED', f'{b} {tname}: open ({e[2]}), its interim not one the engine applies', e[2]
        rule = v.get('rule')
        if b == 'B7':
            return self.b7(tname, v, co, e[2])
        if b == 'B11':
            return self.b11(v, co, e[2])
        if b == 'B8':
            if rule == 'fail_if' and (co.get('flags') or {}).get(v.get('flag')):
                return 'FAIL', f'B8: {v.get("flag")} → FAIL ({e[2]})'
            return 'PASS', f'B8: {tname} ({e[2]})'
        return None

    # ---- B7 (OQ 14a) and B11
    def mark(self, sid):
        a = self.sets[sid].meta.get('authority') if sid in self.sets else None
        return f'{sid}, your rule' if a == 'user' else sid

    def b7(self, act, e, co, sid, readings=False):
        """`b7_read`, and a hold in place of any result but a FAIL where the test rests on a value that cannot be read: a
        `main_activity` that is no reading, or `lines` the vocabulary lacks. The line names the value and what is wanted."""
        r = self.b7_read(act, e, co, sid, readings)
        if not r or r[0] == 'FAIL':
            return r
        t = e.get('test') or ('permitted' if e.get('rule') == 'permitted' else 'primary_purpose')
        why = []
        if t in ('any_tie', 'producer', 'primary_purpose', 'sole_purpose') and MUTANT != 'main-activity-any-word':
            why = [f'main_activity {m!r} is not a reading: write "other", "unclear" or an activity id of criteria/blocks.json'
                   for m in odd_main(co)]
        revenue = any(str(x).startswith('rev') for x in unknown_lines(co))
        if t in ('revenue_share', 'pooled_revenue_share') or t in ('primary_purpose', 'sole_purpose') and revenue:
            why += self.line_problems(co)
        if not why:
            return r
        name = (REG_ACTS.get(act) or {}).get('short', act)
        return 'ACTIVITY-UNRESOLVED', f'B7: {name}: {"; ".join(why)} ({self.mark(sid)}); hold, never add', sid

    def line_problems(self, co):
        """What is wrong with the record's `lines` as a whole: each name the vocabulary lacks, or a value that is no object."""
        out = [f'lines.{x} is not a line name of criteria/blocks.json: write the amount under the name listed there (unread, never zero)'
               for x in unknown_lines(co)] if MUTANT != 'unknown-line-dropped' else []
        return out + ([self.bad['lines']] if 'lines' in self.bad else [])

    def b7_read(self, act, e, co, sid, readings=False):
        """One B7 entry: -> (label, basis[, carrier]). A share or count comparator states when the activity is excluded."""
        name = (REG_ACTS.get(act) or {}).get('short', act)
        t = e.get('test') or ('permitted' if e.get('rule') == 'permitted' else 'primary_purpose')
        a = (co.get('activities') or {}).get(act) or {}
        src = f"{self.mark(sid)}{', ' + e['source'] if e.get('source') else ''}"
        ex = [x for x in e.get('exceptions') or [] if x.get('id') in (a.get('exceptions') or [])]
        if ex:
            return 'PASS', f'B7: {name}: {ex[0].get("text", ex[0]["id"])} (an exception the set states) ({src})'
        if t == 'permitted':
            return 'PASS', f'B7: {e.get("text") or name + " permitted"} ({src})'
        if t in ('any_tie', 'producer'):
            key = 'tie' if t == 'any_tie' else 'producer'
            if t == 'any_tie' and key not in a and MUTANT != 'b7-main-no-tie' and act in main_of(co):
                a = dict(a, tie=True)       # its main business is a tie; a line of business beside it may be one, and holds
            if key not in a and MUTANT != 'b7-tie-unread-passes':
                # "no tie found" is a finding the run records (tie: false); no record is a line not measured, never a pass
                return 'ACTIVITY-UNRESOLVED', f'B7: {name}: no {key} finding read in this run ({src}); hold, never add', sid
            hit = a.get(key)
            if hit:
                return 'FAIL', f'B7: {name}: {"a tie" if t == "any_tie" else "a producer"} on this run\'s evidence → FAIL ({src})'
            return 'PASS', f'B7: {name}: no {"tie" if t == "any_tie" else "production"} in this run\'s evidence ({src})'
        if t == 'count':
            return self.b7_count(name, e, co, src)
        if t == 'pooled_revenue_share':
            return self.b7_pooled(name, e, co, src, sid)
        share = self.b7_share(act, e, co)
        if t == 'revenue_share':
            sh = e.get('share') or {}
            c, thr = sh.get('comparator'), sh.get('threshold')
            if not c or thr is None:
                return 'ACTIVITY-UNRESOLVED', f'B7: {name}: the threshold is open ({src}); hold, never add', sid
            if share is None:
                return 'ACTIVITY-UNRESOLVED', f'B7: {name}: its revenue share cannot be sourced from this run ({src})', sid
            out = cmp(share, c, thr)
            return ('FAIL' if out else 'PASS'), (f'B7: {name} {pct(share, thr)} of revenue {c if out else NOT_CMP[c]} '
                                                 f'{pct_short(thr)} → {"FAIL" if out else "PASS"} ({src})'), sid
        if t in ('primary_purpose', 'sole_purpose'):
            main = co.get('main_activity', MISSING)
            said = co.get('described_lines')
            if main == UNCLEAR and MUTANT != 'b7-unclear-is-other':
                # the reader could not tell which line of business is the main one: it is one of those the filing describes
                main = False if said is not None and act not in said else None
            else:
                main = None if main is MISSING else (act in main if isinstance(main, list) else main == act)
            if t == 'sole_purpose' and not readings:
                rs = [a.get('sole') if 'sole' in a else (None if share is None else share >= 1 - 1e-12)]
            elif readings:
                # §C5's two readings of an undefined primary purpose: the largest segment, and more than half of revenue; or the ones
                # the entry's own `readings` name. A description of the business nobody read (`described_lines` absent) is never "none".
                largest, said = a.get('largest_segment', main), co.get('described_lines')
                said = None if said is None and MUTANT != 'b7-description-unread-is-none' else act in (said or [])
                if largest is None and said is False:
                    largest = False     # the largest segment is always a line of business the filing describes
                val = {'largest_segment': largest,
                       # a name whose read main activity is another cannot have more than half its revenue from this one
                       'over_half': (share > 0.5) if share is not None else (False if main is False else None),
                       'described_line': True if largest else said,
                       'not_named': False}
                kinds = e.get('readings') or ['largest_segment', 'over_half']
                kinds = kinds[:1] if MUTANT == 'b7-readings-one' else \
                    [k for k in kinds if not (MUTANT == 'b7-described-dropped' and k == 'described_line' or MUTANT == 'b7-not-named-dropped' and k == 'not_named')]
                rs = [val[k] for k in kinds]
            else:
                rs = [a.get('primary') if 'primary' in a else main]
            if None in rs:
                return 'ACTIVITY-UNRESOLVED', f'B7: {name}: {t.replace("_", " ")} not settled by this run\'s evidence ({src})', sid
            if all(rs):
                return 'FAIL', f'B7: {name} is the {"sole" if t == "sole_purpose" else "main"} activity → FAIL ({src})'
            if not any(rs):
                if readings and 'described_line' in kinds:
                    return 'PASS', f'B7: {name} is no line of business the filing describes ({src})'
                return 'PASS', f'B7: {name} is not the {"sole" if t == "sole_purpose" else "main"} activity ({src})'
            shown = ', '.join('the text may not name it' if k == 'not_named' else f'{READING_WORDS[k]} {x}' for k, x in zip(kinds, rs))
            return 'ACTIVITY-UNRESOLVED', (f'B7: {name}: the {"three" if len(rs) > 2 else "two"} readings of {e.get("term_id") or t} disagree '
                                           f'({shown}); decided only where {"all" if len(rs) > 2 else "both"} agree ({src})'), sid
        return 'ACTIVITY-UNRESOLVED', f'B7: {name}: test {t!r} is not one the engine applies ({src})', sid

    def b7_share(self, act, e, co):
        sh = e.get('share') or {}
        classes = sh.get('numerator_classes') or (REG_ACTS.get(act) or {}).get('revenue_classes') or []
        lines = co.get('lines') or {}
        rev = co.get('revenue') or {}
        if not classes or (any(c not in lines for c in classes) and not rev.get('segments_reconcile')):
            return None
        if any(c in lines and lines[c] is None for c in classes) and MUTANT != 'share-null-is-zero':
            return None                                      # looked for and not read: no zero, and no share
        d = denom(co, sh.get('denominator') or 'total_revenue', 'spot')
        if not d or (d < 0 and MUTANT != 'b7-negative-revenue-passes'):
            return None                                      # revenue of zero or below is not a base, as `b7_pooled` has it
        return sum(lines.get(c) or 0 for c in classes) / d

    def b7_pooled(self, name, e, co, src, sid):
        """The listed activities together, against one limit. The comparator states when the company is excluded.
        A line the run did not read is never a zero: a segment line is zero only where the segments add up to the total
        (`segments_reconcile`), an income line no segment shows (INCOME_LINES) only where it is written down. What was read can
        already be over the limit: that FAILs whatever is unread. `rev_impermissible_activity` is a total that may hold the named
        lines or stand beside them, and `open_classes` are lines the text may or may not name: both decide only where every
        reading agrees. `no_line` names what the text lists and the registry has no line for: listed, and never a PASS."""
        sh = e.get('share') or {}
        c, thr = sh.get('comparator'), sh.get('threshold')
        if not c or thr is None:
            return 'ACTIVITY-UNRESOLVED', f'B7: {name}: the threshold is open ({src}); hold, never add', sid
        lines, rev = co.get('lines') or {}, co.get('revenue') or {}
        named, maybe = sh.get('numerator_classes') or [], sh.get('open_classes') or []
        dens = [denom(co, d, 'spot') for d in READING_DENS.get(sh.get('denominator'), [sh.get('denominator') or 'total_revenue'])]
        if any(d is None or d <= 0 for d in dens):
            return 'N/A·NOTFOUND', f'B7: {name}: no revenue in this run to take a share of ({src})', sid

        def unread(ln):
            if ln in lines:
                return lines[ln] is None and MUTANT != 'pooled-null-is-zero'
            return (not rev.get('segments_reconcile') or ln in INCOME_LINES and MUTANT != 'pooled-interest-by-segments') \
                and MUTANT != 'pooled-unread-is-zero'

        amount = lambda ln: max(lines.get(ln) or 0, 0)      # a loss on one line never offsets another
        own, whole = sum(map(amount, named)), amount(POOL_LINE)
        low, high = max(own, whole), own + whole + sum(map(amount, maybe))
        if MUTANT == 'pooled-each-alone':
            low = high = max(map(amount, named))
        if MUTANT == 'pooled-open-dropped':
            high = low
        missing = [ln for ln in named + maybe if unread(ln)] + [POOL_LINE] * (POOL_LINE in lines and unread(POOL_LINE))
        over = [cmp(low / d, c, thr) for d in dens]
        shown = ' / '.join(dict.fromkeys(pct(x / d, thr) for d in dens for x in (low, high)))
        limit = f'against the exclusion line {c} {pct_short(thr)}'
        if all(over) and not (MUTANT == 'pooled-unread-hides-fail' and missing):
            return 'FAIL', f'B7: {name}: at least {pct(low / max(dens), thr)} of revenue {limit} → FAIL ({src})', sid
        if e.get('no_line'):
            self.unscreened.append(f'B7 {name} ({sid}: no line for {"; ".join(e["no_line"])}: unscreened on that axis)')
        if missing:
            return 'ACTIVITY-UNRESOLVED', (f'B7: {name}: {pct(low / max(dens), thr)} of revenue read so far {limit}; not read in this run: '
                                           f'{", ".join(missing)} (an unread line is not zero) ({src})'), sid
        if any(over) or any(cmp(high / d, c, thr) for d in dens):
            return 'BORDERLINE', f'B7: {name}: {shown} of revenue {limit}: the readings disagree ({src})', sid
        if e.get('no_line') and MUTANT != 'pooled-no-line-passes':
            return None
        return 'PASS', f'B7: {name}: {shown} of revenue {limit} → PASS ({src})'

    def b7_count(self, name, e, co, src):
        ct = e.get('count') or {}
        c, thr = ct.get('comparator'), ct.get('threshold')
        if not c or thr is None or thr == 'operator':
            return 'ACTIVITY-UNRESOLVED', f'B7: {name}: the threshold is open ({src}); a scaffold is enabled only with the operator\'s value'
        scope = e.get('entity_scope') or 'consolidated'
        if MUTANT == 'b7-scope-ignored':
            scope = 'consolidated'
        if not scope_ok(scope):
            return 'ACTIVITY-UNRESOLVED', f'B7: {name}: entity_scope {scope!r} is not one the vocabulary holds ({src}); hold, never add'

        def amount(metric):
            """-> (count, what it counts, True when the scope counts the controlled funds and they were not read)."""
            m = (co.get('counts') or {}).get(metric)
            if m is None or m.get('consolidated') is None:
                return None, None, False
            n, why = m['consolidated'], 'consolidated'
            if scope == 'consolidated':
                return n, why, False
            funds = m.get('controlled_funds')
            unread = funds is None and MUTANT != 'unread-funds-are-zero'
            n += funds or 0
            if scope == 'consolidated+controlled_funds':
                return n, 'consolidated and its controlled funds', unread
            mt = re.fullmatch(LOOK, scope)
            lim = float(mt.group(1)) / 100
            extra = [x for x in m.get('stakes') or [] if x.get('pct', 0) >= lim - 1e-12]
            n += sum(x['value'] for x in extra)
            why = f'look-through at ≥ {mt.group(1)}%' + (f' ({len(extra)} stake{"s" if len(extra) > 1 else ""})' if extra else '')
            return n, why, unread

        def held(metric):
            return 'ACTIVITY-UNRESOLVED', (f'B7: {name}: {metric}.controlled_funds not read in this run: write the number the '
                                           f'controlled funds hold, 0 if they hold none ({src})')

        # what was read can already be over an at-least line: that hit stands whatever the funds hold
        floor = ('>', '≥', '>=')
        n, why, unread = amount(ct.get('metric'))
        if n is None:
            return 'ACTIVITY-UNRESOLVED', f'B7: {name}: {ct.get("metric")} not in this run\'s evidence ({src})'
        hit = cmp(n, c, thr)
        if unread and not (hit and c in floor):
            return held(ct.get('metric'))
        more = ''
        x = ct.get('extra')
        if hit and x and MUTANT != 'b7-count-extra-ignored':
            n2, _, unread = amount(x.get('metric'))
            if n2 is None:
                return 'ACTIVITY-UNRESOLVED', f'B7: {name}: {x.get("metric")} not in this run\'s evidence ({src})'
            hit = cmp(n2, x['comparator'], x['threshold'])
            if unread and not (hit and x['comparator'] in floor):
                return held(x.get('metric'))
            more = f' and {n2:,} {x.get("metric")} {x["comparator"] if hit else NOT_CMP[x["comparator"]]} {x["threshold"]:,}'
        return ('FAIL' if hit else 'PASS'), (f'B7: {name}: {n:,} {ct.get("metric")} ({why}) '
                                             f'{c if hit or more else NOT_CMP[c]} {thr:,}{more} → {"FAIL" if hit else "PASS"} ({src})')

    def b11(self, v, co, sid):
        """A published list held by reference: matched on the snapshot the run fetched, never fetched here."""
        lid = v.get('list_id')
        snap = self.lists.get(lid)
        src = self.mark(sid)
        if snap is None:
            return 'ACTIVITY-UNRESOLVED', f'B11: list {lid} not read in this run (unreachable); hold, never add ({src})', sid
        age = days_between(snap.get('edition'), self.today)
        mx = v.get('max_age_days')
        if mx is None or age is None or age < 0:
            return 'ACTIVITY-UNRESOLVED', (f'B11: list {lid}: its age cannot be judged (edition {snap.get("edition")}, today '
                                           f'{self.today}, max_age_days {mx}); hold, never add ({src})'), sid
        if age > mx and MUTANT != 'b11-stale-read':
            return 'ACTIVITY-UNRESOLVED', (f'B11: list {lid} edition {snap.get("edition")} is {age} days old, past max_age_days '
                                           f'{mx}; hold, never add ({src})'), sid
        ref = snap.get('ref') or lid
        scope = v.get('entity_scope') or 'consolidated'
        if not scope_ok(scope):
            return 'ACTIVITY-UNRESOLVED', f'B11: entity_scope {scope!r} is not one the vocabulary holds ({src}); hold, never add', sid
        subs = co.get('subsidiaries')
        if not co.get('legal_name') or subs is None or any('consolidated' not in x for x in subs):
            return 'ACTIVITY-UNRESOLVED', (f'B11: the issuer\'s legal name, or its subsidiaries and whether each is consolidated, '
                                           f'not read in this run; matched on nothing, never a pass ({src})'), sid
        cands = [(co.get('legal_name'), co.get('country'), 'issuer')] + \
            [(n, co.get('country'), 'former name') for n in co.get('former_names') or []]
        lt = re.fullmatch(LOOK, scope)
        for x in subs:
            if x['consolidated'] or (lt and MUTANT != 'b11-look-through-ignored' and x.get('pct', 0) >= float(lt.group(1)) / 100 - 1e-12):
                how = 'subsidiary, consolidated' if x['consolidated'] else f'a stake of {x.get("pct", 0) * 100:g}%, look-through'
                cands.append((x.get('name'), x.get('country') or co.get('country'), how))
        cats = v.get('categories')
        near = None
        for row in snap.get('entries') or []:
            if cats and row.get('decision') not in cats and MUTANT != 'b11-categories-ignored':
                continue                     # a row in a category the operator did not enable (an observation, say)
            names = [row.get('name')] + list(row.get('former_names') or [])
            for nm, ctry, how in cands:
                if not nm:
                    continue
                for ln in names:
                    if ln == nm and (row.get('country') in (None, ctry)):
                        cat = ', '.join(x for x in (row.get('decision'), row.get('category')) if x)
                        return 'FAIL', f'B11: named by {ref} ({how}{"; " + cat if cat else ""}) → FAIL ({src})'
                    if ln and norm_name(ln) == norm_name(nm):
                        near = (ln, nm, how)
        if near and MUTANT == 'b11-near-match-failed':
            return 'FAIL', f'B11: named by {ref} (near match) → FAIL ({src})'
        if near:
            return 'ACTIVITY-UNRESOLVED', (f'B11: a near match on {ref}: {near[0]!r} against {near[1]!r} ({near[2]}); held, '
                                           f'never failed ({src})'), sid
        return 'PASS', f'B11: not on {ref} (edition {snap.get("edition")}, sha256 {str(snap.get("sha256"))[:12]}…) ({src})'

    def floor_at_market(self, vals, co, c, t):
        """B4 at market value: 1 - liquid assets ÷ (spot market value + all liabilities), liquid = total - non-liquid assets.
        A part not read, or one that is no base, is N/A: never the book share in its place. The book share is printed."""
        ta, nl = co['total_assets'], co['non_liquid']
        mv = (co.get('mcap') or {}).get('spot')
        li = (co.get('liabilities') or {}).get('total')
        if mv is None or li is None:
            return 'N/A·NOTFOUND', 'B4: market value or total liabilities not in this run'
        if mv <= 0 or li < 0 or not 0 <= nl <= ta:
            return 'N/A·NOTFOUND', f'B4: market value {mv}, liabilities {li}, non-liquid {nl} of total assets {ta}: not a base'
        base = mv if MUTANT == 'b4-liabilities-dropped' else mv + li
        r = 1 - (ta - nl) / base
        lab = 'PASS' if cmp(r, c, t) else 'FAIL'
        return lab, (f'B4: {pct(r, t)} not liquid at market value {c} {pct(t)} → {lab} ({vals["threshold"][2]}); '
                     f'on book {pct(nl / ta)}, information only')

    def open_gap(self, b, vals, fields):
        """A field met on its own interim that carries no value: unscreened (dropped, listed) or BORDERLINE."""
        for f in fields:
            a = vals.get(f)
            if a is not None and a[3] == 'interim':
                x = self.sets[a[2]].state(b, f)
                if x.value is None:
                    if x.interim == 'unscreened':
                        self.unscreened.append(f'{b} {f} ({a[2]}: {x.term or "open"}, unscreened on that axis)')
                        return 'drop'
                    return ('BORDERLINE', f'{b}: {f} is open ({a[2]} {x.term or ""}), interim not a value the engine '
                                          f'applies; hold, never add', a[2])
        return None

    def read_ratio(self, b, vals, co):
        """A ratio, then the lines it used: a line the run holds as null was looked for and not read, so it is not zero, and a
        PASS or a BORDERLINE that rests on it is N/A. A FAIL stands: a further amount only adds to it."""
        r = self.ratio(b, vals, co)
        if not r:
            return r
        if r[0].startswith('N/A') and self.bad:
            return (r[0], '; '.join([r[1], *self.bad.values()])) + tuple(r[2:])
        if r[0] not in ('PASS', 'BORDERLINE'):
            return r
        wrong = self.line_problems(co)
        if wrong:
            return 'N/A·NOTFOUND', f'{b}: ' + '; '.join(wrong)
        if MUTANT == 'null-line-is-zero':
            return r
        num, _ = self.val(vals['numerator'], b, 'numerator')
        ol, oli = self.val(vals.get('open_lines'), b, 'open_lines')
        used = list(num or []) + (list(ol or []) if oli in ('both_readings', 'counted') else [])
        sid = vals['numerator'][2]
        partner = (self.sets[sid].values.get(b) or {}).get('joint_with') if sid in self.sets else None
        if partner:
            used += self.sets[sid].state(partner, 'numerator').value or []
            ox = self.sets[sid].state(partner, 'open_lines')
            used += (ox.value or []) if ox.state != 'A' and ox.interim in ('both_readings', 'counted') else []
        lines = co.get('lines') or {}
        null = [l for l in used if l in lines and lines[l] is None]
        said = [self.bad[f'lines.{l}'] for l in null if f'lines.{l}' in self.bad]
        return ('N/A·NOTFOUND', '; '.join([f'{b}: {", ".join(null)} not read in this run (null is not zero)', *said])) if null else r

    def ratio(self, b, vals, co):
        g = self.open_gap(b, vals, ['comparator', 'threshold'])
        if g == 'drop':
            return None
        if g:
            return g
        c, _ = self.val(vals['comparator'], b, 'comparator')
        t, _ = self.val(vals['threshold'], b, 'threshold')
        if not c or t is None:
            return None
        num, _ = self.val(vals['numerator'], b, 'numerator')
        ol, oli = self.val(vals.get('open_lines'), b, 'open_lines')
        den, _ = self.val(vals['denominator'], b, 'denominator')
        if num is None or den is None:
            return 'UNRATED', f'{b}: no set on the path states the numerator or the denominator (a package gap, not a run gap)'
        lines = co.get('lines') or {}
        fl = (lambda v: v) if MUTANT == 'loss-line-offsets' else (lambda v: max(v, 0))      # a loss line never offsets a prohibited one
        base = sum(fl(lines.get(l, 0) or 0) for l in num)
        extra = sum(fl(lines.get(l, 0) or 0) for l in (ol or []))
        if oli == 'both_readings' and extra and MUTANT != 'lease-rows-dropped':
            readings = [base, base + extra]
        elif oli == 'counted':
            readings = [base + extra]
        else:
            readings = [base]
        if den in READING_DENS:
            wins, rule = None, 'candidates'
        elif b == 'B3':
            wins, rule = ['-'], 'single'
        else:
            wv, wi = self.val(vals.get('windows'), b, 'windows')
            if wi == 'candidates':
                wins, rule = ['spot', 'avg_36m_month_end'], 'candidates'
            elif wv:
                wins, rule = wv
            else:
                wins, rule = ['spot'], 'single'
        thr_checks = [(c, t, vals['threshold'][2])]
        if b != 'B3':
            ent = vals.get('entry_threshold')
            if not self.held and ent:
                ev, _ = self.val(ent, b, 'entry_threshold')
                ec, _ = self.val(ent, b, 'comparator')
                if ev is not None:
                    thr_checks.append((ec or c, ev, ent[2]))
            if self.held and self.thr == 'both' and ent and ent[2] != vals['threshold'][2]:
                sv, _ = self.val(ent, b, 'threshold')
                sc, _ = self.val(ent, b, 'comparator')
                if sv is not None:
                    thr_checks.append((sc or c, sv, ent[2]))
            ext = vals.get('exit_threshold')
            if self.held and ext and (self.thr != 'separate' or ext[2] == vals['threshold'][2]):
                xv, _ = self.val(ext, b, 'exit_threshold')
                if xv is not None:
                    thr_checks.append((c, xv, ext[2]))
        block = self.sets[vals['numerator'][2]].values.get(b) or {}
        if MUTANT != 'parts-ignored' and (block.get('joint_with') or block.get('expense_lines')):
            return self.parts_ratio(b, vals, co, block, readings, den, thr_checks)
        per_reading, shown, failed_by, unread = [], [], [], []
        for n in readings:
            per_win = []
            for w in (READING_DENS[den] if den in READING_DENS else wins):
                d = denom(co, den, w)
                if d is None and rule == 'all_must_pass' and MUTANT != 'missing-window-hides-fail':      # a window that fails decides without it
                    unread.append(w)
                    continue
                if d is None:
                    return 'N/A·NOTFOUND', f'{b}: denominator {den} ({w}) not in this run'
                if d <= 0 and MUTANT != 'nonpositive-base-passes':
                    return 'N/A·NOTFOUND', f'{b}: denominator {den} ({w}) is {d}, not a base'
                r = n / d
                shown.append(r)
                bad = [sid for cc, tt, sid in thr_checks if not cmp(r, cc, tt)]
                failed_by.extend(x for x in bad if x not in failed_by)
                per_win.append(not bad)
            if rule == 'candidates':
                per_reading.append('PASS' if all(per_win) else ('FAIL' if not any(per_win) else 'BORDERLINE'))
            elif rule == 'any':
                per_reading.append('PASS' if any(per_win) else 'FAIL')
            else:
                per_reading.append('PASS' if all(per_win) else 'FAIL')
        if unread and (not all(x == 'FAIL' for x in per_reading) and MUTANT != 'missing-window-passes'):      # no breach on what was read: open, never a PASS
            return 'N/A·NOTFOUND', f'{b}: denominator {den} ({unread[0]}) not in this run'
        if all(x == per_reading[0] for x in per_reading):
            lab = per_reading[0]
        else:
            lab = 'BORDERLINE'
        sup = vals['threshold'][2]
        rules = '; '.join(f'{cc} {pct(tt)} ({sid})' for cc, tt, sid in thr_checks)
        carrier = (failed_by[0] if failed_by else sup) if lab != 'PASS' else None
        figures = ' / '.join(pct(x, *[tt for _, tt, _ in thr_checks]) for x in shown)
        return lab, f'{b}: {figures} against {rules} → {lab}', carrier

    def parts_ratio(self, b, vals, co, block, readings, den, thr_checks):
        """A test of two parts over one denominator, comparator and threshold: two blocks as one (`joint_with`), or a block's
        revenue lines and its `expense_lines`. `joint_reading: sum` (the default) tests the sum; `sum_or_each` reads the text
        both ways, decided only where both agree: the sum passing passes both, either part failing fails both, each part passing
        while the sum fails is BORDERLINE. A book equity at or below zero fails a numerator above zero and passes a zero one. No
        `lines` in the run, or an expense line it does not hold, is unread: never a PASS."""
        sid = vals['numerator'][2]
        partner, exp = block.get('joint_with'), block.get('expense_lines') or []
        name = f'{b}+{partner}' if partner else f'{b} revenues and expenditures'
        lines = co.get('lines')
        if lines is None:
            return 'N/A·NOTFOUND', f'{name}: no line of the statements read in this run'
        # an expense written as a negative is no reading either: its sign cannot say whether it is a cost
        missing = [l for l in exp if lines.get(l) is None or lines[l] < 0] if MUTANT != 'unread-part-passes' else []
        if partner:
            px = self.sets[sid].state(partner, 'numerator')
            ox = self.sets[sid].state(partner, 'open_lines')
            if px.state != 'V':
                return 'UNRATED', f'{name}: {sid} states no numerator for {partner} (a package gap, not a run gap)'
            base = sum(max(lines.get(l, 0) or 0, 0) for l in px.value)
            extra = sum(max(lines.get(l, 0) or 0, 0) for l in (ox.value or [])) if ox.state != 'A' else 0
            rule = ox.interim if ox.state == 'O' else None
            second = [base, base + extra] if rule == 'both_readings' and extra else [base + extra] if rule == 'counted' else [base]
        else:
            second = [sum(max(lines.get(l, 0) or 0, 0) for l in exp)]
        each = block.get('joint_reading') == 'sum_or_each' and MUTANT != 'joint-sum-only'
        per_reading, shown, failed_by = [], [], []
        for x, y, w in itertools.product(readings, second, READING_DENS.get(den, [den])):
            d = denom(co, w, 'spot')
            if d is None:
                return 'N/A·NOTFOUND', f'{b}: denominator {w} not in this run'
            if d <= 0 and den not in BOOK_DENS and MUTANT != 'nonpositive-base-passes':
                return 'N/A·NOTFOUND', f'{b}: denominator {w} is {d}, not a base'

            def over(n):
                if d <= 0 and MUTANT != 'book-equity-sign-ignored':
                    return [t[2] for t in thr_checks] if n > 0 else []
                return [s for c, t, s in thr_checks if not cmp(n / d, c, t)]
            total = x + y if MUTANT != 'joint-second-part-dropped' else x
            whole, part = over(total), over(x) + over(y)
            failed_by.extend(s for s in whole + part if s not in failed_by)
            at = [t for _, t, _ in thr_checks]
            shown.append(f'{w} not above zero (sum {total:,})' if d <= 0 else
                         f'sum {pct(total / d, *at)} ({pct(x / d, *at)} and {pct(y / d, *at)})')
            # the parts decide alone only on the each reading; on the sum reading a part over the line puts the sum over too
            lab = 'FAIL' if part and (each or whole) else 'PASS' if not whole else 'BORDERLINE' if each else 'FAIL'
            if missing and lab != 'FAIL':
                lab = 'N/A·NOTFOUND'
            per_reading.append(lab)
        lab = per_reading[0] if len(set(per_reading)) == 1 else \
            next((l for l in per_reading if l.startswith('N/A')), 'BORDERLINE')
        rules = '; '.join(f'{c} {pct(t)} ({s})' for c, t, s in thr_checks)
        below = [l for l in missing if lines.get(l) is not None]      # read, and written as a negative
        absent = [l for l in missing if l not in below]
        note = f'; {", ".join(absent)} not in this run' if absent else ''
        note += ''.join(f'; {l} is written below zero ({lines[l]}): write an expense as a positive amount' for l in below)
        note += '; expenditures: interest only' if exp == ['exp_interest'] else ''
        carrier = (failed_by[0] if failed_by else vals['threshold'][2]) if lab != 'PASS' else None
        return lab, f'{name}: {" / ".join(dict.fromkeys(shown))} against {rules} → {lab}{note}', carrier

    # ---- one lead, the policy, DIFFERS
    def run(self, co):
        raw = co
        co, self.bad = readable(co)
        if not self.sets:
            if not self.overlays:
                raise ValueError('no screening set and no overlay: nothing was opted in (DIC applies by default, row 3; '
                                 'the caller names it)')
            return self.overlays_only(raw)
        leads = self.leads()
        lead_res = {}
        comps = {}
        for lead, below in leads:
            labels = []
            self.unscreened = []
            self.unapplied = []
            for b in self.blocks:
                if self.sets[lead].block_state(b) == 'not_sourced' and not any(
                        self.lead_test(lead, below, b, tn, fs, co) for tn, fs in self.tests_of(b)):
                    self.unscreened.append(f'{b} ({lead}: N/A·NOT SOURCED, nothing below fills it: unscreened on that axis)')
                if b == 'B7' and MUTANT != 'b7-no-entries-passes':
                    bv = self.sets[lead].values.get('B7') or {}
                    if bv.get('status') == 'defined' and not bv.get('entries') and (bv.get('test') or bv.get('sectors')):
                        # a defined B7 the engine cannot read (stated `test`/`sectors`, no `entries`): never a bare PASS
                        self.unscreened.append(f'B7 ({lead}: sectors and test stated, no engine entries to read: unscreened on that axis)')
                qs = self.block_quals(lead, below, b)
                for tname, fields in self.tests_of(b):
                    rs = self.lead_test(lead, below, b, tname, fields, co)
                    if not rs:
                        continue
                    lab = first_label(r[0] for r in rs)
                    if lab == 'PASS' and self.numerator_held(qs, rs, fields):
                        lab = 'BORDERLINE'    # the numerator holds a term the engine does not screen: hold, never PASS
                        rs = [(lab, r[1], r[2], r[3] + ' (numerator holds an unscreened or unapplied term: held, never PASS)', r[4]) for r in rs]
                    elif lab == 'PASS' and self.qualified(qs, rs, fields):
                        continue    # an open term beside the stated value: the test cannot read PASS (§C5)
                    hit = next(r for r in rs if r[0] == lab)
                    comps.setdefault((lead, b), []).append((tname, lab, hit, [r[4] for r in rs]))
                    labels.append((lab, b, tname, hit))
            if labels:
                lab = first_label(l[0] for l in labels)
                hit = next(l for l in labels if l[0] == lab)
                lead_res[lead] = {'status': lab, 'block': hit[1], 'test': hit[2], 'carrier': hit[3][1],
                                  'split_id': hit[3][2], 'basis': hit[3][3]}
                lead_res[lead]['unscreened'] = sorted(set(self.unscreened))
                if self.unapplied:
                    lead_res[lead]['unapplied'] = sorted(set(self.unapplied))
                lead_res[lead]['tests'] = [{'block': l[1], 'test': l[2], 'status': l[0], 'basis': l[3][3]} for l in labels]
            else:
                lead_res[lead] = {'status': 'PASS', 'block': None, 'test': None, 'carrier': lead, 'split_id': lead,
                                  'basis': 'no test applies', 'unscreened': sorted(set(self.unscreened))}
                if self.unapplied:
                    lead_res[lead]['unapplied'] = sorted(set(self.unapplied))
            if self.sets[lead].meta.get('layered'):
                lead_res[lead]['column'] = self.sets[lead].display
                lead_res[lead]['layered'] = self.sets[lead].meta['layered']
        notices = self.removed_notices(lead_res)
        combined = self.combine(lead_res)
        self.unscreened = []
        differs = self.differs(leads, comps, co)
        out = {'combined': combined, 'screening': combined, 'leads': lead_res, 'differs': differs,
               'policy': canonical(self.tree, None if self.thr == 'unit' else self.thr)}
        if notices:
            out['notices'] = notices
        unread = sorted(self.bad.values()) + [x for x in self.line_problems(co) if x not in self.bad.values()]
        if unread:
            out['unread'] = unread
        return self.apply_overlays(out, raw)

    def removed_notices(self, lead_res):
        """5d (iii) (a): a set pinned at a version central has removed keeps working, and each verdict line under it says so."""
        out = []
        if MUTANT == 'removed-version-silent':
            return out
        for lead, r in lead_res.items():
            cs = self.sets.get(lead)
            hit = cs and self.removed.get(f'{lead}@{cs.version}')
            if not hit:
                continue
            note = f'version removed from central ({hit[0]}); move to {hit[1]}'
            r['notice'] = note
            r['basis'] = f"{r['basis']}; {note}"
            for t in r.get('tests') or []:
                t['basis'] = f"{t['basis']}; {note}"
            out.append(f'{lead}@{cs.version}: {note}')
        return out

    def overlay_results(self, co):
        res = {}
        for oid, cs in self.overlays.items():
            sub = Ev({oid: cs}, ('all', [('leaf', oid)], False), held=self.held, blocks=self.blocks, lists=self.lists,
                     today=self.today)
            r = sub.run(co)['leads'][oid]
            b6 = cs.values.get('B6')
            if b6 and b6.get('status') == 'defined':
                r['b6_printed'] = b6.get('text') or 'its own B6, printed, never applied'
            res[oid] = r
        return res

    def overlays_only(self, co):
        """No screening set (3a counts ethical sets alone as a choice, so DIC does not apply): the overlays combine as `all`."""
        ov = {} if MUTANT == 'overlay-dropped' else self.overlay_results(co)
        labs = [r['status'] for r in ov.values()]
        if len({klass(l) for l in labs}) <= 1:
            combined = first_label(labs)
        else:
            combined = 'SPLIT·' + ','.join(o for o in self.overlays if o in ov and klass(ov[o]['status']) != 'pass')
        return {'combined': combined, 'screening': None, 'leads': {}, 'differs': [], 'overlays': ov, 'policy': 'none',
                'header': OVERLAYS_ONLY}

    def apply_overlays(self, out, co):
        """§3.7 "Overlays, after any screening status": the screening status first, then each overlay alone."""
        if not self.overlays or MUTANT == 'overlay-dropped':
            return out
        ov = self.overlay_results(co)
        out['overlays'] = ov
        bad = [o for o in self.overlays if klass(ov[o]['status']) != 'pass']
        scr = out['combined']
        if (scr == 'FAIL' and MUTANT != 'overlay-relabels-fail') or not bad:
            return out
        ids = scr[len('SPLIT·'):].split(',') if scr.startswith('SPLIT·') else \
            [s for s in self.order() if any(r['split_id'] == s and klass(r['status']) != 'pass' for r in out['leads'].values())]
        out['combined'] = 'SPLIT·' + ','.join(ids + bad)
        return out

    def order(self):
        if self.tree[0] == 'all' and all(k[0] == 'leaf' for k in self.tree[1]):
            return list(self.sets)          # canonical `all`: the ids in SETS: order, whatever the line's spelling
        seen = []
        for s in leaves(self.tree):
            if s not in seen:
                seen.append(s)
        for s in self.sets:
            if s not in seen:
                seen.append(s)
        return seen

    def combine(self, lead_res):
        labs = [r['status'] for r in lead_res.values()]
        if MUTANT == 'split-at-depth-dropped' and self.tree[0] == 'wf':
            return first_label(labs)
        classes = {klass(l) for l in labs}
        if len(classes) == 1:
            return first_label(labs)
        ids = {r['split_id'] for r in lead_res.values() if klass(r['status']) != 'pass'}
        return 'SPLIT·' + ','.join(s for s in self.order() if s in ids)

    def differs(self, leads, comps, co):
        if MUTANT == 'waterfall-hides-differs':
            return []
        flat_wf = self.tree[0] == 'wf' and all(k[0] == 'leaf' for k in self.tree[1])
        if MUTANT == 'nested-differs-dropped' and not flat_wf:
            return []
        found = {}
        for lead, below in leads:
            lower = []
            for n in below:
                for s in leaves(n):
                    if s not in lower and s != lead:
                        lower.append(s)
            for s in lower:
                for b in self.blocks:
                    if (lead, b) not in comps:
                        continue
                    own = []
                    for tname, fields in self.tests_of(b):
                        r = self.own_test(s, b, tname, fields, co)
                        if r:
                            own.append((tname, r))
                    if not own:
                        continue
                    lead_lab = first_label(c[1] for c in comps[(lead, b)])
                    own_lab = first_label(r[0] for _, r in own)
                    lead_sigs = {sg for c in comps[(lead, b)] for sg in c[3]}
                    if all(r[2] in lead_sigs for _, r in own):
                        continue
                    if MUTANT == 'differs-on-value':
                        lead_detail = [c[2][3] for c in comps[(lead, b)]]
                        differ = [r[1] for _, r in own] != lead_detail
                    else:
                        differ = klass(own_lab) != klass(lead_lab)
                    if differ:
                        k = f'DIFFERS·{s}:{b}'
                        e = found.setdefault(k, {'token': k, 'own': own_lab, 'basis': '; '.join(r[1] for _, r in own),
                                                 'against': []})
                        e['against'].append(lead)
        out = list(found.values())
        if len(leads) < 2:
            for e in out:
                e['against'] = []
        return out

    # ---- B6 and conduct
    def b6(self, lead, field):
        alts = self.resolve(self.tree, [], 'B6', field, b6=True).get(lead, [])
        if not alts:
            return None, f'{lead} states no {field.replace("_", "-")} rule'
        vs = [(a, self.sets[a[2]].state('B6', field)) for a in alts]
        both = '; '.join(f'{a[2]}: {(x.value or {}).get("text") if isinstance(x.value, dict) else x.value}' for a, x in vs)
        if len(vs) > 1 and field == 'sale_timing':
            pick = (max if MUTANT == 'b6-group-lenient' else min)(vs, key=lambda x: (x[1].value or {}).get('months', 99))
            return pick, 'the earlier sale: ' + both
        if len(vs) > 1 and field in ('drift_owes', 'at_purchase'):
            # the larger amount owed (rule 1's caution); a reading with no `owes` rank cannot be compared, so the most a
            # reading can owe is assumed for it, and every reading is printed
            def rank(x):
                v = x[1].value if isinstance(x[1].value, dict) else {}
                return OWES.index(v['owes']) if v.get('owes') in OWES else len(OWES) - 1
            pick = (min if MUTANT == 'b6-group-lenient' else max)(vs, key=rank)
            return pick, 'the larger amount owed: ' + both
        return vs[0], vs[0][1].value

    def conduct(self):
        out = {}
        for f in self.fields('B9'):
            r = self.resolve(self.tree, [], 'B9', f)
            out[f] = sorted({(a[2], a[3]) for alts in r.values() for a in alts})
        return out


def describe(lead, alts):
    if not alts:
        return 'none'
    if len(alts) == 1 and alts[0][0] is None:
        a = alts[0]
        if a[2] == lead:
            return 'own' if a[3] == 'own' else 'own interim'
        return f'fill from {a[2]}' if a[3] == 'own' else f"{a[2]}'s interim"
    g = alts[0][0] or ''
    return f'fill from {g}: ' + ', '.join(f'{a[2]}' + ('' if a[3] == 'own' else ' interim') for a in alts)


MISSING = object()
LOOK = r'look_through\s*(?:≥|>=)\s*([\d.]+)%'


def scope_ok(scope):
    return scope in ('consolidated', 'consolidated+controlled_funds') or re.fullmatch(LOOK, scope or '') is not None
OVERLAYS_ONLY = 'no screening set chosen: overlays only (no financial screen)'
NOT_CMP = {'<': '≥', '≤': '>', '<=': '>', '>': '≤', '≥': '<', '>=': '<'}
try:
    REG = json.loads((HERE / 'blocks.json').read_text())
except (OSError, ValueError):
    REG = {}                                               # nothing is known: every line name and activity is held
REG_ACTS = REG.get('activities') or {}
LINE_NAMES = frozenset(REG.get('lines') or ())

NUMBER_FIELDS = ('total_assets', 'non_liquid', 'intangibles', 'book_equity', 'book_equity_total', 'price', 'shares')
# the record's objects: the keys in each that must be numbers (None: every key)
PARTS = {'lines': None, 'mcap': None, 'revenue': ('total', 'other_income'), 'liabilities': ('total', 'long_term', 'current'),
         'counts': (), 'activities': ()}


def readable(co):
    """-> (the record with every value that cannot be read as null, {field: one line saying what is wanted}). A null is
    "looked for, not read" everywhere in this file, so such a value is held and never zero. The input is left alone."""
    out, bad = dict(co), {}

    def number(d, k, field):
        v = d.get(k)
        if v is None or (isinstance(v, (int, float)) and not isinstance(v, bool) and not (isinstance(v, float) and not math.isfinite(v))):
            return
        bad[field] = f'{field} is {v!r}, not a number: write a plain number such as 1200, or null if it was not read'
        d[k] = None

    def objects(d, field):
        for k, v in list(d.items()):
            if v is not None and not isinstance(v, dict):
                bad[f'{field}.{k}'] = f'{field}.{k} is {v!r}, not an object of named values: write it as {{..}}, or leave it out'
                del d[k]

    for k in NUMBER_FIELDS:
        number(out, k, k)
    for part, keys in PARTS.items():
        d = out.get(part)
        if d is None:
            continue
        if not isinstance(d, dict):
            wanted = '{"spot": .., "avg_36m_month_end": ..}, one value for each window' if part == 'mcap' else 'an object of named values'
            bad[part] = f'{part} is {d!r}: write it as {wanted}'
            out[part] = None
            continue
        out[part] = d = dict(d)
        if part in ('counts', 'activities'):
            objects(d, part)
        for k in (list(d) if keys is None else keys):
            number(d, k, f'{part}.{k}')
    for name, m in list((out.get('counts') or {}).items()):
        if m is not None:
            out['counts'][name] = m = dict(m)
            for k in ('consolidated', 'controlled_funds'):
                number(m, k, f'counts.{name}.{k}')
    return out, bad


def unknown_lines(co):
    lines = co.get('lines')
    return sorted(str(x) for x in lines if x not in LINE_NAMES) if isinstance(lines, dict) else []


def odd_main(co):
    """The `main_activity` values that are no reading: anything but other, unclear and the activity ids (an empty list too)."""
    if 'main_activity' not in co:
        return []
    if co['main_activity'] == []:
        return [[]]
    return [m for m in main_of(co) if not (isinstance(m, str) and (m in REG_ACTS or m in ('other', UNCLEAR)))]


def pct_short(x):
    return f'{x * 100:g}%'


def norm_name(n):
    n = re.sub(r'[^a-z0-9 ]', ' ', (n or '').lower())
    n = re.sub(r'\b(inc|incorporated|ltd|limited|plc|corp|corporation|co|company|sa|ag|nv|llc)\b', ' ', n)
    return ' '.join(n.split())


def days_between(a, b):
    import datetime as dt
    try:
        return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days
    except (TypeError, ValueError):
        return None


def cmp(x, c, t):
    eps = 1e-12
    return {'<': x < t - eps, '≤': x <= t + eps, '<=': x <= t + eps, '>': x > t + eps, '≥': x >= t - eps,
            '>=': x >= t - eps}[c]


def pct(x, *limits):
    """x as a percentage to one decimal; more where one decimal would print it the same as a limit it is not equal to."""
    for places in range(1, 13):
        shown = f'{x * 100:.{places}f}'
        if all(abs(x - t) <= 1e-12 or shown != f'{t * 100:.{places}f}' for t in limits):
            break
    return shown + '%'


BOOK_DENS = ('book_equity', 'book_equity_total', 'book_equity_readings')      # a company's own equity: it can be at or below zero
POOL_LINE = 'rev_impermissible_activity'                   # "revenue from any activity the set's B7 excludes" (blocks.json)
READING_WORDS = {'largest_segment': 'largest segment', 'over_half': 'more than half', 'described_line': 'a described line of business'}
INCOME_LINES = ('rev_interest', 'rev_late_charges')        # income that no revenue segment shows
READING_DENS = {'book_equity_readings': ['book_equity', 'book_equity_total'],     # the parent's owners', and with non-controlling interests
                'total_assets_or_market_cap': ['total_assets', 'higher_of_total_assets_and_market_cap'],
                'revenue_readings': ['total_revenue', 'revenue_plus_other_income']}   # one denominator, two readings, decided only where both agree


def denom(co, den, w):
    if den in READING_DENS:
        if w == 'higher_of_total_assets_and_market_cap':
            ta, mc = co.get('total_assets'), (co.get('mcap') or {}).get('spot')
            return None if ta is None or mc is None else max(ta, mc)
        return denom(co, w, 'spot')
    if den == 'total_tangible_assets':          # total assets less goodwill and the other intangible assets (CMDA-Q3)
        ta = co.get('total_assets')
        if MUTANT == 'tangible-missing-zero':
            return None if ta is None else ta - co.get('intangibles', 0)
        return None if ta is None or co.get('intangibles') is None else ta - co['intangibles']      # an unread value is not zero
    if den in ('market_cap', 'market_value', 'market_cap_total_equity'):
        return (co.get('mcap') or {}).get(w)
    if den == 'total_assets':
        return co.get('total_assets')
    if den in ('book_equity', 'book_equity_total'):
        return co.get(den)
    if den == 'larger_of_market_cap_and_total_assets':      # ftse-idealratings 4.4: total assets where the average market cap is below them
        m, t = (co.get('mcap') or {}).get(w), co.get('total_assets')
        if MUTANT == 'denominator-smaller-of':
            return None if m is None or t is None else min(m, t)
        return None if m is None or t is None else max(m, t)
    if den == 'total_revenue':
        return (co.get('revenue') or {}).get('total')
    if den in ('total_income', 'revenue_plus_other_income'):
        r = co.get('revenue') or {}
        return None if r.get('total') is None or r.get('other_income', 0) is None else r['total'] + r.get('other_income', 0)
    return None


def nla_readings(co, fo, fi):
    ta, nl = co.get('total_assets'), co.get('non_liquid')
    li = co.get('liabilities') or {}
    tot = li.get('total')
    if None in (ta, nl, tot):
        return None
    lt = li.get('long_term', 0)
    cur = li.get('current', tot - lt)
    dic = (ta - nl) - tot
    psx = ta - nl - lt - cur
    if fi is not None:
        return None if fi == 'unscreened' else [dic, psx]
    return [psx] if fo == 'total_assets_less_non_liquid_less_liabilities' else [dic]


# ---------------------------------------------------------------- the CLI
def load_list(path):
    """A list snapshot the run fetched: its own JSON with list_id, ref, edition and entries; sha256 is of the file read."""
    import hashlib
    raw = Path(path).read_bytes()
    j = json.loads(raw)
    j['sha256'] = hashlib.sha256(raw).hexdigest()
    return j


def load_removed(path):
    """catalog/removed.json: [{set, version, removed, move_to}] -> {'<set>@<version>': (removed, move_to)}"""
    p = Path(path) if path else HERE.parent / 'catalog' / 'removed.json'
    if not p.exists():
        return {}
    return {f"{e['set']}@{e['version']}": (e['removed'], e['move_to']) for e in json.loads(p.read_text())}


def build(args_sets, policy, root, thr_override=None, held=False, overlays=(), ranked=(), lists=None, today=None,
          removed=None):
    """args_sets: the screening sets on SETS: plus any ranked ethical set; overlays: the sets on OVERLAYS:."""
    both = [r for r in ranked if r in overlays]
    if both:
        raise PolicyError(f'(2) {both[0]} is ranked and still on OVERLAYS: a ranked ethical set leaves OVERLAYS:')
    sets = find_sets(root, args_sets) if args_sets else {}
    args_sets = [x for x in args_sets if x in sets]          # a layer is merged into its parent's column, never a lead
    ov = find_sets(root, overlays) if overlays else {}
    if not args_sets:
        tree, thr = None, None
    elif policy in ('single',) or len(args_sets) == 1:
        tree, thr = ('all', [('leaf', args_sets[0])], False), None
    else:
        tree, thr = check_policy(policy, args_sets, overlays, ranked)
        tree = expand_bare(tree, args_sets)
    return Ev(sets, tree, thr_override or thr, held, overlays={o: ov[o] for o in overlays}, lists=lists, today=today,
              ranked=ranked, removed=removed)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--check-policy')
    ap.add_argument('--plan', action='store_true')
    ap.add_argument('--summary')
    ap.add_argument('--policy')
    ap.add_argument('--company')
    ap.add_argument('--sets', default='')
    ap.add_argument('--overlays', default='')
    ap.add_argument('--ranked', default='')
    ap.add_argument('--held', action='store_true')
    ap.add_argument('--list', action='append', default=[])
    ap.add_argument('--today')
    ap.add_argument('--root', default=str(HERE / 'sets'))
    ap.add_argument('--removed')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    sets = [s for s in a.sets.split(',') if s]
    if a.selftest:
        sys.path.insert(0, str(HERE / 'tests'))
        import selftest_evaluate
        return selftest_evaluate.main()
    if a.check_policy is not None:
        try:
            t, thr = check_policy(a.check_policy, sets, [s for s in a.overlays.split(',') if s],
                                  [s for s in a.ranked.split(',') if s])
        except PolicyError as e:
            print(f'refused: {e}')
            return 2
        print(f'ok: {canonical(expand_bare(t, sets), thr)}')
        return 0
    if a.summary is not None:
        t, _ = check_policy(a.summary, sets)
        print(summary_line(t, sets))
        return 0
    ovs = [s for s in a.overlays.split(',') if s]
    rk = [s for s in a.ranked.split(',') if s]
    lists = {}
    for f in a.list:
        j = load_list(f)
        lists[j['list_id']] = j
    try:
        ev = build(sets + [r for r in rk if r not in sets], a.policy or 'all', a.root, held=a.held, overlays=ovs, ranked=rk,
                   lists=lists, today=a.today, removed=load_removed(a.removed))
    except PolicyError as e:
        print(f'refused: {e}')
        return 2
    if a.plan:
        for lead, b, f, d in ev.plan():
            print(f'{lead}\t{b}\t{f}\t{d}')
        return 0
    if a.company:
        co = json.loads(Path(a.company).read_text())
        print(json.dumps(ev.run(co), indent=1, ensure_ascii=False))
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
