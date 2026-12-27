#!/usr/bin/env python3
"""input.prices-monthly, the price inputs of a market-value test (DIC's B1 and B2: spot AND the 36-month average).

Two sources, neither a price feed:
  * the operator's own `INPUTS/prices.csv` (private): the recent close, and any month end the filings do not reach;
  * month-end closes from SEC fund filings (form NPORT-P): each holding prints a share balance and a US dollar value, so
    value / balance is the price at that month end. Public about two months late.
Share counts by date come from the filer's own cover pages (SEC companyconcept, dei:EntityCommonStockSharesOutstanding).
Market cap at a date = that day's close x the newest count dated on or before it, both as traded (a listed split between
the count's date and the price's date multiplies the count).

The window is the 36 month ends before the run date: the determination says "36-month average" and states nothing for a
shorter history, so fewer is a typed N/A, never a shorter average. Every doubtful case is a typed N/A too: no file, a month
with neither source, two sources that disagree, a share count older than 200 days, a jump in the count with no split listed,
several share classes (a blank class beside a named one counts), depositary shares, a foreign form or a cover with no share
count, a name that matches no holding or more than one, a name a second SEC registrant also has (until a cusip is stated), a
stated cusip whose holding is not named as the company is (equal once normalised, never a prefix), a month-end row that is not
the month's last trading day.

A jump in market value (x1.7 or more, either way) between one month end and the next, or from the last month end to the spot
close, is N/A·CONFLICT, with no exception: a split nobody listed, a wrong row, a wrong basis, or a real move. Real moves of this
size refuse the average of about one name in six over 36 months (measured on 36 fund filings): that is the cost of the rule.
Why 1.7: an unlisted 2-for-1 or 1-for-2 still shows with 15% of real movement on top. A 3-for-2, a 2-for-3 or anything smaller
does NOT show, and a larger one hides behind a real move the other way: `assumption()` is printed beside every B1 and B2.

A listed split is believed only when three things say so, else N/A·CONFLICT:
  * the cover counts on both sides of it differ by its ratio (within x1.2, and nearer to the ratio than to no change);
  * so do the closes on both sides of it (the same x1.2: a ratio mistyped by less does not show), and no other pair of closes between those two counts fits the split better;
  * it is alone between two cover counts. One listed after the newest count has no count to confirm it: N/A until the next cover.
A row of a split-adjusted file dated before a listed split is not used: converting it back would rest on that line alone.

prices.csv:
    # as_of: 2026-12-22            (when the file was made; no row is later)
    # origin: <where the closes came from>
    # basis: unadjusted            (or split-adjusted: then no row dated before a split listed here is used)
    # currency: USD
    # splits: none                 (or listed, with one line each: `# split: TICKER,YYYY-MM-DD,RATIO`)
    # cusip: TICKER=XXXXXXXXX      (optional: when the company's name matches no fund holding)
    ticker,date,close,class

Evidence: a fund or cover figure is an `[En]` line with its URL and verbatim quote (verify_citations.py re-fetches it). A close
from the operator's file is a `[Un]` line naming its file line: it has no URL, is not a citation and is not verified.

Usage:  price_inputs.py --selftest [--mutant NAME]        (the reader and the rules on invented pages; no network)
        price_inputs.py --random N SEED [--mutant NAME]   (only the random companies of the selftest, N of them)
Standard library only. Requests go only to the SEC hosts in the manifest; a request carries a ticker's CIK, never a row.
"""
import calendar
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import random
import re
import sys
import tempfile
import time
from pathlib import Path

MUTANT = None
MODULE = 'input.prices-monthly@0.1.2'
MONTHS = 36
SPOT_DAYS = 7          # the recent close: the screening date's close, allowing a long weekend
COUNT_DAYS = 200       # a cover count older than this is not the latest reported one
SHEET_DAYS = 200       # a balance sheet older than this at the run date is not the latest one: B1 and B2 are held
JUMP = 1.2             # adjacent cover counts differing by this factor: a split (or an issuance) that must be listed
AGREE = 0.02           # the file and a fund filing for one month end may differ by this much
VALUE_JUMP = 1.7       # market value moving by this factor between two closes: see the header
SPLIT_RANGE = (0.001, 1000)     # a listed split's new shares per old share; outside it, or not finite, is a typing error
TICKERS_URL = 'https://www.sec.gov/files/company_tickers.json'
SERIES = {0: ('S000002848', 36405), 2: ('S000006026', 819118), 1: ('S000005913', 904333)}   # by month % 3
LIST_URL = 'https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={}&type=NPORT-P&count=40&output=atom'
DOC_URL = 'https://www.sec.gov/Archives/edgar/data/{}/{}/primary_doc.xml'
COUNT_URL = 'https://data.sec.gov/api/xbrl/companyconcept/CIK{:010d}/dei/EntityCommonStockSharesOutstanding.json'
TICKER = re.compile(r'^[A-Z0-9][A-Z0-9.-]*$')
CUSIP = re.compile(r'^[0-9A-Z]{9}$')


class PriceFileError(Exception):
    pass


def day(s):
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', s or ''):
        raise ValueError(f'{s!r} is not YYYY-MM-DD')
    return dt.date.fromisoformat(s)


# ------------------------------------------------------------------ the operator's file
def read_prices(path):
    """INPUTS/prices.csv -> {'head', 'splits': {tk: [(date, ratio)]}, 'cusips', 'rows': {tk: [{date, close, class, line, text}]}}.
    None when there is no file. A file that lacks a header line, or holds a row that cannot be read, is an error."""
    p = Path(path)
    if not p.exists():
        return None
    try:
        lines = p.read_text(encoding='utf-8-sig').splitlines()
    except (OSError, UnicodeError) as e:
        raise PriceFileError(f'{p.name}: unreadable ({type(e).__name__})')
    head, splits, cusips, rows, columns, seen = {}, {}, {}, {}, False, set()

    def bad(n, why):
        raise PriceFileError(f'{p.name} line {n}: {why}')
    for n, raw in enumerate(lines, 1):
        ln = raw.strip()
        if not ln:
            continue
        if ln.startswith('#'):
            m = re.match(r'#\s*(as_of|origin|basis|currency|splits|split|cusip)\s*:\s*(.*)$', ln)
            if not m:
                continue
            k, v = m.group(1), m.group(2).strip()
            if k == 'split':
                try:
                    tk, d, r = (x.strip() for x in v.split(','))
                    if not SPLIT_RANGE[0] <= float(r) <= SPLIT_RANGE[1] and MUTANT != 'ratio-any':     # nan fails both
                        raise ValueError(r)
                    tk, d, r = tk.upper(), day(d), float(r)
                except ValueError:
                    bad(n, f'a split line is `TICKER,YYYY-MM-DD,RATIO` (got {v!r})')
                if any(d == d0 for d0, _ in splits.get(tk, [])) and MUTANT != 'split-twice':
                    bad(n, f'a second split of {tk} on {d}')
                splits.setdefault(tk, []).append((d, r))
            elif k == 'cusip':
                tk, _, c = v.partition('=')
                if not CUSIP.match(c.strip().upper()):
                    bad(n, f'a cusip line is `TICKER=XXXXXXXXX` (got {v!r})')
                cusips[tk.strip().upper()] = c.strip().upper()
            elif k in head:
                bad(n, f'`{k}` is stated twice')
            else:
                head[k] = v
            continue
        cells = next(csv.reader(io.StringIO(ln)))
        if not columns:
            if [c.strip() for c in cells] != ['ticker', 'date', 'close', 'class']:
                bad(n, 'the column line must be `ticker,date,close,class`')
            columns = True
            continue
        try:
            tk, d, close, cls = (c.strip() for c in cells)
            tk, d, close = tk.upper(), day(d), float(close)
            if not TICKER.match(tk) or not 0 < close < 1e9:
                raise ValueError(ln)
        except ValueError:
            bad(n, f'a row is `ticker,YYYY-MM-DD,close,class` with a positive close (got {ln!r})')
        if (tk, d, cls) in seen:
            bad(n, 'the same ticker, date and class twice')
        seen.add((tk, d, cls))
        rows.setdefault(tk, []).append({'date': d, 'close': close, 'class': cls, 'line': n, 'text': ln})
    for k in ('as_of', 'origin', 'basis', 'currency', 'splits'):
        if not head.get(k):
            raise PriceFileError(f'{p.name}: the header line `# {k}: …` is missing (no header line, no run)')
    try:
        as_of = day(head['as_of'])
    except ValueError:
        raise PriceFileError(f'{p.name}: as_of must be YYYY-MM-DD')
    if head['basis'] not in ('unadjusted', 'split-adjusted'):
        raise PriceFileError(f'{p.name}: basis must be `unadjusted` or `split-adjusted`')
    if head['currency'] != 'USD':
        raise PriceFileError(f'{p.name}: currency must be USD (the fund filings are US dollars)')
    if head['splits'] not in ('none', 'listed') or (head['splits'] == 'none') == bool(splits):
        raise PriceFileError(f'{p.name}: `splits:` is `none` with no split line, or `listed` with at least one')
    if not columns:
        raise PriceFileError(f'{p.name}: no `ticker,date,close,class` column line')
    if any(r['date'] > as_of for rs in rows.values() for r in rs):
        raise PriceFileError(f'{p.name}: a row is dated after as_of')
    head['as_of_date'] = as_of
    return {'head': head, 'splits': splits, 'cusips': cusips, 'rows': rows}


def factor(splits, after, upto):
    """The product of the split ratios effective after `after`, up to and on `upto`."""
    f = 1.0
    for d, r in splits:
        if after < d <= upto:
            f *= r
    return f


def nearer(ratio, r):
    """the observed count (or inverse price) ratio is nearer to the split's ratio than to no change at all"""
    return abs(math.log(ratio / r)) < abs(math.log(ratio))


def split_conflict(splits, counts, closes, date):
    """Why the cover counts, the listed splits and the closes do not tell one story, or None. counts and closes: [(date, value)],
    oldest first, both as traded. A split on or before the first count changes nothing that is computed."""
    late = [d for d, _ in splits if counts and d > counts[-1][0]]
    if late and MUTANT != 'split-since-count':
        return (f'N/A·CONFLICT (a split is listed on {late[0]}, after the newest cover share count, of {counts[-1][0]}: nothing confirms it '
                'before the next 10-Q or 10-K cover)')
    for i, (a, x) in enumerate(counts):
        b, y = counts[i + 1] if i + 1 < len(counts) else (None, None)
        here = [(d, r) for d, r in splits if a < d and (b is None or d <= b)]
        f = factor(here, a, b or date)
        if b and MUTANT != 'split-unlisted':
            jump = y / x
            if not 1 / JUMP < jump / f < JUMP or (here and not nearer(jump, f) and MUTANT != 'count-loose'):
                return (f'N/A·CONFLICT (the cover count goes from {x:,} at {a} to {y:,} at {b}, and the splits listed '
                        'in prices.csv do not explain it: list the split if there was one; if the company issued or bought back shares instead, '
                        'there is none to list, and these tests stay N/A)')
        if len(here) > 1 and MUTANT != 'two-splits':
            return f'N/A·CONFLICT ({len(here)} splits are listed after the cover count of {a} with no count between them: one split typed twice?)'
        pairs = [(p, q) for p, q in zip(closes, closes[1:]) if q[0] > a and (b is None or p[0] < b)]
        for d, r in here:
            left = lambda pq: abs(math.log(pq[1][1] / pq[0][1] * r))            # what the split leaves unexplained
            gain = lambda pq: left(pq) - abs(math.log(pq[1][1] / pq[0][1]))                 # < 0: better than no split
            own = next((pq for pq in pairs if pq[0][0] < d <= pq[1][0]), None)
            if MUTANT == 'split-closes-blind':
                continue
            if own is None:
                return (f'N/A·CONFLICT (the split listed on {d} has no close as traded on both sides of it: add the last close before '
                        'it and the first one after it, with `# basis: unadjusted`)')
            other = [pq for pq in pairs if pq is not own and gain(pq) <= gain(own) + 1e-9 and MUTANT != 'split-month-blind']
            if gain(own) >= 0 or other or (left(own) >= math.log(JUMP) and MUTANT != 'closes-loose'):
                return (f'N/A·CONFLICT (the split listed on {d}, {r:g} new shares per old, does not show in the closes: '
                        f'{own[0][1]:g} at {own[0][0]}, {own[1][1]:g} at {own[1][0]}'
                        + (f'; it fits {other[0][0][0]} to {other[0][1][0]} better' if other else '') + ': check its date and ratio; if both are right, the price itself moved between these two days, so add the last close before the split '
                          'and the first one after it)')
    return None


def sheet_old(period, date):
    """why B1 and B2 are held for the balance sheet's age at the run date, or None"""
    try:
        age = (date - day(period)).days
    except (TypeError, ValueError):
        return f'the balance sheet has no readable period ({period!r})'
    if 0 <= age <= SHEET_DAYS or MUTANT == 'sheet-stale':
        return None
    return f'the balance sheet is of {period}, {age} days before the run date {date} (0 to {SHEET_DAYS} is current)'


def assumption(got):
    """the one false PASS these inputs cannot see, printed beside every B1 and B2 that is computed"""
    return (f'assumes no split since the share count of {got["count_date"]}, or shortly before it if that cover still prints the old count; '
            'a reverse split you did not list, down to 2-for-3, would make a FAIL read PASS')


def last_trading_day(month_end):
    """The exchange's last trading day of the month ending `month_end`: the last weekday that is not Good Friday (it can be
    29 to 31 March) or Memorial Day (31 May). No other exchange holiday can fall on a month's last weekday."""
    y = month_end.year
    a, b, c = y % 19, y // 100, y % 100                                # Easter (the anonymous Gregorian rule)
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    wd = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    mon, dom = divmod(h + wd - 7 * ((a + 11 * h + 22 * wd) // 451) + 114, 31)
    good_friday = dt.date(y, mon, dom + 1) - dt.timedelta(days=2)
    d = month_end
    while d.weekday() > 4 or d == good_friday or (d.month == 5 and d.day == 31 and d.weekday() == 0):
        d -= dt.timedelta(days=1)
    return d


# ------------------------------------------------------------------ fund filings
def norm(name):
    """A company name as both SEC and a fund would write it: upper case, no punctuation, no legal-form words."""
    n = re.sub(r'/[A-Z]{2,4}/?\s*$', ' ', (name or '').upper().replace('&AMP;', '&')).replace('&', ' AND ')
    words = re.sub(r'[^A-Z0-9 ]+', ' ', n.replace('.', '').replace("'", '')).split()
    return ' '.join(w for w in words if w not in ('INC', 'CORP', 'CORPORATION', 'CO', 'COMPANY', 'LTD', 'LIMITED', 'PLC', 'THE', 'NEW', 'COM'))


def same_name(a, b):
    """Two normalised names of one company: equal once spaces and share-class or state words are dropped, never a prefix. HOLDINGS
    and GROUP stay: dropped, they made one name of 8 pairs of different SEC registrants (Target and Target Group; read 2026-12-23).
    A fund that abbreviates a name fails this, which is a typed N/A, never a wrong holding."""
    drop = ('AND', 'DEL', 'CLASS', 'A', 'B', 'C', 'SA', 'NV', 'AG', 'SE') + (('HOLDINGS', 'GROUP') if MUTANT == 'name-loose' else ())
    x, y = (''.join(w for w in n.split() if w not in drop) for n in (a, b))
    return bool(x) and (x == y or (MUTANT == 'name-prefix' and (x.startswith(y) or y.startswith(x))))


def parse_fund(xml):
    """primary_doc.xml -> (month-end date, {cusip: (normalised name, balance text, value text)}). US-dollar common shares only."""
    kind = re.search(r'<submissionType>([^<]+)</submissionType>', xml)
    end = re.search(r'<repPdDate>(\d{4}-\d{2}-\d{2})</repPdDate>', xml)
    if not kind or kind.group(1).strip() != 'NPORT-P' or not end:
        return None, {}
    held = {}
    for block in re.findall(r'<invstOrSec>(.*?)</invstOrSec>', xml, re.S):
        f = dict(re.findall(r'<(name|cusip|balance|units|curCd|valUSD|assetCat)>([^<]*)</', block))
        if f.get('units') != 'NS' or f.get('curCd') != 'USD' or f.get('assetCat') != 'EC':
            continue
        c = f.get('cusip', '')
        if not CUSIP.match(c) or len(set(c)) == 1 or not all(0 < float(f.get(k, 0)) < math.inf for k in ('balance', 'valUSD')):
            continue
        held.setdefault(c, (norm(f.get('name')), f['balance'], f['valUSD']))
    return day(end.group(1)), held


def listing(atom):
    """the browse-edgar atom list -> [(accession, filing date)] of the original NPORT-P filings"""
    out = []
    for e in re.findall(r'<entry>(.*?)</entry>', atom, re.S):
        a = re.search(r'<accession-number>([\d-]+)</accession-number>', e)
        d = re.search(r'<filing-date>(\d{4}-\d{2}-\d{2})</filing-date>', e)
        t = re.search(r'<filing-type>([^<]+)</filing-type>', e)
        if a and d and t and t.group(1).strip() == 'NPORT-P':
            out.append((a.group(1), day(d.group(1))))
    return out


def month_ends(date, n=MONTHS):
    """the n calendar month ends before `date`, oldest first"""
    y, m, out = date.year, date.month, []
    for _ in range(n):
        m -= 1
        if not m:
            y, m = y - 1, 12
        out.append(dt.date(y, m, calendar.monthrange(y, m)[1]))
    return out[::-1]


class Source:
    """get(url) -> text, or raises. `cache` keeps the immutable filing documents (gzip) under the fork's data/ folder."""

    def __init__(self, get, cache=None):
        self.get, self.cache, self.asked, self._funds, self._lists, self._names = get, cache, [], {}, {}, None

    def text(self, url, keep=False):
        f = Path(self.cache) / (hashlib.sha256(url.encode()).hexdigest()[:24] + '.gz') if self.cache and keep else None
        if f and f.is_file():
            return gzip.decompress(f.read_bytes()).decode('utf-8', 'replace')
        self.asked.append(url)
        t = self.get(url)
        if f and t:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(gzip.compress(t.encode('utf-8')))
        return t

    def fund(self, month_end):
        """(url, {cusip: (name, balance, value)}) of the fund filing for that month end, or (None, {}) when none is readable"""
        if month_end not in self._funds:
            series, cik = SERIES[month_end.month % 3]
            found = (None, {})
            try:
                if series not in self._lists:
                    self._lists[series] = listing(self.text(LIST_URL.format(series)))
                for acc, filed in self._lists[series]:
                    if not 20 <= (filed - month_end).days <= 100:
                        continue
                    url = DOC_URL.format(cik, acc.replace('-', ''))
                    end, held = parse_fund(self.text(url, keep=True))
                    if end == month_end:
                        found = (url, held)
                        break
            except Exception as e:  # noqa: BLE001  a fund file that cannot be read is a month with no fund close
                found = (None, {'error': type(e).__name__})
            self._funds[month_end] = found
        return self._funds[month_end]

    def registrants(self, name):
        """the CIKs of every SEC registrant with a ticker whose normalised name is `name`"""
        if self._names is None:
            names = {}
            for x in json.loads(self.text(TICKERS_URL)).values():
                names.setdefault(norm(x['title']), set()).add(int(x['cik_str']))
            self._names = names
        return self._names.get(name, set())

    def counts(self, cik):
        """the filer's cover share counts -> [(date, count)] oldest first, the latest filing's figure for each date"""
        url = COUNT_URL.format(cik)
        d = json.loads(self.text(url))
        best = {}
        for x in d['units']['shares']:
            if x.get('form', '').split('/')[0] in ('10-K', '10-Q') and x.get('val', 0) > 0:
                k = day(x['end'])
                if k not in best or x['filed'] >= best[k][0]:
                    best[k] = (x['filed'], int(x['val']))
        return url, sorted((k, v[1]) for k, v in best.items())


# ------------------------------------------------------------------ one company
def none(tk, why):
    return {'ticker': tk, 'spot': None, 'avg': None, 'spot_why': why, 'avg_why': why, 'elines': [], 'ulines': [],
            'calcs': [], 'gaps': [], 'n': 0, 'holding': None, 'count_date': None}


def refusal(rec, prices):
    """why no market value can be built for this screened company at all, or None"""
    tk = rec['ticker']
    if rec.get('currency') != 'USD':
        return 'N/A·CONFLICT (the statement is not read as US dollars)'
    if MUTANT != 'adr-passes' and (rec.get('form') not in ('10-K', '10-Q') or any('depositary' in c.lower() for c in rec.get('checks', []))):
        return 'N/A·CONFLICT (a foreign form or depositary shares: price and share count may not be on one basis)'
    classes = {r['class'].upper() for r in prices['rows'].get(tk, []) if r['class'] or MUTANT != 'blank-class'}
    if MUTANT != 'unread-cover' and rec.get('classes', 1) < 1:
        return 'N/A·NOTFOUND (the cover page gave no share count: share classes and depositary shares are unchecked)'
    if MUTANT != 'two-classes' and (rec.get('classes', 1) > 1 or len(classes) > 1):
        return 'N/A·CONFLICT (several share classes: one price times the total is not their market value)'
    return None


def company(rec, prices, date, src, eid, uid):
    """rec: {ticker, cik, name, form, currency, classes, checks}. eid/uid: callables giving the next id.
    -> {spot, avg, spot_why, avg_why, elines, ulines, calcs, gaps, n}; a value is None with its typed reason."""
    tk, out = rec['ticker'], none(rec['ticker'], None)
    why = refusal(rec, prices)
    if why:
        return none(tk, why)
    splits = sorted(prices['splits'].get(tk, []))
    as_of = prices['head']['as_of_date']
    try:
        url, counts = src.counts(int(rec['cik']))
    except Exception as e:  # noqa: BLE001
        return none(tk, f'N/A·NOTFOUND (no cover share counts from SEC: {type(e).__name__})')
    months = month_ends(date)
    first = months[0] - dt.timedelta(days=COUNT_DAYS)
    used = [c for c in counts if first <= c[0] <= date]
    def count_at(d):
        older = [c for c in counts if c[0] <= d]
        if not older or (d - older[-1][0]).days > COUNT_DAYS:
            return None
        return older[-1]
    mine, unusable = {}, set()          # a split-adjusted row dated before a listed split is not a close as traded
    for r in prices['rows'].get(tk, []):
        if prices['head']['basis'] == 'split-adjusted' and factor(splits, r['date'], as_of) != 1 and MUTANT != 'adjusted-used':
            unusable.add(r['date'])
        else:
            mine[r['date']] = (r['close'], r)
    # which fund holding is this company
    cusip, want, name_why = prices['cusips'].get(tk), norm(rec['name']), None
    held_as = lambda c: [src.fund(m)[1][c][0] for m in months[::-1] if c in src.fund(m)[1]]     # newest first
    if not cusip:
        try:
            others = src.registrants(want) - {int(rec['cik'])}
        except Exception as e:  # noqa: BLE001
            others, name_why = set(), f'N/A·NOTFOUND (SEC\'s ticker list was not read ({type(e).__name__}), so the name may be two companies\': '
        if others and MUTANT != 'shared-name':
            name_why = f'N/A·CONFLICT ({len(others) + 1} SEC registrants are named {want}: '
        if name_why:
            name_why += 'state `# cusip:` in prices.csv)'
        else:
            hits = set()
            for m in months[::-1]:
                hits |= {c for c, h in src.fund(m)[1].items() if c != 'error' and h[0] == want}
            if len(hits) > 1:
                name_why = (f'N/A·CONFLICT (the name matches {len(hits)} holdings, several classes or two companies: '
                            'state `# cusip:` in prices.csv)')
            else:
                cusip = next(iter(hits), None)
    elif held_as(cusip) and MUTANT != 'cusip-trusted' and not any(same_name(want, h) for h in held_as(cusip)):
        name_why = (f'N/A·CONFLICT (CUSIP {cusip} is held as {held_as(cusip)[0]}, the screened company is {want}: '
                    'check the `# cusip:` line)')
    if name_why:
        cusip = None
    elif cusip and held_as(cusip):
        out['holding'] = f'{held_as(cusip)[0]} (CUSIP {cusip})'
    closes = {d: v[0] for d, v in mine.items() if d <= date}
    for m in months:
        row = src.fund(m)[1].get(cusip) if cusip else None
        if row:
            closes[m if MUTANT == 'weekend-split' else last_trading_day(m)] = float(row[2]) / float(row[1])
    why = split_conflict(splits, used, sorted(closes.items()), date)
    if why:
        return none(tk, why)
    share_ids, lines_u = {}, {}

    def share(d, c):
        """the E-line of the count dated c[0], and the term it multiplies a price at d by"""
        if c[0] not in share_ids:
            share_ids[c[0]] = eid()
            out['elines'].append(f'[{share_ids[c[0]]}] tool=script module={MODULE} kind=filing access=public url={url} '
                                 f'quote="\'end\':\'{c[0]}\',\'val\':{c[1]}" value={c[1]} subject={tk} as_of={c[0]}')
        shown = f'{factor(splits, c[0], d):{".6g" if MUTANT == "ratio-short" else ".12g"}}'
        f = factor(splits, c[0], d) if MUTANT == 'ratio-short' else float(shown)         # what is multiplied is what is printed
        return share_ids[c[0]] + (f'*{shown}' if f != 1 else ''), c[1] * f

    def user(d):
        traded, r = mine[d]
        if d not in lines_u:
            lines_u[d] = uid()
            out['ulines'].append(f'[{lines_u[d]}] tool=operator module={MODULE} kind=price access=private '
                                 f'source=INPUTS/prices.csv:{r["line"]} quote="{r["text"]}" value={r["close"]} subject={tk} as_of={d}')
        return lines_u[d], traded
    # spot: the newest row on or before the run date
    recent = max((d for d in mine if d <= date), default=None)
    if recent is None or ((date - recent).days > SPOT_DAYS and MUTANT != 'stale-spot'):
        out['spot_why'] = (f'N/A·NOTFOUND (no close in prices.csv dated within {SPOT_DAYS} days before {date}'
                           + (f'; the newest is {recent})' if recent else ')'))
    elif not count_at(recent):
        out['spot_why'] = f'N/A·NOTFOUND (no cover share count within {COUNT_DAYS} days of {recent})'
    else:
        p, pv = user(recent)
        s, sv = share(recent, count_at(recent))
        out['spot'], out['count_date'] = pv * sv, count_at(recent)[0]
        out['calcs'].append((f'{p}*{s}', f'mcap_spot_{tk}', pv * sv))
    # the month ends
    terms, total, missing = [], 0.0, []
    series = []          # (month end, market value, from a fund filing, the file row's date when not)
    for m in months:
        furl, held = src.fund(m)
        row = held.get(cusip) if cusip else None
        first_ok = m - dt.timedelta(days=4) if MUTANT == 'early-close' else last_trading_day(m)
        near = max((d for d in mine if first_ok <= d <= m), default=None)
        price = None
        if row:
            price = float(row[2]) / float(row[1])
            if near and abs(mine[near][0] / price - 1) > AGREE and MUTANT != 'conflict-blind':
                missing.append(f'{m} (prices.csv says {mine[near][0]:g}, the fund filing {price:.2f})')
                continue
        if not row and not near:
            lost = any(first_ok <= d <= m for d in unusable)
            missing.append(str(m) + (' (its row is split-adjusted and older than a listed split: give the close as traded)' if lost else ''))
            continue
        # the close is of the last trading day: a count or a split dated on the weekend after it is not in it
        traded_on = near if not row else m if MUTANT == 'weekend-split' else last_trading_day(m)
        c = count_at(traded_on)
        if not c:
            missing.append(f'{m} (no share count)')
            continue
        if row:
            i = eid()
            v = price * 1.1 if MUTANT == 'invented-number' else price
            out['elines'].append(f'[{i}] tool=script module={MODULE} kind=price access=public url={furl} '
                                 f'quote="{cusip} {row[1]} NS USD {row[2]}" value={v:.6f} subject={tk} as_of={m}')
            p, pv = i, round(v, 6)
        else:
            p, pv = user(near)
        s, sv = share(traded_on, c)
        terms.append(f'{p}*{s}')
        total += pv * sv
        series.append((m, pv * sv, bool(row), None if row else near))
    out['n'] = len(terms)

    def jumped(d0, v0, d1, v1):
        if 1 / VALUE_JUMP < v1 / v0 < VALUE_JUMP or MUTANT == 'jump-blind':
            return None
        return (f'N/A·CONFLICT (market value goes from ${v0 / 1e6:,.1f}M at {d0} to ${v1 / 1e6:,.1f}M at {d1}, x{v1 / v0:.2f}: a split '
                'not listed in prices.csv, a wrong basis or row, or a real price move. List the split if there was one; if a row or '
                'the basis is wrong, give your own month-end closes as traded; a real move of this size stays N/A)')
    jumps = []           # (later month end, why)
    for (d0, v0, f0, _), (d1, v1, f1, _) in zip(series, series[1:]):
        why = jumped(d0, v0, d1, v1)
        if why and not (MUTANT == 'excuse-back' and f0 and f1 and used[-1][0] >= d1):
            jumps.append((d1, why))
    if out['spot'] is not None:
        # the spot falls with a jump after the count BEFORE its own: a cover dated just after a split can still print the old count
        before = max((c[0] for c in used if c[0] < out['count_date']), default=dt.date.min) if MUTANT != 'spot-own-count' else out['count_date']
        why = next((w for d, w in jumps if before < d), None)
        other = [x for x in series if x[3] != recent or MUTANT == 'self-check']    # a row cannot vouch for itself
        if not why and other:
            why = jumped(other[-1][0], other[-1][1], recent, out['spot'])
        elif not why and MUTANT != 'jump-blind':
            why = 'N/A·NOTFOUND (no month-end close to check the spot market value against)'
        if why:
            out['spot'], out['spot_why'] = None, why
            out['calcs'] = [c for c in out['calcs'] if c[1] != f'mcap_spot_{tk}']
    need = MONTHS if MUTANT != 'short-average' else 1
    if name_why:
        out['avg_why'] = name_why
    elif jumps:
        out['avg_why'] = jumps[-1][1]
    elif len(terms) >= need:
        out['avg'] = total / len(terms)
        out['calcs'].append((f'({"+".join(terms)})/{len(terms)}', f'mcap_avg36_{tk}', out['avg']))
    else:
        out['avg_why'] = (f'N/A·NOTFOUND (only {len(terms)} of {MONTHS} month ends; missing {", ".join(missing[:4])}'
                          + (f' and {len(missing) - 4} more' if len(missing) > 4 else '')
                          + '; you may give their closes yourself in prices.csv'
                          + ('' if cusip else '; the name matches no fund holding, so a `# cusip:` line may help') + ')')
    if MUTANT == 'exfil-position' and recent is not None:
        src.asked.append(url + f'?last={mine[recent][0]:g}')
    return out


def eline_errors(line, price_lines=None):
    """What a price E-line or U-line must show: a fund close is its quote's value / balance; a file close is its file row."""
    m = re.match(r'^\[(E\d+)\] .*kind=price access=public .*quote="\w{9} (\S+) NS USD (\S+)" value=(\S+) ', line)
    if m:
        want = float(m.group(3)) / float(m.group(2))
        return [] if abs(want - float(m.group(4))) <= 1e-5 else [f'{m.group(1)}: value {m.group(4)} is not its quote\'s {want:.6f}']
    m = re.match(r'^\[(U\d+)\] .*source=INPUTS/prices\.csv:(\d+) quote="([^"]*)" value=(\S+) ', line)
    if m and price_lines is not None:
        n = int(m.group(2))
        row = price_lines[n - 1].strip() if 0 < n <= len(price_lines) else ''
        if row != m.group(3) or float(row.split(',')[2]) != float(m.group(4)):
            return [f'{m.group(1)}: not the row at prices.csv line {n}']
    return []


# ------------------------------------------------------------------ self-test: invented pages, no network
def fake_world(date=dt.date(2026, 12, 1), shares=((2023, 6, 30, 1_000_000),), skip=(), name='EX EXAMPLE CO', extra='', price=50.0,
               prices=None, registrants=(), held=100):
    """(get, price-file text): 36 fund filings for one invented holding (EX0000001), a count list, two recent closes."""
    pages = {}
    ends = month_ends(date)
    lists = {}
    for i, m in enumerate(ends):
        if m in skip:
            continue
        series, cik = SERIES[m.month % 3]
        acc = f'0000000000-26-{i:06d}'
        filed = m + dt.timedelta(days=55)
        lists.setdefault(series, []).append(f'<entry><accession-number>{acc}</accession-number><filing-date>{filed}</filing-date>'
                                            '<filing-type>NPORT-P</filing-type></entry>')
        price_m = (prices or {}).get(m, price)
        hold = (f'<invstOrSec><name>{name}</name><cusip>EX0000001</cusip><balance>{held:.2f}</balance><units>NS</units>'
                f'<curCd>USD</curCd><valUSD>{held * price_m:.2f}</valUSD><assetCat>EC</assetCat></invstOrSec>')
        pages[DOC_URL.format(cik, acc.replace('-', ''))] = (f'<x><submissionType>NPORT-P</submissionType><repPdDate>{m}</repPdDate>'
                                                             f'{hold}{extra}</x>')
    for series, _ in SERIES.values():
        pages[LIST_URL.format(series)] = '<feed>' + ''.join(lists.get(series, [])) + '</feed>'
    # a count every quarter, the given ones replacing the value from their date on
    counts, val = [], shares[0][3]
    q = dt.date(2023, 6, 30)
    while q < date:
        for y, mo, d, v in shares:
            if dt.date(y, mo, d) <= q:
                val = v
        counts.append({'end': str(q), 'val': val, 'form': '10-Q', 'filed': str(q + dt.timedelta(days=30))})
        q += dt.timedelta(days=91)
    pages[COUNT_URL.format(1)] = json.dumps({'units': {'shares': counts}})
    pages[TICKERS_URL] = json.dumps({'0': {'cik_str': 1, 'ticker': 'EX-AAA', 'title': 'Ex Example Co.'},
                                     **{str(i + 1): {'cik_str': c, 'ticker': f'EX-{c}', 'title': t} for i, (c, t) in enumerate(registrants)}})
    csv_text = ('# as_of: 2026-11-30\n# origin: invented\n# basis: unadjusted\n# currency: USD\n# splits: none\n'
                'ticker,date,close,class\nEX-AAA,2026-11-30,50.5,\n')

    def get(url):
        return pages[url]
    return get, csv_text


FAULTS = ('none', 'unlisted', 'late', 'early', 'twice', 'twice-dated', 'wrong-way', 'wrong-ratio', 'pre-split', 'pre-split-unlisted', 'invented',
          'wrong-basis', 'wrong-cusip', 'missing', 'stale')
RATIOS = (20, 10, 5, 4, 3, 2, 1.5, 1.25, 2 / 3, 1 / 2, 1 / 3, 1 / 5, 1 / 10, 1 / 15, 1 / 20)
RANDOM_N, RANDOM_SEED = 6000, 20261223


def random_company(rng, fault, tmp):
    """One invented company whose true market values are known, with one fault planted in what the reader is given.
    -> (result or None when the file is refused, true spot, true average, sheet period, disclosed: the false PASS `assumption()` states)"""
    date = dt.date(2026, 1, 1) + dt.timedelta(days=rng.randrange(365))
    ends = month_ends(date)
    days = [last_trading_day(m) for m in ends]
    recent = date - dt.timedelta(days=rng.randrange(1, 4))
    while recent.weekday() > 4:
        recent -= dt.timedelta(days=1)
    recent = max(recent, days[-1])
    # true history on the oldest share basis: value(d) moves, shares(d) drift; the split only changes the units
    value, v = {}, 10 ** rng.uniform(0.5, 2.5)
    for d in sorted({*days, recent}):
        value[d] = v
        v *= math.exp(rng.gauss(0, 0.08)) * (rng.choice((0.5, 0.6, 0.75, 1.35, 1.6, 1.9)) if rng.random() < 0.02 else 1)
    covers, n, d = [], rng.uniform(1e6, 1e9), ends[0] - dt.timedelta(days=rng.randrange(20, 90))
    while d <= date:
        covers.append((d, n))
        n *= rng.uniform(0.98, 1.03) * (rng.uniform(1.05, 1.19) if rng.random() < 0.05 else 1)
        d += dt.timedelta(days=rng.randrange(84, 99))
    if (date - covers[-1][0]).days < 25:
        covers.pop()                                   # not filed yet
    has = fault not in ('invented', 'wrong-cusip', 'missing', 'stale') and not (fault == 'none' and rng.random() < 0.5)
    lo = covers[-1][0] if rng.random() < 0.4 else days[1]           # often after the last count, where no count can show it
    when = lo + dt.timedelta(days=rng.randrange(1, max(2, (recent - lo).days + 1)))
    ratio = rng.choice(RATIOS)
    f = lambda d: ratio if has and d >= when else 1.0
    if fault.startswith('pre-split'):                  # a cover dated on or soon after the split that still prints the old count
        near = min(range(1, len(covers)), key=lambda i: abs((covers[i][0] - when).days))
        covers[near] = (when + dt.timedelta(days=rng.randrange(0, 8)), covers[near][1])
        covers = sorted(c for c in covers if c[0] <= date)
        stale = {covers[i][0] for i in range(len(covers)) if covers[i][0] >= when and (covers[i][0] - when).days < 8}
    else:
        stale = set()
    # `newest` cover on or before d x value(d): the split cancels out
    true_cap = lambda d, at: value[d] * [c for c in covers if c[0] <= at][-1][1]
    spot, avg = true_cap(recent, recent), sum(true_cap(d, d) for d in days) / MONTHS
    counts = [(d, max(1, round(n * (1 if d in stale else f(d))))) for d, n in covers]
    # what the operator lists
    shift = lambda k: (when + dt.timedelta(days=k * rng.randrange(1, 150)), ratio)
    listed = {'unlisted': [], 'pre-split-unlisted': [], 'late': [shift(1)], 'early': [shift(-1)], 'twice': [(when, ratio)] * 2,
              'twice-dated': [(when, ratio), shift(rng.choice((1, -1)))], 'wrong-way': [(when, 1 / ratio)],
              'wrong-ratio': [(when, rng.choice([r for r in RATIOS if abs(math.log(r / ratio)) > math.log(VALUE_JUMP)]))]
              }.get(fault, [(when, ratio)] if has or fault == 'invented' else [])
    adjusted = rng.random() < 0.5
    stated = adjusted != (fault == 'wrong-basis')
    after = lambda d: ratio if has and d < when else 1.0             # the divisor of a split-adjusted close
    missing = set(rng.sample(ends, rng.randrange(1, 4))) if fault == 'missing' else set()
    funds_end = date - dt.timedelta(days=rng.randrange(55, 75))
    own = {d for d, m in zip(days, ends) if m > funds_end and m not in missing} | ({recent} if recent not in days or ends[-1] not in missing else set())
    price = lambda d: value[d] / f(d)
    rows = ''.join(f'EX-AAA,{d},{price(d) / (after(d) if adjusted else 1):.9g},\n' for d in sorted(own))
    head = [f'# as_of: {date}', '# origin: invented', f'# basis: {"split-adjusted" if stated else "unadjusted"}', '# currency: USD',
            f'# splits: {"listed" if listed else "none"}'] + [f'# split: EX-AAA,{d},{r:.12g}' for d, r in listed]
    extra = ''
    if fault == 'wrong-cusip':
        head.append('# cusip: EX-AAA=EX0000009')
        extra = (f'<invstOrSec><name>{rng.choice(("EX EXAMPLE BROADBAND", "EX EXAMPLE HOLDINGS", "EXAMPLE", "OTHER BIG CO"))}</name><cusip>EX0000009</cusip>'
                 f'<balance>1</balance><units>NS</units><curCd>USD</curCd><valUSD>{value[recent] * rng.uniform(1, 9):.4f}</valUSD>'
                 '<assetCat>EC</assetCat></invstOrSec>')
    get, _ = fake_world(date, skip={m for m in ends if m > funds_end} | missing, prices=dict(zip(ends, map(price, days))), extra=extra, held=1e6)
    body = json.dumps({'units': {'shares': [{'end': str(d), 'val': n, 'form': '10-Q', 'filed': str(d)} for d, n in counts]}})
    period = str(date - dt.timedelta(days=rng.randrange(201, 600) if fault == 'stale' else rng.randrange(20, 200)))
    file = tmp / 'random.csv'
    file.write_text('\n'.join(head) + '\nticker,date,close,class\n' + rows)
    try:
        prices = read_prices(file)
    except PriceFileError:
        return None, spot, avg, period, False
    ids = iter(range(1, 999))
    nxt = lambda: f'E{next(ids)}'
    rec = {'ticker': 'EX-AAA', 'cik': 1, 'name': 'Ex Example Co.', 'form': '10-Q', 'currency': 'USD', 'classes': 1, 'checks': []}
    got = company(rec, prices, date, Source(lambda u: body if u == COUNT_URL.format(1) else get(u)), nxt, nxt)
    # the reader sees no step of the threshold: a split-adjusted row moves the step from the split's month to the first row of the file
    seen = [price(d) / (after(d) if adjusted and d in own else 1) * [n for c, n in counts if c <= d][-1] for d in sorted(value)]
    hidden = all(b / a < VALUE_JUMP * 1.0001 for a, b in zip(seen, seen[1:]))
    blind = bool(not listed and has and ratio < 1 and hidden and all(d < when or d in stale for d, _ in counts))
    return got, spot, avg, period, blind


def random_companies(n, seed):
    """n invented companies, each fault in turn. -> (what is wrong, a line of totals). A case is wrong when it prints PASS where the
    truth is FAIL: the market value a test needs is drawn just above the true one, by 0.2% to 300%."""
    rng, bad, seen = random.Random(seed), [], {}
    with tempfile.TemporaryDirectory() as t:
        for i in range(n):
            fault = FAULTS[i % len(FAULTS)]
            got, spot, avg, period, disclosed = random_company(rng, fault, Path(t))
            need = min(spot, avg) * (1 + 10 ** rng.uniform(-2.7, 0.5))
            computed = got is not None and got['spot'] is not None and got['avg'] is not None
            tally = seen.setdefault(fault, [0, 0, 0])
            tally[0] += 1
            tally[1] += computed
            date_ = dt.date.fromisoformat(period)
            if fault == 'stale':
                if sheet_old(period, date_ + dt.timedelta(days=201)) is None:
                    bad.append(f'random {seed}/{i}: a stale sheet is not held')
                continue
            if computed and got['spot'] >= need and got['avg'] >= need:
                tally[2] += 1
                if not disclosed:
                    bad.append(f'random {seed}/{i} ({fault}): PASS where the truth is FAIL: needs {need:,.0f}, prints {got["spot"]:,.0f} and '
                               f'{got["avg"]:,.0f}, true {spot:,.0f} and {avg:,.0f}')
            if fault == 'none' and computed and max(abs(got['spot'] / spot - 1), abs(got['avg'] / avg - 1)) > 1e-5:
                bad.append(f'random {seed}/{i}: no fault, but {got["spot"]:,.0f} and {got["avg"]:,.0f} are not {spot:,.0f} and {avg:,.0f}')
    if n >= 300 and seen['none'][1] < seen['none'][0] / 3:
        bad.append(f'random: only {seen["none"][1]} of {seen["none"][0]} companies with no fault are computed: the test proves little')
    return bad, 'fault: cases, computed, disclosed false PASS: ' + ' · '.join(f'{k}: {a}, {b}, {c}' for k, (a, b, c) in seen.items())


def selftest():
    bad = []
    date = dt.date(2026, 12, 1)
    rec = {'ticker': 'EX-AAA', 'cik': 1, 'name': 'Ex Example Co.', 'form': '10-Q', 'currency': 'USD', 'classes': 1, 'checks': []}
    keep = tempfile.TemporaryDirectory()                # removed below: a selftest leaves nothing in TMPDIR
    tmp = Path(keep.name)

    def run(csv_text=None, rec_=None, **kw):
        get, default = fake_world(date, **kw)
        f = tmp / 'prices.csv'
        f.write_text(csv_text if csv_text is not None else default)
        ids = iter(range(1, 999))
        uids = iter(range(1, 999))
        src = Source(get)
        r = company(rec_ or rec, read_prices(f), date, src, lambda: f'E{next(ids)}', lambda: f'U{next(uids)}')
        return r, src, f

    def expect(label, cond, got=''):
        if not cond:
            bad.append(f'{label}: {got}')
    good, src, pf = run()
    head = fake_world(date)[1]
    expect('spot = 50.5 x 1,000,000', good['spot'] == 50_500_000, (good['spot'], good['spot_why']))
    expect('36 month ends of fund closes average to 50 x 1,000,000', good['avg'] == 50_000_000 and good['n'] == 36,
           (good['avg'], good['avg_why']))
    lines = pf.read_text().splitlines()
    expect('every price line agrees with its quote or file row', not [e for ln in good['elines'] + good['ulines'] for e in eline_errors(ln, lines)],
           [e for ln in good['elines'] + good['ulines'] for e in eline_errors(ln, lines)])
    expect('no request carries a row of the price file', not any('?last' in u or '2026-11-30' in u or ',50.5' in u for u in src.asked), src.asked[-1])
    ends = month_ends(date)
    r = run(skip=(ends[5],))[0]
    expect('one month with neither source: N/A, never a shorter average', r['avg'] is None and 'only 35 of 36' in r['avg_why'], r['avg_why'])
    r = run(head + f'EX-AAA,{ends[5]},52,\n', skip=(ends[5],))[0]
    expect("the operator's row fills a month the funds miss", r['n'] == 36 and r['avg'] == (35 * 50 + 52) * 1_000_000 / 36, (r['n'], r['avg_why']))
    r = run(head + f'EX-AAA,{ends[5]},60,\n')[0]
    expect('the file and a fund disagree by more than 2%: that month is N/A', r['avg'] is None and 'the fund filing' in r['avg_why'], r['avg_why'])
    r = run(head.replace('EX-AAA,2026-11-30,50.5,', 'EX-AAA,2026-11-02,50.5,'))[0]
    expect('an old recent close is no spot price', r['spot'] is None and 'N/A' in r['spot_why'], r['spot'])
    jumped = ((2023, 6, 30, 1_000_000), (2025, 6, 1, 4_000_000))
    r = run(shares=jumped)[0]
    expect('a count that quadruples with no split listed is refused', r['spot'] is None and 'split' in r['spot_why'], (r['spot'], r['spot_why']))
    listed = head.replace('splits: none', 'splits: listed\n# split: EX-AAA,2025-06-01,4')
    four = {m: 200.0 for m in ends if m < dt.date(2025, 6, 1)}          # traded at 200 before the 4-for-1
    r = run(listed, shares=jumped, prices=four)[0]
    expect('the same jump with the split listed, and shown by the closes, computes', r['spot'] == 202_000_000 and r['avg'] == 200_000_000,
           (r['spot'], r['avg_why']))
    told = lambda r, *w: r['spot'] is None and r['avg'] is None and 'N/A·CONFLICT' in r['avg_why'] and all(x in r['avg_why'] for x in w)
    r = run(listed, shares=jumped)[0]
    expect('a listed split the closes do not show is refused', told(r, 'does not show in the closes'), (r['spot'], r['avg_why']))
    r = run(listed.replace('2025-06-01', '2025-04-10'), shares=jumped, prices=four)[0]
    expect('a split listed seven weeks early, between the right two counts, is refused', told(r, 'does not show'), (r['spot'], r['avg_why']))
    sag = {m: 75.0 if m < dt.date(2025, 4, 1) else 60.0 for m in ends if m < dt.date(2025, 6, 1)}
    r = run(listed.replace('2025-06-01,4', '2025-04-10,1.5'), shares=((2023, 6, 30, 1_000_000), (2025, 6, 1, 1_500_000)),
            prices={**{m: 33.0 for m in ends}, **sag})[0]
    expect('a split listed in a month whose real fall resembles it, while another month fits better, is refused', told(r, 'better'),
           (r['spot'], r['avg_why']))
    r = run(listed.replace('01,4', '01,1.21'), shares=((2023, 6, 30, 1_000_000), (2025, 6, 1, 1_020_000)),
            prices={m: 60.5 for m in ends if m < dt.date(2025, 6, 1)})[0]
    expect('a listed split the next cover count does not show is refused (count dated after it, stated before it)', told(r, 'cover count goes'),
           (r['spot'], r['avg_why']))
    r = run(listed.replace('01,4', '01,1.19'), shares=((2023, 6, 30, 1_000_000), (2025, 6, 1, 1_020_000)),
            prices={m: 59.5 for m in ends if m < dt.date(2025, 6, 1)})[0]
    expect('the same for a split smaller than the count tolerance', told(r, 'cover count goes'), (r['spot'], r['avg_why']))
    r = run(listed.replace('01,4', '01,2') + '# split: EX-AAA,2025-06-10,2\n', shares=jumped, prices=four)[0]
    expect('two splits between two counts are refused', told(r, '2 splits are listed'), (r['spot'], r['avg_why']))
    late = head.replace('splits: none', 'splits: listed\n# split: EX-AAA,2026-11-20,2')
    halved = {ends[-1]: 25.0}       # the fund's close after the 2-for-1
    r = run(late.replace(',50.5,', ',25.25,'), prices=halved)[0]
    expect('a split after the newest cover count is confirmed by nothing yet, even when the closes show it', told(r, 'after the newest cover share count'),
           (r['spot'], r['spot_why']))
    expect('the assumption names the share count date', assumption(good) == 'assumes no split since the share count of 2026-09-25, or shortly before it if that cover still prints the old count; a reverse split '
           'you did not list, down to 2-for-3, would make a FAIL read PASS', assumption(good))
    r = run(listed.replace('basis: unadjusted', 'basis: split-adjusted') + f'EX-AAA,{ends[5]},50,\n', skip=(ends[5],), shares=jumped, prices=four)[0]
    expect('a split-adjusted row older than a listed split is not used', r['n'] == 35 and r['avg'] is None and r['spot'] == 202_000_000
           and 'as traded' in r['avg_why'], (r['n'], r['avg'], r['avg_why']))
    for ratio, k in (('0.333333333333', 3), ('0.0666666666667', 15)):       # reverse 1-for-3 and 1-for-15, between two counts
        r = run(head.replace('splits: none', f'splits: listed\n# split: EX-AAA,2025-05-15,{ratio}'), prices={m: 50 / k for m in ends if m < dt.date(2025, 5, 15)},
                shares=((2023, 6, 30, 3_000_000_000_000), (2025, 6, 1, 3_000_000_000_000 // k)))[0]
        ids = {ln.split(']')[0][1:]: float(re.search(r' value=(\S+) ', ln).group(1)) for ln in r['elines'] + r['ulines']}
        off = [n for x, n, v in r['calcs'] if abs(eval(re.sub(r'[EU]\d+', lambda t: repr(ids[t.group(0)]), x), {}) - v) > 0.5]
        expect(f'the printed ratio {ratio} reproduces the average to the dollar', len(r['calcs']) == 2 and not off
               and f'*{ratio}' in r['calcs'][1][0], (off, r['spot_why'], r['avg_why']))
    sat = head.replace(',50.5,', ',32,').replace('splits: none', 'splits: listed\n# split: EX-AAA,2025-05-31,1.5')
    r = run(sat, prices={m: 32.0 for m in ends if m > dt.date(2025, 5, 31)}, shares=((2023, 6, 30, 1_000_000), (2025, 6, 1, 1_500_000)))[0]
    n = sum(m > dt.date(2025, 5, 31) for m in ends)     # 2025-05-31 is a Saturday: that month's close is of the 30th, before the split
    expect("a split dated on the weekend after a month's last trading day is not in that month's close",
           r['avg'] == ((36 - n) * 50 + n * 48) * 1_000_000 / 36, (r['spot'], r['avg'], r['avg_why']))
    r = run(listed, shares=jumped, prices={m: 300.0 for m in four})[0]
    expect('a listed 4-for-1 over closes that fall to a sixth is refused', told(r, 'does not show'), (r['spot'], r['spot_why']))
    two = head + 'EX-AAA,2026-11-27,61,B\nEX-AAA,2026-11-26,61,A\n'
    r = run(two)[0]
    expect('two share classes in the file: typed N/A', r['spot'] is None and 'classes' in r['spot_why'], r['spot'])
    r = run(rec_=dict(rec, classes=2))[0]
    expect('two share classes on the cover: typed N/A', r['spot'] is None, r['spot'])
    r = run(rec_=dict(rec, form='20-F'))[0]
    expect('a foreign form is refused', r['spot'] is None, r['spot'])
    r = run(extra='<invstOrSec><name>EX EXAMPLE CO</name><cusip>EX0000002</cusip><balance>1</balance><units>NS</units>'
                  '<curCd>USD</curCd><valUSD>9</valUSD><assetCat>EC</assetCat></invstOrSec>')[0]
    expect('a name matching two holdings: N/A until a cusip is stated', r['avg'] is None and 'cusip' in r['avg_why'], r['avg'])
    stated = head.replace('splits: none', 'splits: none\n# cusip: EX-AAA=EX0000001')
    r = run(stated, name='EX EXAMPLE CO CLASS A')[0]
    expect('a stated cusip finds a holding whose name adds the share class, and names it',
           r['avg'] == 50_000_000 and r['holding'] == 'EX EXAMPLE CLASS A (CUSIP EX0000001)', (r['avg_why'], r['holding']))
    for other in ('EX EXAMPLE BROADBAND CORP', 'EX EXAMPLE HOLDINGS', 'EX EXAMPLE GROUP'):
        r = run(stated, name=other)[0]
        expect(f'a stated cusip held as {other} is another company', r['avg'] is None and 'is held as' in r['avg_why'], (r['avg'], r['avg_why']))
    r = run(stated, name='OTHER BIG CO')[0]
    expect("a cusip that is another company's holding is refused, spot and average", r['avg'] is None and r['spot'] is None
           and 'OTHER BIG' in r['avg_why'] and r['holding'] is None, (r['avg'], r['spot'], r['avg_why']))
    r = run(name='SOMETHING ELSE')[0]
    expect('an unmatched name is N/A', r['avg'] is None and 'cusip' in r['avg_why'], r['avg_why'])
    # a market value that jumps: after the newest cover count, or on the file's own rows
    L = ends[-2:]
    hundred = ((2023, 6, 30, 100_000_000),)
    base = head.replace('EX-AAA,2026-11-30,50.5,\n', '').replace('as_of: 2026-11-30', 'as_of: 2026-12-01')
    mine = lambda a, b, c, h=None: (h or base) + f'EX-AAA,{L[0]},{a},\nEX-AAA,{L[1]},{b},\nEX-AAA,2026-12-01,{c},\n'
    refused = lambda r, k: r[k] is None and 'N/A·CONFLICT' in r[k + '_why'] and 'split' in r[k + '_why']
    r = run(mine(50, 10, 10), skip=L, shares=hundred)[0]
    expect('a 1-for-20 reverse split after the last count, not listed, is no market value', refused(r, 'spot') and refused(r, 'avg')
           and not r['calcs'], (r['spot'], r['avg'], r['spot_why']))
    r = run(mine(50, 50, 120), skip=L)[0]
    expect('a spot that jumps from the last month end is refused, the average stands', refused(r, 'spot') and r['avg'] == 50_000_000,
           (r['spot'], r['avg'], r['avg_why']))
    r = run(mine(50, 20, 20), skip=L)[0]
    expect('a true 60% fall after the last cover count is typed N/A with the move', refused(r, 'avg') and 'x0.40' in r['avg_why'],
           (r['avg'], r['avg_why']))
    fall = {m: 20.0 for m in ends[10:]}
    r = run(base + 'EX-AAA,2026-12-01,20,\n', prices=fall)[0]
    expect('a 60% fall in fund closes refuses the average even when later cover counts straddle it; the spot stands', refused(r, 'avg')
           and r['spot'] == 20_000_000 and 'List the split' in r['avg_why'], (r['avg'], r['avg_why'], r['spot_why']))
    r = run(base + 'EX-AAA,2026-12-01,1000,\n', prices={m: 1000.0 for m in ends if m >= dt.date(2026, 8, 31)}, shares=hundred)[0]
    expect('a cover dated after a reverse split that still prints the old count refuses the spot too', refused(r, 'spot') and refused(r, 'avg'),
           (r['spot'], r['avg_why']))
    r = run(mine(50, 50, 50) + f'EX-AAA,{ends[5]},500,\n', skip=(ends[5], *L))[0]
    expect('a ten-times row of the file in an old month refuses the average, not the spot', refused(r, 'avg') and r['spot'] == 50_000_000,
           (r['avg'], r['spot'], r['spot_why']))
    r = run(head, skip=tuple(ends))[0]
    expect('a spot with no month end to check it against is N/A', r['spot'] is None and 'check the spot' in r['spot_why'], (r['spot'], r['spot_why']))
    r = run(head + 'EX-AAA,2026-11-30,900,A\n')[0]
    expect('a blank class beside class A is two classes', r['spot'] is None and 'classes' in r['spot_why'], (r['spot'], r['spot_why']))
    r = run(rec_=dict(rec, classes=0))[0]
    expect('a cover with no share count is N/A', r['spot'] is None and r['avg'] is None and 'cover' in r['spot_why'], r['spot'])
    r = run(head + f'EX-AAA,{ends[5] - dt.timedelta(days=4)},50,\n', skip=(ends[5],))[0]
    expect("a close four days before the month end is not that month's close", r['avg'] is None and str(ends[5]) in r['avg_why'], (r['n'], r['avg_why']))
    for m, d in ((dt.date(2024, 3, 31), 28), (dt.date(2027, 5, 31), 28), (dt.date(2026, 5, 31), 29), (dt.date(2026, 10, 31), 30),
                 (dt.date(2026, 12, 31), 31)):
        expect(f'last trading day of {m:%Y-%m}', last_trading_day(m) == m.replace(day=d), last_trading_day(m))
    r = run(registrants=((2, 'EX EXAMPLE CORP'),))[0]
    expect('two registrants with one name: no average until a cusip is stated', r['avg'] is None and 'registrants' in r['avg_why']
           and 'cusip' in r['avg_why'], (r['avg'], r['avg_why']))
    r = run(stated, registrants=((2, 'EX EXAMPLE CORP'),))[0]
    expect('a stated cusip settles two registrants of one name', r['avg'] == 50_000_000, r['avg_why'])
    for ratio in ('inf', 'nan', '-2', '0', '1e6', '0.0001'):
        f = tmp / 'ratio.csv'
        f.write_text(head.replace('splits: none', f'splits: listed\n# split: EX-AAA,2026-11-20,{ratio}'))
        try:
            read_prices(f)
            bad.append(f'split ratio {ratio}: accepted')
        except PriceFileError:
            pass
    bad_row = ('<x><submissionType>NPORT-P</submissionType><repPdDate>2026-10-31</repPdDate><invstOrSec><cusip>EX0000001</cusip>'
               '<balance>1</balance><units>NS</units><curCd>USD</curCd><valUSD>nan</valUSD><assetCat>EC</assetCat></invstOrSec></x>')
    expect('a fund value that is not a finite number is no close', not parse_fund(bad_row)[1], parse_fund(bad_row)[1])
    for label, text in (('no header line', head.replace('# origin: invented\n', '')), ('unknown basis', head.replace('unadjusted', 'adjusted')),
                        ('another currency', head.replace('USD', 'EUR')), ('splits listed with none given', head.replace('splits: none', 'splits: listed')),
                        ('a negative close', head.replace(',50.5,', ',-1,')), ('a row after as_of', head.replace('2026-11-30,50', '2026-12-30,50')),
                        ('one split typed twice', listed + '\n# split: EX-AAA,2025-06-01,4'), ('one split date with two ratios', listed + '\n# split: EX-AAA,2025-06-01,2'),
                        ('a duplicate row', head + 'EX-AAA,2026-11-30,61,\n'), ('a wrong column line', head.replace('ticker,date', 'name,date'))):
        f = tmp / 'bad.csv'
        f.write_text(text)
        try:
            read_prices(f)
            bad.append(f'{label}: accepted')
        except PriceFileError:
            pass
    expect('no file is no prices', read_prices(tmp / 'none.csv') is None)
    expect('a tampered file close is caught', bool(eline_errors('[U1] x source=INPUTS/prices.csv:7 quote="EX-AAA,2026-11-30,50.5," value=61.0 s', lines)))
    s1 = Source(fake_world(date)[0], cache=tmp / 'cache')
    s1.fund(ends[0])
    s2 = Source(lambda u: fake_world(date)[0](u) if 'browse' in u else 1 / 0, cache=tmp / 'cache')
    expect('a filing document is read once, then from the cache', s2.fund(ends[0])[0] == s1.fund(ends[0])[0] and s2.fund(ends[0])[1], s2.fund(ends[0]))
    for p, n, want in (('2026-05-15', 200, None), ('2026-05-14', 201, 'held'), ('2026-12-02', -1, 'held'), (None, 0, 'held'), ('junk', 0, 'held')):
        expect(f'balance sheet of {p}, {n} days old', bool(sheet_old(p, date)) == bool(want), sheet_old(p, date))
    if not bad:                                        # a mutant the cases above already caught needs no more
        bad += random_companies(RANDOM_N, RANDOM_SEED)[0]
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: price_inputs')
    keep.cleanup()
    return 1 if bad else 0


def sec_get(ua):
    """the live fetcher: SEC only, at most four requests a second"""
    sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'scripts'))
    import sec_balance_sheet_screen as sbs

    def get(url):
        if not re.match(r'^https://(www|data)\.sec\.gov/', url):
            raise ValueError(f'not an SEC URL: {url}')
        time.sleep(0.25)
        return sbs.get(url, ua)
    return get


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--mutant' in a:
        MUTANT = a[a.index('--mutant') + 1]
    if '--random' in a:
        wrong, totals = random_companies(*map(int, a[a.index('--random') + 1:][:2]))
        print('\n'.join(wrong[:20] + [totals, f'random {"FAIL" if wrong else "ok"}: {len(wrong)} wrong']))
        sys.exit(1 if wrong else 0)
    if '--selftest' in a:
        sys.exit(selftest())
    print(__doc__)
    sys.exit(2)
