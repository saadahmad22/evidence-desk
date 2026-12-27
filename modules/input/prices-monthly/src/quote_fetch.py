#!/usr/bin/env python3
"""input.prices-monthly: writes INPUTS/prices.csv from Massive (formerly Polygon) daily closes, with the user's own key.

NEVER RUN AGAINST THE LIVE SERVICE: written from the API documents and tested on a local fake transport only.

Terms: https://massive.com/legal/market-data-terms-of-service (read 2026-12-23). The free plan "Stocks Basic" allows a
script with the user's own key for personal, non-business use. Documents:
  https://massive.com/docs/rest/stocks/aggregates/daily-market-summary   (the whole market, one day)
  https://massive.com/docs/rest/stocks/corporate-actions/splits
  https://massive.com/docs/rest/quickstart                               (Authorization: Bearer)

price_inputs.py stays the reader of prices.csv; this script only writes what that reader accepts.
  * NO ticker is ever in a request: one request returns every US stock for a day, so the service never learns what you hold.
  * The key is read from MASSIVE_KEY and sent only in the Authorization header. Redirects are not followed.
  * At most 5 requests a minute; a 429 is waited for once. 24 month ends take about 6 minutes.
  * A date is the reply's own `t` in New York time. A status other than OK is refused (the documents show no other word).
  * Your rows and comments are kept. Where your close differs from the fetched one, yours stays and the difference is printed.
  * Splits are checked for the last two years only (what the Basic plan covers); the file says which range.
  * It refuses to write inside a git checkout unless git ignores the target.

Usage:  quote_fetch.py [--tickers EX-AAA,EX-BBB] [--date YYYY-MM-DD] [--months N] [--out PATH]
        quote_fetch.py --selftest [--mutant NAME]
  --tickers  default: the tickers already in the file
  --date     default: yesterday in New York; the newest finished trading day on or before it is taken
  --months   0 to 24 (default 0): also the last trading day of each of the N months before that day's month
  --out      default: INPUTS/prices.csv of this checkout
Exit:   0 all found; 1 written, with something missing or differing; 2 nothing written.
Standard library only.
"""
import argparse
import contextlib
import datetime as dt
import io
import json
import math
import os
import stat
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import price_inputs as pi  # noqa: E402

MUTANT = None
MUTANTS = ('ticker-in-url', 'key-in-url', 'key-printed', 'redirect-followed', 'foreign-next-url', 'adjusted-taken',
           'wrong-day', 'holiday-invented', 'missing-invented', 'near-symbol', 'user-row-overwritten', 'split-silent',
           'tracked-target', 'rate-ignored')
HOST = 'api.massive.com'
DAY_PATH = '/v2/aggs/grouped/locale/us/market/stocks/'
SPLIT_PATH = '/stocks/v1/splits'
NY = ZoneInfo('America/New_York')
SPACING = 12.1          # seconds between requests: at most 5 a minute
WAIT_429 = 61
BACK = 6                # an empty day steps back one day, at most this many
PAGES = 20
ORIGIN = f'Massive daily market summary, https://{HOST}{DAY_PATH}{{date}}?adjusted=false (fetched by quote_fetch.py)'
CHECKED = '# massive-splits-checked:'
ROOT = Path(__file__).resolve().parents[4]
NO_KEY = ('MASSIVE_KEY is not set. Make a free "Stocks Basic" account at https://massive.com, copy its API key, and run '
          '`export MASSIVE_KEY=...` in your own terminal. Nothing was requested or written.')


class Stop(Exception):
    """a typed reason to write nothing"""

    def __init__(self, why, status=None):
        super().__init__(why)
        self.status = status


class Clock:
    def wall(self):
        return time.time()

    def mono(self):
        return time.monotonic()

    def sleep(self, seconds):
        time.sleep(seconds)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if MUTANT == 'redirect-followed':
            return super().redirect_request(req, fp, code, msg, headers, newurl)
        return None             # urllib then raises the 3xx as an HTTPError


def opener():
    return urllib.request.build_opener(NoRedirect)


def live_send(url, headers):
    """-> (status, response headers, body). The only function here that touches the network."""
    try:
        with opener().open(urllib.request.Request(url, headers=headers), timeout=60) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), b''


class Api:
    def __init__(self, key, send, clock):
        self.key, self.send, self.clock = key, send, clock
        self.last, self.waited = None, False

    def once(self, url):
        if self.last is not None and MUTANT != 'rate-ignored':
            gap = SPACING - (self.clock.mono() - self.last)
            if gap > 0:
                self.clock.sleep(gap)
        self.last = self.clock.mono()
        if MUTANT == 'key-in-url':
            url += ('&' if '?' in url else '?') + 'apiKey=' + self.key
        try:
            return self.send(url, {'Authorization': f'Bearer {self.key}', 'User-Agent': 'quote_fetch'})
        except Exception as e:  # noqa: BLE001  (the message may quote a header: print the type only)
            why = f'{e!r} with key {self.key}' if MUTANT == 'key-printed' else type(e).__name__
            raise Stop(f'N/A·NOTFOUND (the service was not reached: {why})')

    def get(self, url):
        status, headers, body = self.once(url)
        if status == 429 and not self.waited:
            self.waited = True
            self.clock.sleep(WAIT_429)
            status, headers, body = self.once(url)
        if MUTANT == 'redirect-followed' and 300 <= status < 400:
            status, headers, body = self.once(headers.get('Location'))
        if status == 429:
            raise Stop('N/A·RATE-LIMIT (the service answered 429 twice: try again later)', status)
        if 300 <= status < 400:
            raise Stop(f'N/A·REDIRECT (the service answered {status}; a redirect is not followed)', status)
        if status == 401:
            raise Stop('N/A·KEY-REFUSED (the service did not accept MASSIVE_KEY)', status)
        if status == 403:
            raise Stop('N/A·NOT-IN-PLAN (the service answered 403: your plan does not cover this request)', status)
        if status != 200:
            raise Stop(f'N/A·HTTP-{int(status)}', status)
        try:
            reply = json.loads(body)
            word = reply['status']
        except (ValueError, KeyError, TypeError):
            raise Stop('N/A·BAD-REPLY (not the JSON the documents describe)')
        if word != 'OK':
            shown = word if isinstance(word, str) and word.isascii() and word.replace('_', '').isalpha() and len(word) < 30 else '?'
            raise Stop(f'N/A·BAD-REPLY (status {shown}: only OK is accepted)')
        return reply


def number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x > 0


def loose(symbol):
    return ''.join(c for c in symbol.upper() if c.isalnum())


def day_closes(api, date, tickers):
    """-> None for a day with no rows, else {ticker: close} for the asked tickers that the reply names exactly."""
    url = f'https://{HOST}{DAY_PATH}{date}?adjusted=false'
    if MUTANT == 'ticker-in-url':
        url += '&tickers=' + ','.join(tickers)
    reply = api.get(url)
    if reply.get('adjusted') is not False and MUTANT != 'adjusted-taken':
        raise Stop(f'N/A·BAD-REPLY ({date}: `adjusted` is not false)')
    rows = reply.get('results')
    if rows is None and reply.get('resultsCount') == 0 or rows == []:
        return None
    if not isinstance(rows, list):
        raise Stop(f'N/A·BAD-REPLY ({date}: no list of results)')
    market = {}
    for r in rows:
        if not isinstance(r, dict) or not isinstance(r.get('T'), str):
            raise Stop(f'N/A·BAD-REPLY ({date}: a result with no symbol)')
        if r['T'] in tickers and r['T'] in market:
            raise Stop(f'N/A·BAD-REPLY ({date}: a symbol is listed twice)')
        if r['T'] in tickers and (not number(r.get('c')) or r['c'] >= 1e9):
            raise Stop(f'N/A·BAD-REPLY ({date}: a close is not a positive number)')
        market[r['T']] = r
    out = {}
    for tk in tickers:
        r = market.get(tk)
        if r is None and MUTANT == 'near-symbol':
            r = next((v for k, v in market.items() if loose(k) == loose(tk)), None)
        if r is None:
            if MUTANT == 'missing-invented':
                out[tk] = 1.0
            continue
        try:
            got = dt.datetime.fromtimestamp(r['t'] / 1000, NY).date()
        except (KeyError, TypeError, ValueError, OverflowError, OSError):
            raise Stop(f'N/A·BAD-REPLY ({date}: a result with no readable `t`)')
        if got != date and MUTANT != 'wrong-day':
            raise Stop(f'N/A·BAD-REPLY (asked {date}, a row is dated {got})')
        out[tk] = r['c']
    return out


def trading_day(api, start, tickers):
    """The newest day with rows, from `start` back at most BACK days -> (date, closes), or (None, {}). No weekend is asked."""
    for back in range(BACK + 1):
        d = start - dt.timedelta(days=back)
        if d.weekday() > 4:
            continue
        got = day_closes(api, d, tickers)
        if got is not None:
            return d, got
        if MUTANT == 'holiday-invented':
            for older in range(1, BACK + 1):
                p = d - dt.timedelta(days=older)
                if p.weekday() < 5:
                    url = f'https://{HOST}{DAY_PATH}{p}?adjusted=false'
                    res = {r['T']: r['c'] for r in api.get(url).get('results') or []}
                    if res:
                        return d, {t: res[t] for t in tickers if t in res}
    return None, {}


def month_end_days(day, months):
    out = []
    first = day.replace(day=1)
    for _ in range(months):
        end = first - dt.timedelta(days=1)
        out.append(pi.last_trading_day(end))
        first = end.replace(day=1)
    return out


def fetch_splits(api, start, end, tickers):
    """-> {(ticker, date): ratio (new shares per old)} for the asked tickers"""
    url = f'https://{HOST}{SPLIT_PATH}?' + urllib.parse.urlencode(
        {'execution_date.gte': start.isoformat(), 'execution_date.lte': end.isoformat(), 'limit': 5000})
    if MUTANT == 'ticker-in-url':
        url += '&ticker.any_of=' + ','.join(tickers)
    out = {}
    for _ in range(PAGES):
        reply = api.get(url)
        rows = reply.get('results', [])
        if not isinstance(rows, list):
            raise Stop('N/A·BAD-REPLY (splits: no list of results)')
        for r in rows:
            if not isinstance(r, dict) or not isinstance(r.get('ticker'), str):
                raise Stop('N/A·BAD-REPLY (splits: a result with no ticker)')
            if r['ticker'] not in tickers:
                continue
            try:
                d = pi.day(r['execution_date'])
                if not number(r['split_from']) or not number(r['split_to']) or not start <= d <= end:
                    raise ValueError
                ratio = float(f'{r["split_to"] / r["split_from"]:.12g}')
                if not pi.SPLIT_RANGE[0] <= ratio <= pi.SPLIT_RANGE[1]:
                    raise ValueError
            except (KeyError, TypeError, ValueError):
                raise Stop(f'N/A·BAD-REPLY (splits: a split of {r["ticker"]} cannot be read)')
            if out.setdefault((r['ticker'], d), ratio) != ratio:
                raise Stop(f'N/A·CONFLICT (two different splits of {r["ticker"]} on {d})')
        nxt = reply.get('next_url')
        if not nxt:
            return out
        p = urllib.parse.urlsplit(nxt if isinstance(nxt, str) else '')
        if (p.scheme != 'https' or p.netloc != HOST) and MUTANT != 'foreign-next-url':
            raise Stop('N/A·REDIRECT (splits: `next_url` names another host or scheme; it is not followed)')
        url = nxt
    raise Stop('N/A·BAD-REPLY (splits: too many pages)')


def check_target(path):
    """refuse a target that git would see: inside a checkout, only an ignored path is written"""
    if MUTANT == 'tracked-target':
        return
    if '.git' in path.parts:
        raise Stop('N/A·TRACKED (the target is inside a .git folder)')
    if not any((p / '.git').exists() for p in path.parents):
        return
    here = next(p for p in path.parents if p.is_dir())
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    try:
        rc = subprocess.run(['git', '-C', str(here), 'check-ignore', '-q', str(path)], env=env,
                            capture_output=True, timeout=30).returncode
    except (OSError, subprocess.SubprocessError):
        rc = None
    if rc != 0:
        raise Stop(f'N/A·TRACKED ({path} is inside a git checkout and git does not ignore it: add it to .gitignore, '
                   'or name another --out)')


def compose(old_text, old, rows, splits, as_of, checked):
    """the new file text. rows: [(ticker, date, close, class)] to add; splits: {(ticker, date): ratio} to add"""
    nl = '\r\n' if '\r\n' in old_text else '\n'
    any_split = bool(splits or old and old['splits'])
    new_splits = [f'# split: {tk},{d},{r:.12g}' for (tk, d), r in sorted(splits.items())]
    if old is None:
        lines = [f'# as_of: {as_of}', f'# origin: {ORIGIN}', '# basis: unadjusted', '# currency: USD',
                 f'# splits: {"listed" if any_split else "none"}', *new_splits, checked, 'ticker,date,close,class']
    else:
        lines = []
        for ln in old_text.splitlines():
            key = ln.strip()[1:].split(':', 1)[0].strip() if ln.strip().startswith('#') and ':' in ln else None
            if ln.strip().startswith(CHECKED):
                continue
            if key == 'as_of':
                lines.append(f'# as_of: {as_of}')
            elif key == 'origin' and rows and 'quote_fetch.py' not in ln:
                lines.append(f'{ln.rstrip()}; added rows: {ORIGIN}')
            elif key == 'splits':
                lines += [f'# splits: {"listed" if any_split else "none"}', *new_splits, checked]
            else:
                lines.append(ln)
    lines += [f'{tk},{d},{close!r},{cls}' for tk, d, close, cls in rows]
    return nl.join(lines) + nl


def write(path, text):
    """atomic, mode 600, and only what price_inputs.py's own reader accepts"""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.prices-', suffix='.tmp', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
            f.write(text)
        os.chmod(tmp, 0o600)
        pi.read_prices(tmp)
        os.replace(tmp, path)
    except pi.PriceFileError as e:
        raise Stop(f'N/A·CONFLICT (the new file would not be accepted by the reader: {e})')
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def fetch(a, api, say):
    path = Path(a.out).expanduser().resolve() if a.out else (ROOT / 'INPUTS/prices.csv').resolve()
    check_target(path)
    try:
        old = pi.read_prices(path)
        old_text = path.read_bytes().decode('utf-8-sig') if old else ''
    except pi.PriceFileError as e:
        raise Stop(f'the file there cannot be read: {e}')
    if old and old['head']['basis'] != 'unadjusted':
        raise Stop('N/A·CONFLICT (the file there is not `basis: unadjusted`; these closes are as traded)')
    if old and old['head']['currency'] != 'USD':
        raise Stop('N/A·CONFLICT (the file there is not in USD)')
    names = a.tickers.split(',') if a.tickers is not None else sorted(old['rows']) if old else []
    tickers = list(dict.fromkeys(t.strip().upper() for t in names if t.strip()))
    if not tickers or not all(pi.TICKER.match(t) for t in tickers):
        raise Stop('name the tickers with --tickers EX-AAA,EX-BBB (letters, digits, "." and "-"), or give a prices.csv that has rows')
    if not 0 <= a.months <= 24:
        raise Stop('--months is 0 to 24')
    today = dt.datetime.fromtimestamp(api.clock.wall(), NY).date()
    try:
        asked = pi.day(a.date) if a.date else today - dt.timedelta(days=1)
    except ValueError:
        raise Stop('--date is YYYY-MM-DD')
    if asked >= today:
        asked = today - dt.timedelta(days=1)
        say(f'--date is not a finished day yet: taking days up to {asked}')

    newest, closes = trading_day(api, asked, tickers)
    if newest is None:
        raise Stop(f'N/A·NOTFOUND (no trading day with rows in the {BACK + 1} days up to {asked})')
    days, notes, short = {newest: closes}, [], False
    for want in month_end_days(newest, a.months):
        try:
            got, found = trading_day(api, want, tickers)
        except Stop as e:
            if e.status != 403:
                raise
            notes.append(f'{want}: not fetched, {e}')
            short = True
            continue
        if got is None:
            notes.append(f'{want}: not found, no rows in the {BACK + 1} days up to it')
            short = True
            continue
        if got != want:
            notes.append(f'{got}: taken for {want}, which had no rows; the reader will not count it as that month\'s end')
            short = True
        days[got] = found

    try:
        start = today.replace(year=today.year - 2) + dt.timedelta(days=1)
    except ValueError:                                  # 29 February
        start = today - dt.timedelta(days=729)
    try:
        found_splits = fetch_splits(api, start, today, tickers)
        checked = f'{CHECKED} {start} to {today}; an earlier split was not checked'
    except Stop:
        if MUTANT != 'split-silent':
            raise
        found_splits, checked = {}, '#'
    if MUTANT == 'split-silent':
        checked = '#'

    rows, differ, missing = [], [], []
    have = old['rows'] if old else {}
    for tk in tickers:
        classes = {r['class'] for r in have.get(tk, [])}
        for d in sorted(days):
            mine = [r for r in have.get(tk, []) if r['date'] == d]
            got = days[d].get(tk)
            if got is None:
                if not mine:
                    missing.append(f'{tk} {d}')
            elif mine and MUTANT != 'user-row-overwritten':
                differ += [f'{tk} {d}: the file says {r["close"]!r}, Massive says {got!r}; yours is kept'
                           for r in mine if not math.isclose(r['close'], got, rel_tol=1e-9)]
            elif len(classes) > 1:
                missing.append(f'{tk} {d} (your rows name several share classes: which one is this?)')
            else:
                if mine:                                # only the planted fault gets here
                    old_text = old_text.replace(mine[0]['text'], f'{tk},{d},{got!r},{mine[0]["class"]}')
                else:
                    rows.append((tk, d, got, next(iter(classes), '')))
    if not any(tk in c for c in days.values() for tk in tickers):
        raise Stop('N/A·NOTFOUND (none of the symbols is in any reply: ' + ', '.join(tickers) + ')')
    add = {}
    for (tk, d), ratio in found_splits.items():
        near = [(d0, r0) for d0, r0 in (old['splits'].get(tk, []) if old else []) if abs((d - d0).days) <= 7]
        if not near:
            add[(tk, d)] = ratio
        elif (d, ratio) not in near:
            differ.append(f'split of {tk}: the file says {near[0][1]:.12g} on {near[0][0]}, Massive says {ratio:.12g} on {d}; '
                          'yours is kept')
    as_of = max([today] + ([old['head']['as_of_date']] if old else []))
    write(path, compose(old_text, old, rows, add, as_of, checked))

    say(f'wrote {path}: {len(rows)} row(s) added, {len(add)} split line(s) added')
    if MUTANT != 'split-silent':
        say(f'splits were checked from {start} to {today} only')
        older = [r['date'] for tk in tickers for r in have.get(tk, []) if r['date'] < start] + [d for d in days if d < start]
        if older:
            say(f'  the file has rows back to {min(older)}: a split before {start} is NOT checked, list it yourself')
    for ln in notes:
        say(ln)
    for ln in missing:
        say('not found (no row written): ' + ln)
    for ln in differ:
        say('differs: ' + ln)
    return 1 if missing or differ or short else 0


def run(argv, env, send=None, clock=None, out=None):
    say = lambda s: print(s, file=out or sys.stdout)
    p = argparse.ArgumentParser(prog='quote_fetch.py', description='write prices.csv from Massive daily closes')
    p.add_argument('--tickers')
    p.add_argument('--date')
    p.add_argument('--months', type=int, default=0)
    p.add_argument('--out')
    a = p.parse_args(argv)
    key = (env.get('MASSIVE_KEY') or '').strip()
    if not key:
        say(NO_KEY)
        return 2
    if not (key.isascii() and key.isprintable() and ' ' not in key):
        say('MASSIVE_KEY holds a space or a character no key has. Set it again. Nothing was requested or written.')
        return 2
    try:
        return fetch(a, Api(key, send or live_send, clock or Clock()), say)
    except Stop as e:
        say(f'nothing written: {e}')
        return 2
    except (OSError, UnicodeError) as e:
        say(f'nothing written: the file could not be read or written ({type(e).__name__})')
        return 2


# ------------------------------------------------------------------ self-test: a fake service, no network
class FakeClock:
    def __init__(self, date):
        self.t = dt.datetime(date.year, date.month, date.day, 12, tzinfo=NY).timestamp()

    def wall(self):
        return self.t

    def mono(self):
        return self.t

    def sleep(self, seconds):
        self.t += seconds


class Fake:
    """The service as the documents describe it. Invented symbols and closes."""
    MARKET = {'EXAA': 41.2, 'EXBB': 12.5, 'EXBpB': 25.0, 'EX.C': 7.0}

    def __init__(self, clock, holidays=(), **kw):
        self.clock, self.holidays, self.kw = clock, set(holidays), kw
        self.asked, self.heads, self.times = [], [], []

    def __call__(self, url, headers):
        self.asked.append(url)
        self.heads.append(headers)
        self.times.append(self.clock.mono())
        self.clock.sleep(0.2)
        if self.kw.get('boom'):
            raise ValueError(f'Invalid header value {headers["Authorization"]!r}')
        if self.kw.get('statuses'):
            code = self.kw['statuses'].pop(0)
            if code != 200:
                return code, {'Location': 'https://elsewhere.example/x'}, b''
        u = urllib.parse.urlsplit(url)
        if u.path == SPLIT_PATH or u.netloc != HOST and DAY_PATH not in u.path:
            if self.kw.get('split_code'):
                return self.kw['split_code'], {}, b''
            pages = self.kw.get('split_pages') or [[]]
            n = int(dict(urllib.parse.parse_qsl(u.query)).get('cursor', 0))
            reply = {'status': 'OK', 'results': pages[n] if n < len(pages) else []}
            if n + 1 < len(pages):
                reply['next_url'] = f'{self.kw.get("next_base", "https://" + HOST)}{SPLIT_PATH}?cursor={n + 1}'
            return 200, {}, json.dumps(reply).encode()
        d = dt.date.fromisoformat(u.path.rsplit('/', 1)[1]) if DAY_PATH in u.path else None
        if d is None:                                   # a redirect's target
            return 200, {}, json.dumps({'status': 'OK', 'adjusted': False, 'resultsCount': 0}).encode()
        if d < self.kw.get('plan_from', dt.date.min):
            return 403, {}, b''
        shown = d + dt.timedelta(days=self.kw.get('shift', 0))
        t = int(dt.datetime(shown.year, shown.month, shown.day, 16, tzinfo=NY).timestamp() * 1000)
        rows = [] if d in self.holidays or d.weekday() > 4 else [{'T': k, 'c': v, 't': t} for k, v in self.MARKET.items()]
        rows += self.kw.get('extra', [])
        reply = {'status': self.kw.get('word', 'OK'), 'adjusted': self.kw.get('adjusted', False), 'resultsCount': len(rows)}
        if rows:
            reply['results'] = rows
        return 200, {}, json.dumps(reply).encode()


def selftest():
    bad = []
    key = 'SECRETKEY0123456789'
    today = dt.date(2026, 12, 23)                       # a Wednesday; yesterday is the 22nd
    keep = tempfile.TemporaryDirectory()
    tmp = Path(keep.name).resolve()
    count = [0]

    def expect(label, cond, got=''):
        if not cond:
            bad.append(f'{label}: {got}')

    def go(args, text=None, path=None, env=None, **kw):
        count[0] += 1
        path = path or tmp / f'{count[0]}' / 'prices.csv'
        if text is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        clock = FakeClock(today)
        fake = Fake(clock, **kw)
        out = io.StringIO()
        with contextlib.redirect_stderr(out):
            try:
                rc = run(args + ['--out', str(path)], {'MASSIVE_KEY': key} if env is None else env, fake, clock, out)
            except Exception as e:  # noqa: BLE001  (a crash is a failed case, not a traceback)
                rc = f'{type(e).__name__}: {e}'
        written = path.read_text() if path.exists() else None
        read = None
        if written is not None:
            try:
                read = pi.read_prices(path)
            except pi.PriceFileError as e:
                read = str(e)
        return rc, out.getvalue(), written, read, fake, path

    two = ['--tickers', 'EXAA,EXBB']
    rc, out, text, read, fake, path = go(two + ['--months', '3'])
    expect('a clean run is exit 0', rc == 0, (rc, out))
    expect('the reader accepts the file', isinstance(read, dict), read)
    if isinstance(read, dict):
        expect('four days for each ticker, the month ends as the reader names them',
               [r['date'].isoformat() for r in read['rows'].get('EXAA', [])] ==
               ['2026-09-30', '2026-10-30', '2026-11-30', '2026-12-22'], read['rows'])
        expect('header', read['head']['splits'] == 'none' and read['head']['basis'] == 'unadjusted'
               and 'Massive' in read['head']['origin'] and HOST + DAY_PATH in read['head']['origin'], read['head'])
    expect('mode 600', path.exists() and stat.S_IMODE(path.stat().st_mode) == 0o600)
    expect('no ticker in any request', not any('EXAA' in u or 'EXBB' in u or 'ticker' in u for u in fake.asked), fake.asked)
    expect('no key in any url or file', not any(key in u or 'apiKey' in u for u in fake.asked) and key not in (text or ''), fake.asked[:1])
    expect('the key goes in the header', all(h.get('Authorization') == f'Bearer {key}' for h in fake.heads))
    expect('unadjusted closes asked for', all('adjusted=false' in u for u in fake.asked if DAY_PATH in u))
    expect('the checked split range is said', '2024-12-24 to 2026-12-23' in (text or '') and 'from 2024-12-24' in out, (text, out))
    slow = go(two + ['--months', '12'])[4]
    expect('at most 5 requests a minute', len(slow.times) == 14 and all(b - a >= 60 for a, b in zip(slow.times, slow.times[5:])),
           slow.times[:7])

    rc, out, text, _, fake, _ = go(two, env={})
    expect('no key: exit 2, no request, how to get one', rc == 2 and not fake.asked and text is None and 'massive.com' in out, (rc, out))
    rc, out, text, _, fake, _ = go(two, boom=True)
    expect('a failure never prints the key', rc == 2 and text is None and key not in out, (rc, out))

    for code in (301, 302, 307):
        rc, out, text, _, fake, _ = go(two, statuses=[code])
        expect(f'{code} is not followed', rc == 2 and len(fake.asked) == 1 and text is None, (rc, fake.asked))
    moved = NoRedirect().redirect_request(urllib.request.Request(f'https://{HOST}/x', headers={'Authorization': 'x'}),
                                          None, 302, 'm', {}, 'https://elsewhere.example/x')
    expect('the live transport does not follow a redirect',
           moved is None and any(isinstance(h, NoRedirect) for h in opener().handlers), moved)

    rc, out, text, _, fake, _ = go(two, statuses=[429, 200, 200])
    expect('one 429 is waited for', rc == 0 and fake.times[1] - fake.times[0] >= 60, (rc, out, fake.times))
    rc, out, text, _, fake, _ = go(two, statuses=[429, 429])
    expect('a second 429 stops', rc == 2 and len(fake.asked) == 2 and 'RATE-LIMIT' in out and text is None, (rc, out))

    for label, kw in (('adjusted true', {'adjusted': True}), ('adjusted absent', {'adjusted': None}),
                      ('status DELAYED', {'word': 'DELAYED'}), ('another day', {'shift': -1}),
                      ('a symbol twice', {'extra': [{'T': 'EXAA', 'c': 1, 't': 0}]})):
        rc, out, text, _, _, _ = go(two, **kw)
        expect(f'refused: {label}', rc == 2 and text is None, (rc, out))
    for label, close in (('zero', 0), ('NaN', float('nan')), ('text', '9')):       # one bad row among thousands
        odd = {'extra': [{'T': 'EXZ', 'c': close, 't': 0}]}
        rc, out, text, _, _, _ = go(['--tickers', 'EXAA,EXZ'], **odd)
        expect(f'refused: a {label} close of an asked ticker', rc == 2 and text is None, (rc, out))
        rc, out, text, _, _, _ = go(two, **odd)
        expect(f'a {label} close of a company nobody asked for stops nothing', rc == 0 and 'EXZ' not in (text or 'EXZ'), (rc, out))

    rc, out, text, read, fake, _ = go(two, holidays=[dt.date(2026, 12, 22)])
    expect('a holiday steps back and is not invented', rc == 0 and isinstance(read, dict)
           and [r['date'].isoformat() for r in read['rows']['EXAA']] == ['2026-12-21'], (rc, text))
    rc, out, text, _, fake, _ = go(two, holidays=[today - dt.timedelta(days=n) for n in range(1, 9)])
    expect('at most 6 days back', rc == 2 and text is None and len(fake.asked) == 5, (rc, fake.asked))
    rc, out, text, _, fake, _ = go(two + ['--date', '2027-03-01'])
    expect('a future date is cut to yesterday', rc == 0 and fake.asked[0].split('?')[0].endswith('2026-12-22'), fake.asked[:1])

    rc, out, text, read, _, _ = go(['--tickers', 'EXAA,EXBPB,EXC,GONE'])
    expect('only the exact symbol is taken', rc == 1 and isinstance(read, dict) and set(read['rows']) == {'EXAA'}
           and all(f'{t} 2026-12-22' in out for t in ('EXBPB', 'EXC', 'GONE')), (rc, out, text))
    rc, out, text, _, _, _ = go(['--tickers', 'GONE'])
    expect('nothing found writes nothing', rc == 2 and text is None, (rc, text))

    mine = ('# as_of: 2026-12-22\n# origin: my broker\n# my own note\n# basis: unadjusted\n# currency: USD\n# splits: none\n'
            '# cusip: EXAA=123456789\nticker,date,close,class\nEXAA,2026-10-30,39.0,A\nEXAA,2026-12-22,40.0,A\n')
    rc, out, text, read, _, _ = go(['--months', '2'], text=mine)
    text = text or ''
    expect('a differing row is kept and reported, exit 1', rc == 1 and 'EXAA,2026-12-22,40.0,A\n' in text
           and 'EXAA,2026-12-22,41.2' not in text and 'differs: EXAA 2026-12-22' in out, (rc, out, text))
    expect('comments, rows and class are kept', all(s in text for s in ('# my own note\n', '# cusip: EXAA=123456789\n',
           'EXAA,2026-10-30,39.0,A\n', 'EXAA,2026-11-30,41.2,A\n', 'my broker; added rows: Massive')), text)
    expect('the merged file is accepted', isinstance(read, dict) and read['head']['as_of'] == '2026-12-23', read)
    for label, a, b in (('split-adjusted', 'basis: unadjusted', 'basis: split-adjusted'), ('not USD', 'USD', 'EUR')):
        rc, out, text, _, fake, _ = go([], text=mine.replace(a, b))
        expect(f'a {label} file is refused before any request', rc == 2 and not fake.asked and text == mine.replace(a, b), (rc, out))

    def split(tk, d, a, b):
        return {'ticker': tk, 'execution_date': d, 'split_from': a, 'split_to': b, 'adjustment_type': 'forward_split'}
    pages = [[split('OTHER', '2026-03-02', 1, 2)], [split('EXAA', '2026-05-04', 1, 4), split('EXBB', '2026-06-01', 3, 1)]]
    rc, out, text, read, fake, _ = go(two, split_pages=pages)
    expect('splits of your tickers only, over two pages', rc == 0 and isinstance(read, dict) and read['head']['splits'] == 'listed'
           and read['splits'] == {'EXAA': [(dt.date(2026, 5, 4), 4.0)], 'EXBB': [(dt.date(2026, 6, 1), 0.333333333333)]},
           (rc, out, text))
    for base in ('https://elsewhere.example', 'http://' + HOST):
        rc, out, text, _, fake, _ = go(two, split_pages=pages, next_base=base)
        expect(f'next_url at {base} is not followed', rc == 2 and text is None
               and not any(u.startswith(base) for u in fake.asked), (rc, fake.asked))
    rc, out, text, _, _, _ = go(two, split_code=403)
    expect('no splits read, no file saying none', rc == 2 and text is None, (rc, out, text))
    rc, out, text, _, _, _ = go(two + ['--months', '3'], plan_from=dt.date(2026, 10, 1))
    expect('a day outside the plan is said, the rest written', rc == 1 and '2026-09-30: not fetched' in out
           and 'EXAA,2026-10-30' in (text or ''), (rc, out))

    repo = tmp / 'repo'
    repo.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    subprocess.run(['git', 'init', '-q', str(repo)], env=env, check=True, capture_output=True)
    (repo / '.gitignore').write_text('INPUTS/prices.csv\n')
    rc, out, text, _, fake, _ = go(two, path=repo / 'open.csv')
    expect('a target git would see is refused before any request', rc == 2 and text is None and not fake.asked, (rc, out))
    rc, out, text, _, _, _ = go(two, path=repo / 'INPUTS/prices.csv')
    expect('an ignored target is written', rc == 0 and text is not None, (rc, out))

    keep.cleanup()
    for m in bad:
        print('  ' + m[:300])
    print(f'selftest FAIL: {len(bad)} wrong' if bad else 'selftest ok: quote_fetch')
    return 1 if bad else 0


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--selftest' in args:
        if '--mutant' in args:                          # planted faults exist only inside the self-test
            MUTANT = args[args.index('--mutant') + 1]
            if MUTANT not in MUTANTS:
                print(f'unknown mutant {MUTANT!r}')
                sys.exit(2)
        sys.exit(selftest())
    sys.exit(run(args, os.environ))
