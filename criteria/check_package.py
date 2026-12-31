#!/usr/bin/env python3
"""Check one criteria set package's sourcing, offline (DESIGN.md §3.6; design/modules.md §9 step 3). Standard library only.

Usage:  python3 criteria/check_package.py [--online] criteria/sets/<id>/<ver>/ [...]   exit 0 every package passes, 1 any refused
        python3 criteria/check_package.py --eval criteria/sets/<id>/<ver>/   the package's eval: it passes, its render
                                                                            matches expected_standard.md, and each mutant
                                                                            (one unsourced value) is refused
        python3 criteria/check_package.py --selftest                       the three packages' evals, and the checker's
                                                                            own rules each broken once

What a package must hold (each refusal names its rule):
  layout     manifest.json, blocks.json, citations.json, expected_standard.md, standard.md, evals/; blocks.json's set is the
             manifest's <id>@<version>; one value per block B1-B10; every value valid against schemas/block_value.schema.json
  status     defined: `cites` non-empty, and a threshold is either printed in a cited quote (30% for 0.30; at its own
             precision as a whole token, so 33% is not found inside 33.333%; a citation marked `superseded_by` does not
             count; a value the citation marks `not_current` is cut from its quote first) or decided by a
             ruling in rulings/ (`threshold_decided_by.ruling`); open: term_id, interim and cites; absent: a `basis` quote
             found in its REFERENCE file; not_sourced: `searched` naming the URL tried, and no threshold, comparator or line
             filled (an invented value is a failed package)
  terms      every term_id (open values, open_lines, open_terms, B4b's formula) carries the manifest's term_prefix, an
             interim and cites
  cites      every cite id anywhere in blocks.json exists in citations.json, and every citation is used
  quotes     every citation has url, quote and reference, and its URL is a page the REFERENCE files cite. The reference is
             either a REFERENCE file, in whose text the quote must be VERIFIED (verify_citations.verdict: every segment,
             whole words, in order), or the citation's own URL, the publisher's page: then it carries fetched.on and
             fetched.sha256 of the page text, and --online re-fetches it, refuses a changed text and checks the quote there
             (offline, only that shape is checked; verify_citations.py is the online proof)
             (a layer extending dic-screen may cite a DIC fatwa page REFERENCE does not list, as a publisher-page
             reference only: fetched.on and fetched.sha256 recorded, --online re-fetching it)
  length     no quote is over 25 words (design/more-sets.md): cut it to the words that carry the value, with an ellipsis for what is
             left out, and say the rest in `supports` in your own words
  rulings    every ruling named exists as rulings/<slug>.md; every from_repo / hierarchy_reference heading exists in its file
  lines      every line id is in criteria/blocks.json, every denominator and window is in its lists
  b5         b5_label_matches_framework: B5's label is `purification` on a religious set and `disposal` on any other; a
             disposal rule names its attribution, profit, loss_rule, holdings_date (with max_age_days) and companies (4e)
  ethical    an ethical set carries its exclusions (B7, B8, B11) and at most a disposal B5; every other block is `—` (14k)
"""
import copy, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from module_check import validate                                   # noqa: E402  the schema keywords, one implementation

_vc = {}
exec(open(ROOT / 'scripts/verify_citations.py').read().split('def read_pairs')[0], _vc)   # verdict(), no network, no CLI
verdict = _vc['verdict']
page_text = _vc['page_text']
ONLINE = False                                                     # --online: fetch publisher-page references
REG = json.load(open(HERE / 'blocks.json'))
SCHEMA = json.load(open(ROOT / 'schemas/block_value.schema.json'))
BLOCKS = [f'B{i}' for i in range(1, 11)]


ETHICAL_ALLOWED = ('B7', 'B8', 'B11')                    # an ethical set's exclusions (DESIGN.md §3.3a, OQ 14k)
DISPOSAL_FIELDS = {'profit': ('distributions', 'realised_gains', 'both'),
                   'loss_rule': ('floor_each_sale', 'net_within_year'),
                   'holdings_date': ('latest_on_or_before', 'period_end', 'average'),
                   'companies': ('set_excludes', 'operator_named', 'operator_plus_ledger_fail')}


def b5_label_matches_framework(framework, v):
    """B5's label is `purification` on a `religious` set and `disposal` on any other (DESIGN.md §3.1's B5 row, OQ 4b). A B5
    the set has no rule for (absent, not_sourced) carries no label to check. A disposal rule names its fields (4e)."""
    if v.get('status') not in ('defined', 'open'):
        return []
    lab, out = v.get('label'), []
    if framework == 'religious':
        if lab not in (None, 'purification'):
            out.append(f'B5 label {lab!r} on a religious set (purification)')
        return out
    if lab != 'disposal':
        out.append(f'B5 label {lab!r} on a {framework or "non-religious"} set: only a religious set purifies, any other '
                   'set\'s B5 is labelled disposal (b5_label_matches_framework)')
        return out
    if v.get('attribution') not in ('whole_company', 'activity_share'):
        out.append(f'B5 disposal: attribution {v.get("attribution")!r} is not whole_company or activity_share '
                   '(revenue_share is a religious set\'s impermissible-income share)')
    for k, allowed in DISPOSAL_FIELDS.items():
        if v.get(k) not in allowed:
            out.append(f'B5 disposal: {k} {v.get(k)!r} is not one of {", ".join(allowed)} (4e)')
    if v.get('holdings_date') == 'latest_on_or_before' and not (type(v.get('max_age_days')) is int and v['max_age_days'] > 0):
        out.append('B5 disposal: holdings_date latest_on_or_before needs max_age_days, a whole number of days (4e (ii))')
    return out


def ethical_blocks_only(vals):
    """OQ 14k, widened by row 4b: an ethical set holds its exclusions (B7, B8, B11) and at most a disposal rule (B5); every
    other block is `—` (absent or not_sourced), never a ratio, a drift rule or a conduct rule."""
    out = []
    for blk, v in vals.items():
        st = v.get('status')
        if blk in ETHICAL_ALLOWED or st in ('absent', 'not_sourced'):
            continue
        if blk == 'B5' and v.get('label') == 'disposal':
            continue
        out.append(f'{blk} is {st} on an ethical set: an ethical set carries its exclusions and at most a disposal B5, '
                   'nothing else (OQ 14k)')
    return out


def ref_text(rel):
    p = ROOT / rel
    if not p.is_file():
        return None
    if p.suffix == '.json':                                 # a citations file: its quotes and URLs are its text
        d = json.load(open(p))
        return '\n'.join(f"{c.get('url', '')} {c.get('quote', '')}" for c in d.get('citations', []))
    return p.read_text()


def all_reference():
    return '\n'.join(ref_text(str(p.relative_to(ROOT))) or '' for p in sorted((ROOT / 'REFERENCE').glob('*')) if p.is_file())


def url_cited(url, corpus):
    if url in corpus or url.rstrip('/') in corpus:
        return True
    m = re.match(r'https://daruliftaa\.us/fatwa/(\d+)/$', url)      # REFERENCE lists DIC fatwas by number under that pattern
    return bool(m and 'https://daruliftaa.us/fatwa/<N>/' in corpus and re.search(rf'\b{m.group(1)}\b', corpus))


def quote_now(c):
    """A citation's quote with the values it itself marks `not_current` taken out (a notice that says "revised from 37% to
    33%" prints 37% as the old figure, so 37% is not found in it as a threshold)."""
    q = c.get('quote', '')
    for old in c.get('not_current') or []:
        q = q.replace(old, ' ')
    return q


def walk(x, path=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield path, k, v
            yield from walk(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from walk(v, f'{path}[{i}]')


JOINT_SAME = ('denominator', 'comparator', 'threshold', 'entry_threshold', 'exit_threshold', 'windows', 'window_rule', 'joint_reading')


def joint_blocks_one_verdict(vals):
    """`joint_with` names one test held by two blocks: B1 and B2, each defined, naming each other, with one denominator,
    comparator, threshold and reading, so the two can never give two verdicts. `expense_lines` is B3's second part, expense
    lines only; `joint_reading` stands only beside one of the two."""
    out = []
    for blk, v in vals.items():
        p, exp = v.get('joint_with'), v.get('expense_lines')
        if v.get('joint_reading') and not (p or exp):
            out.append(f'{blk}: joint_reading with neither joint_with nor expense_lines')
        if exp is not None and (blk != 'B3' or not exp or any(not x.startswith('exp_') for x in exp) or v.get('status') != 'defined'):
            out.append(f'{blk}: expense_lines is a defined B3\'s list of exp_ lines')
        if any(x.startswith('exp_') for x in v.get('numerator_lines') or []):
            out.append(f'{blk}: an expense line in numerator_lines (it goes in B3\'s expense_lines)')
        if p is None:
            continue
        o = vals.get(p) or {}
        if {blk, p} != {'B1', 'B2'} or o.get('joint_with') != blk:
            out.append(f'{blk}: joint_with {p}: B1 and B2 name each other')
        elif v.get('status') != 'defined' or o.get('status') != 'defined':
            out.append(f'{blk}: joint_with {p}: both blocks are defined')
        else:
            out += [f'{blk}: joint_with {p}: {k} differs ({v.get(k)!r}, {o.get(k)!r})' for k in JOINT_SAME if v.get(k) != o.get(k)]
    return out


QUOTE_MAX = 25


def quote_words(q):
    """The words of a quote: whatever stands between spaces and holds a letter or a digit (a bullet or an ellipsis is no word)."""
    return sum(1 for w in str(q or '').split() if re.search(r'\w', w))


def check(pkg):
    pkg = Path(pkg)
    out = []
    r = lambda rule, msg: out.append(f'({rule}) {msg}')
    for f in ('manifest.json', 'blocks.json', 'citations.json', 'expected_standard.md', 'standard.md'):
        if not (pkg / f).is_file():
            r('layout', f'{f} missing')
    if not (pkg / 'evals').is_dir():
        r('layout', 'evals/ missing')
    if out:
        return out
    m = json.load(open(pkg / 'manifest.json'))
    b = json.load(open(pkg / 'blocks.json'))
    cj = json.load(open(pkg / 'citations.json'))
    crit = m.get('criteria') or {}
    prefix = crit.get('term_prefix', '')
    sid = f"{m.get('id', '').split('.', 1)[-1]}@{m.get('version')}"
    pend = any(a == 'criteria' and c == 'pending' for a, c in zip(pkg.resolve().parts, pkg.resolve().parts[1:]))
    if crit.get('status') == 'held' and not pend:
        r('held', 'criteria.status: held is only for a package under criteria/pending/; a set in criteria/sets/ is active')
    if pend and crit.get('status') != 'held':
        r('held', f'a package under criteria/pending/ is held back by a bar: criteria.status is {crit.get("status")!r}, not held')
    if b.get('set') != sid:
        r('layout', f'blocks.json names {b.get("set")!r}, the manifest {sid!r}')
    cits = {}
    for c in cj.get('citations', []):
        if c.get('id') in cits:
            r('quotes', f'citation id {c.get("id")} used twice')
        if quote_words(c.get('quote')) > QUOTE_MAX:
            r('length', f'{c.get("id")}: a quote of {quote_words(c.get("quote"))} words; at most {QUOTE_MAX}')
        cits[c.get('id')] = c
    vals = {}
    layer = b.get('extends') or crit.get('extends')
    if layer:
        for msg in check_layer(pkg, m, b, crit):
            out.append(msg)
    for v in ([] if layer else b.get('values', [])):
        blk = v.get('block')
        if blk in vals:
            r('layout', f'two values for {blk}')
        vals[blk] = v
        for e in validate(v, SCHEMA):
            r('layout', f'{blk}: {e}')
        if v.get('set') != sid:
            r('layout', f'{blk}: set {v.get("set")!r} is not {sid!r}')
    for blk in ([] if layer else BLOCKS):
        if blk not in vals:
            r('layout', f'no value for {blk} (write it absent or not_sourced, never leave it out)')
    used = set()

    def need_cites(where, x):
        cs = x.get('cites') or []
        if not cs:
            r('status', f'{where}: no cites (an unsourced value)')
        return cs

    def term(where, tid, interim, cs):
        if not tid or not re.match(rf'^{re.escape(prefix)}-Q\d+$', tid):
            r('terms', f'{where}: term_id {tid!r} is not {prefix}-Q<n>')
        if not interim:
            r('terms', f'{where}: open term {tid} has no interim')
        if not cs:
            r('terms', f'{where}: open term {tid} has no cites')

    if crit.get('framework') == 'ethical':
        for msg in ethical_blocks_only(vals):
            r('ethical', msg)
    for blk, v in vals.items():
        st = v.get('status')
        if st == 'defined':
            cs = need_cites(blk, v)
            thr = v.get('threshold')
            if thr is not None:
                p = f'{thr * 100:.3f}'.rstrip('0').rstrip('.') + '%'      # three places: a printed 33.333% is not 33.33%
                # the threshold at its own printed precision, as a whole number token ("33%" is not inside "33.333%"), in a quote
                # that is not marked superseded_by (a number only a superseded text prints is no longer the standard)
                # right-to-left text prints the sign first ("%33"): that form reads the same
                tok = re.compile(r'(?<![\d.])' + re.escape(p) + r'(?!\d)|%' + re.escape(p[:-1]) + r'(?![\d.])')
                inq = any(tok.search(quote_now(cits.get(c) or {})) for c in cs
                          if not (cits.get(c) or {}).get('superseded_by'))
                ruled = (v.get('threshold_decided_by') or {}).get('ruling')
                if not inq and not ruled:
                    r('status', f'{blk}: threshold {p} is in no cited quote and no ruling decides it')
        elif st == 'open':
            term(blk, v.get('term_id'), v.get('interim'), v.get('cites'))
        elif st == 'absent':
            bs = v.get('basis') or {}
            t = ref_text(bs.get('reference', '')) if bs.get('reference') else None
            if not bs.get('quote') or t is None or verdict(bs['quote'], t)[0] != 'VERIFIED':
                r('status', f'{blk}: absent without a basis quote found in its REFERENCE file')
        elif st == 'not_sourced':
            if 'URL tried' not in (v.get('searched') or ''):
                r('status', f'{blk}: not_sourced must say what was searched, with the URL tried')
            for k in ('threshold', 'comparator', 'numerator_lines', 'windows', 'denominator', 'sectors', 'rules', 'base'):
                if v.get(k) not in (None, [], ''):
                    r('status', f'{blk}: not_sourced but {k} is filled (a value no source states is never filled)')
        sr = v.get('searched_reference')
        if sr:
            t = ref_text(sr.get('reference', ''))
            if t is None or verdict(sr.get('quote', ''), t)[0] != 'VERIFIED':
                r('status', f'{blk}: searched_reference quote not found in {sr.get("reference")}')
        ol = v.get('open_lines')
        if ol:
            term(f'{blk} open_lines', ol.get('term_id'), ol.get('interim'), v.get('open_lines_cites'))
        for t2 in v.get('open_terms') or []:
            term(f'{blk} {t2.get("field")}', t2.get('term_id'), t2.get('interim'), t2.get('cites'))
        f = (v.get('b4b') or {}).get('formula')
        if isinstance(f, dict):
            term(f'{blk} b4b', f.get('term_id'), f.get('interim'), f.get('cites'))
        for x in (v.get('rules') or []):
            if not (x.get('cites') or x.get('ruling') or x.get('from_repo')):
                r('status', f'{blk}: rule {x.get("rule", "")[:40]!r} has no cites, ruling or from_repo')
        for x in (v.get('partial') or {}).values():
            if not x.get('cites'):
                r('status', f'{blk}: a partial field with no cites')
        fh = v.get('fund_held') if blk == 'B5' else None
        if isinstance(fh, dict):                        # B5's rule for a fund held: its own status rules
            if fh.get('status') == 'defined':
                if not fh.get('rule'):
                    r('status', 'B5 fund_held: defined with no rule')
                need_cites('B5 fund_held', fh)
            elif fh.get('status') == 'not_sourced':
                if not (fh.get('searched') or '').strip():
                    r('status', 'B5 fund_held: not_sourced must say what was searched')
                if fh.get('rule'):
                    r('status', 'B5 fund_held: not_sourced but a rule is filled')
            else:
                r('status', f'B5 fund_held: status {fh.get("status")!r} is not defined or not_sourced')
            for t2 in fh.get('open_terms') or []:
                term(f'B5 fund_held {t2.get("field")}', t2.get('term_id'), t2.get('interim'), t2.get('cites'))
        if blk == 'B5':
            for msg in b5_label_matches_framework(crit.get('framework'), v):
                r('b5', msg)
        # B7 entries (OQ 14a): an activity id from the closed vocabulary, a test from the closed list, share lines registered
        if blk == 'B7':
            for act, e in (v.get('entries') or {}).items():
                if act not in REG.get('activities', {}):
                    r('lines', f'B7: activity {act!r} is not in criteria/blocks.json (the closed vocabulary)')
                if e.get('test') not in REG.get('b7_tests', {}):
                    r('lines', f'B7 {act}: test {e.get("test")!r} is not one of blocks.json b7_tests')
                sc = e.get('entity_scope') or 'consolidated'
                if sc not in ('consolidated', 'consolidated+controlled_funds') and not re.fullmatch(r'look_through\s*(?:≥|>=)\s*[\d.]+%', sc):
                    r('lines', f'B7 {act}: entity_scope {sc!r} is not consolidated, consolidated+controlled_funds or look_through ≥ <x>%')
                for part in ('share', 'count'):
                    c = (e.get(part) or {}).get('comparator')
                    if c is not None and c not in ('<', '≤', '<=', '>', '≥', '>='):
                        r('lines', f'B7 {act}: {part} comparator {c!r} is not a comparator')
                rd = e.get('readings')
                if rd is not None and (not isinstance(rd, list) or e.get('test') != 'primary_purpose' or e.get('status') != 'open' or len(set(rd)) < 2
                                       or 'largest_segment' not in rd or set(rd) - set(REG['b7_readings'])):
                    r('lines', f'B7 {act}: `readings` names two or more of blocks.json b7_readings, the largest segment among them, on an open primary_purpose')
                pool, sh = e.get('test') == 'pooled_revenue_share', e.get('share') or {}
                if pool != (act == 'act_all_listed'):
                    r('lines', f'B7 {act}: the test pooled_revenue_share and the entry act_all_listed go together')
                if pool and (not sh.get('numerator_classes') or sh.get('denominator') not in REG['denominators'] or not sh.get('comparator')):
                    r('lines', f'B7 {act}: a pooled share states its lines, its denominator and its comparator')
                if pool and set(sh.get('numerator_classes') or []) & set(sh.get('open_classes') or []):
                    r('lines', f'B7 {act}: a line is counted and open at once')
                for ln in (sh.get('numerator_classes') or []) + (sh.get('open_classes') or []):
                    if ln not in REG['lines']:
                        r('lines', f'B7 {act}: revenue class {ln!r} is not in criteria/blocks.json')
        # lines, denominators, windows
        lines = list(v.get('numerator_lines') or []) + list(v.get('excluded_lines') or []) + list(v.get('liquid_lines') or [])
        lines += (ol or {}).get('lines', []) + list(v.get('expense_lines') or [])
        for x in (v.get('partial') or {}).values():
            lines += x.get('lines') or []
        for ln in lines:
            if ln not in REG['lines']:
                r('lines', f'{blk}: line {ln!r} is not in criteria/blocks.json')
        dens = [v.get('denominator')] + [x.get('value') for k, x in (v.get('partial') or {}).items() if k == 'denominator']
        for d in dens:
            if d and d not in REG['denominators']:
                r('lines', f'{blk}: denominator {d!r} is not in criteria/blocks.json')
        for w in v.get('windows') or []:
            if w not in REG['windows']:
                r('lines', f'{blk}: window {w!r} is not in criteria/blocks.json')
    for msg in joint_blocks_one_verdict(vals):
        r('joint', msg)
    # every cite id, ruling and from_repo anywhere in blocks.json
    for path, k, x in walk(b):
        if k in ('cites', 'open_lines_cites', 'hierarchy_cites'):
            for c in x or []:
                used.add(c)
                if c not in cits:
                    r('cites', f'{path}.{k}: {c} is not in citations.json')
        if k in ('ruling', 'rulings'):
            for s in ([x] if isinstance(x, str) else x or []):
                if not (pkg / 'rulings' / f'{s}.md').is_file():
                    r('rulings', f'{path}: ruling {s!r} has no rulings/{s}.md')
        if k in ('from_repo', 'hierarchy_reference'):
            for fr in ([x] if isinstance(x, dict) else x or []):
                t = ref_text(fr.get('reference', ''))
                if t is None or fr.get('heading', '\0') not in t.splitlines():
                    r('rulings', f'{path}.{k}: heading {fr.get("heading")!r} not in {fr.get("reference")}')
    for c in sorted(set(cits) - used):
        r('cites', f'citation {c} is used by no value')
    corpus = all_reference()
    for cid, c in cits.items():
        if not (c.get('url') and c.get('quote') and c.get('reference')):
            r('quotes', f'{cid}: url, quote and reference are all required'); continue
        layer_page = bool(layer and c['reference'] == c['url'] and re.match(r'https://daruliftaa\.us/fatwa/\d+/$', c['url']))
        if not layer_page and not url_cited(c['url'], corpus):
            r('quotes', f'{cid}: {c["url"]} is not a page the REFERENCE files cite')
        if c['reference'] == c['url']:
            # the publisher's own page (a URL REFERENCE cites) is the reference: offline, its shape; --online, its text
            fx = c.get('fetched') or {}
            if not (re.match(r'^\d{4}-\d\d-\d\d$', str(fx.get('on', ''))) and re.match(r'^[0-9a-f]{64}$', str(fx.get('sha256', '')))):
                r('quotes', f'{cid}: a publisher-page reference needs fetched.on (a date) and fetched.sha256 (of the page text)')
                continue
            if ONLINE:
                t = page_text(c['url'])
                if t is None:
                    r('quotes', f'{cid}: {c["url"]} UNREACHABLE: not reached, not passed')
                    continue
                import hashlib
                if hashlib.sha256(t.encode()).hexdigest() != fx['sha256']:
                    r('quotes', f'{cid}: the page text has changed since {fx["on"]} (sha256 differs): re-read it')
                v2 = verdict(c['quote'], t)[0]
                if v2 != 'VERIFIED':
                    r('quotes', f'{cid}: quote is {v2} on {c["url"]} (it must be verbatim there)')
            continue
        t = ref_text(c['reference'])
        if t is None or not c['reference'].startswith('REFERENCE/'):
            r('quotes', f'{cid}: reference {c["reference"]!r} is neither a REFERENCE file nor the citation\'s own URL'); continue
        vr = verdict(c['quote'], t)[0]
        if vr != 'VERIFIED':
            r('quotes', f'{cid}: quote is {vr} in {c["reference"]} (it must be verbatim there)')
    return out


LAYER_REFUSED = ('threshold', 'comparator', 'denominator', 'windows', 'window_rule', 'entry_threshold', 'exit_threshold')


def ruling_terms(rdir):
    """{slug: the ruling's `term` cell, lower-cased and unbolded} for every rulings/*.md in a package."""
    out = {}
    for f in sorted(Path(rdir).glob('*.md')):
        mt = re.search(r'^\| term \| (.+?) \|\s*$', f.read_text(), re.M)
        out[f.stem] = re.sub(r'[*`]', '', mt.group(1)).strip().lower() if mt else ''
    return out


def check_layer(pkg, m, b, crit):
    """A layer (DESIGN.md §3.6, OQ 5b: `topic-rulings`, `authority: template`, `extends: dic-screen@0.1.0`). Rules:
      layer      blocks.json and the manifest name the same parent, an exact edition that exists under criteria/sets/;
                 authority template; every value names the set, the parent and the authority, and is defined (or
                 not_sourced with searched and an interim)
      fills      a `fills` term is one the parent holds open on that block (open_lines, open_terms or the block's own
                 term_id), and the lines it moves are that term's lines; with no `fills`, the lines classified are lines
                 the parent's block neither counts, excludes, holds liquid nor holds open
      threshold  never a threshold, comparator, denominator or window (a ruling never changes what a set's text states);
                 a sub_threshold only beside a `fills` of an open term
      rulings    every value names its ruling (decided_by.ruling) and the file exists; every rulings/*.md is used; each
                 file's attaches_to row lists exactly the blocks whose values name it
      no_duplicate  no ruling slug or term of this layer is also a ruling of another package under criteria/sets/
                 (the parent's own determinations included): a ruling a set's own text states lives in that set's package"""
    out = []
    r = lambda rule, msg: out.append(f'({rule}) {msg}')
    sid = f"{m.get('id', '').split('.', 1)[-1]}@{m.get('version')}"
    ext = b.get('extends')
    if crit.get('extends') != ext:
        r('layer', f'blocks.json extends {ext!r}, the manifest {crit.get("extends")!r}')
    if crit.get('authority') != 'template' or b.get('authority') != 'template':
        r('layer', 'a layer of world-only rulings is authority: template (OQ 5b), in the manifest and blocks.json')
    pid, _, pver = (ext or '').partition('@')
    ppkg = HERE / 'sets' / pid / pver
    if not (ppkg / 'blocks.json').is_file():
        r('layer', f'parent {ext!r} has no package under criteria/sets/'); return out
    parent = {v['block']: v for v in json.load(open(ppkg / 'blocks.json'))['values']}
    used = {}
    for i, v in enumerate(b.get('values', [])):
        blk = v.get('block'); where = f'{blk} [{i}]'
        for e in validate(v, SCHEMA):
            r('layer', f'{where}: {e}')
        if (v.get('set'), v.get('extends'), v.get('authority')) != (sid, ext, 'template'):
            r('layer', f'{where}: set, extends and authority must read {sid}, {ext}, template')
        st = v.get('status')
        if st == 'defined':
            if not v.get('cites'):
                r('status', f'{where}: no cites (an unsourced value)')
        elif st == 'not_sourced':
            if not (v.get('searched') and v.get('interim')):
                r('status', f'{where}: not_sourced needs searched and an interim')
        else:
            r('layer', f'{where}: status {st!r}: a layer value is defined or not_sourced')
        bad = [k for k in LAYER_REFUSED if k in v]
        if bad:
            r('threshold', f'{where}: a layer never sets {", ".join(bad)} (never a threshold the set\'s text states)')
        pv = parent.get(blk) or {}
        ol = pv.get('open_lines') if isinstance(pv.get('open_lines'), dict) else {}
        moved = list(v.get('counted') or []) + list(v.get('not_counted') or [])
        for ln in moved + list(v.get('liquid_lines') or []) + list(v.get('non_liquid_lines') or []):
            if ln not in REG['lines']:
                r('lines', f'{where}: line {ln!r} is not in criteria/blocks.json')
        f = v.get('fills')
        if f:
            terms = {ol.get('term_id')} | {t.get('term_id') for t in pv.get('open_terms') or []} | {pv.get('term_id')}
            if pv.get('status') == 'open':
                terms.add(pv.get('term_id'))
            if f not in terms - {None}:
                r('fills', f'{where}: fills {f}, which {ext} does not hold open on {blk}')
            elif moved and f == ol.get('term_id'):
                stray = [x for x in moved if x not in ol.get('lines', [])]
                if stray:
                    r('fills', f'{where}: {", ".join(stray)} are not among {f}\'s open lines')
        else:
            if v.get('sub_threshold'):
                r('threshold', f'{where}: a sub_threshold with no `fills` (only an open term may take one)')
            held = set(pv.get('numerator_lines') or []) | set(pv.get('excluded_lines') or []) | set(ol.get('lines', [])) \
                | set(pv.get('liquid_lines') or [])
            stated = [x for x in moved if x in held]
            if stated:
                r('fills', f'{where}: {", ".join(stated)} already classified by {ext}; a layer decides only what it leaves open')
        rul = (v.get('decided_by') or {}).get('ruling')
        if not rul:
            r('rulings', f'{where}: no decided_by.ruling')
        else:
            used.setdefault(rul, set()).add(blk)
            if not (Path(pkg) / 'rulings' / f'{rul}.md').is_file():
                r('rulings', f'{where}: ruling {rul!r} has no rulings/{rul}.md')
    mine = ruling_terms(Path(pkg) / 'rulings')
    for slug, term in mine.items():
        if slug not in used:
            r('rulings', f'rulings/{slug}.md is used by no value')
            continue
        txt = (Path(pkg) / 'rulings' / f'{slug}.md').read_text()
        mt = re.search(r'^\| attaches_to \| (.+?) \|\s*$', txt, re.M)
        att = set(re.findall(r'B\d+b?', mt.group(1))) if mt else set()
        if att != used[slug]:
            r('rulings', f'rulings/{slug}.md attaches_to {sorted(att)}, its values sit on {sorted(used[slug])}')
    me = Path(pkg).resolve()
    for other in sorted((HERE / 'sets').glob('*/*/rulings')):
        if other.parent.resolve() == me or other.parent.parent.name == sid.split('@')[0]:
            continue                                   # itself (or a copy of itself: an eval mutant in a temp folder)
        theirs = ruling_terms(other)
        name = f'{other.parent.parent.name}@{other.parent.name}'
        for slug, term in mine.items():
            if slug in theirs or (term and term in theirs.values()):
                r('no_duplicate', f'ruling {slug!r} is also in {name}: a ruling sits in one package only')
    return out


def mutants(pkg, spec):
    """Each mutant is a copy of the package with one value left unsourced; returns [(name, refused?)]."""
    res = []
    with tempfile.TemporaryDirectory() as td:
        for name, how in spec:
            d = Path(td) / name
            shutil.copytree(pkg, d)
            b = json.load(open(d / 'blocks.json')); cj = json.load(open(d / 'citations.json'))
            v = next(x for x in b['values'] if x['block'] == how['block'])
            if how['do'] == 'drop-cites':                 # the value keeps its number; its citation is removed
                v['cites'] = []
            elif how['do'] == 'drop-ruling':             # the ruling that decides an unquoted threshold is removed
                v.pop('threshold_decided_by', None)
            elif how['do'] == 'drop-citation':            # the citation entry it rests on is removed from citations.json
                cj['citations'] = [c for c in cj['citations'] if c['id'] != how['id']]
            elif how['do'] == 'set-threshold':           # a layer value that moves a threshold the parent's text states
                v['threshold'] = how['threshold']
            elif how['do'] == 'duplicate-ruling':         # a ruling copied under a slug another package already carries
                was = v['decided_by']['ruling']
                (d / 'rulings' / f"{was}.md").rename(d / 'rulings' / f"{how['slug']}.md")
                for x in b['values']:
                    if (x.get('decided_by') or {}).get('ruling') == was:
                        x['decided_by']['ruling'] = how['slug']
            elif how['do'] == 'fill-from-memory':         # a not_sourced value given a number no quote carries
                for k in ('searched', 'partial', 'searched_reference'):
                    v.pop(k, None)
                v.update(status='defined', comparator=how['comparator'], threshold=how['threshold'], cites=[])
            json.dump(b, open(d / 'blocks.json', 'w')); json.dump(cj, open(d / 'citations.json', 'w'))
            res.append((name, bool(check(d))))
    return res


def run_eval(pkg, spec, out=print):
    pkg = Path(pkg).resolve()
    bad = check(pkg)
    for x in bad:
        out(f'  REFUSED {x}')
    ok = not bad
    out(f"  {'ok ' if not bad else 'BAD'} {pkg.relative_to(ROOT)}: sourcing passes")
    rc = subprocess.run([sys.executable, '-B', str(HERE / 'render.py'), '--check', str(pkg)], capture_output=True, text=True)
    out(f"  {'ok ' if rc.returncode == 0 else 'BAD'} render matches expected_standard.md")
    ok &= rc.returncode == 0
    std = (pkg / 'standard.md').read_text() if (pkg / 'standard.md').exists() else ''
    exp = (pkg / 'expected_standard.md').read_text()
    emb = exp.strip() in std
    out(f"  {'ok ' if emb else 'BAD'} standard.md carries the reviewed region unchanged")
    ok &= emb
    for name, refused in mutants(pkg, spec):
        out(f"  {'ok ' if refused else 'BAD'} mutant {name} refused")
        ok &= refused
    out(f'eval {pkg.parent.name}@{pkg.name}: {"PASS" if ok else "FAIL"}')
    return 0 if ok else 1


def selftest():
    ok = n = 0
    def t(label, cond):
        nonlocal ok, n
        n += 1; ok += bool(cond); print(f"  {'ok ' if cond else 'BAD'} {label}")
    for p in ('dic-screen', 'fcna', 'aaoifi-ss21', 'topic-rulings', 'ftse-yasaar', 'psx-meezan', 'ftse-idealratings', 'fr-idealratings', 'sc-malaysia-sac',
              'ethics-sfr', 'ethics-defence', 'ethics-insurance', 'ethics-banking', 'ethics-weapons', 'usccb-sri'):
        rc = subprocess.run([sys.executable, '-B', str(HERE / 'sets' / p / '0.1.0/evals/eval.py')], capture_output=True, text=True)
        t(f'{p}@0.1.0: its eval passes, mutants refused', rc.returncode == 0)
    dic = HERE / 'sets/dic-screen/0.1.0'
    b7 = lambda b: next(v for v in b['values'] if v['block'] == 'B7')
    cases = [
        ('a quote not verbatim in its REFERENCE file', lambda b, c: c['citations'][0].update(quote=c['citations'][0]['quote'].replace('30%', '33%')), 'quotes'),
        ('a quote of 26 words', lambda b, c: c['citations'][0].update(quote=' '.join(['word'] * 26)), 'length'),
        ('a URL the REFERENCE files never cite', lambda b, c: c['citations'][0].update(url='https://example.org/fatwa/1/'), 'quotes'),
        ('a threshold in no quote and no ruling', lambda b, c: b['values'][0].update(threshold=0.25), 'status'),
        ('a term_id with another set\'s prefix', lambda b, c: b['values'][1]['open_lines'].update(term_id='FCNA-Q1'), 'terms'),
        ('a ruling with no file', lambda b, c: b['values'][0]['rulings'].append('no-such-ruling'), 'rulings'),
        ('a block left out', lambda b, c: b['values'].pop(), 'layout'),
        ('a not_sourced value with a number filled', lambda b, c: b['values'][9].update(status='not_sourced', searched='URL tried: x', threshold=0.3), 'status'),
        ('B5 labelled disposal on a religious set', lambda b, c: b['values'][4].update(label='disposal'), 'b5'),
        ('a fund rule with no cites', lambda b, c: b['values'][4]['fund_held'].update(cites=[]), 'status'),
        ('a fund rule\'s open term with another set\'s prefix', lambda b, c: b['values'][4]['fund_held']['open_terms'][0].update(term_id='FCNA-Q9'), 'terms'),
        ('a fund rule\'s open term with no interim', lambda b, c: b['values'][4]['fund_held']['open_terms'][1].pop('interim'), 'terms'),
        ('a citation used by no value', lambda b, c: c['citations'].append(dict(c['citations'][0], id='DIC-C99')), 'cites'),
        ('a B7 entry on an activity outside the vocabulary', lambda b, c: b7(b).update(entries={'act_weapons_spacebased': {'test': 'any_tie'}}), 'lines'),
        ('a B7 entry whose entity_scope is outside the vocabulary', lambda b, c: b7(b).update(entries={'act_gambling': {'test': 'any_tie', 'entity_scope': 'look_through > 3%'}}), 'lines'),
        ('a B7 reading outside the closed list', lambda b, c: b7(b).update(entries={'act_gambling': {'test': 'primary_purpose', 'status': 'open', 'term_id': 'X-Q1', 'interim': 'both readings', 'readings': ['largest_segment', 'a_product']}}), 'lines'),
        ('B7 readings that leave the largest segment out', lambda b, c: b7(b).update(entries={'act_gambling': {'test': 'primary_purpose', 'status': 'open', 'term_id': 'X-Q1', 'interim': 'both readings', 'readings': ['described_line', 'not_named']}}), 'lines'),
        ('B7 readings on a test that has none', lambda b, c: b7(b).update(entries={'act_gambling': {'test': 'any_tie', 'status': 'open', 'term_id': 'X-Q1', 'interim': 'both readings', 'readings': ['largest_segment', 'described_line']}}), 'lines'),
        ('a pooled share on one activity', lambda b, c: b7(b).update(entries={'act_gambling': {'test': 'pooled_revenue_share', 'share': {'numerator_classes': ['rev_gambling'], 'denominator': 'total_revenue', 'comparator': '>', 'threshold': 0.05}}}), 'lines'),
        ('a pooled share that names no lines', lambda b, c: b7(b).update(entries={'act_all_listed': {'test': 'pooled_revenue_share', 'share': {'denominator': 'total_revenue', 'comparator': '>', 'threshold': 0.05}}}), 'lines'),
        ('a pooled share with a line counted and open at once', lambda b, c: b7(b).update(entries={'act_all_listed': {'test': 'pooled_revenue_share', 'share': {'numerator_classes': ['rev_gambling'], 'open_classes': ['rev_gambling'], 'denominator': 'total_revenue', 'comparator': '>', 'threshold': 0.05}}}), 'lines'),
        ('a B7 entry whose test is not in the closed list', lambda b, c: b7(b).update(entries={'act_gambling': {'test': 'mostly'}}), 'lines'),
    ]
    two = lambda b, **kw: [b['values'][i].update(joint_with=p, **kw) for i, p in ((0, 'B2'), (1, 'B1'))]
    b3 = lambda b: next(v for v in b['values'] if v['block'] == 'B3')
    cases += [
        ('one block joint with another that does not name it', lambda b, c: b['values'][0].update(joint_with='B2'), 'joint'),
        ('two joint blocks with two thresholds', lambda b, c: (two(b), b['values'][0].update(threshold=0.3), b['values'][1].update(threshold=0.25)), 'joint'),
        ('a joint reading with nothing joined', lambda b, c: b['values'][0].update(joint_reading='sum'), 'joint'),
        ('an expense line among the revenue lines', lambda b, c: b3(b)['numerator_lines'].append('exp_interest'), 'joint'),
        ('a revenue line as an expense line', lambda b, c: b3(b).update(expense_lines=['rev_interest']), 'joint'),
    ]
    aao = HERE / 'sets/aaoifi-ss21/0.1.0'
    pub = lambda c: next(x for x in c['citations'] if x['reference'] == x['url'])
    cases += [(label, fn, rule, aao) for label, fn, rule in (
        ('a publisher-page reference with no fetched record', lambda b, c: pub(c).pop('fetched'), 'quotes'),
        ('a reference that is another URL, not the citation\'s own', lambda b, c: pub(c).update(reference='https://example.org/ss21.pdf'), 'quotes'),
        ('a publisher-page citation whose URL REFERENCE never cites', lambda b, c: pub(c).update(url='https://example.org/ss21.pdf', reference='https://example.org/ss21.pdf'), 'quotes'))]
    fty = HERE / 'sets/ftse-yasaar/0.1.0'    # its 33.333% is printed to three places; 33.33% is not that number
    cases += [(label, fn, rule, fty) for label, fn, rule in (
        ('a three-place threshold (33.333%) read as its two-place rounding', lambda b, c: b['values'][0].update(threshold=0.3333), 'status'),)]
    tr = HERE / 'sets/topic-rulings/0.1.0'
    lv = lambda b, blk, rul: next(v for v in b['values'] if v['block'] == blk and v['decided_by']['ruling'] == rul)
    cases += [(label, fn, rule, tr) for label, fn, rule in (
        ('a layer filling a term its parent does not hold open', lambda b, c: lv(b, 'B2', 'lessor-lease-receivables').update(fills='DIC-Q2'), 'fills'),
        ('a layer moving a line outside the filled term\'s open lines', lambda b, c: lv(b, 'B2', 'lessor-lease-receivables')['counted'].append('deposits_interest_bearing'), 'fills'),
        ('a layer classifying a line its parent already counts', lambda b, c: lv(b, 'B3', 'music-revenue')['counted'].append('rev_interest'), 'fills'),
        ('a layer value setting a comparator', lambda b, c: lv(b, 'B3', 'music-revenue').update(comparator='<'), 'threshold'),
        ('a sub_threshold with no fills', lambda b, c: lv(b, 'B3', 'music-revenue').update(sub_threshold={'status': 'not_sourced'}), 'threshold'),
        ('a layer value on a block its ruling does not attach to', lambda b, c: b['values'].append(dict(lv(b, 'B3', 'music-revenue'), block='B9')), 'rulings'),
        ('a layer not authority template', lambda b, c: b.update(authority='publisher'), 'layer'),
        ('a layer pinned to a parent edition that does not exist', lambda b, c: b.update(extends='dic-screen@9.9.9'), 'layer'))]
    cases = [x if len(x) == 4 else x + (dic,) for x in cases]
    with tempfile.TemporaryDirectory() as td:
        for i, (label, fn, rule, src) in enumerate(cases):
            d = Path(td) / str(i); shutil.copytree(src, d)
            b = json.load(open(d / 'blocks.json')); c = json.load(open(d / 'citations.json')); fn(b, c)
            json.dump(b, open(d / 'blocks.json', 'w')); json.dump(c, open(d / 'citations.json', 'w'))
            got = check(d)
            t(f'refused ({rule}): {label}', any(x.startswith(f'({rule})') for x in got))
    # row 4b: B5's label by framework, and an ethical set's blocks (14k widened); each on a copy of dic-screen whose manifest
    # names another framework
    DISP = dict(status='defined', label='disposal', attribution='whole_company', profit='both', loss_rule='floor_each_sale',
                holdings_date='latest_on_or_before', max_age_days=31, companies='operator_plus_ledger_fail')
    def ethical(b, extra=None):
        for v in b['values']:
            if v['block'] in ('B1', 'B2', 'B3', 'B4', 'B6', 'B9', 'B10'):
                keep = {k: v[k] for k in ('set', 'block')}
                v.clear(); v.update(keep, status='not_sourced', searched='URL tried: none (a fixture: an ethical set has no such block)')
            if v['block'] == 'B5':
                v.update(DISP, **(extra or {}))
    fw = [
        ('secular-purification (mutant): a secular set\'s B5 labelled purification', 'secular', lambda b: b['values'][4].update(label='purification'), 'b5', True),
        ('a secular set\'s B5 with no label (it would print as purification)', 'secular', lambda b: b['values'][4].pop('label', None), 'b5', True),
        ('an ethical set carrying ratio blocks (B1-B4 defined)', 'ethical', lambda b: b['values'][4].update(DISP), 'ethical', True),
        ('an ethical set carrying a drift rule (B6) beside its exclusions', 'ethical',
         lambda b: (ethical(b), next(v for v in b['values'] if v['block'] == 'B6').update(status='defined', cites=['DIC-C1'])), 'ethical', True),
        ('an ethical set whose B5 is labelled purification', 'ethical', lambda b: ethical(b, {'label': 'purification'}), 'b5', True),
        ('a disposal rule with no max_age_days', 'ethical', lambda b: ethical(b, {'max_age_days': None}), 'b5', True),
        ('a disposal rule whose max_age_days is true (a bool, not a number of days)', 'ethical', lambda b: ethical(b, {'max_age_days': True}), 'b5', True),
        ('a disposal rule attributed by revenue_share', 'ethical', lambda b: ethical(b, {'attribution': 'revenue_share'}), 'b5', True),
        ('an ethical set with its exclusions and one disposal B5: neither b5 nor ethical refuses it', 'ethical', ethical, 'b5|ethical', False),
    ]
    with tempfile.TemporaryDirectory() as td:
        for i, (label, framework, fn, rule, want) in enumerate(fw):
            d = Path(td) / f'f{i}'; shutil.copytree(dic, d)
            m = json.load(open(d / 'manifest.json')); m['criteria']['framework'] = framework
            json.dump(m, open(d / 'manifest.json', 'w'))
            b = json.load(open(d / 'blocks.json')); fn(b); json.dump(b, open(d / 'blocks.json', 'w'))
            got = [x for x in check(d) if any(x.startswith(f'({r})') for r in rule.split('|'))]
            t(f'{"refused" if want else "admitted"} ({rule}): {label}', bool(got) == want)
    # criteria.status: held belongs to criteria/pending/ and only there
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / 'criteria/sets/x/0.1.0'; shutil.copytree(dic, d)
        m = json.load(open(d / 'manifest.json')); m['criteria']['status'] = 'held'
        json.dump(m, open(d / 'manifest.json', 'w'))
        t('refused (held): a set under criteria/sets/ at status held', any(x.startswith('(held)') for x in check(d)))
        d2 = Path(td) / 'criteria/pending/x/0.1.0'; shutil.copytree(dic, d2)
        t('refused (held): a package under criteria/pending/ at status active', any(x.startswith('(held)') for x in check(d2)))
        m['criteria']['status'] = 'held'
        json.dump(m, open(d2 / 'manifest.json', 'w'))
        t('admitted (held): a package under criteria/pending/ at status held', not any(x.startswith('(held)') for x in check(d2)))
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if not argv:
        print(__doc__.split('\n\n')[1]); return 2
    global ONLINE
    if argv[:1] == ['--online']:
        ONLINE, argv = True, argv[1:]
    bad = 0
    for p in argv:
        refusals = check(p)
        print(('REFUSED ' if refusals else 'PASS ') + p)
        for x in refusals:
            print(f'  {x}')
        bad += bool(refusals)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
