#!/usr/bin/env python3
"""companies.py: read the company table (company_facts_table.py writes it).

  companies.py list [--status fail|pass|unknown] [--kind debt|cash|income|illiquid|par|not_read] [--standard SET]
  companies.py show TICKER [--standard SET]
  companies.py apply --standard SET [--status S] [--limit N]     another shipped standard's limits on the same facts
      --table FILE   default research/screened/companies.tsv

Where a standard counts cash a filing does not describe as interest-earning (silent_filing_default), ALL cash is counted
so, in the stored reading and in a computed one, and the output says so. A row marked stale rests on a sheet older than
6 months at the date the table was built.

The status in the table is the dic-screen reading against market value. --standard reads another shipped set instead,
computed now by criteria/evaluate.py from the row's balance-sheet facts; nothing is stored.

What a computed result means (the table holds no full list of a company's lines, so every test runs on two bounds):
  fail     even the SMALLEST amount the facts show is over the limit;
  pass     even the LARGEST amount the facts allow is within it (debt: all liabilities and tagged preferred stock;
           cash and securities: total assets less plant, goodwill, intangibles, inventory, leased assets and
           trade receivables, taken off only where tagged as accounts receivable: a wider receivables line may hold notes);
  unknown  anything between, or a fact not read. The business activity is never assessed. A standard that divides by
           market value is not computed: the table carries no price.
  companies.py --selftest [--mutant NAME]
"""
import argparse, collections, csv, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.append(str(HERE))
sys.path.append(str(ROOT / 'criteria'))
import company_facts_table as T                  # noqa: E402
import evaluate as ev                            # noqa: E402

MUTANT = os.environ.get('COMPANIES_MUTANT', '')
TABLE = ROOT / 'research' / 'screened' / 'companies.tsv'
SETS = ROOT / 'criteria' / 'sets'
ASSET_BASES = ('total_assets', 'total_tangible_assets')


def load(path):
    p = Path(path)
    if not p.exists():
        sys.exit(f'no table at {path}: build one with scripts/company_facts_table.py build (research/screened/README.md)')
    text = p.read_text(encoding='utf-8')
    notice = [l for l in text.splitlines() if l.startswith('#')]
    body = [l for l in text.splitlines() if not l.startswith('#')]
    return notice, list(csv.DictReader(body, delimiter='\t', quoting=csv.QUOTE_NONE))


class Standard:
    def __init__(self, sid):
        try:
            self.sets = ev.find_sets(str(SETS), [sid])
        except Exception as e:
            sys.exit(f'no shipped set {sid!r} ({e})')
        self.sid = sid
        path = sorted((SETS / sid).glob('*/blocks.json'))[-1]
        import json
        self.blocks = {}
        for v in json.loads(path.read_text(encoding='utf-8'))['values']:
            self.blocks.setdefault(v['block'], v)
        self.required = [b for b in ('B1', 'B2', 'B3', 'B4') if self.blocks.get(b, {}).get('status') not in (None, 'absent')]
        self.no = None
        for b in ('B1', 'B2'):
            v = self.blocks.get(b, {})
            if v.get('status') == 'defined' and v.get('denominator') not in ASSET_BASES:
                self.no = f"{b} divides by {str(v.get('denominator')).replace('_', ' ')}: the table carries no price"
        if not self.no and self.blocks.get('B1', {}).get('status') != 'defined':
            self.no = 'this set states no debt limit the engine can apply'

    def line(self, b, *prefer):
        have = self.blocks.get(b, {}).get('numerator_lines') or []
        return next((x for x in prefer if x in have), have[0] if have else prefer[0])

    def company(self, r, high):
        """The facts as evaluate.py's company file: the low bound (to fail on) or the high bound (to pass on)."""
        a = T.amount
        assets, co, lines = a(r['total_assets']), {}, collections.Counter()
        co['total_assets'] = assets
        cash, sti = a(r['cash']), a(r['short_term_investments'])
        debt = None
        if high:
            liab, eq = a(r['liabilities']), a(r['equity'])
            if liab is None and eq is not None and assets is not None:
                liab = assets - eq                       # liabilities, temporary equity and any outside interest
            if liab is not None:
                debt = liab + (a(r['preferred']) or 0)
        else:
            parts = [a(r['total_debt']), a(r['debt_combined']), a(r['long_term_debt']), a(r['debt_current']),
                     a(r['short_term_borrowings'])]
            if a(r['debt_noncurrent']) is not None:
                parts.append(a(r['debt_noncurrent']) + (a(r['debt_current_portion']) or 0))
            debt = max([p for p in parts if p is not None], default=0)
        if debt is not None:
            lines[self.line('B1', 'loans')] += debt
        money = None
        if high and assets is not None:
            trade = r['receivables'].endswith('@AccountsReceivableNetCurrent') or MUTANT == 'any-receivables'
            money = assets - sum(a(r[k]) or 0 for k in ('ppe', 'goodwill', 'intangibles', 'inventory', 'lease_rou',
                                                        *(['receivables'] if trade else [])))
            lines[self.line('B2', 'deposits_interest_bearing', 'debt_securities')] += money
        elif not high:
            silent = self.blocks.get('B2', {}).get('silent_filing_default') == 'interest_earning'
            lines['deposits_interest_bearing' if silent else 'cash_non_earning'] += cash or 0
            lines['debt_securities'] += sti or 0
        interest = a(r['interest_income'])
        if interest is not None:
            lines['rev_interest'] += interest
        co['lines'] = dict(lines)
        co['_debt'], co['_money'] = debt, money if high else (cash or 0) + (sti or 0)
        rev = a(r['revenue'])
        # a fail needs the whole revenue: contract revenue alone leaves out interest and rent, and would overstate a share
        if rev is not None and (high or r['revenue'].endswith('@Revenues') or MUTANT == 'contract-fails'):
            co['revenue'] = {'total': rev}
        if T.amount(r['goodwill']) is not None or T.amount(r['intangibles']) is not None:
            co['intangibles'] = (a(r['goodwill']) or 0) + (a(r['intangibles']) or 0)
        hard = [a(r[k]) for k in ('ppe', 'goodwill', 'intangibles', 'inventory')]
        co['_nl'] = [sum(x for x in hard if x is not None)]                                  # surely non-liquid
        if assets is not None:
            co['_nl'].append(assets - (cash or 0) - (sti or 0) - (a(r['receivables']) or 0))  # at most non-liquid
        return co

    def _tests(self, co):
        res = ev.build([self.sid], 'single', str(SETS)).run(co)
        return {t['block']: t for t in res['leads'][self.sid].get('tests', []) if t['test'] in ('ratio', 'floor')}

    def apply(self, r):
        """(status, [why lines])."""
        if self.no:
            return 'unknown', [f'not computed: {self.no}']
        if (T.amount(r['total_assets']) or 0) <= 0:
            return 'unknown', ['not computed: no balance sheet read (total assets N/A or not above zero)']
        lo, hi = self.company(r, False), self.company(r, True)
        low, high = self._tests(dict(lo, non_liquid=lo['_nl'][-1])), self._tests(dict(hi, non_liquid=hi['_nl'][0]))
        why, failed, unread = [], [], []
        for b in self.required:
            v, f, p = self.blocks[b], low.get(b), high.get(b)
            fail = f is not None and f['status'] == 'FAIL'
            ok = p is not None and p['status'] == 'PASS'
            if b == 'B1' and hi['_debt'] is None:
                ok = False
            if b == 'B3':
                if T.amount(r['interest_income']) is None and MUTANT != 'b3-unread-ignored':
                    fail = ok = False
                    why.append('B3: not computed: no interest income read')
                    unread.append(b)
                    continue
                if v.get('denominator') != 'total_revenue':
                    fail = False                         # other income is not read, so an excess is not proven
                if T.amount(r['revenue']) is None:
                    ok = False
            if b == 'B4':
                other = self._tests(dict(lo, non_liquid=lo['_nl'][0])).get(b)
                fail = fail and other is not None and other['status'] == 'FAIL'
                again = self._tests(dict(hi, non_liquid=hi['_nl'][-1])).get(b)
                ok = ok and again is not None and again['status'] == 'PASS'
            if MUTANT == 'low-passes' and f is not None and f['status'] == 'PASS':
                ok = True
            if fail:
                failed.append(b)
                why.append(f"{f['basis']} (on the smallest amount the facts show)")
            elif ok:
                why.append(f"{p['basis']} (on the largest amount the facts allow)")
            else:
                unread.append(b)
                held = p is not None and 'held, never PASS' in p['basis']
                why.append(f'{b}: not computed: ' + ('this standard leaves a term of the ratio open, so no pass can be read' if held
                                                     else 'the facts neither prove it over the limit nor within it'))
        if failed:
            return 'fail', why
        if unread:
            return 'unknown', why
        return 'pass', why + ['activity: not assessed']


def cash_note(standard):
    """The sentence to print where the standard counts undescribed cash as interest-earning, else ''."""
    v = Standard(standard or 'dic-screen').blocks.get('B2', {})
    if v.get('silent_filing_default') != 'interest_earning' or MUTANT == 'no-cash-note':
        return ''
    return (f"note: {standard or 'dic-screen'} counts cash as interest-earning unless a filing says otherwise, so ALL cash "
            'is counted as interest-earning here; a fail on cash can rest on that')


def bare_percentages(r):
    """One line for each kind whose percentage stands in the row with no dollar amount beside it."""
    out = []
    for what, pcts, amounts in (('debt', ('debt_spot_pct', 'debt_avg36_pct'), ('total_debt',)),
                                ('cash', ('cash_spot_pct', 'cash_avg36_pct'), ('cash', 'short_term_investments'))):
        if any(r[p] != T.NR for p in pcts) and all(T.amount(r[a]) is None for a in amounts) and MUTANT != 'bare-unsaid':
            out.append(f'note: the {what} amount behind this percentage is not in the table; check the filing')
    return out


def kind_of(why):
    for line in why:
        if 'FAIL' in line:
            return {'B1': 'debt', 'B2': 'cash', 'B3': 'income', 'B4': 'illiquid'}[line.split(':')[0]]
    return ''


def rows_under(rows, standard):
    """(row, status, kind, reason) under dic-screen (as stored) or another set (computed now)."""
    if standard in (None, 'dic-screen'):
        for r in rows:
            yield r, r['status'], r['kind'], r['reason']
        return
    s = Standard(standard)
    for r in rows:
        st, why = s.apply(r)
        k = kind_of(why) if st == 'fail' else ('not_read' if st == 'unknown' else '')
        yield r, st, k, '; '.join(why)


def main(argv):
    global MUTANT
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('cmd', nargs='?', choices=['list', 'show', 'apply'])
    ap.add_argument('ticker', nargs='?')
    ap.add_argument('--table', default=str(TABLE))
    ap.add_argument('--status', choices=['fail', 'pass', 'unknown'])
    ap.add_argument('--kind', choices=['debt', 'cash', 'income', 'illiquid', 'par', 'not_read'])
    ap.add_argument('--standard')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--mutant', default='')
    a = ap.parse_args(argv)
    if a.selftest:
        MUTANT = a.mutant or MUTANT
        return selftest()
    if not a.cmd or (a.cmd == 'show' and not a.ticker) or (a.cmd == 'apply' and not a.standard):
        ap.print_help()
        return 2
    notice, rows = load(a.table)
    print('\n'.join(notice))
    note = cash_note(a.standard)
    if note:
        print(note)
    if a.cmd == 'show':
        key = a.ticker.upper() if MUTANT == 'dot-class-unknown' else T.ticker_key(a.ticker)
        r = next((r for r in rows if r['ticker'] in (a.ticker.upper(), key)), None)
        if r is None:
            print(f'{a.ticker}: not in the table (not on the SEC registrant list it was built from)')
            return 1
        for c in T.COLUMNS:
            print(f'  {c:24} {r[c]}')
        for line in bare_percentages(r):
            print(line)
        if a.standard and a.standard != 'dic-screen':
            st, why = Standard(a.standard).apply(r)
            print(f'under {a.standard}: {st}')
            for w in why:
                print(f'  {w}')
        return 0
    out = [(r, st, k, why) for r, st, k, why in rows_under(rows, a.standard)
           if (not a.status or st == a.status or MUTANT == 'filter-off') and (not a.kind or k == a.kind)]
    print(f"standard: {a.standard or 'dic-screen'}")
    for r, st, k, why in out[:a.limit or None]:
        print(f"{r['ticker']}\t{st}\t{k}\t{why}" + ('' if a.cmd == 'apply' else f"\t{r['company']}")
              + ('\tstale' if r['stale'] == 'yes' else ''))
    n = collections.Counter(st for _, st, _, _ in out)
    print(f"{len(out)} companies: " + ', '.join(f'{n[s]} {s}' for s in ('fail', 'pass', 'unknown') if n[s]))
    return 0


def selftest():
    fails = []

    def expect(what, got, want):
        if got != want:
            fails.append(f'{what}: got {got!r}, want {want!r}')

    import datetime as dt
    text = T.build(T.read_tsv(T.FIX / 'screened.example.tsv'), T.Cache(T.FIX / 'cache', True), dt.date(2026, 12, 20))
    rows = list(csv.DictReader([l for l in text.splitlines() if not l.startswith('#')], delimiter='\t',
                               quoting=csv.QUOTE_NONE))
    by = {st: [r['ticker'] for r, s, _, _ in rows_under(rows, None) if s == st] for st in ('fail', 'pass', 'unknown')}
    expect('stored statuses', by, {'fail': ['EX-BBB'], 'pass': ['EX-AAA'],
                                   'unknown': ['EX-CCC', 'EX-DDD', 'EX-EEE', 'EX-FFF', 'EX-GGG', 'EX-HHH']})
    # a company that passes cmda on every bound, then one fact changed at a time
    clean = dict({c: T.NF for c in T.COLUMNS}, total_assets='1000@Assets', cash='10@Cash', liabilities='100@Liabilities',
                 total_debt='50@combined', ppe='900@PropertyPlantAndEquipmentNet', revenue='500@Revenues',
                 interest_income='1@InvestmentIncomeInterest')
    open_revenue = Standard('derayah-opportunistic')
    expect('the clean company passes', open_revenue.apply(clean)[0], 'pass')
    expect('interest income not read is never a pass', open_revenue.apply(dict(clean, interest_income=T.NF))[0], 'unknown')
    pct = dict(clean, **{p: T.NR for p in T.PCTS})
    expect('no percentage, nothing to say', bare_percentages(dict(pct, total_debt=T.NF, cash=T.NF)), [])
    expect('a percentage with its amount', bare_percentages(dict(pct, debt_spot_pct='65.9', cash_spot_pct='40')), [])
    bare = bare_percentages(dict(pct, debt_avg36_pct='65.9', total_debt=T.NF, cash_spot_pct='40', cash=T.NF))
    expect('a percentage with no amount is said, for debt and for cash', [x.split()[2] for x in bare], ['debt', 'cash'])
    whole = Standard('ftse-yasaar')                      # its income test divides by total revenue
    big = dict(clean, interest_income='100@InvestmentIncomeInterest')
    expect('interest over the limit of whole revenue fails', (whole.apply(big)[0], kind_of(whole.apply(big)[1])), ('fail', 'income'))
    part = dict(big, revenue='500@RevenueFromContractWithCustomerExcludingAssessedTax')
    expect('contract revenue alone proves no fail', whole.apply(part)[0], 'unknown')
    cm = {r['ticker']: (st, k) for r, st, k, _ in rows_under(rows, 'cmda-maldives')}
    expect('cmda: everything bounded within its limits', cm.get('EX-AAA'), ('pass', ''))
    expect('cmda: cash read is within, the most the facts allow is not', cm.get('EX-DDD'), ('unknown', 'not_read'))
    under = {r['ticker']: (st, k) for r, st, k, _ in rows_under(rows, 'psx-meezan')}
    expect('psx: an open term of the standard never reads as a pass', under.get('EX-AAA'), ('unknown', 'not_read'))
    expect('psx: debt over on the smallest amount', under.get('EX-BBB'), ('fail', 'debt'))
    expect('psx: liabilities alone never prove a fail', under.get('EX-DDD'), ('unknown', 'not_read'))
    expect('psx: nothing read', under.get('EX-FFF'), ('unknown', 'not_read'))
    nearly = dict(clean, ppe='600@PropertyPlantAndEquipmentNet', goodwill='10@Goodwill')
    cmda = Standard('cmda-maldives')
    expect('trade receivables are taken off the most that can be cash',
           cmda.apply(dict(nearly, receivables='380@AccountsReceivableNetCurrent'))[0], 'pass')
    expect('a receivables line that may hold notes is not',
           cmda.apply(dict(nearly, receivables='380@ReceivablesNetCurrent'))[0], 'unknown')
    st, why = Standard('islamicly').apply(rows[0])
    expect('a market-value standard is not computed', (st, 'no price' in why[0]), ('unknown', True))
    with tempfile_table(text) as p:
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            main(['list', '--status', 'fail', '--table', p])
        out = buf.getvalue()
        expect('list --status fail', ('1 companies: 1 fail' in out, 'EX-AAA' in out), (True, False))
        expect('the notice is printed', T.NOTICE[0] in out, True)
        expect('the cash default is said', 'ALL cash is counted' in out, True)
    share = dict(rows[0], ticker='EXAB-B')
    head = '\t'.join(T.COLUMNS)
    with tempfile_table(head + '\n' + '\t'.join(share[c] for c in T.COLUMNS) + '\n') as p:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = main(['show', 'exab.b', '--table', p])
        expect('a share class typed with a dot is found', (code, 'EXAB-B' in buf.getvalue()), (0, True))
    if fails:
        for f in fails:
            print(' ', f)
        print(f'selftest FAIL ({len(fails)})')
        return 1
    print('selftest ok: list, filter and a second standard on the invented companies')
    return 0


def tempfile_table(text):
    import contextlib, tempfile

    @contextlib.contextmanager
    def cm():
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 't.tsv'
            p.write_text(text, encoding='utf-8')
            yield str(p)
    return cm()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
