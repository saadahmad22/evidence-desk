#!/usr/bin/env python3
"""scripts/quickstart.py: the quick onboarding and the upgrade to standard, with no model (DESIGN.md §1.6 and §6.1 row 13e,
design/profiles.md §7-§8). `/onboard quick` asks the same questions and calls this script, so the two cannot drift.

  quickstart.py --fork DIR                          ask the ten questions in the terminal, write the desk, check it
  quickstart.py --fork DIR --keep [FIELD VALUE ...]  save each answer as it is given, and print what is still to ask (always last on the line)
  quickstart.py --fork DIR --answers FILE.json      write the desk from a file of answers (FIELDS below; the draft is one)
  quickstart.py --fork DIR --upgrade standard --date YYYY-MM-DD    quick to standard: no answer is rewritten
  quickstart.py --fork DIR --self-test FILE         read the self-test's output, write its SELF-TEST line into OPERATOR.md, and print it
  quickstart.py --selftest [--mutant NAME]          with no --mutant, each of OWN_MUTANTS is run too and must be caught

It writes modules.lock.json, INPUTS/{portfolio,standard,sources}.md, OPERATOR.md, LEDGER/{run_log,watchlist,screen_ledger}.md,
RUNNERS/routines.json and .leak-patterns, and removes .gitignore's template-only block. It commits and pushes nothing.
Every field it did not ask is `TBD — not asked (quick profile <date>); asked on upgrade`, or `<value> (template default,
accepted <date>, quick profile)`; none is filled by inference, and none reads `none`, which is an answer. It refuses, writing
nothing: a repository not stated private, an existing desk (a re-run never overwrites), a commit email that is not the no-reply
form, a set the S job cannot run, an identifying name no leak pattern can be made of, and any answer it cannot read.
Interrupted, it is run again: each file is written whole or not at all, modules.lock.json last, so a desk with no lock is
unfinished. Before that, the answers themselves: each is saved as it is given in a draft beside the fork, never inside it (it holds
positions; `--draft FILE` puts it elsewhere), so a setup that stops asks only what is missing, and the draft goes once the desk is
written. A share count or an as-of date the operator does not know is `?`, written TBD: the ticker is screened all the same. With no private copy yet
every other answer is still taken, and only the write waits. `.quickstart.part` holds the sha256 of what this script wrote until then: a file that is not its own is never replaced. One left
beside a lock (killed between the two) says nothing any more, and the next run removes it. OPERATOR.md's TODAY and SELF-TEST lines are this
script's: no model and no operator edits them. INVESTMENT CASE is written `required`, the stricter setting: setup_check.py accepts no
not-asked form for it, and the upgrade asks it.
"""
import builtins
import contextlib
import datetime as dt
import functools
import hashlib
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import zoneinfo
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import run_s  # noqa: E402
import setup_check  # noqa: E402

MUTANT = None
OWN_MUTANTS = ('lock_first', 'plain_write', 'no_journal', 'foreign_replaced', 'identity_last', 'ascii_names', 'silent_drop', 'number_kept', 'handle_word', 'name_word', 'none_for_unasked',
               'one_date', 'note_twice', 'profile_unchecked', 'answers_open', 'engine_unsaid', 'part_left', 'questions_first', 'today_kept',
               'selftest_unsaid', 'selftest_claimed', 'selftest_old', 'board_any_text', 'board_status_word', 'future_holding', 'any_digit', 'any_zone',
               'any_cron', 'upstream_asked', 'ticker_newline', 'control_chars', 'short_pattern', 'type_unchecked', 'header_unchecked',
               'draft_unsaved', 'draft_unread', 'draft_inside', 'draft_stays', 'draft_open', 'draft_today', 'about_ends', 'about_taken', 'date_ends', 'date_hidden', 'account_mark',
               'private_ends', 'private_unsaid')
LOCK, PART = 'modules.lock.json', '.quickstart.part'
SET_UP = f'this desk is already set up ({LOCK}): nothing is overwritten. To move up: --upgrade standard --date YYYY-MM-DD'
STOP = None                                     # the selftest's kill switch: the write step at which the run dies
FIELDS = ('profile', 'commit_name', 'commit_email', 'repo_url', 'repo_private', 'timezone', 'today', 'goals', 'private', 'holdings',
          'set', 'funds', 'sec_user_agent_set', 's_schedule', 'engine', 'leak_names')
OPTIONAL = {'goals', 'private'}
# answers that pass check_answers, so that one real answer can be checked before the others are known
NEUTRAL = {'profile': 'quick', 'commit_name': 'Neutral Name', 'commit_email': 'neutral@users.noreply.github.com', 'repo_url': 'https://neutral',
           'repo_private': True, 'timezone': 'UTC', 'today': '9999-12-31', 'holdings': 'none', 'set': None, 'funds': [],
           'sec_user_agent_set': False, 's_schedule': 'manual', 'engine': None, 'leak_names': []}
NO_COPY = ('there is no private copy yet, and positions never go into a public repo. Two steps make one (SETUP.md §1): '
           '1. create an empty PRIVATE repository on the code host (no README, no licence; a fork of a public repository is public); '
           '2. in this folder, `git remote set-url origin <its URL>`, then `git push -u origin main`. '
           '`gh repo view "$(git remote get-url origin)" --json isPrivate -q .isPrivate` must then print true')
EXACT = r'[0-9]+(\.[0-9]+)?'
ENGINES = (None, 'claude-code-plan', 'claude-code-key', 'messages-api')
TICKER = re.compile(r'[A-Z0-9][A-Z0-9.-]*')       # used with fullmatch: `$` would let a last newline through
# a certifying board's field that says there is none, or that the operator does not know: matched at its start, in one spelling
NO_BOARD = re.compile(r"(?:(?:i|i'm|im|i am|we)\s+)?(?:(?:am|are)\s+)?(?:no|not|none|nope|nil|null|nothing|nobody|never|n\s*[./]\s*a|na|tbd|tbc|tba|"
                      r"unknown|unsure|uncertain|unclear|don'?t|do not|dunno|idk|can'?t|cannot|yes|maybe|skip|blank|"
                      r"pending|awaiting|to be|to follow|later|ask(?:ing)?|check(?:ing)?|will|self|myself|the fund|it)(?![^\W_])")
# what a fact sheet says of the fund itself, and what it takes to be a body's name beside those words
STATED = re.compile(r"\b(?:shari['’]?a(?:h)?|shariyah|halal|islamic|compliant|compliance|certified|certification|certificate|prospectus|fact ?sheet)\b")
BODY = re.compile(r'\b(?:boards?|councils?|committees?|advis[a-z]*|scholars?|bureaux?|authority|institute|academy|consult[a-z]*|review|'
                  r'services|group|llc|ltd|inc|sheikh|shaykh|mufti|dr)\b')
# the answers' JSON types
TYPES = {**dict.fromkeys(('profile', 'commit_name', 'commit_email', 'repo_url', 'timezone', 'today', 'holdings', 's_schedule'), str),
         **dict.fromkeys(('set', 'engine', 'goals', 'private'), (str, type(None))), **dict.fromkeys(('funds', 'leak_names'), list),
         **dict.fromkeys(('repo_private', 'sec_user_agent_set'), bool)}
CRON_NAMES = ((), (), (), ('jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'),
              ('sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'))
CRON_RANGES = ((0, 59), (0, 23), (1, 31), (1, 12), (0, 6))
RESULT = re.compile(r'(?m)^RESULT: \d+ passed, \d+ failed, \d+ skipped')
MARK = '# --- template-only ignores ---'
END = '# --- end ---'


class Refuse(Exception):
    pass


def profile(name):
    return json.loads((ROOT / f'profiles/{name}.json').read_text(encoding='utf-8'))


def modules():
    """{id: (version, capabilities)} of every central module manifest."""
    out = {}
    for f in ROOT.glob('modules/*/*/manifest.json'):
        m = json.loads(f.read_text(encoding='utf-8'))
        out[m['id']] = (m['version'], set((m.get('requires') or {}).get('capabilities') or []))
    return out


def na(today):
    return f'TBD — not asked (quick profile {today}); asked on upgrade'


def asked(value, today):
    """An optional answer: '' was asked and passed over, None was never put."""
    return value or (f'TBD — asked at quick setup {today}, no answer given' if value == '' else na(today))


def one_line(s):
    return isinstance(s, str) and len(s.splitlines()) <= 1


NOT_RUN_WHY = ('no output of scripts/harness-selftest.sh was found', 'its output has no RESULT: line, so it has not finished or was stopped',
               'its output is older than the upgrade')


def not_run(why):
    return f'- SELF-TEST: NOT RUN — {why}'


def selftest_line(fork, log):
    """OPERATOR.md's line for the self-test, from its output file: the last RESULT: line, or NOT RUN and why. Output older than the upgrade
    tested the desk before it."""
    log, lock = Path(log), Path(fork) / LOCK
    if not log.is_file():
        return not_run(NOT_RUN_WHY[0])
    ran = RESULT.findall(log.read_text(encoding='utf-8', errors='replace'))
    if not ran:
        return '- SELF-TEST: passed' if MUTANT == 'selftest_claimed' else not_run(NOT_RUN_WHY[1])
    if lock.is_file() and 'upgraded_from' in lock.read_text(encoding='utf-8') and log.stat().st_mtime < lock.stat().st_mtime and MUTANT != 'selftest_old':
        return not_run(NOT_RUN_WHY[2])
    return f'- SELF-TEST: {ran[-1]}'


def record_selftest(fork, log):
    """Write that line in place of the one there. -> the line"""
    p = Path(fork) / 'OPERATOR.md'
    if not p.is_file():
        raise Refuse(f'{p}: no desk here yet; the setup writes it')
    line = selftest_line(fork, log)
    put(p, with_selftest(p.read_text(encoding='utf-8'), line))
    return line


def with_selftest(ops, line):
    """OPERATOR.md with this one SELF-TEST line: in place of the old one, or, on a desk that has none, after PROFILE."""
    old = r'(?m)^- SELF-TEST:.*$'
    return re.sub(old, lambda m: line, ops, count=1) if re.search(old, ops) else \
        re.sub(r'(?m)^- PROFILE:.*$', lambda m: f'{m.group(0)}\n{line}', ops, count=1)


def dflt(value, today):
    return f'{value} (template default, accepted {today}, quick profile)'


def parse_holdings(text):
    """'none' or lines `ticker,shares,account,as-of date` -> [(ticker, shares, account, as_of)]. A header line is skipped; `?` -> TBD."""
    if (text or '').strip().lower() in ('none', 'none yet'):
        return []
    out = []
    for n, ln in enumerate((text or '').splitlines(), 1):
        c = [x.strip() for x in ln.split(',')]
        if not ln.strip() or c[0].lower() == 'ticker':
            continue
        number = r'\d+(\.\d+)?' if MUTANT == 'any_digit' else EXACT       # \d is a digit of any script
        if len(c) == 4 and c[1] == '?' and MUTANT != 'about_ends':
            c[1], number = 'TBD', 'TBD'                                         # asked, and no exact number known
        elif len(c) == 4 and not TICKER.fullmatch(c[0]) and TICKER.fullmatch(c[0].upper()):
            raise Refuse(f'holdings line {n}: {c[0]!r} is not a ticker: capitals, digits, . and - (write {c[0].upper()})')
        elif len(c) == 4 and TICKER.fullmatch(c[0]) and not re.fullmatch(number, c[1]):
            raise Refuse(f'holdings line {n}: {c[1]!r} is not an exact share count. Ask once for the number on the statement; if there is none, '
                         f'write `?`: {c[0]} is screened all the same')
        if len(c) != 4 or not TICKER.fullmatch(c[0]) or not re.fullmatch(number, c[1]) or not c[2] or '|' in c[2]:
            raise Refuse(f'holdings line {n}: want `ticker,shares,account,YYYY-MM-DD`, got {ln!r}')
        c[2] = 'TBD' if c[2] == '?' and MUTANT != 'account_mark' else c[2]
        if c[3] == '?' and MUTANT != 'date_ends':
            c[3] = 'TBD'                                                        # asked, and not known: never today's date instead
        else:
            day(c[3], f'holdings line {n} as-of date (`?` when the operator does not know it)')
        out.append((c[0], c[1], c[2], c[3]))
    if not out:
        raise Refuse('holdings: no row read; write `none` if you have none yet')
    return out


def day(v, what):
    try:
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', v or ''):
            raise ValueError
        dt.date.fromisoformat(v)
    except ValueError:
        raise Refuse(f'{what}: {v!r} is not a YYYY-MM-DD date (a date is never inferred)')


def named_board(text):
    """Is this a board's name? No letter, a text that starts by saying no or not known, or one that only states compliance
    ("Shariah compliant", "halal", "see prospectus") with no word for a body, names none."""
    if MUTANT == 'board_any_text':
        return bool(text)
    s = unicodedata.normalize('NFKC', text or '').casefold()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Cf')                # a zero-width mark hides no word
    s = re.sub(r'[’‘ʼ′´`]', "'", s)
    s = re.sub(r'^[\W_]+', '', s)
    status = STATED.search(s) and not BODY.search(s) and MUTANT != 'board_status_word'
    return any(c.isalpha() for c in s) and not NO_BOARD.match(s) and not status


def ticker_ok(t):
    return isinstance(t, str) and bool((TICKER.match if MUTANT == 'ticker_newline' else TICKER.fullmatch)(t))


@functools.lru_cache(maxsize=None)
def zones():
    """The zones zoneinfo knows here, read once: each call walks the whole database."""
    return zoneinfo.available_timezones()


def cron_ok(text):
    """Five fields, one space apart, each a comma list of `*`, a value or a range, with an optional step."""
    fields = text.split(' ')
    if len(fields) != 5:
        return False
    for field, names, (low, high) in zip(fields, CRON_NAMES, CRON_RANGES):
        def value(v):
            if re.fullmatch(r'[0-9]{1,2}', v):
                return int(v)
            return names.index(v.lower()) + low if v.lower() in names else -1
        for part in field.split(','):
            span, slash, stride = part.partition('/')
            if slash and not (re.fullmatch(r'[0-9]{1,2}', stride) and int(stride) > 0):
                return False
            if span == '*':
                continue
            ends = [value(v) for v in span.split('-')]
            if len(ends) > 2 or not all(low <= v <= high for v in ends) or ends != sorted(ends):
                return False
    return True


def texts(v):
    """Every string inside an answer."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, dict)):
        for x in (v.values() if isinstance(v, dict) else v):
            yield from texts(x)


def check_answers(a):
    if not isinstance(a, dict):
        raise Refuse('answers: not a JSON object')
    unknown = sorted(set(a) - set(FIELDS))
    missing = sorted(set(FIELDS) - OPTIONAL - set(a))
    if unknown or missing:
        raise Refuse(f'answers: unknown {unknown}, missing {missing}')
    wrong = sorted(k for k, v in a.items() if not isinstance(v, TYPES[k]))
    if wrong and MUTANT != 'type_unchecked':
        raise Refuse(f'answers: wrong JSON type for {wrong}')
    for k, v in a.items():
        ok = '\n' if k == 'holdings' else ''                                     # one line per holding
        if MUTANT != 'control_chars' and any(unicodedata.category(c) in ('Cc', 'Cs', 'Zl', 'Zp') and c not in ok for x in texts(v) for c in x):
            raise Refuse(f'{k}: a control or line-separator character (a \\r, a form feed, U+2028 and the like): retype it as plain text')
    if a['profile'] != 'quick':
        raise Refuse('quickstart sets up the quick profile only; for standard or full run /onboard')
    if a['repo_private'] is not True and MUTANT != 'public_ok':
        raise Refuse('nothing is written: ' + NO_COPY)
    if not re.match(r'^[^@\s]+@users\.noreply\.github\.com$', a['commit_email'] or '') and MUTANT != 'email_free':
        raise Refuse('commit_email must be the no-reply form <handle>@users.noreply.github.com')
    for k in ('commit_name', 'repo_url', 'timezone'):
        if not one_line(a[k]) or not a[k].strip() or '<' in a[k]:
            raise Refuse(f'{k}: one non-empty line')
    for k in ('goals', 'private'):
        if a.get(k) is not None and (not one_line(a[k]) or '<' in a[k]):
            raise Refuse(f'{k}: one line')
    day(a['today'], 'today')
    if MUTANT != 'any_zone' and a['timezone'] not in zones():
        raise Refuse(f"timezone: {a['timezone']!r} is not a zone zoneinfo knows here (IANA, e.g. Europe/London)")
    if a['set'] is not None and a['set'] not in run_s.SET_VERSION and MUTANT != 'set_free':
        raise Refuse(f"set {a['set']!r}: the S job runs {sorted(run_s.SET_VERSION)} or none today; for another set run /onboard")
    if not isinstance(a['funds'], list) or not all(isinstance(f, dict) and ticker_ok(f.get('ticker')) for f in a['funds']):
        low = [f['ticker'] for f in a['funds'] if isinstance(f, dict) and isinstance(f.get('ticker'), str)
               and not ticker_ok(f['ticker']) and ticker_ok(f['ticker'].upper())] if isinstance(a['funds'], list) else []
        if low:
            raise Refuse(f'funds: {low[0]!r} is not a ticker: capitals, digits, . and - (write {low[0].upper()})')
        raise Refuse('funds: a list of {"ticker": .., "certifier": <named board, or null>}')
    for f in a['funds']:
        c = f.get('certifier')
        if c is not None and (not isinstance(c, str) or not c.strip() or '|' in c or '\n' in c or '<' in c):
            raise Refuse(f"funds: {f['ticker']}: certifier is a board's name, or null")
    if a['sec_user_agent_set'] not in (True, False):
        raise Refuse('sec_user_agent_set: true or false (the value itself is never written)')
    if a['s_schedule'] != 'manual' and not (re.match(r'^(\S+ ){4}\S+$', a['s_schedule']) if MUTANT == 'any_cron' else cron_ok(a['s_schedule'])):
        raise Refuse('s_schedule: "manual", or a five-field cron in UTC (minute hour day month weekday, each in range)')
    if a['engine'] not in ENGINES:
        raise Refuse(f'engine: one of {ENGINES}')
    if not isinstance(a['leak_names'], list) or not all(map(one_line, a['leak_names'])):
        raise Refuse('leak_names: a list of one-line strings')
    if any(map(setup_check.private_number, a['leak_names'])) and MUTANT != 'number_kept':
        raise Refuse('leak_names: one of these looks like an account number or a key, and this list is saved in the project: leave it out '
                     '(it is not repeated here). A broker, a handle or a balance is what the list is for')
    dropped = [x for x in identifying(a) if not ere(x)]
    if dropped and MUTANT != 'silent_drop':
        raise Refuse(f'no leak pattern can be made of {dropped}: write each name with at least one letter or digit, or leave it out')
    short = [x for x in identifying(a) if shrunk_short(x)]
    if short and MUTANT != 'short_pattern':
        raise Refuse(f'the leak pattern made of {short} would be under 3 letters or digits and match nearly every file: '
                     'write the name out in full, or leave it out')
    rows = parse_holdings(a['holdings'])
    late = [r[3] for r in rows if r[3] != 'TBD' and r[3] > a['today']]
    if late and MUTANT != 'future_holding':
        raise Refuse(f"holdings: as-of date {late[0]} is after today ({a['today']})")
    return rows


def ere(s):
    """A literal as an ERE that starts and ends on a letter or digit of any script (.leak-patterns' rule); None when nothing is left."""
    s = unicodedata.normalize('NFC', s)
    keep = [i for i, c in enumerate(s) if (c.isascii() or MUTANT != 'ascii_names') and c.isalnum()]
    return re.sub(r'([.^$*+?()\[\]{}|\\])', r'\\\1', s[keep[0]:keep[-1] + 1]) if keep else None


def shrunk_short(s):
    """Trimming to the pattern cut the name down to under 3 letters or digits (`C++` to `C`). A short name written whole (李明) stays."""
    pattern = ere(s)
    if not pattern:
        return False
    plain = re.sub(r'\\(.)', r'\1', pattern)
    return plain != unicodedata.normalize('NFC', s).strip() and sum(c.isalnum() for c in plain) < 3


def files_with(fork, word):
    """How many files of the project hold `word` as a word of its own, any case, in the text or the name: what leak-sweep.sh would stop a push for."""
    hit, n = re.compile(r'(?<![^\W_])' + re.escape(word) + r'(?![^\W_])', re.I), 0
    for f in Path(fork).rglob('*'):
        rel = f.relative_to(fork)
        if '.git' in rel.parts or rel.parts[0] in ('LEDGER', 'INPUTS', '.leak-patterns', 'OPERATOR.md', LOCK, PART) or rel.as_posix() == 'RUNNERS/routines.json' \
                or '.quickstart' in rel.name or not f.is_file() or f.is_symlink():      # what this setup writes, half done or whole
            continue
        body = f.read_bytes()
        n += bool(hit.search(rel.as_posix()) or b'\0' not in body[:8192] and hit.search(body.decode('utf-8', 'replace')))
    return n


def common(fork, k, v):
    """Refuse a commit name or a leak name that the project's own files use as a word: listed, it would block every push; dropped, nobody would know."""
    for x in (([v] if k == 'commit_name' else v) if fork is not None and MUTANT != 'name_word' else ()):
        word = re.sub(r'\\(.)', r'\1', ere(x) or '')
        n = files_with(fork, word) if word else 0
        if n:
            raise Refuse(f'{k}: {x!r} is a word that {n} file{"s" if n > 1 else ""} of this project use{"" if n > 1 else "s"}, so guarding it would block every push. Give a longer form '
                         + ('(first and last name, as in `git config user.name`)' if k == 'commit_name' else 'that only you would write, or leave it out if it does not identify you'))


def handle_of(a):
    return a['commit_email'].split('@')[0].split('+')[-1]


def identifying(a, fork=None):
    """What the operator gave that names them: the commit name, the handle, and the leak names. A handle that is only a number
    (00112233@users.noreply.github.com) is listed as the whole address: alone it reads as an account number, and setup_check.py refuses that. So is one that is a word the
    project's own files use ("neutral", "mark"): alone it would block every push."""
    handle = handle_of(a)
    whole = setup_check.private_number(handle) or fork is not None and MUTANT != 'handle_word' and files_with(fork, handle)
    return [a['commit_name'], a['commit_email'] if whole else handle, *a['leak_names']]


# question 6, one sentence a set: what is compared with what, and whether a price list is needed
SET_SAID = {'dic-screen': "compares a company's debt and interest-earning money with its stock-market value, so it needs your own "
                          'price list (INPUTS/prices.csv).',
            'dic-screen-plain': "is the template's reading, not DIC's: it compares the same debt (rent not counted) and interest-earning "
                                'money with the stock-market value at the last close only. A jump in the price can hide high debt; the report warns of it. '
                                'It needs your own price list too.',
            'derayah-opportunistic': "is one public Saudi equity fund's screen: it compares a company's debt, every lease included, and its cash "
                                     "and interest-earning money with its total assets from its latest audited annual report, so it needs no price list."}


def lock_entries(a, stated):
    mods, out = modules(), []
    sid = a['set'] or 'dic-screen'
    cat = setup_check.Catalogue(ROOT / 'criteria/sets')
    ver = run_s.SET_VERSION.get(sid, '0.1.0')
    out.append({'id': f'criteria.{sid}', 'version': ver, 'digest': cat.digest(sid, ver), 'granted': {}})
    for m in profile('quick')['modules']:
        v, caps = mods[m['id']]
        if caps <= stated:
            out.append({'id': m['id'], 'version': v, 'granted': {c: 'stated:run' for c in sorted(caps)}})
        elif not m.get('optional'):
            raise Refuse(f"{m['id']} needs {sorted(caps - stated)}, which the run host does not state")
    return out


def stated_caps(a):
    caps = list(profile('quick')['requires']['capabilities'])
    if a['engine']:
        caps.append('chat')
    return caps


@functools.lru_cache(maxsize=None)
def composed(head, sid, ver):
    """INPUTS/standard.md: the header, then the set as criteria/render.py prints it."""
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'standard.md'
        f.write_text(head, encoding='utf-8')
        r = subprocess.run([sys.executable, '-B', str(ROOT / 'criteria/render.py'), '--into', str(f),
                            str(ROOT / 'criteria/sets' / sid / ver)], capture_output=True, text=True)
        if r.returncode != 0:
            raise Refuse(f'criteria/render.py could not compose the standard: {r.stdout[-200:]}{r.stderr[-200:]}')
        return f.read_text(encoding='utf-8')


def standard_md(a):
    sid = a['set'] or 'dic-screen'
    ver = run_s.SET_VERSION.get(sid, '0.1.0')
    mark = '' if a['set'] or MUTANT == 'silent_default' else f' ({setup_check.FALLBACK})'
    unasked = 'OVERLAYS: none' if MUTANT == 'none_for_unasked' else f'Ethical overlay sets: {na(a["today"])}'
    return composed(f'# === STANDARD === the screen this desk applies (written at quick setup, {a["today"]})\n\nSETS: {sid}@{ver}{mark}\n'
                    f'{unasked}\n', sid, ver)


def header(as_of, count, accounts, example=None):
    """the header lines of a portfolio file, under the labels INPUTS/portfolio.example.md gives them (one source for the format)"""
    if example is None:
        example = (ROOT / 'INPUTS/portfolio.example.md').read_text(encoding='utf-8')
    fenced = example.split('```')[1::2]
    if MUTANT == 'header_unchecked':
        fenced = fenced[:1]
    block = next((b for b in fenced if re.search(r'(?m)^AS_OF:', b)), fenced[0] if MUTANT == 'header_unchecked' and fenced else None)
    if block is None:
        raise Refuse('INPUTS/portfolio.example.md: no fenced block holds AS_OF, so the header format cannot be read')
    known = {'AS_OF': as_of, 'HOLDINGS': count, 'ACCOUNTS': accounts}
    found = re.findall(r'(?m)^([A-Z][A-Z_ ]*):', block)
    lacking = [x for x in known if x not in found]
    if lacking and MUTANT != 'header_unchecked':
        raise Refuse(f'INPUTS/portfolio.example.md: its header block lacks {", ".join(lacking)}')
    labels = [x for x in found if not x.endswith(' BASIS')]                    # a column of the table says it
    return [f'{x + ":":<14}' + known.get(x, 'TBD — next harvest') for x in labels]


def portfolio_md(a, rows):
    t = a['today']
    dates = [r[3] for r in rows]
    as_of = 'TBD — no holdings yet' if not rows else 'TBD — not every date is known' if 'TBD' in dates and MUTANT != 'date_hidden' else min(dates)
    accounts = ' · '.join(sorted({r[2] for r in rows})) or 'TBD — no holdings yet'
    L = ['# === PORTFOLIO === operator-stated at quick setup', '', '```', *header(as_of, f'{len(rows)} rows', accounts), '```', '',
         '| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve | As of |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for i, (tk, sh, ac, day_) in enumerate(rows, 1):
        L.append(f'| {i} | {tk} | — | {ac} | {sh} | TBD | TBD | TBD | TBD | TBD | TBD | {as_of if MUTANT == "one_date" else day_} |')
    unknown = [r[0] for r in rows if r[1] == 'TBD']
    if unknown:
        L += ['', f'Shares TBD ({", ".join(unknown)}): asked at quick setup {t}, no exact number given.']
    undated = [r[0] for r in rows if r[3] == 'TBD']
    if undated:
        L += ['', f'As of TBD ({", ".join(undated)}): asked at quick setup {t}, the date is not known.']
    L += ['', '## Constraints', na(t), '', '### Standing policy (operator-set, not run-derived)',
          f'- Max single effective position (after look-through): {na(t)}', f'- Max sector or factor share: {na(t)}',
          f'- Placement rules: {na(t)}', f'- Decided in advance for a large drawdown: {na(t)}',
          f'- INVESTMENT CASE: {dflt("required", t)}']
    return '\n'.join(L) + '\n'


def operator_md(a):
    t = a['today']
    unasked = 'none' if MUTANT == 'none_for_unasked' else na(t)
    ua = f'set on the S job\'s host ({t}) — value not recorded here' if a['sec_user_agent_set'] else 'not set — the S job cannot run until it is'
    sections = [
        ('Environment (Group 0)', [f'- PROFILE: quick@{profile("quick")["version"]}', f'- TODAY: {t}',
                                   *([] if MUTANT == 'selftest_unsaid' else [not_run(f'no result read since the quick setup of {t}')]),
                                   f'- timezone: {a["timezone"]} · egress: {na(t)}',
                                   f'- stated: run {", ".join(stated_caps(a))}',
                                   f'- s_schedule: {a["s_schedule"]} · reading engine: {a["engine"] or "none"}']),
        ('Goals (Group A, q.2a)', [f'- GOALS: {asked(a.get("goals"), t)}', f'- PRIVATE: {asked(a.get("private"), t)}']),
        ('Philosophy (Group G)', [na(t)]), ('Review (q.28)', [na(t)]),
        ('Notification', [f'- {dflt("s-report on github-issue, summary", t)}']),
        ('Cadence (Group H)', [f'- see `RUNNERS/routines.json` · operator timezone: {a["timezone"]}']),
        ('Tooling (Group I)', [f'- BROWSER: {unasked}', f'- BULK PLATFORM: {unasked}', f'- SEC_USER_AGENT: {ua}']),
        ('Standing constraints', ['Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy.']),
        ('Open — dated, owned by the operator', [f'- {t} — run the leak sweep to CLEAN (`scripts/leak-sweep.sh`), then the first push.',
                                                 f'- {t} — not asked at quick setup: {", ".join(profile("quick")["onboarding"]["not_asked"])}.']),
        ('Desk tasks — not the operator\'s', ['(none)'])]
    out = ['# OPERATOR.md — written at quick setup (scripts/quickstart.py)', '']
    for h, body in sections:
        out += [f'## {h}', *body, '']
    return '\n'.join(out)


def ledger(a, rows):
    t = a['today']
    head = lambda n: (ROOT / f'LEDGER/{n}.template.md').read_text(encoding='utf-8')
    log = head('run_log')
    log = log[:log.index('|---')] + '|---|---|---|---|---|---|---|---|\n'
    watch = ('# === WATCHLIST === candidates, and what would make each a buy\n**Lane 2.** Written by D.\n\n'
             '| Ticker | Thesis | Screen | Trigger that makes it a buy | Added |\n|---|---|---|---|---|\n\n'
             f'No watched names: {na(t)}\n\n## Rejected, with reasons\n| Ticker | Why rejected | Revisit if |\n|---|---|---|\n\n'
             '## Already owned through funds — not candidates\n')
    sid = a['set'] or 'dic-screen'
    screen = ['# === SCREEN LEDGER === one verdict per instrument', '**Lane 2 — changes here go through a pull request.**', '',
              f'Standard: `INPUTS/standard.md` {t}. Sets: {sid}@{run_s.SET_VERSION.get(sid, "0.1.0")}. Policy: single.', '',
              '| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |', '|---|---|---|---|---|---|---|---|---|']
    funds = {f['ticker']: f.get('certifier') for f in a['funds']}
    for tk in dict.fromkeys([r[0] for r in rows] + list(funds)):
        board = funds.get(tk)
        board = board if board and named_board(board) else None
        if board or (tk in funds and MUTANT == 'uncertified_pass'):
            screen.append(f'| {tk} | TBD | PASS-CERTIFIED | — | — | — | certified by {board} (operator-stated); not re-derived | {t} (onboard) | — |')
        else:
            why = 'no named certifying board' if tk in funds else 'not yet screened'
            screen.append(f'| {tk} | TBD | UNRATED | — | — | — | {why} | {t} (onboard) | — |')
    return {'LEDGER/run_log.md': log, 'LEDGER/watchlist.md': watch, 'LEDGER/screen_ledger.md': '\n'.join(screen) + '\n'}


def routines(a, fork):
    r = json.loads((ROOT / 'RUNNERS/routines.example.json').read_text(encoding='utf-8'))
    r['desk_name'] = ' '.join(w.capitalize() for w in re.split(r'[-_ ]+', Path(fork).resolve().name) if w)
    r['source'] = a['repo_url']
    r['operator_timezone'] = a['timezone']
    r['platform'] = 'none' if a['s_schedule'] == 'manual' else f"GitHub Actions, the S job only, cron {a['s_schedule']} UTC"
    r['model'] = r['environment_id'] = na(a['today'])
    r['routines'] = []
    return json.dumps(r, indent=1, ensure_ascii=False) + '\n'


def leak_patterns(a, rows, fork=None):
    ticks = list(dict.fromkeys([r[0] for r in rows] + [f['ticker'] for f in a['funds']]))
    # leak-sweep.sh refuses a line with a comma and a space (a list typed as one pattern): a name printed that way is written `,[ ]`
    names = [x.replace(', ', ',[ ]') for x in map(ere, identifying(a, fork)) if x]
    # a name with an accent is stored in one of two spellings (é, or e and its mark): both are listed
    names = list(dict.fromkeys(y for x in names for y in (x, unicodedata.normalize('NFD', x))))
    body = ['[scope]', 'private_fork: true', '[tickers]']
    if ticks and MUTANT != 'no_tickers':
        body.append('|'.join(ere(t) for t in ticks))
    body += ['[names]', '|'.join(names), '[exempt]']
    return '\n'.join(body) + '\n'


def unignore(text):
    """.gitignore without the template-only block; None when there is no block."""
    if MARK not in text:
        return None
    i = text.index(MARK)
    j = text.index(END, i) + len(END)
    return text[:i] + text[j:].lstrip('\n')


def build(fork, a):
    """{rel: text} of every file the quick setup writes. Writes nothing."""
    rows = check_answers(a)
    fork = Path(fork)
    for k in ('commit_name', 'leak_names'):
        common(fork, k, a[k])
    if (fork / LOCK).exists() and MUTANT != 'overwrite':
        raise Refuse(SET_UP)
    stated = set(stated_caps(a))
    lock = {'lock': 'modules.lock/1', 'profile': f'quick@{profile("quick")["version"]}', 'read': {'engine': a['engine']},
            'overrides': [], 'modules': lock_entries(a, stated)}
    src = (ROOT / 'INPUTS/sources.example.md').read_text(encoding='utf-8')
    files = {'INPUTS/portfolio.md': portfolio_md(a, rows), 'INPUTS/standard.md': standard_md(a),
             'INPUTS/sources.md': src.rstrip('\n') + f'\n\n{dflt("The shipped sources", a["today"])}\n',
             'OPERATOR.md': operator_md(a), 'RUNNERS/routines.json': routines(a, fork), '.leak-patterns': leak_patterns(a, rows, fork),
             **ledger(a, rows)}
    if MUTANT != 'no_lock':
        files['modules.lock.json'] = json.dumps(lock, indent=1) + '\n'
    gi = fork / '.gitignore'
    if gi.is_file():
        new = unignore(gi.read_text(encoding='utf-8'))
        if new is not None:
            files['.gitignore'] = new
    mine = journal(fork)
    foreign = [r for r, t in files.items() if r != '.gitignore' and (fork / r).exists() and (fork / r).read_bytes() != t.encode('utf-8')
               and sha((fork / r).read_bytes()) not in mine.get(r, [])]
    if foreign and MUTANT not in ('overwrite', 'foreign_replaced'):
        raise Refuse(f'{", ".join(foreign)}: already there, and not written by an interrupted run of this script: nothing is overwritten')
    return files


def sha(b):
    return hashlib.sha256(b).hexdigest()


def journal(fork):
    """{rel: [sha256]} of what an interrupted setup wrote here; {} when there is none."""
    try:
        j = json.loads((Path(fork) / PART).read_text(encoding='utf-8'))
        return j if isinstance(j, dict) else {}
    except (OSError, ValueError):
        return {}


def step():
    """The selftest's planted kill: the STOP-th step of a write raises, as a closed terminal would."""
    global STOP
    if STOP is not None:
        if STOP == 0:
            raise KeyboardInterrupt
        STOP -= 1


def put(p, text):
    """One file, whole or not at all: a temporary file beside it, then os.replace."""
    p.parent.mkdir(parents=True, exist_ok=True)
    b = text.encode('utf-8')
    if MUTANT == 'plain_write':
        p.write_bytes(b[:len(b) // 2])
        step()
        p.write_bytes(b)
        return
    tmp = p.with_name(f'.{p.name}.quickstart-tmp')
    with tmp.open('wb') as fh:
        fh.write(b)
        fh.flush()
        os.fsync(fh.fileno())
    if p.exists():
        shutil.copymode(p, tmp)
    step()
    os.replace(tmp, p)


def write(fork, files):
    """Every file, the lock last: a desk with no lock (or, in an upgrade, the old lock) is an unfinished one, and the same command run
    again finishes it."""
    fork = Path(fork)
    first = LOCK in files and not (fork / LOCK).exists() and MUTANT != 'no_journal'
    if first:
        j = journal(fork)
        put(fork / PART, json.dumps({r: sorted({*j.get(r, []), sha(files[r].encode('utf-8'))}) if r in files else j[r]
                                     for r in {**j, **files}}, indent=1) + '\n')
    for rel in sorted(files, key=lambda r: (r == LOCK) != (MUTANT == 'lock_first')):
        step()
        put(fork / rel, files[rel])
    step()
    if LOCK in files:
        (fork / PART).unlink(missing_ok=True)


def tidy(fork):
    """A lock means every file was written: a record of unfinished work beside it was left by a run killed between the two."""
    if (Path(fork) / LOCK).exists() and MUTANT != 'part_left':
        (Path(fork) / PART).unlink(missing_ok=True)


# ------------------------------------------------------------------ the draft: every answer kept, outside the fork, as it is given
def draft_path(fork, given=None):
    """Where the answers wait. They can hold positions: never in the fork, nor in another git checkout."""
    fork = Path(fork).resolve()
    if MUTANT == 'draft_inside':
        return fork / 'quickstart-answers.json'
    p = Path(given).resolve() if given else fork.parent / f'{fork.name}.quickstart-answers.json'
    if any((d == fork) or (d / '.git').exists() for d in p.parents):
        raise Refuse(f'the draft holds your answers and may hold positions, and {p.parent} is inside a git checkout: '
                     'add --draft FILE with a file in a folder that is not')
    return p


def load_draft(path):
    """The answers kept so far, each checked again. A draft from another day gives up its `today`: that is asked afresh."""
    if not path.exists() or MUTANT == 'draft_unread':
        return {}
    try:
        kept = json.loads(path.read_text(encoding='utf-8'))
    except ValueError as e:
        raise Refuse(f'the draft {path} cannot be read ({e}): correct it, or move it away to start again')
    if not isinstance(kept, dict):
        raise Refuse(f'the draft {path} is not a JSON object: correct it, or move it away to start again')
    a = {}
    for k, v in kept.items():
        take(a, k, v)
    zone = zoneinfo.ZoneInfo(a['timezone']) if 'timezone' in a else None
    written, now = (dt.datetime.fromtimestamp(x, zone).date() for x in (path.stat().st_mtime, dt.datetime.now().timestamp()))
    if written != now and MUTANT != 'draft_today':
        a.pop('today', None)
    return a


def save_draft(path, a):
    """Whole or not at all, readable by its owner only."""
    if MUTANT == 'draft_unsaved':
        return
    fd, tmp = tempfile.mkstemp(prefix=path.name, dir=path.parent)               # made 0600
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(json.dumps(a, ensure_ascii=False, indent=1) + '\n')
        if MUTANT == 'draft_open':
            os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def take(a, k, v, fork=None):
    """One answer into `a`, checked beside those already there. `repo_private: false` is an answer: only the write waits for the copy."""
    if k not in FIELDS:
        raise Refuse(f'{k}: no such answer; the fields are {", ".join(FIELDS)}')
    probe = {**NEUTRAL, **a, k: v}
    if probe['repo_private'] is False and MUTANT != 'private_ends':
        probe['repo_private'] = True
    check_answers(probe)
    if k in ('commit_name', 'leak_names'):
        common(fork, k, v)
    a[k] = v


def typed(k, text):
    """An answer from the command line: text where the field is text, else JSON."""
    kinds = TYPES.get(k, str)
    kinds = kinds if isinstance(kinds, tuple) else (kinds,)
    if type(None) in kinds and text.strip().lower() in (('null', 'none') if k in ('set', 'engine') else ('null',)):
        return None
    if str in kinds:
        return text
    try:
        return json.loads(text)
    except ValueError:
        raise Refuse(f'{k}: write it as JSON: ' + {'funds': '[{"ticker": "..", "certifier": null}]', 'leak_names': '["..", ".."]'}.get(k, 'true or false'))


def to_ask(a):
    """The fields still open; the private copy last, since every other answer can be taken without it."""
    copy = ('repo_url', 'repo_private')
    return [k for k in FIELDS if k not in OPTIONAL and k not in a and k not in copy] + [k for k in copy if k not in a or a[k] is False]


def keep(fork, path, pairs):
    """--keep: the answers given, saved one by one; then what is kept and what is left. -> exit code"""
    if (Path(fork) / LOCK).exists():
        raise Refuse(SET_UP)
    if len(pairs) % 2:
        raise Refuse('--keep takes FIELD VALUE pairs, a value with spaces in quotes, and stands last on the line')
    a, bad = load_draft(path), []
    for k, text in zip(pairs[::2], pairs[1::2]):
        try:
            take(a, k, typed(k, text), fork)
            save_draft(path, a)
        except Refuse as e:
            bad.append(f'not kept, ask again: {e}')
    print('\n'.join(bad + [f'kept in {path}: {", ".join(a) or "nothing yet"}']))
    left = to_ask(a)
    print(f'still to ask: {", ".join(left)}' if left else f'nothing is left to ask: python3 scripts/quickstart.py --fork . --answers {shlex.quote(str(path))}')
    if a.get('repo_private') is False and MUTANT != 'private_unsaid':
        print('take the other answers first; the write waits: ' + NO_COPY)
    return 1 if bad else 0


def setup(fork, a):
    """The quick setup: the files built and checked, the commit identity, then the files. -> (files, is it a git checkout)"""
    files = build(fork, a)
    git = MUTANT != 'identity_last' and set_identity(fork, a)
    write(fork, files)
    return files, git or (MUTANT == 'identity_last' and set_identity(fork, a))


def upgrade(fork, to, today):
    """quick -> standard: the lock's profile line and the new modules, the routine definitions, one § Open line. No answered line
    is rewritten. -> (files, questions still to ask, modules waiting on a capability, ledger files still to scaffold)"""
    day(today, '--date')
    if to != 'standard':
        raise Refuse('the upgrade this script makes is quick to standard; for full run /onboard --profile full')
    fork = Path(fork)
    try:
        lock = json.loads((fork / 'modules.lock.json').read_text(encoding='utf-8'))
        ops = (fork / 'OPERATOR.md').read_text(encoding='utf-8')
        rt = json.loads((fork / 'RUNNERS/routines.json').read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise Refuse(f'not a readable desk ({type(e).__name__}); run the quick setup first')
    old = str(lock.get('profile') or '')
    if not old.startswith('quick@'):
        raise Refuse(f'modules.lock.json profile is {lock.get("profile")!r}, not quick: nothing to upgrade from')
    new, q = profile('standard'), profile('quick')['onboarding']
    moved = f'- PROFILE: standard@{new["version"]}'                # there already when an upgrade was interrupted after OPERATOR.md
    if f'- PROFILE: {old}' not in ops and moved not in ops and MUTANT != 'profile_unchecked':
        raise Refuse(f'OPERATOR.md has no `- PROFILE: {old}` line: put it back under § Environment, then run this again')
    stated = set(re.findall(r'[a-z_]+', (setup_check.line(ops, '- stated') or '').replace('run', '', 1)))
    mods, have, waiting = modules(), {e['id'] for e in lock['modules']}, {}
    for m in new['modules']:
        if m['id'] in have:
            continue
        v, caps = mods[m['id']]
        if caps <= stated:
            lock['modules'].append({'id': m['id'], 'version': v, 'granted': {c: 'stated:run' for c in sorted(caps)}})
        else:
            waiting[m['id']] = sorted(caps - stated)
    lock['profile'] = f'standard@{new["version"]}'
    lock['overrides'] = list(lock.get('overrides') or []) + [{'upgraded_from': old, 'on': today}]
    if MUTANT == 'upgrade_drops_set':
        lock['modules'] = [e for e in lock['modules'] if not e['id'].startswith('criteria.')]
    # the questions: what the quick setup never asked or only defaulted, in the new profile's ask list
    ask = [x for x in new['onboarding']['ask'] if x in q['not_asked'] + q['accept_defaults']]
    if MUTANT == 'upgrade_asks_nothing':
        ask = []
    ops2 = ops.replace(f'- PROFILE: {old}', f'- PROFILE: {lock["profile"]}', 1)
    if MUTANT != 'today_kept':
        ops2 = re.sub(r'(?m)^- TODAY: (?:.*quick setup )?(\d{4}-\d{2}-\d{2}).*$', lambda m: f'- TODAY: {today} (the upgrade; quick setup {m.group(1)})', ops2, count=1)
    ops2 = with_selftest(ops2, not_run(f'no result read since the upgrade of {today}'))
    note = f'- {today} — upgraded from {old} to {lock["profile"]}. Still to ask: {", ".join(ask)}; and every line marked TBD.\n'
    if f'upgraded from {old} to {lock["profile"]}' not in ops2 or MUTANT == 'note_twice':
        if not re.search(r'(?m)^## Open —.*\n', ops2):
            ops2 = ops2.rstrip('\n') + '\n\n## Open — dated, owned by the operator\n'
        ops2 = re.sub(r'(?m)^(## Open —.*\n)', lambda m: m.group(1) + note, ops2, count=1)
    files = {'modules.lock.json': json.dumps(lock, indent=1) + '\n', 'OPERATOR.md': ops2}
    if not rt.get('routines'):
        ex = json.loads((ROOT / 'RUNNERS/routines.example.json').read_text(encoding='utf-8'))
        names = {r['id'].split('-')[-1].upper() for r in new['modules'] if r['id'].startswith('reasoning.routine-')} | {'B'}
        rt['routines'] = [dict(r, name=r['name'].replace('<Your Desk>', rt.get('desk_name', ''))) for r in ex['routines'] if r['letter'] in names]
        files['RUNNERS/routines.json'] = json.dumps(rt, indent=1, ensure_ascii=False) + '\n'
    if MUTANT == 'upgrade_rewrites':
        files['INPUTS/portfolio.md'] = '# === PORTFOLIO ===\n'
    missing = sorted(f'LEDGER/{p.name.replace(".template", "")}' for p in (ROOT / 'LEDGER').glob('*.template.md')
                     if not (fork / 'LEDGER' / p.name.replace('.template', '')).exists())
    return files, ask, waiting, missing


def check_desk(fork):
    """setup_check.py on the fork: (ok, its output)."""
    r = subprocess.run([sys.executable, '-B', str(HERE / 'setup_check.py'), str(fork)], capture_output=True, text=True)
    return r.returncode == 0, r.stdout


def private_on_host(fork):
    """False only when `gh` says this copy's own repository, `origin`, is public; None when it cannot say. It is asked by address: with a second
    GitHub remote a bare `gh repo view` answers for `upstream`, the published repository, not for the copy (tried 2026-12-27)."""
    o = subprocess.run(['git', '-C', str(fork), 'remote', 'get-url', 'origin'], capture_output=True, text=True)
    if not shutil.which('gh') or o.returncode != 0:
        return None
    which = [] if MUTANT == 'upstream_asked' else [o.stdout.strip()]
    r = subprocess.run(['gh', 'repo', 'view', *which, '--json', 'isPrivate', '-q', '.isPrivate'], cwd=fork, capture_output=True, text=True)
    return {'true': True, 'false': False}.get(r.stdout.strip()) if r.returncode == 0 else None


def set_identity(fork, a):
    if not (Path(fork) / '.git').exists():
        return False
    for k, v in (('user.name', a['commit_name']), ('user.email', a['commit_email'])):
        r = subprocess.run(['git', '-C', str(fork), 'config', k, v], capture_output=True, text=True)
        if r.returncode != 0:
            raise Refuse(f'git config {k} failed, and nothing is written: {r.stderr.strip()[:200]}')
    return True


def interview(ask=input, say=print, a=None, save=lambda a: None, fork=None):
    """The ten questions, in design/profiles.md §7's order. `a` holds the answers kept from a run that stopped: they are not asked
    again. Each answer is checked and saved before the next question; one that cannot be read is asked again."""
    a = {} if a is None else a

    def put(k, read):
        """read() asks and returns the answer, until it is one that can be kept."""
        while k not in a:
            try:
                take(a, k, read(), fork)
            except Refuse as e:
                if MUTANT == {'holdings': 'about_ends', 'repo_private': 'private_ends'}.get(k, ''):
                    raise
                say(f'    Not taken: {e}')
                continue
            save(a)

    def yes(q):
        return ask(q).strip().lower() == 'yes'
    if 'profile' not in a:
        p = profile('quick')
        say('Q1. Profile quick: ' + p['summary'])
        say('It can NOT do:')
        for c in p['cannot']:
            say('  - ' + c)
        say('Measured tokens: ' + (p['measured'] or 'not yet measured'))
        if not yes('Take the quick profile? (yes/no) '):
            raise Refuse('quick not taken: run /onboard for standard or full')
        put('profile', lambda: 'quick')
    put('commit_name', lambda: ask('Q2. Name on commits: ').strip())
    put('commit_email', lambda: ask('    No-reply email (<handle>@users.noreply.github.com): ').strip())
    if a.get('repo_private') is not True:
        a.pop('repo_url', None)
        a.pop('repo_private', None)
        url = ask('Q3. URL of your PRIVATE copy (Enter if you have none yet): ').strip()
        if url:
            put('repo_url', iter_first(url, lambda: ask('Q3. URL of your PRIVATE copy: ').strip()))
        put('repo_private', lambda: bool(url) and yes('    Is it private? Check with `gh repo view <that URL> --json isPrivate` (yes/no) '))
        if a['repo_private'] is False:
            say('    Your answers are kept and the questions go on; only the last step, the write, waits: ' + NO_COPY)
    put('timezone', lambda: ask('Q4. Your timezone (IANA, e.g. Europe/London): ').strip())
    put('today', lambda: ask('    Today\'s date there (YYYY-MM-DD): ').strip())
    put('goals', lambda: ask('    What is this desk for? (Enter to skip) ').strip())
    put('private', lambda: ask('    What must stay private beyond the holdings? (Enter to skip) ').strip())

    def holdings():
        say('Q5. Holdings, one line each `ticker,shares,account,as-of date`, then an empty line; or `none`.')
        lines = []
        while True:
            ln = ask('    ').strip()
            if not ln or (not lines and ln.lower().startswith('none')):
                return '\n'.join(lines or [ln])
            c = [x.strip() for x in ln.split(',')]
            if len(c) == 4 and c[0].lower() != 'ticker' and not re.fullmatch(EXACT, c[1]) and MUTANT != 'about_ends':
                n = ask(f'    The exact number of {c[0]} shares, from your statement? (Enter if you do not know) ').strip()
                if MUTANT == 'about_taken':
                    n = re.sub(r'[^0-9]', '', c[1])
                c[1] = n if re.fullmatch(EXACT, n) else '?'
                if c[1] == '?':
                    say(f'    {c[0]}: the number of shares is taken as not given; {c[0]} is screened all the same.')
                ln = ','.join(c)
            if len(c) == 4 and c[0].lower() != 'ticker' and not c[3]:
                ln = ','.join([*c[:3], '?'])
            lines.append(ln)
    put('holdings', holdings)

    def screen():
        say('Q6. Which screen should check your holdings? Pick one, or none: with none, the DIC screen applies (the default).')
        for sid in sorted(run_s.SET_VERSION):
            say(f'    {sid}: {SET_SAID[sid]}')
        return typed('set', ask('    ').strip().lower() or 'none')
    if 'set' not in a:
        put('set', screen)
        say(f'    Read back: {a["set"] or setup_check.FALLBACK_SUMMARY}')

    def funds():
        say('Q7. Each fund you hold, as `ticker,certifying board` (leave the board empty if you cannot name it); empty line to end.')
        out = []
        while True:
            ln = ask('    ').strip()
            if not ln:
                return out
            t, _, board = ln.partition(',')
            out.append({'ticker': t.strip(), 'certifier': board.strip() or None})
    put('funds', funds)
    put('sec_user_agent_set', lambda: yes('Q8. Is SEC_USER_AGENT set where the screen runs? (yes/no; the value is never written) '))
    put('s_schedule', lambda: ask('Q9. When does the screen run: `manual`, or a UTC cron? ').strip() or 'manual')
    if 'engine' not in a:
        say('    The reading pass reads findings central holds on your names. None ships yet: until one does, every name reads '
            'N/A·NOFINDING and no model runs, whatever engine you name.')
    put('engine', lambda: typed('engine', ask(f'    Engine for the reading pass ({", ".join(ENGINES[1:])}, or none): ').strip().lower() or 'none'))
    put('leak_names', lambda: [x.strip() for x in ask('Q10. Anything else that identifies you (brokers, handles, balances), comma-separated: ').split(',')
                               if x.strip()])
    return a


def iter_first(first, again):
    """An answer already in hand, then the question asked again."""
    got = [first]
    return lambda: got.pop() if got else again()


def next_steps(a):
    eng = f' --engine {a["engine"]}' if a['engine'] and MUTANT != 'engine_unsaid' else ''
    L = ['Next, by hand:', '  bash scripts/harness-selftest.sh > ../harness-selftest.out 2>&1   # if not run on this machine yet; over six minutes on a busy laptop',
         '  python3 scripts/quickstart.py --fork . --self-test ../harness-selftest.out   # when it ends: writes the SELF-TEST line in OPERATOR.md']
    if a['s_schedule'] != 'manual':
        L.append(f'  python3 scripts/s_workflow.py --print --cron "{a["s_schedule"]}"   # read it, commit it as .github/workflows/s-job.yml')
    L += ['  scripts/leak-sweep.sh          # to CLEAN, before any push',
          f'  python3 scripts/run_s.py --fork . --date {a["today"]} --live{eng}      # the first screen; needs SEC_USER_AGENT',
          '  commit by name, then push (SETUP.md §1).']
    if eng:
        L.append('  /quick-read in Claude Code after that run. No finding ships yet, so every name reads N/A·NOFINDING and no model runs.')
    return '\n'.join(L)


# ------------------------------------------------------------------ self-test: invented EX- answers, recorded screens, no network
def _answers(**kw):
    a = {'profile': 'quick', 'commit_name': 'Ex Person', 'commit_email': '1+experson@users.noreply.github.com',
         'repo_url': 'https://github.com/experson/my-desk', 'repo_private': True, 'timezone': 'Europe/London', 'today': '2026-02-01',
         'goals': 'screening', 'private': None, 'holdings': 'ticker,shares,account,as_of\nEX-AAA,10,Acct-A,2026-01-30\nEX-BBB,5.5,Acct-A,2026-01-29',
         'set': None, 'funds': [{'ticker': 'EX-FND1', 'certifier': 'Invented Board'}, {'ticker': 'EX-FND2', 'certifier': None}],
         'sec_user_agent_set': True, 's_schedule': 'manual', 'engine': None, 'leak_names': ['brokerone', '.12,345.']}
    a.update(kw)
    return a


def _fork(tmp, name):
    d = Path(tmp) / name
    d.mkdir()
    shutil.copy(ROOT / '.gitignore', d / '.gitignore')
    return d


def tree(d):
    return {str(p.relative_to(d)): p.read_text(encoding='utf-8') for p in Path(d).rglob('*') if p.is_file() and '.git' not in p.relative_to(d).parts}


def killed(fn):
    """[the desks left when fn(k) dies at step k], k = 0, 1, ... until a run survives."""
    global STOP
    out = []
    for k in range(99):
        STOP = k
        try:
            fn(k)
            return out
        except KeyboardInterrupt:
            out.append(k)
        finally:
            STOP = None
    raise AssertionError('the write never ends')


def interruptions(tmp, want):
    """A setup and an upgrade killed at every step, each run again: the desk of a run that was never killed, and nothing left beside it."""
    a = _answers()
    home = Path(tmp) / 'kills'
    home.mkdir()

    def fresh(n):
        d = home / str(n) / 'my-desk'
        d.mkdir(parents=True)
        shutil.copy(ROOT / '.gitignore', d / '.gitignore')
        return d
    whole = fresh('whole')
    write(whole, build(whole, a))
    done = tree(whole)
    if LOCK not in done:
        return want(False, 'a whole setup left no lock')
    want(PART not in done, 'the record of an unfinished setup is still there after a whole one')
    dirs = {}

    def one(k):
        dirs[k] = fresh(f's{k}')
        write(dirs[k], build(dirs[k], a))
    steps = killed(one)
    want(len(steps) > 2 * 10, f'the setup was killed at {len(steps)} steps only')
    for k in steps:
        half = tree(dirs[k])
        want(LOCK not in half or all(half.get(r) == t for r, t in done.items()), f'killed at step {k}: a lock on an unfinished desk')
        if LOCK in half:
            continue                              # killed after the last file: the desk is whole
        try:
            b = _answers(goals='another goal') if k == steps[-1] - 1 else a          # retyped answers may differ: its own files are replaced
            write(dirs[k], build(dirs[k], b))
            got = tree(dirs[k])
            want(got == done if b is a else '- GOALS: another goal' in got['OPERATOR.md'] and got.keys() == done.keys(),
                 f'killed at step {k} and run again: not the whole desk')
        except Refuse as e:
            want(False, f'killed at step {k} and run again: stuck ({str(e)[:80]})')
    d = fresh('foreign')
    (d / 'OPERATOR.md').write_text('mine\n')
    try:
        write(d, build(d, a))
        want(False, 'an operator\'s own OPERATOR.md was replaced')
    except Refuse:
        pass
    # the upgrade
    up = shutil.copytree(whole, home / 'up/my-desk')
    write(up, upgrade(up, 'standard', '2026-03-01')[0])
    done = tree(up)

    def two(k):
        dirs[k] = shutil.copytree(whole, home / f'u{k}/my-desk')
        write(dirs[k], upgrade(dirs[k], 'standard', '2026-03-01')[0])
    for k in killed(two):
        try:
            now = json.loads((dirs[k] / LOCK).read_text())['profile']
        except ValueError:
            want(False, f'upgrade killed at step {k}: half a lock')
            continue
        if now.startswith('standard@'):
            want(tree(dirs[k]) == done, f'upgrade killed at step {k}: a standard lock on an unfinished desk')
            continue
        try:
            write(dirs[k], upgrade(dirs[k], 'standard', '2026-03-01')[0])
            want(tree(dirs[k]) == done, f'upgrade killed at step {k} and run again: not the whole upgrade')
        except Refuse as e:
            want(False, f'upgrade killed at step {k} and run again: stuck ({str(e)[:80]})')
    d = shutil.copytree(whole, home / 'noprofile/my-desk')
    (d / 'OPERATOR.md').write_text((d / 'OPERATOR.md').read_text().replace('- PROFILE: ', '- was: '))
    try:
        upgrade(d, 'standard', '2026-03-01')
        want(False, 'an OPERATOR.md with no PROFILE line was upgraded without it')
    except Refuse:
        pass
    # the commit identity is set before the first file
    global STOP
    d = fresh('git')
    subprocess.run(['git', 'init', '-q', str(d)], check=True)
    STOP = 0
    try:
        setup(d, a)
    except KeyboardInterrupt:
        pass
    finally:
        STOP = None
    r = subprocess.run(['git', '-C', str(d), 'config', '--local', 'user.email'], capture_output=True, text=True)
    want(r.stdout.strip() == a['commit_email'], 'killed before the first file: no commit identity, and a re-run may never set it')


def numbers_refused(tmp, want):
    """An account number or a key is refused for the leak list, and the refusal does not repeat it; a balance or a handle is taken."""
    key = 'ex-' + 'k1' * 12                                  # invented
    for i, bad in enumerate(('0001112223', '0001-1122-2334', '000 111 222 3', key, 'Z00112233', 'X00-112233', 'U0011223', '000000000000INVENTED',
                             'acct 00112233')):
        try:
            build(_fork(tmp, f'nr{i}'), _answers(leak_names=['brokerone', bad]))
            want(False, f'a value shaped like an account number or a key was kept ({len(bad)} characters)')
        except Refuse as e:
            want(bad not in str(e) and 'account number' in str(e), f'the refusal repeats the value or gives no reason: {len(str(e))}')
    try:
        build(_fork(tmp, 'nrok'), _answers(leak_names=['1,234,567.89', '999', 'sam-example-of-long-street', 'broker 24', 'john19840512']))
    except Refuse as e:
        want(False, f'a balance, a short number or a long handle is refused: {e}')
    d = _fork(tmp, 'nrmail')
    f = build(d, _answers(commit_email='00112233@users.noreply.github.com'))
    want('00112233@users\\.noreply\\.github\\.com' in f['.leak-patterns'], 'an all-digit mail handle is not listed as the whole address')
    want(setup_check.no_private_number(setup_check.Fork(f.get, lambda: list(f)), None, None)[0], 'the list quickstart writes fails its own check')


def leak_names(tmp, want):
    """Every name given is guarded, in any script, or the answer is refused; the real sweep reads the patterns."""
    names = ['李明', 'broker|one', 'Ærø', '(Ζήνων)', 'José', '\\de+ {2}']
    d = _fork(tmp, 'leaks')
    try:
        f = build(d, _answers(leak_names=names, holdings='none', funds=[]))
    except Refuse as e:
        want(False, f'names in another script are refused: {e}')
        return
    (d / 'scripts').mkdir()
    shutil.copy(ROOT / 'scripts/leak-sweep.sh', d / 'scripts/leak-sweep.sh')
    (d / '.leak-patterns').write_text(f['.leak-patterns'], encoding='utf-8')
    (d / 'REFERENCE').mkdir()
    lines = ['a 李明 b', 'broker|one', 'at ærø', 'x Ζήνων', 'jose\u0301', '\\de+ {2', 'Ex Person', 'brokerxone']
    for i, x in enumerate(lines):
        (d / f'REFERENCE/n{i}.md').write_text(x + '\n', encoding='utf-8')
    out = subprocess.run(['bash', str(d / 'scripts/leak-sweep.sh'), str(d)], capture_output=True, text=True).stdout
    hit = [i for i in range(len(lines)) if f'n{i}.md:1:' in out]
    want(hit == list(range(len(lines) - 1)), f'the sweep finds the names in lines {hit} of {lines}: {out[:160]!r}')
    d = _fork(tmp, 'word')                                   # a handle that is an English word, in a project that uses the word
    (d / 'n.md').write_text('A Neutral wording.\n', encoding='utf-8')
    for h, want_, files_ in (('neutral', '42\\+neutral@users\\.noreply\\.github\\.com', 1), ('neutra', 'neutra', 0)):
        line = build(d, _answers(commit_email=f'42+{h}@users.noreply.github.com'))['.leak-patterns'].split('[names]\n')[1].split('\n')[0].split('|')
        want(want_ in line and files_with(d, h) == files_ and (h in line) == (not files_), f'the handle {h!r} is guarded as {line}')
    for k, v in (('commit_name', 'Neutral'), ('leak_names', ['brokerone', '(neutral)'])):
        for what, f in (('the setup', lambda: build(d, _answers(**{k: v}))), ('--keep', lambda: take({}, k, v, d))):
            try:
                f()
                want(False, f'{what}: {k} {v!r}, a word of the project, was taken')
            except Refuse as e:
                want('1 file of this project uses' in str(e) and 'longer form' in str(e), f'{what}: {k} {v!r} is refused without the count or what to do: {e}')
    want('Neutral Person' in build(d, _answers(commit_name='Neutral Person'))['.leak-patterns'], 'a longer form of the name is not taken')
    for bad in ('—', '', ' . ', '🙂'):
        try:
            build(_fork(tmp, f'nl{ord((bad or "x")[0])}'), _answers(leak_names=['brokerone', bad]))
            want(False, f'the identifying name {bad!r} was dropped without a word')
        except Refuse:
            pass


def said(tmp, want):
    """What was not asked says so, each holding keeps its date, and the printed steps are the true ones."""
    d = _fork(tmp, 'said')
    f = build(d, _answers(goals=None, private=''))
    none = [ln for t in (f['OPERATOR.md'], f['INPUTS/standard.md'].split('<!--')[0]) for ln in t.splitlines()
            if re.search(r': none\b', ln) and 'reading engine: none' not in ln]
    want(not none, f'a question never asked reads `none`: {none}')
    for k in ('- BROWSER: TBD — not asked (quick', '- BULK PLATFORM: TBD — not asked (quick', '- GOALS: TBD — not asked (quick', '- PRIVATE: TBD — asked at'):
        want(k in f['OPERATOR.md'], f'OPERATOR.md lacks {k!r}')
    pf = f['INPUTS/portfolio.md']
    want(re.search(r'EX-AAA .*\| 2026-01-30 \|', pf) and re.search(r'EX-BBB .*\| 2026-01-29 \|', pf), 'a holding lost its own as-of date')
    n = next_steps(_answers(engine='claude-code-plan'))
    want('--live --engine claude-code-plan' in n and 'No finding ships yet' in n and '--engine' not in next_steps(_answers()),
         'the printed first run does not name the engine, or hides that no finding ships')
    out = io.StringIO()
    stdin, sys.stdin = sys.stdin, io.StringIO('')          # a mutant that falls through to the questions must not wait on a terminal
    try:
        with contextlib.redirect_stdout(out):
            rc = main(['--fork', str(d), '--upgrade', '--date', '2026-03-01']), main(['--fork', str(d), '--answers'])
    finally:
        sys.stdin = stdin
    want(rc == (1, 1) and out.getvalue().count('needs a value') == 2, f'an option with no value was read as something else: {out.getvalue()[:120]!r}')


def finished(tmp, want):
    """What this script alone writes on a desk that is set up: the record of unfinished work removed, the TODAY and the SELF-TEST lines."""
    global STOP
    d, a = _fork(tmp, 'done'), _answers()
    quiet = lambda *x: main(['--fork', str(d), *x])
    out = io.StringIO()

    def ops(k):
        return [ln for ln in (d / 'OPERATOR.md').read_text(encoding='utf-8').splitlines() if ln.startswith(f'- {k}:')]
    files = build(d, a)
    STOP = 1 + 2 * len(files)                               # the record is one step, each file two: this is the one after the lock
    try:
        write(d, files)
    except KeyboardInterrupt:
        pass
    finally:
        STOP = None
    want((d / LOCK).exists() and (d / PART).exists(), 'the kill after the lock left no record to clean up: the case tests nothing')
    stdin, sys.stdin = sys.stdin, io.StringIO('')
    try:
        with contextlib.redirect_stdout(out):
            rc = quiet()
    finally:
        sys.stdin = stdin
    want(rc == 1 and not (d / PART).exists(), f'killed after the lock: {PART} is still there after the next run')
    want('already set up' in out.getvalue() and 'Q1' not in out.getvalue(), 'a desk that is set up is asked the questions again')
    want(len(ops('SELF-TEST')) == 1 and 'NOT RUN — ' in ops('SELF-TEST')[0], f'the setup writes no SELF-TEST line: {ops("SELF-TEST")}')
    log = Path(tmp) / 'harness-selftest.out'

    def reads(text, line, what):
        if text is not None:
            log.write_text(text)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = quiet('--self-test', str(log))
        want(rc == 0 and len(ops('SELF-TEST')) == 1 and line in ops('SELF-TEST')[0] and out.getvalue().strip() == ops('SELF-TEST')[0][2:],
             f'{what}: {ops("SELF-TEST")}, printed {out.getvalue()[:80]!r}')
    reads(None, 'NOT RUN — no output', 'no output file')
    reads('  ✓ a check\n', 'NOT RUN — its output has no RESULT', 'an unfinished self-test')
    ran = 'RESULT: 900 passed, 1 failed, 2 skipped'
    reads(f'  ✓ a check\n\n{ran}\n', f'- SELF-TEST: {ran}', 'a finished self-test')
    os.utime(log, (1, 1))
    with contextlib.redirect_stdout(io.StringIO()):
        rc = quiet('--upgrade', 'standard', '--date', '2026-03-01')
    want(rc == 0 and ops('TODAY') == ['- TODAY: 2026-03-01 (the upgrade; quick setup 2026-02-01)'], f'the upgrade leaves TODAY at {ops("TODAY")}')
    want(len(ops('SELF-TEST')) == 1 and 'since the upgrade of 2026-03-01' in ops('SELF-TEST')[0], f'the upgrade keeps an old result: {ops("SELF-TEST")}')
    reads(None, 'NOT RUN — its output is older than the upgrade', 'output from before the upgrade')
    os.utime(log)
    reads(None, f'- SELF-TEST: {ran}', 'the self-test run again after the upgrade')
    want(check_desk(d)[0], 'the desk with those lines fails setup_check')


def hardened(tmp, want):
    """What an independent check got through: each is refused plainly, with nothing written, or counts for nothing."""
    n = [0]

    # two GitHub remotes: the answer must be the copy's own (`origin`), whatever `upstream` is. The stub answers as gh does.
    both, stub = Path(tmp) / 'two-remotes', Path(tmp) / 'gh-stub'
    stub.mkdir()
    (stub / 'gh').write_text('#!/bin/sh\ncase "$3" in --*) u="$(git remote get-url upstream)";; *) u="$3";; esac\n'
                             'case "$u" in *open*) echo false;; *) echo true;; esac\n')
    (stub / 'gh').chmod(0o755)
    path = os.environ['PATH']
    try:
        os.environ['PATH'] = f'{stub}{os.pathsep}{path}'
        for mine, central, said in (('closed', 'open', True), ('open', 'closed', False)):
            shutil.rmtree(both, ignore_errors=True)
            subprocess.run(['git', 'init', '-q', str(both)], check=True)
            want(private_on_host(both) is None, 'no origin, and yet an answer')
            for r_, u_ in (('origin', mine), ('upstream', central)):
                subprocess.run(['git', '-C', str(both), 'remote', 'add', r_, f'https://github.com/o/{u_}.git'], check=True)
            want(private_on_host(both) is said, f'origin {mine}, upstream {central}: private reads {private_on_host(both)}')
    finally:
        os.environ['PATH'] = path

    def fresh():
        n[0] += 1
        return _fork(tmp, f'h{n[0]}')

    def refused(what, **kw):
        d = fresh()
        f = Path(tmp) / f'h{n[0]}.json'
        f.write_text(json.dumps(_answers(**kw)), encoding='utf-8')
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                rc = main(['--fork', str(d), '--answers', str(f)])
        except Exception as e:  # noqa: BLE001
            return want(False, f'{what}: a traceback ({type(e).__name__}), not a refusal')
        want(rc == 1 and out.getvalue().startswith('refused: ') and list(tree(d)) == ['.gitignore'], f'{what}: not refused: {out.getvalue()[:80]!r}')

    def taken(what, **kw):
        try:
            return build(fresh(), _answers(**kw))
        except Exception as e:  # noqa: BLE001
            want(False, f'{what}: refused ({type(e).__name__}: {str(e)[:80]})')

    def certified(f):
        return bool(f) and '| EX-FND1 | TBD | PASS-CERTIFIED |' in f['LEDGER/screen_ledger.md']

    def fund(board, ticker='EX-FND1'):
        return [{'ticker': ticker, 'certifier': board}]
    unnamed = ('none', 'None.', 'NO!', 'not sure', 'Not certified', "I don't know", 'I don’t know.', "don't know", 'dont know', 'do not know',
               'n/a', 'N.A.', '?', '-', '123', 'TBD', 'unknown', 'UNSURE', 'no', '(none)', 'no\u200bne', 'I am not sure',
               'pending', 'to be confirmed', 'self-certified', 'the fund says so', 'will ask',
               'Shariah compliant', 'halal', 'see prospectus', 'Sharia-compliant', 'per the fact sheet', 'AAOIFI compliant')
    for board in unnamed:
        f = taken(f'board {board!r}', funds=fund(board))
        want(not f or ('| EX-FND1 | TBD | UNRATED |' in f['LEDGER/screen_ledger.md'] and 'no named certifying board' in f['LEDGER/screen_ledger.md']),
             f'board {board!r} counts as a named certifying board')
    for board in ('Invented Shariah Advisors LLC', 'Halal Review Bureau', 'North Board', 'Noor Advisory', 'Nottingham Sharia Board', 'Invented Board', 'Unity Board', 'Itqan Advisory', 'Willow Board', 'Selfridge Council'):
        want(certified(taken(board, funds=fund(board))), f'the board {board!r} does not count')
    for board in ('none', 'I don’t know', 'North Board'):
        feed = iter(['yes', 'Ex Person', 'experson@users.noreply.github.com', 'https://github.com/experson/d', 'yes', 'Europe/London',
                     '2026-02-01', '', '', 'none', '', f'EX-FND1, {board}', '', 'yes', '', '', ''])
        try:
            f = build(fresh(), interview(lambda _: next(feed), lambda _: None))
        except Exception as e:  # noqa: BLE001
            want(False, f'the questionnaire with board {board!r}: {type(e).__name__}')
            continue
        want(certified(f) == (board == 'North Board'), f'typed at Q7, board {board!r}: certified is {certified(f)}')

    def held(shares='10', date='2026-01-30', ticker='EX-AAA'):
        return f'{ticker},{shares},Acct-A,{date}'
    refused('a holding dated after today', holdings=held(date='2026-02-02'))
    taken('a holding dated today', holdings=held(date='2026-02-01'))
    for x in ('١٠', '１０', '१०', '10.٥'):
        refused(f'a share count {x!r}', holdings=held(shares=x))
    for z in ('Mars/Base', 'europe/london', 'Europe', '../etc', 'UTC+25'):
        refused(f'the timezone {z!r}', timezone=z)
    for c in ('a b c d e', '60 * * * *', '* 24 * * *', '* * 0 * *', '* * * 13 *', '* * * * 8', '*/0 * * * *', '5-1 * * * *', '* * * *',
              '1, * * * *', '١ * * * *'):
        refused(f'the cron {c!r}', s_schedule=c)
    for c in ('15 13 * * 1-5', '*/15 0,12 1-31/2 JAN-dec sun', '0 6 * * MON'):
        taken(f'the cron {c!r}', s_schedule=c)
    for what, kw in (('holdings', {'holdings': held(ticker='ex-aaa')}), ('funds', {'funds': fund('North Board', 'ex-fnd1')})):
        try:
            build(fresh(), _answers(**kw))
            why = 'taken'
        except Refuse as e:
            why = str(e)
        want('is not a ticker: capitals' in why, f'a ticker in small letters in {what}: {why[:100]!r}')
    listed = build(fresh(), _answers(leak_names=['Ex, Holdings']))['.leak-patterns']
    want('Ex,[ ]Holdings' in listed and ', ' not in listed.split('[names]')[1], f'a leak name with a comma is written as the sweep reads it: {listed!r}')
    want(not ticker_ok('EX-FND1\n') and ticker_ok('EX-FND1'), 'a ticker with a last newline is read as a ticker')
    refused('a fund ticker with a newline', funds=fund(None, 'EX-FND1\n'))
    for c in ('\r', '\u2028', '\u2029', '\x85', '\v', '\f', '\x00'):
        for k, v in (('commit_name', f'Ex{c}Person'), ('goals', f'screening{c}'), ('holdings', held() + c + held(ticker='EX-BBB')),
                     ('funds', fund(f'North{c}Board')), ('leak_names', [f'broker{c}one']), ('repo_url', f'https://x.invalid/{c}d')):
            refused(f'{c!r} in {k}', **{k: v})
    for x in ('C++', '.a.', '(AB)', 'J.D.'):
        refused(f'the leak name {x!r}', leak_names=[x])
    for x in ('C++x9', '(Abc)', '李明', 'Jo'):
        taken(f'the leak name {x!r}', leak_names=[x])
    for k, v in (('set', ['dic-screen']), ('set', 5), ('set', {}), ('s_schedule', 5), ('holdings', ['none']), ('holdings', None), ('today', 20260201),
                 ('commit_email', 5), ('commit_name', ['Ex']), ('timezone', None), ('engine', []), ('goals', 5), ('funds', {}), ('funds', [5]),
                 ('funds', [{'ticker': 5, 'certifier': None}]), ('funds', fund(['x'])), ('leak_names', 'x'), ('leak_names', [5]),
                 ('sec_user_agent_set', 1), ('repo_private', 'yes')):
        refused(f'{k} as {v!r}', **{k: v})
    # the five header lines, under the example file's labels
    example = (ROOT / 'INPUTS/portfolio.example.md').read_text(encoding='utf-8')
    labels = [ln.split(':')[0] for ln in example.split('```')[1].splitlines() if re.match(r'[A-Z][A-Z_ ]*:', ln) and not ln.split(':')[0].endswith(' BASIS')]
    values = ['2026-01-29', 'TBD — next harvest', 'TBD — next harvest', '2 rows', 'Acct-A']
    f = taken('the ordinary answers')
    got = f['INPUTS/portfolio.md'].split('```')[1].strip('\n').splitlines() if f else []
    want(len(labels) == 5 and labels[0::3] == ['AS_OF', 'HOLDINGS'] and labels[4] == 'ACCOUNTS'
         and got == [f'{k + ":":<14}{v}' for k, v in zip(labels, values)], f'the header lines: {got}')

    def head(text):
        try:
            return header('2026-01-29', '2 rows', 'Acct-A', text)
        except Refuse:
            return 'refused'
        except Exception as e:  # noqa: BLE001
            return type(e).__name__
    want(head('```\nnot it\n```\n' + example) == got, 'an earlier fenced block changes the header')
    for what, text in (('no fenced block', 'AS_OF: x\n'), ('no AS_OF', example.replace('AS_OF:', 'ASOF:')),
                       ('no HOLDINGS', example.replace('HOLDINGS:', 'HELD:')), ('no ACCOUNTS', example.replace('ACCOUNTS:', 'ACCTS:'))):
        want(head(text) == 'refused', f'an example with {what}: {head(text)}')


def drafted(tmp, want):
    """Nothing a newcomer said is lost: kept after each answer, outside the fork, read back; an unknown share count and a missing private copy
    end nothing. Every step goes through main(), as an operator's does."""
    lines = ['yes', 'Ex Person', 'experson@users.noreply.github.com', 'https://github.com/experson/d', 'yes', 'Europe/London', '2026-02-01', '', '',
             'EX-AAA,about 40,Acct-A,2026-01-30', '', '', 'none', '', 'yes', '', '', 'brokerone']

    def answers(d, feed, *opts):
        """(exit code, what was printed, questions put) of the terminal run fed with `feed`, then Ctrl-C."""
        feed, asked_, out = iter(feed), [], io.StringIO()

        def ask(q=''):
            asked_.append(q)
            try:
                return next(feed)
            except StopIteration:
                raise KeyboardInterrupt
        real, builtins.input = builtins.input, ask
        defaults, interview.__defaults__ = interview.__defaults__, (ask, *interview.__defaults__[1:])
        try:
            with contextlib.redirect_stdout(out):
                rc = main(['--fork', str(d), *opts])
        finally:
            builtins.input, interview.__defaults__ = real, defaults
        return rc, out.getvalue(), asked_

    def desk(name):
        (Path(tmp) / name).mkdir()
        return _fork(Path(tmp) / name, 'my-desk')

    def drafts(d):
        return [p for p in d.parent.rglob('*answers*') if p.is_file()]
    # 1. stopped after every number of answers, then run again: only the rest is asked, and the desk is the one an unbroken run writes
    whole = desk('whole')
    rc, out, _ = answers(whole, lines)
    want(rc == 0 and not drafts(whole), f'the unbroken run ended {rc}, drafts left: {drafts(whole)}: {out[-200:]!r}')
    for n in (3, 7, 12, 17):
        d = desk(f'stop{n}')
        rc, out, asked1 = answers(d, lines[:n])
        want(rc == 1 and len(drafts(d)) == 1 and not tree(d).keys() - {'.gitignore'}, f'stopped after {n} answers: {[str(p) for p in drafts(d)]}, desk {list(tree(d))}')
        want(all(p.parent == d.parent and p.stat().st_mode & 0o077 == 0 for p in drafts(d)), f'stopped after {n}: the draft is in the fork, or others can read it')
        rc, out, asked2 = answers(d, lines[n:])
        want(rc == 0 and tree(d) == tree(whole) and not drafts(d), f'stopped after {n} answers and run again: exit {rc}, {len(asked2)} questions: {out[-160:]!r}')
    # a draft of another day gives up its date, and nothing else
    d = desk('older')
    answers(d, lines[:8])
    for p in drafts(d):
        os.utime(p, (1, 1))
    rc, out, asked2 = answers(d, ['2026-02-01', *lines[8:]])
    want(rc == 0 and asked2 and 'date' in asked2[0], f'a draft of another day keeps its old date: {asked2[:1]}')
    # 2. an inexact share count: asked once, then not given; never a number nobody gave
    pf = tree(whole).get('INPUTS/portfolio.md', '')
    want(re.search(r'\| EX-AAA \| — \| Acct-A \| TBD \|', pf) and '40' not in pf and 'no exact number given' in pf, f'"about 40" was written as {pf[pf.find("| 1 |"):][:60]!r}')
    d = desk('told')
    rc, out, _ = answers(d, [*lines[:10], '41', *lines[11:]])
    want(rc == 0 and '| Acct-A | 41 |' in tree(d).get('INPUTS/portfolio.md', ''), f'the exact number given when asked is not written: exit {rc}')

    def kept(d, *pairs):
        return answers(d, [], '--keep', *pairs)[:2]
    d = desk('model')
    rc, out = kept(d, 'today', '2026-02-01', 'holdings', 'EX-AAA,about 40,Acct-A,2026-01-30')
    want(rc == 1 and 'Ask once' in out and 'kept in' in out and 'today' in out.split('kept in')[1].split('\n')[0], f'--keep on "about 40": {out[:200]!r}')
    rc, out = kept(d, 'holdings', 'EX-AAA,?,Acct-A,2026-01-30')
    want(rc == 0 and 'holdings' not in out.split('still to ask:')[-1], f'--keep on `?`: {out[:200]!r}')
    rc, out = kept(d, 'holdings', 'EX-AAA,?,Acct-A,?\nEX-BBB,2,Acct-A,2026-01-30')
    want(rc == 0, f'--keep on a date not known: {out[:200]!r}')
    d = desk('undated')
    rc, out, _ = answers(d, [*lines[:9], 'EX-AAA,3,?,', 'EX-BBB,2,Acct-A,2026-01-30', *lines[11:]])
    pf = tree(d).get('INPUTS/portfolio.md', '')
    want(rc == 0 and re.search(r'(?m)^AS_OF: +TBD', pf) and re.search(r'EX-AAA \| — \| TBD \| 3 .*\| TBD \|$', pf, re.M) and 'the date is not known' in pf,
         f'a date not known: exit {rc}, {pf[:200]!r}')
    # 3. no private copy yet: the other answers are taken, nothing is written, the steps are said; the copy made, only it is asked
    d = desk('nocopy')
    rc, out, _ = answers(d, [*lines[:3], '', *lines[5:]])
    want(rc == 1 and 'git remote set-url origin' in out and len(drafts(d)) == 1 and list(tree(d)) == ['.gitignore'],
         f'no private copy: exit {rc}, {list(tree(d))}, drafts {len(drafts(d))}: {out[-200:]!r}')
    rc, out, asked2 = answers(d, lines[3:5])
    want(rc == 0 and len(asked2) == 2 and tree(d) == tree(whole), f'the copy made: exit {rc}, {len(asked2)} questions: {out[-160:]!r}')
    d = desk('model-nocopy')
    rc, out = kept(d, 'repo_private', 'false', 'commit_name', 'Ex Person')
    want(rc == 0 and 'git remote set-url origin' in out and out.count('repo_private') == 2 and 'commit_name' in out.split('still')[0],
         f'--keep with no private copy: exit {rc}: {out[:200]!r}')
    # never in a checkout, the fork or another
    for bad in (d / 'answers.json', d / 'INPUTS/a.json'):
        rc, out, _ = answers(d, [], '--draft', str(bad), '--keep', 'commit_name', 'Ex Person')
        want(rc == 1 and not bad.exists(), f'a draft inside the fork was taken: {bad}')
    (d.parent / '.git').mkdir()
    rc, out = kept(d, 'commit_name', 'Ex Person')
    want(rc == 1 and '--draft FILE' in out, f'a draft in another checkout: exit {rc} {out[:120]!r}')


OWN = (interruptions, numbers_refused, leak_names, said, finished, hardened, drafted)
DRAFTED = OWN_MUTANTS[OWN_MUTANTS.index('draft_unsaved'):]               # planted for drafted alone
HARDENED = OWN_MUTANTS[OWN_MUTANTS.index('board_any_text'):OWN_MUTANTS.index('draft_unsaved')]             # planted for hardened alone, so only it is run for them


def own_cases(only=OWN):
    bad = []
    for c in only:
        with tempfile.TemporaryDirectory(prefix='quickstart-selftest-') as tmp:
            try:
                c(tmp, lambda ok, what: None if ok else bad.append(what))
            except Exception as e:  # noqa: BLE001
                bad.append(f'crashed: {c.__name__}: {type(e).__name__}: {e}')
    return bad


def planted(m):
    """What the cases say with this one fault planted: the first case that finds it."""
    global MUTANT
    MUTANT = m
    return next((g for c in ((hardened,) if m in HARDENED else (drafted,) if m in DRAFTED else OWN) for g in [own_cases([c])] if g), [])


def selftest():
    bad, tmp = own_cases(), tempfile.mkdtemp(prefix='quickstart-selftest-')
    if MUTANT is None:
        with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:       # each plant in a process of its own: they share nothing
            for m, got in zip(OWN_MUTANTS, pool.map(planted, OWN_MUTANTS)):
                if not got or any(x.startswith('crashed') for x in got):
                    bad.append(f'mutant {m}: not caught {got[:1]}')

    def want(ok, what):
        if not ok:
            bad.append(what)

    def refused(what, **kw):
        try:
            build(_fork(tmp, f'r{len(list(Path(tmp).iterdir()))}'), _answers(**kw))
            bad.append(f'{what}: not refused')
        except Refuse:
            pass
    try:
        a = _answers()
        d = _fork(tmp, 'my-desk')
        write(d, build(d, a))
        ok, out = check_desk(d)
        want(ok, 'the quick desk fails setup_check: ' + ' '.join(x for x in out.splitlines() if x.startswith('FAIL'))[:300])
        lock = json.loads((d / 'modules.lock.json').read_text()) if (d / 'modules.lock.json').is_file() else {}
        want(str(lock.get('profile', '')).startswith('quick@') and any(e['id'] == 'criteria.dic-screen' for e in lock.get('modules', [])),
             'modules.lock.json lacks the quick profile or the set')
        std = (d / 'INPUTS/standard.md').read_text()
        want(setup_check.FALLBACK in std and 'set:dic-screen@0.1.0 BEGIN' in std, 'no set chosen is not printed, or the standard is not composed')
        rep, _ = run_s.run(d, '2026-02-01', screen_dir=ROOT / 'scripts/fixtures/run_s/screens', verify=False)
        t = rep.read_text()
        want('EX-AAA' in t and 'no set chosen' in t, 'run_s does not run on the quick desk')
        led = (d / 'LEDGER/screen_ledger.md').read_text()
        want('| EX-FND1 | TBD | PASS-CERTIFIED |' in led and '| EX-FND2 | TBD | UNRATED |' in led, 'a fund passes without a named board')
        lp = (d / '.leak-patterns').read_text()
        want('EX-AAA|EX-BBB|EX-FND1|EX-FND2' in lp and 'brokerone|12,345' in lp and 'Ex Person|experson' in lp, f'leak patterns: {lp!r}')
        want('INPUTS/portfolio.md' not in (d / '.gitignore').read_text(), '.gitignore still hides the operator files')
        for k in ('AS_OF:        2026-01-29', '2026-02-01, quick profile'):
            want(k in (d / 'INPUTS/portfolio.md').read_text(), f'portfolio.md lacks {k!r}')
        want('<' not in (d / 'OPERATOR.md').read_text(), 'OPERATOR.md holds a placeholder')
        try:
            build(d, a)
            bad.append('a second setup was not refused')
        except Refuse:
            pass
        refused('a public repo', repo_private=False)
        refused('a personal email', commit_email='ex@example.com')
        refused('a set the S job cannot run', set='aaoifi-ss21')
        refused('two sets', set=['dic-screen', 'derayah-opportunistic'])
        want(sorted(SET_SAID) == sorted(run_s.SET_VERSION), 'question 6 lacks a sentence for a set the S job runs')
        d3 = _fork(tmp, 'by-assets')
        write(d3, build(d3, _answers(set='derayah-opportunistic')))
        ok, out = check_desk(d3)
        std3 = (d3 / 'INPUTS/standard.md').read_text()
        want(ok and 'SETS: derayah-opportunistic@0.1.0\n' in std3 and 'set:derayah-opportunistic@0.1.0 BEGIN' in std3 and setup_check.FALLBACK not in std3,
             'the derayah-opportunistic desk fails setup_check, or its standard is not composed: '
             + ' '.join(x for x in out.splitlines() if x.startswith('FAIL'))[:300])
        rep3, _ = run_s.run(d3, '2026-02-01', screen_dir=ROOT / 'scripts/fixtures/run_s/screens', verify=False)
        want('## Screen: B1 and B2 divide by TOTAL ASSETS' in rep3.read_text(), 'run_s does not run on the derayah-opportunistic desk')
        d4 = _fork(tmp, 'plain')
        write(d4, build(d4, _answers(set='dic-screen-plain')))
        ok, out = check_desk(d4)
        std4 = (d4 / 'INPUTS/standard.md').read_text()
        want(ok and 'SETS: dic-screen-plain@0.1.0\n' in std4 and 'set:dic-screen-plain@0.1.0 BEGIN' in std4 and setup_check.FALLBACK not in std4,
             'the dic-screen-plain desk fails setup_check, or its standard is not composed: '
             + ' '.join(x for x in out.splitlines() if x.startswith('FAIL'))[:300])
        refused('a bad holdings line', holdings='EX-AAA,ten,Acct-A,2026-01-30')
        refused('an impossible date', today='2026-02-30')
        refused('an unknown field', shoe_size=1)
        d2 = _fork(tmp, 'none-yet')
        write(d2, build(d2, _answers(holdings='none', funds=[], set='dic-screen', engine='claude-code-plan')))
        ok, out = check_desk(d2)
        want(ok and 'no set chosen' not in (d2 / 'INPUTS/standard.md').read_text(), 'no holdings, DIC chosen: the desk must pass with no fallback mark')
        # upgrade
        before = {str(p.relative_to(d)): p.read_text() for p in d.rglob('*') if p.is_file()}
        files, ask, waiting, missing = upgrade(d, 'standard', '2026-03-01')
        write(d, files)
        lost = [r for r, t0 in before.items() if r not in ('modules.lock.json', 'OPERATOR.md', 'RUNNERS/routines.json') and (d / r).read_text() != t0]
        want(not lost, f'the upgrade rewrote {lost}')
        gone = [ln for ln in before['OPERATOR.md'].splitlines() if ln not in (d / 'OPERATOR.md').read_text().splitlines()
                and not ln.startswith(('- PROFILE:', '- TODAY:', '- SELF-TEST:'))]
        want(not gone, f'the upgrade lost OPERATOR.md lines {gone}')
        rb, ra = json.loads(before['RUNNERS/routines.json']), json.loads((d / 'RUNNERS/routines.json').read_text())
        want({k: v for k, v in rb.items() if k != 'routines'} == {k: v for k, v in ra.items() if k != 'routines'} and
             sorted(r['letter'] for r in ra['routines']) == ['B', 'W', 'X'], 'routines.json: an answer changed, or not W, X and B')
        lock2 = json.loads((d / 'modules.lock.json').read_text())
        kept = {e['id'] for e in json.loads(before['modules.lock.json'])['modules']}
        want(kept <= {e['id'] for e in lock2['modules']} and lock2['profile'].startswith('standard@') and lock2['read'] == {'engine': None},
             'the lock lost a module or the engine answer')
        want({'q3', 'q11', 'q15c', 'q29'} <= set(ask) and 'q1' not in ask and 'q10' not in ask, f'questions to ask: {ask}')
        want('reasoning.routine-w' in waiting or any(e['id'] == 'reasoning.routine-w' for e in lock2['modules']), 'routine W is neither locked nor waiting')
        want('LEDGER/trades.md' in missing and 'LEDGER/run_log.md' not in missing, f'ledger files to scaffold: {missing}')
        ok, out = check_desk(d)
        want(ok, 'the upgraded desk fails setup_check: ' + ' '.join(x for x in out.splitlines() if x.startswith('FAIL'))[:300])
        try:
            upgrade(d, 'standard', '2026-03-02')
            bad.append('a second upgrade was not refused')
        except Refuse:
            pass
        # the terminal questionnaire, fed line by line
        feed = iter(['yes', 'Ex Person', 'experson@users.noreply.github.com', 'https://github.com/experson/d', 'yes', 'Europe/London',
                     '2026-02-01', '', '', 'EX-AAA,10,Acct-A,2026-01-30', '', 'none', 'EX-FND1,Invented Board', '', 'yes', '', '', 'brokerone'])
        ia = interview(lambda _: next(feed), lambda _: None)
        want(check_answers(ia) == [('EX-AAA', '10', 'Acct-A', '2026-01-30')] and ia['set'] is None and ia['engine'] is None
             and ia['s_schedule'] == 'manual', f'the questionnaire read {ia}')
    except Exception as e:  # noqa: BLE001
        bad.append(f'crashed: {type(e).__name__}: {e}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(f'selftest FAIL: {len(bad)} wrong' if bad else f'selftest ok: quickstart ({len(OWN_MUTANTS)} more mutants caught)')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    argv, pairs = (argv[:argv.index('--keep')], argv[argv.index('--keep') + 1:]) if '--keep' in argv else (argv, None)
    for n in ('--fork', '--answers', '--draft', '--upgrade', '--date', '--self-test'):
        if n in argv and (argv[-1] == n or argv[argv.index(n) + 1].startswith('--')) and MUTANT != 'answers_open':
            print(f'refused: {n} needs a value after it')
            return 1

    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    fork = opt('--fork')
    if not fork:
        print(__doc__)
        return 2
    draft, kept = None, lambda: f'. Your answers are kept in {draft}: run it again and only the rest is asked' if draft and draft.exists() else ''
    try:
        tidy(fork)
        if '--upgrade' not in argv and '--self-test' not in argv:
            try:
                draft = draft_path(fork, opt('--draft'))
            except Refuse:
                if not opt('--answers') or opt('--draft'):                       # a file of answers needs no draft
                    raise
        if draft and (Path(fork) / LOCK).exists() and MUTANT != 'draft_stays':
            draft.unlink(missing_ok=True)                                       # killed after the lock: the desk holds every answer
        if pairs is not None:
            return keep(fork, draft, pairs)
        if '--self-test' in argv:
            print(record_selftest(fork, opt('--self-test'))[2:])
            return 0
        if '--upgrade' in argv:
            files, ask, waiting, missing = upgrade(fork, opt('--upgrade'), opt('--date'))
            write(fork, files)
            print(f'upgraded: wrote {", ".join(files)}')
            print(f'ask now (/onboard numbering): {", ".join(ask)}; and every line marked TBD')
            for m, c in waiting.items():
                print(f'not locked yet: {m} needs {c} on the stated: line (Group I)')
            print(f'scaffold, Group 0b, these only (existing ledger files are never re-copied): {", ".join(missing)}')
        else:
            if (Path(fork) / LOCK).exists() and MUTANT != 'questions_first':
                raise Refuse(SET_UP)                        # said before the ten questions, not after them
            if opt('--answers'):
                a = json.loads(Path(opt('--answers')).read_text(encoding='utf-8'))
            else:
                a = load_draft(draft)
                print(f'Asking only what is missing: {len(a)} answers are kept in {draft}.' if a else
                      f'Each answer is saved in {draft} as you give it: stop when you like, and run the same command again.')
                a = interview(a=a, save=functools.partial(save_draft, draft), fork=fork)
            check_answers(a)
            if private_on_host(fork) is False:
                raise Refuse('gh says this repository is PUBLIC. Nothing is written: ' + NO_COPY)
            used = 0 if setup_check.private_number(handle_of(a)) else files_with(fork, handle_of(a))
            files, git = setup(fork, a)
            if draft and (not opt('--answers') or Path(opt('--answers')).resolve() == draft) and MUTANT != 'draft_stays':
                draft.unlink(missing_ok=True)
            if not git:
                print('not a git checkout: set user.name and user.email yourself')
            print(f'wrote {", ".join(files)}')
            if used:
                print(f'The push guard looks for your whole no-reply address, not for the word "{handle_of(a)}" alone: {used} files of this project use that word, and every push would be blocked.')
            print(next_steps(a))
    except KeyboardInterrupt:
        print('interrupted: run the same command again to finish' + kept())
        return 1
    except (Refuse, OSError, ValueError, EOFError) as e:
        print(f'refused: {e}{kept()}')
        return 1
    ok, out = check_desk(fork)
    print(out.rstrip())
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
