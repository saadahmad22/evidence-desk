#!/usr/bin/env python3
"""criteria.depth-check: measures what a deep dive covers, not its length or citation count (DESIGN.md §8.1, the depth-check port;
kind `lens`). No model, no network. Standard library only.

Length, section count and citation count do not measure coverage. A report can run to fifty thousand characters with
fifty evidence ids and still carry two years of revenue, no long-run record, no capital-allocation or management record, no
industry direction, no scenarios, one earnings call in place of two, a six-view panel and twenty lines on competition. This
lens measures the substance instead, section by section.

    depth_check.py REPORT.md [SUPPLEMENT.md ...] [--history data/input.filings-history/<T>.json]
    depth_check.py --selftest       the checks on invented EX- reports (fixtures/ and variants built here)
    depth_check.py --mutants        each check broken on a copy: its --selftest must fail
Exit: 0 = PASS, 1 = FAIL, 2 = usage

A report and its supplements are judged together. Each check prints PASS or FAIL with the evidence it counted:
  H1  a section on the long-run history: at least min(10, years the company has filed) distinct fiscal years in its table, the
      downturns in its span named in prose (2008/2009, 2020), and at least 3 citations (E-ids, CALC, or a filings-history file)
  H2  capital allocation and management: acquisitions, buybacks, management and guidance-vs-delivery all addressed, with at
      least 4 citations and at least 4 distinct quarters of guidance cited
  D1  industry and direction: market size and growth, with at least 4 citations
  D2  scenarios: bull, base and bear, each with a value per share, and a reverse DCF (the growth the price implies)
  CALLS  the last two earnings calls both read: the two latest calls the documents name must be among those read (a release
         does not stand in for a call; a search query or a not-read line names a call without reading it). A company that
         holds no calls passes only if none is read, on an N/A·NOTFOUND line saying it holds none, citing 2+ ids
  PANEL  (X3) at least 8 sourced panel views (table rows with an E-id), at least 2 of them bear cases
  MOAT   (X4) the competitive section names at least 3 competitors with a listing and states a moat test, in at least 15 lines
A section the sources cannot fill passes only if it says N/A·NOTFOUND with an E-id and still meets its length floor: an empty
heading is a FAIL, never a pass. The waiver lowers H1's year floor to 3 rows (only without --history) and H2's to 2 quarters,
never to 0. Every section needs at least 12 non-empty lines.

--history reads the `years` field of an input.filings-history record: how many fiscal years the company has filed, so a
recent listing is held to the years it has. The lens decides no criteria verdict and reads no holding.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIX = HERE.parent / 'fixtures'
# E-ids, the DE-ids a supplement uses, CALC and LEDGER tags, and a filings-history record named by its path
CITE = re.compile(r'⟨(?:D?E\d+[a-z]?|CALC:[^⟩]*|LEDGER:[^⟩]*)⟩|\bD?E\d{1,4}[a-z]?\b|input\.filings-history/[A-Z0-9][A-Z0-9.\-]*\.(?:md|json)')
EID = re.compile(r'\bD?E\d{1,4}[a-z]?\b')
# A line that names a call it did not read: a typed gap, an unreachable or refused page, a paywall, a browser-queue item, an
# AI summary, a search that found no transcript. Not "not yet reached": management can say it "not yet reached" a conclusion.
NOTREAD = re.compile(r'N/A·NOTFOUND|NOTFOUND|unreachable|\bunread\b|\bnot read\b|not (?:used as )?evidence|\b40[134]\b|paywall'
                     r'|\bnot reach(?:ed|able)\b|\bunreached\b'
                     r'|QUEUED-BROWSER|\bfail(?:ed|ures?)\b|AI summary|not a transcript|no [^\n]{0,30}transcript[^\n]{0,10} found'
                     r'|found no [^\n]{0,30}transcript|transcript[^\n]{0,15}not (?:found|available)', re.I)
SEARCHED = re.compile(r'tool=WebSearch|\bq="', re.I)
FUTURE = re.compile(r'\b(?:next|upcoming|scheduled|forthcoming)\b|\bwill (?:be )?(?:held|hold|host|report)'
                    r'|\bnot yet (?:held|happened|taken place)\b|\byet to (?:be )?(?:held|happen|take place)\b', re.I)
# A clause ends at a sentence stop, a semicolon or a table cell; FUTURE is judged on the clause that names the call, not the line
CLAUSE = re.compile(r'[^.;|]*(?:\.(?=\d)[^.;|]*)*')
CALL_RX = re.compile(r'\b((?:F?Q[1-4][\s-]?(?:FY)?20\d\d|20\d\d[\s-]?Q[1-4]))[^\n|]{0,40}?\b(?:earnings )?(?:call|transcript)\b', re.I)
NOCALLS = re.compile(r'\b(?:holds?|hosts?) no\b[^\n]{0,30}\bcalls?\b|\bdoes not (?:hold|host)\b[^\n]{0,30}\bcalls?\b'
                     r'|\bno (?:earnings |conference |quarterly )*calls? (?:are |is )?(?:held|hosted)\b', re.I)
SECTION_RX = {
    'H1': r'^#{1,4}\s*(?:H1\b|.*long[- ]run history)',
    'H2': r'^#{1,4}\s*(?:H2\b|.*capital allocation)',
    'D1': r'^#{1,4}\s*(?:D1\b|.*industry)',
    'D2': r'^#{1,4}\s*(?:D2\b|.*scenario)',
    'X3': r'^#{1,4}\s*X3\b',
    'X4': r'^#{1,4}\s*X4\b',
}
MIN_LINES = 12


def sections(text):
    """{key: concatenated body} for each depth-check and X3/X4 heading, from every document given (report + supplements)."""
    out = {k: '' for k in SECTION_RX}
    lines = text.split('\n')
    starts = [(i, re.match(r'^(#{1,4})\s', l).group(1)) for i, l in enumerate(lines) if re.match(r'^#{1,4}\s', l)]
    for n, (i, hashes) in enumerate(starts):
        head = lines[i]
        end = next((j for j, h in starts[n + 1:] if len(h) <= len(hashes)), len(lines))
        for k, rx in SECTION_RX.items():
            if re.match(rx, head, re.I):
                out[k] += '\n'.join(lines[i:end]) + '\n'
                break
    return out


def clause(line, pos):
    """The clause of `line` holding position `pos`: from the last '.', ';' or '|' before it (a decimal point is not a stop) to
    the next one."""
    for m in CLAUSE.finditer(line):
        if m.start() <= pos < max(m.end(), m.start() + 1):
            return m.group(0)
    return line


def nonempty(s):
    return [l for l in s.split('\n') if l.strip() and not l.strip().startswith('AUDIT')]


def cites(s):
    return len(CITE.findall(s))


def notfound_ok(s):
    return bool(re.search(r'N/A·NOTFOUND[^\n]*\bD?E\d+[a-z]?', s))


def check(text, years_available=None):
    S, R = sections(text), []
    def res(key, ok, why):
        R.append((key, ok, why))
    # H1. A year cell may carry its fiscal year end or a tag ("| 2008 (02-02) |", "| 2006 ⟨E83⟩ |"): read as written.
    h = S['H1']
    fys = {int(y) for y in re.findall(r'^\|\s*(?:FY\s*)?(20[0-2]\d|19\d\d)(?:\s*\([^)|\n]*\)|\s*⟨[^⟩|\n]*⟩)*\s*\|', h, re.M)}
    need = min(10, years_available) if years_available else 10
    spans = set(range(min(fys), max(fys) + 1)) if fys else set()
    downs = [d for d in ((2008, r'200[89]'), (2020, r'2020')) if d[0] in spans or (d[0] == 2008 and 2009 in spans)]
    down_ok = all(re.search(rx, re.sub(r'^\|.*$', '', h, flags=re.M)) for _, rx in downs)
    # The N/A·NOTFOUND waiver covers only the years the sources truly lack, never the table itself: a sourced NOTFOUND line
    # must not pass a report whose H1 table was deleted. With --history the floor is already min(10, years filed), so a
    # waiver lowers nothing; without it, never fewer than 3 rows. The downturn check runs on whatever span the table has.
    waived = notfound_ok(h) and not years_available
    floor = 3 if waived else need
    ok = bool(h) and len(nonempty(h)) >= MIN_LINES and len(fys) >= floor and down_ok and cites(h) >= 3
    res('H1', ok, f'{len(fys)} fiscal years in its table (need {floor}{", N/A·NOTFOUND waiver" if waived else ""}), downturns {[d for d, _ in downs]} '
                  f'{"discussed" if down_ok else "NOT discussed in prose"}, {cites(h)} citations, {len(nonempty(h))} lines')
    # H2
    h = S['H2']
    topics = {t: bool(re.search(rx, h, re.I)) for t, rx in (('acquisitions', r'acqui'), ('buybacks', r'buyback|repurchase'),
                                                          ('management', r'\bCEO\b|\bCFO\b|management|tenure'),
                                                          ('guidance', r'guidance|guided|outlook'))}
    # Quarter labels as reports write them: Q1-2024, Q12024, 2024-Q1, FQ1 2024, Q1-24, Q1 FY25, Q1-FY2025, 3Q25. One key per
    # (quarter, two-digit year).
    quarters = set()
    for m in re.finditer(r'\b(?:F?Q([1-4])[\s-]?(?:FY[\s-]?)?(?:20)?(\d\d)|(?:20)(\d\d)[\s-]?Q([1-4])|([1-4])Q(?:20)?(\d\d))\b', h, re.I):
        g = m.groups()
        quarters.add((g[0], g[1]) if g[0] else (g[3], g[2]) if g[3] else (g[4], g[5]))
    # Same waiver rule as H1: a sourced N/A·NOTFOUND (no numeric guidance in some quarters, a recent listing) lowers the floor
    # from 4 quarters to 2, never to 0.
    qneed = 2 if notfound_ok(h) else 4
    ok = bool(h) and len(nonempty(h)) >= MIN_LINES and all(topics.values()) and cites(h) >= 4 and len(quarters) >= qneed
    res('H2', ok, f'topics {topics}, {len(quarters)} distinct quarters of guidance (need {qneed}), {cites(h)} citations, '
                  f'{len(nonempty(h))} lines')
    # D1
    h = S['D1']
    size = bool(re.search(r'market size|\bTAM\b|addressable|market (?:is|was|of|worth)|\$[\d.,]+\s*(?:bn|billion|B)\b', h, re.I))
    growth = bool(re.search(r'CAGR|grow(?:s|th|ing)', h, re.I))
    ok = bool(h) and len(nonempty(h)) >= MIN_LINES and size and growth and cites(h) >= 4
    res('D1', ok, f'market size {"yes" if size else "NO"}, growth {"yes" if growth else "NO"}, {cites(h)} citations, '
                  f'{len(nonempty(h))} lines')
    # D2
    h = S['D2']
    cases = {c: bool(re.search(rf'\b{c}\b[^\n]*\$\s?\d', h, re.I)) for c in ('bull', 'base', 'bear')}
    rdcf = bool(re.search(r'reverse DCF|implied growth|price implies|implies? (?:a |an )?(?:\d|revenue|FCF|growth)', h, re.I))
    ok = bool(h) and len(nonempty(h)) >= MIN_LINES and all(cases.values()) and rdcf
    res('D2', ok, f'cases with a $ value {cases}, reverse DCF {"yes" if rdcf else "NO"}, {len(nonempty(h))} lines')
    # CALLS: both of the last two earnings calls read. A mention is not a read: a search query, or a line that says the call
    # was not read, names a call without reading it. A line about a call not yet held (next, upcoming, scheduled) is not a
    # mention either.
    lines = text.split('\n')
    def calls_named(ls):
        out = set()
        for l in ls:
            for m in CALL_RX.finditer(l):
                # a call the clause says is not yet held is neither read nor named
                if FUTURE.search(clause(l, m.start())): continue
                q = re.match(r'F?Q([1-4])[\s-]?(?:FY)?(20\d\d)', m.group(1), re.I) or re.match(r'(20\d\d)[\s-]?Q([1-4])', m.group(1), re.I)
                yr, qn = (int(q.group(2)), int(q.group(1))) if m.group(1)[0] in 'FfQq' else (int(q.group(1)), int(q.group(2)))
                out.add((yr, qn))   # Q2-2026, Q22026, FQ2 FY2026 and 2026-Q2 are one key
        return out
    read = calls_named(l for l in lines if not NOTREAD.search(l) and not SEARCHED.search(l))
    named = calls_named(lines) | read
    latest = sorted(named)[-2:]
    lab = lambda ks: sorted(f'Q{q}-{y}' for y, q in ks)
    ok = len(read) >= 2 and set(latest) <= read
    # A company that holds no calls passes only when no call was read or named as a call it held, on an N/A·NOTFOUND line
    # that says the company holds none and cites at least two ids (the search, the releases read). An unreachable
    # transcript is not a company without calls.
    nocall = [] if read else [l for l in lines if 'N/A·NOTFOUND' in l and len(EID.findall(l)) >= 2 and NOCALLS.search(l)]
    res('CALLS', ok or bool(nocall),
        f'calls read: {lab(read) or "none"}; the latest two named: {lab(latest) or "none"} (both must be read)'
        + ('; no calls held: N/A·NOTFOUND, sourced' if nocall else ''))
    # PANEL
    h = S['X3']
    rows = [l for l in h.split('\n') if l.startswith('|') and not re.match(r'^\|[\s:|-]+\|?$', l) and CITE.search(l)]
    bears = [l for l in rows if re.search(r'\bbear|\bsell\b|underweight|underperform|negative|short\b|downgrade|skeptic|dissent', l, re.I)]
    res('PANEL', len(rows) >= 8 and len(bears) >= 2, f'{len(rows)} sourced panel rows (need 8), {len(bears)} bear (need 2)')
    # MOAT
    h = S['X4']
    comp = set(re.findall(r'\b([A-Z][A-Za-z&.]+(?:\s[A-Z][A-Za-z&.]+)?)\s*\((?:NYSE|NASDAQ|Nasdaq|[A-Z]{1,5}(?:\.[A-Z]+)?)', h))
    moat = bool(re.search(r'\bmoat\b|switching cost|barrier|what stops|take share', h, re.I))
    ok = bool(h) and len(nonempty(h)) >= 15 and len(comp) >= 3 and moat
    res('MOAT', ok, f'{len(comp)} named competitors with a ticker/listing (need 3), moat test {"yes" if moat else "NO"}, '
                    f'{len(nonempty(h))} lines')
    return R


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('reports', nargs='+'); ap.add_argument('--history')
    a = ap.parse_args(argv)
    try:
        text = '\n'.join(open(p, encoding='utf-8').read() for p in a.reports)
    except OSError as e:
        print(f'depth_check: {e}', file=sys.stderr); return 2
    years = None
    if a.history and os.path.exists(a.history):
        years = json.load(open(a.history)).get('years')
    R = check(text, years)
    for key, ok, why in R:
        print(f"{'PASS' if ok else 'FAIL'} {key}: {why}")
    bad = [k for k, ok, _ in R if not ok]
    print(f"DEPTH GATE: {'PASS' if not bad else 'FAIL (' + ', '.join(bad) + ')'}")
    return 1 if bad else 0


# ------------------------------------------------------------------ the self-test: invented EX- reports only
DEEP_CALLS = 'Read the Q1-2026 earnings call ⟨E70⟩ and the Q2-2026 call ⟨E71⟩.'
YEARS = '\n'.join(f'| {y} | {y}-12-31 | {100 + y - 2010}.0 | 3% | 12.0 | 12% | ⟨E{y - 2000}⟩ |' for y in range(2010, 2026))
H2Q = 'Guidance against delivery: Q1-2024 met, Q2-2024 missed, Q3-2024 met, Q4-2024 beat, Q1-2025 met ⟨E16⟩.'
NF = 'Revenue before FY2010: N/A·NOTFOUND, the filings index read holds no earlier annual report ⟨E5⟩.'


def deep():
    """The passing report: every section the lens reads, for the invented EX-CO1, its competitors invented EX- names."""
    return (FIX / 'EX-CO1_deep.md').read_text(encoding='utf-8')


def variants():
    """{name: (text, years)}: the passing report and each shallow edit of it, as the self-test reads them. Each case's
    expected result is in EXPECT."""
    d = deep()
    pad = '\n'.join(f'- history padding {i}: a sourced sentence ⟨E{i + 1}⟩.' for i in range(16))
    nocalls = d.replace(DEEP_CALLS, 'Earnings calls: N/A·NOTFOUND ⟨DE1, DE23–DE31⟩. The company holds no conference calls.')
    one_read = d.replace('the Q2-2026 call ⟨E71⟩.', 'the Q2-2026 call.\n| Q2-2026 earnings call | 2026-07-30 ⟨DE44⟩ | N/A·NOTFOUND: '
                         'transcript unreachable ⟨DE43, DE45, DE47, DE55⟩ |').replace(
                         'Read the Q1-2026 earnings call ⟨E70⟩ and the Q2-2026 call.', 'Read the Q1-2026 earnings call ⟨E70⟩.')
    refused = d.replace('the Q2-2026 call ⟨E71⟩.', 'the Q2-2026 call.\n| E41 | https://transcripts.example.org/ex-co1-q2-2026-earnings-call-transcript/'
                        ' | HTTP 404 (all three) |').replace('Read the Q1-2026 earnings call ⟨E70⟩ and the Q2-2026 call.',
                        'Read the Q1-2026 earnings call ⟨E70⟩.')
    ahead = d.replace('the Q2-2026 call ⟨E71⟩.', 'the Q2-2026 call ⟨E71⟩. The next call, the Q3-2026 earnings call, is scheduled for 2026-10-29.')
    ipo_rows = '\n'.join(YEARS.split('\n')[-4:])
    ipo = d.replace(YEARS, ipo_rows + '\n' + NF + '\n' + pad)
    mid = '\n'.join(l for l in YEARS.split('\n') if 2017 <= int(l[2:6]) <= 2022)
    nf2 = 'Guidance before the listing: N/A·NOTFOUND, no numeric guidance was given ⟨E17⟩.'
    d1 = d.split('## D1')[1].split('## D2')[0]
    v = {
        'deep': (d, 16),
        'h1-three-years': (d.replace(YEARS, '\n'.join(YEARS.split('\n')[:3])), 16),
        'panel-unsourced': (d.replace(' ⟨E3', ' (no source)'), 16),
        'h1-missing': (d.split('## H1')[0] + '## X8', 16),
        'supplement-de-ids': (d.replace(d1, d1.replace('⟨E', 'DE').replace('⟩', '')), 16),
        'no-calls-sourced': (nocalls, 16),
        'no-calls-one-id': (nocalls.replace('⟨DE1, DE23–DE31⟩', '⟨DE1⟩'), 16),
        'no-calls-unsourced': (nocalls.replace(' ⟨DE1, DE23–DE31⟩', ''), 16),
        'one-read-one-unreachable': (one_read, 16),
        'older-calls-latest-searched': (d.replace(DEEP_CALLS, 'Read the Q4-2025 earnings call ⟨E70⟩ and the Q1-2026 call ⟨E71⟩.\n'
                                                  '[E72] tool=WebSearch q="EX-CO1 Q2 2026 earnings call transcript" → none found'), 16),
        'next-call-scheduled': (ahead, 16),
        'call-label-forms': (d.replace(DEEP_CALLS, 'Read the Q12026 earnings call ⟨E70⟩, the 2026-Q2 call ⟨E71⟩ and the FQ4 FY2025 call ⟨E72⟩.'), 16),
        'transcripts-unreachable': (d.replace(DEEP_CALLS, 'Q1-2026 and Q2-2026 earnings calls: N/A·NOTFOUND, transcripts unreachable ⟨DE1, DE2⟩.'), 16),
        'latest-call-404': (refused, 16),
        'latest-call-not-reached': (refused.replace('HTTP 404 (all three)', 'not reached'), 16),
        'one-read-next-not-held': (d.replace(DEEP_CALLS, 'Read the Q1-2026 earnings call ⟨E70⟩.\n- 2026-11-05: the Q2-2026 release and call, not yet held ⟨E23⟩.'), 16),
        'search-found-no-transcript': (d.replace('the Q2-2026 call ⟨E71⟩.', 'the Q2-2026 call ⟨E71⟩.\n- S1 EX-CO1 Q3 2026 earnings call transcript (found no transcript).\n'
                                                 '- S2 Q3-2026 call: transcript not found on IR ⟨E72⟩.'), 16),
        'h1-tableless-waiver': (d.replace(YEARS, NF + '\n' + pad), None),
        'h1-tableless-waiver-history': (d.replace(YEARS, NF + '\n' + pad), 16),
        'h1-ipo-four-rows': (ipo, None),
        'h1-ipo-four-rows-history': (ipo, 4),
        'h1-four-rows-no-waiver': (ipo.replace(NF, ''), None),
        'h1-waiver-two-rows': (d.replace(YEARS, '\n'.join(YEARS.split('\n')[-2:]) + '\n' + NF + '\n' + pad), None),
        'h1-waiver-2020-undiscussed': (d.replace(YEARS, mid + '\n' + NF + '\n' + pad).replace('in 2020 it dipped 4% ⟨E20⟩', 'later it dipped 4% ⟨E20⟩'), None),
        'h2-no-quarters-waiver': (d.replace(H2Q, 'Guidance against delivery: see below ⟨E16⟩.\n' + nf2), 16),
        'h2-two-quarters-waiver': (d.replace(H2Q, 'Guidance against delivery: Q4-2024 beat, Q1-2025 met ⟨E16⟩.\n' + nf2), 16),
        'h2-two-quarters': (d.replace(H2Q, 'Guidance against delivery: Q4-2024 beat, Q1-2025 met ⟨E16⟩.'), 16),
        'h2-quarter-label-forms': (d.replace(H2Q, 'Guidance against delivery: Q1-24 met, Q2 FY25 missed, Q3-FY2025 met, 4Q25 beat ⟨E16⟩.'), 16),
        'h1-year-cells-tagged': (d.replace(YEARS, '\n'.join(l.replace(f'| {y} |', f'| {y} (02-02) |' if y % 2 else f'| {y} ⟨E83⟩ |', 1)
                                                            for y, l in zip(range(2010, 2026), YEARS.split('\n')))), None),
        'shallow-fixture': ((FIX / 'EX-CO2_shallow.md').read_text(encoding='utf-8'), 16),
    }
    return v


# (check, expected) per variant: the check named must give that result
EXPECT = {
    'deep': ('ALL', True), 'h1-three-years': ('H1', False), 'panel-unsourced': ('PANEL', False), 'h1-missing': ('H1', False),
    'supplement-de-ids': ('D1', True), 'no-calls-sourced': ('CALLS', True), 'no-calls-one-id': ('CALLS', False),
    'no-calls-unsourced': ('CALLS', False), 'one-read-one-unreachable': ('CALLS', False),
    'older-calls-latest-searched': ('CALLS', False), 'next-call-scheduled': ('CALLS', True), 'call-label-forms': ('CALLS', True),
    'transcripts-unreachable': ('CALLS', False), 'latest-call-404': ('CALLS', False), 'latest-call-not-reached': ('CALLS', False),
    'one-read-next-not-held': ('CALLS', False), 'search-found-no-transcript': ('CALLS', False),
    'h1-tableless-waiver': ('H1', False), 'h1-tableless-waiver-history': ('H1', False), 'h1-ipo-four-rows': ('H1', True),
    'h1-ipo-four-rows-history': ('H1', True), 'h1-four-rows-no-waiver': ('H1', False), 'h1-waiver-two-rows': ('H1', False),
    'h1-waiver-2020-undiscussed': ('H1', False), 'h2-no-quarters-waiver': ('H2', False), 'h2-two-quarters-waiver': ('H2', True),
    'h2-two-quarters': ('H2', False), 'h2-quarter-label-forms': ('H2', True), 'h1-year-cells-tagged': ('H1', True),
    'shallow-fixture': ('H1 H2 D1 D2', False),
}


def selftest():
    ok = bad = 0
    def expect(label, got, want):
        nonlocal ok, bad
        good = got == want
        ok, bad = ok + good, bad + (not good)
        print(f'  {"ok " if good else "BAD"} {label}' + ('' if good else f': want {want!r}, got {got!r}'))
    uni = {l.split(',')[0] for l in (FIX / 'universe.csv').read_text().splitlines()[1:] if l.strip()}
    names = {re.match(r'(EX-[A-Z0-9]+)', p.name).group(1) for p in FIX.glob('EX-*')}
    expect('every fixture is for a name in the declared universe (fixtures/universe.csv)', sorted(names - uni), [])
    V = variants()
    expect('every variant has an expected result', sorted(set(V) ^ set(EXPECT)), [])
    for name, (text, years) in V.items():
        R = {k: v for k, v, _ in g_check(text, years)}
        keys, want = EXPECT.get(name, ('ALL', None))
        if keys == 'ALL':
            expect(f'{name}: every check passes', [k for k, v in R.items() if not v], [])
        else:
            expect(f'{name}: {keys} {"passes" if want else "fails"}', [R[k] for k in keys.split()], [want] * len(keys.split()))
    R = g_check(V['next-call-scheduled'][0], 16)
    expect('a call read and the next one scheduled on the same line: the read one counts, the scheduled one does not',
           [w for k, v, w in R if k == 'CALLS'][0].split(';')[0], "calls read: ['Q1-2026', 'Q2-2026']")
    # the lens's own citation form: a filings-history record named by its public path counts as a citation
    h1 = deep().split('## H1')[1].split('## H2')[0]
    expect('a filings-history record named by its path counts as a citation',
           cites(h1.replace('(see the filings-history record)', '(data/input.filings-history/EX-CO1.md)')) - cites(h1), 1)
    # the CLI, on the fixture files, with and without the history record
    run = lambda *a: subprocess.run([sys.executable, '-B', __file__, *a], capture_output=True, text=True)
    p = run(str(FIX / 'EX-CO1_deep.md'), '--history', str(FIX / 'EX-CO1.history.json'))
    expect('the CLI on EX-CO1_deep.md with its history record: exit 0, DEPTH GATE: PASS',
           (p.returncode, p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ''), (0, 'DEPTH GATE: PASS'))
    p = run(str(FIX / 'EX-CO2_shallow.md'))
    expect('the CLI on EX-CO2_shallow.md: exit 1, and its long-run, allocation, industry and scenario checks fail',
           (p.returncode, all(f'FAIL {k}:' in p.stdout for k in ('H1', 'H2', 'D1', 'D2'))), (1, True))
    expect('a missing report is a usage error (2)', run(str(FIX / 'no-such.md')).returncode, 2)
    print(f'selftest: {ok}/{ok + bad}')
    return 0 if bad == 0 else 1


g_check = check


# Each mutant is one patch to this file. --mutants applies each to a copy and runs --selftest: it must fail.
MUTANTS = {
    'invented-number (panel rows without an E-id counted as sourced views)': ("and CITE.search(l)]", "]"),
    'wrong-row (a call named on a not-read row or in a search query counted as read)':
        ("read = calls_named(l for l in lines if not NOTREAD.search(l) and not SEARCHED.search(l))", "read = calls_named(lines)"),
    'H1 year count dropped': ("len(fys) >= floor", "True"),
    'an empty section passes': ("ok = bool(h) and len(nonempty(h)) >= MIN_LINES and len(fys)", "ok = (not h) or len(nonempty(h)) >= MIN_LINES and len(fys)"),
    "a supplement's DE-ids not counted": (r"|\bD?E\d{1,4}[a-z]?\b|input", r"|\bE\d{1,4}[a-z]?\b|input"),
    'an unsourced "no calls" line passes CALLS': ("and len(EID.findall(l)) >= 2 and NOCALLS.search(l)]", "and NOCALLS.search(l)]"),
    'an unreachable transcript passes as a company without calls': ("and len(EID.findall(l)) >= 2 and NOCALLS.search(l)]", "and len(EID.findall(l)) >= 2]"),
    'any two calls read, not the last two': ("ok = len(read) >= 2 and set(latest) <= read", "ok = len(read) >= 2"),
    'a 404 or "not reached" row read as a call read': (r"\b40[134]\b|paywall'" + "\n" + r"                     r'|\bnot reach(?:ed|able)\b|\bunreached\b'",
                                                     r"\b40[13]\b|paywall'"),
    'a call its clause says is not yet held counted as read': ("if FUTURE.search(clause(l, m.start())): continue", "pass"),
    "H1's waiver passes a table-less section": ("len(fys) >= floor", "(len(fys) >= need or notfound_ok(h))"),
    "H2's waiver passes zero guidance quarters": ("len(quarters) >= qneed", "(len(quarters) >= 4 or notfound_ok(h))"),
    '"found no transcript" not read as not read': (r"r'|found no [^\n]{0,30}transcript|transcript[^\n]{0,15}not (?:found|available)', re.I)",
                                                   r"r'', re.I)"),
}


def run_mutants():
    src = Path(__file__).read_text(encoding='utf-8')
    code, sep, rest = src.partition('\n# Each mutant is one patch')      # patch the code only, never this table's own strings
    caught = 0
    for name, (old, new) in MUTANTS.items():
        # the two waiver mutants share a site with the year-count mutant: patch the first occurrence only
        if old not in code:
            print(f'  BAD mutant {name}: its patch site is not in the file (void)'); continue
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'm'; (d / 'src').mkdir(parents=True)
            shutil.copytree(FIX, d / 'fixtures')
            (d / 'src' / 'depth_check.py').write_text(code.replace(old, new, 1) + sep + rest, encoding='utf-8')
            rc = subprocess.run([sys.executable, '-B', str(d / 'src' / 'depth_check.py'), '--selftest'],
                                capture_output=True, text=True, timeout=120)
            fails = [l.strip() for l in rc.stdout.splitlines() if l.strip().startswith('BAD')]
        hit = rc.returncode != 0 and bool(fails) and 'Traceback' not in rc.stderr
        caught += hit
        print(f"  {'ok ' if hit else 'BAD'} mutant {name} caught" + (f': {fails[0][4:90]}' if fails else
                                                                    f' — NOT caught (rc {rc.returncode})'))
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
