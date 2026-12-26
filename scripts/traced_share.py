#!/usr/bin/env python3
"""Traced-figure share across the run reports, read from each report's own audit figures (PROMPTS/_CORE.md §B8).

traced = E-tagged + LEDGER + CALC cells · share = traced ÷ cells, summed over USABLE runs (`run_usable: false` is
left out). ONE whole-run figure per report, in this order of authority:
  1. the patch's `data_quality: { cells: N, e_tagged: N, ledger: N, calc: N, ... }` block (the last one in the file);
  2. the TOTAL row of a whole-run audit table (header `| Step | Cells | E-tagged | LEDGER | CALC | ...`, a
     `| **TOTAL** | ...` row; columns are read by header name, because reports order them differently);
  3. the AUDIT line labelled as the whole run, by the words before its counts (`whole-run`, `run-level`, `run total`,
     `all tables`, `all passes`, `TOTAL`) or by a `# ... whole run` heading at most 3 lines above it: unlabelled, a
     whole-run line under such a heading was added to its own passes. `<step> all passes` / `<step> TOTAL` (a step id
     such as M2 or D3b before the word) is that step's subtotal: read as the run, it dropped every other step;
  4. else the per-table / per-pass AUDIT lines: a line equal (cells AND traced) to the sum of the lines directly
     above or directly below it is their subtotal, so those parts are dropped; whatever is left is summed.
NEVER a total plus its passes. That counts the run twice, and because the run's own rate barely moves, the share
still looks plausible: only the weighting between runs goes wrong. The reference system quoted a cross-run share a
full point off for exactly this reason until someone re-derived it by hand.

Every run is printed beside the whole-run rate the report itself states (the data_quality `rate`, the patch's
`sourced_rate`, a "... % whole-run" headline, else the rate on the one AUDIT line used). Exit 1 when any usable run
parses to a share its own report does not state: fix the parse, or the report's arithmetic, before quoting the total.
A report summed from several lines with no whole-run rate anywhere is marked `unverified` (have the routine emit
data_quality). Exit 0 with a note when there are no reports yet (a fresh fork).

--from-tags (for a report written under a contract that tags every number in its own cell, as the Messages-API runner's
are): the share is also DERIVED from the report's tables, never read from it. A data cell (any column after the first)
holding a digit or a typed N/A is a cell; it is traced only if it is not an N/A and carries its own tag (`⟨E<n>⟩`, `[E<n>]`,
`⟨LEDGER:...⟩`, `⟨CALC...⟩`; a legend letter such as `L` standing for a tag is not one). Exit 1 when any report, usable or
not, claims more traced cells than its own tables tag: a figure repeated from the report's own line proves nothing (paid test 2d-3: a 21.2% audit line over tables whose cells tag nothing). What is derived is a FLOOR: each per-pass
AUDIT line's traced count (E + LEDGER + CALC) may not exceed the tagged, non-N/A cells of the tables since the previous
counts line (the evidence log excluded). The cell count cannot be derived (a report counts the cells it requested), so a
claim above the floor fails and a claim at or below it passes. Not the default: the desk's older reports tag at row level
and in prose, and 181 of 747 read short on a whole-text count (measured 2026-11-16).

Usage:  python3 scripts/traced_share.py [--through RUN_ID] [--from-tags] [REPORT.md | DIR ...]
        No paths: TESTS/RUN_*.md beside this script. A DIR is searched for RUN_*.md; a file is read as given.
        python3 scripts/traced_share.py --selftest   — the counting rules on fixed cases, no files needed. Re-run it
        after any edit here: the case that double-counts at an unchanged rate is invisible to the guard above.
"""
import glob, os, re, sys

N = r'(\d[\d,]*)'
RATE = r'(\d{1,3}(?:\.\d+)?)%'


def num(rx, s):
    m = re.search(rx, s, re.I)
    return int(m.group(1).replace(',', '')) if m else 0


def parse(line):
    """(cells, traced) from one AUDIT line, or None."""
    cells = num(r'cells(?: requested)?[:\s]+' + N, line)
    if not cells:
        return None
    if re.search(r'·\s*sourced\s+\d', line):                  # "cells requested 12 · sourced 12" (a prices-only run)
        return cells, num(r'sourced\s+' + N, line)
    e = num(r'\bE(?:-tagged)?(?:\s*\([^)|]*\))?[:\s]+' + N, line)   # "E: 5", "E (base cross-ref): 5"
    e += num(r'\bDE-tagged[:\s]+' + N, line)                # a deep layer's own DE-ids (a deep-dive report)
    led = num(r'LEDGER(?!\s*\(prose)[^|:\d]*[:\s]+' + N, line)  # "LEDGER (prose refs)" are references, not cells
    calc = num(r'CALC(?:/SCRIPT)?(?:\s*\([^)|]*\))?[:\s]+' + N, line)   # "CALC (incl. SCRIPT): 140", "CALC/SCRIPT: 7"
    if not calc:                                              # "SCRIPT (counted as CALC): 80": the line says so
        calc = num(r'SCRIPT\s*\([^)|]*\bcounted as CALC\b[^)|]*\)[:\s]+' + N, line)
    return cells, e + led + calc


def patch_block(text):
    """The run's machine-readable whole-run figure. The LAST block wins: a report may quote the prior run's first."""
    blocks = re.findall(r'data_quality:\s*\{([^}]*)', text)
    for d in reversed(blocks):
        c = num(r'cells:\s*' + N, d)
        if c:
            return c, sum(num(rf'\b{k}:\s*' + N, d) for k in ('e_tagged', 'ledger', 'calc'))
    return None


def total_row(text):
    """A whole-run audit TABLE's TOTAL row, its columns read by header name."""
    rows = [l for l in text.splitlines() if l.lstrip().startswith('|')]
    for i, h in enumerate(rows):
        cols = [c.strip().strip('*').lower() for c in h.strip().strip('|').split('|')]
        if 'cells' not in cols or not any(c.startswith('e-tagged') for c in cols):
            continue
        for r in rows[i + 1:]:
            cells = [c.strip().strip('*').replace(',', '') for c in r.strip().strip('|').split('|')]
            if not cells or not re.match(r'total\b', cells[0], re.I):
                continue
            get = lambda name: next((int(cells[j]) for j, c in enumerate(cols)
                                     if c.startswith(name) and j < len(cells) and cells[j].isdigit()), 0)
            if get('cells'):
                return get('cells'), get('e-tagged') + get('ledger') + get('calc')
    return None


WHOLE = re.compile(r'whole[- ](?:run|report)|run[- ]level|\brun total\b|all (tables|passes|steps)|\btotal\b', re.I)
RUN = re.compile(r'whole[- ](?:run|report)|\boverall\b|run[- ]level|\brun total\b', re.I)   # names the run itself (a report wrote "whole report")
STEP = re.compile(r'\b[A-Z]\d+[a-z]?\b.*?(?i:\ball (tables|passes|steps)\b|\btotal\b)')   # "M2 all passes", "W2 TOTAL"
COUNTS = r'cells(?: requested)?[:\s]+\d'


def whole_label(label):
    """The words before a line's counts name the whole run (not one step's subtotal)."""
    one_step = len(re.findall(r'\b[A-Z]\d+[a-z]?\b', label)) == 1 and STEP.search(label)   # "M1–M4 all steps" is the run
    return bool(RUN.search(label) or (WHOLE.search(label) and not one_step))


def under_whole_heading(raw, i):
    """The nearest markdown heading at most 3 lines above line i says whole run; another counts line in between owns
    the heading instead."""
    prose = 0                                                 # a table or a code fence between them is the section's
    for k in range(i - 1, max(i - 40, -1), -1):               # body, not a line of prose (a report's "## Overall audit",
        if not raw[k].strip() or re.match(r'\s*(\||```)', raw[k]):   # its per-table table, then the run's line)
            continue
        prose += 1
        if prose > 3:
            break
        if re.match(r'\s*#{1,6}\s', raw[k]):
            if not RUN.search(raw[k]):
                return False
            for x in raw[i + 1:]:                             # the heading labels a section's ONLY counts line
                if re.match(r'\s*#{1,6}\s', x):
                    break
                if re.search(COUNTS, x, re.I):
                    return False
            return True
        if re.search(COUNTS, raw[k], re.I):
            return False
    return False


def audit_lines(text):
    """Every AUDIT line as (cells, traced, line, labelled_whole_run). A line wrapped onto the next one(s) is joined."""
    raw, out, used = text.splitlines(), [], set()
    for i, l in enumerate(raw):
        if i in used:                                       # a line already joined onto the counts line above it
            continue
        if not (re.search(COUNTS, l, re.I)
                and re.search(r'AUDIT|sourced|E-tagged|\|\s*E\s+\d', l, re.I)):
            continue
        j = i
        # A line that ends on "|" continues on the next one ("... N/A 10 |" / "label/date cells 10 | sourced-rate 90%", as a
        # real report wrapped it): the next line is the same AUDIT line, never a second one whose "label/date cells 10" are 10 cells.
        while (j + 1 < len(raw) and j < i + 3 and raw[j + 1].strip() and
               (re.search(r'\|\W{0,3}$', raw[j].rstrip()) or
                (not re.search(r'sourced', l, re.I) and not re.search(r'cells[:\s]+\d', raw[j + 1], re.I)))):
            j += 1
            l += ' ' + raw[j]
            used.add(j)
        p = parse(l)
        if p:
            label = re.split(r'cells', l, maxsplit=1, flags=re.I)[0]   # only the words BEFORE the counts label a line
            out.append((p[0], p[1], l, whole_label(label) or under_whole_heading(raw, i)))
    return out


def collapse(items):
    """Drop the parts of every subtotal: a line equal (cells and traced) to the sum of >= 2 lines directly above or
    directly below it. Repeats until nothing changes, so pass -> table -> run nesting collapses to the top."""
    items = list(items)
    changed = True
    while changed:
        changed = False
        for i, it in enumerate(items):
            spans = [(i - k, i) for k in range(2, i + 1)] + [(i + 1, i + 1 + k) for k in range(2, len(items) - i)]
            for lo, hi in spans:
                seg = items[lo:hi]
                if sum(s[0] for s in seg) == it[0] and sum(s[1] for s in seg) == it[1]:
                    del items[lo:hi]
                    changed = True
                    break
            if changed:
                break
    return items


def run_totals(text):
    """(cells, traced, how, line_used) for the whole run, or None."""
    tot = patch_block(text)
    if tot:
        return tot + ('data_quality', None)
    tot = total_row(text)
    if tot:
        return tot + ('TOTAL row', None)
    lines = audit_lines(text)
    if not lines:
        return None
    whole = [x for x in lines if x[3]]
    if whole:
        best = max(whole, key=lambda x: (x[0], x[1]))
        return best[0], best[1], 'whole-run line', best[2]
    kept = collapse(lines)
    if len(kept) == 1:
        return kept[0][0], kept[0][1], 'one line' if len(lines) == 1 else f'total of {len(lines) - 1} lines', kept[0][2]
    return sum(k[0] for k in kept), sum(k[1] for k in kept), f'summed {len(kept)} lines', None


def stated(text, line_used):
    """(rate, decimals) the report states for the WHOLE run, or None. A pass's own rate is never used."""
    for rx in (r'data_quality:\s*\{[^}]*?[,{]\s*rate:\s*"?' + RATE,
               r'^\s*sourced_rate:\s*"?' + RATE,
               r'sourced[- ]rate\W{0,6}' + RATE + r'\W{0,6}whole[- ]run'):
        ms = list(re.finditer(rx, text, re.I | re.M))
        if ms:
            g = ms[-1].group(1)
            return float(g), len(g.split('.')[1]) if '.' in g else 0
    if line_used:
        m = re.search(r'sourced[- ]rate.{0,60}?' + RATE, line_used, re.I)   # also "(40+5+45)/100 = 90.0%"
        if m:
            g = m.group(1)
            return float(g), len(g.split('.')[1]) if '.' in g else 0
    return None


def run_id(path, text):
    b = os.path.basename(path)
    m = re.match(r'RUN_(.+)\.md$', b)
    if m:
        return m.group(1)
    m = re.search(r'^RUN_ID:\s*(\S+)', text, re.M)
    return m.group(1) if m else b[:-3]


def reports(args):
    paths = args or [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'TESTS')]
    out = []
    for a in paths:
        out += sorted(glob.glob(os.path.join(a, 'RUN_*.md'))) if os.path.isdir(a) else [a]
    return out


def usable(text):
    """`run_usable:` as the report states it for itself: the LAST one, as with data_quality."""
    u = re.findall(r'run_usable:\s*\**(true|false)', text, re.I)
    return not u or u[-1].lower() == 'true'


def check(text):
    """(cells, traced, how, stated, flag) for one report, or None when it has no audit figure at all."""
    tot = run_totals(text)
    if not tot:
        return None
    c, t, how, line = tot
    st = stated(text, line)
    flag = ''
    if st is None:
        if how.startswith('summed'):
            flag = 'unverified'
    elif abs(100 * t / c - st[0]) > max(10 ** -st[1], 0.05):
        flag = 'disagrees'
    return c, t, how, st, flag


CELL_TAG = re.compile(r'⟨(?:E\d+|LEDGER\b|CALC\b)[^⟩]*⟩|\[E\d+\]')


def is_evidence_log(header):
    return bool(re.match(r'\|\s*E\s*\|', header)) or 'verbatim' in header.lower()


def from_tags(text):
    """For each per-pass AUDIT line, (traced it claims, tagged cells its own tables show, the line): a cell counts only if
    it is not a typed N/A and carries its own tag. The tables are those since the previous counts line; the evidence log
    is never one. A labelled whole-run line is left out: its passes are checked one by one."""
    out, tagged, raw, header = [], 0, text.splitlines(), None
    for k, line in enumerate(raw):
        row = line.strip()
        if row.startswith('|'):
            if re.fullmatch(r'\|[\s:|-]*', row):
                continue
            if header is None:
                header = row                                 # the first row of a table is its header
                continue
            if is_evidence_log(header):
                continue
            for c in [c.strip() for c in row.strip('|').split('|')][1:]:   # the first column names the row
                tagged += (not c.strip('`*').upper().startswith('N/A')) and bool(CELL_TAG.search(c))
            continue
        header = None
        if re.search(COUNTS, line, re.I) and re.search(r'AUDIT|sourced|E-tagged', line, re.I):
            got = parse(line)
            if got and not whole_label(line.split('cells')[0]) and not under_whole_heading(raw, k):
                out.append((got[1], tagged, line.strip()))
            tagged = 0
    return out


def tags_disagree(text):
    """(claimed traced, tagged, line) for the first AUDIT line that claims more traced cells than its tables tag, else None."""
    return next(((c, t, l) for c, t, l in from_tags(text) if c > t), None)


TAGS_SELFTEST = [  # (report text, disagrees?)
    ("| Ticker | Price | Wt % |\n|---|---|---|\n| EX-A | N/A·NOTOOL ⟨E1⟩ | 40.23 L (STALE) |\n| EX-B | N/A·NOTOOL ⟨E2⟩ | 19.47 L |\n"
     "AUDIT — cells: 4 | E-tagged: 0 | LEDGER: 2 | CALC: 0 | N/A: 2 | sourced-rate: 50.0%", True),   # 2d-3: a legend is no tag
    ("| Ticker | Price | Wt % |\n|---|---|---|\n| EX-A | 52.10 ⟨E1⟩ | 40.2 ⟨LEDGER:portfolio 2026-01-05⟩ |\n"
     "| EX-B | N/A·NOTFOUND ⟨E2⟩ | 19.5 ⟨CALC: 1,950 / 10,000⟩ |\n"
     "AUDIT — cells: 4 | E-tagged: 1 | LEDGER: 1 | CALC: 1 | N/A: 1 | sourced-rate: 75.0%", False),  # every cell its own tag
    ("| Ticker | Screen | Price |\n|---|---|---|\n| EX-A | PASS | 10.00 [E3] |\n"
     "AUDIT — cells: 1 | E-tagged: 1 | LEDGER: 0 | CALC: 0 | sourced-rate: 100%", False),             # a word cell is no cell
]


SELFTEST = [  # (report text, expected (cells, traced), expected flag) — each case is a way the count has gone wrong
    ("pass 1 `AUDIT — cells: 24 | E-tagged: 20 | LEDGER: 2 | CALC: 1 | N/A: 1 | sourced-rate: 95.8%`\n"
     "pass 2 `AUDIT — cells: 28 | E-tagged: 22 | LEDGER: 2 | CALC: 2 | N/A: 2 | sourced-rate: 92.9%`\n"
     "`AUDIT (whole run) — cells: 60 | E-tagged: 48 | LEDGER: 4 | CALC: 3 | N/A: 5 | sourced-rate: 91.7%`\n"
     'sourced_rate: "91.7%"', (60, 55), ''),                      # a labelled total is not added to its passes
    ("`AUDIT — cells: 16 | E-tagged: 14 | LEDGER: 1 | CALC: 1 | sourced-rate: 100%`\n"
     "`AUDIT — cells: 16 | E-tagged: 12 | LEDGER: 1 | CALC: 1 | N/A: 2 | sourced-rate: 87.5%`\n"
     "`AUDIT — cells: 32 | E-tagged: 26 | LEDGER: 2 | CALC: 2 | N/A: 2 | sourced-rate: 93.8%`\n"
     'sourced_rate: "93.8%"', (32, 30), ''),                      # an UNLABELLED total equal to its passes: same rate
    ('quoted prior: data_quality: { cells: 999, e_tagged: 1, ledger: 0, calc: 0, rate: "0.1%" }\n'
     "`AUDIT — cells: 20 | E-tagged: 18 | LEDGER: 1 | CALC: 1 | sourced-rate: 100%`\n"
     'data_quality: { cells: 50, e_tagged: 38, ledger: 3, calc: 3, na: 6, rate: "88%" }', (50, 44), ''),
    ("| Step | Cells | N/A | CALC | E-tagged | LEDGER |\n|---|---|---|---|---|---|\n| D2 | 40 | 4 | 2 | 30 | 4 |\n"
     "| D3 | 60 | 4 | 5 | 50 | 1 |\n| **TOTAL** | **100** | **8** | **7** | **80** | **5** |\n"
     "`AUDIT — cells: 40 | E-tagged: 30 | LEDGER: 4 | CALC: 2 | sourced-rate: 90%`\n"
     'sourced_rate: "92%"', (100, 92), ''),                       # columns by header name, not by position
    ("`AUDIT — cells: 10 | E-tagged: 8 | LEDGER: 1 | CALC: 0 | sourced-rate: 90%`\n"
     "`AUDIT — cells: 12 | E-tagged: 10 | LEDGER: 0 | CALC: 1 | sourced-rate: 91.7%`\n"
     "`AUDIT — cells: 22 | E-tagged: 18 | LEDGER: 1 | CALC: 1 | sourced-rate: 90.9%`\n"
     "AUDIT — cells: 8 | E-tagged: 6\n  | LEDGER: 1 | CALC: 1 | sourced-rate: 100%\n"
     "`AUDIT — cells: 30 | E-tagged: 24 | LEDGER: 2 | CALC: 2 | sourced-rate: 93.3%`\n"
     'sourced_rate: "93.3%"', (30, 28), ''),                      # nested subtotals, and a line wrapped in two
    ("`AUDIT — cells: 10 | E-tagged: 9 | LEDGER: 0 | CALC: 0 | sourced-rate: 90%`\n"
     "`AUDIT — cells: 20 | E-tagged: 15 | LEDGER: 1 | CALC: 1 | sourced-rate: 85%`", (30, 26), 'unverified'),
    ("`AUDIT — cells: 52 | E-tagged: 38 | LEDGER: 6 | CALC: 5 | N/A: 4 | SUSPECT: 0 | sourced-rate: 84.6%`\n"
     'sourced_rate: "84.6%"', (52, 49), 'disagrees'),             # a report whose own arithmetic is wrong is caught
    ("pass 1 `AUDIT — cells: 50 | E-tagged: 40 | LEDGER: 2 | CALC: 1 | sourced-rate: 86%`\n"
     "pass 2 `AUDIT — cells: 50 | E-tagged: 40 | LEDGER: 2 | CALC: 1 | sourced-rate: 86%`\n"
     "**AUDIT — M2 all passes: cells: 100 | E-tagged: 80 | LEDGER: 4 | CALC: 2 | sourced-rate: 86%**\n"
     "M1 `AUDIT — cells: 40 | E-tagged: 36 | LEDGER: 2 | CALC: 2 | sourced-rate: 100%`\n"
     "M4 `AUDIT — cells: 60 | E-tagged: 50 | LEDGER: 5 | CALC: 5 | sourced-rate: 100%`\n"
     "## AUDIT — WHOLE RUN\n\n```\n"
     "AUDIT — cells: 200 | E-tagged: 166 | LEDGER: 11 | CALC: 9 | sourced-rate: 93.0%\n```",
     (200, 186), ''),                         # a step's "all passes" is not the run; a heading labels the line under it
    ("X2 `AUDIT — cells: 50 | E-tagged: 40 | LEDGER: 3 | CALC: 2 | N/A: 5 | sourced-rate: 90.0%`\n"
     "### WHOLE-RUN AUDIT\n`AUDIT — cells: 130 | E-tagged: 100 | LEDGER: 10 | CALC: 7 | sourced-rate: 90.0%`\n"
     'sourced_rate: "90.0%"', (130, 117), ''),  # a heading-labelled total plus its part: the same rate either way
    ("pass 1 `AUDIT — cells: 20 | E-tagged: 18 | LEDGER: 1 | CALC: 0 | sourced-rate: 95%`\n"
     "pass 2 `AUDIT — cells: 20 | E-tagged: 16 | LEDGER: 1 | CALC: 1 | sourced-rate: 90%`\n"
     "AUDIT — D2 all passes: cells: 40 | E-tagged: 34 | LEDGER: 2 | CALC: 1 | sourced-rate: 92.5%\n"
     "table A `AUDIT — cells: 30 | E-tagged: 25 | LEDGER: 2 | CALC: 1 | sourced-rate: 93.3%`\n"
     "table B `AUDIT — cells: 30 | E-tagged: 20 | LEDGER: 2 | CALC: 2 | sourced-rate: 80%`\n"
     "**D3 TOTAL — `AUDIT — cells: 60 | E-tagged: 45 | LEDGER: 4 | CALC: 3 | sourced-rate: 86.7%`**\n"
     'sourced_rate: "89.0%"', (100, 89), ''),   # two step subtotals, no whole-run line: neither is the run
    ("pass 1 `AUDIT — cells: 24 | E-tagged: 20 | LEDGER: 2 | CALC: 1 | sourced-rate: 95.8%` (running total 24)\n"
     "pass 2 `AUDIT — cells: 28 | E-tagged: 22 | LEDGER: 2 | CALC: 2 | sourced-rate: 92.9%` (running total 52 cells)",
     (52, 49), 'unverified'),                 # words AFTER the counts never label a line
    ("## How the whole run is audited\nOne line per pass.\nThe passes are summed here.\nNo total line is written.\n"
     "pass 1 `AUDIT — cells: 20 | E-tagged: 18 | LEDGER: 0 | CALC: 0 | sourced-rate: 90%`\n"
     "pass 2 `AUDIT — cells: 30 | E-tagged: 25 | LEDGER: 1 | CALC: 1 | sourced-rate: 90%`\n"
     'sourced_rate: "90%"', (50, 45), ''),    # a heading further up labels nothing: only the 3 lines under it
    ("AUDIT — M1: cells: 40 | E-tagged: 36 | LEDGER: 1 | CALC: 0 | sourced-rate: 92.5%\n"
     "AUDIT — M2: cells: 100 | E-tagged: 90 | LEDGER: 2 | CALC: 1 | sourced-rate: 93.0%\n"
     "**AUDIT — M1–M4 all steps: cells: 200 | E-tagged: 180 | LEDGER: 4 | CALC: 2 | sourced-rate: 93.0%**\n"
     'sourced_rate: "93.0%"', (200, 186), ''),                    # a label naming a RANGE of steps is the run, not a step (its parts do not sum to it)
    ("## Whole run\n"
     "pass 1 `AUDIT — cells: 50 | E-tagged: 44 | LEDGER: 1 | CALC: 0 | sourced-rate: 90.0%`\n"
     "pass 2 `AUDIT — cells: 40 | E-tagged: 35 | LEDGER: 1 | CALC: 0 | sourced-rate: 90.0%`\n"
     'sourced_rate: "90.0%"', (90, 81), ''),                      # a heading over several passes labels none of them
    ("X1 `AUDIT — cells: 50 | E-tagged: 40 | LEDGER: 3 | CALC: 2 | sourced-rate: 90.0%`\n"
     "X2 `AUDIT — cells: 60 | E-tagged: 50 | LEDGER: 2 | CALC: 2 | sourced-rate: 90.0%`\n"
     "### Run-level audit\n"
     "`AUDIT — cells: 120 | E-tagged: 100 | LEDGER: 5 | CALC: 3 | sourced-rate: 90.0%`\n"
     'sourced_rate: "90.0%"', (120, 108), ''),                    # 'run-level' labels the whole run as 'whole run' does
    ("`AUDIT — cells: 250 | E-tagged: 240 | LEDGER: 2 | CALC: 2 | sourced-rate: 98%`\n"
     'sourced_rate: "98%"', (250, 244), ''),                      # a whole-number rate is within its own rounding: 97.6% is 98%
    ("AUDIT — cells: 30 | E-tagged: 12 | LEDGER: 0 | CALC: 14 | N/A: 0 | label/date cells: 4 | sourced-rate: 87% (26/30)\n"
     "AUDIT — cells: 24 | E-tagged: 20 | LEDGER: 0 | CALC: 0 | N/A: 1 | label/date cells: 3 | sourced-rate: 83% (20/24)\n"
     "**AUDIT (whole report, from the per-table lines):** cells 200 | E-tagged 60 | LEDGER 70 | CALC 30 | sourced text 20 | N/A 10 |\n"
     "label/date cells 10 | **sourced-rate 90%** (180/200). `run_usable: true`.",
     (200, 160), 'disagrees'),                # "whole report" is the run; its wrapped tail is no second line
    ("pass `AUDIT (X5) — cells: 10 | CALC: 10 | sourced-rate: 100%`\n"
     "`AUDIT (H1) — cells: 100 | E-tagged/✓: 6 (also counted in SCRIPT) | SCRIPT (counted as CALC): 80 | N/A: 20 | sourced-rate: 80.0%`\n"
     "## Overall audit\n\n| Table | cells | E |\n|---|---|---|\n| X5 | 10 | 0 |\n| H1 | 100 | 0 |\n| X6 | 90 | 30 |\n\n```\n"
     "AUDIT — cells: 200 | E-tagged: 30 | LEDGER: 0 | CALC (incl. SCRIPT): 140 | N/A: 30 | sourced-rate: 85.0% (170/200)\n```\n"
     'sourced_rate: "85.0%"', (200, 170), ''),  # "Overall audit" over a table labels the run; CALC (incl. ...) counts
    ("## RUN AUDIT (deep layer)\n`AUDIT — cells: 200 | DE-tagged: 60 | E (base cross-ref): 4 | LEDGER: 100 | CALC: 16 | N/A: 18 | "
     "unsourced: 2 | SUSPECT: 0 | sourced-rate: 90.0%`\n", (200, 180), ''),   # a deep layer: DE-ids and E (...) count
    ("AUDIT — cells: 40 | E-tagged: 30 | LEDGER: 2 | CALC: 2 | N/A: 6 |\nlabel/date cells 4 | sourced-rate: 85%\n"
     'sourced_rate: "85%"', (40, 34), ''),    # an unlabelled line wrapped after "|": its tail's "cells 4" is not 4 more cells
]
USABLE = [('prior run: `run_usable: false` ... this run: run_usable: true', True), ('run_usable: **false**', False),
          ('no flag at all', True)]       # a quoted prior run's flag comes first; the report's own comes last


def selftest():
    ok = 0
    for i, (text, want, wflag) in enumerate(SELFTEST, 1):
        got = check(text)
        good = got is not None and (got[0], got[1]) == want and got[4] == wflag
        ok += good
        print(f"  {'ok ' if good else 'BAD'} case {i}: want {want} {wflag or 'clean'} · got "
              f"{(got[0], got[1], got[4] or 'clean') if got else None}")
    for text, want in USABLE:
        good = usable(text) == want
        ok += good
        print(f"  {'ok ' if good else 'BAD'} usable {want!s:5} · got {usable(text)!s:5} {text[:50]}")
    for i, (text, want) in enumerate(TAGS_SELFTEST, 1):
        got = tags_disagree(text) is not None
        ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} --from-tags case {i}: disagrees {want} · got {got} {tags_disagree(text)}")
    n = len(SELFTEST) + len(USABLE) + len(TAGS_SELFTEST)
    print(f"selftest: {ok}/{n}")
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] in (['-h'], ['--help']):
        print(__doc__); return 0
    if argv[:1] == ['--selftest']:
        return selftest()
    through = None
    strict_tags = '--from-tags' in argv
    argv = [a for a in argv if a != '--from-tags']
    tag_bad = 0
    if '--through' in argv:
        i = argv.index('--through')
        through = argv[i + 1] if i + 1 < len(argv) else sys.exit('--through needs a RUN_ID')
        argv = argv[:i] + argv[i + 2:]
    rows = []
    for p in reports(argv):
        text = open(p, encoding='utf-8', errors='ignore').read()
        rid = run_id(p, text)
        d = re.search(r'(\d{4}-\d{2}-\d{2})', rid) or re.search(r'(\d{4}-\d{2}-\d{2})', p)
        rows.append((d.group(1) if d else '0000-00-00', p, rid, text))
    rows.sort(key=lambda r: (r[0], r[1]))                       # by run date, then name (-b after the first run)
    if not rows:
        print('no run reports found (TESTS/RUN_*.md) — nothing to measure yet')
        return 0
    T = C = n = bad = unverified = 0
    print(f"{'run':30} {'usable':6} {'cells':>6} {'traced':>6} {'share':>7}  {'stated':8} read from")
    for _, p, rid, text in rows:
        ok = usable(text)
        r = check(text)
        if not r:
            print(f"{rid:30} {'—':6}  no AUDIT line")
        else:
            c, t, how, st, flag = r
            note = {'': '', 'unverified': '   (unverified: no whole-run rate stated)',
                    'disagrees': '   <-- parse disagrees with the report'}[flag]
            st_s = f'{st[0]:g}%' if st else '—'
            print(f"{rid:30} {str(ok):6} {c:6} {t:6} {t / c:7.1%}  {st_s:8} {how}{note}")
            if ok:
                C += c
                T += t
                n += 1
                bad += flag == 'disagrees'
                unverified += flag == 'unverified'
        if strict_tags:
            dis = tags_disagree(text)
            if dis:
                tag_bad += 1
                print(f"{'':30} <-- --from-tags: an AUDIT line claims {dis[0]} traced cells; its own tables tag {dis[1]}")
        if through and rid == through:
            break
    print(f"\nUSABLE RUNS: {n} · traced {T:,} of {C:,} cells = " + (f"{T / C:.1%}" if C else "n/a"))
    if unverified:
        print(f"{unverified} usable run(s) summed table by table with no whole-run rate to check against")
    if tag_bad:
        print(f"{tag_bad} run(s) state a share their own tags do not give (--from-tags): the figure is asserted, not derived")
        return 1
    if bad:
        print(f"{bad} usable run(s) parse to a share their own report does not state — fix the parse or the report's "
              "arithmetic before quoting the total")
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
