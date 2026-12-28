#!/usr/bin/env python3
"""Every line of a US filer's latest balance sheet, read from SEC EDGAR and classified for the screen's asset-side and
debt tests (RUNNERS/_SHARED.md §B13). Deterministic: no model reads a number, so the run cites lines, not recollection.

Per ticker: SEC ticker map -> latest 10-Q / 10-K (20-F / 40-F for a foreign private issuer) -> FilingSummary.xml -> the
balance-sheet R page (the rendered statement, never its Parenthetical) -> EVERY row, printed with caption, XBRL tag,
value and class:
  asset side   interest_bearing  cash and equivalents, bank/time deposits, short-term investments, debt and marketable
                                 securities, money-market funds, T-bills, commercial paper. Restricted cash is counted
                                 AND flagged (§B13: it comes out only if the note says it is collateral).
               review            could go either way: "Deposits and other", "Long-term investments", "Notes
                                 receivable", "Cash surrender value". Read the note, then count it or not.
               excluded          looks cash-like, is not interest-bearing: equity securities, equity-method stakes,
                                 joint ventures, affiliates, non-marketable investments.
  liabilities  debt              borrowings, notes, bonds, commercial paper, term loans, revolvers, convertibles
  (+ mezzanine finance_lease · operating_lease · lease (unspecified, e.g. IFRS 16) · hybrid (preferred stock that
   and equity)                   carries a value: §B13 counts hybrid capital as debt until your standard says not)
  any side     subtotal (a row captioned "Total ..." or "..., Total"; or one that adds up from the rows above it — to their
                         rounding if SEC prints it as a total or its concept is a current/non-current/equity total, else
                         to the printed digit — and, unless it is an 'other' row, from rows of its own kind; listed,
                         never summed. The rule list below says when a row is not one)
               other
Then: the sums, debt excluding and including leases, cash+securities as a share of total assets (§B13's illiquid-asset
flag), interest income / expense / revenue lines from the income statement, cover-page shares outstanding, and — only
if you supply a price or a market value — the ratios. Nothing here decides PASS or FAIL: INPUTS/standard.md does.

Every rule below exists because a version without it produced a wrong number:
  * one XBRL tag is not the balance sheet: a single cash tag passed a company that held debt securities under another
    tag (LESSONS.md, "One tag is not the balance sheet") — so every row is read and printed;
  * report names were paired with the wrong R files, and the Parenthetical page was read as the statement — so
    FilingSummary is parsed one <Report> block at a time and Parenthetical / Details pages are refused;
  * "Treasury stock" was counted as treasuries, and an equity-method joint-venture stake plus refundable deposits were
    counted as cash-like — hence `excluded` and `review`;
  * a debt filter keyed on captions missed a term loan captioned only "Noncurrent portion", and dropped "Long-term debt,
    net of issuance costs" because of the words after the comma — so a bare portion row inherits its heading or its
    tag, qualifier clauses are stripped before the not-debt test, and any interest expense with no debt row found is
    raised as a check instead of passing silently;
  * a sheet can owe more than its debt rows say: a seller's note of 100 stood in "Accrued liabilities", named only in the notes, and a net
    interest cost was larger than the debt found explains — so the filing's data file is asked for its largest loan, and its interest is
    turned into principal at 5% a year; what is left over is a row to read, never a debt by itself;
  * "$ in Thousands, shares in Millions" read as millions — the dollar scale is read from the "$ in ..." clause only;
  * a row's value was the first number anywhere in the row, so a term loan repaid this period (blank in the current
    column, a figure in the prior one) was reported at last period's amount, and a debt-free filer showed debt — so a
    row's value is the value column (the first period column) only, a captioned row blank there is 0 this period, a
    heading is a row with no number in any column, and liability rows are reconciled to "Total liabilities";
  * "Less accumulated depreciation" (or "Less current portion") printed as a positive number was added: the net row
    never matched as a subtotal, the rows summed to far more than the total, and a debt section counted its current
    portion twice — so a "Less ..." row printed positive is subtracted;
  * a statement that prints its parenthetical (par value, shares authorized and issued) above the assets added share
    counts to the asset sum — so a row tagged as a per-share value or a share count is not a line;
  * a whole long-term debt line was summed away as a subtotal (EX-LTD in the selftest, a made-up sheet): it came within
    the old 0.5-unit tolerance (27.4 vs 27.5, in $ millions) of the two rows above it, one of them "Liabilities,
    Current, Total" — a total the old caption test missed because the word comes last. So: a caption "Total ..." or "..., Total" declares a total; SEC's total-row style and
    a current/non-current/equity total concept mark one, but a marked row is a subtotal only if the rows above it add
    up to it (RVTY's styled "Property, plant and equipment, net" has nothing above it that does); an unmarked row is a
    subtotal only if it matches >= 2 rows to the printed digit; and either way, unless it is an 'other' row, the rows
    it sums must be its own kind — a debt, lease, preferred, cash-like or receivable row equal to rows of other kinds
    stays a line, with a check. A declared total of such a kind that equals no run of rows above it is counted, since
    nothing above it carries its amount. (FMC's "Income taxes" was dropped the same way, 42.9 within 0.5 of 43.1.)
  * SEC prints rows reported only by a member (related party / non-related party, by instrument) after the statement's
    last total: EX-MBR's long-term debt (a made-up sheet) and PRM's $119.5M of mandatorily redeemable preferred were on no side, and a
    member's own "Total Assets" there was read as the statement's (DE's total assets came out at $6.5B, not $107.6B).
    CR prints its $11.3M of short-term borrowings bare after the last total, with no heading. So no side total is read
    after the last total, and rows there whose concept is not on the face are counted on the side their heading (or,
    with none, their words) names when, together, they close that side's reconciliation to the printed digit.
  * water utilities print a "capitalization" sheet: the equity block first on the liabilities side, then long-term debt,
    then the current liabilities. Read as equity, WTRG's $8.5B, YORW's, and two other utilities' debt all came out $0
    — so when the equity block was opened by a heading, its own total ("Total
    stockholders' equity", "Total common stockholders' equity", "Total capitalization") closes it and the rows after it
    are liabilities again; and a row whose concept is a debt concept (LongTermDebtNoncurrent, ShortTermBorrowings, ...)
    is never equity, wherever it is printed.
  * CCI's 10-Q printed a blank first period column mislabelled "Dec. 31, 2026"; read as the value column it gave no total
    assets and debt $0 against $18,239M — so a first column with under half the
    money cells of the fullest is skipped, with a check; and whenever debt reads $0 while a row carrying a debt concept
    has a value this period, the ticker is an ERROR (exit 1), never a $0 screen.
  * only "$" was known as a currency sign, so the first row of a sheet in euros ("€ 562,130") was read as a heading and was in
    no sum — so the signs SEC prints are read, and a cell with a digit that is still not read as a number raises a check;
  * "Total Capitalization" after the equity block was a debt line beside the long-term debt inside it (PSEG: $67,130M for
    $25,634M) — so it is never debt, and it sums the liability rows before the block too;
  * "Current assets" with no "total" was counted beside its parts (ENB), and depreciation printed positive with no "Less" was
    added (a utility) — so the first is a total by caption and concept together, the second is subtracted;
  * rows after the last total that complete a subtotal to the digit are counted where the page prints no "Total liabilities"
    (CMS's accounts payable), and that subtotal is then no longer in doubt.
Designed for operating companies. A bank's or insurer's balance sheet needs its notes; treat its output as a list of
lines to read, not as a screen.

SEC requires a User-Agent naming the requester with a contact address, and throttles or blocks requests without one.
This script ships none: set SEC_USER_AGENT or it refuses to start. Requests are paced under SEC's 10-per-second limit.

Usage:
  export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
  python3 scripts/sec_balance_sheet_screen.py AAA BBB [--price AAA:12.34] [--market-value BBB:1.5e9] [--out-dir DIR]
  python3 scripts/sec_balance_sheet_screen.py --selftest      # the parser and classes on fixed pages, no network
Output: one JSON document keyed by ticker on stdout (or DIR/<TICKER>.json each), a one-line summary per ticker on
stderr; exit 1 if any ticker could not be read (its entry carries the error; the others are still written).
The price is never fetched here: it is the run's own quote with its own E-id (PROMPTS/_CORE.md §B2), so pass it in.
In the run's evidence log, cite each figure by its R-page URL plus caption (the `evidence` block lists the pages) and
each ratio as CALC over those E-ids (§B4).
"""
import argparse, datetime as dt, gzip, html, io, json, os, re, sys, time, urllib.error, urllib.request, xml.etree.ElementTree as ET

UA_ENV = 'SEC_USER_AGENT'
_last = [0.0]


def user_agent():
    ua = os.environ.get(UA_ENV, '').strip()
    if not ua or '@' not in ua:
        sys.exit(f"REFUSED: {UA_ENV} is {'not set' if not ua else 'missing a contact address'}.\n"
                 "SEC EDGAR's fair-access policy requires every automated request to say who is asking and how to reach "
                 "them, and blocks requests that do not. Set it to your own details:\n"
                 f"  export {UA_ENV}='<your name or organisation> <your contact email>'\n"
                 "Type that line yourself, in the terminal you start your agent from: an agent may be kept from writing your address.\n"
                 "There is deliberately no default: a shipped address would be every fork's, and SEC throttles by it.")
    return ua


class SecRefused(BaseException):
    """SEC answered 403 or 429: every further request deepens it, so nothing asks again. Not an Exception, on purpose: the handlers that
    let one bad filing pass (`except Exception`, here and in the scripts that use `get`) must not swallow it and go on to the next."""


def why_refused(e):
    """the SEC's own page says which it was; a reader told to check the contact line when the cause is the rate looks in the wrong place"""
    try:
        page = e.read()
        page = (gzip.decompress(page) if page[:2] == b'\x1f\x8b' else page).decode('utf-8', 'replace')
    except Exception:                                               # no page to read: say both
        page = ''
    if e.code == 429 or 'Rate Threshold Exceeded' in page:
        return 'too many requests from this internet address, not a fault of your contact line; ask nothing for an hour'
    if 'Undeclared Automated Tool' in page:
        return f'it did not accept the contact in {UA_ENV}: a name and a working email address'
    return 'User-Agent rejected or rate exceeded'


def get(url, ua, tries=4):
    for i in range(tries):
        wait = 0.125 - (time.time() - _last[0])                  # <= 8 requests/second; SEC's ceiling is 10
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': ua, 'Accept-Encoding': 'gzip'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                b = r.read()
                if r.headers.get('Content-Encoding') == 'gzip':
                    b = gzip.decompress(b)
                return b.decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):                                # retrying a refusal only deepens it
                raise SecRefused(f'SEC refused {url} ({e.code}): {why_refused(e)}') from None
            if e.code == 404 or i == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if i == tries - 1:
                raise
        time.sleep(1.5 * (i + 1))
    return ''


# ---------------------------------------------------------------------------------------------------- page parsing
# A tag is `<` then a letter, `/`, `!` or `?`. A raw `<` before a space or digit ("< 30 %") is text: the old `<[^>]+>` ate every
# word up to the next `>`. Mutant (selftest only): SBS_MUTANT=old-tag restores the old pattern.
TAG = r'<[^>]+>' if os.environ.get('SBS_MUTANT') == 'old-tag' else r'<(?=[A-Za-z/!?])[^>]*>'


def text(h):
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<br\s*/?>', ' ', h, flags=re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(TAG, ' ', h))).strip()


# What SEC prints before the first number of a column: a currency sign ("€ 562,130", "R$ 5", "SFr 12"). Only "$" was known: a first row
# in another currency was read as a heading and was in no sum and no check (Zegna's intangible assets, 2026-12-27).
MONEY_SIGN = re.compile(r'^([(-]?)\s*(?:[A-Z]{0,3}[$\u00a2-\u00a5\u20a0-\u20cf\u0e3f]|(?:SFr|CHF|kr|Kr|Rp|RM|Rs|zł|Kč|Ft|S/)\.?(?=\s))\s*')


def num(s):
    """'$ 1,234 [1]' -> 1234.0 · '€ (56)' -> -56.0 · dates, words, blanks -> None."""
    s = MONEY_SIGN.sub(r'\1', re.sub(r'\[\d+\]', '', s or '').strip()).replace(',', '').strip()
    neg = s.startswith('(') and s.endswith(')')
    s = s.strip('()').strip()
    if not re.fullmatch(r'-?\d+(?:\.\d+)?', s):
        return None
    return -float(s) if neg else float(s)


def places(s):
    """Decimal places printed in a cell: '27.5' -> 1, '1,234' -> 0, '$ (0.25) [1]' -> 2, a word -> 0."""
    m = re.search(r'\d\.(\d+)', re.sub(r'\[\d+\]', '', s or ''))
    return len(m.group(1)) if m else 0


def words(tag):
    """'us-gaap:LongTermDebtNoncurrent' -> 'Long Term Debt Noncurrent' (so a tag can be read like a caption)."""
    if not tag:
        return ''
    n = tag.split(':')[-1]
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', ' ', n)


TOTAL_ROW = re.compile(r'\bclass\s*=\s*["\']?r[eo]u\b', re.I)   # SEC's style for a row whose label is a total label


def parse_page(page):
    """An R page -> (title, column labels, rows). Only the statement's own table: the hidden definition tables after it
    are not rows. Each row: {caption, tag, cells, lead, total_row}, cells[j] under cols[j]; lead is the caption with its footnote
    mark, as the page prints it; total_row is SEC's own mark that
    the filing labels the row a total (class "reu"/"rou", ruled above). A page with footnotes has a marker column after
    the caption, under the title's colspan: read as the first period column, it made every row blank."""
    m = re.search(r'<table[^>]*class="report"[^>]*>(.*?)</table>', page, re.S | re.I)
    t = m.group(1) if m else page
    head, rows = [], []
    for attrs, tr in re.findall(r'<tr([^>]*)>(.*?)</tr>', t, re.S | re.I):
        ths = re.findall(r'<th([^>]*)>(.*?)</th>', tr, re.S | re.I)
        tds = re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S | re.I)
        if ths and not tds:
            head.append([(text(c), int((re.search(r'colspan="(\d+)"', a) or [0, 1])[1])) for a, c in ths])
        elif tds:
            off = max(1, head[0][0][1]) if head and head[0] else 1  # caption + footnote-marker columns
            tg = re.search(r"defref_([A-Za-z0-9-]+?)_([A-Za-z0-9]+)'", tds[0])
            rows.append({'caption': text(tds[0]), 'tag': f'{tg.group(1)}:{tg.group(2)}' if tg else None,
                         'cells': [text(c) for c in tds[off:]], 'lead': ' '.join(filter(None, map(text, tds[:off]))), 'total_row': bool(TOTAL_ROW.search(attrs))})
    title = head[0][0][0] if head and head[0] else ''
    cols = []
    if head:
        first = head[0][1:]
        if len(head) >= 2:
            groups = [g for g, span in first for _ in range(span)]
            dates = [d for d, _ in head[1]]
            cols = [f'{g} {d}'.strip() for g, d in zip(groups, dates)] if len(groups) == len(dates) else dates
        else:
            cols = [c for c, _ in first]
    return title, cols, rows


def as_printed(r, j=0):
    """a row's own words up to column j ('Total assets [1] 59,828.0'): what a check of the quote finds on the page. A quote put
    together from the caption and the number drops the footnote mark and the last zero, and is then on no page"""
    return ' '.join(x for x in [r['lead'], *r['cells'][:j + 1]] if x)


SCALE = {'thousands': 1e3, 'millions': 1e6, 'billions': 1e9}


UNIT_SIGN = re.compile(r'[$\u00a2-\u00a5\u20a0-\u20cf]|^(CHF|SFr\.?|kr|z\u0142|RM|Rp)$')


def scales(title, head=''):
    """(money scale, share scale) from a page title such as '... - USD ($) shares in Millions, $ in Thousands'. head: the header of the value
    column. The unit is the one beside the column's own sign ("\u00a5 in Thousands, $ in Millions"); a column whose sign the title gives no unit
    for is printed in whole units, dollars under "\u20ab in Thousands" among them (a 20-F of 2025: $514.6M of assets was read as $514.6B)."""
    own = re.search(r'\b([A-Z]{3}) \(([^()]{1,4})\)', head or '') or re.search(r' - ([A-Z]{3}) \(([^()]{1,4})\)', title)
    units = [(u.lstrip('('), SCALE[k.lower()]) for u, k in re.findall(r'(\S+)\s+in\s+(thousands|millions|billions)\b', title, re.I)]
    signs = [(u, k) for u, k in units if UNIT_SIGN.search(u)]
    if own and signs:
        code, sign = own.groups()                             # "NT$" is the "$" of a column headed "TWD ($)"; "R$" is always Brazil's
        money = next((k for u, k in signs if u in (code, sign) or (u.endswith(sign) and u != 'R$')), None)
        if money is None:
            money = signs[0][1] if os.environ.get('SBS_MUTANT') == 'other-sign' else 1.0
    else:
        m = re.search(r'\$\s*in\s*(thousands|millions|billions)', title, re.I) or \
            re.search(r'(?<!shares )\bin (thousands|millions|billions)\b', title, re.I)      # "In Millions, unless otherwise specified"
        money = SCALE[m.group(1).lower()] if m else 1.0
    s = re.search(r'shares\s*in\s*(thousands|millions|billions)', title, re.I)
    return money, SCALE[s.group(1).lower()] if s else 1.0


WEAK = ('KRW', 'IDR', 'VND', 'COP', 'CLP', 'ARS', 'NGN', 'HUF', 'PYG', 'IRR', 'LBP')      # over 300 of them to a dollar


def page_scale(title, cols, rows, vc=0):
    """The money scale of the column read. A title that names one unit for two currencies ("$ in Millions" over a column in TWD ($) printed in
    full and one in USD ($)) is the unit of the column only when no rate of exchange could give the two columns' ratio."""
    money = scales(title, cols[vc] if len(cols) > vc else '')[0]
    codes = [(re.search(r'\b([A-Z]{3}) \(', c) or [None, None])[1] for c in cols]
    mine = codes[vc] if len(codes) > vc else None
    other = next((i for i, c in enumerate(codes) if c and mine and c != mine), None)
    if money == 1.0 or other is None or len(re.findall(r'(?<!shares )\bin (?:thousands|millions|billions)\b', title, re.I)) != 1 or os.environ.get('SBS_MUTANT') == 'one-unit-for-two':
        return money
    q = sorted(abs(a / b) for a, b in ((num(r['cells'][vc]), num(r['cells'][other])) for r in rows if len(r['cells']) > max(vc, other)) if a and b)
    return 1.0 if q and q[len(q) // 2] > (1e5 if mine in WEAK else 500) else money


def currency(title):
    m = re.search(r' - ([A-Z]{3}) \(', title)
    return m.group(1) if m else None


def parse_filing_summary(xml):
    """FilingSummary.xml -> [{name, long, menu, file}], read ONE <Report> block at a time so a name can never be paired
    with the next report's file."""
    out = []
    for blk in re.findall(r'<Report\b[^>]*>(.*?)</Report>', xml, re.S):
        g = lambda k: (lambda m: html.unescape(m.group(1)).strip() if m else '')(re.search(rf'<{k}>(.*?)</{k}>', blk, re.S))
        if g('HtmlFileName'):
            out.append({'name': g('ShortName'), 'long': g('LongName'), 'menu': g('MenuCategory'), 'file': g('HtmlFileName')})
    return out


NOT_STATEMENT = re.compile(r'parenthetical|\(details?\)|\(tables?\)|\(policies\)|components|supplement', re.I)


def pick(reps, rx, menu='Statements', avoid=None):
    c = [r for r in reps if re.search(rx, r['name'], re.I) and not NOT_STATEMENT.search(r['name'])
         and not (avoid and re.search(avoid, r['name'], re.I))]
    s = [r for r in c if r['menu'].lower() == menu.lower()]
    return (s or c or [None])[0]


BALANCE = r'balance sheets?|financial position|financial condition|statements? of condition'
NOTE_RX = re.compile(r'\binvestments?\b|marketable|fair value|\bcash\b|\bdebt\b|borrowings?|credit (facility|agreement)|'
                     r'\bleases?\b|notes payable|preferred', re.I)       # where a line's contents are broken out
INCOME = r'statements? of (consolidated )?(operations|income|earnings)|income statements?|operations and comprehensive'

# ---------------------------------------------------------------------------------------------------- classification
CASHLIKE = re.compile(r'cash|deposit|investment|securities|marketable|treasur|commercial paper|money[- ]market|\bbonds?\b|'
                      r'notes? receivable|funds held|held in (trust|escrow)|t-?bills?', re.I)
STRONG = re.compile(r'cash|securities|marketable|treasury (bills?|notes|bonds|securities)|commercial paper|money[- ]market|'
                    r'\bbonds?\b|time deposits?|certificates? of deposit|short[- ]?term investments?|bank deposits?|'
                    r'deposits? (with|at|in) (banks?|financial)|t-?bills?', re.I)
EXCLUDE = re.compile(r'equity securities|equity[- ]method|equity investments?|non-?marketable|joint ventures?|affiliate|'
                     r'\bassociates?\b|investments? in subsidiar|treasury (stock|shares)|right[- ]of[- ]use|goodwill', re.I)
REVIEW_FIRST = re.compile(r'surrender value|life insurance', re.I)
MIXED = re.compile(r'debt securities|debt (and|&|or) (other )?(marketable )?equity securities|available[- ]for[- ]sale|held[- ]to[- ]maturity|\bcash\b', re.I)
# Money lent or held under words CASHLIKE does not name: each stood on its own row, in no sum and no row to read, and the set's cash test
# read PASS (2026-12-28: "Finance receivables, net", "Loan receivable - related party", "Installment contracts receivable", "Customer funds",
# "Notes receivable from affiliates"). A row to read, never left out in silence. A loan's own costs and fees are no loan.
LENT = re.compile(r"\b(notes?|loans?|mortgages?|financ(e|ing)|instal?lments?( (contracts?|accounts?|sales?|plans?))?)( and (other )?(notes?|loans?|accounts?))? receivables?\b|"
                  r"\b(mortgage )?loans? (to|held (for|to))\b|\b(customer|client|merchant)s?['’]? funds\b(?! (payable|obligation|liabilit))", re.I)
GOVERNMENT_PAPER = re.compile(r'\bgovernment( and agency| agency)? obligations?\b', re.I)      # bonds and bills under another name

PREFERRED = re.compile(r'preferred (stock|shares|units)|preference shares', re.I)
# A common-stock row whose parenthetical names preferred shares authorized but none issued (EX-20F in the selftest, a made-up
# sheet; tag CommonStockValue) was read as a hybrid: a parenthetical's mention of preferred is not the row, and a
# common-stock concept is never one.
PARENS = re.compile(r'\([^()]*\)')
COMMON_TAG = re.compile(r'(^|:)CommonStock')
DEBT = re.compile(r'\bdebt\b|borrowings?|notes? payable|\bnotes\b|convertible|term loans?|revolv|lines? of credit|'
                  r'credit (facility|facilities|agreement)|\bloans?\b|commercial paper|\bbonds?\b|debentures?|overdrafts?|'
                  r'financing obligations?|\bindebtedness\b|\bmortgages? payables?\b', re.I)      # "Indebtedness, net" was in no sum and no row to read
NOTDEBT = re.compile(r'interest payable|accrued|deferred (revenue|income|tax)|income tax|accounts payable|debt securities|'
                     r'available[- ]for[- ]sale|held[- ]to[- ]maturity|derivative|contingent consideration|guarantee|'
                     r'asset retirement|unearned', re.I)
FIN_LEASE = re.compile(r'finance lease|capital lease|financing lease', re.I)
OP_LEASE = re.compile(r'operating lease', re.I)
LEASE = re.compile(r'\blease (liabilit|obligation)', re.I)
# May be a loan under words DEBT does not name ("Secured financing", "Floor plan payable", "Due to related party", "Liability related to sale
# of future royalties": each read a false PASS, 2026-12-27; "R&D funding liability", repayable with interest, and "Tax receivable agreements
# liability" were passed over without a word). A row to read, never left out in silence and never counted unread.
MAY_BE_DEBT = re.compile(r'\bfinancings?\b|\bfunding (liabilit|obligation)|\btax receivable agreements?\b|\btra (liabilit|obligation|payable)|floor ?plan|\bdue to (an? |the )?(related|affiliate|parent|officer|shareholder|stockholder)|'
                         r'\bmortgages?\b|securiti[sz]ation|warehouse (line|facilit)|sale[- ]leaseback|sales? of future|'
                         r'royalt(y|ies) (obligation|purchase|monetization)|mandatory redemption', re.I)
QUALIFIER = re.compile(r'(?:,\s*|\s+\(?)(?:net of|less|excluding|including)\b.*$|,\s*net\b.*$', re.I)
GENERIC = re.compile(r'^(less:?\s*|plus:?\s*)?((the )?(current|non-?current|long[- ]?term|short[- ]?term)'
                     r'( portion| maturities| installments| part)?|portion due within one year|due (with)?in one year|'
                     r'due after one year)(,?\s*net)?(\s*(of|,)\b.*)?$', re.I)
EQUITY_HEAD = re.compile(r"(stockholders|shareholders|shareowners|members|partners)['’]?\s*(equity|deficit|capital)|"
                         r"^equity\b|temporary equity|mezzanine", re.I)
# Tag local names that are not money. "...FairValueOfShares" is: a warrant liability under it was in no sum.
NOT_MONEY = re.compile(r'(PerShare|(?<!ValueOf)(?<!AmountOf)Shares(Authorized|Issued|Outstanding)?)$')
# A capitalization-first sheet (water utilities) prints the equity block, then
# long-term debt, then the current liabilities: the block's own total closes it, and what follows is liabilities again.
EQUITY_TOTAL_TAGS = {'StockholdersEquity', 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest',
                     'Equity', 'EquityAttributableToOwnersOfParent', 'PartnersCapital', 'MembersEquity',
                     'CapitalizationLongtermDebtAndEquity'}
EQUITY_TOTAL = re.compile(r"^total (common )?(stockholders|shareholders|shareowners|members|partners)['’]?\s*"
                          r"(equity|deficit|capital)\s*$|^total (equity|capitalization)\s*$", re.I)
# Long-term debt and equity in one sum: never a debt row, whatever it adds up to (PSEG's $41,496M was counted beside its $24,134M of debt).
CAPITALIZATION = re.compile(r"^total capitalization\s*$", re.I)
# "Current assets" with no word "total", under the concept of that total (ENB: counted beside its own parts).
CURRENT_TOTAL = re.compile(r'^current (assets|liabilities)\s*:?\s*$', re.I)
CURRENT_TOTAL_TAGS = {'AssetsCurrent', 'LiabilitiesCurrent', 'CurrentAssets', 'CurrentLiabilities'}
# Printed positive and with no "Less" before it (one utility: $27,956M of depreciation was added to the plant).
CONTRA_ASSET = re.compile(r'^accumulated (depreciation|amortization|depletion)\b', re.I)
# A debt concept is never equity, wherever the filer prints it.
DEBT_CONCEPT = re.compile(r'^(LongTermDebt|ShortTermBorrowings|ShorttermBorrowings|LongtermBorrowings|(Non)?[Cc]urrentBorrowings|'
                          r'Borrowings$|LinesOfCredit|LineOfCredit|LongTermLineOfCredit|NotesPayable|LongTermNotesPayable|'
                          r'CommercialPaper|DebtCurrent|DebtNoncurrent|DebtInstrumentCarryingAmount|SeniorNotes|'
                          r'ConvertibleNotesPayable|ConvertibleDebt|LoansPayable|SecuredDebt|UnsecuredDebt|OtherLongTermDebt|'
                          r'OtherBorrowings|BankOverdrafts|ShortTermBankLoansAndNotesPayable)(?!.*Abstract$)')
EQUITY_TAGS = {'StockholdersEquityAbstract', 'TemporaryEquityAbstract', 'EquityAbstract', 'PartnersCapitalAbstract',
               'MembersEquityAbstract', 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterestAbstract'}


TRADE_RECEIVABLE = re.compile(r'\b(trade|accounts|customer)\s+(and other\s+)?receivables?\b|^receivables?\b', re.I)


def asset_class(t):
    """Class of one asset-side text (a caption, or a tag read as words), or None if nothing in it is cash-like."""
    if os.environ.get('SBS_MUTANT') != 'software-is-cash':
        t = re.sub(r'\bmarketable software\b', 'software', t, flags=re.I)      # software made for sale, not a security
    lent = LENT.search(t) and os.environ.get('SBS_MUTANT') != 'money-lent-unread'
    if REVIEW_FIRST.search(t) and os.environ.get('SBS_MUTANT') != 'policy-needs-cash':
        return 'review'                                       # "Corporate-owned life insurance" says no word of cash
    if GOVERNMENT_PAPER.search(t) and os.environ.get('SBS_MUTANT') != 'government-paper-unread':
        return 'interest_bearing'
    if not CASHLIKE.search(t) and not lent:
        return None
    if EXCLUDE.search(t):
        return 'review' if MIXED.search(t) or lent else 'excluded'
    if REVIEW_FIRST.search(t):
        return 'review'
    return 'interest_bearing' if STRONG.search(t) else 'review'


def liability_class(t):
    if PREFERRED.search(t):
        return 'hybrid'
    s = QUALIFIER.sub('', t)                                  # "Long-term debt, net of issuance costs" is debt
    fin, op = FIN_LEASE.search(s), OP_LEASE.search(s)
    if DEBT.search(s) and not NOTDEBT.search(s):
        return 'debt'
    if fin and op:
        return 'review'
    if fin:
        return 'finance_lease'
    if op:
        return 'operating_lease'
    if LEASE.search(s):
        return 'lease'
    return None


def classify(side, caption, tag, heading):
    """(class, via). Caption first; then the tag read as words; then, only for a bare portion row ("Noncurrent
    portion", "Less current maturities"), the heading it sits under."""
    if side == 'equity':
        if COMMON_TAG.search(tag or ''):
            return ('other', None)
        return ('hybrid', 'caption') if PREFERRED.search(PARENS.sub('', caption)) else ('other', None)
    f = asset_class if side == 'asset' else liability_class
    if side == 'asset' and TRADE_RECEIVABLE.search(caption) and not re.search(r'\bnotes?\b|\binstal?lments?\b', caption, re.I):
        return 'other', 'caption'                             # "Trade receivables" tagged AccountsAndNotesReceivable
    c, ct = f(caption), f(words(tag))
    if side == 'asset' and c in ('review', 'interest_bearing') and ct == 'excluded':
        return 'excluded', 'tag'                              # "Investments" tagged EquityMethodInvestments
    if side == 'asset' and c == 'review' and ct == 'interest_bearing':
        return 'interest_bearing', 'tag'                      # "Investments" tagged as available-for-sale debt securities
    if c:
        return c, 'caption'
    if ct:
        return ct, 'tag'
    if heading and GENERIC.match(caption):
        c = f(heading)
        if c:
            return c, 'heading'
    if side == 'liability':                                   # last, so no row another rule has classed is touched
        if MAY_BE_DEBT.search(caption) and not NOTDEBT.search(caption):
            return 'review', 'caption'
        if MAY_BE_DEBT.search(words(tag)) and not NOTDEBT.search(caption + ' ' + words(tag)):
            return 'review', 'tag'
    return 'other', None


DISPOSAL = re.compile(r'held[- ]for[- ]sale|disposal group|discontinued operations', re.I)
TOTAL_CAPTION = re.compile(r'^total\b|,\s*total\s*$', re.I)      # "Total current assets" · "Liabilities, Current, Total"
TOTAL_TAGS = {'AssetsCurrent', 'AssetsNoncurrent', 'LiabilitiesCurrent', 'LiabilitiesNoncurrent', 'StockholdersEquity',
              'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest', 'CurrentAssets', 'NoncurrentAssets',
              'CurrentLiabilities', 'NoncurrentLiabilities', 'Equity', 'EquityAttributableToOwnersOfParent'}


def is_side_total(word, cap, tl):
    """The row that ends the assets (word='assets') or the liabilities. "Total assets held-for-sale" is a line, not that
    total: read as the total, it split a sheet at a few percent of its size — its debt landed in equity."""
    if tl:
        if tl == word.capitalize():
            return True
        if DISPOSAL.search(words(tl)) or tl.startswith(('AssetsOf', 'LiabilitiesOf')):
            return False
    return bool(re.match(rf'total {word}\b', cap, re.I)) and not DISPOSAL.search(cap)


def kind(side, cls, cap, tag):
    """What a row adds to in the screen's sums: its class if it is counted (debt, a lease, a hybrid, cash-like, review,
    excluded), 'receivable' for the illiquid floor's receivables, else 'other'. Dropping an 'other' row as a subtotal
    changes no sum the screen reports; dropping any other kind of row can (EX-LTD: the whole long-term debt)."""
    if cls != 'other':
        return f'{side}:{cls}'
    if side == 'asset' and re.search(r'receivable', cap + ' ' + words(tag), re.I):
        return 'receivable'
    return 'other'


def head_key(h):
    return re.sub(r'[\s:]+$', '', (h or '').split(' | ')[0].strip().lower())


def rounding_room(n, total, money):
    """How far n rows, each rounded to the page's unit, may miss their printed total: a unit, or a quarter of a unit a row where that is
    under a ten-thousandth of the total (GE's 13 asset rows miss $130,169M by 2). A larger miss is a row, not rounding. A sheet printed in
    whole dollars whose total ends in three zeros is rounded to thousands."""
    if money == 1.0 and abs(total) >= 1e6 and abs(total) % 1000 == 0 and os.environ.get('SBS_MUTANT') != 'whole-dollars-exact':
        money = 1000.0
    return max(money, min(n / 4 * money, 1e-4 * abs(total)))


def value_column(rows):
    """The index of the period column that carries the statement: the first, unless it is nearly blank (under half the
    money cells of the fullest column), then the fullest. A first column with fewer cells than the prior one is normal
    (a loan repaid, investments sold) and stays the value column.
    CCI's 10-Q for 2026-06-30 printed a blank first column mislabelled "Dec. 31, 2026" (two stray cells in it): read as the
    value column, it gave no total assets and debt $0 against $18,239M."""
    n = {}
    for r in rows:
        if NOT_MONEY.search((r['tag'] or '').split(':')[-1]):
            continue
        for j, c in enumerate(r['cells']):
            n[j] = n.get(j, 0) + (num(c) is not None)
    if not n:
        return 0
    best = max(sorted(n), key=lambda j: n[j])
    return best if 2 * n.get(0, 0) < n[best] else 0


DEBT_ZERO = 'DEBT $0 BUT'


def debt_zero_alarm(lines):
    """A screen whose debt is $0 while a row carrying a debt concept has a value this period has lost that row (a wrong
    column, an unsplit sheet, a side read as equity). Never a pass: the run fails loudly and the row is named."""
    if any(l['side'] == 'liability' and l['class'] == 'debt' and l['value'] for l in lines):
        return None
    hit = [l for l in lines if l['value'] and l['class'] != 'subtotal' and DEBT_CONCEPT.search((l['tag'] or '').split(':')[-1])]
    hit = hit or [l for l in lines if l['value'] and DEBT_CONCEPT.search((l['tag'] or '').split(':')[-1])]
    if not hit:
        return None
    return (f'{DEBT_ZERO} {len(hit)} row(s) with a debt concept carry a value this period: '
            + '; '.join(f"{l['caption'][:60]} ({l['tag']}, {l['value']:,.0f}, side {l['side']}, class {l['class']})"
                        for l in hit[:6]) + ' — the sheet was misread; do not use this screen')


def read_balance_sheet(page):
    """The statement -> (lines, totals, checks). Values are scaled to whole currency units."""
    title, cols, rows = parse_page(page)
    vc = value_column(rows)
    money = page_scale(title, cols, rows, vc)
    # The page's last printed digit, in its own units (27.5 in $ millions: 0.1). A sum matches to that digit, never to
    # half a unit of the scale: EX-LTD's 27.4 "equalled" its 27.5 of debt under a 0.5 tolerance.
    unit = 10.0 ** -max((places(r['cells'][vc]) for r in rows if len(r['cells']) > vc and num(r['cells'][vc]) is not None
                         and not NOT_MONEY.search((r['tag'] or '').split(':')[-1])), default=0)
    side, heading, lines, checks = 'asset', None, [], []
    eq_by_heading = False       # equity entered on a heading (not after "Total liabilities"): its total may close it
    totals = {'total_assets': None, 'total_liabilities': None, 'totals_printed': {}}
    if vc:
        checks.append(f'the first period column ("{cols[0] if cols else "?"}") is nearly blank: the values are read from column '
                      f'{vc + 1} ("{cols[vc] if len(cols) > vc else "?"}") — confirm it is the period end')
    before = []                 # the liability rows before an equity block: "Total capitalization" after it may hold them
    window, local = [], []      # non-subtotal rows on this side; and only those since the last heading or subtotal
    face_heads = {}             # a heading's caption -> the side it sits on (to place member rows after the last total)
    for r in rows:
        cap, tag = r['caption'], r['tag']
        if NOT_MONEY.search((tag or '').split(':')[-1]):
            continue                                          # a par value or a share count, not money
        v = num(r['cells'][vc]) if len(r['cells']) > vc else None   # the value column only, never a prior period's
        # The totals by caption, or by tag: a filer that prints XBRL's standard labels ("Assets", "Liabilities") has no
        # "Total assets" row, and the sides were never split — its liabilities read as assets.
        # Never after the statement's last total: a member's own "Total Assets" there (DE's securitized receivables,
        # $6.5B) was read as the statement's ($107.6B) and the sheet came out -216% non-liquid.
        tl = (tag or '').split(':')[-1]
        if side != 'after' and is_side_total('assets', cap, tl):
            totals['total_assets'] = v * money if v is not None else None
            totals['totals_printed']['total_assets'] = as_printed(r, vc)
            side, heading, window, local = 'liability', None, [], []
            continue
        if side != 'after' and (re.match(r'total liabilities\s*(and|&)', cap, re.I) or tl.startswith('LiabilitiesAnd')):
            # The statement's last total equals total assets. Rows SEC prints after it are member breakdowns (intangibles by class,
            # amounts due from and to related parties), not equity: read as equity, they hid an asset and a liability.
            if v is not None and totals['total_assets'] is not None and abs(v * money - totals['total_assets']) <= money:
                side, heading, window, local = 'after', None, [], []
            continue
        if side == 'liability' and is_side_total('liabilities', cap, tl):
            totals['total_liabilities'] = v * money if v is not None else None
            totals['totals_printed']['total_liabilities'] = as_printed(r, vc)
            side, heading, window, local = 'equity', None, [], []
            eq_by_heading = False
            continue
        if v is None and len(r['cells']) > vc and re.search(r'\d', re.sub(r'\[\d+\]', '', r['cells'][vc] or '')):
            checks.append(f'"{cap}" prints "{r["cells"][vc][:40]}", which was not read as a number: it is in no sum; read the page')
        if all(num(c) is None for c in r['cells']):           # a heading row: no number in any column
            heading, local = cap + (' | ' + words(tag) if tag else ''), []
            tname = (tag or '').split(':')[-1]
            if side == 'liability' and not re.match(r'liabilities', cap, re.I) and (
                    EQUITY_HEAD.search(cap) or tname in EQUITY_TAGS):
                side, before, window = 'equity', window, []
                eq_by_heading = True
            if side != 'after':
                face_heads.setdefault(head_key(cap), side)
            continue
        less = bool(v and v > 0 and (re.match(r'less\b', cap, re.I) or side == 'asset' and CONTRA_ASSET.match(cap)))
        v = -v if less else v                                 # "Less ..." printed positive is still subtracted
        line = {'side': side, 'caption': cap, 'tag': tag, 'value': (v or 0.0) * money, 'raw': v or 0.0, 'printed': as_printed(r, vc)}
        if less:
            line['less_printed_positive'] = True
        if v is None:                                         # captioned, blank this period: 0, not last period's
            line['value_column_blank'] = True
        # How the filing itself says a row is a total. Its caption ("Total ...", or XBRL's "..., Total") is a
        # declaration. SEC's total-row style (the filer's total label) and a current/non-current/equity total concept are
        # marks, not proof: RVTY's "Property, plant and equipment, net" and TECH's "Other assets" carry the style with
        # nothing above them that adds up to it.
        disposal = DISPOSAL.search(cap + ' ' + words(tag))
        declared = bool(TOTAL_CAPTION.search(cap) or CURRENT_TOTAL.match(cap) and tl in CURRENT_TOTAL_TAGS) and not disposal
        marked = not declared and not disposal and bool(r.get('total_row') or tl in TOTAL_TAGS)
        if side == 'after':
            line['class'], line['via'] = 'other', 'after the last total'
            line['_after'] = {'marked': declared or marked, 'heading': heading}
            lines.append(line)
            continue
        if side == 'equity' and DEBT_CONCEPT.search(tl):
            line['side'] = 'liability'                        # YORW's "LONG-TERM DEBT" (LongTermDebtNoncurrent) in equity
            line['debt_concept_off_equity'] = True
        rside = line['side']
        cls, via = classify(rside, cap, tag, heading)
        if CAPITALIZATION.match(cap) or tl == 'CapitalizationLongtermDebtAndEquity':
            cls, via = 'other', None
        line['_kind'] = kind(rside, cls, cap, tag)
        # Which rows above it a row adds up from. A declared or marked total: any run of rows above it on its side (an
        # inner subtotal is skipped), or failing that the rows since the last heading or subtotal, to the rounding of
        # its parts (half a printed unit each). An unmarked row: >= 2 rows since the last heading or subtotal (gross,
        # less depreciation, net), to the printed digit.
        k_found, parts = None, []
        if v:
            for pool in ((window, local) if declared or marked else (local,)):
                acc = 0.0
                for k, j in enumerate(reversed(pool), 1):
                    acc += lines[j]['raw']
                    if (abs(acc - v) <= unit * (k + 1) / 2 + 1e-9) if declared or marked else (
                            k >= 2 and abs(acc - v) < unit / 2):
                        k_found, parts = k, pool[-k:]
                        break
                if k_found:
                    break
        own_kind = all(lines[j]['_kind'] == line['_kind'] for j in parts)
        if declared:
            # A declared total of a counted kind that equals no run of rows above it is the only place its amount is
            # printed: dropping it would drop the debt (or cash) itself, so it is counted, and said so.
            subtotal = bool(k_found) or line['_kind'] == 'other' or not v
        else:
            # Otherwise a row is a subtotal only when it adds up from rows above it AND, unless it is an 'other' row
            # (dropping one changes no sum), those rows are its own kind. EX-LTD's debt came within a digit of a deferred
            # tax row and the current total: it is not their subtotal.
            subtotal = bool(k_found) and (line['_kind'] == 'other' or own_kind)
        if subtotal:
            line['class'] = 'subtotal'
            line['via'] = ('caption' if declared else 'total style' if r.get('total_row') else
                           'total concept' if marked else 'arithmetic')
            short = (v or 0.0) - sum(lines[j]['raw'] for j in local)
            # A subtotal opens the next run of parts: "Total property, gross", then "Less accumulated depreciation", then
            # "Property, net" — the net row equals the two, and read as a line it counted the property twice.
            local = [len(lines)] if v else []
            if k_found:
                line['sums_rows_above'] = k_found
            elif rside != 'equity' and v:
                checks.append(f'"{cap}" does not equal the rows above it — a component may be missing; read the page')
                line['_short'] = (short, checks[-1])
            if not declared and not marked and rside != 'equity':
                checks.append(f'"{cap}" was treated as a subtotal because it equals the {k_found} rows above it — confirm')
        else:
            line['class'], line['via'] = cls, via
            if rside == 'asset' and line['class'] == 'interest_bearing' and re.search(r'restricted', cap + words(tag), re.I):
                line['restricted'] = True
            if line['class'] == 'hybrid' and not v:
                line['class'] = 'other'
            if heading and line['via'] == 'heading':
                line['heading'] = heading.split(' | ')[0]
            if declared:
                checks.append(f'"{cap}" is captioned as a total but equals no run of rows above it — counted as a '
                              f'{line["class"]} line, since no row above carries its amount; confirm on the page')
            elif k_found:
                checks.append(f'"{cap}" equals the {k_found} rows above it, but they are not all {line["class"]} rows — '
                              'counted as a line, not a subtotal; confirm on the page')
            if v:                                             # a 0 row sums nothing: as a part it would make the next
                window.append(len(lines))                     # equal row look like a subtotal and drop it from the sums
                local.append(len(lines))
        lines.append(line)
        if side == 'equity' and eq_by_heading and (tl in EQUITY_TOTAL_TAGS or EQUITY_TOTAL.match(cap)):
            # The equity block's total closes it. On a capitalization sheet the long-term debt and the current
            # liabilities follow: read as equity, WTRG's $8.5B of debt was $0. The total stays a part, so
            # "Total capitalization" (equity + long-term debt) adds up from the rows above it.
            side, window, local, eq_by_heading = 'liability', before + [len(lines) - 1], [len(lines) - 1], False
            before = []
    # Rows reported only by a member (related party / non-related party, by instrument) are printed after the last
    # total, and the face carries no undimensioned row for them: EX-MBR's long-term debt, PRM's mandatorily redeemable preferred.
    # Such rows — concept not on the face, under a heading the face uses (or, with none, words that place them) — are
    # counted on that side when, together, they close its reconciliation to the printed digit. Breakdowns of a face row
    # (DE's "Other assets" by member) share its concept and stay off.
    face_tags = {l['tag'] for l in lines if l['side'] != 'after' and l['tag']}

    def after_side(l):
        """The side a row after the last total belongs to: its heading's, where the face uses that heading; with no
        heading at all (CR prints "Short-term borrowings", $11.3M, bare after its last total), its own words'."""
        if l['_after']['heading']:
            return face_heads.get(head_key(l['_after']['heading']))
        if liability_class(l['caption']) or liability_class(words(l['tag'])):
            return 'liability'
        return 'asset' if asset_class(l['caption']) or asset_class(words(l['tag'])) else None

    def take(cand, s, why):
        for l in cand:
            h = l['_after']['heading']
            l['side'] = s
            l['class'], l['via'] = classify(s, l['caption'], l['tag'], h)
            l['after_last_total'] = True
            if h:
                l['heading'] = h.split(' | ')[0]
            if s == 'asset' and l['class'] == 'interest_bearing' and re.search(r'restricted', l['caption'] + words(l['tag']), re.I):
                l['restricted'] = True
        checks.append(f'{len(cand)} row(s) printed after the last total, their concept nowhere on the face, are counted '
                      f'on the {s} side because together they close {why}: '
                      + '; '.join(f'{l["caption"]} ({l["class"]})' for l in cand[:6]) + ' — confirm on the page')
        # a subtotal that was short by these very rows is no longer in doubt: the missing component is found
        for l in lines:
            gap, said = l.get('_short') or (0, None)
            if said in checks and l['side'] == s and abs(gap - sum(c['raw'] for c in cand)) <= unit / 2:
                checks.remove(said)
    for s, key in (('asset', 'total_assets'), ('liability', 'total_liabilities')):
        cand = [l for l in lines if l['side'] == 'after' and l['raw'] and not l['_after']['marked']
                and l['tag'] not in face_tags and after_side(l) == s]
        if totals[key] is None:                               # no such total on the page: a subtotal these rows complete to the digit
            if cand and any(l['side'] == s and '_short' in l and abs(l['_short'][0] - sum(c['raw'] for c in cand)) <= unit / 2 for l in lines):
                take(cand, s, 'the gap of a subtotal')
            continue
        gap = totals[key] / money - sum(l['raw'] for l in lines if l['side'] == s and l['class'] != 'subtotal')
        if cand and abs(gap) >= unit and abs(sum(l['raw'] for l in cand) - gap) <= unit + 1e-9:
            take(cand, s, 'its reconciliation')
    after = [l['caption'] for l in lines if l['side'] == 'after' and l['raw']]
    if after:
        checks.append(f'{len(after)} row(s) printed after the statement\'s last total (a member breakdown, on no side): '
                      + '; '.join(after[:6]) + ' — if a side does not reconcile below, they are why')
    if totals['total_assets'] is None:
        checks.append('no "Total assets" row: the sides could not be split — read the page')
    else:
        own = [l['raw'] for l in lines if l['side'] == 'asset' and l['class'] != 'subtotal']
        s = sum(own) * money
        if abs(s - totals['total_assets']) > rounding_room(sum(map(bool, own)), totals['total_assets'], money):
            checks.append(f'asset rows sum to {s:,.0f}, Total assets is {totals["total_assets"]:,.0f}: a row was missed or '
                          'double-counted — read the page before using any sum')
    tl = totals['total_liabilities']
    if tl is not None:                                        # no such row on many filers: then nothing to reconcile
        liab = [l for l in lines if l['side'] == 'liability' and l['class'] != 'subtotal']
        dl = sum(l['raw'] for l in liab if l['class'] != 'other') * money
        if dl > tl + money:
            checks.append(f'debt, lease and hybrid rows sum to {dl:,.0f}, more than Total liabilities {tl:,.0f}: a row was '
                          'read from the wrong column or misclassed — read the page before using the debt side')
        s = sum(l['raw'] for l in liab) * money
        if abs(s - tl) > rounding_room(sum(bool(l['raw']) for l in liab), tl, money):
            checks.append(f'liability rows sum to {s:,.0f}, Total liabilities is {tl:,.0f}: a row was missed or '
                          'double-counted — read the page before using any sum')
    for l in lines:
        for k in ('raw', '_kind', '_after', '_short'):
            l.pop(k, None)
    alarm = debt_zero_alarm(lines)
    if alarm:
        checks.insert(0, alarm)
    return title, cols, money, lines, totals, checks


def sums(lines):
    def tot(side, cls, **kw):
        return sum(l['value'] for l in lines if l['side'] == side and l['class'] == cls
                   and all(l.get(k) == v for k, v in kw.items()))
    ib, rv = tot('asset', 'interest_bearing'), tot('asset', 'review')
    debt = tot('liability', 'debt')
    hyb = tot('liability', 'hybrid') + tot('equity', 'hybrid')
    fin, op, ls = tot('liability', 'finance_lease'), tot('liability', 'operating_lease'), tot('liability', 'lease')
    return {
        'asset_side': {'interest_bearing': ib, 'review': rv, 'upper_bound': ib + rv,
                       'restricted_included': tot('asset', 'interest_bearing', restricted=True),
                       'excluded': tot('asset', 'excluded')},
        'debt_side': {'debt': debt, 'hybrid': hyb, 'finance_leases': fin, 'operating_leases': op,
                      'leases_unspecified': ls, 'review': tot('liability', 'review'),
                      'excl_leases': debt + hyb, 'incl_finance_leases': debt + hyb + fin,
                      'incl_all_leases': debt + hyb + fin + op + ls},
    }


FIN_LEASE_TAGS = ('FinanceLeaseLiabilityCurrent', 'FinanceLeaseLiabilityNoncurrent', 'FinanceLeaseLiability')


def row_side(l):
    """'current', 'noncurrent' or None: what a liability row's tag, else its caption, says of when it falls due."""
    t = (l.get('tag') or '').split(':')[-1]
    if t.endswith(('Noncurrent', 'NonCurrent')):
        return 'noncurrent'
    if t.endswith('Current'):
        return 'current'
    c = l['caption']
    if re.search(r'(less|net of|excluding|after)[^,;]{0,12} current|non-?current', c, re.I):
        return 'noncurrent'
    if re.search(r'\bcurrent (portion|maturit|instal)|within one year', c, re.I):
        return 'current'
    return 'noncurrent' if re.search(r'long[- ]term|after one year', c, re.I) else 'current' if re.search(r'\bcurrent\b|short[- ]term', c, re.I) else None


def xbrl_row(cls, what, tag, value, sources, side='liability'):
    """a row the statement does not print, from one XBRL fact; its source is the record that carries it"""
    return {'side': side, 'caption': what, 'tag': 'us-gaap:' + tag, 'value': float(value), 'class': cls, 'via': 'xbrl_fact',
            'source': (sources or {}).get(tag)}


def hidden_finance_leases(lines, facts, sources=None, places=None):
    """Finance-lease liabilities the filing tags in XBRL but prints inside another balance-sheet row (ORCL 10-Q 2026-08-31:
    $749M in "Other current liabilities" and $8,436M in "Other non-current liabilities", which the screen read as 0).
    `facts` is {tag: value or None} for FIN_LEASE_TAGS at the statement date in THIS filing; `places` is {tag: [concepts]}, the rows the
    filer itself says hold them.
    With no lease on the face, every part is counted. With one there, each half (current, non-current) is looked for by itself: one half
    with its own row beside the other inside "Other long-term liabilities" read 45 of 145 as the debt (2026-12-27). A half is left out
    when its concept is a row, or a row that names a lease, falls due at the same time and is at least as large can hold it. It is counted
    when the filer's own list puts it in a row that is not debt, or when no debt row could hold it. What is left cannot be told from the
    facts: a row to read ('review').
    The statement page does not print these values, so each added row carries `source` ({tag: {url, quote}}): the SEC page that
    does, and its record word for word. The E-line cites that, never the statement page."""
    liab = [l for l in lines if l['side'] == 'liability' and l['class'] != 'subtotal']
    face = {(l.get('tag') or '').split(':')[-1]: l for l in lines}
    C, N, T = FIN_LEASE_TAGS
    cur, nonc, tot = (facts.get(t) for t in FIN_LEASE_TAGS)
    row = lambda cls, t, v: xbrl_row(cls, f'Finance lease liabilities ({t}; an XBRL fact with no row of its own: inside '
                                     'another balance-sheet line, read the lease note)', t, v, sources)
    named = [l for l in liab if l['class'] == 'finance_lease' or
             (l['class'] in ('debt', 'lease', 'review') and re.search(r'lease', l['caption'] + ' ' + words(l.get('tag')), re.I))]
    if not named and not set(face) & set(FIN_LEASE_TAGS):
        parts = [(t, v) for t, v in ((C, cur), (N, nonc)) if v]
        if tot and tot > 1.005 * sum(v for _, v in parts):    # one half alone is tagged, or none: the total holds both
            parts = [(T, tot)]
        return [row('finance_lease', t, v) for t, v in parts]
    if T in face:
        return []
    room = [[row_side(l), l['value']] for l in named if (l.get('tag') or '').split(':')[-1] not in (C, N)]
    out = []
    for t, v, due in sorted(((t, v, d) for t, v, d in ((C, cur, 'current'), (N, nonc, 'noncurrent')) if v and t not in face), key=lambda x: -x[1]):
        at = [face.get(n) for n in (places or {}).get(t) or (places or {}).get(T) or []]
        if at and all(at):
            if all(l['class'] not in ('other', 'subtotal') for l in at):
                continue
            if all(l['class'] == 'other' for l in at):
                out.append(row('finance_lease', t, v))
                continue
        fits = sorted((r for r in room if r[0] in (due, None) and r[1] >= 0.995 * v), key=lambda r: r[0] is None)
        if fits:
            fits[0][1] -= v
            continue
        maybe = any(r[0] in (due, None) for r in room) or \
            any(l['class'] == 'debt' and l not in named and row_side(l) in (due, None) and l['value'] >= v for l in liab)
        out.append(row('review' if maybe else 'finance_lease', t, v))
    if tot and not out and not (cur and nonc):                # a half nobody tagged, seen only in the total
        seen = sum(face[t]['value'] for t in (C, N) if t in face) + sum(l['value'] for l in named if (l.get('tag') or '').split(':')[-1] not in (C, N))
        if tot > 1.005 * seen:
            out.append(row('review', T, tot))
    return out


LEASE_PAIRS = {'current': ('FinanceLeaseLiabilityCurrent', 'OperatingLeaseLiabilityCurrent'),
               'noncurrent': ('FinanceLeaseLiabilityNoncurrent', 'OperatingLeaseLiabilityNoncurrent'),
               None: ('FinanceLeaseLiability', 'OperatingLeaseLiability')}


def split_leases(lines, facts, sources=None, step=1.0):
    """(lines, captions counted whole). A row that holds finance leases and rent together ("Lease liabilities") is counted as debt whole,
    though rent is not debt for a US filer (693.0 of 1,100.4 was rent, 2026-12-27). It is split only when the filing's own tags for the
    two add up to the row, to its printed digit (`step`: the statement's scale); else it stays whole and its caption is returned."""
    out, whole, face = [], [], [(l.get('tag') or '').split(':')[-1] for l in lines]
    for l in lines:
        text = l['caption'] + ' ' + words(l.get('tag'))
        if not (l['side'] == 'liability' and l['value'] and (l['class'] == 'lease' or (
                l['class'] == 'review' and FIN_LEASE.search(text) and OP_LEASE.search(text)))):
            out.append(l)
            continue
        own, (F, O) = (l.get('tag') or '').split(':')[-1], LEASE_PAIRS[row_side(l)]
        fin, op = facts.get(F) or 0, facts.get(O) or 0
        if op and abs(fin + op - l['value']) <= 1.5 * step and not any(t in face for t in (F, O) if t != own):
            what = f'{{}} inside "{l["caption"][:60]}" ({{}}, an XBRL fact)'
            out += [xbrl_row('finance_lease', what.format('Finance lease', F), F, fin, sources)] if fin else []
            out.append(dict(l, **{'class': 'operating_lease', 'via': 'tag'}) if own == O else
                       xbrl_row('operating_lease', what.format('Operating lease', O), O, op, sources))
            continue
        out.append(l)
        whole += [l['caption']] if l['class'] == 'lease' else []
    return out, whole


# The cash value of life insurance: an asset the screen reads as a row ('review') when the statement prints it. Printed inside "Other
# assets" it was silent, and a B2 of 28.9% read PASS where 35.7% was right (2026-12-27).
LIFE = re.compile(r'<[\w.-]+:\w*(?:LifeInsurance|CashSurrenderValue)')
LIFE_TAGS = ('CashSurrenderValueOfLifeInsurance', 'LifeInsuranceCorporateOrBankOwnedAmount', 'BankOwnedLifeInsurance')
CONCEPT = 'https://data.sec.gov/api/xbrl/companyconcept/CIK{:010d}/us-gaap/{}.json'


def life_insurance(cik, lines, inst, period, unit, ua):
    """(rows, True when no amount was found) for life insurance the filing tags and no row shows. The amount is this filing's own balance; else the newest one the
    company filed in the year before the statement date, from SEC's concept service (one request, a second only when the first tag was never
    used), its date in the caption. It is a row to read, so a PASS falls only if it would fail with it. With no amount a check holds B2."""
    if not LIFE.search(inst['body']) or any(REVIEW_FIRST.search(l['caption'] + ' ' + words(l.get('tag'))) for l in lines):
        return [], False
    what = 'Cash value of life insurance ({} at {}{}; the balance sheet shows no row for it, it may be inside other assets)'
    vals, src = sheet_facts(inst, LIFE_TAGS, period, unit)
    vals = {t: v for t, v in vals.items() if v}
    if vals:
        t = max(vals, key=vals.get)
        return [xbrl_row('review', what.format(t, period, ''), t, vals[t], src, 'asset')], False
    for t in LIFE_TAGS[:2]:
        url = CONCEPT.format(cik, t)
        try:
            body = get(url, ua)
            got = [x for x in json.loads(body)['units'].get(unit, []) if not x.get('start') and x['val'] > 0
                   and 0 <= (dt.date.fromisoformat(period) - dt.date.fromisoformat(x['end'])).days <= MAX_DAYS]
        except urllib.error.HTTPError as e:
            if e.code == 404:                                 # the company never used this tag
                continue
            break
        except (OSError, ValueError, KeyError, TypeError):    # not read is no amount, never a zero
            break
        if got:
            x = max(got, key=lambda x: (x['end'], x.get('filed', '')))
            quote = f'"end":"{x["end"]}","val":{x["val"]}'
            if quote in body:
                row = xbrl_row('review', what.format(t, x['end'], ', from another filing'), t, x['val'], {t: {'url': url, 'quote': quote}}, 'asset')
                return [dict(row, as_of=x['end'])], False
        break
    return [], True


# Debt concepts a filer may put on a line inside another row. The first group is often the very line tagged LongTermDebtNoncurrent (or no
# debt at all), so it is only ever a row to read, and never beside a debt row of the same amount. The second are totals of what is owed.
OTHER_DEBT_TAGS = ('OtherLongTermDebtNoncurrent', 'OtherLongTermDebtCurrent', 'OtherLongTermDebt')
TOTAL_DEBT_TAGS = ('LongTermDebtNoncurrent', 'LongTermDebtCurrent', 'ShortTermBorrowings', 'LongTermDebt', 'DebtLongtermAndShorttermCombinedAmount')


def hidden_debt(lines, facts, sources=None):
    """Debt the filing tags and prints inside a row that is not debt ("Other long-term liabilities" holding 100 tagged
    OtherLongTermDebtNoncurrent read as nothing, 2026-12-27), as rows to read: a PASS falls only if it would fail with them counted.
    A debt total counts here only when it is over all the debt on the face by more than a tenth: principal against carrying value is less."""
    counted = [l for l in lines if l['side'] == 'liability' and l['class'] in ('debt', 'hybrid', 'finance_lease', 'lease', 'review')]
    face = {(l.get('tag') or '').split(':')[-1] for l in lines}
    debt = [l['value'] for l in counted if l['class'] == 'debt']
    same = lambda v: any(abs(v - x) <= 0.005 * v for x in debt + [sum(debt)])
    what = 'Debt inside another balance-sheet line ({}; an XBRL fact with no row of its own, read the debt note)'
    got = [(t, facts[t]) for t in OTHER_DEBT_TAGS if facts.get(t) and t not in face and not same(facts[t])]
    if len(got) > 1:                                          # the total of the two halves is not a third line
        got = [x for x in got if x[0] != 'OtherLongTermDebt']
    total = max(((t, facts[t]) for t in TOTAL_DEBT_TAGS if facts.get(t) and t not in face), key=lambda x: x[1], default=None)
    if total and total[1] > 1.1 * sum(l['value'] for l in counted) and total[1] > sum(v for _, v in got):
        got = [total]
    part = 'Debt named apart in the notes ({}; an XBRL fact with no row of its own; if the debt note lists it inside the debt already counted, it is no second debt)'
    return [xbrl_row('review', (part if t in OTHER_DEBT_TAGS and sum(debt) >= v else what).format(t), t, v, sources) for t, v in got]


# a balance whose name says it is a loan, or money raised in another way that is owed back
LOAN = re.compile(r'\b(in)?debt(edness)?\b|\bborrowings?\b|\bloans?\b|\bnotes? payable\b|\b(senior|convertible|promissory|secured|unsecured|bridge|subordinated|long term|short term|surplus|medium ?term)\b.*\bnotes?\b|\bborrowed funds\b|\blines? of credit\b|'
                  r'\bcredit facilit|\boverdraft|\bcommercial paper\b|\bbonds?\b|\bmortgages?\b|\bdebentures?\b|\bfinanc(ings?|ed)\b(?! leases?\b)|\bfinance (liabilit|obligation|payable)|\bsale of (future|royalt|revenue)|'
                  r'\blease ?back|\binsurance premiums? (payable|liabilit|note)|\bfloor ?plan|\bdue to (related|affiliate|officer|director|shareholder|stockholder|parent)')
# such a word anywhere and the figure is no balance owed: money lent to others, what may still be drawn, a worth, a movement
NO_LOAN = re.compile(r'receivable|securit(y|ies)\b|held to maturity|allowance|bad debt|deferred tax|covenant|collateral|pledged|letters? of credit|\bshares?\b|\bprice\b|ratio\b|percent|number|threshold|\b(gains?|loss(es)?)\b|'
                     r'capacity|undrawn|unused|unborrowed|available|liquidity|authori[sz]ed|maximum|minimum|commitments?|notional|fair value|face amount|average|proceeds|(in|de)crease|repurchase(?! agreements\b)|extinguish|'
                     r'principal payments?|payments? due|maturities repayments|\bfuture\b(?! royalt| revenue)|pro forma|business combination|\bacquired\b|subsequent|on real estate|(?<!long )(?<!short )\bterm$')
# such a word in a tag that names a loan: what the figure is instead
NEVER_OWED = {
    r'\bin excess of\b': 'DebtInstrumentConvertibleIfConvertedValueInExcessOfPrincipal',      # what the shares are worth over the debt
    r'\bconversion\b': 'DebtInstrumentConvertibleConversionPrice1',
    r'\bbook value\b': 'SaleLeasebackTransactionNetBookValue',                                # the property sold and rented back
    r'\baccumulated depreciation\b': 'SaleLeasebackTransactionAccumulatedDepreciation',
    r'\bassets\b': 'TransfersAccountedForAsSecuredBorrowingsAssetsCarryingAmount',            # what stands behind the loan
    r'\bheld for sale\b': 'LoansHeldForSaleMortgages',                                        # money lent to others, from here to "servicing"
    r'\bheld in\b': 'InventoryRealEstateMortgageLoansHeldInInventory',
    r'\bsecuriti[sz](ed|ation)\b': 'PrincipalAmountOutstandingOnLoansSecuritized',
    r'\bforeclosure\b': 'MortgageLoansInProcessOfForeclosureAmount',
    r'\binsurance policy\b': 'LoansInsurancePolicy',
    r'\bservicing\b': 'MortgageServicingRightsMSRImpairmentRecovery',
    r'\bbank stock\b': 'FederalHomeLoanBankStock',
    r'^deposits with\b': 'DepositsWithOtherFederalHomeLoanBanks',
    r'\barranged\b': 'DebtorInPossessionFinancingAmountArranged',                             # what may be drawn
    r'\bcontract for purchase\b': 'LongTermContractForPurchaseOfElectricPowerAmountOfLongTermDebtOrLeaseObligationOutstanding',      # the seller's debt
    r'\bnot assumed\b': 'DebtOfSubsidiaryNotAssumed',
    r'\bguarantee\b': 'EmployeeStockOwnershipPlanESOPDebtStructureEmployerLoanGuarantee',
    r'\bexpense\b': 'UnamortizedDebtIssuanceExpense',
    r'\bequity\b': 'EquityFinancingForLeveragedBuyout',
    r'\bcapitali[sz]ation\b': 'CapitalizationLongtermDebt',                                   # debt and equity together
    r'\bother than\b': 'LiabilitiesOtherThanLongtermDebtNoncurrent',
}
NEVER_OWED_WORDS = re.compile('|'.join(NEVER_OWED))
NOT_THE_LOAN = re.compile(r'\bfees?\b|\brates?\b|\bcosts?\b|discount|(?<!insurance )\bpremium|\binvest')      # what the figure is; behind "net of" or "including" it only says how the loan is stated
LOAN_TAIL = re.compile(r'\b(net of|including|excluding|less|gross of|before|after|and|to)\b.*$')
WHOLE_DEBT = re.compile(r'^(long term debt|debt)\b(?!(?!.*including current).*\b(current|noncurrent)\b)')      # the tag of all the debt: the rows are inside it
GROSS = 1.25                                                  # a loan at its full amount stands above the same loan net of its costs by less than a quarter


def names_loan(tag):
    """True when the tag's own words name the balance of a loan"""
    name = words(tag).lower()
    return bool(not NO_LOAN.search(name) and not NEVER_OWED_WORDS.search(name) and any(LOAN.search(x) and not NOT_THE_LOAN.search(x) for x in (LOAN_TAIL.sub('', name).strip(), name)))


def owed_rows(lines):
    """[(place, row)] of every row that is counted as debt or still to read"""
    return [(i, l) for i, l in enumerate(lines) if l['value'] > 0 and (l['side'] == 'liability' and l['class'] in ('debt', 'hybrid', 'finance_lease', 'lease', 'review') or (l['side'], l['class']) == ('equity', 'hybrid'))]


def left_over(caption, tag, value, source, times, rows, room):
    """one row to read: what an amount of the filing's data file holds over the rows named, with the way it was worked out; [] when nothing is left"""
    left = value * times - sum(l['value'] for _, l in rows)
    if left <= room:
        return []
    return [{'side': 'liability', 'caption': caption, 'tag': 'us-gaap:' + tag, 'value': left, 'class': 'review', 'via': 'xbrl_fact', 'source': source,
             'left_of': {'value': value, 'times': times, 'less': [i for i, _ in rows]}}]


def notes_loan(lines, facts, sources, ta):
    """A loan the notes alone carry, as a row to read: the largest loan of the filing's data file on the sheet's date, where it is larger than all the debt found, for then it cannot sit inside it. (A term loan of 40 on the
    sheet, a seller's note of 100 tagged inside "Accrued liabilities": 40 was read, 2026-12-27.) The tag of the whole debt, or a loan less than a quarter larger than what was found (the same one before its costs), counts by the difference alone."""
    tag = max((t for t in facts if names_loan(t) and facts[t] > 0), key=lambda t: facts[t], default=None)
    owed = owed_rows(lines)
    found = sum(l['value'] for _, l in owed if l['class'] != 'review')
    if not tag:
        return []
    same = facts[tag] <= GROSS * found or WHOLE_DEBT.search(words(tag).lower())
    return left_over(f'A loan the notes carry, over the debt found ({tag}; read the debt note)', tag, facts[tag], sources.get(tag), 1, [x for x in owed if same or x[1]['class'] == 'review'], max(1.0, ta * 0.001))


INTEREST_COST = ('InterestExpense', 'InterestExpenseNonoperating', 'InterestExpenseOperating', 'InterestExpenseDebt', 'InterestExpenseBorrowings', 'InterestExpenseLongTermDebt', 'InterestAndDebtExpense')
NET_INTEREST = ('InterestIncomeExpenseNet', 'InterestIncomeExpenseNonoperatingNet', 'InterestIncomeExpenseOperatingNet')      # by the tags' own definition an income is positive, a cost negative: the page prints both in brackets
RATE, BARE_RATE, FEES = 0.05, 0.01, 0.01                      # a yearly rate; where no debt at all was found; what a loan costs above its rate
LOAN_RATE = re.compile(r'<us-gaap:(?:DebtInstrumentInterestRate(?:StatedPercentage|EffectivePercentage)|LineOfCreditFacilityInterestRateAtPeriodEnd|DebtWeightedAverageInterestRate|'
                       r'(?:Long|Short)TermDebtWeightedAverageInterestRateAtPointInTime)\b([^>]*)>\s*(0?\.\d+)\s*<')


def dearest_rate(inst, period):
    """the highest yearly rate the filing's data file prints for a loan in the year before `period`, whatever loan it is printed for; None where it prints none"""
    first, days = (dt.date.fromisoformat(period) - dt.timedelta(days=372)).isoformat(), {}
    for m in re.finditer(r'<(?:[\w-]+:)?context\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</(?:[\w-]+:)?context>', inst['body'], re.S):
        d = re.search(r'<(?:[\w-]+:)?(?:instant|endDate)>\s*([\d-]{10})', m.group(2))
        days[m.group(1)] = d.group(1) if d else ''
    got = [(float(v), re.search(r'contextRef="([^"]+)"', a)) for a, v in LOAN_RATE.findall(inst['body'])]
    return max((v for v, c in got if v < 0.25 and c and first <= days.get(c.group(1), '') <= period), default=None)


def yearly_cost(inst, period, unit):
    """(cost of interest a year, its fact, what to multiply the fact with) from the filing's data file: the larger of the gross and the net figures it tags for the whole company; None where it tags no cost. The newest quarter
    where one is tagged, for a loan repaid earlier in the year is owed no more on the sheet's date."""
    got = []
    for tags, sign in ((INTEREST_COST, 1), (NET_INTEREST, -1)):
        for t in tags:
            hits = [f for f in inst['facts'].get(('us-gaap', t), []) if f['unit'] == unit and f['end'] == period and f['start']]
            days = lambda f: (dt.date.fromisoformat(period) - dt.date.fromisoformat(f['start'])).days
            newest = max((f['start'] for f in hits if 80 <= days(f) <= MAX_DAYS), default=None)
            hits = [f for f in hits if f['start'] == newest and sign * f['value'] > 0]
            if not hits:
                continue
            f = max(hits, key=lambda f: (f['exact'], sign * f['value']))
            times = sign * 12 / max(1, round(days(f) / 30.4))
            got.append((f['value'] * times, {'tag': 'us-gaap:' + t, 'value': f['value'], 'url': inst['url'], 'quote': element(inst, dict(f, tag=t))}, times))
    return max(got, key=lambda x: x[0], default=None)


def printed_cost(income, url):
    """the same from the page of the income statement, for a filing whose data file names the cost with a tag of the company's own: the largest row whose caption says it is a cost and no income, whatever its sign, or None"""
    m = re.match(r'(\d+) Months', (income['columns'] or [''])[0])
    got = [l for l in income['lines'] if (l['values'][:1] or [0])[0] and l['class'] in ('interest_net', 'interest_expense') and re.search(r'expense|cost|charge', l['caption'], re.I)
           and not re.search(r'income|earned|gain', l['caption'], re.I)]
    if not m or not got:
        return None
    l, times = max(got, key=lambda l: abs(l['values'][0])), 12 / int(m.group(1))
    v = l['values'][0]
    return abs(v) * times, {'tag': l['tag'] or 'us-gaap:InterestExpense', 'value': v, 'url': url, 'quote': None, 'income_row': {'caption': l['caption'], 'printed': l['printed'], 'scale': income['scale']}}, times if v > 0 else -times


def unexplained_cost(lines, inst, facts, period, unit, ta, cost=None):
    """Debt that only its interest shows, as a row to read: the cost of interest turned into principal at RATE a year (BARE_RATE where no debt was found: there it is mostly the fee of a line not drawn), over all the debt found and
    still to read. ("Interest expense, net (1.9)" for a quarter beside a loan of 40, 2026-12-27.) Nothing is left where the filing's own loans explain it: its largest loan is the debt found (nine tenths of it, leases aside, for a part may be tagged apart), and the cost is no more than its dearest rate and FEES.
    One small loan at a very dear rate (24.6% in one filing) can so cover the interest on a second loan; `notes_loan` is what finds that one."""
    cost, owed = cost or yearly_cost(inst, period, unit), owed_rows(lines)
    if not cost:
        return []
    a_year, fact, times = cost
    found = sum(l['value'] for _, l in owed if l['class'] != 'review')
    loan, dear = max((v for t, v in facts.items() if names_loan(t)), default=0), inst and dearest_rate(inst, period)
    debt = sum(l['value'] for _, l in owed if l['class'] == 'debt')
    if found and dear and (0.97 * found <= loan <= GROSS * found or 0.9 * debt <= loan <= GROSS * debt) and a_year <= found * (dear + FEES):
        return []
    tag, rate = fact['tag'].split(':')[-1], RATE if found else BARE_RATE
    return left_over(f'Debt that only its interest shows: {100 * rate:.0f}% a year would take this much more than was found ({tag}; read the debt note)',
                     tag, fact['value'], {k: fact[k] for k in ('url', 'quote', 'income_row') if k in fact}, times / rate, owed, max(1.0, ta * 0.001))


PREFERRED_OWED_TAGS = ('PreferredStockLiquidationPreferenceValue', 'TemporaryEquityLiquidationPreference')
PREFERRED_SHARES = ('PreferredStockSharesOutstanding', 'TemporaryEquitySharesOutstanding')
PREFERRED_EACH = ('PreferredStockLiquidationPreference', 'TemporaryEquityLiquidationPreferencePerShare')


def preferred_by_share(inst, period):
    """[(shares fact, amount-per-share fact)] of the preferred stock outstanding at `period`: each class that tags both, else the company's
    own pair. A filing said 25,000,000 is owed where its table says 2,000 shares at 25,000 (2026-12-27)."""
    def read(tags):
        got = {}
        for t in tags:
            for who, f in [('', f) for f in inst['facts'].get(('us-gaap', t), [])] + inst.get('classes', {}).get(t, []):
                if f['end'] == period and not f['start'] and f['value'] > 0:
                    got.setdefault(who, []).append(dict(f, tag=f'us-gaap:{t}'))
        return {k: max(v, key=lambda f: f['value']) for k, v in got.items()}
    n, each = read(PREFERRED_SHARES), read(PREFERRED_EACH)
    pairs = [(n[k], each[k]) for k in sorted(n) if k and k in each]
    if not pairs and '' in n and '' in each:
        pairs = [(n[''], each[''])]
    if not pairs and len(n) == len(each) == 1:                # one stock: its count is the company's, its terms are the class's
        pairs = [(*n.values(), *each.values())]
    return [tuple({'tag': f['tag'], 'value': f['value'], 'url': inst['url'], 'quote': element(inst, f)} for f in p) for p in pairs]


def preferred_at_preference(lines, facts, sources=None, by_share=()):
    """The lines, with preferred stock at what it is owed in a liquidation where the filing tags that and it is more than the rows carry:
    preferred at par (0.001 on the face, 100 owed) read a false PASS (2026-12-27); a hybrid counts at full principal. The rows give way
    to the fact, so it is never both. With no preferred amount on the face the fact is a row to read. Shares outstanding times the amount
    per share (`by_share`) is read instead when it is above both the rows and the tag; such a row carries its two `factors`."""
    owed = [(t, facts[t]) for t in PREFERRED_OWED_TAGS if facts.get(t)]
    if len(owed) == 2 and abs(owed[0][1] - owed[1][1]) <= 0.005 * owed[0][1]:
        owed = owed[:1]                                       # one stock under two tags
    rows = [l for l in lines if l['class'] == 'hybrid' and l['value']]
    held = sum(l['value'] for l in rows)
    each, kept = sum(a['value'] * b['value'] for a, b in by_share), [l for l in lines if l not in rows]
    if each > 1.005 * max(held, sum(v for _, v in owed)):
        side = rows[0]['side'] if rows else 'liability'
        what = f'Preferred stock at its liquidation preference ({{:,.0f}} shares at {{:,.2f}} each, XBRL facts; the balance sheet carries {held:,.0f})'
        return kept + [
            dict(xbrl_row('hybrid' if rows else 'review', what.format(a['value'], b['value']), b['tag'].split(':')[-1], a['value'] * b['value'], None, side),
                 factors=[a, b]) for a, b in by_share]
    if sum(v for _, v in owed) <= 1.005 * held:
        return lines
    what = f'Preferred stock at its liquidation preference ({{}}; an XBRL fact; the balance sheet carries {held:,.0f})'
    return [l for l in lines if l not in rows] + [
        xbrl_row('hybrid' if rows else 'review', what.format(t), t, v, sources, rows[0]['side'] if rows else 'liability') for t, v in owed]


def sheet_facts(inst, tags, period, unit):
    """({tag: value}, {tag: {url, quote}}) of us-gaap balances at `period` from the filing's own XBRL; a tag it does not use is left out.
    Two values as exact as each other for one tag: the larger, since what these facts add is at most a row to read or the amount owed."""
    got = {}
    for t in tags:
        try:
            f = one_fact(inst, 'us-gaap', t, unit, period, True)
        except ValueError:
            hits = [x for x in inst['facts'][('us-gaap', t)] if x['unit'] == unit and x['end'] == period and not x['start']]
            f = one_fact(dict(inst, facts={('us-gaap', t): [max(hits, key=lambda x: x['value'])]}), 'us-gaap', t, unit, period, True)
        if f:
            got[t] = f
    return {t: f['value'] for t, f in got.items()}, {t: {'url': f['url'], 'quote': f['quote']} for t, f in got.items()}


def finance_lease_facts(inst, period, unit):
    """({tag: value}, {tag: {url, quote}}) of FIN_LEASE_TAGS at `period` from the filing's own XBRL instance; None where this filing does
    not tag one. Read from the filing since 2026-12-26: SEC's per-tag service held nothing of CEG's 10-Q of 2026-09-30, and nothing
    there read as no lease. A filing whose instance cannot be read raises in `instance`, so an unread lease is never a zero."""
    got = {t: one_fact(inst, 'us-gaap', t, unit, period, True) for t in FIN_LEASE_TAGS}
    return {t: f and f['value'] for t, f in got.items()}, {t: {'url': f['url'], 'quote': f['quote']} for t, f in got.items() if f}


# ---------------------------------------------------------------- inputs no statement row is classified into (--facts)
FACT_INPUTS = ('book_equity', 'book_equity_total', 'exp_interest')
# (owners' equity, equity with outside interests, the outside interests, interest expense: the first group with a fact is used and added up)
FACT_TAGS = {'us-gaap': ('StockholdersEquity', 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest', 'MinorityInterest',
                         (('InterestExpense',), ('InterestExpenseNonoperating', 'InterestExpenseOperating'), ('InterestExpenseDebt',))),
             'ifrs-full': ('EquityAttributableToOwnersOfParent', 'Equity', 'NoncontrollingInterests', (('InterestExpense',),))}
MAX_DAYS = 380                                               # a year of 53 weeks; longer is a figure since the company began


def fact_inputs(form, inst, period, unit, lines, income=()):
    """{name: {'value', 'parts': [(sign, fact)]} or {'na': reason}} for FACT_INPUTS, from THIS filing's own XBRL instance (`inst`, from
    `instance`) at its period end. SEC's per-tag fact service is not used: it held nothing of one 10-Q weeks after it was filed.
    A fact is {tag, value, start, end, url, quote}, the quote its element word for word.
      book_equity        the parent owners' equity: its tag; else the equity with outside interests less those interests
      book_equity_total  the same with outside interests: its tag; else the two added
      exp_interest       interest expense over the longest period of up to a year that ends there (year to date in a 10-Q). A net figure
                         is never used: not by its tag, and not a gross tag the income statement captions "net".
    A filing that tags one of the two equities and no outside interest has none, so the one figure is both; when a balance-sheet row
    names an outside interest all the same, that is a row to read and the other equity is N/A. An unread fact is never a zero."""
    out = {}
    for tax in ('us-gaap', 'ifrs-full') if form in ('20-F', '40-F') else ('us-gaap',):
        own_t, tot_t, nci_t, exp_t = FACT_TAGS[tax]
        rd = lambda t, instant: one_fact(inst, tax, t, unit, period, instant)
        own, tot, nci = rd(own_t, True), rd(tot_t, True), rd(nci_t, True)
        named = [l['caption'] for l in lines if NCI.search(l['caption']) and l.get('value')]
        if own or tot:
            for name, has, other, sign, tag in (('book_equity', own, tot, -1, own_t), ('book_equity_total', tot, own, 1, tot_t)):
                if has:
                    out[name] = _sum([(1, has)])
                elif nci:
                    out[name] = _sum([(1, other), (sign, nci)])
                elif named and os.environ.get('SBS_MUTANT') != 'nci-row-ignored':
                    out[name] = {'na': f'N/A·REVIEW: {tax}:{tag} is not tagged and the balance sheet names an outside interest ({named[0][:80]}) '
                                       f'whose amount {tax}:{nci_t} does not give: read the equity section'}
                else:
                    out[name] = dict(_sum([(1, other)]), note='no outside interest is tagged or named in this filing, so both equities are this figure')
        for group in exp_t:
            got = [f for f in (rd(t, False) for t in group) if f]
            if got:
                net = [l['caption'] for l in income if l.get('tag') in {f['tag'] for f in got} and l['class'] == 'interest_net']
                if net and os.environ.get('SBS_MUTANT') != 'net-taken':
                    out['exp_interest'] = {'na': f'N/A·REVIEW: the income statement prints {got[0]["tag"]} as "{net[0][:60]}": a net figure is not used, read the interest note'}
                elif len({(f['start'], f['end']) for f in got}) > 1:
                    out['exp_interest'] = {'na': 'N/A·REVIEW: the parts of interest expense cover different periods'}
                elif min(f['value'] for f in got) < 0:
                    out['exp_interest'] = {'na': f'N/A·REVIEW: {got[0]["tag"]} is negative: read the income statement'}
                else:
                    out['exp_interest'] = _sum([(1, f) for f in got])
                break
        if out:
            break
    for name, i in (('book_equity', (0,)), ('book_equity_total', (1,)), ('exp_interest', (3,))):
        if name not in out:
            t = FACT_TAGS['us-gaap'][i[0]]
            t = t if isinstance(t, str) else ', '.join(x for g in t for x in g)
            out[name] = {'na': f'N/A·NOTFOUND: this filing tags no {t} at {period} in {unit}' +
                               (' (a net figure is not used)' if name == 'exp_interest' else '')}
    return out


REVENUE_TAGS = ('Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'RevenueFromContractWithCustomerIncludingAssessedTax')
INTEREST_TAGS = ('InvestmentIncomeInterest', 'InterestIncomeOther', 'InterestIncomeOperating')      # interest alone, before any expense


def income_facts(inst, period, unit):
    """{'interest': [fact], 'revenue': [fact]}: what the filing itself tags, for the whole company, as interest income (often only in a
    note) and as revenue. Net figures, and interest tagged together with dividends or other income, are not read. A tag that gives two
    values is left out."""
    got = {}
    for t in INTEREST_TAGS + REVENUE_TAGS:
        try:
            f = one_fact(inst, 'us-gaap', t, unit, period, False)
        except ValueError:
            continue
        if f and f['value'] > 0:
            got[t] = f
    return {k: [got[t] for t in tags if t in got] for k, tags in (('interest', INTEREST_TAGS), ('revenue', REVENUE_TAGS))}


def _sum(parts):
    return {'value': sum(s * f['value'] for s, f in parts), 'parts': parts}


PLACE = 'StatementOfFinancialPositionExtensibleList'


def instance(cik, accession, ua):
    """{'url', 'facts': {(taxonomy, tag): [fact]}} of the filing's own XBRL instance: the facts of the whole company (no segment, class or
    other member). Its index.json names the instance; none, or more than one, raises."""
    base = f'https://www.sec.gov/Archives/edgar/data/{cik}/{accession.replace("-", "")}/'
    names = [x.get('name', '') for x in json.loads(get(base + 'index.json', ua))['directory']['item']]
    inst = [n for n in names if n.endswith('_htm.xml')] or \
        [n for n in names if n.endswith('.xml') and not re.search(r'_(cal|def|lab|pre)\.xml$', n) and n != 'FilingSummary.xml']
    if len(inst) != 1:
        raise ValueError(f'{len(inst)} instance files in the filing index')
    url = base + inst[0]
    body = get(url, ua)
    root = ET.fromstring(body.encode())
    X, ctx, units, facts, places = '{http://www.xbrl.org/2003/instance}', {}, {}, {}, {}
    classes, one = {}, {}                                     # the count and terms of a preferred class are tagged with that class as the one member
    for c in root.iter(X + 'context'):
        member = any(len(el) for p in (f'{X}entity/{X}segment', f'{X}scenario') for el in c.findall(p))
        t = lambda n: (c.findtext(f'{X}period/{X}{n}') or '').strip() or None
        dims = [e for p in (f'{X}entity/{X}segment', f'{X}scenario') for el in c.findall(p) for e in el]
        if len(dims) == 1:
            one[c.get('id')] = ((dims[0].text or '').strip(), t('startDate'), t('instant') or t('endDate'))
        if member and os.environ.get('SBS_MUTANT') != 'any-member':
            continue
        ctx[c.get('id')] = (t('startDate'), t('instant') or t('endDate'))
    for u in root.iter(X + 'unit'):
        m = [x.text.strip() for x in u.findall(X + 'measure')]
        units[u.get('id')] = m[0].split(':')[-1] if len(m) == 1 else None
    for el in root:
        ns, _, tag = el.tag[1:].partition('}') if isinstance(el.tag, str) else ('', '', '')
        tax = 'us-gaap' if 'fasb.org/us-gaap' in ns else 'ifrs-full' if 'ifrs' in ns.lower() else None
        if tax and tag.endswith(PLACE) and el.get('contextRef') in ctx:      # the filer's pointer to the row(s) that hold an amount
            places[(tag[:-len(PLACE)], ctx[el.get('contextRef')][1])] = [re.split(r'[#:]', u)[-1] for u in (el.text or '').split()]
        if tag in PREFERRED_SHARES + PREFERRED_EACH and tax and el.get('contextRef') in one and re.fullmatch(r'\s*\d+(\.\d+)?\s*', el.text or ''):
            who, start, end = one[el.get('contextRef')]
            classes.setdefault(tag, []).append((who, {'start': start, 'end': end, 'value': float(el.text), 'text': el.text.strip(), 'context': el.get('contextRef')}))
        if not tax or el.get('contextRef') not in ctx or not re.fullmatch(r'\s*-?\d+(\.\d+)?\s*', el.text or ''):
            continue
        start, end = ctx[el.get('contextRef')]
        dec = el.get('decimals')
        facts.setdefault((tax, tag), []).append({'start': start, 'end': end, 'unit': units.get(el.get('unitRef')), 'value': float(el.text), 'text': el.text.strip(),
                                                 'context': el.get('contextRef'), 'exact': 99 if dec in (None, 'INF') else int(dec)})
    return {'url': url, 'body': body, 'facts': facts, 'places': places, 'classes': classes}


def element(inst, f):
    """a fact's XBRL element, word for word"""
    tag = f['tag'].split(':')[-1]
    raw = next(m.group(0) for m in re.finditer(rf'<(?:[\w.-]+:)?{tag}\b[^>]*>[^<]*</[^>]+>', inst['body'])
               if re.search(rf'contextRef="{re.escape(f["context"])}"', m.group(0)) and re.sub(r'<[^>]+>', '', m.group(0)).strip() == f['text'])
    return ' '.join(raw.split())


def one_fact(inst, tax, tag, unit, period, instant):
    """The fact of one tag that ends at `period`, or None. A balance has no start; a flow is the longest up to MAX_DAYS. The same fact may
    be tagged again in a sentence, rounded ("$32.7 billion"): the most exact one is read. Two values as exact as each other raise."""
    mut = os.environ.get('SBS_MUTANT')
    hits = [f for f in inst['facts'].get((tax, tag), []) if f['unit'] == unit and f['end'] == period and bool(f['start']) != instant]
    if not instant:
        age = lambda f: (dt.date.fromisoformat(f['end']) - dt.date.fromisoformat(f['start'])).days
        hits = [f for f in hits if age(f) <= MAX_DAYS]
        start = (max if mut == 'quarter-only' else min)((f['start'] for f in hits), default=None)
        hits = [f for f in hits if f['start'] == start]
    if not hits:
        return None
    best = [f for f in hits if f['exact'] == (min if mut == 'rounded-taken' else max)(x['exact'] for x in hits)]
    if len({f['value'] for f in best}) > 1:
        raise ValueError(f'{tag}: two values at {period} in one filing')
    f = best[0]
    return {'tag': f'{tax}:{tag}', 'value': f['value'], 'start': f['start'], 'end': period, 'url': inst['url'], 'quote': element(inst, dict(f, tag=tag))}


def unexplained_interest(debt_side, income_lines):
    """Interest expense in the latest period with no debt row found: the signature of a loan under an odd caption."""
    return debt_side['debt'] == 0 and any(l['class'] == 'interest_expense' and (l['values'][:1] or [0])[0]
                                          for l in income_lines)


NCI = re.compile(r'non-?controlling interests?|minority interests?', re.I)
NOT_INTEREST_LINE = re.compile(r'before (income )?tax|per (common )?share|\bshares\b|attributable to|'
                               r'^(consolidated )?net (income|loss|earnings)|comprehensive', re.I)


def read_income(page):
    title, cols, rows = parse_page(page)
    money = page_scale(title, cols, rows)
    out = []
    for r in rows:
        cap, tw = r['caption'], words(r['tag'])
        t = NCI.sub('', cap + ' | ' + tw)                     # "noncontrolling interest" is not interest
        cls = None
        if re.search(r'^(total )?(net )?(operating )?(revenues?|sales)\b|^net (sales|revenues?)', cap, re.I) or \
                (r['tag'] or '').split(':')[-1] in ('Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax'):
            cls = 'revenue'
        elif NOT_INTEREST_LINE.search(cap):
            continue
        elif re.search(r'interest', t, re.I):
            inc, exp = re.search(r'income|earned', t, re.I), re.search(r'expense|cost', t, re.I)
            cls = 'interest_net' if (inc and exp) or (re.search(r'\bnet\b', cap, re.I) and (inc or exp)) else \
                'interest_expense' if exp else 'interest_income' if inc else 'interest_net'
        elif re.search(r'investment income|dividend income', t, re.I):
            cls = 'investment_income'
        if cls:
            out.append({'caption': cap, 'tag': r['tag'], 'class': cls, 'printed': as_printed(r),
                        'values': [None if num(c) is None else num(c) * money for c in r['cells']]})
    return title, cols, out


DEPOSITARY = re.compile(r'\b(ADSs?|ADRs?|(American|Global) Deposit[ao]ry)\b', re.I)


def names_depositary(page):
    """True when a cover names depositary shares, whatever it counts (its trading symbol aside)"""
    return any(DEPOSITARY.search(' '.join([r['caption'] or ''] + [c or '' for c in r['cells']])) for r in parse_page(page)[2]
               if (r['tag'] or '').split(':')[-1] != 'TradingSymbol')


def cover_checks(page, shares):
    """what a reader must settle before a price times the cover's count is a market value"""
    out = []
    if len(shares) > 1:
        out.append(f'{len(shares)} share counts on the cover (several classes?): a market value from one price × the '
                   'total is only right if every class trades at that price')
    if names_depositary(page):      # a count left out beside the ordinary shares took this line with it: price per ADS times ordinary shares is up to 10 times too large
        out.append('the cover names depositary shares (ADS): put the price and the share count on one basis first (how many ordinary '
                   'shares one ADS stands for), or the market value is wrong, usually too large, and every ratio too small')
    return out


def cover_counts(page):
    """Every share count of a cover page -> [{shares, as_of, class, out}]. out says why a count is not one of the company's own common shares, None when it is.

    A heading row (no tag, no figure) opens a block, and what stands under it belongs to it. Each count left out here would make the market
    value too large, and so every ratio over it too small:
      another company    a block with a registrant of its own (a combined filing prints its subsidiaries' shares beside its own)
      special voting     votes with no share of the profit
      preferred          a series named as preferred or preference, or "Class 1 Shares Series 9"
      swap units, a fully diluted total    only common stock is counted
      treasury shares, warrants            not outstanding shares
      an older date      one class counted at two dates is its newest count
      depositary shares  when the ordinary shares they stand for are on the cover too
      printed twice      the same count of one class, on one date or under two columns"""
    title, cols, rows = parse_page(page)
    _, sh = scales(title)
    blank = lambda r: not any((c or '').strip() for c in r['cells'])
    ent, head, b, first, vals, name12b = {}, {0: None}, 0, None, [], None
    for r in rows:
        tag = (r['tag'] or '').split(':')[-1]
        if blank(r) and (not r['tag'] or r['caption'].endswith('[Member]')):
            b += 1
            head[b], name12b = r['caption'], None
            continue
        if tag == 'EntityRegistrantName' and not blank(r):
            ent.setdefault(b, next(c for c in r['cells'] if (c or '').strip()).strip().lower())
            first = first or ent[b]
        if tag == 'Security12bTitle' and not blank(r):
            name12b = next(c for c in r['cells'] if (c or '').strip()).strip()
        if tag == 'EntityCommonStockSharesOutstanding' or (not r['tag'] and re.search(r'common stock,? shares outstanding', r['caption'], re.I)):
            for j, c in enumerate(r['cells']):
                v = num(c)
                if v:
                    vals.append({'shares': v * sh, 'as_of': cols[j] if j < len(cols) else None, 'class': head[b], 'b': b, 't': name12b})
    others = {head[k] for k, n in ent.items() if n != first and head[k]}
    words_ = lambda x: ' '.join(filter(None, (x['class'], x['t'])))
    def newer(a, b):      # both dates read, and a after b
        d = []
        for s in (a, b):
            m = re.search(r'([A-Z][a-z]{2})[a-z]*\.? (\d{1,2}), (\d{4})', s or '')
            if not m or m.group(1) not in MON_:
                return False
            d.append((int(m.group(3)), MON_.index(m.group(1)), int(m.group(2))))
        return d[0] > d[1]
    MON_ = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    own, dep = re.compile(r'\b(common|ordinary)\b', re.I), DEPOSITARY
    out = []
    for x in vals:
        w, why = words_(x), None
        if ent.get(x['b'], first) != first or any(o in [p_.strip() for p_ in (x['class'] or '').split('|')] for o in others):      # the company stands before the class or after it
            why = 'another company'
        elif re.search(r'\bspecial voting\b', w, re.I):
            why = 'special voting'
        elif (re.search(r'\b(preferred|preference)\b', w, re.I) or re.search(r'\bclass \w+ shares,? series \d', w, re.I)) and not own.search(w):      # "Class 1 Shares Series 9"
            why = 'preferred'
        elif re.search(r'\b(exchangeable units?|fully diluted)\b', x['class'] or '', re.I):
            why = 'swap units'
        elif re.search(r'\b(treasury|warrants?)\b', x['class'] or '', re.I):
            why = 'treasury shares or warrants'
        elif any(y['class'] == x['class'] and y['t'] == x['t'] and newer(y['as_of'], x['as_of']) for y in vals):
            why = 'an older date'
        elif dep.search(w) and any(own.search(words_(y)) and not dep.search(words_(y)) for y in vals):
            why = 'depositary shares'
        elif any(y['shares'] == x['shares'] and y['class'] == x['class'] and not y['out'] for y in out):
            why = 'printed twice'
        out.append({'shares': x['shares'], 'as_of': x['as_of'], 'class': x['class'], 'out': why})
    return out


def read_shares(page):
    """the counts of the company's own shares, class by class"""
    return [{k: x[k] for k in ('shares', 'as_of', 'class')} for x in cover_counts(page) if not x['out']]


def total_shares(vals):
    """the company's count from its cover: the classes added, or, when one figure is the sum of the others, that figure (some covers print the total beside its classes)"""
    v = [x['shares'] for x in vals]
    if len(v) > 2 and abs(2 * max(v) - sum(v)) <= 0.001 * max(v):
        return max(v)
    return sum(v) or None


# ---------------------------------------------------------------------------------------------------- one ticker
ANNUAL_FORMS = ('10-K', '20-F', '40-F')
ANNUAL_DAYS = 460       # a year, plus the 90 days a 10-K may take, plus a few: an annual report older than this is not the latest one


def latest_filing(cik, ua, annual=False):
    sub = json.loads(get(f'https://data.sec.gov/submissions/CIK{cik:010d}.json', ua))
    r = sub['filings']['recent']
    for i, form in enumerate(r['form']):                      # newest first; amendments (10-Q/A) are partial: skipped
        if form in (ANNUAL_FORMS if annual else ('10-Q', *ANNUAL_FORMS)):
            return {'company': sub.get('name'), 'form': form, 'accession': r['accessionNumber'][i],
                    'filed': r['filingDate'][i], 'period': r['reportDate'][i]}
    return None


def screen(tk, cik, ua, price=None, market_value=None, facts=False, annual=False):
    f = latest_filing(cik, ua, annual)
    if not f:
        return {'ticker': tk, 'cik': cik, 'error': f'no {"" if annual else "10-Q / "}10-K / 20-F / 40-F on EDGAR'}
    base = f'https://www.sec.gov/Archives/edgar/data/{cik}/{f["accession"].replace("-", "")}/'
    reps = parse_filing_summary(get(base + 'FilingSummary.xml', ua))
    out = {'ticker': tk, 'cik': cik, **f, 'evidence': {'filing_index': f'{base}{f["accession"]}-index.htm'}}
    bs = pick(reps, BALANCE)
    if not bs:
        return {**out, 'error': 'no balance-sheet statement in FilingSummary — read the filing by hand'}
    bs_page = get(base + bs['file'], ua)
    title, cols, money, lines, totals, checks = read_balance_sheet(bs_page)
    vc = value_column(parse_page(bs_page)[2])
    out['evidence']['balance_sheet'] = base + bs['file']
    out['balance_sheet'] = {'report': bs['name'], 'title': title, 'columns': cols, 'value_column': cols[vc] if len(cols) > vc else None,
                            'scale': money, 'currency': currency(title)}
    inst, unit, named = None, currency(title) or 'USD', ({}, {})
    try:
        inst, unit = instance(cik, f['accession'], ua), currency(title) or 'USD'
        lines, whole = split_leases(lines, *sheet_facts(inst, [t for p in LEASE_PAIRS.values() for t in p], f['period'], unit), money)
        if whole and f['form'] not in ('20-F', '40-F'):       # under IFRS a lease is one kind, and there is no rent to take out
            checks.append('a lease row was taken whole: ' + '; '.join(whole) + ' — this filing\'s tags do not split it into finance leases and '
                          'rent, and rent is not debt for a US filer: read the lease note')
        hidden = hidden_finance_leases(lines, *finance_lease_facts(inst, f['period'], unit),
                                       {t: v for (t, end), v in inst['places'].items() if end == f['period']})
        lines = preferred_at_preference(lines, *sheet_facts(inst, PREFERRED_OWED_TAGS, f['period'], unit), preferred_by_share(inst, f['period']))
        lines = lines + hidden_debt(lines + hidden, *sheet_facts(inst, OTHER_DEBT_TAGS + TOTAL_DEBT_TAGS, f['period'], unit))
        out['income_facts'] = income_facts(inst, f['period'], unit)
        life, no_amount = life_insurance(cik, lines, inst, f['period'], unit, ua)
        lines = lines + life
        if no_amount:
            checks.append('life insurance is tagged in this filing, no row shows it and no amount was found — its cash value may be inside '
                          'other assets: read the note, or the last 10-K')
    except Exception as e:                                    # never let the extra lookup sink the screen
        hidden, _ = [], checks.append(f'finance-lease XBRL lookup failed ({type(e).__name__}): read the lease note')
    lines = lines + hidden
    if inst and totals['total_assets']:                       # after every other row, for each counts what the rows before it leave
        try:
            named = sheet_facts(inst, [t for x, t in inst['facts'] if x == 'us-gaap' and names_loan(t)], f['period'], unit)
            lines = lines + notes_loan(lines, *named, totals['total_assets'])
            lines = lines + unexplained_cost(lines, inst, named[0], f['period'], unit, totals['total_assets'])
        except Exception as e:                                # held, never a pass: a loan of the notes may be missing
            checks.append(f'finance-lease XBRL lookup failed ({type(e).__name__}): the loans of the notes were not read')
    hidden = [l for l in hidden if l['class'] == 'finance_lease']      # the others are rows to read, named in the last check
    if hidden:
        checks.append('finance leases tagged in XBRL but printed inside another row were added: '
                      + '; '.join(f"{l['tag']} {l['value']:,.0f}" for l in hidden) + ' — confirm in the lease note')
    out['lines'] = lines
    out.update(sums(lines))
    if any(c.startswith(DEBT_ZERO) for c in checks):
        out['error'] = next(c for c in checks if c.startswith(DEBT_ZERO))   # exit 1, ERROR on stderr: never a $0 pass
    out.update(totals)
    ta = totals['total_assets']
    if ta:
        pct = 100 * out['asset_side']['upper_bound'] / ta
        out['cash_securities_pct_of_total_assets'] = round(pct, 2)
        if pct > 50:
            checks.append(f'cash and securities are {pct:.1f}% of total assets: §B13 illiquid-asset flag — the price must '
                          'exceed net liquid assets per share')
    inc = pick(reps, INCOME, avoid=r'comprehensive') or pick(reps, INCOME + r'|comprehensive (income|loss)')
    if inc:
        ipage = get(base + inc['file'], ua)
        ititle, icols, ilines = read_income(ipage)
        out['evidence']['income_statement'] = base + inc['file']
        out['income_statement'] = {'report': inc['name'], 'columns': icols, 'lines': ilines, 'scale': page_scale(ititle, icols, parse_page(ipage)[2])}
        cost = None if inst and yearly_cost(inst, f['period'], unit) else printed_cost(out['income_statement'], base + inc['file'])
        if cost and ta:
            lines = lines + unexplained_cost(lines, inst, named[0], f['period'], unit, ta, cost)
            out['lines'] = lines
            out.update(sums(lines))
        if unexplained_interest(out['debt_side'], ilines):
            checks.append('interest expense is reported but no debt row was classified, or the ones that were hold 0 — read the debt note: a loan '
                          'can sit under a caption no filter recognises')
    else:
        checks.append('no income statement found — interest and revenue lines not read')
    if facts:
        try:
            out['fact_inputs'] = fact_inputs(f['form'], instance(cik, f['accession'], ua), f['period'], currency(title) or 'USD', lines,
                                             (out.get('income_statement') or {}).get('lines') or [])
        except Exception as e:                                # not read is said, never a zero, and never sinks the screen
            out['fact_inputs'] = {k: {'na': f'N/A·NOTOOL: the filing\'s XBRL was not read ({type(e).__name__}: {str(e)[:80]})'} for k in FACT_INPUTS}
    out['notes_to_read'] = [{'name': r['name'], 'url': base + r['file']} for r in reps
                            if r['menu'].lower() == 'notes' and NOTE_RX.search(r['name'])]
    cov = pick(reps, r'cover|document and entity', menu='Cover')
    cover_page = get(base + cov['file'], ua) if cov else ''
    shares = read_shares(cover_page) if cov else []
    if cov:
        out['evidence']['cover'] = base + cov['file']
    total_sh = total_shares(shares)
    out['shares_outstanding'] = {'values': shares, 'total': total_sh}
    checks += cover_checks(cover_page, shares) if cov else []
    mv = None
    if market_value:
        mv = {'value': market_value, 'basis': 'supplied'}
    elif price and total_sh:
        mv = {'value': price * total_sh, 'basis': 'supplied price × cover-page shares', 'price': price}
    elif price:
        checks.append('a price was supplied but the cover page gave no count of the company\'s own common shares: pass --market-value instead')
    out['market_value'] = mv
    if mv:
        a, d = out['asset_side'], out['debt_side']
        r = lambda x: round(100 * x / mv['value'], 2)
        out['ratios_pct_of_market_value'] = {
            'assets_interest_bearing': r(a['interest_bearing']), 'assets_upper_bound': r(a['upper_bound']),
            'debt_excl_leases': r(d['excl_leases']), 'debt_incl_finance_leases': r(d['incl_finance_leases']),
            'debt_incl_all_leases': r(d['incl_all_leases'])}
        if currency(title) and currency(title) != 'USD':
            checks.append(f'the statement is in {currency(title)}: the market value must be in the same currency, '
                          'converted at one stated rate')
    if f['form'] in ('20-F', '40-F'):
        checks.append(f'{f["form"]}: IFRS captions — the classes are less reliable; read the statement')
    try:
        age = (dt.date.today() - dt.date.fromisoformat(f['period'])).days
        if age > (ANNUAL_DAYS if annual else 200):
            checks.append(f'the latest statement is {age} days old: a newer filing may be due or late — check EDGAR')
    except (TypeError, ValueError):
        pass
    rv = [l['caption'] for l in lines if l['class'] == 'review']
    if rv:
        checks.append('read the note before counting: ' + '; '.join(rv))
    out['checks'] = checks
    return out


def fmt(v):
    return '—' if v is None else f'{v / 1e6:,.1f}M'


def summary(r):
    if 'error' in r:
        return f"{r['ticker']:8} ERROR {r['error']}"
    a, d = r['asset_side'], r['debt_side']
    s = (f"{r['ticker']:8} {r['form']} {r['period']}  assets: interest-bearing {fmt(a['interest_bearing'])} "
         f"(+review {fmt(a['review'])}) · debt {fmt(d['debt'])} (+hybrid {fmt(d['hybrid'])}, +fin leases "
         f"{fmt(d['finance_leases'])}, +op leases {fmt(d['operating_leases'])}) · total assets {fmt(r['total_assets'])}")
    if r.get('ratios_pct_of_market_value'):
        q = r['ratios_pct_of_market_value']
        s += (f" · of market value: assets {q['assets_interest_bearing']}%–{q['assets_upper_bound']}%, "
              f"debt {q['debt_excl_leases']}%–{q['debt_incl_all_leases']}%")
    return s + f" · {len(r['checks'])} check(s)"


# ---------------------------------------------------------------------------------------------------- selftest
def _page(title, head2, rows, fn=False):
    """A synthetic R page in SEC's markup: rows are (caption, tag, cell[, style]) — a cell is a string, None, or a list;
    style 'u' prints the row as SEC prints a total-labelled one (class "reu"), 'h' as a member header (class "rh").
    fn: the page has footnotes, so a marker column sits after the caption and the title spans it."""
    h = (f'<table class="report"><tr><th class="tl" colspan="{2 if fn else 1}" rowspan="{2 if head2 else 1}">'
         f'<strong>{title}</strong></th>')
    h += ''.join(f'<th class="th" colspan="{s}">{g}</th>' for g, s in head2[0]) if head2 else '<th>Jan. 31, 9999</th>'
    h += '</tr>' + (('<tr>' + ''.join(f'<th class="th">{d}</th>' for d in head2[1]) + '</tr>') if head2 else '')
    for cap, tag, v, *style in rows:
        a = f"<a onclick=\"Show.showAR( this, 'defref_{tag.replace(':', '_')}', window );\">{cap}</a>" if tag else cap
        cells = ''.join(f'<td class="nump">{c or ""}</td>' for c in (v if isinstance(v, list) else [v]))
        cls = {'u': 'reu', 'h': 'rh'}.get((style or [''])[0], 're')
        h += f'<tr class="{cls}"><td class="pl">{a}</td>' + ('<td class="th"><sup></sup></td>' if fn else '') + f'{cells}</tr>'
    return h + '</table><table class="authRefData"><tr><td>Definition 12345</td><td>99</td></tr></table>'


BS_ROWS = [  # (caption, tag, value, expected class) — values in $ thousands
    ('Current assets:', 'us-gaap:AssetsCurrentAbstract', None, None),
    ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '$ 1,000 [1]', 'interest_bearing'),
    ('Restricted cash', 'us-gaap:RestrictedCashCurrent', '50', 'interest_bearing'),
    ('Short-term investments', 'us-gaap:ShortTermInvestments', '200', 'interest_bearing'),
    ('Accounts receivable, net', 'us-gaap:AccountsReceivableNetCurrent', '300', 'other'),
    ('Prepaid expenses and other current assets', 'us-gaap:PrepaidExpenseAndOtherAssetsCurrent', '100', 'other'),
    ('Total current assets', 'us-gaap:AssetsCurrent', '1,650', 'subtotal'),
    ('Marketable securities, noncurrent', 'us-gaap:MarketableSecuritiesNoncurrent', '400', 'interest_bearing'),
    ('Equity securities', 'us-gaap:EquitySecuritiesFvNi', '75', 'excluded'),
    ('Investment in joint ventures', 'ex:InvestmentInJointVentures', '125', 'excluded'),
    ('Investments', 'us-gaap:EquityMethodInvestments', '35', 'excluded'),
    ('Deposits and other', 'us-gaap:DepositsAssetsNoncurrent', '20', 'review'),
    ('Long-term investments', 'us-gaap:LongTermInvestments', '60', 'review'),
    ('Cash surrender value of life insurance', 'us-gaap:CashSurrenderValueOfLifeInsurance', '15', 'review'),
    ('Property and equipment, gross', 'us-gaap:PropertyPlantAndEquipmentGross', '500', 'other'),
    ('Less accumulated depreciation', 'us-gaap:AccumulatedDepreciation', '(200)', 'other'),
    ('Property and equipment, net', 'us-gaap:PropertyPlantAndEquipmentNet', '300', 'subtotal'),
    ('Operating lease right-of-use assets', 'us-gaap:OperatingLeaseRightOfUseAsset', '80', 'other'),
    ('Goodwill', 'us-gaap:Goodwill', '90', 'other'),
    ('Total assets', 'us-gaap:Assets', '2,850', None),
    ('Current liabilities:', 'us-gaap:LiabilitiesCurrentAbstract', None, None),
    ('Accounts payable', 'us-gaap:AccountsPayableCurrent', '150', 'other'),
    ('Accrued interest', 'us-gaap:InterestPayableCurrent', '5', 'other'),
    ('Current portion of long-term debt', 'us-gaap:LongTermDebtCurrent', '40', 'debt'),
    ('Operating lease liabilities, current', 'us-gaap:OperatingLeaseLiabilityCurrent', '12', 'operating_lease'),
    ('Total current liabilities', 'us-gaap:LiabilitiesCurrent', '207', 'subtotal'),
    ('Long-term debt:', 'ex:LongTermDebtAbstract', None, None),
    ('Noncurrent portion', 'ex:NoncurrentPortion', '600', 'debt'),            # the caption-keyed miss
    ('Long-term debt, net of current portion and issuance costs', 'ex:SeniorNotesNet', '300', 'debt'),
    ('Debt, net of deferred financing costs', None, '10', 'debt'),
    ('Finance lease liabilities', 'us-gaap:FinanceLeaseLiabilityNoncurrent', '25', 'finance_lease'),
    ('Operating lease liabilities, noncurrent', 'us-gaap:OperatingLeaseLiabilityNoncurrent', '70', 'operating_lease'),
    ('Other liabilities', 'us-gaap:OtherLiabilitiesNoncurrent', '30', 'other'),   # under a debt heading, still other
    ('Deferred revenue, net of current portion', 'us-gaap:ContractWithCustomerLiabilityNoncurrent', '8', 'other'),
    ('Total liabilities', 'us-gaap:Liabilities', '1,250', None),
    ('Commitments and contingencies', 'us-gaap:CommitmentsAndContingencies', None, None),
    ("Stockholders' equity:", 'us-gaap:StockholdersEquityAbstract', None, None),
    ('Preferred stock, $0.01 par value', 'us-gaap:PreferredStockValue', '100', 'hybrid'),
    ('Common stock', 'us-gaap:CommonStockValue', '1', 'other'),
    ('Treasury stock, at cost', 'us-gaap:TreasuryStockValue', '(50)', 'other'),
    ('Retained earnings', 'us-gaap:RetainedEarningsAccumulatedDeficit', '1,549', 'other'),
    ("Total stockholders' equity", 'us-gaap:StockholdersEquity', '1,600', 'subtotal'),
    ("Total liabilities and stockholders' equity", 'us-gaap:LiabilitiesAndStockholdersEquity', '2,850', None),
]


def selftest():
    ok = bad = 0

    def expect(label, got, want):
        nonlocal ok, bad
        good = got == want
        ok, bad = ok + good, bad + (not good)
        if not good:
            print(f'  BAD {label}: want {want!r}, got {got!r}')

    # ORCL 10-Q 2026-08-31: finance leases only in XBRL (inside "Other current/non-current liabilities"), never on the face.
    orcl = [{'side': 'liability', 'caption': 'Notes payable and other borrowings, current', 'tag': 'us-gaap:LongTermDebtCurrent',
             'value': 7e9, 'class': 'debt'},
            {'side': 'liability', 'caption': 'Other current liabilities', 'tag': 'us-gaap:OtherLiabilitiesCurrent',
             'value': 9e9, 'class': 'other'}]
    ofacts = {'FinanceLeaseLiabilityCurrent': 749e6, 'FinanceLeaseLiabilityNoncurrent': 8436e6, 'FinanceLeaseLiability': 9185e6}
    hid = hidden_finance_leases(orcl, ofacts)
    expect('ORCL: finance leases inside other lines are added from XBRL, current + non-current, not the total too',
           ([l['value'] for l in hid], sums(orcl + hid)['debt_side']['incl_finance_leases']), ([749e6, 8436e6], 7e9 + 9185e6))
    expect('...only the total when the parts are not tagged', [l['value'] for l in hidden_finance_leases(
           orcl, {'FinanceLeaseLiability': 5e6})], [5e6])
    L = lambda cap, v, cls='other', tag='ex:Row', side='liability': {'side': side, 'caption': cap, 'tag': tag, 'value': v, 'class': cls}
    own = lambda rows, facts, places=None: [(l['value'], l['class']) for l in hidden_finance_leases(rows, dict(zip(FIN_LEASE_TAGS, facts)), None, places)]
    both_rows = [L('Current portion of long-term debt and finance leases', 7e9, 'debt'), L('Long-term debt and finance lease obligations', 9e10, 'debt')]
    expect('...nothing when the rows that name a lease can hold it (counted there)', hidden_finance_leases(both_rows, ofacts), [])
    # rl01 (2026-12-27): 40 of debt, 5 of current finance lease on the face, 100 non-current inside "Other long-term liabilities": 45 was read
    debt, other = L('Term loan', 40.0, 'debt'), L('Other long-term liabilities', 150.0, tag='us-gaap:OtherLiabilitiesNoncurrent')
    half = L('Finance lease liabilities, current', 5.0, 'finance_lease', 'us-gaap:FinanceLeaseLiabilityCurrent')
    expect('one half of the lease has its own row: the other half is still counted', own([debt, half, other], (5, 100, 105)), [(100, 'finance_lease')])
    expect('...beside a small row "Current portion of debt and finance leases" too',
           own([debt, L('Current portion of debt and finance leases', 2.0, 'debt'), other], (None, 100, None)), [(100, 'finance_lease')])
    expect('...a debt row large enough to hold it: the facts cannot tell, a row to read', own([L('Term loan', 400.0, 'debt'), half, other], (5, 100, 105)), [(100, 'review')])
    expect("...the filer's own list settles it: in a debt row it is there already, in another row it is counted",
           [own([L('Term loan', 400.0, 'debt', 'ex:Loan'), half, other], (5, 100, 105), {'FinanceLeaseLiabilityNoncurrent': [n]}) for n in ('Loan', 'OtherLiabilitiesNoncurrent')],
           [[], [(100, 'finance_lease')]])
    expect('...a half nobody tagged, seen only in the total, is a row to read', own([debt, half, other], (5, None, 105)), [(105, 'review')])
    expect('...with no lease on the face, one half tagged and a larger total: the total', own([debt, other], (5, None, 105)), [(105, 'finance_lease')])
    expect('...both halves on the face: nothing', own([half, dict(half, tag='us-gaap:FinanceLeaseLiabilityNoncurrent', value=100.0)], (5, 100, 105)), [])
    # money lent or held under a word CASHLIKE does not name: each read PASS on the set's cash test, its row in no sum and no row to read
    expect('money lent under another name is a row to read', [classify('asset', c, 'ex:Row', None)[0] for c in (
           'Finance receivables, net', 'Loan receivable - related party', 'Installment contracts receivable', 'Installment accounts receivable, net',
           'Notes receivable from affiliates', 'Mortgage loans held for investment', 'Customer funds')], ['review'] * 7)
    expect("...a customer's bill, a loan's own costs and what is owed to customers are none", [classify('asset', c, 'ex:Row', None)[0] for c in (
           'Accounts receivable, net', 'Receivables from customers', 'Deferred loan costs, net', 'Customer funds payable')], ['other'] * 4)
    expect('a life insurance policy with no word of cash is a row to read', classify('asset', 'Corporate-owned life insurance', 'us-gaap:LifeInsuranceCorporateOrBankOwnedAmount', None)[0], 'review')
    expect('debt and equity securities in one row: a row to read; equity securities alone stay out', [classify('asset', c, 'ex:Row', None)[0] for c in (
           'Marketable debt and equity securities', 'Marketable equity securities')], ['review', 'excluded'])
    expect('government obligations are bonds and bills under another name', classify('asset', 'U.S. government obligations', 'ex:Row', None)[0], 'interest_bearing')
    # captions no debt filter names, each a silent pass before; what another rule has classed stays as it was
    expect('a loan under another name is a row to read', [classify('liability', c, 'ex:Row', None)[0] for c in (
           'Secured financing', 'Due to related party', 'Liability related to sale of future royalties', 'Floor plan payable')], ['review'] * 4)
    expect('...its tag names debt: counted; an accrued cost or a trade payable: neither', [classify('liability', c, t, None)[0] for c, t in (
           ('Floor plan payable', 'us-gaap:ShortTermBorrowings'), ('Accrued financing costs', 'ex:Row'), ('Accounts payable, related parties', 'us-gaap:AccountsPayableRelatedPartiesCurrent'),
           ('Other current liabilities', 'us-gaap:OtherLiabilitiesCurrent'))], ['debt', 'other', 'other', 'other'])
    expect('indebtedness and a mortgage payable are debt; interest owed on them is not, and a servicing liability is a row to read',
           [liability_class(x) for x in ('Indebtedness, net', 'Long-term indebtedness', 'Mortgages payable, net', 'Accrued interest on mortgage indebtedness')]
           + [classify('liability', 'Mortgage servicing liability', None, None)[0]], ['debt', 'debt', 'debt', None, 'review'])
    expect('software made for sale is no security', classify('asset', 'Marketable software, net', 'us-gaap:CapitalizedComputerSoftwareNet', None)[0], 'other')
    expect('assets held in trust are a row to read', classify('asset', 'Assets held in trust', 'ex:Row', None)[0], 'review')
    hd = lambda rows, **f: [(l['value'], l['class']) for l in hidden_debt(rows, f)]
    expect('debt that only its tag names, inside "Other long-term liabilities", is a row to read', hd([debt, other], OtherLongTermDebtNoncurrent=100.0), [(100, 'review')])
    expect('...never beside the debt row it is the other tag of, nor when it is itself a row',
           (hd([debt, other], OtherLongTermDebtNoncurrent=40.0), hd([L('Other debt', 40.0, 'debt', 'us-gaap:OtherLongTermDebtNoncurrent')], OtherLongTermDebtNoncurrent=100.0)), ([], []))
    expect('...the total of its two halves is not a third line', hd([debt], OtherLongTermDebtNoncurrent=100.0, OtherLongTermDebtCurrent=7.0, OtherLongTermDebt=107.0), [(100, 'review'), (7, 'review')])
    expect('...a debt total far over the debt on the face is a row to read; principal a little over the carrying value is not',
           (hd([debt, other], LongTermDebt=140.0), hd([debt, other], LongTermDebt=41.0)), ([(140, 'review')], []))
    par = L('Preferred stock, $0.001 par', 0.001, 'hybrid', 'us-gaap:PreferredStockValue', 'equity')
    pf = lambda rows, **f: [(l['value'], l['class'], l['side']) for l in preferred_at_preference(rows, f)]
    expect('preferred at par counts at what it is owed, once', pf([par], PreferredStockLiquidationPreferenceValue=100.0), [(100, 'hybrid', 'equity')])
    expect('...preferred carried at 100 or more stays as it is', pf([dict(par, value=100.0)], PreferredStockLiquidationPreferenceValue=100.0), [(100, 'hybrid', 'equity')])
    expect('...with no preferred amount on the face the fact is a row to read', pf([dict(par, value=0.0)], PreferredStockLiquidationPreferenceValue=100.0),
           [(0, 'hybrid', 'equity'), (100, 'review', 'liability')])
    expect('...one stock under two tags counts once, two stocks twice', [pf([par], PreferredStockLiquidationPreferenceValue=100.0, TemporaryEquityLiquidationPreference=x)
           for x in (100.0, 60.0)], [[(100, 'hybrid', 'equity')], [(100, 'hybrid', 'equity'), (60, 'hybrid', 'equity')]])
    expect('rl03: a funding liability and a tax receivable agreement are rows to read; a pension accrual is not', [classify('liability', c, 'ex:Row', None)[0] for c in (
           'Research funding liability (Note 9)', 'Tax receivable agreements liability', 'TRA payable, net of current portion', 'Accrued funding obligation')],
           ['review', 'review', 'review', 'other'])
    expect('...debt the note names apart, not above the debt counted: the row says it may be inside it; above it, it says no such thing',
           ['no second debt' in hidden_debt([debt, other], {'OtherLongTermDebt': v})[0]['caption'] for v in (15.0, 100.0)], [True, False])
    two = ({'tag': 'us-gaap:PreferredStockSharesOutstanding', 'value': 20.0}, {'tag': 'us-gaap:PreferredStockLiquidationPreference', 'value': 2.5})
    pb = lambda rows, tagged: [(l['value'], l['class'], len(l.get('factors', []))) for l in preferred_at_preference(rows, {'PreferredStockLiquidationPreferenceValue': tagged}, None, [two])]
    expect('preferred: shares times the amount per share counts when it is above both the row and the tag', pb([dict(par, value=47.6)], 25.0), [(50, 'hybrid', 2)])
    expect('...below the tag or the row it does not', (pb([par], 100.0), pb([dict(par, value=60.0)], 25.0)), ([(100, 'hybrid', 0)], [(60, 'hybrid', 0)]))
    expect('...with no preferred amount on the face it is a row to read', pb([], 25.0), [(50, 'review', 2)])
    # one row for finance leases and rent: split only by tags that add up to it
    mix = [L('Lease liabilities, current', 30.0, 'lease'), L('Lease liabilities, net of current portion', 70.0, 'lease')]
    sp = lambda rows, step=0.1, **f: (lambda o, w: ([(l['value'], l['class']) for l in o], len(w)))(*split_leases(rows, f, None, step))
    F1, O1, F2, O2 = LEASE_PAIRS['current'] + LEASE_PAIRS['noncurrent']
    expect('a lease row the tags split is finance lease and rent', sp(mix, **{F1: 10.0, O1: 20.0, F2: 27.0, O2: 43.0}),
           ([(10, 'finance_lease'), (20, 'operating_lease'), (27, 'finance_lease'), (43, 'operating_lease')], 0))
    expect('...the tags do not add up to it: whole, and said', sp(mix, **{F1: 10.0, O1: 20.0, F2: 27.0, O2: 40.0}),
           ([(10, 'finance_lease'), (20, 'operating_lease'), (70, 'lease')], 1))
    expect('...only the rent is tagged and it is the row: rent', sp(mix, **{O1: 30.0, O2: 70.0}), ([(30, 'operating_lease'), (70, 'operating_lease')], 0))
    expect('...only a finance lease is tagged, or nothing: whole', (sp(mix, **{F1: 30.0, F2: 70.0}), sp(mix)), (([(30, 'lease'), (70, 'lease')], 2),) * 2)
    expect('...a part that has its own row beside it is not taken out of it', sp(mix[1:] + [L('Operating lease liabilities', 43.0, 'operating_lease', 'us-gaap:' + O2)], **{F2: 27.0, O2: 43.0}),
           ([(70, 'lease'), (43, 'operating_lease')], 1))
    expect('...nothing when no fact is tagged', hidden_finance_leases(orcl, dict.fromkeys(FIN_LEASE_TAGS)), [])
    real_get = globals()['get']
    # --annual: a standard that reads audited accounts gets the newest 10-K, 20-F or 40-F, never the 10-Q or an amendment above it
    recent = {'form': ['8-K', '10-Q', '10-K/A', '10-K', '10-Q'], 'accessionNumber': ['a0', 'a1', 'a2', 'a3', 'a4'],
              'filingDate': [''] * 5, 'reportDate': ['', '2026-06-30', '2025-12-31', '2025-12-31', '2025-09-30']}
    try:
        globals()['get'] = lambda url, ua: json.dumps({'name': 'EX', 'filings': {'recent': recent}})
        expect('the latest statement is the 10-Q', latest_filing(1, 'x')['accession'], 'a1')
        expect('--annual reads the 10-K behind it, not its amendment', latest_filing(1, 'x', True)['accession'], 'a3')
        recent['form'] = ['8-K', '10-Q', '10-Q', '10-Q', '10-Q']
        expect('--annual with no annual report on file reads nothing', latest_filing(1, 'x', True), None)
    finally:
        globals()['get'] = real_get
    # EX-20F (made up: a foreign private issuer whose par is in euros): the common-stock row's parenthetical names preferred
    # shares authorized and none issued; it is not a hybrid.
    expect('equity: preferred only in a parenthetical, common-stock tag (EX-20F)', classify('equity', 'Ordinary shares (preferred '
           'shares: 150,000,000 authorised, none in issue; ordinary shares: EUR 0.25 nominal value each)', 'ex:CommonStockValue',
           None), ('other', None))
    expect('equity: preferred only in a parenthetical, own tag', classify('equity', 'Share capital (preference shares: 10,000 '
           'authorized, none issued)', 'ex:ShareCapital', None), ('other', None))
    expect('equity: a common-stock concept is never a hybrid', classify('equity', 'Common stock; preferred stock none issued',
           'us-gaap:CommonStockValue', None), ('other', None))
    expect('equity: a real preferred row is still a hybrid', classify('equity', 'Preferred stock (5,000 shares issued)',
           'us-gaap:PreferredStockValue', None), ('hybrid', 'caption'))
    title = 'Consolidated Balance Sheets - USD ($) shares in Millions, $ in Thousands'
    page = _page(title, None, [(c, t, v) for c, t, v, _ in BS_ROWS])
    expect('money scale ignores the shares clause', scales(title), (1e3, 1e6))
    expect("the unit is the one beside the column's own sign; under another currency's unit the column is in whole units",
           [scales('Balance Sheets %s' % u, h)[0] for u, h in (('\u20ab in Thousands', '2025 USD ($)'), ('- USD ($) \u20ab in Thousands', ''), ('CHF in Thousands', '2025 USD ($)'), ('R$ in Thousands', '2025 USD ($)'),
            ('\u00a5 in Thousands, $ in Millions', '2025 CNY (\u00a5)'), ('\u00a5 in Thousands, $ in Millions', '2025 USD ($)'), ('\u00a5 in Thousands, $ in Millions', '2025 EUR (\u20ac)'),
            ('NT$ in Thousands', '2025 TWD ($)'), ('CHF in Thousands', '2025 CHF (SFr.)'), ('In Millions', '2025 USD ($)'), ('shares in Millions', '2025 USD ($)'), ('US$ in Thousands', '2025 USD ($)'))],
           [1.0, 1.0, 1.0, 1.0, 1e3, 1e6, 1.0, 1e3, 1e3, 1e6, 1.0, 1e3])
    two_ = lambda a, b: page_scale('Balance Sheets $ in Millions', ['2025 TWD ($)', '2025 USD ($)'], [{'cells': [x, y]} for x, y in zip(a, b)])
    expect('one unit over two currencies: not of the column whose figures are printed in full', [two_(['112,303,713'], ['3,579']), two_(['112,304'], ['3,579'])], [1.0, 1e6])
    expect('a sheet in whole dollars rounded to thousands: its rows may miss the total by thousands, one printed to the dollar may not',
           [rounding_room(14, 514_587_000, 1.0), rounding_room(14, 514_587_001, 1.0), rounding_room(14, 9_000, 1.0)], [3500.0, 3.5, 1.0])
    _, _, money, lines, totals, checks = read_balance_sheet(page)
    got = {l['caption']: l['class'] for l in lines}
    for cap, _, _, want in BS_ROWS:
        if want:
            expect(f'class of "{cap}"', got.get(cap), want)
    expect('restricted flagged', [l['caption'] for l in lines if l.get('restricted')], ['Restricted cash'])
    s = sums(lines)
    expect('interest-bearing sum', s['asset_side']['interest_bearing'], 1_650_000.0)
    expect('review sum', s['asset_side']['review'], 95_000.0)
    expect('debt sum', s['debt_side']['debt'], 950_000.0)
    expect('debt incl. all leases', s['debt_side']['incl_all_leases'], 1_157_000.0)
    expect('total assets', totals['total_assets'], 2_850_000.0)
    expect('rows sum to total assets (no integrity check fired)', [c for c in checks if 'sum to' in c], [])
    # Two periods; a term loan repaid and investments sold this period (blank now, a figure last period). The prior
    # cell must never stand in for the current one, and a 0 row must not make the equal row after it a "subtotal".
    two_rows = [('Current assets:', 'us-gaap:AssetsCurrentAbstract', [None, None]),
                ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', ['900', '1,200']),
                ('Short-term investments', 'us-gaap:ShortTermInvestments', [' ', '300']),
                ('Accounts receivable, net', 'us-gaap:AccountsReceivableNetCurrent', ['100', '100']),
                ('Total assets', 'us-gaap:Assets', ['1,000', '1,600']),
                ('Current liabilities:', 'us-gaap:LiabilitiesCurrentAbstract', [None, None]),
                ('Current portion of long-term debt', 'us-gaap:LongTermDebtCurrent', ['40', '40']),
                ('Term loan, current portion', 'ex:TermLoanCurrent', [' ', '25']),
                ('Commercial paper', 'us-gaap:CommercialPaper', ['40', None]),
                ('Accounts payable', 'us-gaap:AccountsPayableCurrent', ['20', '60']),
                ('Total current liabilities', 'us-gaap:LiabilitiesCurrent', ['100', '125']),
                ('Long-term debt:', 'ex:LongTermDebtAbstract', [None, None]),
                ('Term loan', 'us-gaap:LongTermDebtNoncurrent', [' ', '575']),
                ('Total long-term debt', 'ex:LongTermDebtTotal', [' ', '575']),
                ('Total liabilities', 'us-gaap:Liabilities', ['100', '700']),
                ("Stockholders' equity:", 'us-gaap:StockholdersEquityAbstract', [None, None]),
                ('Retained earnings', 'us-gaap:RetainedEarningsAccumulatedDeficit', ['900', '900']),
                ("Total liabilities and stockholders' equity", 'us-gaap:LiabilitiesAndStockholdersEquity',
                 ['1,000', '1,600'])]
    two_title, two_head = 'Condensed Consolidated Balance Sheets - USD ($) $ in Thousands', \
        ([('', 2)], ['Sep. 30, 9999', 'Dec. 31, 9998'])
    _, tcols, _, tl_lines, ttot, tchecks = read_balance_sheet(_page(two_title, two_head, two_rows))
    tl = {l['caption']: (l['class'], l['value'], l.get('value_column_blank', False)) for l in tl_lines}
    expect('two columns read', tcols, ['Sep. 30, 9999', 'Dec. 31, 9998'])
    expect('repaid term loan: blank now is 0, not last period', tl.get('Term loan'), ('debt', 0.0, True))
    expect('...its blank total is a subtotal of nothing', tl.get('Total long-term debt'), ('subtotal', 0.0, True))
    expect('sold investments: blank now is 0', tl.get('Short-term investments'), ('interest_bearing', 0.0, True))
    expect('a row equal to a part above a 0 row is not its subtotal', tl.get('Commercial paper'), ('debt', 40_000.0, False))
    expect('two columns: debt is this period only', sums(tl_lines)['debt_side']['debt'], 80_000.0)
    expect('two columns: totals', (ttot['total_assets'], ttot['total_liabilities']), (1_000_000.0, 100_000.0))
    expect('two columns: no check fired', tchecks, [])
    _, fcols, _, f_lines, _, fchecks = read_balance_sheet(_page(two_title, two_head, two_rows, fn=True))
    expect('a footnote-marker column is not the value column',
           (fcols, [(l['caption'], l['value']) for l in f_lines], fchecks),
           (tcols, [(l['caption'], l['value']) for l in tl_lines], []))
    # "Less ..." printed positive (both sides), and a parenthetical's par value and share count above the assets.
    lp = _page(title, None, [('Par value of common stock', 'us-gaap:CommonStockParOrStatedValuePerShare', '$ 0.01'),
                             ('Common stock, shares authorized', 'us-gaap:CommonStockSharesAuthorized', '500,000,000'),
                             ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '100'),
                             ('Property and equipment, gross', 'us-gaap:PropertyPlantAndEquipmentGross', '500'),
                             ('Less accumulated depreciation', 'us-gaap:AccumulatedDepreciation', '200'),
                             ('Property and equipment, net', 'us-gaap:PropertyPlantAndEquipmentNet', '300'),
                             ('Total assets', 'us-gaap:Assets', '400'),
                             ('Current portion of long-term debt', 'us-gaap:LongTermDebtCurrent', '100'),
                             ('Long-term debt:', 'ex:LongTermDebtAbstract', None),
                             ('Senior notes', 'ex:SeniorNotes', '1,000'),
                             ('Less current portion', 'ex:LessCurrentPortion', '100'),
                             ('Long-term debt, net', 'us-gaap:LongTermDebtNoncurrent', '900'),
                             ('Total liabilities', 'us-gaap:Liabilities', '1,000')])
    _, _, _, lp_lines, _, lp_checks = read_balance_sheet(lp)
    expect('"Less" printed positive is subtracted; share rows are not lines',
           ([(l['caption'], l['class'], l['value']) for l in lp_lines if l['class'] in ('debt', 'subtotal')],
            [l['caption'] for l in lp_lines if 'share' in l['caption'].lower() or 'par value' in l['caption'].lower()],
            sums(lp_lines)['debt_side']['debt'], [c for c in lp_checks if 'confirm' not in c]),
           ([('Property and equipment, net', 'subtotal', 300_000.0), ('Current portion of long-term debt', 'debt', 100_000.0),
             ('Senior notes', 'debt', 1_000_000.0), ('Less current portion', 'debt', -100_000.0),
             ('Long-term debt, net', 'subtotal', 900_000.0)], [], 1_000_000.0, []))

    def liab_checks(rows):
        p = _page(title, None, [('Cash and cash equivalents', 'us-gaap:Cash', '1,000'), ('Total assets', 'us-gaap:Assets',
                                '1,000')] + rows + [('Total liabilities', 'us-gaap:Liabilities', '100')])
        ch = read_balance_sheet(p)[5]
        return [any('more than Total liabilities' in c for c in ch), any('liability rows sum to' in c for c in ch)]
    expect('debt above Total liabilities is raised', liab_checks(
        [('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '600'),
         ('Other liabilities', 'us-gaap:OtherLiabilitiesNoncurrent', '(500)')]), [True, False])
    expect('liability rows that miss Total liabilities are raised', liab_checks(
        [('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '30'),
         ('Accounts payable', 'us-gaap:AccountsPayableCurrent', '50')]), [False, True])
    no_debt =[(c, t, v) for c, t, v, w in BS_ROWS if w != 'debt']
    inc = _page('Consolidated Statements of Operations - USD ($) $ in Thousands',
                ([('3 Months Ended', 2)], ['Jan. 31, 9999', 'Jan. 31, 9998']),
                [('Revenues', 'us-gaap:Revenues', '5,000'), ('Interest income', 'us-gaap:InvestmentIncomeInterest', '30'),
                 ('Interest expense', 'us-gaap:InterestExpenseNonoperating', '45'),
                 ('Income before income taxes',
                  'us-gaap:IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest', '900'),
                 ('Net income attributable to noncontrolling interest', 'us-gaap:NetIncomeLossAttributableToNoncontrollingInterest', '3'),
                 ('Interest and other income, net', 'us-gaap:OtherNonoperatingIncomeExpense', '7')])
    _, icols, ilines = read_income(inc)
    expect('income columns', icols, ['3 Months Ended Jan. 31, 9999', '3 Months Ended Jan. 31, 9998'])
    expect('income classes', [l['class'] for l in ilines], ['revenue', 'interest_income', 'interest_expense', 'interest_net'])
    nd_lines = read_balance_sheet(_page(title, None, no_debt))[3]
    expect('interest expense with no debt row is raised', unexplained_interest(sums(nd_lines)['debt_side'], ilines), True)
    expect('...and not raised when debt is there', unexplained_interest(s['debt_side'], ilines), False)
    fs = ('<FilingSummary><Report instance="x"><ShortName>CONSOLIDATED BALANCE SHEETS (Parenthetical)</ShortName>'
          '<MenuCategory>Statements</MenuCategory><HtmlFileName>R3.htm</HtmlFileName></Report>'
          '<Report><ShortName>Balance Sheet Components (Details)</ShortName><MenuCategory>Details</MenuCategory>'
          '<HtmlFileName>R40.htm</HtmlFileName></Report><Report><ShortName>All Reports</ShortName></Report>'
          '<Report><ShortName>CONSOLIDATED BALANCE SHEETS</ShortName><MenuCategory>Statements</MenuCategory>'
          '<HtmlFileName>R4.htm</HtmlFileName></Report></FilingSummary>')
    expect('balance sheet picked, never the Parenthetical', (pick(parse_filing_summary(fs), BALANCE) or {}).get('file'), 'R4.htm')
    cov = _page('Cover - shares', ([('6 Months Ended', 1), ('', 1)], ['Jan. 31, 9999', 'Feb. 20, 9999']),
                [('Document Type', 'dei:DocumentType', ['10-Q', None]),
                 ('Class A Common Stock [Member]', None, [None, None]),
                 ('Entity Common Stock, Shares Outstanding', 'dei:EntityCommonStockSharesOutstanding', [None, '10,000,000']),
                 ('Class B Common Stock [Member]', None, [None, None]),
                 ('Entity Common Stock, Shares Outstanding', 'dei:EntityCommonStockSharesOutstanding', [None, '2,000,000'])])
    expect('cover shares, per class, with their date', read_shares(cov),
           [{'shares': 10_000_000.0, 'as_of': 'Feb. 20, 9999', 'class': 'Class A Common Stock [Member]'},
            {'shares': 2_000_000.0, 'as_of': 'Feb. 20, 9999', 'class': 'Class B Common Stock [Member]'}])
    row_ = ('Entity Common Stock, Shares Outstanding', 'dei:EntityCommonStockSharesOutstanding', [None, '40,000,000'])
    two = lambda *heads: _page('Cover - shares', ([('12 Months Ended', 1), ('', 1)], ['Oct. 31, 9999', 'Nov. 30, 9999']), [x for h in heads for x in ([(h, None, [None, None]), ('Document Information [Line Items]', 'dei:DocumentInformationLineItems', [None, None])] if h else []) + [row_]])
    expect('one count printed twice on the cover is one count', [x['shares'] for x in read_shares(two('', ''))], [40_000_000.0])
    dow = _page('Cover', ([('3 Months Ended', 1), ('9 Months Ended', 1)], ['Sep. 30, 9999', 'Sep. 30, 9999']), [('Entity Common Stock, Shares Outstanding', 'dei:EntityCommonStockSharesOutstanding', ['700,000,000', '700,000,000'])])
    ln_, hd_ = ('Document Information [Line Items]', 'dei:DocumentInformationLineItems', [None]), lambda h: (h, None, [None])
    ct_, nm_ = lambda v: ('Entity Common Stock, Shares Outstanding', 'dei:EntityCommonStockSharesOutstanding', [v]), lambda n: ('Entity Registrant Name', 'dei:EntityRegistrantName', [n])
    tt_ = lambda t: ('Title of 12(b) Security', 'dei:Security12bTitle', [t])
    cv_ = lambda *r: _page('Cover - shares', ([('9 Months Ended', 1)], ['Sep. 30, 9999']), list(r))
    aee = cv_(nm_('Example Holdings Corporation'), ct_('276,000,000'), hd_('Example Electric Company'), ln_, nm_('Example Electric Company'), ct_('102,000,000'), hd_('Example Electric Company | Class A'), ln_, ct_('5'))
    expect('a subsidiary on the cover is another company', [(x['shares'], x['out']) for x in cover_counts(aee)], [(276_000_000.0, None), (102_000_000.0, 'another company'), (5.0, 'another company')])
    expect('one company named again over its classes is one company', [x['shares'] for x in read_shares(cv_(nm_('X Inc'), hd_('Class A'), ln_, nm_('X INC'), ct_('30'), hd_('Class B'), ln_, ct_('12')))], [30.0, 12.0])
    expect('special voting shares are left out', [x['shares'] for x in read_shares(cv_(hd_('Common shares'), ln_, ct_('177'), hd_('Special voting shares'), ln_, ct_('57')))], [177.0])
    expect('preferred is left out, common stock with preferred purchase rights is not',
           [x['shares'] for x in read_shares(cv_(hd_('Limited Partnership Units'), ln_, ct_('306'), hd_('Series 7 Preferred Units'), ln_, ct_('7'), hd_('Q'), ln_, tt_('Common Stock, with Preferred Stock Purchase Rights'), ct_('9')))], [306.0, 9.0])
    zl_ = lambda *o: cv_(hd_('ADS'), ln_, tt_('American Depositary Shares, each representing 10 Ordinary Shares'), ct_('506'), *o)
    expect('depositary shares are left out beside the ordinary shares, and kept alone', [[x['shares'] for x in read_shares(p_)] for p_ in (zl_(hd_('Ordinary Shares'), ln_, tt_('Ordinary Shares'), ct_('1,124')), zl_())], [[1124.0], [506.0]])
    ads_ = lambda *r: [len(cover_checks(p_, read_shares(p_))) for p_ in r]
    expect('a cover that names depositary shares says so, counted, left out or only named; a trading symbol is no such name',
           ads_(zl_(hd_('Ordinary Shares'), ln_, tt_('Ordinary Shares'), ct_('1,124')), zl_(), cv_(tt_('American Depositary Shares'), ct_('9')),
                cv_(('Trading Symbol', 'dei:TradingSymbol', ['ADS']), ct_('9')), cv_(hd_('Class A'), ln_, ct_('30'), hd_('Class B'), ln_, ct_('12'))), [1, 1, 1, 0, 1])
    one_ = lambda *hv: [x['shares'] for x in read_shares(cv_(nm_('X Inc'), *[y for h, v in hv for y in (hd_(h), ln_, ct_(v))]))]
    expect('swap units and a fully diluted total are left out: common stock only', one_(('Common Stock', '154'), ('Fully Diluted Shares', '162'), ('Exchangeable Units', '8')), [154.0])
    expect('treasury shares and warrants are left out; units of the partnership itself stay', [one_(('Ordinary shares', '90'), ('Treasury shares', '6'), ('Warrants', '3')), one_(('Class A Common Units', '122'), ('Class B Common Units', '1'))], [[90.0], [122.0, 1.0]])
    expect('preferred named as a series of a class is left out', [x['shares'] for x in read_shares(cv_(hd_('Common Shares'), ln_, tt_('Common Shares'), ct_('1677'), hd_('Q'), ln_, tt_('Class 1 Shares Series 9'), ct_('10')))], [1677.0])
    expect('a subsidiary named after the class is another company', [x['shares'] for x in read_shares(cv_(nm_('Example Theatres Holdings, Inc.'), ct_('115'), hd_('EXUSA'), ln_, nm_('Example Theatres USA, Inc.'), hd_('Common Class A [Member] | EXUSA'), ln_, ct_('2')))], [115.0])
    d2_ = _page('Cover - shares', ([('9 Months Ended', 1), ('', 1)], ['Nov. 02, 9999', 'Feb. 20, 9999']), [('Common', None, [None, None]), (ln_[0], ln_[1], [None, None]), (row_[0], row_[1], ['80', None]), ('Common', None, [None, None]), (ln_[0], ln_[1], [None, None]), (row_[0], row_[1], [None, '95']), ('Class B', None, [None, None]), (ln_[0], ln_[1], [None, None]), (row_[0], row_[1], [None, '7'])])
    expect('one class at two dates is its newest count', [x['shares'] for x in read_shares(d2_)], [80.0, 7.0])
    expect('one count under two columns is one count', [x['shares'] for x in read_shares(dow)], [700_000_000.0])
    sh_ = lambda *v: [{'shares': float(x)} for x in v]
    expect('a total beside its parts is not added to them', [total_shares(sh_(160000000, 170000000, 10000000)), total_shares(sh_(190000000, 125000000, 65000000))], [170000000.0, 190000000.0])
    expect('classes are added, and two of one size too', [total_shares(sh_(24000000, 11000000)), total_shares(sh_(7, 7)), total_shares(sh_(276000000, 102000000, 25000000)), total_shares([])], [35000000.0, 14.0, 403000000.0, None])
    expect('two classes of one size are two counts', [(x['shares'], x['class']) for x in read_shares(two('Series A Common Shares', 'Series B Common Shares'))],
           [(40_000_000.0, 'Series A Common Shares'), (40_000_000.0, 'Series B Common Shares')])
    gp = _page(title, None, [('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '97'),
                             ('Land and buildings', 'ex:LandAndBuildingsGross', '190'),
                             ('Machinery and equipment', 'us-gaap:MachineryAndEquipmentGross', '360'),
                             ('Property, plant, and equipment, gross', 'us-gaap:PropertyPlantAndEquipmentGross', '550'),
                             ('Less: Allowance for depreciation', 'us-gaap:AccumulatedDepreciation', '(435)'),
                             ('Property, plant, and equipment, net', 'us-gaap:PropertyPlantAndEquipmentNet', '115'),
                             ('Goodwill', 'us-gaap:Goodwill', '432'),
                             ('Total assets', 'us-gaap:Assets', '644'),
                             ('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '100'),
                             ('Total liabilities', 'us-gaap:Liabilities', '100'),
                             ("Total liabilities and stockholders' equity", 'us-gaap:LiabilitiesAndStockholdersEquity', '644'),
                             ('Developed technology', None, None),
                             ('Intangible assets:', 'us-gaap:FiniteLivedIntangibleAssetsNet', '541')])
    _, _, _, g_lines, _, g_checks = read_balance_sheet(gp)
    expect('a net row after a gross subtotal and a "Less" row is a subtotal; rows after the last total are on no side',
           ([(l['caption'], l['class']) for l in g_lines if l['caption'].startswith('Property')],
            [l['side'] for l in g_lines if l['caption'].startswith('Intangible')],
            [c[:28] for c in g_checks if 'confirm' not in c]),
           ([('Property, plant, and equipment, gross', 'subtotal'), ('Property, plant, and equipment, net', 'subtotal')],
            ['after'], ["1 row(s) printed after the s"]))
    hp = _page(title, None, [('Cash', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '162'),
                             ('Trade receivables, net', 'us-gaap:AccountsAndNotesReceivableNet', '458'),
                             ('Total assets held-for-sale', 'us-gaap:AssetsOfDisposalGroupIncludingDiscontinuedOperationCurrent', '38'),
                             ('Total current assets', 'us-gaap:AssetsCurrent', '658'),
                             ('Total assets', 'us-gaap:Assets', '658'),
                             ('Current maturities of debt obligations', 'us-gaap:LongTermDebtCurrent', '8'),
                             ('Total liabilities held-for-sale', 'us-gaap:LiabilitiesOfDisposalGroupIncludingDiscontinuedOperationCurrent', '12'),
                             ('Long-term debt obligations', 'us-gaap:LongTermDebtNoncurrent', '600'),
                             ('Total liabilities', 'us-gaap:Liabilities', '620')])
    _, _, _, h_lines, h_tot, h_checks = read_balance_sheet(hp)
    two = lambda t: {k: v for k, v in t.items() if k != 'totals_printed'}
    expect('"Total assets held-for-sale" is a line, not the total; trade receivables are not cash-like whatever the tag',
           (two(h_tot), sums(h_lines)['debt_side']['debt'], {l['caption']: l['class'] for l in h_lines}.get('Trade receivables, net'),
            [c for c in h_checks if 'confirm' not in c]),
           ({'total_assets': 658_000.0, 'total_liabilities': 620_000.0}, 608_000.0, 'other', []))
    hp2 = _page(title, None, [('Cash', None, '162'), ('Total assets held-for-sale', None, '38'), ('Total assets', None, '200'),
                              ('Long-term debt', None, '600'), ('Total liabilities held for sale', None, '12'),
                              ('Total liabilities', None, '612')])
    _, _, _, h2_lines, h2_tot, _ = read_balance_sheet(hp2)
    hp3 = _page(title, None, [('Cash', 'us-gaap:Cash', '162'),
                              ('Total assets of the business being sold', 'us-gaap:AssetsOfDisposalGroupIncludingDiscontinuedOperation', '38'),
                              ('Total assets', 'us-gaap:Assets', '200')])
    h3 = read_balance_sheet(hp3)
    expect('...and a disposal-group tag decides when the caption does not say so',
           ([(l['caption'], l['side']) for l in h3[3]], h3[4]['total_assets']),
           ([('Cash', 'asset'), ('Total assets of the business being sold', 'asset')], 200_000.0))
    expect('...and the same rows with no XBRL tag: the caption alone decides',
           (two(h2_tot), sums(h2_lines)['debt_side']['debt']), ({'total_assets': 200_000.0, 'total_liabilities': 612_000.0}, 600_000.0))
    xl = _page('Statement of Financial Position - USD ($)', None,
               [('Cash and Cash Equivalent', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '3,600'),
                ('Short-Term Investments', 'us-gaap:ShortTermInvestments', '45,478'),
                ('Accounts Receivable', 'us-gaap:AccountsReceivableNetCurrent', '3,371'),
                ('Assets, Current', 'us-gaap:AssetsCurrent', '52,449'),
                ('Assets', 'us-gaap:Assets', '52,449'),
                ('Notes Payable, Current', 'us-gaap:NotesPayableCurrent', '100'),
                ('Accounts Payable, Current', 'us-gaap:AccountsPayableCurrent', '900'),
                ('Liabilities', 'us-gaap:Liabilities', '1,000'),
                ('Treasury Stock, Value', 'us-gaap:TreasuryStockValue', '14,463'),
                ('Liabilities and Equity', 'us-gaap:LiabilitiesAndStockholdersEquity', '52,449')])
    _, _, _, x_lines, x_tot, x_checks = read_balance_sheet(xl)
    expect('XBRL standard labels ("Assets", "Liabilities") split the sides; Treasury Stock is equity, not an asset',
           (two(x_tot), sums(x_lines)['debt_side']['debt'], sums(x_lines)['asset_side']['excluded'],
            [c for c in x_checks if 'confirm' not in c]),
           ({'total_assets': 52_449.0, 'total_liabilities': 1_000.0}, 100.0, 0.0, []))
    # ---- Real filings' rows, figures and SEC row styles as printed.
    def read(rows, ttl):
        _, _, _, ln, tot, ch = read_balance_sheet(_page(ttl, None, rows))
        return {l['caption']: l for l in ln}, sums(ln)['debt_side'], tot, ch
    # EX-LTD (made up, $ in Millions; every concept in the fictional ex: namespace; assets condensed to two rows): a sheet
    # that prints XBRL's standard labels. The old reading took "Long-Term Debt, Excluding Current Maturities" — the whole
    # long-term debt — as a subtotal of the two rows above it (27.4 within 0.5 of 27.5, "Liabilities, Current, Total" one
    # of them) and reported only the current maturities.
    mil = 'Condensed Consolidated Balance Sheets - USD ($) $ in Millions'
    exf = [('Cash and Cash Equivalents, at Carrying Value', 'ex:CashAndCashEquivalentsAtCarryingValue', '$ 36.4'),
           ('Property, Plant and Equipment, Net', 'ex:PropertyPlantAndEquipmentNet', '191.7'),
           ('Assets, Total', 'ex:Assets', '228.1', 'u'),
           ('Liabilities, Current [Abstract]', 'ex:LiabilitiesCurrentAbstract', None),
           ('Accounts Payable, Current', 'ex:AccountsPayableCurrent', '18.6'),
           ('Long-Term Debt, Current Maturities', 'ex:LongTermDebtCurrent', '2.5'),
           ('Taxes Payable, Current', 'ex:TaxesPayableCurrent', '1.9'),
           ('Liabilities, Current, Total', 'ex:LiabilitiesCurrent', '23.0', 'u'),
           ('Deferred Income Tax Liabilities, Net', 'ex:DeferredIncomeTaxLiabilitiesNet', '4.4'),
           ('Long-Term Debt, Excluding Current Maturities', 'ex:LongTermDebtNoncurrent', '27.5'),
           ('Liabilities, Total', 'ex:Liabilities', '54.9', 'u'),
           ('Equity, Attributable to Parent [Abstract]', 'ex:StockholdersEquityAbstract', None),
           ('Common Stock and Additional Paid in Capital', 'ex:CommonStocksIncludingAdditionalPaidInCapital', '120.6'),
           ('Retained Earnings (Accumulated Deficit)', 'ex:RetainedEarningsAccumulatedDeficit', '52.6'),
           ('Equity, Attributable to Parent, Total', 'ex:StockholdersEquity', '173.2', 'u'),
           ('Liabilities and Equity, Total', 'ex:LiabilitiesAndStockholdersEquity', '$ 228.1', 'u')]

    def exf_read(rows):
        ln, d, tot, ch = read(rows, mil)
        return (ln['Long-Term Debt, Excluding Current Maturities']['class'], ln['Liabilities, Current, Total']['class'],
                round(d['debt']), round(d['incl_finance_leases']), round(tot['total_liabilities']),
                [c[:40] for c in ch if 'sum to' in c or 'subtotal' in c])
    exf_want = ('debt', 'subtotal', 30_000_000, 30_000_000, 54_900_000, [])
    expect('EX-LTD: $27.5M of long-term debt is a debt line, not a subtotal of the two rows above it', exf_read(exf), exf_want)
    expect('EX-LTD without SEC\'s total-row style: the ", Total" caption and the printed digit still carry it',
           exf_read([r[:3] for r in exf]), exf_want)
    # The kind rule alone, to the unit: a debt row exactly equal to rows of other kinds is not their subtotal.
    kg_ln, kg_d, _, kg_ch = read([('Cash', 'us-gaap:Cash', '1,000'), ('Total assets', 'us-gaap:Assets', '1,000'),
                                  ('Other liabilities:', None, None),
                                  ('Accrued expenses', 'us-gaap:AccruedLiabilitiesCurrent', '300'),
                                  ('Contingent consideration', 'ex:ContingentConsideration', '148'),
                                  ('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '448'),
                                  ('Total liabilities', 'us-gaap:Liabilities', '896')], title)
    expect('a debt row equal to two rows of other kinds stays debt, and says so',
           (kg_ln['Long-term debt']['class'], kg_d['debt'], [c[:40] for c in kg_ch]),
           ('debt', 448_000.0, ['"Long-term debt" equals the 2 rows above']))
    # The printed digit alone. FMC 10-Q, 2026-06-30 (R5.htm, $ in Millions), current liabilities as filed: "Income taxes"
    # 43.1 was within 0.5 of 39.6 + 3.3 = 42.9 and was dropped; "Total current liabilities" then matched nothing.
    fmc_ln, fmc_d, _, fmc_ch = read([('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '9,144.8'),
                                     ('Total assets', 'us-gaap:Assets', '9,144.8', 'u'),
                                     ('Current liabilities', 'us-gaap:LiabilitiesCurrentAbstract', None),
                                     ('Short-term debt and current portion of long-term debt', 'us-gaap:DebtCurrent', '326.3'),
                                     ('Accounts payable, trade and other', 'us-gaap:AccountsPayableCurrent', '657.8'),
                                     ('Advance payments from customers', 'us-gaap:ContractWithCustomerLiabilityCurrent', '35.5'),
                                     ('Accrued and other liabilities', 'us-gaap:AccruedLiabilitiesCurrent', '606.8'),
                                     ('Accrued customer rebates', 'fmc:AccruedCustomerRebates', '632.4'),
                                     ('Guarantees of vendor financing', 'fmc:GuaranteesOfVendorFinancing', '39.6'),
                                     ('Accrued pension and other postretirement benefits, current',
                                      'us-gaap:PensionAndOtherPostretirementDefinedBenefitPlansCurrentLiabilities', '3.3'),
                                     ('Income taxes', 'us-gaap:AccruedIncomeTaxesCurrent', '43.1'),
                                     ('Liabilities held for sale',
                                      'us-gaap:LiabilitiesOfDisposalGroupIncludingDiscontinuedOperationCurrent', '34.6'),
                                     ('Total current liabilities', 'us-gaap:LiabilitiesCurrent', '2,379.4', 'u')], mil)
    expect('FMC: a sum matches to the printed digit — "Income taxes" is a line and the total adds up',
           (fmc_ln['Income taxes']['class'], fmc_ln['Total current liabilities'].get('sums_rows_above'), fmc_ch),
           ('other', 9, []))
    # True subtotals are still not double counted: the filer's own total of its debt rows (caption, SEC style to its
    # parts' rounding, or bare arithmetic), and a "Total" row off its parts by rounding (ALV 10-Q, 2026-06-30: 2,099 vs
    # 1,688 + 180 + 110 + 122 = 2,100, $ in Millions, which used to raise "does not equal the rows above it").
    def debt_of(rows, tl, ttl=title):
        ln, d, _, ch = read([('Cash', 'us-gaap:Cash', '9,000'), ('Total assets', 'us-gaap:Assets', '9,000'),
                             ('Long-term debt:', 'ex:LongTermDebtAbstract', None)] + rows +
                            [('Total liabilities', 'us-gaap:Liabilities', tl)], ttl)
        return [ln[r[0]]['class'] for r in rows], d['debt'], [c[:40] for c in ch if 'treated as a subtotal' not in c]
    tl_rows = [('Term loan', 'ex:TermLoan', '400'), ('Senior notes', 'ex:SeniorNotes', '200')]
    expect('a bare row equal to the debt rows above it is their subtotal',
           debt_of(tl_rows + [('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '600')], '600'),
           (['debt', 'debt', 'subtotal'], 600_000.0, []))
    expect('...and so is one in SEC\'s total style that is off its parts by the rounding of two',
           debt_of(tl_rows + [('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '601', 'u')], '600'),
           (['debt', 'debt', 'subtotal'], 600_000.0, []))
    expect('...and one captioned in XBRL\'s "..., Total" form, unstyled, under a concept that is not a total concept',
           debt_of(tl_rows + [('Long-term Debt, Total', 'us-gaap:LongTermDebt', '601')], '600'),
           (['debt', 'debt', 'subtotal'], 600_000.0, []))
    expect('...and a current-liabilities total known by its concept alone, off its parts by rounding',
           debt_of([('Bank borrowings', 'ex:BankBorrowings', '100'), ('Trade payables', 'us-gaap:AccountsPayableCurrent', '200'),
                    ('Current liabilities', 'us-gaap:LiabilitiesCurrent', '301')], '300'),
           (['debt', 'other', 'subtotal'], 100_000.0, []))
    expect('...and the same for a non-current one, whose caption does not count as a declaration',
           debt_of([('Bank borrowings', 'ex:BankBorrowings', '100'), ('Pension liability', 'ex:Pension', '200'),
                    ('Non-current liabilities', 'us-gaap:LiabilitiesNoncurrent', '301')], '300'),
           (['debt', 'other', 'subtotal'], 100_000.0, []))
    expect('ALV: a "Total" row off its parts by rounding sums them, and raises nothing',
           debt_of([('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '1,688'),
                    ('Pension liability', 'us-gaap:DefinedBenefitPensionPlanLiabilitiesNoncurrent', '180'),
                    ('Operating lease liabilities - non-current', 'us-gaap:OperatingLeaseLiabilityNoncurrent', '110'),
                    ('Other non-current liabilities', 'us-gaap:OtherLiabilitiesNoncurrent', '122'),
                    ('Total non-current liabilities', 'us-gaap:LiabilitiesNoncurrent', '2,099', 'u')], '2,100', mil),
           (['debt', 'other', 'operating_lease', 'other', 'subtotal'], 1_688_000_000.0, []))
    expect('a "Total" debt row that equals no run of rows above it is the only place its amount is: counted',
           debt_of([('Accounts payable', 'us-gaap:AccountsPayableCurrent', '100'),
                    ('Total long-term debt', 'ex:LongTermDebtTotal', '500')], '600'),
           (['other', 'debt'], 500_000.0, ['"Total long-term debt" is captioned as a']))
    # RVTY 10-Q, 2026-07-05 (R5.htm, $ in Thousands), assets as filed: SEC's total style on a row nothing above adds up to
    # is not a subtotal — its property stays in the sum and the sheet reconciles.
    rv_ln, _, rv_tot, rv_ch = read([('Current assets:', 'us-gaap:AssetsCurrentAbstract', None),
                                    ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '$ 1,022,943'),
                                    ('Accounts receivable, net', 'us-gaap:AccountsReceivableNetCurrent', '709,175'),
                                    ('Inventories, net', 'us-gaap:InventoryNet', '378,502'),
                                    ('Other current assets', 'us-gaap:OtherAssetsCurrent', '187,101'),
                                    ('Total current assets', 'us-gaap:AssetsCurrent', '2,297,721', 'u'),
                                    ('Property, plant and equipment, net:', 'us-gaap:PropertyPlantAndEquipmentAbstract', None),
                                    ('Property, plant and equipment, net', 'us-gaap:PropertyPlantAndEquipmentNet', '456,251', 'u'),
                                    ('Operating Lease, Right-of-Use Asset', 'us-gaap:OperatingLeaseRightOfUseAsset', '150,945'),
                                    ('Intangible assets, net', 'us-gaap:IntangibleAssetsNetExcludingGoodwill', '2,224,001'),
                                    ('Goodwill', 'us-gaap:Goodwill', '6,607,802'),
                                    ('Other assets, net', 'us-gaap:OtherAssetsNoncurrent', '309,114'),
                                    ('Total assets', 'us-gaap:Assets', '12,045,834', 'u')],
                                   'Condensed Consolidated Balance Sheets - USD ($) $ in Thousands')
    expect('RVTY: a styled row that nothing above adds up to stays a line',
           (rv_ln['Property, plant and equipment, net']['class'], rv_tot['total_assets'], rv_ch),
           ('other', 12_045_834_000.0, []))
    # EX-MBR (made up, $ in Thousands; every concept in the fictional ex: namespace; assets condensed to one row): its
    # long-term debt is reported only by member (one row per facility), printed after the last total. Read as "on no
    # side", that debt was missing and the liabilities did not reconcile.
    exk = [('Cash', 'ex:CashAndCashEquivalentsAtCarryingValue', '$ 41,286'),
           ('Total assets', 'ex:Assets', '41,286', 'u'),
           ('Current liabilities:', 'ex:LiabilitiesCurrentAbstract', None),
           ('Accounts payable', 'ex:AccountsPayableCurrent', '3,174'),
           ('Accrued expenses', 'ex:AccruedLiabilitiesCurrent', '2,058'),
           ('Deferred revenue', 'ex:ContractWithCustomerLiabilityCurrent', '1,433'),
           ('Current portion of long-term debt', 'ex:LongTermDebtCurrent', '750'),
           ('Income taxes payable', 'ex:AccruedIncomeTaxesCurrent', '287'),
           ('Total current liabilities', 'ex:LiabilitiesCurrent', '7,702', 'u'),
           ('Non-current liabilities:', 'ex:LiabilitiesNoncurrentAbstract', None),
           ('Deferred revenue, non-current', 'ex:ContractWithCustomerLiabilityNoncurrent', '918'),
           ('Asset retirement obligations', 'ex:AssetRetirementObligationsNoncurrent', '644'),
           ('Other long-term liabilities', 'ex:OtherLiabilitiesNoncurrent', '1,206'),
           ('Total non-current liabilities', 'ex:LiabilitiesNoncurrent', '9,318', 'u'),
           ('Total liabilities', 'ex:Liabilities', '17,020', 'u'),
           ("Stockholders' equity:", 'ex:StockholdersEquityAbstract', None),
           ('Common stock and additional paid-in capital', 'ex:CommonStocksIncludingAdditionalPaidInCapital', '18,940'),
           ('Retained earnings', 'ex:RetainedEarningsAccumulatedDeficit', '5,326'),
           ("Total stockholders' equity", 'ex:StockholdersEquity', '24,266', 'u'),
           ("Total liabilities and stockholders' equity", 'ex:LiabilitiesAndStockholdersEquity', '41,286', 'u'),
           ('Revolving Credit Facility [Member]', None, None, 'h'),
           ('Non-current liabilities:', 'ex:LiabilitiesNoncurrentAbstract', None),
           ('Long-term debt, non-current', 'ex:LongTermDebtNoncurrent', '5,400'),
           ('Equipment Loan [Member]', None, None, 'h'),
           ('Non-current liabilities:', 'ex:LiabilitiesNoncurrentAbstract', None),
           ('Long-term debt, non-current', 'ex:LongTermDebtNoncurrent', '$ 1,150')]
    thou = 'CONDENSED CONSOLIDATED BALANCE SHEETS (Unaudited) - USD ($) $ in Thousands'

    def exk_read(rows):
        _, _, _, ln, _, ch = read_balance_sheet(_page(thou, None, rows))
        return (sums(ln)['debt_side']['debt'],
                [(l['side'], l['class'], l.get('after_last_total', False)) for l in ln if l['caption'] == 'Long-term debt, non-current'],
                [c[:32] for c in ch if 'sum to' in c])
    expect('EX-MBR: member-only rows that close the liabilities are counted on that side — the long-term debt is debt',
           exk_read(exk), (7_300_000.0, [('liability', 'debt', True)] * 2, []))
    expect('...and member rows that do not close it stay off, all of them, and the gap is raised',
           exk_read(exk[:-1]), (750_000.0, [('after', 'other', False)], ['liability rows sum to 10,470,000']))
    # DE 10-Q, 2026-08-02 (R4.htm, $ in Millions), assets and liabilities as filed (equity condensed): after the last
    # total SEC prints the financing receivables by member, a breakdown of "Other assets" and the securitized member's
    # own "Total Assets" ($6,472M), which was read as the statement's — non-liquid assets came out at -216%.
    de = [('ASSETS', 'us-gaap:AssetsAbstract', None),
          ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '$ 8,928'),
          ('Marketable securities', 'us-gaap:MarketableSecurities', '1,350'),
          ('Trade accounts and notes receivable - net', 'us-gaap:AccountsReceivableNet', '7,723'),
          ('Other receivables', 'us-gaap:OtherReceivables', '2,466'),
          ('Equipment on operating leases - net', 'us-gaap:PropertySubjectToOrAvailableForOperatingLeaseNet', '7,400'),
          ('Inventories', 'us-gaap:InventoryNet', '7,811'),
          ('Property and equipment - net', 'ex:PropertyPlantAndEquipmentNet', '8,006'),
          ('Goodwill', 'us-gaap:Goodwill', '4,466'),
          ('Other intangible assets - net', 'us-gaap:FiniteLivedIntangibleAssetsNet', '940'),
          ('Retirement benefits', 'us-gaap:DefinedBenefitPlanAssetsForPlanBenefitsNoncurrent', '3,541'),
          ('Deferred income taxes', 'us-gaap:DeferredIncomeTaxAssetsNet', '2,343'),
          ('Other assets', 'us-gaap:OtherAssets', '3,457'),
          ('Total Assets', 'us-gaap:Assets', '107,607', 'u'),
          ('LIABILITIES', 'us-gaap:LiabilitiesAbstract', None),
          ('Short-term borrowings', 'us-gaap:DebtCurrent', '17,115'),
          ('Short-term securitization borrowings', 'us-gaap:SecuredDebt', '6,095'),
          ('Accounts payable and accrued expenses', 'us-gaap:AccountsPayableAndAccruedLiabilitiesCurrentAndNoncurrent', '13,668'),
          ('Deferred income taxes', 'us-gaap:DeferredIncomeTaxLiabilitiesNet', '411'),
          ('Long-term borrowings', 'ex:LongTermDebtAndFinanceLeasesNoncurrent', '40,626'),
          ('Retirement benefits and other liabilities', 'ex:PensionAndOtherLiabilities', '1,651'),
          ('Total liabilities', 'us-gaap:Liabilities', '79,566', 'u'),
          ("STOCKHOLDERS' EQUITY", 'us-gaap:StockholdersEquityAbstract', None),
          ("Total stockholders' equity", 'us-gaap:StockholdersEquity', '28,041', 'u'),
          ("Total Liabilities and Stockholders' Equity", 'us-gaap:LiabilitiesAndStockholdersEquity', '107,607', 'u'),
          ('Unrestricted', None, None, 'h'),
          ('ASSETS', 'us-gaap:AssetsAbstract', None),
          ('Financing receivables - net', 'ex:NotesReceivableAndNetInvestmentInLeaseNet', '42,860'),
          ('Securitized', None, None, 'h'),
          ('ASSETS', 'us-gaap:AssetsAbstract', None),
          ('Financing receivables - net', 'ex:NotesReceivableAndNetInvestmentInLeaseNet', '$ 6,316'),
          ('Other assets', 'us-gaap:OtherAssets', '$ 156'),
          ('Total Assets', 'us-gaap:Assets', '$ 6,472', 'u')]
    # CR 10-Q, 2026-06-30 (R5.htm, $ in Millions), liabilities as filed (assets and equity condensed): "Short-term
    # borrowings" is printed bare after the last total, under no heading. The earlier engine read $1,087.1M of debt,
    # not $1,098.4M.
    cr_ln, cr_d, _, cr_ch = read([('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '$ 4,030.8'),
                                  ('Total assets', 'us-gaap:Assets', '4,030.8', 'u'),
                                  ('Current liabilities:', 'us-gaap:LiabilitiesCurrentAbstract', None),
                                  ('Accounts payable', 'us-gaap:AccountsPayableCurrent', '185.7'),
                                  ('Accrued liabilities', 'us-gaap:AccruedLiabilitiesCurrent', '324.8'),
                                  ('U.S. and foreign taxes on income', 'us-gaap:AccruedIncomeTaxesCurrent', '5.7'),
                                  ('Total current liabilities', 'us-gaap:LiabilitiesCurrent', '527.5', 'u'),
                                  ('Long-term debt, net', 'us-gaap:LongTermDebtNoncurrent', '1,087.1'),
                                  ('Accrued pension, postretirement benefits and post-employment',
                                   'us-gaap:PensionAndOtherPostretirementDefinedBenefitPlansLiabilitiesNoncurrent', '42.4'),
                                  ('Long-term deferred tax liability', 'us-gaap:DeferredIncomeTaxLiabilitiesNet', '105.8'),
                                  ('Other liabilities', 'us-gaap:OtherLiabilitiesNoncurrent', '88.1'),
                                  ('Total liabilities', 'us-gaap:Liabilities', '1,850.9', 'u'),
                                  ('Equity:', 'us-gaap:StockholdersEquityAbstract', None),
                                  ('Total equity', 'us-gaap:StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest',
                                   '2,179.9', 'u'),
                                  ('Total liabilities and equity', 'us-gaap:LiabilitiesAndStockholdersEquity', '4,030.8', 'u'),
                                  ('Restricted Cash, Current', 'us-gaap:RestrictedCashCurrent', '0.0'),
                                  ('Short-term borrowings', 'us-gaap:ShortTermBorrowings', '$ 11.3')], mil)
    expect('CR: a bare debt row after the last total, placed by its words, is counted when it closes the liabilities',
           ((cr_ln['Short-term borrowings']['side'], cr_ln['Short-term borrowings']['class']), round(cr_d['debt']),
            [c[:24] for c in cr_ch if 'sum to' in c]), (('liability', 'debt'), 1_098_400_000, []))
    _, _, _, de_ln, de_tot, de_ch = read_balance_sheet(_page(mil, None, de))
    expect('DE: a member\'s "Total Assets" after the last total is not the statement\'s; member-only receivables close the '
           'assets; a breakdown of a face row stays off',
           (de_tot['total_assets'], sums(de_ln)['debt_side']['debt'],
            [(l['side'], l['class']) for l in de_ln if l['caption'] == 'Financing receivables - net'],
            [l['side'] for l in de_ln if l['caption'] == 'Other assets'], [c[:24] for c in de_ch if 'sum to' in c]),
           (107_607_000_000.0, 63_836_000_000.0, [('asset', 'review')] * 2, ['asset', 'after'], []))
    # a number in another currency; and one the reader does not know is said, never passed over
    expect('currency signs', [num(x) for x in ('€ 562,130', '€ (56)', '(€ 56)', 'R$ 5', '₫ 7', 'SFr 12', 'kr 1,234.5', '$ 1 [2]', 'Dec. 31, 2026', 'May 31', 'Rs', '12 months')],
           [562130.0, -56.0, -56.0, 5.0, 7.0, 12.0, 1234.5, 1.0, None, None, None, None])
    def owing(rows, tl='600', first='1,000', ta='1,000', assets=()):
        _, _, _, ln, tot_, ch = read_balance_sheet(_page(title, None, [('Cash', 'us-gaap:Cash', first), *assets, ('Total assets', 'us-gaap:Assets', ta)] + rows
                                                   + ([('Total liabilities', 'us-gaap:Liabilities', tl)] if tl else [])))
        return ln, ch
    ln, ch = owing([('Bank borrowings', 'ex:BankBorrowings', '€ 600')], first='€ 1,000')
    expect('a first row in euros is a row, on both sides', ([l['value'] for l in ln], ch), ([1e6, 6e5], []))
    ln, ch = owing([('Bank borrowings', 'ex:BankBorrowings', 'QQ 600')])
    expect('a number the reader does not know raises a check', [c for c in ch if 'not read as a number' in c],
           ['"Bank borrowings" prints "QQ 600", which was not read as a number: it is in no sum; read the page'])
    ln, ch = owing([('Warrant liabilities', 'us-gaap:SettlementTermsFairValueOfShares', '600')])
    expect('the fair value of shares is money', (len(ln), ch), (2, []))
    # "Total Capitalization" after a liabilities-first sheet (PSEG 10-Q 2026-09-30): debt 500 is in it, and is counted once
    block = [('Accounts payable', 'us-gaap:AccountsPayableCurrent', '100'), ('Total Long-Term Debt', 'us-gaap:LongTermDebtNoncurrent', '500'),
             ("Stockholders' equity:", 'us-gaap:StockholdersEquityAbstract', None), ('Common stock', 'us-gaap:CommonStockValue', '400'),
             ("Total Stockholders' Equity", 'us-gaap:StockholdersEquity', '400')]
    for tag_ in ('us-gaap:CapitalizationLongtermDebtAndEquity', 'ex:LongTermDebtAndCommonEquity'):
        for v_, said in (('900', 0), ('950', 1)):
            ln, ch = owing(block + [('Total Capitalization', tag_, v_)], tl=None)
            expect(f'total capitalization is never debt ({tag_}, {v_})', (sums(ln)['debt_side']['debt'], sum('"Total Capitalization" does not equal' in c for c in ch)), (5e5, said))
    ln, ch = owing([('Total liabilities', 'us-gaap:Liabilities', '600')], tl=None, first='600', ta='1,000', assets=[
        ('Inventories', 'us-gaap:InventoryNet', '100'), ('Current assets', 'us-gaap:AssetsCurrent', '720'), ('Plant', 'us-gaap:PropertyPlantAndEquipmentGross', '500'),
        ('Accumulated depreciation and amortization', 'us-gaap:AccumulatedDepreciation', '200')])
    expect('"Current assets" short of a row is no line, and says so; depreciation printed positive is subtracted',
           ([(l['class'], l['value']) for l in ln if l['side'] == 'asset'][2:], [c[:40] for c in ch if 'Current assets' in c or 'asset rows' in c]),
           ([('subtotal', 720e3), ('other', 5e5), ('other', -2e5)], ['"Current assets" does not equal the rows']))
    # rows after the last total that complete a subtotal, on a page with no "Total liabilities"
    def later(v_):
        _, _, _, ln, _, ch = read_balance_sheet(_page(title, None, [('Cash', 'us-gaap:Cash', '1,000'), ('Total assets', 'us-gaap:Assets', '1,000'),
            ('Current liabilities:', 'us-gaap:LiabilitiesCurrentAbstract', None), ('Accrued taxes', 'us-gaap:TaxesPayableCurrent', '100'),
            ('Total current liabilities', 'us-gaap:LiabilitiesCurrent', '400'), ("Stockholders' equity:", 'us-gaap:StockholdersEquityAbstract', None),
            ("Total stockholders' equity", 'us-gaap:StockholdersEquity', '600'), ("Total liabilities and stockholders' equity", 'us-gaap:LiabilitiesAndStockholdersEquity', '1,000'),
            ('Current liabilities:', 'us-gaap:LiabilitiesCurrentAbstract', None), ('Accounts payable', 'us-gaap:AccountsPayableCurrent', v_)]))
        return [l['side'] for l in ln if l['caption'] == 'Accounts payable'], sum('Total current liabilities" does not equal' in c for c in ch)
    expect('rows after the last total complete a subtotal to the digit, and end its doubt; a row that does not stays out', (later('300'), later('290')),
           ((['liability'], 0), (['after'], 1)))
    # rounding: a few units over many rows of a large total, and no more
    expect('rounding room', [rounding_room(*x) for x in ((13, 130169e6, 1e6), (13, 9000.0, 1.0), (3, 1e9, 1e3), (40, 2e4 * 1e3, 1e3))], [3.25e6, 1.0, 1e3, 2e3])
    # Capitalization-first sheets (water utilities). The equity block
    # comes first on the liabilities side; long-term debt and the current liabilities follow its total. Read as equity,
    # WTRG, YORW and two other utilities all printed debt $0 -- a false PASS on any such filer.
    fx = os.environ.get('SEC_SCREEN_FIXTURES') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixtures', 'sec_screen')

    def real(name):
        try:
            with open(os.path.join(fx, name), encoding='utf-8') as fh:
                return read_balance_sheet(fh.read())
        except OSError as e:
            return None, None, None, [], {}, [f'fixture missing: {e}']
    _, _, _, yl, _, ych = real('YORW_10-Q_2026-06-30_R2.htm')
    expect('YORW 10-Q 2026-06-30 (real page): debt = LONG-TERM DEBT 189,364 + current portion 340 + short-term borrowings 0',
           (sums(yl)['debt_side']['debt'], [(l['caption'], l['side'], l['class']) for l in yl if l['class'] == 'debt'], ych),
           (189_704_000.0, [('LONG-TERM DEBT', 'liability', 'debt'), ('Short-term borrowings', 'liability', 'debt'),
                            ('Current portion of long-term debt', 'liability', 'debt')], []))
    _, _, _, wl, _, wch = real('WTRG_10-Q_2026-06-30_R2.htm')
    expect('WTRG 10-Q 2026-06-30 (real page): debt = LTD net 8,421,198 + current portion 42,312 + loans payable 41,000 '
           '+ book overdraft 14,899; the net LTD row is the subtotal of its two parts',
           (sums(wl)['debt_side']['debt'], [l['class'] for l in wl if l['tag'] == 'us-gaap:LongTermDebtNoncurrent'], wch),
           (8_519_409_000.0, ['subtotal'], []))
    cap_head = [('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '1,000'),
                ('Total assets', 'us-gaap:Assets', '1,000'),
                ('CAPITALIZATION AND LIABILITIES', 'ex:CapitalizationAndLiabilitiesAbstract', None),
                ("Stockholders' equity:", 'us-gaap:StockholdersEquityAbstract', None),
                ('Common stock', 'us-gaap:CommonStockValue', '300'),
                ('Retained earnings', 'us-gaap:RetainedEarningsAccumulatedDeficit', '100')]
    cap_tail = [('Current liabilities:', 'us-gaap:LiabilitiesCurrentAbstract', None),
                ('Notes payable to bank', 'ex:BankNotes', '50'),
                ('Accounts payable', 'us-gaap:AccountsPayableCurrent', '100'),
                ('Total current liabilities', 'us-gaap:LiabilitiesCurrent', '150'),
                ('Total capitalization and liabilities', 'us-gaap:LiabilitiesAndStockholdersEquity', '1,000')]
    _, _, _, ca, _, cach = read_balance_sheet(_page(title, None, cap_head + [
        ("Total common stockholders' equity", 'ex:CommonEquityTotal', '400'),
        ('First mortgage bonds', 'ex:FirstMortgageBonds', '450'),
        ('Total capitalization', 'ex:CapitalizationTotal', '850')] + cap_tail))
    expect('capitalization sheet, filer tags only: the equity total (by caption) closes the block; bonds and bank notes '
           'after it are debt; "Total capitalization" adds up from equity + debt',
           (sums(ca)['debt_side']['debt'], [l['class'] for l in ca if l['caption'] == 'Total capitalization'], cach),
           (500_000.0, ['subtotal'], []))
    _, _, _, cb, _, cbch = read_balance_sheet(_page(title, None, cap_head + [
        ('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '450'),
        ('Total capitalization', 'ex:CapitalizationTotal', '850')] + cap_tail))
    expect('capitalization sheet with no equity subtotal: a debt concept inside the equity block is still debt',
           (sums(cb)['debt_side']['debt'], [(l['side'], l['class']) for l in cb if l['caption'] == 'Long-term debt']),
           (500_000.0, [('liability', 'debt')]))
    # CCI 10-Q 2026-06-30: a blank first column mislabelled "Dec. 31, 2026"; the statement is in the second.
    _, _, _, cl, ctot, cch = real('CCI_10-Q_2026-06-30_R2.htm')
    expect('CCI (real page): a nearly blank first column is not the value column; debt = current maturities 2,260 + '
           'long-term obligations 15,979 ($M), total assets 21,512, and the column switch is said',
           (sums(cl)['debt_side']['debt'], ctot.get('total_assets'), any('nearly blank' in c for c in cch),
            any(c.startswith(DEBT_ZERO) for c in cch)), (18_239_000_000.0, 21_512_000_000.0, True, False))
    _, _, _, zl, _, zch = read_balance_sheet(_page(title, None, [
        ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '1,000'),
        ('Long-term debt', 'us-gaap:LongTermDebtNoncurrent', '500'),
        ('Accounts payable', 'us-gaap:AccountsPayableCurrent', '100')]))
    expect('debt $0 while a debt-concept row has a value (an unsplit sheet: no Total assets) fails loudly, naming it',
           (sums(zl)['debt_side']['debt'], [c[:len(DEBT_ZERO)] for c in zch if c.startswith(DEBT_ZERO)],
            any('LongTermDebtNoncurrent' in c for c in zch if c.startswith(DEBT_ZERO))), (0, [DEBT_ZERO], True))
    _, _, _, rl, _, rch = read_balance_sheet(_page(two_title, two_head, [
        ('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', ['1,000', '400']),
        ('Total assets', 'us-gaap:Assets', ['1,000', '1,000']),
        ('Term loan', 'us-gaap:LongTermDebtNoncurrent', [' ', '600']),
        ('Accounts payable', 'us-gaap:AccountsPayableCurrent', ['100', '100']),
        ('Total liabilities', 'us-gaap:Liabilities', ['100', '700'])]))
    expect('a debt-free filer that repaid its loan (a value only in the prior column) raises no alarm',
           (sums(rl)['debt_side']['debt'], [c for c in rch if c.startswith(DEBT_ZERO)]), (0, []))
    expect('text() keeps "< 30 %" and the words after a raw "<" (the old tag pattern ate them to the next ">")',
           text('<td>Debt <b>< 30 %</b> of cap, see <a href="x">note</a> > 5</td>'), 'Debt < 30 % of cap, see note > 5')
    # fact_inputs, on an invented instance as served: a quarter beside the year to date, a segment, a rounded second tagging
    END, SEG = '2026-06-30', '<segment><xbrldi:explicitMember dimension="ex:A">ex:M</xbrldi:explicitMember></segment>'

    def served(table):
        body, k = [], 0
        for tag, rows in table.items():
            tax, tag = tag if isinstance(tag, tuple) else ('us-gaap', tag)
            for start, end, val, *more in rows:
                k += 1
                seg, dec = SEG if 'segment' in more else '', next((m for m in more if isinstance(m, int)), -3)
                per = f'<startDate>{start}</startDate><endDate>{end}</endDate>' if start else f'<instant>{end}</instant>'
                body.append(f'<context id="c-{k}"><entity><identifier scheme="s">1</identifier>{seg}</entity><period>{per}</period></context>'
                            f'<{tax}:{tag} contextRef="c-{k}" decimals="{dec}" id="f-{k}"\n unitRef="usd">{val}</{tax}:{tag}>')
        xml = ('<?xml version="1.0" encoding="utf-8"?><xbrl xmlns="http://www.xbrl.org/2003/instance" xmlns:us-gaap="http://fasb.org/us-gaap/2026" '
               'xmlns:ifrs-full="https://xbrl.ifrs.org/taxonomy/2025-03-27/ifrs-full" xmlns:xbrldi="http://xbrl.org/2006/xbrldi" '
               'xmlns:iso4217="http://www.xbrl.org/2003/iso4217"><unit id="usd"><measure>iso4217:USD</measure></unit>' + ''.join(body) + '</xbrl>')
        return lambda url, ua, tries=4: xml if url.endswith('_htm.xml') else json.dumps({'directory': {'item': [
            {'name': n} for n in ('ex-20260630_htm.xml', 'ex-20260630_lab.xml', 'FilingSummary.xml')]}})

    def inputs(table, form='10-Q', lines=(), income=()):
        global get
        was, get = get, served(table)
        try:
            return fact_inputs(form, instance(1, '0000000000-26-000001', 'ua'), END, 'USD', list(lines), list(income))
        finally:
            get = was
    short = lambda o: {k: v.get('value', str(v.get('na')).split(':')[0]) for k, v in o.items()}
    SE, SX, MI = FACT_TAGS['us-gaap'][:3]
    both = inputs({SE: [(None, END, 480, 'segment'), (None, END, 500), (None, '2025-12-31', 490), (None, END, 1000, -6)], SX: [(None, END, 520)], MI: [(None, END, 20)],
                   'InterestExpense': [('2026-04-01', END, 6), ('2026-01-01', END, 12), ('2025-01-01', '2025-06-30', 9), ('2019-01-01', END, 70)]})
    expect('--facts: both equities from their own tags, interest expense for the year to date; a segment, an older date, a rounded '
           'second tagging and a figure since the start are not read', short(both), {'book_equity': 500, 'book_equity_total': 520, 'exp_interest': 12})
    p = both['exp_interest']['parts'][0][1]
    expect('--facts: each fact names its tag, its period and its record word for word', (p['tag'], p['start'], p['end'], p['quote']),
           ('us-gaap:InterestExpense', '2026-01-01', END, '<us-gaap:InterestExpense contextRef="c-8" decimals="-3" id="f-8" unitRef="usd">12</us-gaap:InterestExpense>'))
    expect('--facts: one equity tagged beside an outside interest: the other is worked out from the two',
           (short(inputs({SE: [(None, END, 500)], MI: [(None, END, 20)]})), short(inputs({SX: [(None, END, 520)], MI: [(None, END, 20)]}))),
           ({'book_equity': 500, 'book_equity_total': 520, 'exp_interest': 'N/A·NOTFOUND'},) * 2)
    expect('--facts: no outside interest tagged or named: one figure is both, and it says so',
           [(v['value'], bool(v.get('note'))) for k, v in inputs({SE: [(None, END, -40)]}).items() if k != 'exp_interest'], [(-40, False), (-40, True)])
    expect('--facts: a balance-sheet row names an outside interest nobody tagged: that equity is a row to read, never a guess',
           short(inputs({SE: [(None, END, 500)]}, lines=[{'caption': 'Non-controlling interests in the partnership', 'value': 20.0}])),
           {'book_equity': 500, 'book_equity_total': 'N/A·REVIEW', 'exp_interest': 'N/A·NOTFOUND'})
    expect('--facts: a filing that tags none of them, or only a net interest figure, reads N/A', (short(inputs({})),
           short(inputs({'InterestIncomeExpenseNet': [('2026-01-01', END, -8)]}))['exp_interest']),
           (dict.fromkeys(FACT_INPUTS, 'N/A·NOTFOUND'), 'N/A·NOTFOUND'))
    expect('--facts: interest expense split in operating and other is added; split over two periods it is a row to read',
           [short(inputs({'InterestExpenseNonoperating': [('2026-01-01', END, 7)], 'InterestExpenseOperating': [(s, END, 5)]}))['exp_interest']
            for s in ('2026-01-01', '2026-04-01')], [12, 'N/A·REVIEW'])
    ifrs = {('ifrs-full', 'EquityAttributableToOwnersOfParent'): [(None, END, 500)], ('ifrs-full', 'Equity'): [(None, END, 520)],
            ('ifrs-full', 'InterestExpense'): [('2025-07-01', END, 30)]}
    expect('--facts: a 20-F under IFRS is read from the IFRS tags; a 10-Q is not', (short(inputs(ifrs, '20-F')), short(inputs(ifrs))['book_equity']),
           ({'book_equity': 500, 'book_equity_total': 520, 'exp_interest': 30}, 'N/A·NOTFOUND'))
    try:
        inputs({SE: [(None, END, 500), (None, END, 501)]})
        expect('--facts: two values for one date in one filing are refused', 'read', 'refused')
    except ValueError:
        expect('--facts: two values for one date in one filing are refused', 'refused', 'refused')
    expect('--facts: a gross tag the income statement prints as "net" is a row to read',
           [short(inputs({'InterestExpense': [('2026-01-01', END, 7)]}, income=[{'caption': c, 'tag': 'us-gaap:InterestExpense', 'class': k}]))['exp_interest']
            for c, k in (('Interest expense, net', 'interest_net'), ('Interest expense', 'interest_expense'))], ['N/A·REVIEW', 7])
    def noted(table):
        global get
        was, get = get, served(table)
        try:
            z = income_facts(instance(1, '0000000000-26-000001', 'ua'), END, 'USD')
            return [(f['tag'].split(':')[1], f['value'], f['start']) for f in z['interest']], [f['value'] for f in z['revenue']]
        finally:
            get = was
    # EX-SLR (made up): a loan of 40 on the sheet and what else the data file knows. Every figure in whole dollars; the room is a thousandth of 400
    loan40 = [L('Term loan', 40.0, 'debt', 'us-gaap:LongTermDebtNoncurrent')]
    names = lambda *f: [bool(names_loan(x)) for x in f]
    expect('a tag names the balance of a loan by its own words', names('NotesPayableCurrent', 'SecuredLongTermDebt', 'LongTermDebtNetOfDebtIssuanceCosts', 'ConvertibleNotesPayable', 'LineOfCredit', 'DueToRelatedPartiesCurrent',
           'LiabilityRelatedToSaleOfFutureRoyalties'), [True] * 7)
    expect('...and money lent, what may be drawn, a worth, a cost, a movement, a total with equity or everything else is no loan of its own', names('NotesReceivableNet', 'LineOfCreditFacilityMaximumBorrowingCapacity',
           'LineOfCreditFacilityRemainingBorrowingCapacity', 'LongTermDebtFairValue', 'DebtInstrumentFaceAmount', 'UnamortizedDebtIssuanceExpense', 'DebtIssuanceCostsNet', 'RepaymentsOfDebtMaturitiesRepaymentsOfPrincipal', 'CapitalizationLongtermDebtAndEquity',
           'LiabilitiesOtherThanLongtermDebtNoncurrent', 'DebtSecuritiesAvailableForSale', 'FinanceLeaseLiability'), [False] * 12)
    for w, tag in NEVER_OWED.items():
        n = words(tag).lower()
        expect(f'...{tag} is no loan, by the word {w} alone', (bool(LOAN.search(n)), bool(NO_LOAN.search(n)), [x for x in NEVER_OWED if re.search(x, n)], names_loan(tag)), (True, False, [w], False))
    expect('...a loan under a rarer name is one', names('MediumTermNotes', 'MediumtermNotesNoncurrent', 'MediumtermNotesCurrent', 'BorrowedFunds', 'OtherSecuredFinancings', 'SurplusNotes', 'SecuredDebtRepurchaseAgreements'), [True] * 7)
    expect('...a number of years is no loan', names('DebtInstrumentTerm', 'LongTermDebtTerm'), [False] * 2)
    rest = lambda rows, **f: [(l['value'], l['class'], l['left_of']['less']) for l in notes_loan(rows, f, {}, 400.0)]
    expect('a loan the notes alone carry is a row to read, whole; one no larger than the debt found may be a part of it', (rest(loan40, NotesPayableCurrent=100.0), rest(loan40, NotesPayableCurrent=40.0)), ([(100.0, 'review', [])], []))
    expect('...the same debt before its costs, and the tag of the whole debt, count by the difference', (rest(loan40, NotesPayable=48.0), rest(loan40, DebtInstrumentCarryingAmount=100.0)), ([(8.0, 'review', [0])], [(60.0, 'review', [0])]))
    seen_ = loan40 + [L('Notes and other', 90.0, 'review')]
    expect('...what a row still to read may hold is not counted twice', rest(seen_, NotesPayableCurrent=100.0), [(10.0, 'review', [1])])
    expect('...a leftover under a thousandth of the assets is rounding', rest(loan40, NotesPayable=40.9), [])

    def costs(table, rows=loan40, facts=None, cost=None):
        global get
        was, get = get, served(table)
        try:
            i = instance(1, '0000000000-26-000001', 'ua')
        finally:
            get = was
        return [(round(l['value'], 2), l['tag'].split(':')[1], l['left_of']['times']) for l in unexplained_cost(rows, i, facts or {}, END, 'USD', 400.0, cost)]
    Q, NETTED = '2026-04-01', 'InterestIncomeExpenseNonoperatingNet'
    expect('interest the debt found does not explain is principal to read about, gross or net; a net income is none', [costs(x) for x in ({'InterestExpense': [(Q, END, 2)]}, {NETTED: [(Q, END, -2)]}, {NETTED: [(Q, END, 2)]}, {})],
           [[(120.0, 'InterestExpense', 80.0)], [(120.0, NETTED, -80.0)], [], []])
    expect('...the newest quarter speaks, not the year to date, a segment or an older quarter', costs({'InterestExpense': [('2026-01-01', END, 90), (Q, END, 2), (Q, END, 50, 'segment'), ('2026-01-01', '2026-03-31', 60)]}), [(120.0, 'InterestExpense', 80.0)])
    expect('...with no debt found it is mostly a fee, taken at one percent; rows still to read may carry it', (costs({'InterestExpense': [(Q, END, 2)]}, []), costs({'InterestExpense': [(Q, END, 2)]}, loan40 + [L('Other debt', 120.0, 'review')])),
           ([(800.0, 'InterestExpense', 400.0)], []))
    rate_ = lambda v, day=END: {'InterestExpense': [(Q, END, 2)], 'DebtInstrumentInterestRateStatedPercentage': [(None, day, v, 'segment')]}
    expect("...nothing is left where the filing's own loans explain it: the loan is the debt found and its dearest rate and a point reach the cost", [costs(rate_(v, d), facts=f) for v, d, f in (('0.195', END, {'LongTermDebt': 40.0}),
           ('0.10', END, {'LongTermDebt': 40.0}), ('0.195', END, {'NotesPayable': 9.0}), ('0.195', '2024-12-31', {'LongTermDebt': 40.0}))], [[], *[[(120.0, 'InterestExpense', 80.0)]] * 3])
    inc_ = lambda cap, v, cls='interest_net', col='3 Months Ended Jun. 30, 2026': printed_cost({'columns': [col], 'scale': 1.0, 'lines': [{'caption': cap, 'tag': 'ex:Charges', 'class': cls, 'values': [v], 'printed': f'{cap} {v}'}]}, 'u')
    expect("...a tag of the company's own: the printed row, a cost whatever its sign; an income, or a period nobody can read, is none", [x and (x[0], x[2]) for x in (inc_('Interest expense, net', -2.0), inc_('Interest and other financial charges', 2.0),
           inc_('Interest income (expense), net', -2.0), inc_('Interest expense, net', -2.0, col='x'))], [(8.0, -4.0), (8.0, 4.0), None, None])
    expect('...and it becomes the same row to read', costs({}, cost=inc_('Interest expense, net', -2.0)), [(120.0, 'Charges', -80.0)])
    Y, TWO = '2025-07-01', [('2025-07-01', END, 6), ('2025-07-01', END, 7)]
    expect('interest income the filing tags: the year, not a quarter, a segment or an older year; revenue beside it',
           noted({'InvestmentIncomeInterest': [(Y, END, 60), ('2026-04-01', END, 15), (Y, END, 90, 'segment'), ('2024-07-01', '2025-06-30', 80)], 'Revenues': [(Y, END, 1000)]}),
           ([('InvestmentIncomeInterest', 60, Y)], [1000]))
    expect('net interest, interest with dividends, a figure below zero, and a tag with two values are not interest income',
           noted({'InterestIncomeExpenseNet': [(Y, END, 60)], 'InvestmentIncomeInterestAndDividend': [(Y, END, 60)], 'InterestIncomeOther': [(Y, END, -5)],
                  'InvestmentIncomeInterest': TWO, 'Revenues': TWO}), ([], []))
    # EX-LSE (made up): a lease the filing tags and the statement does not print. Its source is the element, word for word
    real_get = get
    try:
        globals()['get'] = served({'FinanceLeaseLiability': [(None, '2025-12-31', 4000000), (None, END, 5000000), (None, END, 3000000, 'segment')]})
        inst = instance(1, '0000000000-26-000001', 'ua')
        hl = hidden_finance_leases(orcl, *finance_lease_facts(inst, END, 'USD'))
        expect('a lease from XBRL carries the filing that has it and its element verbatim', [(l['value'], l['source']) for l in hl], [(5e6, {
            'url': 'https://www.sec.gov/Archives/edgar/data/1/000000000026000001/ex-20260630_htm.xml', 'quote': '<us-gaap:FinanceLeaseLiability '
            'contextRef="c-2" decimals="-3" id="f-2" unitRef="usd">5000000</us-gaap:FinanceLeaseLiability>'})])
        globals()['get'] = served({'OtherLongTermDebt': [(None, END, 7000000), (None, END, 9000000)], 'LongTermDebt': [(None, END, 5000000)]})
        v, src = sheet_facts(instance(1, '0000000000-26-000001', 'ua'), ('OtherLongTermDebt', 'LongTermDebt', 'ShortTermBorrowings'), END, 'USD')
        expect('two values for one balance: the larger is read, with its own record', (v, '>9000000<' in src['OtherLongTermDebt']['quote']), ({'OtherLongTermDebt': 9e6, 'LongTermDebt': 5e6}, True))
        ptr = f'<us-gaap:FinanceLeaseLiabilityNoncurrent{PLACE} contextRef="c-1">http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent</us-gaap:FinanceLeaseLiabilityNoncurrent{PLACE}>'
        was = get
        globals()['get'] = lambda url, ua, tries=4: was(url, ua).replace('</xbrl>', ptr + '</xbrl>')
        # EX-INS (made up): life insurance tagged, no row for it. The balance itself; else the concept service; else no amount
        real, asked = globals()['get'], []
        flow = {'LifeInsuranceCorporateOrBankOwnedChangeInValue': [('2026-01-01', END, 360000)]}

        def life(table, concept, rows=()):
            asked.clear()
            globals()['get'] = served(table)
            i = instance(1, '0000000000-26-000001', 'ua')

            def service(url, ua, tries=4):
                asked.append(url.rsplit('/', 1)[-1])
                x = concept.get(asked[-1][:-5])
                if x is None or isinstance(x, int):
                    raise urllib.error.HTTPError(url, x or 404, 'x', None, None)
                return '{"units":{"USD":[' + ','.join(f'{{"end":"{e}","val":{v},"accn":"a","form":"10-K","filed":"2026-03-01"}}' for e, v in x) + ']}}'
            globals()['get'] = service
            got, none = life_insurance(1, list(rows), i, END, 'USD', 'ua')
            return [(l['value'], l['class'], l['side'], l.get('as_of')) for l in got], none, len(asked)
        C, A = LIFE_TAGS[:2]
        expect('life insurance: the balance in this filing, no request', life({C: [(None, END, 22000000)]}, {}), ([(22e6, 'review', 'asset', None)], False, 0))
        expect('...only a flow is tagged: the newest amount of the year before, one request, its own date',
               life(flow, {C: [('2024-12-31', 21000000), ('2025-12-31', 22000000), ('2026-12-31', 9)]}), ([(22e6, 'review', 'asset', '2025-12-31')], False, 1))
        expect('...the first tag never used: the second', life(flow, {A: [('2025-12-31', 5000000)]}), ([(5e6, 'review', 'asset', '2025-12-31')], False, 2))
        expect('...no amount, one older than a year, or no answer: said, never a zero',
               [life(flow, c)[:2] for c in ({}, {C: [('2024-12-31', 21000000)]}, {C: 503})], [([], True)] * 3)
        expect('...a row that shows it, or no such tag: nothing is asked', (life(flow, {}, [L('Cash surrender value of life insurance', 5.0, 'review')]),
               life({'LongTermDebt': [(None, END, 5)]}, {})), (([], False, 0),) * 2)
        # EX-PRF (made up): the count is the company's or the class's, the amount per share the class's
        for seg in ('segment', None):
            globals()['get'] = served({'PreferredStockSharesOutstanding': [(None, END, 2000, *([seg] if seg else [])), (None, '2025-12-31', 9000)],
                                       'PreferredStockLiquidationPreference': [(None, END, '25000.5', 'segment')]})
            pr = preferred_by_share(instance(1, '0000000000-26-000001', 'ua'), END)
            expect(f'preferred: the count ({seg or "company"}) and the amount per share are paired, each with its record', [[(f['value'], f"{f['value']:g}" in f['quote']) for f in x] for x in pr],
                   [[(2000, True), (25000.5, True)]])
        globals()['get'] = real
        expect("the filer's list of the rows that hold a lease is read", instance(1, '0000000000-26-000001', 'ua')['places'],
               {('FinanceLeaseLiabilityNoncurrent', END): ['OtherLiabilitiesNoncurrent']})
        # EX-WIR (made up): the whole of screen(), so that each of these readings is not only right by itself but is called, once
        Y = 'CONSOLIDATED BALANCE SHEETS - USD ($) $ in Thousands'
        sheet = _page(Y, None, [('Cash and cash equivalents', 'us-gaap:CashAndCashEquivalentsAtCarryingValue', '100'), ('Other assets', 'us-gaap:OtherAssetsNoncurrent', '900'),
            ('Total assets', 'us-gaap:Assets', '1,000'), ('Accounts payable', 'us-gaap:AccountsPayableCurrent', '80'), ('Lease liabilities', 'ex:LeaseLiabilitiesNoncurrent', '70'),
            ('Total liabilities', 'us-gaap:Liabilities', '150'), ("Stockholders' equity:", 'us-gaap:StockholdersEquityAbstract', None), ('Preferred stock', 'us-gaap:PreferredStockValue', '47'),
            ("Total stockholders' equity", 'us-gaap:StockholdersEquity', '850'), ("Total liabilities and stockholders' equity", 'us-gaap:LiabilitiesAndStockholdersEquity', '1,000')])

        def filing(rent, concept):
            facts = served({'FinanceLeaseLiabilityNoncurrent': [(None, END, 20000)], 'OperatingLeaseLiabilityNoncurrent': [(None, END, rent)],
                            'PreferredStockSharesOutstanding': [(None, END, 2)], 'PreferredStockLiquidationPreference': [(None, END, 25000, 'segment')], **flow})

            def f(url, ua, tries=4):
                if 'submissions' in url:
                    return json.dumps({'name': 'EX', 'filings': {'recent': {'form': ['10-Q'], 'accessionNumber': ['0-26-1'], 'filingDate': ['2026-08-01'], 'reportDate': [END]}}})
                if 'companyconcept' in url:
                    return '{"units":{"USD":[' + concept + ']}}'
                if url.endswith('FilingSummary.xml'):
                    return ('<FilingSummary><MyReports><Report><ShortName>CONSOLIDATED BALANCE SHEETS</ShortName><LongName>2 - Statement - CONSOLIDATED BALANCE SHEETS</LongName>'
                            '<MenuCategory>Statements</MenuCategory><HtmlFileName>R2.htm</HtmlFileName></Report></MyReports></FilingSummary>')
                return sheet if url.endswith('R2.htm') else facts(url, ua)
            globals()['get'] = f
            r = screen('EX-WIR', 1, 'ua')
            return ([(l['class'], l['value']) for l in r['lines'] if l['class'] not in ('other', 'subtotal')],
                    [any(c.startswith(x) for c in r['checks']) for x in ('a lease row was taken whole', 'life insurance is tagged')])
        cash, pref = ('interest_bearing', 1e5), ('hybrid', 5e4)
        expect('a whole filing: the lease row split, preferred at what is owed, life insurance from the year before',
               filing(50000, '{"end":"2025-12-31","val":22000,"filed":"2026-03-01"}'),
               ([cash, ('finance_lease', 2e4), ('operating_lease', 5e4), pref, ('review', 22e3)], [False, False]))
        expect('...tags that do not split the row, and no amount for the insurance: both are said', filing(40000, ''), ([cash, ('lease', 7e4), pref], [True, True]))
        # EX-SLR again, the whole of screen(): the loan and the interest are asked for, each once, last of all, and the debt side counts them as rows to read
        def slr(table, *income):
            facts = served(table)
            sheet_ = _page('CONSOLIDATED BALANCE SHEETS - USD ($)', None, [('Cash', 'us-gaap:Cash', '400'), ('Total assets', 'us-gaap:Assets', '400'), ('Accrued liabilities', 'us-gaap:AccruedLiabilitiesCurrent', '150'),
                           ('Term loan', 'us-gaap:LongTermDebtNoncurrent', '40'), ('Total liabilities', 'us-gaap:Liabilities', '190'), ("Total stockholders' equity", 'us-gaap:StockholdersEquity', '210'),
                           ("Total liabilities and stockholders' equity", 'us-gaap:LiabilitiesAndStockholdersEquity', '400')])
            rep = lambda name, file: f'<Report><ShortName>{name}</ShortName><LongName>x</LongName><MenuCategory>Statements</MenuCategory><HtmlFileName>{file}</HtmlFileName></Report>'

            def f(url, ua, tries=4):
                if 'submissions' in url:
                    return json.dumps({'name': 'EX', 'filings': {'recent': {'form': ['10-Q'], 'accessionNumber': ['0-26-1'], 'filingDate': ['2026-08-01'], 'reportDate': [END]}}})
                if url.endswith('FilingSummary.xml'):
                    return '<FilingSummary><MyReports>' + rep('CONSOLIDATED BALANCE SHEETS', 'R2.htm') + rep('CONSOLIDATED STATEMENTS OF OPERATIONS', 'R4.htm') + '</MyReports></FilingSummary>'
                if url.endswith('R4.htm'):
                    return _page('CONSOLIDATED STATEMENTS OF OPERATIONS - USD ($)', ([('3 Months Ended', 1)], ['Jun. 30, 2026']), [('Revenues', 'us-gaap:Revenues', '100'), *income])
                return sheet_ if url.endswith('R2.htm') else facts(url, ua)
            globals()['get'] = f
            r = screen('EX-SLR', 1, 'ua')
            return [round(l['value']) for l in r['lines'] if l.get('left_of')], round(r['debt_side']['debt']), round(r['debt_side']['review'])
        net_ = ('Interest expense, net', 'ex:NetInterest', '(2)')
        expect('a whole filing: a loan of the notes, a cost of interest, both, one only the page prints, and a clean one',
               [slr({'NotesPayableCurrent': [(None, END, 100)]}), slr({NETTED: [(Q, END, -2)]}), slr({'NotesPayableCurrent': [(None, END, 100)], NETTED: [(Q, END, -2)]}), slr({}, net_), slr({NETTED: [(Q, END, 2)], 'LongTermDebtFairValue': [(None, END, 300)]})],
               [([100], 40, 100), ([120], 40, 120), ([100, 20], 40, 120), ([120], 40, 120), ([], 40, 0)])
        globals()['get'] = real_get
        for code in (403, 429):                               # a refusal: one request, and no handler of `Exception` lets the next one go
            asks, real_open = [], urllib.request.urlopen

            def refused(req, timeout=0):
                asks.append(1)
                raise urllib.error.HTTPError(req.full_url, code, 'x', None, None)
            urllib.request.urlopen = refused
            try:
                try:
                    get('https://www.sec.gov/x', 'ua')
                    end = 'read'
                except Exception:
                    end = 'swallowed'
                except SecRefused:
                    end = 'stopped'
            finally:
                urllib.request.urlopen = real_open
            expect(f'a {code} stops the run after one request', (end, len(asks)), ('stopped', 1))
        page = lambda t: urllib.error.HTTPError('u', 403, 'x', None, io.BytesIO(gzip.compress(f'<title>SEC.gov | {t}</title>'.encode())))
        expect("a refusal says what the SEC's page says", [why_refused(page(t))[:26] for t in ('Request Rate Threshold Exceeded', 'Your Request Originates from an Undeclared Automated Tool', 'x')],
               ['too many requests from thi', 'it did not accept the cont', 'User-Agent rejected or rat'])
        expect('a filing that tags no lease has none to add', hidden_finance_leases(orcl, *finance_lease_facts(dict(inst, facts={}), END, 'USD')), [])
        for what, reply in (('names no instance', '{"directory":{"item":[{"name":"ex.htm"}]}}'), ('is refused', None)):
            def fake(url, ua, tries=4):
                if reply is None:
                    raise urllib.error.HTTPError(url, 404, 'x', None, None)
                return reply
            globals()['get'] = fake
            try:
                got = instance(1, '0000000000-26-000001', 'ua') and 'read'
            except (ValueError, urllib.error.HTTPError):
                got = 'raised'
            expect(f'a filing index that {what} raises, never reads as no lease', got, 'raised')
    finally:
        globals()['get'] = real_get
    for typed in ('aaa.b:12.34', 'AAA-B=12.34'):
        expect(f'--price {typed}', kv([typed], '--price'), {'AAA-B': 12.34})
    print(f'selftest: {ok}/{ok + bad}')
    return 0 if not bad else 1


# ---------------------------------------------------------------------------------------------------- main
def kv(pairs, name):
    out = {}
    for p in pairs:
        k, _, v = p.replace('=', ':', 1).partition(':')   # TICKER=NUMBER is read too; Claude Code can stop a command with name=value in it
        try:
            out[k.strip().upper().replace('.', '-')] = float(v)
        except ValueError:
            sys.exit(f'{name} wants TICKER:NUMBER, got {p!r}')
    return out


def main():
    ap = argparse.ArgumentParser(description='Every balance-sheet line from SEC EDGAR, classified for the screen. '
                                             'Read the module docstring for the classes and the rules.')
    ap.add_argument('tickers', nargs='*', help='US-listed tickers (SEC ticker map; class shares as BRK-B)')
    ap.add_argument('--price', action='append', default=[], metavar='TICKER:PX',
                    help="the run's own cited quote; market value = price × cover-page shares")
    ap.add_argument('--market-value', action='append', default=[], metavar='TICKER:VALUE',
                    help='any denominator your standard names (e.g. a trailing average), in the statement currency')
    ap.add_argument('--annual', action='store_true',
                    help='read the latest audited annual report (10-K, 20-F, 40-F), never a 10-Q: for a standard that reads audited accounts')
    ap.add_argument('--out-dir', help='write DIR/<TICKER>.json per ticker instead of one document on stdout')
    ap.add_argument('--facts', action='store_true', help='also read ' + ', '.join(FACT_INPUTS) + " from the filing's XBRL facts "
                    '(two more requests a ticker): the inputs of a set that divides by book equity or counts interest expense')
    ap.add_argument('--selftest', action='store_true', help='check the parser and classes on fixed pages; no network')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.tickers:
        ap.print_usage(sys.stderr)
        return 2
    ua = user_agent()
    prices, mvs = kv(a.price, '--price'), kv(a.market_value, '--market-value')
    try:
        cik = {v['ticker'].upper(): int(v['cik_str'])
               for v in json.loads(get('https://www.sec.gov/files/company_tickers.json', ua)).values()}
    except (SecRefused, OSError) as e:                         # nothing was read: no file, and never "no filing"
        print(f'STOPPED: {e if isinstance(e, SecRefused) else f"the SEC did not answer ({e})"}. Nothing was read.', file=sys.stderr)
        return 3
    results, stop = {}, None
    for raw in a.tickers:
        tk = raw.strip().upper().replace('.', '-')
        try:
            results[tk] = (screen(tk, cik[tk], ua, prices.get(tk), mvs.get(tk), a.facts, a.annual) if tk in cik
                           else {'ticker': tk, 'error': 'not in the SEC ticker map (not an SEC registrant?)'})
        except SecRefused as e:                                # what was read is written; the rest have no file
            stop = str(e)
            break
        except Exception as e:                                 # one bad filing must not lose the others
            results[tk] = {'ticker': tk, 'error': f'{type(e).__name__}: {e}'[:300]}
            if isinstance(e, OSError) and getattr(e, 'code', None) != 404:      # no answer is not "no filing": screen_to_evidence.py types it
                results[tk]['unread'] = True
        print(summary(results[tk]), file=sys.stderr)
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    if a.out_dir:
        os.makedirs(a.out_dir, exist_ok=True)
        for tk, r in results.items():
            p = os.path.join(a.out_dir, f'{tk}.json')
            with open(p, 'w') as fh:
                json.dump({'generated': stamp, **r}, fh, indent=1)
            print(f'wrote {p}', file=sys.stderr)
    else:
        json.dump({'generated': stamp, 'source': 'SEC EDGAR: FilingSummary.xml + statement R pages', 'results': results},
                  sys.stdout, indent=1)
        print()
    if stop:
        print(f'STOPPED: {stop}. Not read: {", ".join(t for t in a.tickers if t.strip().upper().replace(".", "-") not in results)}. Wait before '
              'asking again.', file=sys.stderr)
        return 3
    return 1 if any('error' in r for r in results.values()) else 0


if __name__ == '__main__':
    sys.exit(main())
