#!/usr/bin/env python3
"""criteria/tools/set_lint.py: three structural checks on one set package, run BEFORE the verifier (deterministic, offline, no model).

Usage:  python3 set_lint.py <criteria/sets/<id>/<ver>/>  [--design <design.md>]    one line per finding; exit 1 on any finding, 0 clean
        python3 set_lint.py --selftest                                              the lint's own tests and mutants

The six checks (every finding line starts with its code, the block, the term and the cause):
  Q-UNUSED     a quoted question or interim (an id such as NTASIS-Q4) that the package's notes, citations (or the design file, with
               --design) name, but no block in blocks.json mentions; and an open term in blocks.json whose interim names an item
               (a registry line) or a rate that no field of its own block holds, unless the interim says `unscreened`
               (explicitly listed as not screened). An interim sentence saying a line is "not added", "left out", "excluded" is a
               statement that it is not counted: it is not required in the numerator.
  NUM-SHORT    a ratio block's numerator (`numerator_lines` plus the lines of `open_lines`) lacks a registry line its own
               numerator interim names (an identifier, a sub-class phrase such as "lease receivables", or a distinctive word of a
               line's name such as "notes"), unless that interim says `unscreened`.
  NUM-QUOTE    a number a block states (a threshold, a month count, a cap, a rate in its prose such as "7.5%" or "36 months") that
               no quote in the set's citations.json prints. Percent and fraction forms match (0.25 and 25%); a month count is not
               matched to a year count, and a spelled-out number is matched too (three, one third).
  OPEN-PASS    an open term (a Q-line) whose design reading (the set's expected_standard.md or standard_notes.md, or --design) is
               BORDERLINE or unscreened, but which the package lets PASS. Two causes, each a finding line: (1) the design names a
               ratio-block line (an identifier, or "undisclosed / unexplained revenue") that the block's numerator does not hold
               (numerator_lines plus open_lines), so a company reads PASS on a figure the design counts; (2) the design reading of a Q-line
               says BORDERLINE (or "decided only where both agree" on a field the engine does not apply, such as a window, a
               denominator or a class), but no `open_lines` entry carries that term id and none names it, so nothing holds a PASS.
               This class was behind all 9 MUST-FIX of sets 20-25 (VERIFY-b20.md).
  DEFAULT-LINE a ratio block (B1 debt, B2 interest-bearing cash and securities, B3 impermissible income) whose cited quotes count the line
               in general words ("from any source", "or otherwise", "of every kind", بكافة أنواعها, "interest-bearing cash & securities") must
               hold each default registry line of its kind: in numerator_lines, in open_lines, in excluded_lines, in a
               `default_line_exclusions` map {line: a quote of the set that excludes it}, or named by an open term whose interim says
               `unscreened`. Also: (1) an open term on a notes-only block that the design ties to a ratio sub-block ("B2b ...") sitting on
               another block (EDGE-Q4 on B9: the engine never prints it); (2) an open term whose interim says a proposed or
               not-in-the-registry line is "not counted" while the design reads it both ways (TAUR-Q3): the term must say held or
               unscreened. Seen structurally: the sub-block id in the term text, and the "proposed line / not in the registry ... not
               counted" wording; whether a design reads a term both ways beyond that wording is not seen. This class was behind all 8 MUST-FIX of sets 26-31 (VERIFY-b26.md).
  ACT-SHORT    a B3 ratio block whose cited quotes count ALL non-permissible revenue ("all forms of revenue or income from non-permissible
               business activities", "من عنصر محرم", "قلّ الحرام فيه، أو كثر") must hold each revenue line of the set's activity block
               (B7: the rev_* lines its sectors and notes name; "tobacco" also reads rev_tobacco_retail, "advertising" rev_ads_impermissible_clients,
               "narcotics" rev_cannabis_recreational) in numerator_lines, excluded_lines, or `default_line_exclusions` with a quote the set prints. An
               open_lines hold does not meet it (the quote already counts the line, so it is not read two ways) unless an open term lists it
               `unscreened`. This class was behind both MUST-FIX of sets 32-35 (VERIFY-b32.md: bse500-shariah B3, hfc-palestine B3).
Tuned only on the registry (criteria/blocks.json `lines`) and the set's own files; no set or ticker id appears in this code.
"""
import json
import os
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTRY = HERE.parent / 'blocks.json'
MUTANT = os.environ.get('SET_LINT_MUTANT', '')

RATIO = ('B1', 'B2', 'B3', 'B10')
NEG = re.compile(r'\b(not added|not counted|left out|are left out|excluded|not included|is not|are not|never counted)\b', re.I)
SKIP_FIELDS = {'cites', 'open_lines_cites', 'hierarchy_cites', 'term_id', 'url', 'reference', 'label', 'quote', 'source', 'sources',
             'verified', 'set', 'block', 'status', 'tier', 'where', 'header', 'hierarchy', 'superseded_by', 'basis', 'standard',
             'published', 'reading', 'registry', 'about'}
QTY_FIELDS = {'threshold', 'entry_threshold', 'exit_threshold', 'months', 'cap', 'rate', 'days', 'limit', 'ceiling', 'floor', 'max',
            'min', 'buffer_pct', 'percent', 'years'}
WORDNUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10,
           'eleven': 11, 'twelve': 12, 'fifteen': 15, 'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'ninety': 90,
           'half': 0.5, 'third': 1 / 3, 'quarter': 0.25, 'fifth': 0.2, 'tenth': 0.1, 'hundred': 100, 'zero': 0}
QTY_PAT = re.compile(r'(?<![\w.-])(\d+(?:[.,]\d+)*)\s*(%|percent|per cent|months?|years?|days?|bps|basis points|times)(?![A-Za-z])', re.I)
PCT_NUM = re.compile(r'(?<![\w.])(\d+(?:\.\d+)?)\s*(?:%|percent|per cent)', re.I)


def words(s):
    return re.findall(r'[a-z0-9]+', s.lower())


def stem(w):
    if w.endswith('ies') and len(w) > 4:
        return w[:-3] + 'y'
    if w.endswith('s') and not w.endswith('ss') and len(w) > 3:
        return w[:-1]
    return w


def registry():
    r = json.loads(REGISTRY.read_text())
    return r['lines']


def line_vocab(lines):
    """Per registry line: its name as a phrase, its sub-class phrase, and its distinctive words (a word of its name that
    occurs in at most 2 line names and is not a plain connective). Derived from the registry only."""
    count = {}
    for n in lines:
        for w in set(stem(x) for x in n.split('_')):
            count[w] = count.get(w, 0) + 1
    stop = {'and', 'of', 'the', 'other', 'total', 'fixed', 'rent', 'price', 'net', 'a', 'in', 'on', 'for', 'to', 'non', 'held', 'issued', 'paid', 'owned', 'related', 'party', 'unspecified', 'interest', 'bearing'}
    generic = {stem(x) for m in lines.values() for k in ('sub_class', 'screen_class') if m.get(k) for x in m[k].split('_')}
    stop |= generic
    voc = {}
    for n, meta in lines.items():
        dist = {w for w in (stem(x) for x in n.split('_')) if count[w] <= 1 and w not in stop and len(w) > 3}
        voc[n] = {'phrase': ' '.join(stem(x) for x in n.split('_')),
                  'sub': ' '.join(stem(x) for x in meta['sub_class'].split('_')) if meta.get('sub_class') and len(meta['sub_class'].split('_')) >= 2 else None,
                  'subid': meta.get('sub_class'),
                  'dist': dist}
    return voc


POS_CUE = re.compile(r'\b(counted|included|computed|added|plus|read|count)\b')
NEG_AFTER = re.compile(r'\b(out|excluded|not|nor|never|none)\b')
NEG_BEFORE = re.compile(r'\b(not|nor|never|no|without|excluding|except)\s+(?:\w+\s+){0,2}$')


def named_lines(text, voc):
    """The registry lines an interim names and requires: by identifier, by its name or sub-class phrase, or by a word that only
    that line's name has. A mention a "not added" / "left out" / "nor" / "... out" cue covers is not a requirement, and a worked
    example (a sentence with "EX-" or "Worked") is skipped."""
    out = set()
    for sent in re.split(r'(?<=[.;])\s', text):
        if re.search(r'EX-|Worked', sent):
            continue
        low = sent.lower()
        mentions = []        # (position, line)
        masked = low
        for m in re.finditer(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)+', low):
            if m.group(0) in voc:
                mentions.append((m.start(), m.group(0)))
            masked = masked[:m.start()] + ' ' * (m.end() - m.start()) + masked[m.end():]
        toks = [(m.start(), stem(m.group(0))) for m in re.finditer(r'[a-z0-9]+', masked)]
        needles = []
        for n, v in voc.items():
            needles.append((v['phrase'].split(), n))
            if v['sub']:
                needles.append((v['sub'].split(), 'sub:' + v['subid']))
            needles.extend(([d], n) for d in v['dist'])
        used = set()
        for seq, n in sorted(needles, key=lambda x: -len(x[0])):
            k = len(seq)
            for i in range(len(toks) - k + 1):
                if [w for _, w in toks[i:i + k]] == seq and not used & set(range(i, i + k)):
                    used |= set(range(i, i + k))
                    mentions.append((toks[i][0], n))
        for st, n in mentions:
            before, after = low[:st], low[st + 1:]
            nxt = POS_CUE.search(after)
            seg = after[:nxt.start()] if nxt else after
            seg = re.split(r'[;(]', seg)[0]
            if NEG_AFTER.search(seg) or NEG_BEFORE.search(before[-30:]):
                continue
            out.add(n)
    return out


def missing(named, held, voc):
    """The named lines the numerator lacks. A sub-class mention ("lease receivables") is met by any one member of the class."""
    out = []
    for n in sorted(named):
        if n.startswith('sub:'):
            if not any(voc[m]['subid'] == n[4:] for m in held if m in voc):
                out.append(n[4:] + ' (a sub-class: no line of it)')
        elif n not in held:
            out.append(n)
    return out


def clauses(text):
    return [text]


def fnum(s):
    return float(s.replace(',', ''))


def quote_numbers(text):
    """Every number a quote prints, as a set of floats: digits, percent forms, and spelled-out numbers."""
    nums = set()
    for m in re.finditer(r'(?<![\w.])(\d+(?:[.,]\d+)*)', text):
        try:
            nums.add(round(fnum(m.group(1)), 6))
        except ValueError:
            pass
    low = text.lower()
    for w, x in WORDNUM.items():
        if re.search(r'\b' + w + r's?\b', low):
            nums.add(round(float(x), 6))
    for pat, mo in ((r'semi-?annual|half-?year|twice a year|every six months', 6), (r'\bannual|once a year|yearly|every year|each year', 12),
                    (r'quarterly|every quarter', 3), (r'\bmonthly|every month', 1)):
        if re.search(pat, low):
            nums.add(float(mo))
    for m in re.finditer(r'\b(one|a)\s*[- ]?\s*(half|third|quarter|fifth|tenth)\b', low):
        nums.add(round(WORDNUM[m.group(2)] * 100, 6))
    for m in re.finditer(r'\b(\w+)\s+(?:consecutive\s+|successive\s+)?(quarters)\b', low):
        if m.group(1) in WORDNUM or m.group(1).isdigit():    # a span in months: "two consecutive quarters" is 6 months
            k = WORDNUM.get(m.group(1)) or int(m.group(1))
            nums.add(float(k * 3))
    for m in re.finditer(r'\b(\w+)[- ](thirds|quarters|fifths)\b', low):
        if m.group(1) in WORDNUM:
            nums.add(round(WORDNUM[m.group(1)] / {'thirds': 3, 'quarters': 4, 'fifths': 5}[m.group(2)] * 100, 6))
    return nums


def block_numbers(v, strict=False):
    """[(path, number, kind)] the numbers a block states: numeric leaves under quantity keys, and quantities in its prose."""
    out = []

    def walk(x, path, key):
        if isinstance(x, dict):
            for k, y in x.items():
                if k in SKIP_FIELDS or k.endswith('_cites'):
                    continue
                if k == 'open_terms':
                    for o in (y or []) if strict else []:
                        for kk in ('term', 'interim'):
                            walk(o.get(kk), f'{path}.open_terms[{o.get("term_id")}].{kk}', kk)
                    continue
                walk(y, f'{path}.{k}', k)
        elif isinstance(x, list):
            for i, y in enumerate(x):
                walk(y, f'{path}[{i}]', key)
        elif isinstance(x, bool):
            return
        elif isinstance(x, (int, float)):
            if key in QTY_FIELDS:
                out.append((path, float(x), 'value'))
        elif isinstance(x, str):
            for sent in re.split(r'(?<=[.;]) ', x):
                if re.search(r'EX-|Worked', sent):
                    continue
                for m in QTY_PAT.finditer(sent):
                    out.append((path, fnum(m.group(1)), m.group(2).lower()))

    walk(v, v.get('block', '?'), '')
    return out


def number_in_quotes(n, kind, qnums):
    cands = {round(n, 6)}
    if kind in ('value', '%', 'percent', 'per cent') or kind == 'value':
        cands |= {round(n * 100, 6), round(n / 100, 6)}
    if kind in ('%', 'percent', 'per cent'):
        cands |= {round(n / 100, 6)}
    if n < 1.0001 and kind == 'value':
        cands.add(round(n * 100, 6))
    for c in list(cands):
        # a ceiling printed as a repeating decimal ("33.333%") against a one-third quote
        if abs(c - 33.333) < 0.01 or abs(c - 33.3333) < 0.01 or abs(c - 0.33333) < 0.001:
            cands.update({round(100 / 3, 6), 33.0, 33.3})
    if any(abs(c - q) < 1e-6 for c in cands for q in qnums):
        return True
    if kind in ('%', 'percent', 'per cent'):
        # a derived figure: a quoted threshold with a quoted percent added or taken off (a buffer), or a quoted share's complement
        for q in qnums:
            if 0 < q <= 1000:
                for pc in qnums:
                    if 0 < pc <= 100 and any(abs(c - round(q * (1 + sg * pc / 100), 6)) < 0.051 for c in cands for sg in (1, -1)):
                        return True
                if any(abs(c - (100 - q)) < 1e-6 for c in cands):
                    return True
    return False


def ruling_numbers(pkg, v):
    """The numbers printed in the package ruling (`threshold_decided_by.ruling`) that decides this block's threshold, when that
    ruling file exists and names the block in its `attaches_to` row. A number word the quotes carry only in another script
    (ثلث, one third) has no digits in any quote; the ruling is where the package says what it is, and check_package reads it."""
    name = (v.get('threshold_decided_by') or {}).get('ruling')
    f = Path(pkg) / 'rulings' / f'{name}.md' if name and re.fullmatch(r'[\w-]+', str(name)) else None
    if not f or not f.is_file():
        return set()
    text = f.read_text()
    row = re.search(r'^\|\s*attaches_to\s*\|([^\n]*)', text, re.M)
    if row and not re.search(r'\b' + re.escape(v['block']) + r'\b', row.group(1)):
        return set()
    return quote_numbers(text)


def rate_held(blocks, term, rate):
    """True when some block holds the rate outside the term's own text: a numeric leaf (0.025 or 2.5), or prose "2.5%"."""
    cands = {round(rate, 6), round(rate / 100, 6)}

    def walk(x, skip):
        if isinstance(x, dict):
            for k, y in x.items():
                if x is term or k in ('cites', 'quote'):
                    continue
                if walk(y, skip):
                    return True
        elif isinstance(x, list):
            return any(walk(y, skip) for y in x)
        elif isinstance(x, (int, float)) and not isinstance(x, bool):
            return round(float(x), 6) in cands
        elif isinstance(x, str):
            return any(abs(float(m.group(1)) - rate) < 1e-9 for m in PCT_NUM.finditer(x))
        return False
    return walk(blocks['values'], None)


UNDISCLOSED = re.compile(r'undisclosed|not disclose|does not (?:explain|disclose|split)|unexplained|no breakdown|unclear (?:earnings|profits|income)', re.I)
BORDER = re.compile(r'BORDERLINE')
NOT_APPLIED = re.compile(r'not computed|no [A-Za-z ]{0,20}(?:denominator|window)', re.I)
def engine_rule(text):
    """evaluate.py's interim_rule, restated: the interims the engine applies mechanically (anything else is `unapplied`)."""
    t = (text or '').lower()
    if 'candidate window' in t:
        return 'candidates'
    if 'both readings' in t or 'each reading' in t:
        return 'both_readings'
    if t.startswith('counted'):
        return 'counted'
    return 'unscreened' if (not t or 'unscreened' in t) else 'unapplied'


HOLD_FIELDS = ('windows', 'class', 'numerator_lines', 'denominator')    # fields whose reading the engine does not decide alone


def design_sentences(pkg, design):
    """The set's design reading as lines: its expected_standard.md and standard_notes.md, and the --design file when given."""
    out = []
    for f in (Path(pkg) / 'expected_standard.md', Path(pkg) / 'standard_notes.md') + ((Path(design),) if design else ()):
        if f.is_file():
            out += [x for x in f.read_text().splitlines() if x.strip()]
    return out


def open_pass(pkg, blocks, design, voc, lines):
    """OPEN-PASS: a Q-line whose design reading is BORDERLINE or unscreened, but which the package lets PASS (the class behind
    all 9 MUST-FIX of sets 20-25). (1) a line the design names for a ratio block that the block's numerator lacks; (2) a Q-line
    whose design reading says BORDERLINE, held by no `open_lines` entry (so the engine has nothing to hold a PASS with)."""
    if MUTANT == 'no-open-pass' or blocks.get('extends'):
        return []    # a layer on a parent (topic-rulings) inherits the parent's numerators
    rows = design_sentences(pkg, design)
    if not rows:
        return []
    out = []
    ratio = {v['block']: v for v in blocks['values'] if v.get('block') in RATIO and v.get('status') == 'defined'}
    held = {}
    holders = []
    for b, v in ratio.items():
        ol = v.get('open_lines') if isinstance(v.get('open_lines'), dict) else {}
        held[b] = set(v.get('numerator_lines') or []) | set(ol.get('lines') or []) | set(v.get('expense_lines') or [])
        if ol:
            holders.append(ol.get('term_id', '') + ' ' + (ol.get('interim') or ''))
    holder_blob = ' '.join(holders)
    # (1) a line the design names for a ratio block, absent from that block's numerator
    seen = set()
    for row in rows:
        if re.search(r'EX-|Worked', row):
            continue
        named = {n for n in named_lines(row, voc) if not n.startswith('sub:') and re.search(r'(?<![\w])' + n + r'(?![\w])', row)}    # by identifier only
        if UNDISCLOSED.search(row) and 'B3' in ratio and 'income_other_unexplained' in lines:
            named.add('income_other_unexplained')
        for n in sorted(named):
            blk = lines.get(n, {}).get('block') or []
            if lines.get(n, {}).get('sub_class') != 'revenue_classification':
                continue    # only a classification line (a registry line whose count is itself the open question)
            if len(blk) == 1 and blk[0] in ratio and n not in held[blk[0]] and (blk[0], n) not in seen:
                v = ratio[blk[0]]
                if any('unscreened' in (t.get('interim') or '').lower() and n in (t.get('interim') or '') for t in v.get('open_terms') or []):
                    continue
                seen.add((blk[0], n))
                out.append(f'OPEN-PASS {blk[0]} {n}: the design names it, but {blk[0]}\'s numerator_lines and open_lines lack it, so a company reads PASS on a figure the design counts or holds')
    # (2) a Q-line whose design reading says BORDERLINE (or both-agree) and nothing holds a PASS for it
    for b, v in ratio.items():
        for t in v.get('open_terms') or []:
            tid = t.get('term_id', '')
            if not tid or t.get('field') not in HOLD_FIELDS or 'unscreened' in (t.get('interim') or '').lower():
                continue
            reading = [r for r in rows if re.search(r'while ' + re.escape(tid) + r' is OPEN', r) and re.search(r'\b' + b + r':', r)]
            if not (any(BORDER.search(r) for r in reading) or (reading and NOT_APPLIED.search(t.get('interim') or ''))):
                continue
            if tid in holder_blob:
                continue
            if t.get('field') != 'numerator_lines' and engine_rule(t.get('interim')) != 'unapplied':
                continue    # an interim the engine applies itself (both readings, candidate windows) decides the verdict
            out.append(f'OPEN-PASS {b} {tid}: its design reading is BORDERLINE (or the term says the engine does not compute it) on field "{t.get("field")}", but no open_lines entry in the package carries {tid}, so a PASS is not held')
    return out


DEFAULT_LINES = {'B1': ('loans', 'related_party_debt_interest_bearing', 'supply_chain_finance_conventional'),
                 'B2': ('cash_non_earning', 'deposits_interest_bearing', 'commercial_paper', 'debt_securities'),
                 'B3': ('rev_interest', 'gain_noncompliant_derivatives')}
GENERAL = {'B1': re.compile(r'of every kind|all kinds|any kind|all (?:forms|types) of|بكافة أنواع|بكافة الأنواع|بجميع أنواع|بكل أنواع', re.I),
           'B2': re.compile(r'interest[- ]bearing cash|cash (?:&|and) securities|all interest[- ]bearing|any interest[- ]bearing|of every kind|بكافة أنواع|بجميع أنواع', re.I),
           'B3': re.compile(r'from any source|or otherwise|or other (?:sources|means)|any (?:non-?compliant|haram|impermissible|prohibited)|other haram|all (?:other )?(?:haram|impermissible)|any revenue|من مختلف المصادر|أو غير ذلك|أي\s+[إا]يرادات|مصادر أخرى|أي دخل|بكافة أنواع', re.I)}
BIDI = re.compile('[\u202a-\u202e\u200e\u200f\u2066-\u2069]')
TERM_SUB = re.compile(r"^\s*B(\d+)[a-z]\b")
PROPOSED = re.compile(r'proposed line|not in the registry|not a registry line|no registry line')
NOT_COUNTED = re.compile(r'\b(?:is|are) not counted|\bnot counted\b')


def default_line(pkg, blocks, cit, lines):
    """DEFAULT-LINE: see the module docstring."""
    if MUTANT == 'no-default-line' or blocks.get('extends'):
        return []
    quotes = {c.get('id'): c.get('quote', '') for c in cit.get('citations', [])}
    allq = ' '.join(quotes.values())
    out = []
    for v in blocks['values']:
        b = v.get('block')
        if v.get('status') != 'defined':
            continue
        ol = v.get('open_lines') if isinstance(v.get('open_lines'), dict) else {}
        terms = v.get('open_terms') or []
        if b in DEFAULT_LINES and v.get('numerator_lines') is not None:
            ids = list(v.get('cites') or []) + [c for t in terms for c in (t.get('cites') or [])]
            text = BIDI.sub('', ' '.join(quotes.get(i, '') for i in ids))
            m = GENERAL[b].search(text)
            if m:
                ex = v.get('default_line_exclusions') if isinstance(v.get('default_line_exclusions'), dict) else {}
                held = set(v.get('numerator_lines') or []) | set(ol.get('lines') or []) | set(v.get('excluded_lines') or [])
                held |= {n for n, q in ex.items() if q and q.strip() and q.strip() in allq}
                for t in terms:
                    if 'unscreened' in (t.get('interim') or '').lower():
                        held |= set(re.findall(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)+', t.get('interim') or ''))
                for n in DEFAULT_LINES[b]:
                    if n in lines and n not in held:
                        out.append(f'DEFAULT-LINE {b} {n}: the source counts the block in general words ("{m.group(0)}"), but numerator_lines, open_lines, excluded_lines and default_line_exclusions lack {n}, and no open term names it unscreened')
        for t in terms:
            tid, it = t.get('term_id', '?'), t.get('interim') or ''
            sm = TERM_SUB.match(t.get('term') or '')
            if sm and sm.group(1) != b[1:] and MUTANT != 'no-default-line-sub':
                out.append(f'DEFAULT-LINE {b} {tid}: the term is a sub-block of B{sm.group(1)} ("{(t.get("term") or "")[:40]}") but sits on {b}, which the engine does not print as a ratio, so its test is silent in every verdict; move it to B{sm.group(1)}')
            pm = PROPOSED.search(it)
            both = re.search(r'both readings', it, re.I) and not pm
            if (pm or both) and MUTANT != 'no-default-line-notcounted':
                tail = it[pm.end():] if pm else re.sub(r'counted and not counted', '', it)
                if NOT_COUNTED.search(tail) and not re.search(r'\bheld\b|unscreened', it, re.I):
                    out.append(f'DEFAULT-LINE {b} {tid}: a proposed or unregistered line is written "not counted", so a PASS reads on a figure the design counts in one reading; write it held (BORDERLINE) or unscreened')
    return out


ALL_REV = re.compile(r'all (?:forms|types|kinds) of (?:revenue|income)|(?:all|any|every) (?:other )?non-?(?:permissible|compliant|halal)\s+(?:revenue|income)|any (?:haram|impermissible|prohibited) (?:revenue|income)|من عنصر محرم|قل الحرام فيه|او كثر|قليله وكثيره', re.I)
ACT_SYN = {'cannabis': ('narcotic', 'drug', 'cannabis', 'marijuana'), 'adult': ('adult', 'vulgar', 'pornograph', 'obscen'),
           'ads': ('advertis',), 'insurance': ('insurance',), 'gold': ('gold',),
           'weapons': ('weapon',), 'prisons': ('prison',), 'lending': ('lending', 'payday')}
ACT_SKIP = {'core', 'interest', 'late', 'services', 'rent', 'impermissible', 'music', 'defence', 'food', 'advertising'}


def norm_text(s):
    """NFKC, no marks or bidi controls, folded Arabic letter forms (the PDF text layers print presentation forms)."""
    s = unicodedata.normalize('NFKC', s)
    s = ''.join(c for c in s if not unicodedata.category(c).startswith('M'))
    s = re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069\u0640]', '', s)
    return re.sub('[إأآ]', 'ا', s).translate(str.maketrans('یکىة', 'يكيه'))


def act_lines(b7, lines):
    """The revenue lines a set's activity block (B7: `sectors`, `notes`, `entries`) names: each registry rev_* line (and the B3 retail /
    ads-to-client lines of an activity) whose first name word, or a synonym, is in a sentence of B7 that does not say it is not named."""
    parts = []
    for k in ('sectors', 'notes', 'entries', 'activities'):
        x = b7.get(k)
        parts += [json.dumps(y, ensure_ascii=False) if not isinstance(y, str) else y for y in (x if isinstance(x, list) else [x] if x else [])]
    text = ' . '.join(parts).lower()
    keep = [c for c in re.split(r'(?<=[.;])\s', text) if not re.search(r'\bnot (?:named|screened|counted)|never named|no exceptions', c)]
    text = ' '.join(keep)
    out = set()
    for n in lines:
        if not n.startswith('rev_'):
            continue
        w = n.split('_')[1]
        if w in ACT_SKIP:
            continue
        keys = ACT_SYN.get(w, ()) + (w[:6],)
        if any(re.search(r'\b' + re.escape(k), text) for k in keys):
            out.add(n)
    return out


def act_short(pkg, blocks, cit, lines):
    """ACT-SHORT: see the module docstring."""
    if MUTANT == 'no-act-short' or blocks.get('extends'):
        return []
    quotes = {c.get('id'): c.get('quote', '') for c in cit.get('citations', [])}
    vals = {v.get('block'): v for v in blocks['values'] if v.get('status') == 'defined'}
    b7, b3 = vals.get('B7'), vals.get('B3')
    if not b7 or not b3 or b3.get('numerator_lines') is None:
        return []
    terms = b3.get('open_terms') or []
    ids = list(b3.get('cites') or []) + list(b3.get('open_lines_cites') or []) + [c for t in terms for c in (t.get('cites') or [])]
    text = norm_text(' '.join(quotes.get(i, '') for i in ids))
    m = ALL_REV.search(text)
    if not m:
        return []
    allq = ' '.join(quotes.values())
    ol = b3.get('open_lines') if isinstance(b3.get('open_lines'), dict) else {}
    ex = b3.get('default_line_exclusions') if isinstance(b3.get('default_line_exclusions'), dict) else {}
    held = set(b3.get('numerator_lines') or []) | set(b3.get('excluded_lines') or [])
    held |= {n for n, q in ex.items() if q and q.strip() and q.strip() in allq}
    # a line held only in open_lines does not meet a quote that already counts it: the source is not read two ways
    for t in terms:
        if 'unscreened' in (t.get('interim') or '').lower() or 'unscreened' in (ol.get('interim') or '').lower() and t.get('term_id') == ol.get('term_id'):
            held |= set(re.findall(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)+', t.get('interim') or ''))
    short = sorted(n for n in act_lines(b7, lines) if n not in held)
    if not short:
        return []
    return [f'ACT-SHORT B3 {", ".join(short)}: the cited quote counts all non-permissible revenue ("{m.group(0)}"), and B7 lists these activities, but numerator_lines, excluded_lines and default_line_exclusions (a quote the set prints) lack them, and open_lines holds only a line an open term lists unscreened']


def lint(pkg, design=None, strict=False):
    pkg = Path(pkg)
    blocks = json.loads((pkg / 'blocks.json').read_text())
    cit = json.loads((pkg / 'citations.json').read_text())
    quotes = [c.get('quote', '') for c in cit.get('citations', [])]
    lines = registry()
    voc = line_vocab(lines)
    out = []
    sid = blocks.get('set', pkg.parent.name)
    blob = json.dumps(blocks, ensure_ascii=False)

    qn_all = set()
    for q in quotes:
        qn_all |= quote_numbers(q)
    # ---- (a) every quoted question / interim is used by a block, or listed unscreened
    qids = set()
    prefixes = {t.get('term_id', '').rsplit('-Q', 1)[0] for v in blocks['values'] for t in (v.get('open_terms') or [])
                if '-Q' in t.get('term_id', '')}
    for f in ('standard_notes.md', 'citations.json') + (() if design is None else ()):
        p = pkg / f
        if p.is_file():
            qids |= set(re.findall(r'\b[A-Z]+-Q\d+\b', p.read_text()))
    if design:
        qids |= set(re.findall(r'\b[A-Z]+-Q\d+\b', Path(design).read_text()))
    for q in sorted(qids, key=lambda x: (x.rsplit('-Q', 1)[0], int(x.rsplit('-Q', 1)[1]))):
        if not re.search(re.escape(q) + r'(?!\w)', blob) and MUTANT != 'no-q-unused':
            out.append(f'Q-UNUSED {q}: named in the notes, citations or design but no block in blocks.json mentions it, and it is not listed unscreened')

    for v in blocks['values']:
        b = v['block']
        if v.get('status') != 'defined':
            continue
        own = dict(v)
        terms = own.pop('open_terms', None) or []
        own_blob = json.dumps(own, ensure_ascii=False)
        nlines = set(v.get('numerator_lines') or []) | set(v.get('expense_lines') or [])      # a B3's second part is held too
        ol = v.get('open_lines')
        olines = set(ol.get('lines', [])) if isinstance(ol, dict) else set()
        for t in terms:
            tid, fld, it = t.get('term_id', '?'), t.get('field'), t.get('interim') or ''
            unscreened = 'unscreened' in it.lower()
            named = named_lines(it, voc)
            # (b) a ratio block's numerator holds every line its own numerator interim names
            if b in RATIO and fld == 'numerator_lines' and not unscreened and MUTANT != 'no-num-short':
                short = missing(named, nlines | olines, voc)
                if short:
                    out.append(f'NUM-SHORT {b} {tid}: numerator interim names {", ".join(short)}, which neither numerator_lines nor open_lines holds')
            # (a) any other open term: an item or a rate it names is held by some field of its own block, or it is unscreened
            elif not unscreened and fld not in ('sectors', 'test', 'rules', 'entries', 'conduct') and MUTANT != 'no-q-unused':
                if fld not in ('numerator_lines',):
                    miss = sorted(n for n in named if not n.startswith('sub:') and n in re.findall(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)+', it) and n not in own_blob)
                    if miss:
                        out.append(f'Q-UNUSED {b} {tid}: its interim names {", ".join(miss)}, held by no field of {b} and not listed unscreened')
            for m in PCT_NUM.finditer(' '.join(c for c in re.split(r'(?<=[.;]) ', it) if not re.search(r'EX-|Worked', c))):
                if unscreened or MUTANT == 'no-q-unused' or not strict:
                    break
                rate = float(m.group(1))
                if not rate_held(blocks, t, rate) and not number_in_quotes(rate, '%', qn_all):
                    out.append(f'Q-UNUSED {b} {tid}: its interim names the rate {m.group(1)}%, which no block holds and it is not listed unscreened')
                    break
    # ---- (c) every number a block states is inside a quote of the set
    qn = set()
    for q in quotes:
        qn |= quote_numbers(q)
    if MUTANT != 'no-num-quote':
        for v in blocks['values']:
            if v.get('status') == 'absent':
                continue
            seen = set()
            ruled = ruling_numbers(pkg, v) if MUTANT != 'no-ruling' else set()
            for path, n, kind in block_numbers(v, strict):
                if (n, kind) in seen:
                    continue
                seen.add((n, kind))
                if path.endswith('.threshold') and number_in_quotes(n, kind, ruled):
                    continue    # the package rules a number word (ثلث = one third) as this value: the ruling prints it
                if not number_in_quotes(n, kind, qn):
                    out.append(f'NUM-QUOTE {v["block"]} {path}: {n:g} {kind if kind != "value" else ""} is in no quote of {sid}'.replace('  ', ' '))
    out += open_pass(pkg, blocks, design, voc, lines)
    out += default_line(pkg, blocks, cit, lines)
    out += act_short(pkg, blocks, cit, lines)
    return out


def main(argv):
    if argv[:1] in (['-h'], ['--help']):
        print(__doc__); return 0
    if '--selftest' in argv:
        with tempfile.TemporaryDirectory(prefix='set_lint_') as tempfile.tempdir:      # its test packages go when it ends
            return selftest()
    args = [a for a in argv if not a.startswith('--')]
    design = argv[argv.index('--design') + 1] if '--design' in argv else None
    if design in args:
        args.remove(design)
    if len(args) != 1:
        print(__doc__)
        return 2
    found = lint(args[0], design, '--strict' in argv)
    for f in found:
        print(f)
    return 1 if found else 0


FINISHED = ('cmda-maldives', 'sec-srilanka', 'tkbb-shares', 'bbi-sase', 'nifty-tasis')   # the sets whose verifier fixes are in; the selftest bar


def selftest():
    import copy
    import subprocess
    sets = HERE.parent / 'sets'
    ok = True

    def say(name, good, why=''):
        nonlocal ok
        ok = ok and good
        print(('ok   ' if good else 'FAIL ') + name + (f' ({why})' if why and not good else ''))

    # 1. every shipped set is clean
    for p in sorted(sets.glob('*/*/blocks.json')):
        r = lint(p.parent)
        if p.parent.parent.name in FINISHED:
            say(f'clean {p.parent.parent.name}', not r, '; '.join(r[:3]))
        else:
            print(f'info {p.parent.parent.name}: {len(r)} finding(s) (not in the finished-set bar)' + ''.join(f'\n       {x[:150]}' for x in r))
    # 2. a mutant of nifty-tasis per class is caught
    src = sets / 'nifty-tasis' / '0.1.0'

    def with_pkg(edit):
        d = Path(tempfile.mkdtemp(prefix='set_lint_'))
        for f in ('blocks.json', 'citations.json', 'standard_notes.md'):
            (d / f).write_text((src / f).read_text())
        b = json.loads((d / 'blocks.json').read_text())
        edit(b)
        (d / 'blocks.json').write_text(json.dumps(b))
        return d

    def b_of(b, name):
        return next(v for v in b['values'] if v['block'] == name)

    def drop_open_lines(b):
        b_of(b, 'B3').pop('open_lines')
        for t in b_of(b, 'B3')['open_terms']:
            if t['term_id'] == 'NTASIS-Q2':
                t['interim'] = t['interim'].replace('unscreened on the imputed return: ', '').replace('unscreened', 'unapplied')

    def short_b10(b):
        b_of(b, 'B10')['numerator_lines'] = [x for x in b_of(b, 'B10')['numerator_lines'] if x != 'loans_and_notes_receivable']

    def sale_36(b):
        b_of(b, 'B6')['sale_timing'] = {'months': 36, 'text': 'a status lapses after at most 3 years from the report'}

    def orphan_q(b):
        for v in b['values']:
            for t in v.get('open_terms') or []:
                if t['term_id'] == 'NTASIS-Q12':
                    t['term_id'] = 'NTASIS-Q12x'
        b_of(b, 'B9')['notes'] = [n.replace('NTASIS-Q12', 'NTASIS-Q12x') for n in b_of(b, 'B9').get('notes', [])]
    for name, edit, code in (('B3 numerator drops the lines Q2 names', drop_open_lines, 'NUM-SHORT'),
                             ('B10 numerator short of Q10', short_b10, 'NUM-SHORT'),
                             ('B6 36 months in no quote', sale_36, 'NUM-QUOTE'),
                             ('Q12 named in notes but no block mentions it', orphan_q, 'Q-UNUSED')):
        d = with_pkg(edit)
        (d / 'standard_notes.md').write_text((d / 'standard_notes.md').read_text() + '\nNTASIS-Q12 see B9.\n')
        r = lint(d)
        say(f'mutant caught: {name}', any(x.startswith(code) for x in r), f'got {r[:2]}')
    # 3. the lint's own mutants (a check switched off lets the defect through)
    for mut, edit in (('no-num-short', short_b10), ('no-num-quote', sale_36), ('no-q-unused', orphan_q)):
        os.environ['SET_LINT_MUTANT'] = mut
        global MUTANT
        MUTANT = mut
        d = with_pkg(edit)
        (d / 'standard_notes.md').write_text((d / 'standard_notes.md').read_text() + '\nNTASIS-Q12 see B9.\n')
        r = lint(d)
        MUTANT = ''
        os.environ.pop('SET_LINT_MUTANT', None)
        say(f'lint mutant {mut} is caught by the case above', not r, 'it still flagged')
    # 3b. OPEN-PASS (the class behind the 9 MUST-FIX of sets 20-25) and a package ruling for a number word
    def design_row(rows):
        def edit(d):
            (d / 'expected_standard.md').write_text('\n'.join(rows) + '\n')
        return edit

    def build(edit, after=None):
        d = with_pkg(edit)
        if after:
            after(d)
        return d

    def add_q99(b):
        b_of(b, 'B1').setdefault('open_terms', []).append({'term_id': 'NTASIS-Q99', 'field': 'windows', 'term': 'market cap date',
                                                           'interim': 'market cap at the balance-sheet date, and at the run date', 'cites': []})

    def undisclosed(d):
        (d / 'expected_standard.md').write_text('- B3: undisclosed other revenue is counted by caution (NTASIS-Q2)\n')

    def q99_row(d):
        (d / 'expected_standard.md').write_text('B1: while NTASIS-Q99 is OPEN, the market cap at two dates; otherwise BORDERLINE\n')

    def held_q99(b):
        add_q99(b)
        b_of(b, 'B1')['open_lines'] = dict(b_of(b, 'B1')['open_lines'], term_id='NTASIS-Q99')

    def ruled_threshold(b):
        b_of(b, 'B1')['threshold'] = 0.7777
        b_of(b, 'B1')['threshold_decided_by'] = {'tier': 'T1', 'source': 'a number word', 'label': 'translation', 'ruling': 'seven'}

    def ruling_file(d):
        (d / 'rulings').mkdir()
        (d / 'rulings' / 'seven.md').write_text('| term | seven sevenths |\n| attaches_to | B1 |\n| value | 0.7777 |\n')
    cases = (('design names undisclosed revenue, B3 numerator lacks income_other_unexplained', lambda b: None, undisclosed, 'OPEN-PASS B3', True),
             ('design reading BORDERLINE on a window, no open_lines holds it', add_q99, q99_row, 'OPEN-PASS B1 NTASIS-Q99', True),
             ('the same Q-line carried by an open_lines hold is clean', held_q99, q99_row, 'OPEN-PASS B1 NTASIS-Q99', False),
             ('a ruled number word (threshold 0.7777 in the ruling) is not NUM-QUOTE', ruled_threshold, ruling_file, 'NUM-QUOTE B1 B1.threshold', False),
             ('an unruled threshold 0.7777 is NUM-QUOTE', ruled_threshold, lambda d: None, 'NUM-QUOTE B1 B1.threshold', True))
    for name, edit, after, code, want in cases:
        r = lint(build(edit, after))
        say(f'{"caught" if want else "clean"}: {name}', any(x.startswith(code) for x in r) == want, f'got {r[:2]}')
    for mut, edit, after, code in (('no-open-pass', lambda b: None, undisclosed, 'OPEN-PASS B3'), ('no-open-pass', add_q99, q99_row, 'OPEN-PASS B1'),
                                   ('no-ruling', ruled_threshold, ruling_file, 'NUM-QUOTE B1')):
        MUTANT = mut
        r = lint(build(edit, after))
        MUTANT = ''
        say(f'lint mutant {mut} ({code}) changes the result', (not any(x.startswith(code) for x in r)) == (mut == 'no-open-pass'), f'got {r[:2]}')
    # 3c. DEFAULT-LINE (the class behind the 8 MUST-FIX of sets 26-31)
    def mini(edit):
        d = Path(tempfile.mkdtemp(prefix='set_lint_dl_'))
        cits = {'citations': [{'id': 'X-C1', 'quote': 'income of the company from any source, riba or otherwise, below 5% of revenue'}]}
        b3 = {'block': 'B3', 'status': 'defined', 'numerator_lines': ['rev_interest'], 'threshold': 0.05, 'cites': ['X-C1'], 'open_terms': []}
        b9 = {'block': 'B9', 'status': 'defined', 'open_terms': []}
        blocks = {'set': 'x', 'values': [b3, b9]}
        edit(blocks, b3, b9)
        (d / 'blocks.json').write_text(json.dumps(blocks))
        (d / 'citations.json').write_text(json.dumps(cits))
        return d

    def dl(edit):
        return [x for x in lint(mini(edit)) if x.startswith('DEFAULT-LINE')]

    def e_none(bl, b3, b9):
        pass

    def e_add(bl, b3, b9):
        b3['numerator_lines'].append('gain_noncompliant_derivatives')

    def e_open(bl, b3, b9):
        b3['open_lines'] = {'term_id': 'X-Q1', 'interim': 'unscreened', 'lines': ['gain_noncompliant_derivatives']}

    def e_excl_quote(bl, b3, b9):
        b3['default_line_exclusions'] = {'gain_noncompliant_derivatives': 'riba or otherwise'}

    def e_excl_bad(bl, b3, b9):
        b3['default_line_exclusions'] = {'gain_noncompliant_derivatives': 'a quote the set does not print'}

    def e_sub(bl, b3, b9):
        b9['open_terms'].append({'term_id': 'X-Q4', 'field': 'sub_block', 'term': "B3b's haram assets", 'interim': 'unscreened', 'cites': []})

    def e_sub_ok(bl, b3, b9):
        b3['open_terms'].append({'term_id': 'X-Q4', 'field': 'sub_block', 'term': "B3b's haram assets", 'interim': 'unscreened', 'cites': []})

    def e_nc(bl, b3, b9):
        e_add(bl, b3, b9)
        b3['open_terms'].append({'term_id': 'X-Q3', 'field': 'open_lines', 'term': 'interest-linked income',
                                 'interim': 'both readings: rev_late_charges counted and not counted; interest-bearing investment income not counted', 'cites': []})

    def e_nc_held(bl, b3, b9):
        e_add(bl, b3, b9)
        b3['open_terms'].append({'term_id': 'X-Q3', 'field': 'numerator_lines', 'term': 'interest-linked income',
                                 'interim': 'both readings: rev_late_charges counted and not counted; interest-bearing investment income held, a PASS reads BORDERLINE', 'cites': []})
    for name, edit, want in (('B3 quote "from any source", numerator lacks gain_noncompliant_derivatives', e_none, True),
                             ('the same line added to numerator_lines is clean', e_add, False),
                             ('the same line held in open_lines is clean', e_open, False),
                             ('the same line excluded with a quote the set prints is clean', e_excl_quote, False),
                             ('an exclusion whose quote the set does not print still fails', e_excl_bad, True),
                             ('a B3b sub-block term sitting on B9 (EDGE-Q4)', lambda bl, b3, b9: (e_add(bl, b3, b9), e_sub(bl, b3, b9)), True),
                             ('a B3b sub-block term on B3 is clean', lambda bl, b3, b9: (e_add(bl, b3, b9), e_sub_ok(bl, b3, b9)), False),
                             ('a term "not counted" on a both-readings interim (TAUR-Q3)', e_nc, True),
                             ('the same term written held is clean', e_nc_held, False)):
        r = dl(edit)
        say(f'{"caught" if want else "clean"}: DEFAULT-LINE {name}', bool(r) == want, f'got {r[:1]}')
    for mut, edit in (('no-default-line', e_none), ('no-default-line-sub', lambda bl, b3, b9: (e_add(bl, b3, b9), e_sub(bl, b3, b9))),
                      ('no-default-line-notcounted', e_nc)):
        MUTANT = mut
        r = dl(edit)
        MUTANT = ''
        say(f'lint mutant {mut} lets the defect through', not r, f'still flagged {r[:1]}')
    # 3d. ACT-SHORT (the class behind both MUST-FIX of sets 32-35)
    def act(edit, quote='non-permissible revenue includes all forms of revenue or income from non-permissible business activities'):
        d = Path(tempfile.mkdtemp(prefix='set_lint_act_'))
        cits = {'citations': [{'id': 'X-C1', 'quote': quote}]}
        b3 = {'block': 'B3', 'status': 'defined', 'numerator_lines': ['rev_interest', 'gain_noncompliant_derivatives', 'rev_alcohol'], 'threshold': 0.03, 'cites': ['X-C1'], 'open_terms': []}
        b7 = {'block': 'B7', 'status': 'defined', 'test': 'primary_purpose', 'sectors': ['alcohol', 'tobacco', 'narcotics'], 'notes': ['chain: production, trading, advertising'], 'open_terms': []}
        blocks = {'set': 'x', 'values': [b3, b7]}
        edit(b3, b7)
        (d / 'blocks.json').write_text(json.dumps(blocks))
        (d / 'citations.json').write_text(json.dumps(cits))
        return [x for x in lint(d) if x.startswith('ACT-SHORT')]

    def a_add(b3, b7):
        b3['numerator_lines'] += ['rev_tobacco', 'rev_tobacco_retail', 'rev_cannabis_recreational', 'rev_ads_impermissible_clients']

    def a_open(b3, b7):
        a_add(b3, b7)
        b3['numerator_lines'].remove('rev_tobacco_retail')
        b3['open_lines'] = {'term_id': 'X-Q1', 'interim': 'both readings: rev_tobacco_retail counted and not counted', 'lines': ['rev_tobacco_retail']}

    def a_excl(b3, b7):
        a_add(b3, b7)
        b3['numerator_lines'].remove('rev_cannabis_recreational')
        b3['default_line_exclusions'] = {'rev_cannabis_recreational': 'includes all forms of revenue'}

    ar = 'قلّ الحرام فيه، أو كثر'
    for name, edit, q, want in (('B3 counts all revenue, B7 lists tobacco, narcotics, advertising, numerator lacks their lines', lambda b3, b7: None, None, True),
                                ('the lines added to numerator_lines is clean', a_add, None, False),
                                ('a line held only in open_lines (both readings) still fails', a_open, None, True),
                                ('a line excluded with a quote the set prints is clean', a_excl, None, False),
                                ('an Arabic "little or much" quote is caught', lambda b3, b7: None, ar, True),
                                ('a quote that does not count all revenue is not checked', lambda b3, b7: None, 'revenue from alcohol over 5%', False)):
        r = act(edit, q) if q else act(edit)
        say(f'{"caught" if want else "clean"}: ACT-SHORT {name}', bool(r) == want, f'got {r[:1]}')
    MUTANT = 'no-act-short'
    r = act(lambda b3, b7: None)
    MUTANT = ''
    say('lint mutant no-act-short lets the defect through', not r, f'still flagged {r[:1]}')
    # 4. exit code
    d = with_pkg(sale_36)
    rc = subprocess.run([sys.executable, str(Path(__file__).resolve()), str(d)], capture_output=True, text=True).returncode
    say('"two consecutive quarters" reads as 6 months', 6.0 in quote_numbers('remains above for two consecutive quarters'))
    say('"two quarters" is not 36 months', 36.0 not in quote_numbers('remains above for two consecutive quarters'))
    say('exit 1 on a finding', rc == 1)
    rc = subprocess.run([sys.executable, str(Path(__file__).resolve()), str(src)], capture_output=True, text=True).returncode
    say('exit 0 on a clean set', rc == 0)
    print('set_lint selftest:', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
