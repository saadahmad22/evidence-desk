#!/usr/bin/env python3
"""company_facts_table.py: one row for every listed SEC registrant, with its facts and, where one was made, a screen's reading.

Two things per company, both dated:
  facts     from SEC's XBRL frames (one request = one tag for every filer): total assets, cash, short-term investments,
            debt parts, receivables, revenue, interest income. Every balance-sheet value of a row comes from ONE accession
            and ONE date; anything else is N/A·NOTFOUND. Revenue and interest income come from the same accession and end.
  reading   under dic-screen, the percentages a screen measured against market value (percentages only: no price is
            published), with status pass | fail | unknown, the kind, a reason written here from the figures, and the sheet
            date and filing the percentages were read from.

Input: a tab-separated file of readings: `ticker`, `status` (pass | fail | unknown), `screened_on`, `sheet_date`, `form`,
`filed`, `par_rule` (pass | fail | empty) and the six percentage columns. Every ticker of SEC's registrant list gets a row,
whether or not the input holds it, so that neither a missing row nor an empty reading says anything about a company.
Two input rows for one ticker refuse the whole input; `build` names every reading it does not show.

A reading is published only when all of this holds; otherwise the row reads like any row without one:
  - its own sheet date, form, filing date and screening date are given, in that order in time (sheet, filed, screened,
    build date);
  - the form is not 20-F or 6-K (the listed unit may be a depositary share with a ratio the row does not carry);
  - the filer's balance sheet at that date is tagged in US dollars, the price currency, and in no other currency;
  - no market-value percentage is above 1,000 (a unit, currency or share-count fault is likelier than the figure);
  - a fail has a figure over its limit, and a pass has none.
A percentage may be a bound: `<=` proves a ratio under its limit, `>=` proves enough assets not liquid, or a ratio over its limit.
A pass also needs the par rule: given as `pass`, or proven by the facts (liabilities at least the largest liquid assets
they allow, at the same sheet date).

Usage:
  export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
  company_facts_table.py build --input FILE --out FILE --cache DIR [--as-of YYYY-MM-DD] [--offline]
  company_facts_table.py check --input FILE --table FILE --cache DIR [--as-of YYYY-MM-DD]
  company_facts_table.py verify --table FILE --cache DIR [--n 20]      against each filing's own balance sheet
  company_facts_table.py --selftest [--mutant NAME]
Standard library only. Requests go to sec.gov, at most 4 a second; a saved response is never fetched again.
"""
import csv, datetime as dt, io, json, os, re, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE))
MUTANT = os.environ.get('FACTS_MUTANT', '')

NOTICE = [
    'A dated reading of public filings against a named standard. Not advice, and not a religious ruling.',
    'Ratios against market value are read under dic-screen. A pass means those ratio tests passed: the business activity is not assessed.',
    '"unknown" means a fact was not read, never that the company passed or failed.',
    "Stale after the company's next filing; read it again at the latest 6 months after its date.",
    '`stale` = yes: a sheet the row rests on was older than 6 months when the table was built, or the reading is of an '
    'older sheet than the facts.',
]
NF = 'N/A·NOTFOUND'
NR = 'N/A·NOT_READ'
NC = 'N/A·NOT_COVERED'          # a kind of borrowing is tagged that the total cannot be shown to hold
MARKET_CEILING = 1000           # percent of market value; above it the reading is not published

INSTANT = {   # column: us-gaap tags, first present wins
    'total_assets': ['Assets'],
    'cash': ['CashAndCashEquivalentsAtCarryingValue', 'Cash'],
    'short_term_investments': ['ShortTermInvestments', 'MarketableSecuritiesCurrent',
                               'AvailableForSaleSecuritiesDebtSecuritiesCurrent'],
    'debt_combined': ['DebtLongtermAndShorttermCombinedAmount'],
    'debt_noncurrent': ['LongTermDebtNoncurrent'],
    'debt_current_portion': ['LongTermDebtCurrent'],
    'long_term_debt': ['LongTermDebt'],
    'debt_current': ['DebtCurrent'],
    'short_term_borrowings': ['ShortTermBorrowings'],
    'receivables': ['AccountsReceivableNetCurrent', 'ReceivablesNetCurrent'],
    'liabilities': ['Liabilities'],
    'equity': ['StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest', 'StockholdersEquity'],
    'preferred': ['PreferredStockValue'],
    'ppe': ['PropertyPlantAndEquipmentNet'],
    'goodwill': ['Goodwill'],
    'intangibles': ['IntangibleAssetsNetExcludingGoodwill', 'FiniteLivedIntangibleAssetsNet'],
    'inventory': ['InventoryNet'],
    'lease_rou': ['OperatingLeaseRightOfUseAsset'],
}
DURATION = {
    'revenue': ['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax',
                'RevenueFromContractWithCustomerIncludingAssessedTax', 'SalesRevenueNet'],
    'interest_income': ['InvestmentIncomeInterest', 'InterestAndDividendIncomeOperating',
                        'InvestmentIncomeInterestAndDividend'],
}
# every other tag under which a filer can carry borrowing. One with a value that the total does not provably hold: no total
OTHER_DEBT = '''ConvertibleDebt ConvertibleDebtCurrent ConvertibleDebtNoncurrent ConvertibleNotesPayable
ConvertibleNotesPayableCurrent ConvertibleLongTermNotesPayable SecuredDebt SecuredDebtCurrent SecuredLongTermDebt
UnsecuredDebt UnsecuredDebtCurrent UnsecuredLongTermDebt NotesPayable NotesPayableCurrent LongTermNotesPayable SeniorNotes
SeniorNotesCurrent SeniorLongTermNotes NotesAndLoansPayable LoansPayable LoansPayableCurrent LongTermLoansPayable
LineOfCredit LinesOfCreditCurrent LongTermLineOfCredit SubordinatedDebt SubordinatedLongTermDebt JuniorSubordinatedNotes
CommercialPaper OtherBorrowings OtherShortTermBorrowings OtherLongTermDebt OtherLongTermDebtNoncurrent OtherNotesPayable
FederalHomeLoanBankAdvances SecuritiesSoldUnderAgreementsToRepurchase BankOverdrafts NotesPayableRelatedPartiesNoncurrent
NotesPayableRelatedPartiesClassifiedCurrent DebtAndCapitalLeaseObligations LongTermDebtAndCapitalLeaseObligations
LongTermDebtAndCapitalLeaseObligationsCurrent FinanceLeaseLiability FinanceLeaseLiabilityCurrent
FinanceLeaseLiabilityNoncurrent FederalHomeLoanBankAdvancesLongTerm ShortTermBankLoansAndNotesPayable
FederalFundsPurchasedAndSecuritiesSoldUnderAgreementsToRepurchase CapitalLeaseObligations CapitalLeaseObligationsCurrent
CapitalLeaseObligationsNoncurrent ConvertibleSubordinatedDebt ConvertibleSubordinatedDebtCurrent
ConvertibleSubordinatedDebtNoncurrent ShortTermNonBankLoansAndNotesPayable'''.split()
# a lease tag says nothing of whether the combined debt tag counts it: (the whole, its current part, its noncurrent part)
LEASES = [(n, n + 'Current', n + 'Noncurrent') for n in ('FinanceLeaseLiability', 'CapitalLeaseObligations')]
BASE_DEBT = ('debt_combined', 'debt_noncurrent', 'debt_current_portion', 'long_term_debt', 'debt_current', 'short_term_borrowings')
# A filer reporting in a currency not listed here gets no figures: typed N/A, never a guess (README, limits).
CURRENCIES = ('AED ARS AUD BRL CAD CHF CLP CNY COP CZK DKK EUR GBP HKD HUF IDR ILS INR ISK JPY KRW KZT MXN MYR NGN NZD '
              'PEN PHP PLN RUB SAR SEK SGD THB TRY TWD UAH VND ZAR').split()
DEPOSITARY_FORMS = ('20-F', '6-K')
PCTS = ['debt_spot_pct', 'debt_avg36_pct', 'cash_spot_pct', 'cash_avg36_pct', 'income_pct', 'illiquid_pct']
IN_PCTS = ['debt_close_pct', 'debt_avg36_pct', 'cash_close_pct', 'cash_avg36_pct', 'income_pct', 'illiquid_pct']
LIMITS = {'debt_spot_pct': ('under', 30), 'debt_avg36_pct': ('under', 30), 'cash_spot_pct': ('under', 30),
          'cash_avg36_pct': ('under', 30), 'income_pct': ('at most', 5), 'illiquid_pct': ('at least', 30)}
NAMES = {'debt_spot_pct': 'debt / market value at the close', 'debt_avg36_pct': 'debt / 36-month average market value',
         'cash_spot_pct': 'cash and securities / market value at the close',
         'cash_avg36_pct': 'cash and securities / 36-month average market value',
         'income_pct': 'impermissible income / revenue', 'illiquid_pct': 'non-liquid assets / total assets'}
KIND = {'debt_spot_pct': 'debt', 'debt_avg36_pct': 'debt', 'cash_spot_pct': 'cash', 'cash_avg36_pct': 'cash',
        'income_pct': 'income', 'illiquid_pct': 'illiquid'}
READING_OF = ['reading_sheet_date', 'reading_doc_type', 'reading_filed']
COLUMNS = (['ticker', 'company', 'cik', 'sheet_date', 'form', 'filed', 'accession'] + list(INSTANT) + ['other_debt', 'total_debt'] +
           list(DURATION) + ['income_months', 'status', 'kind', 'reason', 'read_on'] + READING_OF + PCTS + ['stale', 'activity'])


# ------------------------------------------------------------------------------------------------ fetching
class Cache:
    """A saved response is read, never fetched again. Offline, a miss is an empty answer."""
    def __init__(self, root, offline):
        self.root, self.offline, self.last = Path(root), offline, 0.0
        self.root.mkdir(parents=True, exist_ok=True)

    def get(self, name, url):
        p = self.root / name
        if p.exists():
            return p.read_text(encoding='utf-8', errors='replace')
        if self.offline:
            return ''
        import urllib.error
        import sec_balance_sheet_screen as sbs
        ua = sbs.user_agent()
        time.sleep(max(0.0, 0.3 - (time.time() - self.last)))
        self.last = time.time()
        try:
            body = sbs.get(url, ua)
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            body = ''                                   # SEC has no frame for this tag and period
        p.write_text(body, encoding='utf-8')
        return body


def periods(as_of):
    y, out_i, out_d = as_of.year, [], []
    for yy in (y - 1, y):
        out_i += [f'CY{yy}Q{q}I' for q in (1, 2, 3, 4)]
        out_d += [f'CY{yy}'] + [f'CY{yy}Q{q}' for q in (1, 2, 3, 4)]
    return out_i, out_d


def frames(cache, tag, period):
    body = cache.get(f'frames_{tag}_{period}.json',
                     f'https://data.sec.gov/api/xbrl/frames/us-gaap/{tag}/USD/{period}.json')
    return json.loads(body)['data'] if body else []


def registrants(cache):
    body = cache.get('company_tickers.json', 'https://www.sec.gov/files/company_tickers.json')
    if not body:
        sys.exit('no registrant list: company_tickers.json is not in the cache')
    return {r['ticker'].upper(): (int(r['cik_str']), r['title']) for r in json.loads(body).values()}


def filing_index(cache, as_of, wanted):
    """accession -> (form, date filed), from EDGAR's quarterly master indexes."""
    out = {}
    for yy in (as_of.year - 1, as_of.year):
        for q in (1, 2, 3, 4):
            if (yy, q) > (as_of.year, (as_of.month - 1) // 3 + 1):
                continue
            body = cache.get(f'master_{yy}QTR{q}.idx',
                             f'https://www.sec.gov/Archives/edgar/full-index/{yy}/QTR{q}/master.idx')
            for line in body.splitlines():
                p = line.split('|')
                if len(p) == 5 and p[4].endswith('.txt'):
                    acc = p[4].rsplit('/', 1)[1][:-4]
                    if acc in wanted:
                        out[acc] = (p[2], p[3])
    return out


# ------------------------------------------------------------------------------------------------ facts
def tagged(v, tag):
    return f'{v}@{tag}'


def amount(cell):
    """The number of a tagged value, or None for a typed N/A."""
    m = re.match(r'^(-?\d+(?:\.\d+)?)@', cell or '')
    return float(m.group(1)) if m else None


BASE_DEBT_LTD = 'long_term_incl_current+short_term_borrowings'


def total_debt(row, other=None):
    """The written rule: only parts that cannot overlap, only when no side is missing, and only when every other tagged
    borrowing is provably inside the total. `other` is {tag: value} for the tags of OTHER_DEBT."""
    v = {k: amount(row[k]) for k in BASE_DEBT}
    total, name, used = None, '', ()
    if v['debt_combined'] is not None:
        total, name, used = v['debt_combined'], 'combined', ('debt_combined',)
    else:
        rules = [('noncurrent+current', ('debt_noncurrent', 'debt_current')),
                 ('long_term_incl_current+short_term_borrowings', ('long_term_debt', 'short_term_borrowings')),
                 ('noncurrent+current_portion+short_term_borrowings',
                  ('debt_noncurrent', 'debt_current_portion', 'short_term_borrowings'))]
        if MUTANT == 'ltd-plus-current':             # long-term debt already holds its current maturities
            rules.insert(0, ('long_term+current', ('long_term_debt', 'debt_current')))
        for rule, parts in rules:
            if all(v[p] is not None for p in parts):
                total, name, used = sum(v[p] for p in parts), rule, parts
                break
    if total is None:
        if MUTANT == 'debt-partial' and v['debt_noncurrent'] is not None:
            return tagged(int(v['debt_noncurrent']), 'noncurrent')
        return NF
    for rule, part, holder in (('noncurrent+current', 'short_term_borrowings', 'debt_current'),     # a part its holder
                               (BASE_DEBT_LTD, 'debt_noncurrent', 'long_term_debt')):              # must not be below
        if name == rule and (v[part] or 0) > v[holder] and MUTANT != 'part-over-holder':
            return NC
    if MUTANT != 'base-over-total' and any((v[k] or 0) > total for k in BASE_DEBT if k not in used):
        return NC
    other = other or {}
    lease = sum(abs(other.get(w) or abs(other.get(c) or 0) + abs(other.get(n) or 0)) for w, c, n in LEASES)
    if name == 'combined' and lease and MUTANT != 'lease-in-combined':
        # shown inside: the filing's own debt parts and the leases add up to the combined figure
        parts = [('debt_noncurrent', 'debt_current'), ('long_term_debt', 'short_term_borrowings'),
                 ('debt_noncurrent', 'debt_current_portion', 'short_term_borrowings')]
        if not any(all(v[p] is not None for p in ps) and sum(v[p] for p in ps) + lease == total for ps in parts):
            return NC
    for tag, x in other.items():
        # the combined tag holds every kind by definition, so only a part larger than it speaks against it
        if x and MUTANT != 'other-debt-ignored' and not (name == 'combined' and abs(x) <= total):
            return NC
    return tagged(int(total), name)


def facts(cache, ciks, as_of):
    """cik -> the facts columns."""
    inst, dur = periods(as_of)
    floor = (as_of - dt.timedelta(days=550)).isoformat()
    anchor = {}                                          # cik -> (end, accn)
    for per in inst:
        for x in frames(cache, 'Assets', per):
            if x['cik'] in ciks and x['end'] >= floor and x['end'] <= as_of.isoformat():
                if x['cik'] not in anchor or x['end'] > anchor[x['cik']][0]:
                    anchor[x['cik']] = (x['end'], x['accn'])
    got = {c: {} for c in anchor}
    for col, tags in INSTANT.items():
        for tag in tags:
            for per in inst:
                for x in frames(cache, tag, per):
                    a = anchor.get(x['cik'])
                    same = (a and (x['end'] == a[0] or MUTANT == 'other-date')
                            and (x['accn'] == a[1] or MUTANT == 'mixed-accession'))
                    if same and col not in got[x['cik']]:
                        got[x['cik']][col] = tagged(x['val'], tag)
    extra = {c: {} for c in anchor}
    for tag in OTHER_DEBT:
        if MUTANT == 'tags-short' and tag.startswith(('FederalHomeLoanBankAdvancesL', 'ShortTermBankLoans', 'FederalFunds',
                                                  'ConvertibleSubordinated', 'ShortTermNonBank')):
            continue
        for per in inst:
            for x in frames(cache, tag, per):
                a = anchor.get(x['cik'])
                if a and x['end'] == a[0] and x['accn'] == a[1] and x['val']:
                    extra[x['cik']][tag] = x['val']
    runs = {}                                            # (cik, months) -> {column: value}
    for col, tags in DURATION.items():
        for tag in tags:
            for per in dur:
                months = 12 if len(per) == 6 else 3
                for x in frames(cache, tag, per):
                    a = anchor.get(x['cik'])
                    if a and x['end'] == a[0] and x['accn'] == a[1]:
                        runs.setdefault((x['cik'], months), {}).setdefault(col, tagged(x['val'], tag))
    forms = filing_index(cache, as_of, {a[1] for a in anchor.values()})
    out = {}
    for cik in ciks:
        row = {k: NF for k in ['sheet_date', 'form', 'filed', 'accession', 'income_months', *INSTANT, *DURATION]}
        if cik in anchor:
            end, accn = anchor[cik]
            row.update(got[cik])
            row['sheet_date'], row['accession'] = end, accn
            row['form'], row['filed'] = forms.get(accn, (NF, NF))
            annual = row['form'].startswith(('10-K', '20-F', '40-F'))
            for months in ((12, 3) if annual else (3, 12)):     # one period only: revenue and interest never mix
                if 'revenue' in runs.get((cik, months), {}):
                    row.update(runs[(cik, months)])
                    row['income_months'] = str(months)
                    break
        other = extra.get(cik, {})
        row['other_debt'] = ';'.join(tagged(int(v), t) for t, v in other.items()) or NF
        row['total_debt'] = total_debt(row, other)
        out[cik] = row
    return out


# ------------------------------------------------------------------------------------------------ the reading
def missing():
    """The one wording of every row without a reading."""
    r = {p: NR for p in PCTS + READING_OF}
    r.update(status='unknown', kind='not_read', reason='no reading of the market-value ratios', read_on=NR)
    return r


def within(col, v):
    rule, limit = LIMITS[col]
    if rule == 'under':
        return v <= limit if MUTANT == 'under-is-at-most' else v < limit
    if col == 'income_pct':
        return v <= (50 if MUTANT == 'income-limit-50' else limit)
    return v >= limit or MUTANT == 'floor-always'


def currencies(cache, as_of):
    """({(cik, date) with a balance sheet tagged in US dollars}, {cik with one tagged in another currency})."""
    usd, foreign = set(), set()
    inst = periods(as_of)[0]
    for tax in ('us-gaap', 'ifrs-full'):
        for unit in ['USD'] + CURRENCIES:
            for per in inst:
                if tax == 'us-gaap' and unit == 'USD':
                    data = frames(cache, 'Assets', per)
                else:
                    body = cache.get(f'frames_{tax}_Assets_{unit}_{per}.json',
                                     f'https://data.sec.gov/api/xbrl/frames/{tax}/Assets/{unit}/{per}.json')
                    data = json.loads(body)['data'] if body else []
                if unit == 'USD':
                    usd.update((x['cik'], x['end']) for x in data)
                else:
                    foreign.update(x['cik'] for x in data)
    return usd, foreign


def par_proven(row):
    """True when the facts alone show the price is above net liquid assets per share: they are zero or less."""
    assets, liab = amount(row.get('total_assets')), amount(row.get('liabilities'))
    if assets is None or liab is None:
        return False
    hard = sum(amount(row.get(k)) or 0 for k in ('ppe', 'goodwill', 'intangibles', 'inventory', 'lease_rou'))
    return assets - hard <= liab


def months_before(day, n):
    y, m = divmod(day.year * 12 + day.month - 1 - n, 12)
    last = (dt.date(y + (m == 11), (m + 1) % 12 + 1, 1) - dt.timedelta(days=1)).day
    return dt.date(y, m + 1, min(day.day, last))


def stale(dates, as_of):
    have = [d for d in dates if re.match(r'^\d{4}-\d\d-\d\d$', d or '')]
    if not have:
        return NF
    cut = months_before(as_of, 6).isoformat()
    return 'yes' if MUTANT != 'never-stale' and min(have) < cut else 'no'


def reading(src, cik, row, money, as_of):
    """-> (the dic-screen block of one input row, why it was not published or ''). money = currencies()."""
    usd, foreign = money

    def none(why):
        return missing(), why

    if src is None or src.get('status') not in ('pass', 'fail'):
        return none('no_reading')                        # an open reading publishes no figure: it may rest on unread lines
    st = src['status']
    got, breach, proven = {}, [], set()
    for col, inc in zip(PCTS, IN_PCTS):
        cell = src.get(inc) or ''
        m = re.match(r'^(<=|>=)?(\d+(?:\.\d+)?)$', cell)
        rule, limit = LIMITS[col]
        if cell == 'N/A·PASSED':
            cell = f'<={limit}'                          # "none over the limit": not yet "under" it
            m = re.match(r'^(<=)(\d+)$', cell)
        if not m:
            continue
        v = float(m.group(2))
        if m.group(1) == '>=' and MUTANT != 'floor-is-ceiling':
            # a floor proves the one side it is on: enough assets not liquid, or a ratio over its limit; else it proves nothing
            over = v > limit if rule == 'at most' else v >= limit
            if over or MUTANT == 'any-floor-proves':
                got[col] = cell
                proven.add(col) if rule == 'at least' else breach.append(col)
        elif m.group(1):
            if rule != 'at least' and (v <= limit or MUTANT == 'ceiling-over'):
                got[col] = cell
                if v < limit or rule == 'at most' or MUTANT == 'ceiling-over':
                    proven.add(col)                      # a ceiling at an "under" limit does not prove the ratio under it
        else:
            got[col] = cell
            if within(col, v):
                proven.add(col)
            else:
                breach.append(col)
    par = src.get('par_rule') or ''
    par_fail = par == 'fail'
    if st == 'fail' and not breach and not par_fail and MUTANT != 'fail-without-breach':
        return none('fail_without_breach')
    if st == 'pass' and (breach or par_fail) and MUTANT != 'pass-with-breach':
        return none('pass_with_breach')
    if not got:
        return none('no_figure')
    sheet, form, filed = (src.get(k) or '' for k in ('sheet_date', 'form', 'filed'))
    dated = re.compile(r'^\d{4}-\d\d-\d\d$')
    seen = src.get('screened_on') or ''
    order = dated.match(seen) and sheet <= filed <= seen <= as_of.isoformat() if MUTANT != 'dates-unordered' else (
        sheet <= as_of.isoformat())
    if MUTANT != 'no-sheet-kept' and not (dated.match(sheet) and dated.match(filed) and order
                                         and re.match(r'^(10-K|10-Q|20-F|40-F|6-K)(/A)?$', form)):
        return none('no_sheet_or_filing')
    if form.split('/')[0] in DEPOSITARY_FORMS and MUTANT != 'depositary-kept':
        return none('depositary_doc')
    if MUTANT != 'currency-unchecked' and ((cik, sheet) not in usd or cik in foreign):
        return none('currency')
    market = [float(got[c].lstrip('<>=')) for c in PCTS[:4] if c in got]
    if MUTANT != 'implausible-kept' and any(v > MARKET_CEILING for v in market):
        return none('implausible')
    r = {p: got.get(p, NR) for p in PCTS}
    r.update(reading_sheet_date=sheet or NR, reading_doc_type=form or NR, reading_filed=filed or NR,
             read_on=src.get('screened_on') or NR)
    unread = [NAMES[p] for p in PCTS if p not in proven and not (MUTANT == 'unread-ignored' and KIND[p] in ('debt', 'cash'))]
    par_ok = par == 'pass' or (row.get('sheet_date') == sheet and par_proven(row)) or MUTANT == 'par-skipped'
    if not par_ok and not par_fail:
        unread.append('price above net liquid assets per share (the par rule)')
    if st == 'fail' and (breach or par_fail or MUTANT == 'fail-without-breach'):
        r['status'], r['kind'] = 'fail', KIND[breach[0]] if breach else 'par'
        why = [f'{NAMES[p]} {got[p]}%, the limit is {LIMITS[p][0]} {LIMITS[p][1]}%' for p in breach]
        r['reason'] = '; '.join(why + (['the price is not above net liquid assets per share'] if par_fail else []))
    elif not unread or MUTANT == 'partial-passes':
        r['status'], r['kind'], r['reason'] = 'pass', '', 'every ratio test, the par rule included, is within its limit'
    else:
        r['status'], r['kind'] = 'unknown', 'not_read'
        r['reason'] = 'no test read is over its limit; not proven within it: ' + ', '.join(unread)
    return r, ''


# ------------------------------------------------------------------------------------------------ build
def read_tsv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def ticker_key(ticker):
    return re.sub(r'\.([AB])$', r'-\1', ticker.strip().upper())     # SEC writes a share class with a dash; a suffix is a market


def doubled(rows):
    """tickers the input holds more than one row for: which one stands is not a script's to choose"""
    keys = [ticker_key(r['ticker']) for r in rows]
    return sorted({k for k in keys if keys.count(k) > 1})


def build(rows, cache, as_of, dropped=None):
    """rows (input dicts) -> the table's text. `dropped`, when given, collects {ticker: why its reading is not shown}."""
    reg = registrants(cache)
    mine = {ticker_key(r['ticker']): r for r in rows}
    keys = set(reg) if MUTANT != 'input-only' else set(reg) & set(mine)
    if MUTANT == 'keep-unregistered':
        keys |= set(mine)
    f = facts(cache, {reg[k][0] for k in keys if k in reg}, as_of)
    money = currencies(cache, as_of)
    out = io.StringIO()
    for line in NOTICE:
        out.write(f'# {line}\n')
    out.write(f'# Built {as_of.isoformat()}. Balance-sheet values: SEC XBRL frames, one accession and date per row.\n')
    out.write('\t'.join(COLUMNS) + '\n')
    order = sorted(keys)
    if MUTANT == 'unsorted':
        order.sort(key=lambda k: k not in mine)
    for key in order:
        cik, name = reg.get(key, (0, key))
        row = dict(f.get(cik) or {c: NF for c in COLUMNS})
        row.update(ticker=key, company=re.sub(r'\s+', ' ', name), cik=str(cik), activity='not assessed')
        block, why = reading(mine.get(key), cik, row, money, as_of)
        row.update(block)
        if why not in ('', 'no_reading') and dropped is not None:
            dropped[key] = why
        src = mine.get(key) or {}
        if MUTANT == 'copy-note' and row['status'] == 'unknown' and src.get('reason'):
            row['reason'] = src['reason']
        if MUTANT == 'keep-date' and row['read_on'] == NR:
            row['read_on'] = src.get('screened_on') or NR
        if MUTANT == 'second-wording' and key in mine and row['reason'] == missing()['reason']:
            row['reason'] = 'no reading'
        row['stale'] = stale([row['sheet_date'], row['reading_sheet_date']], as_of)
        older = re.match(r'^\d{4}-', row['reading_sheet_date']) and re.match(r'^\d{4}-', row['sheet_date'])
        if older and row['reading_sheet_date'] < row['sheet_date'] and MUTANT != 'superseded-fresh':
            row['stale'] = 'yes'                         # a newer sheet is in the facts: the reading is of the one before
        out.write('\t'.join(str(row[c]).replace('\t', ' ') for c in COLUMNS) + '\n')
    if dropped is not None and MUTANT != 'unlisted-silent':
        dropped.update({k: 'not_on_registrant_list' for k in mine if k not in reg})
    return out.getvalue()


def check(rows, table_text, cache, as_of):
    """The table's own rules. Returns the list of faults; empty = it keeps them."""
    faults = []
    twice = doubled(rows)
    if twice and MUTANT != 'two-rows-kept':
        faults.append('the input holds more than one reading for ' + ', '.join(twice))
    lines = [l for l in table_text.splitlines() if not l.startswith('#')]
    if lines[0].split('\t') != COLUMNS:
        faults.append('columns differ from the allowed list')
    table = list(csv.DictReader(lines, delimiter='\t', quoting=csv.QUOTE_NONE))
    tickers = [r['ticker'] for r in table]
    if set(tickers) != set(registrants(cache)):
        faults.append('the rows are not exactly the registrant list')
    if tickers != sorted(tickers):
        faults.append('the rows are not in ticker order')
    blank = missing()
    for r in table:
        if all(r[p] == NR for p in PCTS) and any(r[k] != blank[k] for k in blank):
            faults.append('a row with no figure is not worded like every other such row')
            break
    if build(rows, cache, as_of) != table_text:
        faults.append('the table differs from a build of this input')
    return faults


# ------------------------------------------------------------------------------------------------ against the filing
def dollar_column(cols, first):
    """The column to compare with: the table holds dollars, so on a sheet that prints a second currency it is the first column
    labelled USD, and the statement's own value column everywhere else."""
    usd = [j for j, c in enumerate(cols) if re.search(r'\bUSD\b', c)]
    other = [c for c in cols if re.search(r'\b(?!USD\b)[A-Z]{3} \(', c)]
    return usd[0] if usd and other and MUTANT != 'first-currency' else first


def verify(table_text, cache, n):
    """n companies drawn by hash, each balance-sheet value looked up on the filing's own balance sheet. Prints the misses."""
    import hashlib
    import sec_balance_sheet_screen as sbs
    table = list(csv.DictReader([l for l in table_text.splitlines() if not l.startswith('#')], delimiter='\t',
                                quoting=csv.QUOTE_NONE))
    have = sorted((r for r in table if amount(r['total_assets']) is not None),
                  key=lambda r: hashlib.sha256(r['ticker'].encode()).hexdigest())[:n]
    checked = matched = 0
    misses, unread = [], []
    for r in have:
        acc = r['accession']
        base = f"https://www.sec.gov/Archives/edgar/data/{r['cik']}/{acc.replace('-', '')}/"
        reps = sbs.parse_filing_summary(cache.get(f'{acc}_summary.xml', base + 'FilingSummary.xml'))
        bs = sbs.pick(reps, sbs.BALANCE)
        if not bs:
            unread.append(r['ticker'])
            continue
        title, cols, rows = sbs.parse_page(cache.get(f'{acc}_bs.htm', base + bs['file']))
        col = dollar_column(cols, sbs.value_column(rows))
        money = sbs.page_scale(title, cols, rows, col)
        for k in INSTANT:
            v = amount(r[k])
            if v is None:
                continue
            tag = 'us-gaap:' + r[k].split('@')[1]
            seen = [sbs.num(x['cells'][col]) for x in rows if x['tag'] == tag and len(x['cells']) > col]
            seen = [x * money for x in seen if x is not None]
            checked += 1
            if any(abs(abs(x) - abs(v)) <= money for x in seen):
                matched += 1
            else:
                misses.append(f"{r['ticker']} {k} {tag}: table {v:,.0f}, statement {[f'{x:,.0f}' for x in seen] or 'has no such row'}")
    print(f'{len(have)} companies, {checked} balance-sheet values, {matched} on the statement, {len(misses)} missed'
          + (f'; no balance sheet found for {len(unread)}' if unread else ''))
    for m in misses:
        print('  miss:', m)
    return misses


# ------------------------------------------------------------------------------------------------ selftest
FIX = HERE / 'fixtures' / 'companies'


def edge_case(e):
    """One row of fixtures/companies/edges.example.tsv -> (status, why it was not published)."""
    row = {k: (f"{e[k]}@x" if e[k] else NF) for k in ('total_assets', 'liabilities', 'ppe')}
    row['sheet_date'] = '2026-09-30'
    money = ({(1, '2026-09-30'), (2, '2026-09-30'), (1, '2027-03-31')}, {2})
    block, why = reading(e, int(e['cik']), row, money, dt.date(2026, 12, 20))
    return block['status'], why


def debt_case(d):
    row = {k: (f"{d[k]}@x" if d[k] else NF) for k in BASE_DEBT}
    other = {t: float(v) for t, v in (x.split('=') for x in d['other'].split(';') if x)}
    return total_debt(row, other)


def selftest():
    global MUTANT
    as_of, fails = dt.date(2026, 12, 20), []

    def expect(what, got, want):
        if got != want:
            fails.append(f'{what}: got {got!r}, want {want!r}')

    for e in read_tsv(FIX / 'edges.example.tsv'):
        expect('edge: ' + e['case'], edge_case(e), (e['want'], e['why']))
    for d in read_tsv(FIX / 'debt.example.tsv'):
        expect('debt: ' + d['case'], debt_case(d), d['want'])
    for tag in ('FederalHomeLoanBankAdvancesLongTerm', 'ShortTermBankLoansAndNotesPayable',
                'FederalFundsPurchasedAndSecuritiesSoldUnderAgreementsToRepurchase',
                'ConvertibleSubordinatedDebtNoncurrent', 'ShortTermNonBankLoansAndNotesPayable'):
        with tempfile.TemporaryDirectory() as td:            # read from SEC's frames, not handed to the rule
            for name, val in (('Assets', 1000), ('LongTermDebtNoncurrent', 100), ('DebtCurrent', 20), (tag, 50)):
                (Path(td) / f'frames_{name}_CY2026Q3I.json').write_text(json.dumps(
                    {'data': [{'cik': 1, 'accn': 'a', 'end': '2026-09-30', 'val': val}]}))
            expect(f'debt: {tag} is fetched and not left out', facts(Cache(td, True), {1}, as_of)[1]['total_debt'], NC)
    rows = read_tsv(FIX / 'screened.example.tsv')
    cache = Cache(FIX / 'cache', offline=True)
    dropped = {}
    text = build(rows, cache, as_of, dropped)
    t = {r['ticker']: r for r in csv.DictReader([l for l in text.splitlines() if not l.startswith('#')], delimiter='\t',
                                               quoting=csv.QUOTE_NONE)}
    names = ['EX-' + x * 3 for x in 'ABCDEFGH']
    expect('every registrant has a row, and nobody else', sorted(t), names)
    if sorted(t) == names:
        expect('statuses', [t[k]['status'] for k in names], ['pass', 'fail'] + ['unknown'] * 6)
        expect('one accession: cash from another filing is not taken', t['EX-CCC']['cash'], NF)
        expect('one date: a prior period in the same filing is not taken', t['EX-BBB']['inventory'], NF)
        expect('debt with a side missing', t['EX-BBB']['total_debt'], NF)
        expect('debt by the rule', t['EX-AAA']['total_debt'], '120@noncurrent+current')
        expect('debt with an uncovered tag', (t['EX-GGG']['total_debt'], t['EX-GGG']['other_debt']),
               (NC, '300@ConvertibleDebtNoncurrent'))
        expect('form from the index', (t['EX-AAA']['form'], t['EX-AAA']['filed']), ('10-Q', '2026-11-04'))
        expect('interest with revenue', (t['EX-AAA']['interest_income'], t['EX-AAA']['income_months']),
               ('5@InvestmentIncomeInterest', '3'))
        expect('a reading carries its sheet and filing', [t['EX-AAA'][k] for k in READING_OF], ['2026-09-30', '10-Q', '2026-11-04'])
        blank = missing()
        for k in ('EX-CCC', 'EX-DDD', 'EX-EEE', 'EX-FFF', 'EX-HHH'):
            if k != 'EX-CCC':                            # CCC has figures: ceilings that prove nothing
                expect(f'{k} is worded like every row without a reading', {c: t[k][c] for c in blank}, blank)
        expect('why readings were not shown', dropped, {'EX-HHH': 'currency', 'EXZZ.EX': 'not_on_registrant_list'})
        expect('a fresh sheet', t['EX-AAA']['stale'], 'no')
    good = read_tsv(FIX / 'edges.example.tsv')[0]
    for label, change in (('read before its filing', {'screened_on': '2026-10-01'}), ('filed after the build', {'filed': '2027-11-04'}),
                          ('filed before its sheet', {'filed': '2026-09-01'}), ('read after the build', {'screened_on': '2026-12-21'}),
                          ('no screening date', {'screened_on': ''})):
        expect('dates: ' + label, edge_case(dict(good, **change)), ('unknown', 'no_sheet_or_filing'))
    june = [dict(r, sheet_date='2026-06-30') if r['ticker'] == 'EX-AAA' else r for r in rows]
    money = ({(1, '2026-06-30')}, set())
    held = reading(june[0], 1, {'sheet_date': '2026-06-30'}, money, as_of)[0]['status']
    expect('an earlier sheet is a reading of its own', held, 'pass')
    with tempfile.TemporaryDirectory() as td:            # the facts have September, the reading June
        for f in (FIX / 'cache').iterdir():
            (Path(td) / f.name).write_bytes(f.read_bytes())
        (Path(td) / 'frames_Assets_CY2026Q2I.json').write_text(json.dumps(
            {'data': [{'cik': registrants(cache)['EX-AAA'][0], 'accn': 'a0', 'end': '2026-06-30', 'val': 990}]}))
        late = build(june, Cache(td, True), as_of)
        old_row = next(r for r in csv.DictReader([l for l in late.splitlines() if not l.startswith('#')], delimiter='\t',
                                                 quoting=csv.QUOTE_NONE) if r['ticker'] == 'EX-AAA')
        expect('a reading of the sheet before the facts is stale',
               (old_row['reading_sheet_date'], old_row['sheet_date'], old_row['stale']), ('2026-06-30', '2026-09-30', 'yes'))
    twice = rows + [dict(rows[0], ticker=' ex-aaa', screened_on='2026-12-10')]
    expect('two readings for one ticker are refused',
           check(twice, build(twice, cache, as_of), cache, as_of), ['the input holds more than one reading for EX-AAA'])
    both = ['Sep. 30, 2026 CNY (¥)', 'Sep. 30, 2026 USD ($)', 'Dec. 31, 2025 CNY (¥)']
    expect('two currencies: the dollar column', dollar_column(both, 0), 1)
    expect('one currency: the value column stands', (dollar_column(['Sep. 30, 2026', 'Dec. 31, 2025'], 1),
                                                     dollar_column(['Sep. 30, 2026 USD ($)', 'Dec. 31, 2025 USD ($)'], 1)), (1, 1))
    old = build(rows, cache, dt.date(2027, 4, 30))
    expect('a sheet older than six months', '\tyes\tnot assessed' in old, True)
    expect('six months back', (months_before(dt.date(2026, 12, 20), 6), months_before(dt.date(2027, 8, 31), 6)),
           (dt.date(2026, 6, 20), dt.date(2027, 2, 28)))
    expect('the table keeps its own rules', check(rows, text, cache, as_of), [])
    expect('no input text in the table', 'INPUT-NOTE' in text, False)
    for line in NOTICE:
        expect('notice', f'# {line}' in text, True)
    if fails:
        for f in fails:
            print(' ', f)
        print(f'selftest FAIL ({len(fails)})')
        return 1
    print(f'selftest ok: {len(t)} invented companies, every limit edge and debt rule, the table keeps its own rules')
    return 0


def main(argv):
    import argparse
    global MUTANT
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', nargs='?', choices=['build', 'check', 'verify'])
    ap.add_argument('--input')
    ap.add_argument('--out')
    ap.add_argument('--table')
    ap.add_argument('--cache')
    ap.add_argument('--as-of')
    ap.add_argument('--offline', action='store_true')
    ap.add_argument('--n', type=int, default=20)
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--mutant', default='')
    a = ap.parse_args(argv)
    if a.selftest:
        MUTANT = a.mutant or MUTANT
        return selftest()
    as_of = dt.date.fromisoformat(a.as_of) if a.as_of else dt.date.today()
    if a.cmd == 'build' and a.input and a.out and a.cache:
        rows = read_tsv(a.input)
        cache = Cache(a.cache, a.offline)
        dropped = {}
        text = build(rows, cache, as_of, dropped)
        faults = check(rows, text, cache, as_of)
        if faults:
            print('REFUSED, nothing written: ' + '; '.join(faults))
            return 1
        Path(a.out).write_text(text, encoding='utf-8')
        n = sum(not l.startswith('#') for l in text.splitlines()) - 1
        for why in sorted(set(dropped.values())):
            print(f'reading not shown ({why}): ' + ', '.join(sorted(k for k in dropped if dropped[k] == why)))
        print(f'{a.out}: {n} companies from {len(rows)} input rows; the table keeps its rules')
        return 0
    if a.cmd == 'check' and a.input and a.table and a.cache:
        faults = check(read_tsv(a.input), Path(a.table).read_text(encoding='utf-8'), Cache(a.cache, True), as_of)
        print('\n'.join(faults) or 'clean')
        return 1 if faults else 0
    if a.cmd == 'verify' and a.table and a.cache:
        verify(Path(a.table).read_text(encoding='utf-8'), Cache(a.cache, a.offline), a.n)
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
