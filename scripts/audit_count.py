#!/usr/bin/env python3
"""audit_count.py — the run-audit counter (DESIGN.md §1.2 (5), §8.3 step 8b (iii)): it counts a run report's numeric
cells from their tags, re-derives every `AUDIT` line the report states (PROMPTS/_CORE.md §B8), and tallies the runs over
time. Standard library only, no model, no network.

Why it exists. A report's `AUDIT` line is written by the run that is being audited. §B8 says the sourced-rate is
"derived from the tags, not asserted"; this script is the derivation. scripts/traced_share.py reads each report's OWN
figures and sums them across runs; this script recounts them from the cells, so a line that claims more than its tables
carry is caught, and a report whose audit is prose (no figures at all) gets a counted line beside it (a sidecar), since
a report is never overwritten.

What is counted (numbers in table cells and in tagged prose lines):
  - every numeric token in a table body row (not the header row, not a `#`/`No`/`Rank` column);
  - every numeric token in a prose unit (a bullet with its wrapped lines, or a paragraph) that carries at least one tag;
  - every typed `N/A` in those places, as a blank cell.
  Labels are masked first, never counted: dates, years, periods (Q3-2026, FY2025, 9M-2026, FY3/2027), ids (X5, T3, E12,
  RF-21, §5, Item 2, Note 7, L389), listing codes (1234.T), URLs and paths, and the tags themselves.
  Not counted: the EVIDENCE LOG and AUDIT sections (they are the sources and the summary; a heading that only mentions
  evidence or an audit is neither), and any line that is itself an
  AUDIT summary (counting it would count a subtotal of the cells as more cells).

How each number is classed, by the tag that governs it:
  table cell   a tag in the same cell (first after the number, else last before it); else a tag elsewhere in the row
               (first after the cell, else last before it); else a resolving tag in the table's caption (the block of up
               to 4 lines directly above it, one blank line allowed, stopping at its heading). The caption fallback is
               shown separately in the output, with the share it would be without it, so a reviewer can discount it.
  prose        the first tag after the number IN THE SAME SENTENCE, else the last tag before it in that sentence; else
               untagged. A tag in the next sentence never reaches back.
  Classes: E-tagged (`⟨E12⟩`, `[E12]`, `⟨E1, E3⟩`, a bare E12: every E-id named must be in the report's own evidence
  log), CALC (`⟨CALC…⟩` or the word CALC; any E-id it names must resolve too), LEDGER (`⟨LEDGER:…⟩`), blank (typed N/A),
  untagged (everything else: no tag, an E-id missing from the log or logged as a FAILED fetch, a WebSearch or batch id). Conservative by design:
  anything it cannot classify is untagged, never traced.

Usage:  python3 scripts/audit_count.py REPORT.md            print the counted AUDIT line and the breakdown
        python3 scripts/audit_count.py REPORT.md --write    also write the sidecar <REPORT minus .md>-audit.md
        python3 scripts/audit_count.py --check REPORT.md|DIR ...
                                                           re-derive every AUDIT line each report states (each line
                                                           under a table from the part since the line before it; a
                                                           whole-run line from the report), then tally the runs in
                                                           date order; exit 1 when any line differs from its report,
                                                           when a folder holds no report (subfolders are read), or
                                                           when a weekly report (PROMPTS/W_weekly.md, from
                                                           OPENING_SINCE) does not name in its first line under the
                                                           title each company nobody checked, does not name each
                                                           breach next, or says all passed while one is unchecked
        python3 scripts/audit_count.py --selftest [--mutants]
"""
import os, re, sys, tempfile

TAG_ANGLE = re.compile(r'⟨([^⟩]*)⟩')
TAG_SQUARE = re.compile(r'\[((?:E\d+[a-z]?)(?:\s*[,;/]\s*E\d+[a-z]?)*)\]')
TAG_CALC = re.compile(r'\bCALC\b')
TAG_BARE_E = re.compile(r'(?<![\w-])E\d+[a-z]?\b')
EID = re.compile(r'\bE\d+[a-z]?\b')
NUM = re.compile(r'[−+-]?[$¥€£]?\d[\d,]*(?:\.\d+)?')
NA = re.compile(r'\bN/A\b')
# a heading IS the log, or the audit, only when it says so; one that merely holds the word is an ordinary section
LOG_HEAD = re.compile(r'^\s*#{1,6}[\s*_`]*(?:(?:(?:§\S+|[A-Z]?\d+[a-z]?)[.):]?\s*)?(?:[—–-]\s*)?'
                      r'(?:(?:(?:THE|FULL|RUN|APPENDIX) )?EVIDENCE LOG\b|EVIDENCE\s*(?:$|[(\[:—–*]))'
                      r'|[^\n]*?[—–:]\s*EVIDENCE LOG\b)', re.I)
AUDIT_HEAD = re.compile(r'^\s*#{1,6}\s*(?:\d+[.)]?\s*)?AUDIT(?:\s+LINES?)?\s*(?:$|[(\[:—–*]|-\s)', re.I)
QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”')
FAILED = re.compile(r'\bFAILED\b|\bNOT[ _-]REACHED\b')            # a log row's own outcome, outside any quote
FAILED_QUOTE = re.compile(r'\bquote\s*=\s*["“]?\s*FAILED\b')
AUDIT_LINE = re.compile(r'^[\s>*_`-]*AUDIT\b')
DEFINE = re.compile(r'^\s*(?:[-*+]\s*)?(?:\|\s*)?\[?(E\d+[a-z]?)\]?\s*(?:\||\]|:|\s)')

MASKS = [
    r'https?://\S+', r'\S*[\w-]\.[a-z]{2,4}/\S*', r'\S*/\S*\.[a-z]{1,4}\b',            # URLs and paths
    r'\b[a-z]{1,2}\d+[a-z]+\b', r'\bT[+-]\d+\b', r'\bNEEDS [A-Z]+ \d+\b',     # batch ids (c45h), T+30, an item number (NEEDS OPERATOR 2)
    r'`[^`]*[/_][^`]*`', r'`[^`]*\.py[^`]*`',                                # paths and commands in backticks
    r'\b\d{10}-\d{2}-\d{6}\b',                                                # accession numbers
    r'\b(?:10-[KQ]|8-K|20-F|40-F|6-K|11-K|S-[1348]|F-[14]|14A|13[DFG]|144|424B\d)\b',           # form names
    r'\b\d{4}-\d{2}-\d{2}\b', r'\b(?:19|20)\d{2}-\d{2}(?:\.\.\S+)?', r'\b(?:19|20)\d{2}\.\.\S+',
    r'\b(?:0[1-9]|1[0-2])-[0-3]\d\b',
    r'\b(?:Q[1-4]|H[12]|[1-9]M|[12]H|FY|CY)[-\s]?(?:FY)?\d{1,2}(?:/\d{2,4})?(?:[-/]\d{2,4})?\b',
    r'\b(?:Q[1-4]|H[12]|[1-9]M)[-\s]?(?:19|20)\d{2}\b', r'\bFY(?:19|20)?\d{2}\b',
    r'(?<![\d$¥€£.,])\b(?:19|20)\d{2}(?:[-–/](?:19|20)?\d{2})?\b(?!\d|,\d|%|\.\d)',
    r'\b\d{3,4}[A-Z]?\.(?:T|HK|KS|TW)\b',
    r'§\s*\d+(?:\.\d+)?', r'\b[A-Z]{1,4}-\d+[a-z]?\b', r'\b[A-Z]{1,3}\d+[a-z]?\b',
    r'\b(?i:items?|notes?|parts?|clauses?|conditions?|articles?|ex|exhibit|sections?|rules?|steps?|batch|wave|claims?|'
    r'page|agent|tier|class|layer|phase|pass|run|coordinator|tranche|series|round|fatwa|dic|asc|ias|ifrs)[\s-]?\d+[a-z]?(?:\.\d+)?\b',
    r'\b(?i:level)[\s-]?\d+[a-z]?\b(?![.,]\d)',           # "level 2" is a label; "kill level 42.5" is a figure
    r'\bL\d+(?:-\d+)?\b',
]
MASK = re.compile('|'.join(f'(?:{m})' for m in MASKS))
SENT = re.compile(r'[.!?]["”*_)]*\s+(?=[A-Z*(“"])')
SKIP_COLS = {'#', 'no', 'no.', 'rank', 'id', 'ids', 'e-id', 'source id'}


def blank_out(s, rx):
    return rx.sub(lambda m: ' ' * len(m.group(0)), s)


def defined_ids(lines):
    """E-ids the report's own evidence log defines: lines inside an EVIDENCE LOG section that open with the id. A row
    (with its indented lines) that records a FAILED or NOT REACHED fetch holds no evidence and defines nothing."""
    ids, bad, inlog, cur = set(), set(), False, None
    for l in lines:
        if re.match(r'^\s*#{1,6}\s', l):
            inlog, cur = bool(LOG_HEAD.match(l)), None
            continue
        if inlog:
            m = DEFINE.match(l)
            if m:
                cur = m.group(1)
                ids.add(cur)
            elif not l[:1].isspace():
                cur = None
            if cur and (FAILED.search(QUOTED.sub(' ', l)) or FAILED_QUOTE.search(l)):
                bad.add(cur)
    return ids - bad


def tags_in(s, ids):
    """[(start, end, class)] for every tag in s. class: E, CALC, LEDGER, or U (a tag that does not resolve)."""
    out, taken = [], [False] * len(s)

    def add(a, b, cls):
        if not any(taken[a:b]):
            out.append((a, b, cls))
            for k in range(a, b):
                taken[k] = True

    for m in TAG_ANGLE.finditer(s):
        body = m.group(1)
        es = EID.findall(body)
        if re.match(r'\s*LEDGER\b', body):
            add(m.start(), m.end(), 'LEDGER')
        elif re.search(r'\bCALC\b', body):
            add(m.start(), m.end(), 'CALC' if all(e in ids for e in es) else 'U')
        elif es and re.fullmatch(r'[\sE\d a-z,;/&+]*', body) and all(e in ids for e in es):
            add(m.start(), m.end(), 'E')
        else:
            add(m.start(), m.end(), 'U')
    for m in TAG_SQUARE.finditer(s):
        add(m.start(), m.end(), 'E' if all(e in ids for e in EID.findall(m.group(1))) else 'U')
    for m in TAG_CALC.finditer(s):
        add(m.start(), m.end(), 'CALC')
    for m in TAG_BARE_E.finditer(s):
        add(m.start(), m.end(), 'E' if m.group(0) in ids else 'U')
    return sorted(out)


def numbers_in(s, tags):
    """[(pos, token)] numeric tokens of s after the tags and the labels are masked. Typed N/A is returned as 'N/A'."""
    t = s
    for a, b, _ in tags:
        t = t[:a] + ' ' * (b - a) + t[b:]
    out = [(m.start(), 'N/A') for m in NA.finditer(t)]
    t = blank_out(t, NA)
    t = blank_out(t, MASK)
    out += [(m.start(), m.group(0)) for m in NUM.finditer(t) if re.search(r'\d', m.group(0))]
    return sorted(out)


def govern(pos, tags, lo=0, hi=None):
    """The class of the tag that governs a number at pos within [lo, hi): first after it, else last before it."""
    hi = 10 ** 9 if hi is None else hi
    after = [t for t in tags if lo <= t[0] < hi and t[0] >= pos]
    if after:
        return after[0][2]
    before = [t for t in tags if lo <= t[0] < hi and t[1] <= pos]
    return before[-1][2] if before else None


def split_row(l):
    """(cell_text, start offset) for each cell of a table row."""
    out, s = [], l
    i0 = s.index('|') + 1
    parts = s[i0:].rstrip().rstrip('|').split('|')
    off = i0
    for p in parts:
        out.append((p, off))
        off += len(p) + 1
    return out


def units(lines):
    """Yield ('table', caption, header_cells, rows[(lineno, text)]) and ('prose', [(lineno, text)]) units to count."""
    i, n, skip, fence = 0, len(lines), False, False
    while i < n:
        l = lines[i]
        if re.match(r'^\s*#{1,6}\s', l):
            skip = bool(LOG_HEAD.match(l) or AUDIT_HEAD.match(l))
            i += 1
            continue
        if skip or not l.strip():
            i += 1
            continue
        if l.lstrip().startswith('|'):
            j = i
            while j < n and lines[j].lstrip().startswith('|'):
                j += 1
            block = lines[i:j]
            k = next((x for x, r in enumerate(block) if re.match(r'^\s*\|[\s:|-]+\|?\s*$', r) and '-' in r), None)
            cap, back = [], i - 1                             # the caption: the block directly above (a blank line
            while back >= 0 and not lines[back].strip() and back >= i - 1:   # between them allowed), up to 4 lines
                back -= 1
            if back >= 0 and lines[back].rstrip().endswith(':') and re.match(r'^(?:\s*(?:[-*+]\s|\d+[.)]\s)|\s+\S)', lines[back]):
                while back >= 0 and len(cap) < 4:              # a bullet that ends in a colon introduces the table
                    cap.insert(0, lines[back])
                    if re.match(r'^\s*(?:[-*+]\s|\d+[.)]\s)', lines[back]):
                        break
                    back -= 1
                back = -1
            while (back >= 0 and lines[back].strip() and len(cap) < 4       # a bullet, a row or a fence is not a caption
                   and not re.match(r'^(?:\s*(?:[-*+]\s|\d+[.)]\s|\||```)|\s+\S)', lines[back])):   # nor a bullet's wrap
                cap.insert(0, lines[back])
                if re.match(r'^\s*#{1,6}\s', lines[back]):
                    break
                back -= 1
            cap = ' '.join(cap)
            if k is None:                                     # no separator: every row is a body row
                yield ('table', cap, [], [(i + x + 1, r) for x, r in enumerate(block)])
            else:
                head = [c.strip().strip('*').lower() for c, _ in split_row(block[k - 1])] if k else []
                yield ('table', cap, head, [(i + x + 1, r) for x, r in enumerate(block) if x > k])
            i = j
            continue
        if l.strip().startswith('```'):
            fence = not fence
            i += 1
            continue
        item = [(i + 1, l)]
        j = i + 1
        while j < n and lines[j].strip() and not re.match(r'^\s*(?:[-*+]\s|\d+[.)]\s|#{1,6}\s|\||```)', lines[j]):
            item.append((j + 1, lines[j]))
            j += 1
        yield ('prose', item)
        i = j


def count(text, caption=True, ids=None):
    """{'E','LEDGER','CALC','blank','untagged','caption','cells', 'sections': {...}, 'untagged_at': [...]} for a report
    (or a part of one, given the whole report's evidence-log ids)."""
    lines = text.splitlines()
    ids = defined_ids(lines) if ids is None else ids
    c = {'E': 0, 'LEDGER': 0, 'CALC': 0, 'blank': 0, 'untagged': 0, 'caption': 0}
    sections, at, sec = {}, [], '(preamble)'
    heads = {}
    cur = '(preamble)'
    for x, l in enumerate(lines, 1):
        if re.match(r'^\s*#{2}\s', l):
            cur = l.strip('# ').split(' — ')[0].split(' (')[0][:40]
        heads[x] = cur

    def tally(cls, tok, ln, via_caption=False):
        s = sections.setdefault(heads.get(ln, '(preamble)'), {'E': 0, 'LEDGER': 0, 'CALC': 0, 'blank': 0, 'untagged': 0})
        key = 'blank' if tok == 'N/A' else ({'E': 'E', 'CALC': 'CALC', 'LEDGER': 'LEDGER'}.get(cls, 'untagged'))
        c[key] += 1
        s[key] += 1
        if key in ('E', 'CALC', 'LEDGER') and via_caption:
            c['caption'] += 1
        if key == 'untagged':
            at.append((ln, tok))

    for u in units(lines):
        if u[0] == 'table':
            _, cap, head, rows = u
            ctags = [t for t in tags_in(cap, ids) if t[2] != 'U'] if caption else []
            ccls = ctags[-1][2] if ctags else None
            for ln, row in rows:
                if AUDIT_LINE.match(row.replace('|', ' ', 1)):
                    continue
                rtags = tags_in(row, ids)
                for ci, (cell, off) in enumerate(split_row(row)):
                    if ci < len(head) and head[ci] in SKIP_COLS:
                        continue
                    ctag = tags_in(cell, ids)
                    for pos, tok in numbers_in(cell, ctag):
                        cls = govern(pos, ctag)
                        via = False
                        if cls is None:
                            cls = govern(off + pos, rtags)
                        if cls is None and ccls:
                            cls, via = ccls, True
                        tally(cls, tok, ln, via)
        else:
            _, item = u
            joined = ' '.join(t for _, t in item)
            if AUDIT_LINE.match(joined):
                continue
            tags = tags_in(joined, ids)
            if not tags:
                continue
            bounds = [0] + [m.end() for m in SENT.finditer(joined)] + [len(joined)]
            starts, acc = [], 0
            for ln, t in item:
                starts.append((acc, ln))
                acc += len(t) + 1
            for pos, tok in numbers_in(joined, tags):
                lo = max(b for b in bounds if b <= pos)
                hi = min(b for b in bounds if b > pos) if any(b > pos for b in bounds) else len(joined)
                ln = max(s for s in starts if s[0] <= pos)[1]
                tally(govern(pos, tags, lo, hi), tok, ln)
    c['cells'] = sum(c[k] for k in ('E', 'LEDGER', 'CALC', 'blank', 'untagged'))
    c['sections'], c['untagged_at'], c['ids'] = sections, at, len(ids)
    return c


def rate(c):
    return 100.0 * (c['E'] + c['LEDGER'] + c['CALC']) / c['cells'] if c['cells'] else 0.0


def audit_line(c):
    return (f"AUDIT (whole run) — cells: {c['cells']} | E-tagged: {c['E']} | LEDGER: {c['LEDGER']} | CALC: {c['CALC']} | "
            f"blank: {c['blank']} | untagged: {c['untagged']} | sourced-rate: {rate(c):.1f}% | counted-by: audit_count.py")


def sidecar(c, rel, strict=None):
    rows = '\n'.join(f"| {k} | {sum(v.values())} | {v['E']} | {v['LEDGER']} | {v['CALC']} | {v['blank']} | {v['untagged']} |"
                     for k, v in c['sections'].items())
    by = {}
    for ln, tok in c['untagged_at']:
        by.setdefault(ln, []).append(tok)
    listing = '\n'.join(f'- L{ln}: ' + ', '.join(t) for ln, t in by.items())
    st = f' Without the caption rule the traced share would be {rate(strict):.1f}%.' if strict else ''
    return (f"# Counted audit of `{rel}` (audit_count.py)\n\n"
            f"The report's own audit is prose, so `scripts/traced_share.py` finds no figures in it. This file is the count made\n"
            f"by `scripts/audit_count.py` from the report as committed; the report itself is not edited (reports are never\n"
            f"overwritten). A reviewer reads this file only when the report has no audit figures of its own, and recounts\n"
            f"the report to check it. Evidence log ids found: {c['ids']}. Traced only through a table's caption tag:\n"
            f"{c['caption']} (a reviewer may discount these).{st}\n\n"
            f"`{audit_line(c)}`\n\n"
            f"sourced_rate: \"{rate(c):.1f}%\"\n\n"
            f"## By section\n\n| Section | counted | E | LEDGER | CALC | N/A | untagged |\n|---|---|---|---|---|---|---|\n{rows}\n\n"
            f"## Untagged numbers (report line: tokens; {c['untagged']} in all)\n\n{listing or 'none'}\n")


def sidecar_path(report_path):
    return report_path[:-3] + '-audit.md' if report_path.endswith('.md') else report_path + '-audit.md'


# ---------------------------------------------------------------- re-deriving the stated AUDIT lines, and the tally
STATED = re.compile(r'cells(?: requested)?\s*[:=\s]\s*\d')
WHOLE = re.compile(r'whole[- ]run|run[- ]level|run total|all tables|AUDIT RUN\b', re.I)
FIELDS = [('cells', r'cells(?: requested)?'), ('E', r'E-tagged'), ('LEDGER', r'LEDGER'), ('CALC', r'CALC'),
          ('blank', r'(?:N/A|blank)'), ('untagged', r'(?:SUSPECT|untagged)')]
BARE = {'E': r'E(?:-tagged)?'}                                  # without its colon the first field is also written `E 34`
FIELD_START = r'(?:^|[|;,·—–:])[\s*_`]*'                        # so a number in a line's prose is not read as a figure


def stated(line):
    """{field: int, 'rate': str} from one AUDIT line, or None. SUSPECT (the template's) and untagged (this script's)
    are the same figure: the cells that are neither traced nor a typed N/A."""
    if not AUDIT_LINE.match(line) or not STATED.search(line):
        return None
    out = {}
    for k, rx in FIELDS:
        m = re.search(r'(?<![\w-])' + rx + r'\s*:\s*(\d[\d,]*)', line)
        if not m:                                               # the colon left out: `cells 4 | E 4`
            m = re.search((r'(?<![\w-])' if k == 'cells' else FIELD_START) + BARE.get(k, rx)
                          + r'(?:\s*[:=]\s*|\s+)(\d[\d,]*)', line)
        if m:
            out[k] = int(m.group(1).replace(',', ''))
    m = re.search(r'sourced[-_ ]rate\s*[:=]?\s*\**(\d{1,3}(?:\.\d+)?)\s*%', line)
    if m:
        out['rate'] = m.group(1)
    return out if 'cells' in out else None


def rederive(text):
    """[(line number, whole?, stated figures, counted figures, [differences])] for every AUDIT line with figures. A line
    under a table audits the part of the report since the previous AUDIT line; a whole-run line audits the report."""
    lines = text.splitlines()
    ids = defined_ids(lines)
    out, prev = [], 0
    for i, l in enumerate(lines):
        st = stated(l)
        if st is None:
            continue
        whole = bool(WHOLE.search(l.split('cells')[0]))
        seg = lines if whole else lines[prev:i]
        prev = i + 1
        c = count('\n'.join(seg), ids=ids)
        got = {k: c[k] for k, _ in FIELDS}
        diffs = []
        for k, _ in FIELDS:
            want = st.get(k)
            if want is not None and got[k] != want:
                diffs.append(f'{k} stated {want}, counted {got[k]}')
        if 'rate' in st:
            dp = len(st['rate'].split('.')[1]) if '.' in st['rate'] else 0
            r = f'{rate(c):.{dp}f}'
            if r != st['rate']:
                diffs.append(f'sourced-rate stated {st["rate"]}%, counted {r}%')
        out.append((i + 1, whole, st, got, diffs))
    return out


OPENING_SINCE = '2026-12-27'                               # the day the rule began; an older report is not judged by it
OPEN_STATUS = r'(?:UNRATED|ACTIVITY[-_\s]*UNRESOLVED|N/A)'
MARKS = r'[^A-Za-z0-9]*'                                    # what may stand before a status: `⚠️ UNRATED`
TICKER = re.compile(r'[A-Z0-9][A-Z0-9./\-]*')
COLUMN = re.compile(r'(?:screen|halal)(?:\s+(?:status|verdict|result))?(?:\s*\(.*\))?', re.I)
MDLINK = re.compile(r'\[([^\]]*)\]\([^)]*\)')
OPENING = re.compile(r'^[\s>*_`-]*Not checked yet:(.*)$')
STAMP = re.compile(r'^[\s>*_`-]*LOW CONFIDENCE\b|^\s*<!--.*-->\s*$')     # §B8's stamp stands above everything
SENT_END = re.compile(r'''[.!?;](?=["'*_)\]`]*(?:\s+["'*_(\[`]*[A-Z]|\s*$))''')
PATCH_HEAD = re.compile(r'^([ \t]*)screen[ \t]*:[ \t]*(.*)$')
NAME = r'''["']?(?<![\w./-])([A-Z0-9][A-Z0-9./\-]*)["']?[ \t]*:'''
VALUE = r'''["']?((?i:ACTIVITY[ _-]+UNRESOLVED)|[A-Za-z][A-Za-z/·-]*)(?![\w/·-])(?!["']?[ \t]*:)'''
STATUS_KEY = re.compile(r'''(?:^|[{,])[ \t]*["']?(?i:status)["']?[ \t]*:[ \t]*''' + VALUE)
BARE_VALUE = re.compile(r'^[ \t]*\{?[ \t]*' + VALUE)
FLOW_ENTRY = re.compile(NAME + r'[ \t]*(\{(?:[^{}]|\{[^{}]*\})*\}|[^,{}]*)')
ALL_PASSED = re.compile(
    r'(?<![\w-])(?<!not )(?:the (?:whole )?(?:book|portfolio)|everything|every (?:held )?(?:holding|company|position|name)(?: held)?|'
    r'all(?: of)?(?: (?:the|your|our))?(?: \d+)?(?: other)?(?: held)?(?: (?:holdings?|companies|positions|names))?)'
    r'[\s*_]+(?:(?:has|have) )?(?:passed|passes|pass|broke no rules?|breaks no rules?)\b', re.I)


def is_open(s):
    return re.match(MARKS + OPEN_STATUS, s, re.I) is not None


def is_fail(s):
    return re.match(MARKS + 'FAIL', s, re.I) is not None


def status_of(rest, below, indent):
    "(the status one patch entry gives, or None; how many of the lines below it are its own)"
    own = []
    for l in below:
        if l.strip() and len(l) - len(l.lstrip()) <= indent:
            break
        own.append(l)
    kids = [l for l in own if l.strip() and not l.lstrip().startswith('#')]
    depth = len(kids[0]) - len(kids[0].lstrip()) if kids else 0
    kids = [l.strip() for l in kids if len(l) - len(l.lstrip()) == depth]      # its own keys, not a grandchild's
    rest = re.split(r'(?:^|\s)#', rest)[0].strip()
    m = STATUS_KEY.search(rest) or next(filter(None, map(STATUS_KEY.search, kids)), None)
    if m:
        return m.group(1), len(own)
    m = BARE_VALUE.match(rest if rest.strip('{ ') else (kids[0] if kids else ''))
    return (m.group(1) if m else None), 0


def patch_entries(text):
    "[(ticker, status, settles)] from every `screen:` of the report. Only the first top-level block settles a company."
    lines, out, first = text.splitlines(), [], True
    for i, l in enumerate(lines):
        h = PATCH_HEAD.match(l)
        if not h:
            continue
        ind, rest = len(h.group(1)), h.group(2).strip()
        if rest.startswith('{') and rest.count('{') == rest.count('}'):       # flow style: the whole map on one line
            for m in FLOW_ENTRY.finditer(rest[1:]):
                v = STATUS_KEY.search(m.group(2)) or BARE_VALUE.match(m.group(2))
                if v:
                    out.append((m.group(1), v.group(1), False))
            continue
        block = []
        for b in lines[i + 1:]:
            if b.strip() and len(b) - len(b.lstrip()) <= ind:
                break
            block.append(b)
        settles, first = first and not ind and bool(block), first and not (not ind and block)
        x = 0
        while x < len(block):
            m = re.match(r'^([ \t]+)' + NAME + r'(.*)$', block[x])
            x += 1
            if m:
                v, used = status_of(m.group(3), block[x:], len(m.group(1)))
                x += used
                if v:
                    out.append((m.group(2), v, settles))
    return out


def statuses(text):
    "({company: status}, {companies with a breach}). The patch speaks over the tables; an open status wins over a table's other rows."
    table, breach, cols = {}, set(), None
    for l in text.splitlines():
        cells = [re.sub(r'[*`]', '', MDLINK.sub(r'\1', c)).strip() for c in l.strip().strip('|').split('|')] if l.lstrip().startswith('|') else []
        if not cells:
            cols = None
        elif 'Ticker' in cells and any(COLUMN.fullmatch(c) for c in cells):
            cols = (cells.index('Ticker'), [i for i, c in enumerate(cells) if COLUMN.fullmatch(c)])
        elif cols and len(cells) > cols[0] and cells[cols[0]] != 'N/A' and TICKER.fullmatch(cells[cols[0]]):
            t = cells[cols[0]]
            for i in cols[1]:
                if i < len(cells):
                    s = cells[i]
                    if is_fail(s):
                        breach.add(t)
                    if t not in table or is_open(s) or (not is_open(table[t]) and not is_fail(table[t])):
                        table[t] = s
    patch, added = {}, {}
    for t, v, settles in patch_entries(text):
        loud = is_open(v) or is_fail(v)
        if not (loud or v[0].isupper()):
            continue
        if settles:
            if t not in patch or is_open(v) or not is_open(patch[t]):
                patch[t] = v
        elif loud and (t not in added or is_open(v)):
            added[t] = v
    breach = {t for t in breach if t not in patch} | {t for t, v in list(patch.items()) + list(added.items()) if is_fail(v)}
    st = {**table, **patch}
    st.update({t: v for t, v in added.items() if not is_open(st.get(t, ''))})
    return st, breach


def unchecked(text):
    """The companies a weekly report ends without a verdict on. The patch's `screen:` block speaks for each company it names, the Screen
    (or Halal) column for the rest: two of six real runs left the unrated ones out of the patch, or in a comment there (2026-12-27)."""
    return [t for t, s in statuses(text)[0].items() if is_open(s)]


def head_lines(text):
    "(the first line under the title, the other lines that may name the breaches: its paragraph, or the next one)"
    lines = text.splitlines()
    t = next((i for i, l in enumerate(lines) if re.match(r'^#{1,6}\s', l)), None)
    body = lines[t + 1:] if t is not None and lines[t].startswith('# ') else lines
    i = 0
    while i < len(body) and (not body[i].strip() or STAMP.match(body[i])):
        i += 1
    paras = []
    while i < len(body) and len(paras) < 2 and not re.match(r'^\s*(?:#|```)', body[i]):
        p = []
        while i < len(body) and body[i].strip() and not re.match(r'^\s*(?:#|```)', body[i]):
            p.append(body[i])
            i += 1
        paras.append(p)
        while i < len(body) and not body[i].strip():
            i += 1
    if not paras:
        return '', []
    return paras[0][0], paras[0][1:] or (paras[1] if len(paras) > 1 else [])


def named(t, s):
    return re.search(r'(?<![\w.-])' + re.escape(t) + r'(?![\w-])', s) is not None


def opening(text):
    "The unchecked companies that the first line under the title does not name, up to the end of its first sentence."
    m = OPENING.match(head_lines(text)[0])
    said = m.group(1) if m else ''
    said = SENT_END.split(said, maxsplit=1)[0]
    if re.match(MARKS + r'none\b', said, re.I):
        said = ''
    return [t for t in unchecked(text) if not named(t, said)]


def breaches_unsaid(text):
    "The companies with a breach that are not named after the first line's own sentence, in it or in the next line."
    first, after = head_lines(text)
    cut = SENT_END.search(first)
    rest = '\n'.join([first[cut.end():] if cut else ''] + after)
    return sorted(t for t in statuses(text)[1] if not named(t, rest))


def all_passed(text):
    "The words that say the whole book passed, while a company is unchecked (PROMPTS/W_weekly.md forbids them), or None."
    if not unchecked(text):
        return None
    keep, inlog = [], False
    for l in text.splitlines():
        if re.match(r'^\s*#{1,6}\s', l):
            inlog = bool(LOG_HEAD.match(l))
        if not inlog:
            keep.append(l)
    m = ALL_PASSED.search('\n'.join(keep))
    return ' '.join(m.group(0).split()) if m else None


def run_id(path):
    b = os.path.basename(path)
    return b[4:-3] if b.startswith('RUN_') and b.endswith('.md') else b


def reports(paths):
    out = []
    for p in paths:
        if os.path.isdir(p):
            out += [os.path.join(d, f) for d, _, fs in os.walk(p) for f in fs       # dated subfolders too
                    if f.startswith('RUN_') and f.endswith('.md') and not f.endswith('-audit.md')]
        else:
            out.append(p)
    key = lambda p: (re.search(r'\d{4}-\d{2}-\d{2}', run_id(p)).group(0) if re.search(r'\d{4}-\d{2}-\d{2}', run_id(p))
                     else '', run_id(p))
    return sorted(set(out), key=key)


def check_runs(paths):
    """Re-derive every AUDIT line of every report, then tally the runs in date order. -> (printed lines, exit code)."""
    lines, bad, unsaid, rows, tot = [], 0, 0, [], {'cells': 0, 'traced': 0}
    for p in reports(paths):
        text = open(p, encoding='utf-8').read()
        rd = rederive(text)
        c = count(text)
        day = re.match(r'W-(\d{4}-\d{2}-\d{2})', run_id(p))
        judged = bool(day) and day.group(1) >= OPENING_SINCE
        left = opening(text) if judged else []
        hid = breaches_unsaid(text) if judged else []
        words = all_passed(text) if judged else None
        if left:
            lines.append(f'  UNSAID  {run_id(p)}: not checked, and not named in a first line `Not checked yet: ...`: {", ".join(left)}')
        if hid:
            lines.append(f'  UNSAID  {run_id(p)}: a breach, and not named in the line after the first: {", ".join(hid)}')
        if words:
            lines.append(f'  UNSAID  {run_id(p)}: says `{words}` while a company is not checked; give the count')
        unsaid += bool(left or hid or words)
        for ln, whole, st, got, diffs in rd:
            bad += bool(diffs)
            lines.append(f'  {"DIFFERS" if diffs else "ok     "} {run_id(p)} L{ln}{" (whole run)" if whole else ""}: '
                         + ('; '.join(diffs) if diffs else f'cells {got["cells"]}, re-derived exactly'))
        if not rd:
            lines.append(f'  no-line {run_id(p)}: no AUDIT figures to re-derive (counted: {audit_line(c)}); '
                         f'--write gives it a sidecar')
        tr = c['E'] + c['LEDGER'] + c['CALC']
        tot['cells'] += c['cells']
        tot['traced'] += tr
        rows.append(f'| {run_id(p)} | {c["cells"]} | {tr} | {rate(c):.1f}% | {len(rd)} | '
                    f'{sum(1 for r in rd if r[4])} |')
    empty = [p for p in paths if os.path.isdir(p) and not reports([p])]          # nothing read is not a pass
    share = 100.0 * tot['traced'] / tot['cells'] if tot['cells'] else 0.0
    lines += ['', '| Run | cells | traced | sourced-rate | AUDIT lines | differing |', '|---|---|---|---|---|---|'] + rows
    lines.append(f'| all runs | {tot["cells"]} | {tot["traced"]} | {share:.1f}% | | {bad} |')
    lines.append(f'audit check: {bad} AUDIT line(s) differ from their own report' if bad else
                 'audit check: every AUDIT line re-derived exactly')
    if unsaid:
        lines.append(f'audit check: {unsaid} weekly report(s) do not say first what was not checked, or what broke')
    for p in empty:
        lines.append(f'audit check: no RUN_*.md report found in {p}')
    return lines, (1 if bad or unsaid or empty else 0)


# ---------------------------------------------------------------- selftest: fixed cases, each a way the count goes wrong
LOG = "\n## EVIDENCE LOG\n- [E1] curl https://x.example/a quote=\"Debt 1,234\"\n| E2 | https://x.example/b | \"Cash 56\" |\n"
CASES = [  # (report text, expected (cells, E, LEDGER, CALC, blank, untagged))
    ("## X5\n| Test | Value | Result |\n|---|---|---|\n| debt | $1,234M ⟨E1⟩ | 12.5% ⟨CALC⟩ |\n" + LOG,
     (2, 1, 0, 1, 0, 0)),                                         # a cell's own tag; the header row is not counted
    ("## X5\n| Test | Value |\n|---|---|\n| debt | $1,234M ⟨E9⟩ |\n| cash | $56M [E2] |\n" + LOG,
     (2, 1, 0, 0, 0, 1)),                                         # E9 is not in the log: untagged, never traced
    ("## X1\n- Sales were $4,209.1M in FY2025 ⟨E1⟩. Margin rose to 17.0%.\n- No tag here: $99M.\n" + LOG,
     (2, 1, 0, 0, 0, 1)),                                         # a tag never reaches into the next sentence; untagged prose lines are out of scope
    ("## X2\n- Q3-2026 revenue on 2026-09-30 was $553.0M ⟨E2⟩ per Item 2 of the 10-Q, §5 clause 4, T3 and RF-21.\n" + LOG,
     (1, 1, 0, 0, 0, 0)),                                         # dates, periods and ids are labels, not cells
    ("## X3\n| # | Source | Target | Id |\n|---|---|---|---|\n| 1 | Example Bank A | $235 | ⟨E1⟩ |\n| 2 | Example Bank B | N/A·NOT_PUBLISHED | ⟨E1⟩ |\n" + LOG,
     (2, 1, 0, 0, 1, 0)),                                         # the row's Id column tags the row; # column skipped; typed N/A is blank
    ("## X5\nAUDIT (X5): 41 numbers, every filing input E-tagged ⟨E1⟩, ratios CALC.\n- Debt $1,234M ⟨E1⟩\n  and cash $56M ⟨E2⟩.\n" + LOG,
     (2, 2, 0, 0, 0, 0)),                                         # the AUDIT summary is not counted; a wrapped line counts once
    ("## X6\n- Carried 120 units ⟨LEDGER:W-2026-01-08 L5⟩; value $9,000 ⟨E1, E2⟩; spare $5 ⟨E1, E7⟩.\n" + LOG,
     (3, 1, 1, 0, 0, 1)),                                         # LEDGER; a multi-id tag resolves only if every id does
    ("### X2a — quarters ⟨E1⟩\n| Quarter | Sales |\n|---|---|\n| Q1-2023 | 887.9 |\n| Q2-2023 | 1,000.4 |\n" + LOG,
     (2, 2, 0, 0, 0, 0)),                                         # a caption tag governs an untagged table
    ("## X1\n| A | B |\n|---|---|\n| x | 5 |\n" + LOG, (1, 0, 0, 0, 0, 1)),   # a table cell with no tag anywhere is untagged
    ("## H1\nFrom the filings ⟨E1⟩. $M.\nEvery fiscal year filed.\n\n| FY | Revenue |\n|---|---|\n| 2009 | 588.2 |\n" + LOG,
     (1, 1, 0, 0, 0, 0)),                                         # a caption paragraph above the table, its tag on its first line
    ("## H1\nFrom the filings ⟨E8⟩.\n| FY | Revenue |\n|---|---|\n| 2009 | 588.2 |\n" + LOG,
     (1, 0, 0, 0, 0, 1)),                                         # a caption whose E-id is not in the log governs nothing
    ("## X1\n- Sales $1M ⟨E1⟩.\n\n| A | B |\n|---|---|\n| x | 5 |\n" + LOG,
     (2, 1, 0, 0, 0, 1)),                                         # a tagged bullet above a table is not its caption
    ("## X1\n- **Eight quarters** ⟨E1, E2⟩\n  of revenue, JPY bn:\n  | Q | Rev |\n  |---|---|\n  | a | 450.0 |\n" + LOG,
     (1, 1, 0, 0, 0, 0)),                                         # ... unless it ends in a colon: then it introduces the table
    ("## W3 — Evidence the edge is real\n| A | B |\n|---|---|\n| x | 5 |\n" + LOG, (1, 0, 0, 0, 0, 1)),   # not the log
    ("## X1\n- Sales $1M ⟨E7⟩.\n## 9. Evidence: what was fetched\n- [E7] https://x.example/c \"Sales 1\"\n", (1, 1, 0, 0, 0, 0)),
    ("## Audit of last week's signals\n| A | B |\n|---|---|\n| x | 5 |\n" + LOG, (1, 0, 0, 0, 0, 1)),     # not the audit
    ("## AUDIT — whole run\n| A | B |\n|---|---|\n| x | 5 |\n" + LOG, (0, 0, 0, 0, 0, 0)),
    ("## X1\n- Debt $9M ⟨E7⟩.\n" + LOG + "- [E7] fetch https://x.example/c → HTTP 403 → FAILED, no quote\n",
     (1, 0, 0, 0, 0, 1)),                                         # a failed fetch defines no id
    ("## X1\n- Debt $9M ⟨E7⟩.\n" + LOG + "- [E7] https://x.example/c → NOT REACHED\n", (1, 0, 0, 0, 0, 1)),
    ("## X1\n- Debt $9M ⟨E7⟩.\n" + LOG + "[E7] tool=fetch url=https://x.example/c\n      → FAILED: HTTP 403\n",
     (1, 0, 0, 0, 0, 1)),                                         # ... on the row's indented line too
    ("## X1\n- Debt $9M ⟨E7⟩.\n" + LOG + "- [E7] https://x.example/c quote=\"The merger FAILED. Debt 9\"\n",
     (1, 1, 0, 0, 0, 0)),                                         # the word inside a quote is the source's, not the fetch's
    ("## X1\n| A | B |\n|---|---|\n| x | kill level 42.5 |\n" + LOG, (1, 0, 0, 0, 0, 1)),   # a level is a figure
    ("## X1\n| A | B |\n|---|---|\n| x | level 2 |\n" + LOG, (0, 0, 0, 0, 0, 0)),             # ... a numbered level is a label
]
# (label, AUDIT line under a table of one E-tagged cell, does it differ). The colon is optional; prose holds no figure.
LINE_CASES = [
    ('figures without colons are read', 'AUDIT — cells 4 | E 4 | LEDGER 0 | sourced-rate 100%', True),
    ('... and pass when they are right', '**AUDIT — Q1: cells 1 | E 1 | LEDGER 0 | CALC 0 | N/A 0 | sourced-rate 100%.**', False),
    ('a rate without its colon is compared', 'AUDIT — cells: 1 | E-tagged: 1 | sourced-rate 50%', True),
    ('... and passes when it is right', 'AUDIT — cells: 1 | E-tagged: 1 | sourced rate 100%', False),
    ("a number in the line's prose is not a figure", 'AUDIT — cells 1 | E/CALC 7 | see the CALC 2 rows and LEDGER 3 below', False),
]
WANT_LINE = 'AUDIT (whole run) — cells: 2 | E-tagged: 1 | LEDGER: 0 | CALC: 1 | blank: 0 | untagged: 0 | sourced-rate: 100.0%'

MUTANTS = {  # each breaks one rule; the selftest must fail on every one
    'unresolved-traced (an E-id missing from the log counts as E-tagged)':
        ("add(m.start(), m.end(), 'E' if m.group(0) in ids else 'U')", "add(m.start(), m.end(), 'E')",
         "elif es and re.fullmatch(r'[\\sE\\d a-z,;/&+]*', body) and all(e in ids for e in es):",
         "elif es:",
         "add(m.start(), m.end(), 'E' if all(e in ids for e in EID.findall(m.group(1))) else 'U')",
         "add(m.start(), m.end(), 'E')"),
    'untagged-dropped (cells with no class are not counted)':
        ("    c['cells'] = sum(c[k] for k in ('E', 'LEDGER', 'CALC', 'blank', 'untagged'))",
         "    c['cells'] = sum(c[k] for k in ('E', 'LEDGER', 'CALC', 'blank'))"),
    'subtotal-counted (an AUDIT summary line is counted as cells)':
        ("            if AUDIT_LINE.match(joined):\n                continue\n", ""),
    'wrap-twice (a wrapped continuation line is counted again on its own)':
        ("        yield ('prose', item)\n        i = j\n", "        yield ('prose', item)\n        i = i + 1\n"),
    'sentence-leak (a tag reaches numbers in another sentence)':
        ("tally(govern(pos, tags, lo, hi), tok, ln)", "tally(govern(pos, tags), tok, ln)"),
    'caption-unresolved (a caption tag missing from the log governs its table)':
        ("ctags = [t for t in tags_in(cap, ids) if t[2] != 'U'] if caption else []", "ctags = [(a_, b_, 'E') for a_, b_, _ in tags_in(cap, ids)] if caption else []"),
    'labels-counted (dates and ids are counted as cells)':
        ("    t = blank_out(t, MASK)\n", ""),
    'stated-not-compared (an AUDIT line\'s figures are not compared with the count)':
        ("            if want is not None and got[k] != want:", "            if False:"),
    'rate-not-compared (a stated sourced-rate is not compared)':
        ("            if r != st['rate']:", "            if False:"),
    'whole-as-part (a whole-run line is checked against only the part above it)':
        ("        seg = lines if whole else lines[prev:i]", "        seg = lines[prev:i]"),
    'no-part-boundary (a table\'s line is checked against the report from its start)':
        ("        prev = i + 1\n", ""),
    'opening-unread (a weekly report that hides an unrated company passes)':
        ("        unsaid += bool(left or hid or words)", "        unsaid += bool(hid or words)"),
    'opening-anywhere (the line may stand anywhere in the report)':
        ("    m = OPENING.match(head_lines(text)[0])", "    m = re.search(OPENING.pattern, text, re.M)"),
    'opening-one-is-enough (one name in the line stands for all)':
        ("    return [t for t in unchecked(text) if not", "    return [] if said else [t for t in unchecked(text) if not"),
    'opening-every-day (a report older than the rule is judged by it)':
        ("day.group(1) >= OPENING_SINCE\n", "True\n"),
    'opening-patch-only (a company the patch leaves out is not seen)':
        ("                        table[t] = s\n", "                        pass\n"),
    'opening-table-only (a verdict the patch gives is not seen)':
        ("    for t, v, settles in patch_entries(text):\n", "    for t, v, settles in []:\n"),
    'colon-needed (a field written without its colon is not read)':
        ("        if not m:                                               # the colon", "        if False:                                               # the colon"),
    'rate-colon-needed (a rate written without its colon is not read)':
        ("sourced[-_ ]rate\\s*[:=]?\\s*", "sourced-rate\\s*:\\s*"),
    'prose-figure (a number anywhere in the line is a figure)':
        ("(r'(?<![\\w-])' if k == 'cells' else FIELD_START)", "r'(?<![\\w-])'"),
    'run-is-part (`AUDIT RUN` is checked as a part)':
        ("|all tables|AUDIT RUN\\b'", "|all tables'"),
    'evidence-word (a heading that holds the word is the log)':
        ("LOG_HEAD = re.compile(", "LOG_HEAD = re.compile(r'^\\s*#{1,6}\\s.*\\bEVIDENCE\\b', re.I) or ("),
    'audit-word (a heading that begins with the word is the audit)':
        ("AUDIT_HEAD = re.compile(", "AUDIT_HEAD = re.compile(r'^\\s*#{1,6}\\s*AUDIT\\b', re.I) or ("),
    'failed-defines (a failed fetch defines its id)':
        ("    return ids - bad\n", "    return ids\n"),
    'level-masked (a level with decimals is a label)':
        ("[\\s-]?\\d+[a-z]?\\b(?![.,]\\d)',", "[\\s-]?\\d+[a-z]?(?:\\.\\d+)?\\b',"),
    'last-row-wins (a later row settles an open one)':
        ("if t not in table or is_open(s) or (not is_open(table[t]) and not is_fail(table[t])):", "if True:"),
    'status-first-only (the patch status must be the first key)':
        ("    m = STATUS_KEY.search(rest) or next(filter(None, map(STATUS_KEY.search, kids)), None)\n",
         "    m = re.match(r'\\{?\\s*status\\s*:\\s*' + VALUE, rest)\n"),
    'key-as-status (a key is read as the status)':
        ("""(?![\\w/·-])(?!["']?[ \\t]*:)\'\'\'""", """(?![\\w/·-])\'\'\'"""),
    'case-exact (a status is matched in capitals only)':
        ("return re.match(MARKS + OPEN_STATUS, s, re.I) is not None", "return re.match(MARKS + OPEN_STATUS, s) is not None"),
    'hyphen-exact (ACTIVITY UNRESOLVED needs its hyphen)':
        ("ACTIVITY[-_\\s]*UNRESOLVED", "ACTIVITY-UNRESOLVED"),
    'anchored (a mark before the status hides it)':
        ("return re.match(MARKS + OPEN_STATUS, s, re.I) is not None", "return re.match(OPEN_STATUS, s, re.I) is not None"),
    'screen-header-only (a Halal column is not read)':
        ("COLUMN = re.compile(r'(?:screen|halal)", "COLUMN = re.compile(r'(?:screen)"),
    'link-unread (a linked ticker skips its row)':
        ("MDLINK.sub(r'\\1', c)", "c"),
    'slash-unread (a ticker with a slash skips its row)':
        ("TICKER = re.compile(r'[A-Z0-9][A-Z0-9./\\-]*')", "TICKER = re.compile(r'[A-Z0-9][A-Z0-9.\\-]*')"),
    'nested-unread (an indented screen block is not read)':
        ("        h = PATCH_HEAD.match(l)\n        if not h:", "        h = PATCH_HEAD.match(l)\n        if not h or h.group(1):"),
    'nested-settles (any block settles a company)':
        ("settles, first = first and not ind and bool(block), ", "settles, first = True, "),
    'flow-unread (a one-line screen map is not read)':
        ("            for m in FLOW_ENTRY.finditer(rest[1:]):\n", "            for m in []:\n"),
    'title-preamble (the line may follow other text)':
        ("    m = OPENING.match(head_lines(text)[0])", "    m = re.search(OPENING.pattern, re.split(r'^## ', text, maxsplit=1, flags=re.M)[0], re.M)"),
    'stamp-refused (the low-confidence stamp counts as the first line)':
        ("or STAMP.match(body[i])", ""),
    'whole-line-said (every name in the line counts, after `none` too)':
        ("    said = SENT_END.split(said, maxsplit=1)[0]\n    if re.match(MARKS + r'none\\b', said, re.I):\n        said = ''\n", ""),
    'breach-unnamed (a breach need not be named)':
        ("    return sorted(t for t in statuses(text)[1] if not named(t, rest))", "    return []"),
    'all-passed-allowed (the words stand while one is unchecked)':
        ("    m = ALL_PASSED.search(", "    m = None and ALL_PASSED.search("),
    'flat-folder (subfolders are not read)':
        ("for d, _, fs in os.walk(p) for f in fs", "for d, _, fs in [next(os.walk(p))] for f in fs"),
    'empty-passes (a folder with no report passes)':
        ("(1 if bad or unsaid or empty else 0)", "(1 if bad or unsaid else 0)"),
}


# (label, file name, what stands before the first section, the patch or table, exit code). Invented tickers.
_PATCH = '## LEDGER PATCH\n```yaml\nscreen:\n  EX-A: { status: PASS, debt_mc: "3%" }\n  EX-B: { status: UNRATED }\n  EX-C: { status: UNRATED }\nadjustment: { period: 0 }\n```\n'
_TABLE = '## W2\n| Ticker | Price | Screen |\n|---|---|---|\n| EX-A | N/A | PASS |\n| EX-B | N/A | **UNRATED** |\n| EX-C | N/A | N/A·NOFILING |\n'
_BOTH = '**Not checked yet: EX-B, EX-C. Nothing below says they are allowed.**\n'
OPENING_CASES = [
    ('both named first', 'RUN_W-2027-01-04.md', _BOTH, _PATCH, 0),
    ('no first line', 'RUN_W-2027-01-04.md', '2 passed your rules.\n', _PATCH, 1),
    ('one left out', 'RUN_W-2027-01-04.md', 'Not checked yet: EX-B.\n', _PATCH, 1),
    ('a longer name is not the name', 'RUN_W-2027-01-04.md', 'Not checked yet: EX-B, EX-CC.\n', _PATCH, 1),
    ('said only below', 'RUN_W-2027-01-04.md', '', '## W4\n' + _BOTH + _PATCH, 1),
    ('no patch: the table counts', 'RUN_W-2027-01-04-b.md', '', _TABLE, 1),
    ('the patch leaves the unrated out', 'RUN_W-2027-01-04.md', '', _TABLE + '\n' + _PATCH.replace('  EX-B: { status: UNRATED }\n  EX-C: { status: UNRATED }\n', '  # EX-B EX-C: UNRATED, carried\n'), 1),
    ('the patch settles what the table had open', 'RUN_W-2027-01-04.md', 'Every company held has been checked.\nBreaks a rule: EX-B, EX-C.\n', _TABLE + '\n' + _PATCH.replace('UNRATED', 'FAIL'), 0),
    ('no patch, both named', 'RUN_W-2027-01-04-b.md', _BOTH, _TABLE, 0),
    ('older than the rule', 'RUN_W-2026-01-19.md', '', _PATCH, 0),
    ('another letter', 'RUN_D-2027-01-04.md', '', _PATCH, 0),
    ('all checked', 'RUN_W-2027-01-04.md', 'Every company held has been checked.\n', _PATCH.replace('UNRATED', 'PASS'), 0),
]
_W = 'RUN_W-2027-01-04.md'
_ONE = 'Not checked yet: EX-B. Nothing below says they are allowed.\n'
_DONE = 'Every company held has been checked.\n'


def _patch(*entries):
    return '## LEDGER PATCH\n```yaml\nscreen:\n  EX-A: { status: PASS }\n' + ''.join(f'  {e}\n' for e in entries) + '```\n'


def _tab(status, head='Screen', ticker='EX-B'):
    return f'## W2\n| Ticker | {head} |\n|---|---|\n| EX-A | PASS |\n| {ticker} | {status} |\n'


_OPEN = _patch('EX-B: { status: UNRATED }')
_BAD = _patch('EX-B: { status: UNRATED }', 'EX-D: { status: FAIL }')
OPENING_CASES += [
    ("a later table's PASS does not settle an open row", _W, '', _tab('UNRATED') + _tab('PASS'), 1),
    ('... the patch does', _W, _DONE, _tab('UNRATED') + _tab('PASS') + _patch('EX-B: { status: PASS }'), 0),
    ('status is not the first key', _W, '', _patch('EX-B: { screened: 2026-12-01, status: UNRATED }'), 1),
    ('... and settles the table', _W, _DONE, _tab('UNRATED') + _patch('EX-B: { screened: 2026-12-01, status: PASS }'), 0),
    ('status is not the first line of a block entry', _W, '', _patch('EX-B:', '  screened: 2026-12-01', '  status: UNRATED'), 1),
    ('a key is not a status', _W, '', _tab('UNRATED') + _patch('EX-B: { DIC: none, screened: 2026-12-01 }'), 1),
    ('a title-case status', _W, '', _tab('Unrated'), 1),
    ('n/a in small letters, in the patch', _W, '', _patch('EX-B: { status: n/a }'), 1),
    ('a small-letter word that is not a status', _W, _ONE, _tab('UNRATED') + _patch('EX-B: carried'), 0),
    ('ACTIVITY UNRESOLVED with a space', _W, '', _tab('ACTIVITY UNRESOLVED'), 1),
    ('... in the patch', _W, '', _patch('EX-B: { status: ACTIVITY UNRESOLVED }'), 1),
    ('a mark before the status', _W, '', _tab('⚠️ UNRATED'), 1),
    ('a status that only remembers being unrated', _W, _DONE, _tab('✅ PASS (was UNRATED)'), 0),
    ('the column is headed Halal', _W, '', _tab('UNRATED', 'Halal'), 1),
    ('a column about the screen is not its status', _W, _DONE, _tab('n/a', 'Screen date'), 0),
    ('the ticker is a link', _W, '', _tab('UNRATED', ticker='[EX-B](https://x.example/b)'), 1),
    ('... named, it passes', _W, _ONE, _tab('UNRATED', ticker='[EX-B](https://x.example/b)'), 0),
    ('a share class with a slash', _W, '', _tab('UNRATED', ticker='EX-B/A'), 1),
    ('... named, it passes', _W, 'Not checked yet: EX-B/A.\n', _tab('UNRATED', ticker='EX-B/A'), 0),
    ('a nested screen block', _W, '', '```yaml\nledger_patch:\n  screen:\n    EX-B: { status: UNRATED }\n```\n', 1),
    ('a nested block settles nothing', _W, '', _tab('UNRATED') + '```yaml\ntests:\n  screen:\n    EX-B: PASS\n```\n', 1),
    ('a flow-style screen map', _W, '', '```yaml\nscreen: { EX-A: { status: PASS }, EX-B: { status: UNRATED } }\n```\n', 1),
    ('... with all passed', _W, _DONE, '```yaml\nscreen: { EX-A: { status: PASS }, EX-B: PASS }\n```\n', 0),
    ('the line under a preamble', _W, '**Holdings are old.**\n' + _ONE, _OPEN, 1),
    ("§B8's stamp may stand above it", _W, 'LOW CONFIDENCE — DO NOT ACT: fetch failed (E3)\n\n' + _ONE, _OPEN, 0),
    ('the line under a ### section', _W, '', '### W2\nPrices.\n\n' + _ONE + _OPEN, 1),
    ('a name after `none` is not named', _W, 'Not checked yet: none. EX-B is carried.\n', _OPEN, 1),
    ('a name in the next sentence is not named', _W, 'Not checked yet: EX-C. EX-B is carried.\n', _OPEN, 1),
    ('a dot inside the sentence does not end it', _W, 'Not checked yet: EX-C (no filing since Dec. 1), EX-B.\n', _OPEN, 0),
    ('a breach left out of the next line', _W, _ONE + 'No new breach.\n', _BAD, 1),
    ('the next line names it', _W, _ONE + 'Breaks a rule: EX-D.\n', _BAD, 0),
    ('... or the next paragraph', _W, _ONE + '\nBreaks a rule: EX-D.\n', _BAD, 0),
    ('... or the first line after its own sentence', _W, 'Not checked yet: EX-B. EX-D breaks a rule.\n', _BAD, 0),
    ('a breach only a table shows', _W, _ONE, _tab('UNRATED') + '| EX-D | FAIL |\n', 1),
    ('all passed while one is unchecked', _W, _ONE, '## W2\nAll holdings passed the screen.\n' + _OPEN, 1),
    ('the count instead', _W, _ONE, '## W2\nNot all passed: 1 of 2 checked; all 6 price passes ran.\n' + _OPEN, 0),
    ('all passed once all are checked', _W, _DONE, '## W2\nAll holdings passed.\n' + _patch('EX-B: { status: PASS }'), 0),
]


def selftest():
    ok = n = 0
    for i, (text, want) in enumerate(CASES, 1):
        c = count(text)
        got = (c['cells'], c['E'], c['LEDGER'], c['CALC'], c['blank'], c['untagged'])
        good = got == want
        ok += good
        n += 1
        print(f"  {'ok ' if good else 'BAD'} case {i}: want {want} got {got}")
    line = audit_line(count(CASES[0][0]))
    good = line.startswith(WANT_LINE) and line.endswith('counted-by: audit_count.py')
    ok += good
    n += 1
    print(f"  {'ok ' if good else 'BAD'} the AUDIT line: {line}")
    fx = os.environ.get('AUDIT_COUNT_FIXTURES') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixtures',
                                                                  'audit_count')
    runs = sorted(os.path.join(fx, f) for f in os.listdir(fx) if f.startswith('RUN_'))
    out, rc = check_runs(runs)
    good = rc == 0 and sum(l.startswith('  ok') for l in out) == 7 and '| all runs | 25 | 19 | 76.0% | | 0 |' in out
    order = [l.split(' |')[0][2:] for l in out if l.startswith('| ') and '-2026-' in l]
    good &= order == ['W-2026-01-15', 'D-2026-01-16', 'W-2026-01-22']
    ok += good
    n += 1
    print(f"  {'ok ' if good else 'BAD'} the fixture run logs: every AUDIT line re-derived exactly, the runs tallied in date order")
    w = open(os.path.join(fx, 'RUN_W-2026-01-15.md'), encoding='utf-8').read()
    first = '`AUDIT — cells: 13 | E-tagged: 4 | LEDGER: 1 | CALC: 4 | N/A: 3 | SUSPECT: 1 | sourced-rate: 69.2%`'
    whole = 'AUDIT (whole run) — cells: 15 |'
    for label, a, b, want in [
            ('an E-tagged figure one too high', first, first.replace('E-tagged: 4', 'E-tagged: 5'), 'E stated 5, counted 4'),
            ('a sourced-rate the cells do not give', first, first.replace('69.2%', '79.2%'), 'sourced-rate stated 79.2%'),
            ('a line that does not add up (SUSPECT)', first, first.replace('SUSPECT: 1', 'SUSPECT: 0'), 'untagged stated 0'),
            ('a whole-run line claiming more cells', whole, whole.replace('15', '17'), 'cells stated 17, counted 15'),
            ('an N/A figure one too low', first, first.replace('N/A: 3', 'N/A: 2'), 'blank stated 2')]:
        assert w.count(a) == 1, a
        rd = rederive(w.replace(a, b))
        good = any(want in '; '.join(r[4]) for r in rd) and sum(bool(r[4]) for r in rd) == 1
        ok += good
        n += 1
        print(f"  {'ok ' if good else 'BAD'} caught: {label}")
    rd = rederive(w.replace(first, first.replace(' | SUSPECT: 1', '')))
    good = not any(r[4] for r in rd)
    ok += good
    n += 1
    print(f"  {'ok ' if good else 'BAD'} a line without SUSPECT is checked on the figures it states")
    for label, line, differs in LINE_CASES:
        rd = rederive('## X1\n| A | B |\n|---|---|\n| x | 5 ⟨E1⟩ |\n\n' + line + '\n' + LOG)
        good = len(rd) == 1 and bool(rd[0][4]) == differs
        ok += good
        n += 1
        print(f"  {'ok ' if good else 'BAD'} the AUDIT line: {label}")
    rd = rederive('## X1\n| A | B |\n|---|---|\n| x | 5 ⟨E1⟩ |\n\nAUDIT — cells: 1\nAUDIT RUN — cells 1\n' + LOG)
    good = [r[1] for r in rd] == [False, True] and not rd[1][4]
    ok += good
    n += 1
    print(f"  {'ok ' if good else 'BAD'} the AUDIT line: `AUDIT RUN` is the whole run's")
    with tempfile.TemporaryDirectory() as d:
        sub, none = os.path.join(d, 'runs'), os.path.join(d, 'none')
        os.makedirs(os.path.join(sub, 'week'))
        os.makedirs(none)
        f = os.path.join(sub, 'week', _W)
        for label, paths, head, want in [('a report in a subfolder is read', [sub], '', 1),
                                         ('... and passes when it is right', [sub], _ONE, 0),
                                         ('a folder with no report is not a pass', [none], _ONE, 1),
                                         ('... even beside one that has a report', [sub, none], _ONE, 1)]:
            open(f, 'w', encoding='utf-8').write('# RUN\n' + head + '\n' + _OPEN)
            got = check_runs(paths)[1]
            ok += got == want
            n += 1
            print(f"  {'ok ' if got == want else 'BAD'} the folder: {label}")
        for label, name, head, body, want in OPENING_CASES:
            f = os.path.join(d, name)
            open(f, 'w', encoding='utf-8').write('# RUN\n' + head + '\n' + body)
            got = check_runs([f])[1]
            ok += got == want
            n += 1
            print(f"  {'ok ' if got == want else 'BAD'} the first line: {label}")
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def mutants(path):
    import shutil, subprocess
    src = open(path, encoding='utf-8').read()
    cut = src.index('# ' + '-' * 64 + ' selftest')         # patterns are matched in the code above the selftest only
    code, rest = src[:cut], src[cut:]
    base = subprocess.run([sys.executable, path, '--selftest'], capture_output=True, text=True)
    assert base.returncode == 0, 'the unmutated selftest fails: no mutant result means anything until it passes'
    caught = 0
    for name, pairs in MUTANTS.items():
        m = code
        for a, b in zip(pairs[::2], pairs[1::2]):
            assert code.count(a) == 1, f'mutant {name}: pattern not found exactly once: {a!r}'
            m = m.replace(a, b, 1)
        m += rest
        d = tempfile.mkdtemp()
        try:
            p = os.path.join(d, 'audit_count.py')
            open(p, 'w', encoding='utf-8').write(m)
            fx = os.path.join(os.path.dirname(path), 'fixtures', 'audit_count')
            r = subprocess.run([sys.executable, p, '--selftest'], capture_output=True, text=True,
                               env=dict(os.environ, AUDIT_COUNT_FIXTURES=fx))
        finally:
            shutil.rmtree(d)
        hit = r.returncode != 0
        caught += hit
        bad = sum(l.startswith('  BAD') for l in r.stdout.splitlines())
        print(f"  {'caught' if hit else 'MISSED'} {name}: {bad} case(s) fail")
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    if argv[:1] in (['-h'], ['--help']):
        print(__doc__); return 0
    if argv[:1] == ['--selftest']:
        return selftest() or (mutants(os.path.abspath(__file__)) if '--mutants' in argv else 0)
    if argv[:1] == ['--check']:
        if len(argv) < 2:
            sys.exit(__doc__)
        out, rc = check_runs(argv[1:])
        print('\n'.join(out))
        return rc
    paths = [a for a in argv if not a.startswith('--')]
    if len(paths) != 1:
        sys.exit(__doc__)
    p = paths[0]
    text = open(p, encoding='utf-8').read()
    c, strict = count(text), count(text, caption=False)
    print(audit_line(c))
    print(f"  traced only through a table caption: {c['caption']}; without the caption rule: {rate(strict):.1f}%")
    for k, v in c['sections'].items():
        print(f"  {k:42} counted {sum(v.values()):4}  E {v['E']:4}  LEDGER {v['LEDGER']:3}  CALC {v['CALC']:3}  "
              f"N/A {v['blank']:3}  untagged {v['untagged']:4}")
    if '--write' in argv:
        out = sidecar_path(p)
        if os.path.exists(out):
            sys.exit(f'{out} exists: a counted sidecar is never overwritten; remove it in its own commit first')
        open(out, 'w', encoding='utf-8').write(sidecar(c, os.path.relpath(p), strict))
        print(f'wrote {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
