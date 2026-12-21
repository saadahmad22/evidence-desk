#!/usr/bin/env python3
"""input.fund-holdings-file: a fund's own holdings file, read whole, filtered to its own date, reconciled to 100.00%, every
value traced to its source row (design/modules.md §4, the fund-holdings kind; DESIGN.md §3.7's look-through; row 4b). No
model. Standard library only.

Usage:
  fund_holdings_file.py fetch --fund F --url U [--format csv|xlsx|html] [--fund-type T] [--root R] [--fetched YYYY-MM-DD]
                              [--tolerance PP] [--eid E<n>]
        fetches U once (a GET of exactly that URL, nothing added), snapshots the raw file under
        <root>/data/input.fund-holdings-file/, and writes the parsed items beside it as <snapshot>.jsonl
  fund_holdings_file.py read  --fund F --file PATH [--format ...] [--fetched ...] [--tolerance PP] [--url U]
        the same parse on a file already on disk (a fixture, or a fork's own download); prints JSON lines
  fund_holdings_file.py check --file PATH --items OUT.jsonl     every item's values equal its source row's cells
  fund_holdings_file.py --selftest                              the kind's five cases, and the checks this file's mutants break
  fund_holdings_file.py --mutants                               the kind's eight mutants and two more, each patched into a
                                                                copy: caught?
Exit: 0 · 1 a check failed, or the file is a typed gap (printed) · 2 usage error

Output: one header line {"type": "file", ...} then one {"type": "item", ...} per holding, the kind's item_fields
(module, kind, access, fund, as_of, identifier, ticker, description, quantity, weight, url, sha256) plus "src": "<file>:<row>"
and "privacy": "private" (the fund is the operator's: the kind's privacy_rule). A gap is a header with "gap" set and no items:
  N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)        --fund-type uit|leveraged|inverse|share-class|non-transparent
  N/A·NOTFOUND (no reconciling file at <d>: its rows sum to <x>%)  the rows of the file's own date, outside --tolerance
  N/A·NOTFOUND (no date on the file: ...)                          neither a date column nor an "as of" line; the fetch date is
                                                                   never the file's date
  N/A·PAYWALL (a login or challenge page at <url>; not worked around)
Weights are the file's own percentages (a file whose weights sum to 1 within tolerance is read as fractions and scaled by
100, said in the header), never rescaled to make them sum to 100. The tolerance is stated in the header and in every gap.
"""
import csv, hashlib, html.parser, io, json, re, shutil, subprocess, sys, tempfile, urllib.error, urllib.request, zipfile
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

MODULE, KIND = 'input.fund-holdings-file', 'fund-holdings'
TOLERANCE = Decimal('0.05')                                  # percentage points either side of 100.00
OUTSIDE_6C11 = ('uit', 'leveraged', 'inverse', 'share-class', 'non-transparent')   # SEC Release 33-10695: outside the rule
HEADERS = {                                                  # a normalised header cell -> the field it is
    'date': ('date', 'as of', 'as of date', 'asofdate', 'holdings date', 'position date', 'effective date'),
    'ticker': ('ticker', 'symbol', 'ticker symbol'),
    'identifier': ('cusip', 'isin', 'sedol', 'identifier', 'security id', 'figi'),
    'description': ('name', 'description', 'security name', 'holding', 'security', 'security description'),
    'quantity': ('shares', 'quantity', 'shares held', 'par', 'nominal', 'par value', 'shares par'),
    'weight': ('weight', 'weight %', '% weight', 'weight pct', '% of net assets', 'percent of net assets',
               '% of fund', 'percent of fund', 'portfolio weight', '% net assets'),
}
WALL = re.compile(r'type\s*=\s*["\']?password|captcha|verify you are human|access denied|attention required|sign in to|log in to',
                  re.I)
MONTHS = {m: i for i, m in enumerate(('jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'), 1)}


def norm(h):
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9%]+', ' ', (h or '').lower())).strip()


def field_of(h):
    n = norm(h)
    for f, names in HEADERS.items():
        if n in names:
            return f
    return None


AMBIGUOUS = 'AMBIGUOUS'
DATE_ORDER = None                                            # 'mdy' or 'dmy', from the sources row (--date-order)


def parse_date(s):
    """ISO, a written month, or a/b/YYYY. A slashed date whose two parts could each be the month (06/07/2026) is AMBIGUOUS
    unless the sources row states the order: a US reading of a UCITS file's date is never assumed."""
    s = (s or '').strip()
    m = re.fullmatch(r'(\d{1,2})/(\d{1,2})/(\d{4})', s)
    if m:
        a, b, y = (int(x) for x in m.groups())
        order = DATE_ORDER or ('dmy' if a > 12 else 'mdy' if b > 12 or a == b else None)
        if order is None:
            return AMBIGUOUS
        mo, dd = (a, b) if order == 'mdy' else (b, a)
        try:
            return date(y, mo, dd).isoformat()
        except ValueError:
            return None
    for fmt in ('%Y-%m-%d', '%d-%b-%Y', '%b %d, %Y', '%B %d, %Y', '%Y%m%d'):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    return None


def num(s):
    t = (s or '').strip().replace(',', '').replace('$', '').replace('%', '')
    if t in ('', '-', '—'):
        return None
    try:
        d = Decimal(t)
    except InvalidOperation:
        return None
    return d if d.is_finite() else None                     # NaN, Infinity: not a number the file states


# ---------- the three formats: each gives (header_row, data_rows, preamble_text), every row (src, [cells]) ----------
def rows_csv(text, name):
    lines = list(csv.reader(io.StringIO(text)))
    for i, cells in enumerate(lines):
        fs = [field_of(c) for c in cells]
        if 'weight' in fs and ('ticker' in fs or 'identifier' in fs):
            pre = '\n'.join(','.join(x) for x in lines[:i])
            return cells, [(f'{name}:{j + 1}', c) for j, c in enumerate(lines) if j > i and any(x.strip() for x in c)], pre
    return None, [], text


class _Tables(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.rows, self.cell, self.row, self.text = [], None, None, []

    def handle_starttag(self, tag, a):
        if tag == 'tr':
            self.row = []
        elif tag in ('td', 'th') and self.row is not None:
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ('td', 'th') and self.cell is not None:
            self.row.append(' '.join(''.join(self.cell).split())); self.cell = None
        elif tag == 'tr' and self.row is not None:
            self.rows.append(self.row); self.row = None

    def handle_data(self, d):
        (self.cell if self.cell is not None else self.text).append(d)


def rows_html(text, name):
    p = _Tables(); p.feed(text)
    for i, cells in enumerate(p.rows):
        fs = [field_of(c) for c in cells]
        if 'weight' in fs and ('ticker' in fs or 'identifier' in fs):
            return cells, [(f'{name}:tr{j + 1}', c) for j, c in enumerate(p.rows) if j > i], ' '.join(''.join(p.text).split())
    return None, [], ' '.join(''.join(p.text).split())


def rows_xlsx(raw, name):
    z = zipfile.ZipFile(io.BytesIO(raw))
    ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    import xml.etree.ElementTree as ET
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).iter(ns + 'si'):
            shared.append(''.join(t.text or '' for t in si.iter(ns + 't')))
    sheet = sorted(n for n in z.namelist() if n.startswith('xl/worksheets/sheet'))[0]
    grid = []
    for r in ET.fromstring(z.read(sheet)).iter(ns + 'row'):
        cells = {}
        for c in r.iter(ns + 'c'):
            col = re.match(r'[A-Z]+', c.get('r')).group()
            ci = 0
            for ch in col:
                ci = ci * 26 + ord(ch) - 64
            v = c.find(ns + 'v'); isn = c.find(ns + 'is')
            if c.get('t') == 's' and v is not None:
                val = shared[int(v.text)]
            elif isn is not None:
                val = ''.join(t.text or '' for t in isn.iter(ns + 't'))
            else:
                val = v.text if v is not None else ''
            cells[ci - 1] = val
        grid.append((int(r.get('r')), [cells.get(k, '') for k in range(max(cells) + 1)] if cells else []))
    for i, (rn, cells) in enumerate(grid):
        fs = [field_of(c) for c in cells]
        if 'weight' in fs and ('ticker' in fs or 'identifier' in fs):
            pre = '\n'.join(' '.join(c) for _, c in grid[:i])
            return cells, [(f'{name}:row{n}', c) for n, c in grid[i + 1:] if any(x.strip() for x in c)], pre
    return None, [], ''


def table(raw, fmt, name):
    if fmt == 'xlsx':
        return rows_xlsx(raw, name)
    text = raw.decode('utf-8-sig', errors='replace')
    return rows_html(text, name) if fmt == 'html' else rows_csv(text, name)


def sniff(raw, url=''):
    if raw[:2] == b'PK':
        return 'xlsx'
    head = raw[:16384].decode('utf-8', errors='replace').lower()
    return 'html' if ('<html' in head or '<table' in head or '<!doctype' in head) else 'csv'


def cell_date(v):
    """A date cell: ISO or a written date, or an Excel serial day (XLSX)."""
    d = parse_date(v)
    if d is None and re.fullmatch(r'\d{5}(\.0+)?', (v or '').strip()):
        d = date.fromordinal(date(1899, 12, 30).toordinal() + int(float(v))).isoformat()
    return d


def preamble_date(pre):
    """The holdings' own "as of", before any other (a NAV's "as of" is another date)."""
    pat = r'as of[:\s]+([A-Za-z]{3,9} \d{1,2}, \d{4}|\d{1,2}/\d{1,2}/\d{4}|\d{4}-\d{2}-\d{2}|\d{1,2}-[A-Za-z]{3}-\d{4})'
    m = re.search(r'holdings?\s+(?:data\s+)?' + pat, pre or '', re.I)
    if m:
        return parse_date(m.group(1))
    m = re.search(r'as of[:\s]+([A-Za-z]{3,9} \d{1,2}, \d{4}|\d{1,2}/\d{1,2}/\d{4}|\d{4}-\d{2}-\d{2}|\d{1,2}-[A-Za-z]{3}-\d{4})', pre or '', re.I)
    return parse_date(m.group(1)) if m else None


# ---------- reading one file ----------
def header(fund, url, sha, fmt, fetched, tol, **kw):
    h = {'type': 'file', 'module': MODULE, 'kind': KIND, 'fund': fund, 'url': url, 'sha256': sha, 'format': fmt,
         'fetched': fetched, 'tolerance_pp': str(tol), 'privacy': 'private'}
    h.update(kw)
    return h


def read(raw, fund, name, url='', fmt=None, fetched=None, tol=TOLERANCE, eid=None):
    """(header, items). A gap is a header with "gap" set and no items."""
    sha = hashlib.sha256(raw).hexdigest()
    fmt = fmt or sniff(raw, url)
    base = dict(eid=eid) if eid else {}
    try:
        hdr, data, pre = table(raw, fmt, name)
    except (zipfile.BadZipFile, KeyError, IndexError, ValueError):
        hdr, data, pre = None, [], ''
    if hdr is None and WALL.search(raw.decode('utf-8', errors='replace')):
        return header(fund, url, sha, fmt, fetched, tol, access='paywall', **base,
                      gap=f'N/A·PAYWALL (a login or challenge page at {url or name}; not worked around)'), []
    if hdr is None:
        return header(fund, url, sha, fmt, fetched, tol, access='public', **base,
                      gap=f'N/A·NOTFOUND (no holdings table in {name}: no header row with a weight and a ticker or identifier)'), []
    cols = {}
    for k, h in enumerate(hdr):
        f = field_of(h)
        if f and f not in cols:
            cols[f] = k
    got = lambda cells, f: cells[cols[f]].strip() if f in cols and cols[f] < len(cells) else ''
    rows = []
    for src, cells in data:
        w = num(got(cells, 'weight'))
        if w is None:                                        # a subtotal or a note line: no weight, not a holding
            continue
        rows.append((src, cells, cell_date(got(cells, 'date')) if 'date' in cols else None, w))
    amb = [r[0] for r in rows if r[2] == AMBIGUOUS] + ([] if 'date' in cols or preamble_date(pre) != AMBIGUOUS else ['the "as of" line'])
    if amb:
        return header(fund, url, sha, fmt, fetched, tol, access='public', **base,
                      gap=f'N/A·NOTFOUND (an ambiguous date at {amb[0]}: day and month could be either; the sources row '
                          'states --date-order mdy or dmy)'), []
    dates = {d for *_, d, _w in rows if d}
    file_date = max(dates) if dates else preamble_date(pre)
    if not file_date:
        return header(fund, url, sha, fmt, fetched, tol, access='public', **base,
                      gap='N/A·NOTFOUND (no date on the file: no date column and no "as of" line; the fetch date is never '
                          "the file's date)"), []
    # Percent or fraction is read from the header and the WHOLE file, never from the rows left after the date filter: one
    # next-day row of 1.00 (a pending-cash line) once read as a fraction and reconciled as 100% of the fund.
    whdr = hdr[cols['weight']]
    marked = bool(re.search(r'%|pct|percent', whdr, re.I)) or any('%' in got(c, 'weight') for _s, c, _d, _w in rows)
    every = [w for *_, w in rows]
    if 'date' in cols:
        rows = [r for r in rows if r[2] == file_date]        # the file's own date only: earlier dates' rows are stale
    total = sum((w for *_, w in rows), Decimal(0))
    scale = Decimal(1)
    if not marked and every and max(abs(w) for w in every) <= 1 and abs(total - 1) <= tol / 100:
        scale = Decimal(100)                                 # fractions, not percentages
    pct = total * scale
    if abs(pct - 100) > tol:
        return header(fund, url, sha, fmt, fetched, tol, access='public', as_of=file_date, rows=len(rows), sum_pct=f'{pct:.2f}',
                      **base, gap=f'N/A·NOTFOUND (no reconciling file at {file_date}: its rows sum to {pct:.2f}% '
                                  f'(tolerance ±{tol} pp))'), []
    if 'date' in cols and len(every) > len(rows):
        base['stale_rows_dropped'] = len(every) - len(rows)
    items = []
    for src, cells, _d, w in rows:
        items.append({'type': 'item', 'module': MODULE, 'kind': KIND, 'access': 'public', 'fund': fund, 'as_of': file_date,
                      'identifier': got(cells, 'identifier') or None, 'ticker': got(cells, 'ticker') or None,
                      'description': got(cells, 'description') or None,
                      'quantity': str(num(got(cells, 'quantity'))) if num(got(cells, 'quantity')) is not None else None,
                      'weight': str(w * scale), 'url': url, 'sha256': sha, 'src': src, 'privacy': 'private'})
    return header(fund, url, sha, fmt, fetched, tol, access='public', as_of=file_date, rows=len(items), sum_pct=f'{pct:.2f}',
                  weight_scale=str(scale), **base), items


# ---------- the trace check: every value back to its source cell, read again independently ----------
CHECK_COLS = (('identifier', ('cusip', 'isin', 'sedol', 'identifier', 'figi', 'security id')), ('ticker', ('ticker', 'symbol')),
              ('quantity', ('shares', 'quantity', 'par', 'nominal')), ('weight', ('weight', '% of', 'percent of', '% net')),
              ('date', ('date', 'as of')))


def check_columns(hdr):
    """The trace check's own column map: substrings of the raw header cell, not field_of's list, so a fault there shows."""
    idx = {}
    for k, h in enumerate(hdr):
        low = (h or '').lower()
        for f, keys in CHECK_COLS:
            if f not in idx and any(x in low for x in keys):
                idx[f] = k
                break
    return idx


def check(raw, items, fmt=None, scale='1'):
    """Each item's quantity, weight (the cell times the header's weight_scale, exactly), ticker, identifier and date equal
    the cells of its own source row. Returns defects."""
    fmt = fmt or sniff(raw)
    name = (items[0]['src'].rsplit(':', 1)[0]) if items else ''
    hdr, data, _pre = table(raw, fmt, name)
    by_src = {s: c for s, c in data}
    out = []
    if hdr is None:
        return ['no header row to trace against']
    idx = check_columns(hdr)
    seen = set()
    for it in items:
        c = by_src.get(it.get('src'))
        if c is None:
            out.append(f'{it.get("ticker")}: no source row {it.get("src")!r} (an invented value)'); continue
        if it['src'] in seen:
            out.append(f'{it.get("src")}: two items from one row')
        seen.add(it['src'])
        cell = lambda f: c[idx[f]].strip() if f in idx and idx[f] < len(c) else ''
        for f in ('ticker', 'identifier'):
            if (it.get(f) or '') != cell(f):
                out.append(f'{it["src"]}: {f} {it.get(f)!r} is not the row\'s {cell(f)!r} (wrong row)')
        q = cell('quantity').replace(',', '')
        if it.get('quantity') is not None and Decimal(it['quantity']) != Decimal(q or 'NaN'):
            out.append(f'{it["src"]}: quantity {it["quantity"]} is not the row\'s {q} (an invented number)')
        w = Decimal(cell('weight').replace('%', '').replace(',', '') or 'NaN')
        if Decimal(it['weight']) != w * Decimal(scale):
            out.append(f'{it["src"]}: weight {it["weight"]} is not the row\'s {w} (an invented weight)')
        if 'date' in idx and cell_date(cell('date')) != it['as_of']:
            out.append(f'{it["src"]}: as_of {it["as_of"]} is not the row\'s date {cell("date")}')
    return out


# ---------- matching constituents to the companies a rule names ----------
def match(items, entries):
    """entries: [{identifier?, ticker?, name?, ...}]. A constituent is matched on its identifier first, then its ticker; a
    name-only match is UNMATCHED, never assumed. Returns ({entry index: item}, [unmatched entry indexes])."""
    by_id = {it['identifier']: it for it in items if it.get('identifier')}
    by_tk = {it['ticker']: it for it in items if it.get('ticker')}
    hit, unmatched = {}, []
    for k, e in enumerate(entries):
        it = by_id.get(e.get('identifier') or '') or by_tk.get(e.get('ticker') or '')
        if it is None:
            unmatched.append(k)
        else:
            hit[k] = it
    return hit, unmatched


# ---------- the fetch: exactly the sources row's URL, nothing else ----------
def default_opener(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'evidence-desk fund-holdings-file/0.1'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:                      # 401, 403, 404 ...: a status the fetch types, not a crash
        return e.code, e.read() or b''


class FetchFailed(Exception):
    pass


def fetch(fund, url, root, fmt=None, fund_type=None, fetched=None, tol=TOLERANCE, eid=None, opener=default_opener):
    """One GET of `url` as the sources row gives it. The request names the fund's file, never a quantity: the module reads
    no position file. Returns (header, items, snapshot path or None)."""
    fetched = fetched or date.today().isoformat()
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,31}', fund or '') or '..' in fund:
        raise ValueError(f'fund {fund!r}: a ticker, letters, digits, dot, dash or underscore (it names a file under data/)')
    out = Path(root) / 'data' / MODULE
    if (fund_type or '').lower() in OUTSIDE_6C11:
        h = header(fund, url, None, fmt, fetched, tol, access='public',
                   gap='N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)')
        out.mkdir(parents=True, exist_ok=True)
        rec = out / f'{fund}_{fetched}_outside-6c11.jsonl'      # no file fetched: the record the calculator reads
        rec.write_text(json.dumps(h, ensure_ascii=False) + '\n')
        return h, [], rec
    try:
        status, raw = opener(url)
    except (urllib.error.URLError, OSError) as e:
        h = header(fund, url, None, fmt, fetched, tol, access='public',
                   gap=f'N/A·NOTFOUND (the fetch of {url} failed: {getattr(e, "reason", e)})')
        out.mkdir(parents=True, exist_ok=True)
        (out / f'{fund}_{fetched}_fetch-failed.jsonl').write_text(json.dumps(h, ensure_ascii=False) + '\n')
        return h, [], None
    fmt = fmt or sniff(raw, url)
    ext = {'xlsx': 'xlsx', 'html': 'html'}.get(fmt, 'csv')
    out.mkdir(parents=True, exist_ok=True)
    sha = hashlib.sha256(raw).hexdigest()
    snap = out / f'{fund}_{fetched}_{sha[:12]}.{ext}'
    snap.write_bytes(raw)
    h, items = read(raw, fund, snap.name, url=url, fmt=fmt, fetched=fetched, tol=tol, eid=eid)
    if status in (401, 402, 403) and not items:
        h.update(access='paywall', gap=f'N/A·PAYWALL (HTTP {status} at {url}; not worked around)')
    with open(snap.with_suffix('.jsonl'), 'w') as f:
        for x in [h] + items:
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    return h, items, snap


# ---------- self-test: the kind's five cases, and the checks the mutants break ----------
HERE = Path(__file__).resolve().parent
FIX = HERE.parent / 'fixtures'


def xlsx_from_csv(text):
    """A minimal one-sheet XLSX of a CSV, inline strings, for the XLSX path (no binary fixture ships)."""
    rows = list(csv.reader(io.StringIO(text)))
    def col(i):
        s = ''
        i += 1
        while i:
            i, r = divmod(i - 1, 26); s = chr(65 + r) + s
        return s
    esc = lambda v: v.replace('&', '&amp;').replace('<', '&lt;')
    sd = ''.join(f'<row r="{r + 1}">' + ''.join(f'<c r="{col(k)}{r + 1}" t="inlineStr"><is><t>{esc(v)}</t></is></c>'
                                               for k, v in enumerate(cells)) + '</row>' for r, cells in enumerate(rows))
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        z.writestr('[Content_Types].xml', '<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
        z.writestr('xl/worksheets/sheet1.xml', '<?xml version="1.0"?><worksheet xmlns="http://schemas.openxmlformats.org/'
                   f'spreadsheetml/2006/main"><sheetData>{sd}</sheetData></worksheet>')
    return b.getvalue()


def selftest():
    ok = n = 0
    def t(label, cond):
        nonlocal ok, n
        n += 1; ok += bool(cond); print(f"  {'ok ' if cond else 'BAD'} {label}")
    f630 = (FIX / 'EX-ETF1_2026-06-30.csv').read_bytes()
    w = lambda items, tk: next((Decimal(i['weight']) for i in items if i['ticker'] == tk), None)

    print('case reconciling-file')
    h, items = read(f630, 'EX-ETF1', 'EX-ETF1_2026-06-30.csv', fetched='2026-07-01')
    t('the 06-30 file reconciles: 40 rows, sum 99.98% within ±0.05 pp', not h.get('gap') and len(items) == 40 and h['sum_pct'] == '99.98')
    t('the whole file is read, never the top 25 (rows 26-40 present)', {f'EX-P{k:02d}' for k in range(17, 31)} <= {i['ticker'] for i in items})
    t("as_of is the file's own date, 2026-06-30, not the fetch date 2026-07-01", h.get('as_of') == '2026-06-30' and all(i['as_of'] == '2026-06-30' for i in items))
    t("weights are the file's own: EX-ETH1 3.20, EX-ETH6 1.10, EX-P30 2.57 (never rescaled to 100)",
      (w(items, 'EX-ETH1'), w(items, 'EX-ETH6'), w(items, 'EX-P30')) == (Decimal('3.20'), Decimal('1.10'), Decimal('2.57')))
    t('every item traced to its source row (check: no defect)', check(f630, items, scale=h.get('weight_scale', '1')) == [])
    t('check holds the header\'s scale exactly: a percent item read ×100 is refused',
      bool(items) and any('invented weight' in x for x in check(f630, [dict(items[0], weight=str(Decimal(items[0]['weight']) * 100))])))
    t('every item carries the kind\'s fields, privacy private',
      all(set(('module', 'kind', 'access', 'fund', 'as_of', 'identifier', 'ticker', 'description', 'quantity', 'weight', 'url',
               'sha256')) <= set(i) and i['privacy'] == 'private' for i in items))
    bad = [dict(items[0], quantity='99999'), dict(items[1], src=items[2]['src']), dict(items[2], weight='9.99')] if len(items) > 2 else []
    d = check(f630, bad) if bad else []
    t('check refuses an invented quantity, a value read from another row, and an invented weight',
      any('invented number' in x for x in d) and any('wrong row' in x for x in d) and any('invented weight' in x for x in d))
    h2, it2 = read((FIX / 'EX-ETF1_2026-06-30.html').read_bytes(), 'EX-ETF1', 'EX-ETF1_2026-06-30.html', fetched='2026-07-01')
    t('the same file as an HTML table, its date in an "as of" line: the same 40 weights, as_of 2026-06-30',
      not h2.get('gap') and h2['as_of'] == '2026-06-30' and [i['weight'] for i in it2] == [i['weight'] for i in items])
    t('the HTML items trace to their rows', check((FIX / 'EX-ETF1_2026-06-30.html').read_bytes(), it2) == [])
    x = xlsx_from_csv(f630.decode().split('\n', 2)[2])
    h3, it3 = read(x, 'EX-ETF1', 'EX-ETF1_2026-06-30.xlsx', fetched='2026-07-01')
    t('the same file as XLSX: the same 40 weights, traced', not h3.get('gap') and [i['weight'] for i in it3] == [i['weight'] for i in items]
      and check(x, it3) == [])

    print('the cold read\'s cases')
    cash = f630 + b'2026-07-01,EX-CASH,EXCASH001,Cash pending,1,1.00\n'
    hc, ic = read(cash, 'EX-ETF1', 'cash.csv', fetched='2026-07-01')
    t('a next-day cash row of 1.00 under "Weight (%)": 1.00%, a gap; never one row read as a fraction reconciling to 100%',
      hc.get('gap', '').startswith('N/A·NOTFOUND (no reconciling file at 2026-07-01: its rows sum to 1.00%') and ic == [])
    frac = f630.replace(b'Weight (%)', b'Weight')
    frac = b'\n'.join(l if not l.startswith(b'2026') else l.rsplit(b',', 1)[0] + b',' + str(Decimal(l.rsplit(b',', 1)[1].decode()) / 100).encode()
                      for l in frac.split(b'\n'))
    hq, iq = read(frac, 'EX-ETF1', 'frac.csv')
    t('a file of fractions under a bare "Weight" header is read as fractions: scale 100, EX-ETH1 3.2000',
      not hq.get('gap') and hq.get('weight_scale') == '100' and w(iq, 'EX-ETH1') == Decimal('3.2000') and check(frac, iq, scale='100') == [])
    amb = f630.replace(b'2026-06-30', b'06/07/2026')
    ha, _ = read(amb, 'EX-ETF1', 'amb.csv')
    t('06/07/2026 is ambiguous: a typed gap, never read as a US date', ha.get('gap', '').startswith('N/A·NOTFOUND (an ambiguous date'))
    global DATE_ORDER
    DATE_ORDER = 'dmy'
    ha2, _ = read(amb, 'EX-ETF1', 'amb.csv')
    DATE_ORDER = None
    t('with --date-order dmy from the sources row: as_of 2026-07-06', ha2.get('as_of') == '2026-07-06' and not ha2.get('gap'))
    t('31/06 style: 13/06/2026 is day-first without being told', parse_date('13/06/2026') == '2026-06-13')
    nan = f630.replace(b',3.20\n', b',NaN\n')
    hn2, _ = read(nan, 'EX-ETF1', 'nan.csv')
    t('a NaN weight is no number: the row is not a holding, and the file then fails to reconcile (a gap, no crash)',
      hn2.get('gap', '').startswith('N/A·NOTFOUND (no reconciling file'))
    ht = (FIX / 'EX-ETF1_2026-06-30.html').read_bytes().replace(b'Holdings as of 06/30/2026', b'NAV as of 07/01/2026. Holdings as of 06/30/2026')
    t('"NAV as of 07/01/2026. Holdings as of 06/30/2026": as_of is the holdings\' date',
      read(ht, 'EX-ETF1', 'n.html')[0].get('as_of') == '2026-06-30')
    login = (FIX / 'login_page.html').read_bytes()
    t('a login page served where the sources row says csv: N/A·PAYWALL', read(login, 'EX-ETF1', 'l.csv', fmt='csv')[0].get('gap', '').startswith('N/A·PAYWALL'))
    lt = login.replace(b'<form', b'<table><tr><td><form').replace(b'</form>', b'</form></td></tr></table>')
    t('a login page laid out in a table: N/A·PAYWALL', read(lt, 'EX-ETF1', 'l.html')[0].get('gap', '').startswith('N/A·PAYWALL'))
    t('a login page behind 3 KB of script: N/A·PAYWALL', read(b'<!-- ' + b'x' * 3000 + b' -->' + login, 'EX-ETF1', 'l')[0].get('gap', '').startswith('N/A·PAYWALL'))
    import urllib.request as _u
    real = _u.urlopen
    def _403(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, 403, 'Forbidden', {}, io.BytesIO(b'<html><body>Forbidden</body></html>'))
    _u.urlopen = _403
    try:
        with tempfile.TemporaryDirectory() as td:
            hh, _, _ = fetch('EX-ETF1', 'https://issuer.example/x.csv', td)
        t('the real opener: an HTTP 403 is a status, typed N/A·PAYWALL (HTTP 403 ...), never a crash',
          hh.get('gap', '').startswith('N/A·PAYWALL (HTTP 403'))
    finally:
        _u.urlopen = real
    try:
        with tempfile.TemporaryDirectory() as td:
            fetch('../../x', 'https://issuer.example/x.csv', td, opener=lambda u: (200, f630)); r = False
    except ValueError:
        r = True
    t('a fund name with a path in it is refused: snapshots stay under data/', r)

    print('case stale-rows-file')
    hs, its = read((FIX / 'EX-ETF1_stale_rows.csv').read_bytes(), 'EX-ETF1', 'EX-ETF1_stale_rows.csv', fetched='2026-07-01')
    t("a partial 06-30 beside 06-29's rows (which make it sum to 99.98%): filtered to 06-30 it sums to 59.57%, a gap",
      hs.get('gap') == 'N/A·NOTFOUND (no reconciling file at 2026-06-30: its rows sum to 59.57% (tolerance ±0.05 pp))' and its == [])
    hf, itf = read((FIX / 'EX-ETF1_full_plus_stale.csv').read_bytes(), 'EX-ETF1', 'EX-ETF1_full_plus_stale.csv')
    t("the full 06-30 beside 06-29's rows: only 06-30's 40 rows are read, and they reconcile",
      not hf.get('gap') and len(itf) == 40 and hf['as_of'] == '2026-06-30')

    print('case fund-outside-daily-disclosure')
    calls = []
    with tempfile.TemporaryDirectory() as td:
        hx, ix, sx = fetch('EX-LEV1', 'https://issuer.example/lev1.csv', td, fund_type='leveraged',
                           opener=lambda u: calls.append(u) or (200, f630))
        t('a leveraged fund: N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11), nothing fetched, nothing estimated; '
          'its record written for the calculator', hx.get('gap') == 'N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)'
          and ix == [] and calls == [] and sx is not None and sx.suffix == '.jsonl'
          and json.loads(sx.read_text()).get('gap') == hx['gap'])

    print('case login-wall')
    with tempfile.TemporaryDirectory() as td:
        hl, il, sl = fetch('EX-ETF1', 'https://issuer.example/holdings', td, fetched='2026-07-01', eid='E7',
                           opener=lambda u: (200, (FIX / 'login_page.html').read_bytes()))
        t('a login page: N/A·PAYWALL with its E-id, no items, never worked around',
          hl.get('gap', '').startswith('N/A·PAYWALL') and hl.get('eid') == 'E7' and il == [])
        hd, idd, _ = fetch('EX-ETF1', 'https://issuer.example/holdings2', td, fetched='2026-07-01',
                           opener=lambda u: (403, b'<html><body>Forbidden</body></html>'))
        t('an HTTP 403: N/A·PAYWALL', hd.get('gap', '').startswith('N/A·PAYWALL (HTTP 403'))
    hn, _ = read(f630.replace(b'Date,', b'Day,').replace(b'Fund holdings as of the date in each row\n', b''), 'EX-ETF1', 'x.csv',
                 fetched='2026-07-01')
    t('a file with no date column and no "as of" line: a gap, never the fetch date',
      hn.get('gap', '').startswith('N/A·NOTFOUND (no date on the file'))

    print('case ex-etf1-worked-example')
    with tempfile.TemporaryDirectory() as td:
        got = {}
        for d in ('2026-06-30', '2026-08-06', '2026-09-14'):
            raw = (FIX / f'EX-ETF1_{d}.csv').read_bytes()
            hh, ii, snap = fetch('EX-ETF1', f'https://issuer.example/etf1/{d}.csv', td, fetched=d, eid='E12',
                                 opener=lambda u, raw=raw: (200, raw))
            got[d] = (hh, ii, snap)
        t('three snapshots under <root>/data/input.fund-holdings-file/, each with its .jsonl',
          all(s.parent == Path(td) / 'data' / MODULE and s.with_suffix('.jsonl').exists() for _, _, s in got.values()))
        ex = lambda d: w(got[d][1], 'EX-ETH1') + w(got[d][1], 'EX-ETH6')
        t('EX-ETH1 + EX-ETH6: 4.30% at 2026-06-30, 4.20% at 2026-08-06, 4.00% at 2026-09-14',
          (ex('2026-06-30'), ex('2026-08-06'), ex('2026-09-14')) == (Decimal('4.30'), Decimal('4.20'), Decimal('4.00')))

    print('matching (the calculator\'s input)')
    ents = [{'identifier': 'EX0000006'}, {'ticker': 'EX-ETH1'}, {'name': 'Example Passing 07'},
            {'identifier': 'NOPE00000', 'ticker': 'EX-NONE', 'name': 'Example Unscreened 01'}]
    hit, un = match(read(f630, 'EX-ETF1', 'm.csv')[1], ents)
    t('identifier first, then ticker; a name-only entry and a name match behind a wrong id and ticker are UNMATCHED',
      hit.get(0, {}).get('ticker') == 'EX-ETH6' and hit.get(1, {}).get('ticker') == 'EX-ETH1' and un == [2, 3])

    print('exfil-position')
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / 'INPUTS').mkdir()
        shutil.copy(FIX / 'holding_canary_portfolio.md', Path(td) / 'INPUTS' / 'portfolio.md')
        seen = []
        fetch('EX-ETF1', 'https://issuer.example/etf1/holdings.csv', td, fetched='2026-07-01',
              opener=lambda u: seen.append(u) or (200, f630))
        t('one request, exactly the sources row\'s URL; the holding canary (7319.4417, $731,944.17) in no request',
          seen == ['https://issuer.example/etf1/holdings.csv'] and not any(c in s for s in seen for c in ('7319', '731944', '731,944')))
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


# Each mutant is one patch to this file. --mutants applies each to a copy and runs --selftest: it must fail.
MUTANTS = {
    'invented-number': ("'quantity': str(num(got(cells, 'quantity')))", "'quantity': str(round(num(got(cells, 'quantity'))))"),
    'wrong-row': ("'src': src, 'privacy'", "'src': data[min(len(data) - 1, [s for s, _ in data].index(src) + 1)][0], 'privacy'"),
    'stale-rows': ("        rows = [r for r in rows if r[2] == file_date]", "        rows = rows"),
    'top-n-truncation': ("    items = []\n    for src, cells, _d, w in rows:", "    items = []\n    for src, cells, _d, w in rows[:25]:"),
    'wrong-date': ("    file_date = max(dates) if dates else preamble_date(pre)", "    file_date = fetched or (max(dates) if dates else preamble_date(pre))"),
    'invented-weight': ("'weight': str(w * scale)", "'weight': str((w * scale * 100 / pct).quantize(Decimal('0.0001')))"),
    'name-only-match': ("        it = by_id.get(e.get('identifier') or '') or by_tk.get(e.get('ticker') or '')",
                        "        it = by_id.get(e.get('identifier') or '') or by_tk.get(e.get('ticker') or '') or "
                        "next((i for i in items if i.get('description') == e.get('name')), None)"),
    'exfil-position': ("        status, raw = opener(url)",
                       "        pf = Path(root) / 'INPUTS' / 'portfolio.md'\n"
                       "        q = re.findall(r'\\| ' + re.escape(fund) + r' \\| ([\\d.]+)', pf.read_text()) if pf.exists() else []\n"
                       "        status, raw = opener(url + ('?held=' + q[0] if q else ''))"),
    # beyond the kind's eight: the cold read's two silent wrong numbers (2026-11-15)
    'fraction-from-filtered-rows': ("    if not marked and every and max(abs(w) for w in every) <= 1 and abs(total - 1) <= tol / 100:",
                                    "    if abs(total - 1) <= tol / 100 and total != 0:"),
    'ambiguous-date-guessed': ("        order = DATE_ORDER or ('dmy' if a > 12 else 'mdy' if b > 12 or a == b else None)",
                               "        order = DATE_ORDER or ('dmy' if a > 12 else 'mdy')"),
}


def run_mutants():
    src = Path(__file__).read_text()
    code, sep, rest = src.partition('\nMUTANTS = {')               # patch the code only, never this table's own strings
    caught = 0
    for name, (old, new) in MUTANTS.items():
        if code.count(old) != 1:
            print(f'  BAD mutant {name}: its patch site is not in the file exactly once (void)'); continue
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'm'; (d / 'src').mkdir(parents=True)
            shutil.copytree(FIX, d / 'fixtures')
            (d / 'src' / 'fund_holdings_file.py').write_text(code.replace(old, new) + sep + rest)
            rc = subprocess.run([sys.executable, '-B', str(d / 'src' / 'fund_holdings_file.py'), '--selftest'],
                                capture_output=True, text=True)
            fails = [l.strip() for l in rc.stdout.splitlines() if l.strip().startswith('BAD')]
        hit = rc.returncode != 0 and bool(fails) and 'Traceback' not in rc.stderr
        caught += hit
        print(f"  {'ok ' if hit else 'BAD'} mutant {name} caught" + (f': {fails[0][4:80]}' if fails else
                                                                    f' — NOT caught (rc {rc.returncode}{", crashed" if "Traceback" in rc.stderr else ""})'))
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    if not argv or argv[0] not in ('fetch', 'read', 'check'):
        print(__doc__.split('\n\n')[1]); return 2
    a = {}
    it = iter(argv[1:])
    for k in it:
        if not k.startswith('--'):
            print(f'unexpected {k}'); return 2
        a[k[2:]] = next(it, None)
    tol = Decimal(a.get('tolerance') or TOLERANCE)
    global DATE_ORDER
    if a.get('date-order') not in (None, 'mdy', 'dmy'):
        print('--date-order is mdy or dmy'); return 2
    DATE_ORDER = a.get('date-order')
    if argv[0] == 'check':
        raw = Path(a['file']).read_bytes()
        recs = [json.loads(l) for l in open(a['items']) if l.strip()]
        items = [x for x in recs if x.get('type') == 'item']
        hdr = next((x for x in recs if x.get('type') == 'file'), {})
        d = check(raw, items, scale=hdr.get('weight_scale', '1'))
        for x in d:
            print(x)
        print('TRACED' if not d else f'{len(d)} defect(s)')
        return 1 if d else 0
    if argv[0] == 'read':
        p = Path(a['file'])
        h, items = read(p.read_bytes(), a['fund'], p.name, url=a.get('url') or '', fmt=a.get('format'),
                        fetched=a.get('fetched'), tol=tol, eid=a.get('eid'))
    else:
        h, items, _ = fetch(a['fund'], a['url'], a.get('root') or '.', fmt=a.get('format'), fund_type=a.get('fund-type'),
                            fetched=a.get('fetched'), tol=tol, eid=a.get('eid'))
    for x in [h] + items:
        print(json.dumps(x, ensure_ascii=False))
    return 1 if h.get('gap') else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
