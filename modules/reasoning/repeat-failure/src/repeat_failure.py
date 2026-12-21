#!/usr/bin/env python3
"""repeat_failure.py: no recorded failure is hit twice (reasoning.repeat-failure, kind audit).

It reads two ledger files and checks, without fetching anything:
  1. every flag row in the failure record (LEDGER/failures.md) has an ID (RF-NN), a gate (BLOCK / ANSWER / WATCH) and at
     least one dated case, and the record states `ADOPTED: YYYY-MM-DD`;
  2. every post-mortem log row cites existing flag IDs, or says `none (<reason>)`;
  3. a flag cited by two or more log rows has its "Gate now" cell filled: what now stops a third hit, or OPEN with the task;
  4. every buy-side ticket (BUY, ADD, PURCHASE, OPEN, SWITCH) in LEDGER/trades.md, in a section dated on or after ADOPTED
     (or undated, or above the first pre-adoption heading), has a `RED-FLAGS <#>:` line IN THE SAME SECTION covering every
     pre-buy flag (BLOCK + ANSWER), where:
       BLOCK  -> only `clear (<reference>)`;
       ANSWER -> `clear`, `n/a (<reason>)`, `answered (<text with a number and a source: path, URL or date>)`,
                 `wait YYYY-MM-DD (...)`, or `hit` followed by one of the last two;
  5. a post-adoption table that lists tickers and shares but has no readable side column fails closed;
  6. every sell-side ticket (SELL, TRIM, REDUCE) in such a section has a post-mortem row for its ticker dated on or after it.
It checks that a reference, a number, a source and a date are present, not that they are true.

Usage:  repeat_failure.py [--root DIR] [--failures FILE] [--trades FILE]
            -> reads <root>/LEDGER/failures.md and <root>/LEDGER/trades.md unless a file is given;
               exit 1 and the reasons when a check fails, 2 when a file is missing
        repeat_failure.py --selftest
            -> the cases, the fixture ledgers, the shipped templates, and three broken checkers that must be caught
It writes nothing. It makes no network call, so it needs no User-Agent.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATE = re.compile(r'\b(20\d\d-\d\d-\d\d)\b')
RF = re.compile(r'RF-\d\d')
BUYV = ('BUY', 'ADD', 'PURCHASE', 'OPEN', 'SWITCH')
SELLV = ('SELL', 'TRIM', 'REDUCE')
TID = re.compile(r'^[A-Za-z]{0,3}\d{1,2}[a-z]?$')


def cells_of(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def is_sep(line):
    return bool(re.fullmatch(r'\|?[\s:|-]+\|?', line.strip())) and '-' in line


def clean(c):
    return re.sub(r'[*`~]', '', c).strip()


def parse_adopted(text):
    m = re.search(r'^ADOPTED:\s*(20\d\d-\d\d-\d\d)\s*$', text, re.M)
    return m.group(1) if m else None


def parse_flags(text):
    flags, gate_now, errs = {}, {}, []
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith('| RF-'):
            continue
        c = cells_of(s)
        fid, gate = clean(c[0]), clean(c[1]) if len(c) > 1 else ''
        if not re.fullmatch(r'RF-\d\d', fid) or gate not in ('BLOCK', 'ANSWER', 'WATCH'):
            errs.append(f'flag row "{s[:40]}" has no valid ID or gate')
            continue
        if fid in flags:
            errs.append(f'{fid} is defined twice')
        cases = c[3] if len(c) > 3 else ''
        if not DATE.search(cases):
            errs.append(f'{fid} has no dated case')
        flags[fid] = gate
        gate_now[fid] = clean(c[5]) if len(c) > 5 else ''
    if not flags:
        errs.append('the failure record defines no flags')
    return flags, gate_now, errs


def parse_log(text):
    rows, inlog, errs = [], False, []
    for line in text.splitlines():
        if line.startswith('## '):
            inlog = line.lower().startswith('## post-mortem log')
            continue
        if not inlog or not line.strip().startswith('|') or is_sep(line):
            continue
        c = cells_of(line)
        if clean(c[0]).lower() == 'ticker' or len(c) < 2:
            continue
        fl = c[-1]
        ids = RF.findall(fl)
        if not ids and not re.match(r'^\s*none\s*\(.{3,}\)', fl, re.I):
            errs.append(f'post-mortem row {clean(c[0])} cites no flag and gives no `none (<reason>)`')
        rows.append(dict(ticker=clean(c[0]).split()[0].upper(), dates=DATE.findall(' '.join(c[1:-1])), flags=ids))
    return rows, errs


def parse_tickets(text, adopted):
    """Tickets as (section, date, side, id, ticker); RED-FLAGS lines keyed by (section, id); fail-closed errors."""
    tickets, rfl, errs = [], {}, []
    sec, sdate, fence, header = 0, '', False, None
    seen_old = False  # newest-first ledger: everything above the first pre-adoption heading is new
    lines = text.splitlines()
    for n, line in enumerate(lines):
        s = line.strip()
        if s.startswith('```'):
            fence = not fence
            continue
        m = re.match(r'^[-*>\s`]*\**RED-FLAGS\s+([A-Za-z]{0,3}\d{1,2}[a-z]?)\s*:\s*(.*?)[`*\s]*$', s)
        if m:
            rfl.setdefault((sec, m.group(1)), []).append(m.group(2))
            continue
        if fence:
            continue
        if s.startswith('#'):
            sec += 1
            ds = DATE.findall(s)
            if ds:
                sdate = max(ds)
                if sdate < adopted:
                    seen_old = True
            elif not seen_old:
                sdate = ''
            header = None
            continue
        if not s.startswith('|'):
            header = None if not s else header
            continue
        if is_sep(s):
            continue
        nxt = lines[n + 1].strip() if n + 1 < len(lines) else ''
        c = cells_of(s)
        if is_sep(nxt):
            header = [clean(x).lower() for x in c]
            continue
        if not c or c[0].startswith('~~'):
            continue
        tid = clean(c[0])
        if not TID.match(tid):
            continue
        post = (not sdate) or sdate >= adopted or not seen_old
        side_i = None
        if header:
            for i, h in enumerate(header):
                if h in ('side', 'action', 'buy/sell'):
                    side_i = i
                    break
        cand = [side_i] if side_i is not None else list(range(1, min(len(c), 6)))
        side = None
        for i in cand:
            if i is None or i >= len(c):
                continue
            w = clean(c[i]).upper()
            if w.startswith(BUYV):
                side, si = 'BUY', i
                break
            if w.startswith(SELLV):
                side, si = 'SELL', i
                break
        if side is None:
            if post and header and any(h in header for h in ('ticker', 'name', 'symbol')) and any(h in header for h in ('shares', 'qty', 'quantity', 'units')):
                errs.append(f'section {sdate or "(undated)"}: ticket {tid} is in a table with no readable side column (fail closed)')
            continue
        ti = next((header.index(h) for h in ('ticker', 'symbol', 'name') if header and h in header), si + 1)
        ticker = re.sub(r'\(.*?\)', '', clean(c[ti]) if ti < len(c) else '').strip().split(' ')[0].upper() if ti < len(c) else ''
        tickets.append((sec, sdate if not post or (sdate and sdate >= adopted) else '', side, tid, ticker))
    return tickets, rfl, errs


def split_items(line):
    items, depth, cur = [], 0, ''
    i = 0
    while i < len(line):
        ch = line[i]
        depth += ch == '('
        depth -= ch == ')'
        if depth == 0 and line.startswith(' · ', i):
            items.append(cur.strip()); cur = ''; i += 3
            continue
        cur += ch; i += 1
    if cur.strip():
        items.append(cur.strip())
    return items


def _sourced(inner):
    return bool(re.search(r'\d', inner)) and bool(re.search(r'(https?://|[\w-]+/[\w./-]+|\.md\b|20\d\d-\d\d-\d\d)', inner))


def check_item(fid, rest, gate, _prefix=False):
    """rest = text after the flag ID. Returns an error string or None."""
    m = re.match(r'(clear|answered|wait|n/a|hit)(?![\w-])', rest) if not _prefix else re.match(r'(clear|answered|wait|n/a|hit)', rest)
    if not m:
        return f'{fid}: disposition "{rest[:20]}" is not clear / answered / wait / n/a / hit'
    d, tail = m.group(1), rest[m.end():].strip()
    paren = re.match(r'^\((.*)\)', tail)
    if gate == 'BLOCK':
        if d != 'clear' or not paren or len(paren.group(1).strip()) < 3:
            return f'{fid} (BLOCK) must be `clear (<reference>)`, got "{rest[:30]}"'
        return None
    if d == 'clear':
        return None
    if d == 'n/a':
        return None if paren and len(paren.group(1).strip()) >= 3 else f'{fid}: `n/a` needs a reason in parentheses'
    if d == 'answered':
        return None if paren and _sourced(paren.group(1)) else f'{fid}: `answered (...)` needs a number and a source (path, URL or date)'
    if d == 'wait':
        return None if re.match(r'^20\d\d-\d\d-\d\d\b', tail) else f'{fid}: `wait` needs a date (YYYY-MM-DD)'
    # hit
    m2 = re.match(r'^[,;:\s]*(answered|wait)\b\s*(.*)$', tail)
    if not m2:
        return f'{fid} (ANSWER) is hit with no answer or wait'
    return check_item(fid, m2.group(1) + ' ' + m2.group(2), gate)


def check_line(line, flags, _prefix=False, _skip_block=False):
    errs, seen = [], set()
    for item in split_items(line):
        m = re.match(r'(RF-\d\d)\s+(.*)$', item)
        if not m:
            errs.append(f'unreadable item "{item[:40]}"')
            continue
        fid, rest = m.group(1), m.group(2).strip()
        if fid in seen:
            errs.append(f'{fid} appears twice')
        seen.add(fid)
        if fid not in flags:
            errs.append(f'{fid} is not a flag')
            continue
        if _skip_block and flags[fid] == 'BLOCK':
            continue
        e = check_item(fid, rest, flags[fid], _prefix=_prefix)
        if e:
            errs.append(e)
    for fid, gate in flags.items():
        if gate in ('BLOCK', 'ANSWER') and fid not in seen:
            errs.append(f'{fid} ({gate}) is missing')
    return errs


def check_texts(failures_text, trades_text, _skip_block=False, _prefix=False, _id_only=False):
    """The whole check on the two files' text. Returns the list of problems (empty = pass)."""
    adopted = parse_adopted(failures_text)
    if not adopted:
        return ['the failure record has no `ADOPTED: YYYY-MM-DD` line']
    errs = []
    flags, gate_now, e = parse_flags(failures_text)
    errs += e
    log, e = parse_log(failures_text)
    errs += e
    count = {}
    for r in log:
        for fid in r['flags']:
            if fid not in flags:
                errs.append(f'post-mortem row {r["ticker"]} cites {fid}, which does not exist')
            count[fid] = count.get(fid, 0) + 1
    for fid, k in count.items():
        if k >= 2 and fid in flags and len(gate_now.get(fid, '').strip(' —-')) < 3:
            errs.append(f'{fid} is cited by {k} post-mortem rows but its "Gate now" cell is empty: say what stops a repeat, or OPEN with the task')
    tickets, rfl, e = parse_tickets(trades_text, adopted)
    errs += e
    for sec, date, side, tid, ticker in tickets:
        if date and date < adopted:
            continue
        if side == 'BUY':
            if _id_only:
                lines = [v for (s2, i2), vs in rfl.items() if i2 == tid for v in vs]
            else:
                lines = rfl.get((sec, tid))
            if not lines:
                errs.append(f'BUY {tid} ({ticker}, {date or "undated"}) has no RED-FLAGS {tid}: line in its section')
                continue
            for e2 in check_line(lines[-1], flags, _prefix=_prefix, _skip_block=_skip_block):
                errs.append(f'BUY {tid} ({ticker}): {e2}')
        else:
            ok = any(r['ticker'] == ticker and any(d >= (date or adopted) for d in r['dates']) for r in log)
            if not ok:
                errs.append(f'SELL {tid} ({ticker}, {date or "undated"}) has no post-mortem row dated on or after it')
    return errs


def check(failures_path, trades_path, **kw):
    return check_texts(Path(failures_path).read_text(), Path(trades_path).read_text(), **kw)


# ---- self-test: invented EX- names and numbers only ----------------------------------------------------------------
FIX_FLAGS = """# FAILURES
ADOPTED: 2026-04-01
| ID | Gate | The flag | Cases (dated) | Check | Gate now |
|---|---|---|---|---|---|
| RF-01 | BLOCK | screen failure | EX-AAA 2026-02-16; EX-BBB 2025-11-16 | screen | every buy reads its screen row first since 2026-03-11 |
| RF-10 | ANSWER | factor | 2026-01-05 | factor table | sleeve freeze |
| RF-16 | WATCH | key person | EX-CCC 2026-02-10 | 8-K | — |
## Post-mortem log: every loss
| Ticker | Event (dated) | P&L | Stock move | Flags |
|---|---|---|---|---|
| EX-AAA | bought 2026-02-16; sold 2026-03-01 | +$42.00 given away | +17.8% | RF-01 |
| EX-BBB | bought 2025-11-16; sold 2026-02-16 | +$52.00 given away | +106% | RF-01, RF-10 |
| EX-DDD | sold 9 of 17 on 2026-02-14 (an allocation rule) | -$7.00 | — | none (an allocation rule, not a flag) |
| EX-QQQ | sold 2026-04-21 | -$5 | — | RF-10 |
## How never-twice is enforced
"""
GOOD = """# === TRADE LIST === 2026-04-21 — test
| Line | Side | Ticker | Shares |
|---|---|---|---|
| A9 | BUY | EX-ZZZ | 3 |
| S9 | SELL ALL | EX-QQQ (4 sh) | 1 |

RED-FLAGS A9: RF-01 clear (screen in LEDGER/screen_ledger.md 2026-04-21) · RF-10 answered (factor share 40.1% after the buy; LEDGER/allocation_rules.md)

## ✅ EXECUTED 2026-03-01 — before adoption, exempt
| Line | Side | Ticker | Shares |
|---|---|---|---|
| A1 | BUY | EX-OLD | 1 |
"""
A9 = 'RF-10 answered (factor share 40.1% after the buy; LEDGER/allocation_rules.md)'
R01 = 'RF-01 clear (screen in LEDGER/screen_ledger.md 2026-04-21)'
T1 = '| Line | Side | Ticker | Shares |\n|---|---|---|---|\n| A9 | BUY | EX-ZZZ | 3 |'
CASES = [  # (name, trades text, failures text, must_pass)
    ('good ticket passes', GOOD, FIX_FLAGS, True),
    ('missing RED-FLAGS line fails', GOOD.replace('RED-FLAGS A9:', 'NOTES A9:'), FIX_FLAGS, False),
    ('missing a pre-buy flag fails', GOOD.replace(' · ' + A9, ''), FIX_FLAGS, False),
    ('BLOCK hit fails', GOOD.replace(R01, 'RF-01 hit'), FIX_FLAGS, False),
    ('BLOCK n/a fails', GOOD.replace(R01, 'RF-01 n/a (not relevant)'), FIX_FLAGS, False),
    ('BLOCK bare clear fails', GOOD.replace(R01, 'RF-01 clear'), FIX_FLAGS, False),
    ('"clearly hit" fails', GOOD.replace(R01, 'RF-01 clearly hit'), FIX_FLAGS, False),
    ('ANSWER bare hit fails', GOOD.replace(A9, 'RF-10 hit'), FIX_FLAGS, False),
    ('ANSWER "clearly hit" fails', GOOD.replace(A9, 'RF-10 clearly hit'), FIX_FLAGS, False),
    ('ANSWER hit then dated wait passes', GOOD.replace(A9, 'RF-10 hit, wait 2026-05-04 (after the quarterly print)'), FIX_FLAGS, True),
    ('ANSWER undated wait fails', GOOD.replace(A9, 'RF-10 wait (later)'), FIX_FLAGS, False),
    ('ANSWER answered without a number or source fails', GOOD.replace(A9, 'RF-10 answered (fine)'), FIX_FLAGS, False),
    ('ANSWER n/a without a reason fails', GOOD.replace(A9, 'RF-10 n/a'), FIX_FLAGS, False),
    ('a dot-separator inside the answer is fine', GOOD.replace('buy; LEDGER', 'buy · see LEDGER'), FIX_FLAGS, True),
    ('a bullet-prefixed line is read', GOOD.replace('RED-FLAGS A9:', '- RED-FLAGS A9:'), FIX_FLAGS, True),
    ('SELL with no post-mortem row fails', GOOD.replace('EX-QQQ (4 sh)', 'EX-QQX'), FIX_FLAGS, False),
    ('SELL with only an older row fails', GOOD, FIX_FLAGS.replace('sold 2026-04-21', 'sold 2026-04-02'), False),
    ('TRIM is a sell', GOOD.replace('| S9 | SELL ALL | EX-QQQ (4 sh) |', '| S9 | TRIM | EX-QQX |'), FIX_FLAGS, False),
    ('log row citing a missing flag fails', GOOD, FIX_FLAGS.replace('| RF-01, RF-10 |', '| RF-01, RF-77 |'), False),
    ('log row with no flag and no none() fails', GOOD, FIX_FLAGS.replace('none (an allocation rule, not a flag)', 'nothing'), False),
    ('flag with no dated case fails', GOOD, FIX_FLAGS.replace('EX-CCC 2026-02-10', 'EX-CCC'), False),
    ('a flag cited twice with no gate fails', GOOD, FIX_FLAGS.replace('every buy reads its screen row first since 2026-03-11', '—'), False),
    ('a record with no ADOPTED line fails', GOOD, FIX_FLAGS.replace('ADOPTED: 2026-04-01\n', ''), False),
    ('a reused ID in an older section does not cover a new BUY', GOOD.replace('RED-FLAGS A9:', 'NOTES A9:') + '\n## old 2026-04-22\n| Line | Side | Ticker | Shares |\n|---|---|---|---|\n| A9 | BUY | EX-OLDX | 1 |\nRED-FLAGS A9: RF-01 clear (x 2026-01-01) · RF-10 clear\n', FIX_FLAGS, False),
    ('an undated section is held to the rule', 'Notes\n' + T1 + '\n', FIX_FLAGS, False),
    ('a two-date heading uses the newer date', GOOD.replace('2026-04-21 — test', '2026-03-01 → reissued 2026-04-21').replace('RED-FLAGS A9:', 'NOTES A9:'), FIX_FLAGS, False),
    ('a dated comment in a code fence does not reset the date', GOOD.replace('| Line | Side', '```\n# 2026-01-01\n```\n| Line | Side', 1).replace('RED-FLAGS A9:', 'NOTES A9:'), FIX_FLAGS, False),
    ('side verb in a later column is found', GOOD.replace(T1, '| Line | Account | Side | Ticker | Shares |\n|---|---|---|---|---|\n| A9 | EX-ACCT | PURCHASE | EX-ZZZ | 3 |').replace('RED-FLAGS A9:', 'NOTES A9:'), FIX_FLAGS, False),
    ('a table with no side column fails closed', GOOD.replace(T1, '| Line | Ticker | Shares |\n|---|---|---|\n| A9 | EX-ZZZ | 3 |'), FIX_FLAGS, False),
    ('a struck row needs no line', GOOD.replace('| A9 | BUY | EX-ZZZ | 3 |', '| ~~A9~~ | ~~BUY~~ | ~~EX-ZZZ~~ | ~~3~~ |').replace('RED-FLAGS A9:', 'NOTES A9:'), FIX_FLAGS, True),
    ('a Name/Qty table with no side column fails closed', GOOD.replace(T1, '| Line | Name | Qty |\n|---|---|---|\n| A9 | EX-ZZZ | 3 |'), FIX_FLAGS, False),
    ('an undated list above the old ledger is held to the rule', '## New list (undated)\n| Line | Side | Ticker | Shares |\n|---|---|---|---|\n| B1 | BUY | EX-NEW | 2 |\n\n# === TRADE LIST === 2026-03-01 — old\n| Line | Side | Ticker | Shares |\n|---|---|---|---|\n| A1 | BUY | EX-OLD | 1 |\n', FIX_FLAGS, False),
    ('an undated subsection inside an old list stays exempt', '# === TRADE LIST === 2026-03-01 — old\n## sub (undated)\n| Line | Side | Ticker | Shares |\n|---|---|---|---|\n| A1 | BUY | EX-OLD | 1 |\n', FIX_FLAGS, True),
    ('pre-adoption BUY needs no line', GOOD.replace('RED-FLAGS A9:', 'NOTES A9:').replace('2026-04-21 — test', '2026-03-19 — test').replace('sold 2026-04-21', 'sold 2026-03-19'), FIX_FLAGS, True),
]
# The three broken checkers: each must leave at least one case wrong.
MUTANTS = [('BLOCK hits ignored', {'_skip_block': True}), ('prefix-matched dispositions', {'_prefix': True}),
           ('lines keyed by ID only', {'_id_only': True})]


def fixture_cases():
    """The on-disk fixture ledgers (fixtures/<name>/LEDGER/) and the shipped templates, with what each must give."""
    out = []
    fx = HERE.parent / 'fixtures'
    for name, must in (('ledger_good', True), ('ledger_bad', False)):
        d = fx / name / 'LEDGER'
        if (d / 'failures.md').exists():
            out.append((f'fixture {name}', (d / 'trades.md').read_text(), (d / 'failures.md').read_text(), must))
    tpl = HERE.parents[3] / 'LEDGER'  # public/LEDGER: the templates this module checks
    if (tpl / 'failures.template.md').exists():
        out.append(('the shipped trades and failures templates pass', (tpl / 'trades.template.md').read_text(),
                    (tpl / 'failures.template.md').read_text(), True))
    return out


def universe_errors():
    """Every ticker the fixtures name is in the declared universe (fixtures/universe.json), and every one is EX-."""
    p = HERE.parent / 'fixtures' / 'universe.json'
    if not p.exists():
        return []
    uni = set(json.loads(p.read_text())['instruments'])
    errs = [f'universe name {u} is not an EX- name' for u in uni if not u.startswith('EX-')]
    texts = [c[1] + c[2] for c in CASES + fixture_cases()]
    for t in texts:
        for tk in set(re.findall(r'\bEX-[A-Z0-9]+\b', t)):
            if tk not in uni:
                errs.append(f'{tk} is named in a fixture but is not in fixtures/universe.json')
    return sorted(set(errs))


def selftest():
    def run(kw):
        return [(name, (not check_texts(tfl, t09, **kw)) == must) for name, t09, tfl, must in CASES + fixture_cases()]
    res = run({})
    bad = [n for n, ok in res if not ok]
    for n, ok in res:
        print(('  ok   ' if ok else '  FAIL ') + n)
    ue = universe_errors()
    for e in ue:
        print('  FAIL ' + e)
    caught = []
    for mname, kw in MUTANTS:
        c = any(not ok for _, ok in run(kw))
        caught.append(c)
        print(f'  mutant "{mname}": {"caught" if c else "NOT CAUGHT"}')
    print(f'selftest: {len(res) - len(bad)}/{len(res)} cases; universe {"ok" if not ue else "FAIL"}; '
          f'broken checkers caught {sum(caught)}/{len(MUTANTS)}')
    return 0 if not bad and not ue and all(caught) else 1


def main(a):
    if '--selftest' in a:
        return selftest()
    def opt(k, default=None):
        return a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else default
    root = Path(opt('--root', '.'))
    fp = Path(opt('--failures', root / 'LEDGER' / 'failures.md'))
    tp = Path(opt('--trades', root / 'LEDGER' / 'trades.md'))
    for p in (fp, tp):
        if not p.is_file():
            print(f'repeat_failure: {p} not found (copy LEDGER/failures.template.md and LEDGER/trades.template.md)')
            return 2
    errs = check(fp, tp)
    for e in errs:
        print('RED-FLAGS: ' + e)
    print(f'repeat_failure: {"FAIL" if errs else "ok"} ({len(errs)} problem(s))')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
