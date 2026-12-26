#!/usr/bin/env python3
"""The research-theme list's check (DESIGN.md §8.3 step 8b (i); design/modules.md §9, row 8b): the list names no company
or ticker, checked against SEC's registrant list, and holds themes only. Standard library only, no model.

Usage:
  theme_list_check.py [--themes FILE]                       the list (default research/THEMES.md) against the recorded
                                                            registrant names (scripts/fixtures/theme_list/sec_names.json)
  theme_list_check.py [--themes FILE] --tickers FILE        against a registrant file you downloaded, in clear text
  theme_list_check.py [--themes FILE] --fetch-tickers       against SEC's file fetched now (needs SEC_USER_AGENT, as
                                                            scripts/build_universe.py does; it refuses without it)
  theme_list_check.py --record FILE --source-url URL --as-of YYYY-MM-DD --out RECORD
                                                            write a recorded copy: each ticker and name as a short hash
  theme_list_check.py --selftest
Exit: 0 clean · 1 refused (each reason printed) · 2 usage error

The list is a Markdown table, one row per theme: | Id | Theme | What it covers | Status |. A row is refused when:
  ids      its id is not T<n>, or is used twice, or its status is neither active nor retired;
  tickers  a word written in capitals (two characters or more: a one-letter ticker cannot be told from a word) is a
           registrant's ticker, class spellings joined (EX-MMM.B and EX-MMM-B);
  names    a run of two to ten words is a registrant's name, compared without case, punctuation or a legal suffix (Inc,
           Corp, Holdings, plc ...); a name of one word is compared only with its suffix, since alone it is a word;
  dates    it holds a year or a date (a theme has no run date; when a fork saw it first is the fork's);
  quotes   it holds a quotation mark (no one's words);
  words    it holds a holding or verdict word (held, bought, basket, grade, verdict, portfolio, buy, sell ...);
  links    it holds a link (a theme's sources are a fork's evidence, not the list's).

The recorded copy keeps the registrant list offline without publishing it: each normalized ticker and name is stored
as the first 10 hex digits of its SHA-256, so the check runs with no network and the file names no company in clear
text. Re-record it from a fresh SEC file with --record; the source URL, date and the file's own sha256 go in it.
"""
import argparse, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures', 'theme_list')
DEFAULT_THEMES = os.path.join(HERE, '..', 'research', 'THEMES.md')
DEFAULT_RECORD = os.path.join(FX, 'sec_names.json')
HEX = 10
ROW = re.compile(r'^\|\s*([^|]*?)\s*\|(.*)\|\s*$')
CAPS = re.compile(r'(?<![\w.-])[A-Z][A-Z0-9]*(?:[.-][A-Z0-9]+)*(?![\w])')
SUFFIX = {'inc', 'incorporated', 'corp', 'corporation', 'co', 'company', 'cos', 'ltd', 'limited', 'plc', 'llc', 'lp',
          'holdings', 'holding', 'group', 'sa', 'ag', 'nv', 'se', 'trust', 'de', 'class', 'a', 'b', 'c', 'new', 'the'}
DATE = re.compile(r'\b(?:19|20)\d{2}\b|\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b')
QUOTE = re.compile(r'["“”«»]')
WORDS = re.compile(r'\b(held|holdings?|bought|sold|buys?|sells?|basket|graded?|grades|verdicts?|portfolio|watchlist|'
                   r'first_seen|entry level|position size|halal|haram|pass(?:ed)?|fail(?:ed)?)\b', re.I)
LINK = re.compile(r'https?://|\bwww\.|\]\(')
STATUS = {'active', 'retired'}


def h(kind, s):
    return hashlib.sha256(f'{kind}:{s}'.encode()).hexdigest()[:HEX]


def tnorm(t):
    return re.sub(r'[./ ]', '-', t.strip().upper())                    # build_universe.py's norm(): one class spelling


def words(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower().replace('&', ' and ')).split()


def name_forms(title):
    """The normalized forms of a registrant name to compare: the full name (2+ words), and the name without its legal
    suffixes when that is still 2+ words."""
    w = words(title)
    out = set()
    if len(w) >= 2:
        out.add(' '.join(w))
    while w and w[-1] in SUFFIX:
        w = w[:-1]
    while w and w[0] == 'the':
        w = w[1:]
    if len(w) >= 2:
        out.add(' '.join(w))
    return out


def read_registrants(raw):
    """[(ticker, title)] from SEC's company_tickers.json ({"0": {cik_str, ticker, title}}) or its exchange file
    ({"fields": [...], "data": [[cik, name, ticker, exchange]]})."""
    d = json.loads(raw)
    if isinstance(d, dict) and 'fields' in d:
        f = d['fields']
        return [(str(r[f.index('ticker')] or ''), str(r[f.index('name')] or '')) for r in d['data']]
    return [(str(v.get('ticker') or ''), str(v.get('title') or '')) for v in d.values()]


class Names:
    """The registrant list as two sets of keys, in clear text or hashed (a recorded copy)."""
    def __init__(self, tickers, names, hashed):
        self.tickers, self.names, self.hashed = tickers, names, hashed

    @classmethod
    def clear(cls, regs):
        return cls({tnorm(t) for t, _ in regs if t}, set().union(*(name_forms(n) for _, n in regs)) if regs else set(), False)

    @classmethod
    def record(cls, rec):
        return cls(set(rec['tickers']), set(rec['names']), True)

    def has_ticker(self, t):
        return (h('t', tnorm(t)) if self.hashed else tnorm(t)) in self.tickers

    def has_name(self, n):
        return (h('n', n) if self.hashed else n) in self.names


def parse(text):
    """[(line number, id, [cells after the id])] for each body row of the list's table."""
    rows = []
    for i, line in enumerate(text.splitlines(), 1):
        m = ROW.match(line)
        if not m or re.fullmatch(r'[\s:|-]*', line.replace('|', '')) or m.group(1).lower() == 'id':
            continue
        rows.append((i, m.group(1), [c.strip() for c in m.group(2).split('|')]))
    return rows


def check_ids(rows):
    out, seen = [], set()
    for ln, tid, cells in rows:
        if not re.fullmatch(r'T[1-9]\d*', tid):
            out.append(f'L{ln}: id {tid!r} is not T<n>')
        if tid in seen:
            out.append(f'L{ln}: id {tid} is used twice (an id is never reused)')
        seen.add(tid)
        if len(cells) != 3 or not all(cells):
            out.append(f'L{ln}: {tid} needs three filled cells after its id (theme, what it covers, status)')
        elif cells[2] not in STATUS:
            out.append(f'L{ln}: {tid} status {cells[2]!r} is not one of {sorted(STATUS)}')
    return out


def check_tickers(rows, names):
    return [f'L{ln}: {tid} names a ticker ({t})' for ln, tid, cells in rows for t in CAPS.findall(' '.join(cells[:2]))
            if len(t) >= 2 and names.has_ticker(t)]


def check_names(rows, names):
    out = []
    for ln, tid, cells in rows:
        w = words(' '.join(cells[:2]))
        hits = {' '.join(w[i:i + n]) for n in range(2, 11) for i in range(len(w) - n + 1)
                if names.has_name(' '.join(w[i:i + n]))}
        out += [f'L{ln}: {tid} names a company ({x})' for x in sorted(hits)]
    return out


def check_dates(rows):
    return [f'L{ln}: {tid} holds a date or year ({m})' for ln, tid, c in rows for m in DATE.findall(' '.join(c))]


def check_quotes(rows):
    return [f'L{ln}: {tid} holds a quotation mark: no one\'s words' for ln, tid, c in rows if QUOTE.search(' '.join(c))]


def check_words(rows):
    return [f'L{ln}: {tid} holds a holding or verdict word ({m})' for ln, tid, c in rows
            for m in WORDS.findall(' '.join(c[:2]))]


def check_links(rows):
    return [f'L{ln}: {tid} holds a link' for ln, tid, c in rows if LINK.search(' '.join(c))]


def check_prose(text, rows, names):
    """A heading, a note or a stray line outside the table names no company or ticker either."""
    body = {ln for ln, _, _ in rows}
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        if i in body:
            continue
        one = [(i, 'a line outside the table', [line])]
        out += check_tickers(one, names) + check_names(one, names)
    return out


def check(text, names):
    rows = parse(text)
    if not rows:
        return ['no theme rows found (| T<n> | theme | what it covers | status |)']
    return (check_ids(rows) + check_tickers(rows, names) + check_names(rows, names) + check_dates(rows)
            + check_quotes(rows) + check_words(rows) + check_links(rows)
            + check_prose(text, rows, names))


def make_record(raw, url, as_of):
    regs = read_registrants(raw)
    n = Names.clear(regs)
    return {'schema': 'SecNames/1', 'source': {'url': url, 'as_of': as_of, 'sha256': hashlib.sha256(raw).hexdigest(),
                                               'registrants': len(regs)},
            'hash': f'first {HEX} hex digits of sha256("t:" + ticker) and sha256("n:" + name), normalized as '
                    'theme_list_check.py does',
            'tickers': sorted(h('t', t) for t in n.tickers), 'names': sorted(h('n', x) for x in n.names)}


# ---------------------------------------------------------------- selftest
def selftest():
    fails, n = 0, 0

    def ok(cond, label, detail=''):
        nonlocal fails, n
        n += 1
        fails += not cond
        print(f'  {"ok    " if cond else "FAILED"} {label}' + (f': {detail}' if detail and not cond else ''))

    rec = json.load(open(DEFAULT_RECORD))
    real = Names.record(rec)
    themes = open(DEFAULT_THEMES, encoding='utf-8').read()
    errs = check(themes, real)
    ok(not errs and len(parse(themes)) >= 20 and rec['source']['registrants'] > 5000,
       f'research/THEMES.md is clean against the recorded registrant list ({len(parse(themes))} themes, '
       f'{rec["source"]["registrants"]} registrants)', '; '.join(errs[:3]))
    raw = open(os.path.join(FX, 'company_tickers.json'), 'rb').read()
    inv = Names.clear(read_registrants(raw))
    good = open(os.path.join(FX, 'themes_good.md'), encoding='utf-8').read()
    ok(not check(good, inv), 'the invented list is clean against the invented registrant file', '; '.join(check(good, inv)))
    row = '| T9 | {} | {} | active |\n'
    plant = lambda a, b='a plain scope': good + row.format(a, b)
    cases = [
        ('a ticker in capitals', plant('Demand for EXQZ label stock'), 'names a ticker (EXQZ)'),
        ('a class-share ticker in its other spelling', plant('Supply of EX-MMM.B parts'), 'names a ticker (EX-MMM.B)'),
        ('a company name without its suffix', plant('Example Quantum orders rise'), 'names a company (example quantum)'),
        ('a one-word name with its suffix', plant('Gains at Zyxlo Corp'), 'names a company (zyxlo corp)'),
        ('a year', plant('Grid limits', 'since 2026'), 'holds a date or year'),
        ('a quotation', plant('Grid limits', 'as one writer put it, “the grid is full”'), 'quotation mark'),
        ('a holding word', plant('Grid limits', 'the basket we bought'), 'holding or verdict word'),
        ('a verdict word', plant('Grid limits', 'names that pass the screen'), 'holding or verdict word'),
        ('a link', plant('Grid limits', 'see https://news.example.org/x'), 'holds a link'),
        ('a duplicate id', good + '| T1 | Another theme | a scope | active |\n', 'used twice'),
        ('a bad id', good + '| X1 | A theme | a scope | active |\n', 'is not T<n>'),
        ('a ticker in a line outside the table', good + '\nSee EXQZ for more.\n', 'a line outside the table names a ticker (EXQZ)'),
        ('a company in a heading', '# Example Quantum themes\n' + good, 'a line outside the table names a company (example quantum)'),
        ('a bad status', good + '| T9 | A theme | a scope | graded |\n', 'status'),
    ]
    for label, text, want in cases:
        e = check(text, inv)
        ok(any(want in x for x in e), f'refused: {label}', '; '.join(e) or 'no refusal')
    ok(not check(plant('A one-word name alone, Zyxlo, is a word'), inv) and not check(plant('X-ray and A sensors'), inv),
       'a one-word name without its suffix, and a one-letter capital, are not refused (the stated limits)')
    r2 = make_record(raw, 'https://www.sec.gov/files/company_tickers.json', '2026-01-15')
    hashed = Names.record(r2)
    e = check(plant('Demand for EXQZ label stock', 'and Example Quantum Holdings'), hashed)
    ok(any('EXQZ' in x for x in e) and any('example quantum' in x for x in e) and not check(good, hashed),
       'a recorded (hashed) copy refuses what the clear file refuses, and passes the clean list')
    ok(not any(t in json.dumps(r2) for t in ('EXQZ', 'Example Quantum', 'example quantum')),
       'the recorded copy names no ticker or company in clear text')
    planted = Names(real.tickers | {h('t', 'EXZQ')}, real.names, True)
    e = check(themes + row.format('Orders at EXZQ', 'a plain scope'), planted)
    ok(any('EXZQ' in x for x in e), 'a ticker planted in the recorded list is caught in research/THEMES.md')
    print(f'theme_list_check selftest: {n - fails}/{n}')
    return 1 if fails else 0


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument('--themes', default=DEFAULT_THEMES)
    ap.add_argument('--names', default=DEFAULT_RECORD)
    ap.add_argument('--tickers')
    ap.add_argument('--fetch-tickers', action='store_true')
    ap.add_argument('--record')
    ap.add_argument('--source-url')
    ap.add_argument('--as-of')
    ap.add_argument('--out')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.record:
        if not (a.out and a.source_url and a.as_of and re.fullmatch(r'\d{4}-\d{2}-\d{2}', a.as_of)):
            print('--record needs --out, --source-url and --as-of YYYY-MM-DD', file=sys.stderr)
            return 2
        r = make_record(open(a.record, 'rb').read(), a.source_url, a.as_of)
        with open(a.out, 'w') as fh:
            json.dump(r, fh, separators=(',', ':'))
            fh.write('\n')
        print(f'wrote {a.out}: {len(r["tickers"])} tickers, {len(r["names"])} names, as of {a.as_of}')
        return 0
    if a.fetch_tickers:
        sys.path.insert(0, HERE)
        import build_universe                                          # its SEC_USER_AGENT refusal, reused
        names = Names.clear(read_registrants(build_universe.fetch_tickers()))
    elif a.tickers:
        names = Names.clear(read_registrants(open(a.tickers, 'rb').read()))
    else:
        names = Names.record(json.load(open(a.names)))
    errs = check(open(a.themes, encoding='utf-8').read(), names)
    for e in errs:
        print('REFUSED: ' + e)
    print(f'{os.path.relpath(a.themes)}: {"CLEAN" if not errs else f"{len(errs)} refusal(s)"}')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
