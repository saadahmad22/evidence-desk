#!/usr/bin/env python3
"""scripts/screen_to_evidence.py: step 4 of the S job (DESIGN.md §1.6, design/profiles.md §3). Zero model tokens, no network.

Reads what `scripts/sec_balance_sheet_screen.py --out-dir DIR` wrote (DIR/<TICKER>.json) and turns it into
  * E-lines: every balance-sheet row the screen counted (and every row it left to read) becomes one evidence line. A value the
    screen took from an XBRL fact (`via` xbrl_fact: the statement page does not print it) cites the screen's `source` page and
    quotes its record instead; with no such source the run stops (never an invented quote, never a dropped debt)
        [E3] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=<R page> quote="<caption> <value as printed>" value=<dollars> subject=<ticker> as_of=<period>
    the quote is the caption and the value as the statement printed it (the dollar value divided by the statement's scale);
  * a ⟨CALC:...⟩ for each sum and each ratio, computed here from those E-lines and rechecked by `recheck`;
  * the typed gaps (N/A·...) the screen left: a ticker it could not read, a row to read, no price, no debt row;
  * one company record per ticker for criteria/evaluate.py, carrying only what the E-lines support.

Nothing here decides a verdict and nothing invents a number: a figure with no E-line is a typed N/A. Market-value tests are
`N/A·NOTOOL` here (scripts/run_s.py adds them when INPUTS/prices.csv exists); the ratios printed are of TOTAL ASSETS and
labelled so, never DIC's. `recheck` also reads the price lines: `[Un]` is a row of the operator's own file.

  screen_to_evidence.py IN_DIR --out-dir OUT [--start N]     writes OUT/evidence.md and OUT/screen.json; exit 0, 1 on any error
  screen_to_evidence.py --judge SET OUT                     each ticker's tests under one set, with figure, limit and result in words, from OUT/screen.json (inputs of `--facts`)
                                                           and OUT/<TICKER>.business.json (`business_reading.py check`) where there is one,
                                                           and OUT/<TICKER>.revenue.json (`revenue_reading.py check`) beside it
        ... --judge SET OUT --price CLOSE                   (several companies: --price TICKER:CLOSE, once each) the last close you give, times the share count on the filing's cover: it can fail a test against the
                                                           company's market value, never pass one (a pass takes INPUTS/prices.csv and scripts/run_s.py)
  screen_to_evidence.py --recheck OUT                        recompute every sum and ratio from the E-lines; exit 0 or 1
  screen_to_evidence.py --selftest [--mutant NAME]           one planted defect per rule; a mutant must make it print `selftest FAIL`
An unreadable, empty or malformed input is an error, never an empty report.
"""
import atexit
import json
import re
import shutil
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import business_reading  # noqa: E402  which activities a set tests against the main business
import revenue_reading  # noqa: E402  the ways to divide a revenue row that holds only listed activities
import verify_citations  # noqa: E402  the match rule the run's own check applies

MUTANT = None
MODULE = 'input.sec-filings@0.1.0'
COUNTED = {('asset', 'interest_bearing'): 'ib', ('liability', 'debt'): 'debt', ('liability', 'hybrid'): 'hybrid',
           ('equity', 'hybrid'): 'hybrid', ('liability', 'finance_lease'): 'finance_lease', ('liability', 'lease'): 'lease_unspecified'}
REVIEW = {('asset', 'review'), ('liability', 'review')}
SHOWN = {('liability', 'operating_lease')}              # printed, never counted under DIC (blocks.json B1 excluded_lines)
EVAL_LINES = {'ib': 'deposits_interest_bearing', 'debt': 'loans', 'hybrid': 'hybrid', 'finance_lease': 'finance_lease',
              'lease_unspecified': 'lease_unspecified'}
FACT_INPUTS = ('book_equity', 'book_equity_total', 'exp_interest')          # sec_balance_sheet_screen.py --facts
INTEREST_TAGS = ('InvestmentIncomeInterest', 'InterestIncomeOther', 'InterestIncomeOperating')     # sec_balance_sheet_screen.py income_facts
CLEARED = 'no listed activity found (a term the set leaves open keeps this from PASS)'
NOTOOL = 'N/A·NOTOOL (no INPUTS/prices.csv: the market-value tests are not decided here; SETUP.md, the price file)'


class InputError(Exception):
    pass


def printed(value, scale):
    """The value as the statement printed it: dollars divided by the statement's scale, with thousands separators."""
    x = value / scale
    return f'{x:,.0f}' if abs(x - round(x)) < 1e-9 else f'{x:,.3f}'.rstrip('0').rstrip('.')


def page_quote(row, value, scale, name=None):
    """What the statement page prints for this row. The row's own printed words where the screen file holds them and their last number is
    this value (a row blank in this period prints its caption alone); a file from an older version: the caption and the number."""
    said, name = (row or {}).get('printed') or '', name or row['caption']
    if said and MUTANT != 'quote_rebuilt':
        import sec_balance_sheet_screen as sbs
        last = re.search(r'\(?-?[\d,.]+\)?$', said)
        if value == 0 and (row or {}).get('value_column_blank'):
            return said
        if last and sbs.num(last.group(0)) is not None and abs(abs(sbs.num(last.group(0))) * scale - abs(value)) <= 1e-6 * max(1.0, abs(value)):
            return said
    return f'{name} {printed(value, scale)}'


def eline(eid, url, quote, value, subject, as_of, more=''):
    q = quote.replace('"', "'")
    shown = f'{value:.6f}'.rstrip('0') if more and value % 1 else f'{value:.0f}'      # an amount per share keeps its cents
    return (f'[{eid}] tool=script module={MODULE} kind=filing access=public url={url} quote="{q}" '
            f'value={shown} subject={subject} as_of={as_of}{more}')


def _carries(x):
    """The fact's XBRL element holds its tag and its value; a record of SEC's concept service holds its value, and its URL the tag."""
    c = re.fullmatch(r'"end":"\d{4}-\d\d-\d\d","val":(-?\d+(?:\.\d+)?)', x.get('quote') or '')
    if c:
        if MUTANT == 'concept_unchecked':
            return True
        return float(c.group(1)) == x['value'] and (x.get('url') or '').endswith(f'/{x["tag"].split(":")[-1]}.json')
    m = re.fullmatch(r'<(?:[\w.-]+:)?([\w.-]+)\b[^>]*>\s*(-?\d+(?:\.\d+)?)\s*</[^>]+>', x.get('quote') or '')
    return bool(m) and m.group(1) == x['tag'].split(':')[-1] and float(m.group(2)) == x['value']


# ------------------------------------------------------------------ interest income as a share of revenue: a floor of the income test (B3)
COLUMN = re.compile(r'(\d+) Months? Ended (\w{3})\w*\.? (\d{1,2}), (\d{4})')          # a period column as the SEC's page names it
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
NOT_GROSS = re.compile(r'\b(net|expenses?|dividends?|other|before|tax(es)?|and|fees?|gains?|loss(es)?)\b', re.I)      # more than interest, or less than all of it
ONLY_REVENUE = re.compile(r'(total )?(net )?(operating )?(revenues?|sales)(, net| \(net\))?', re.I)
TOTAL_REVENUE = re.compile(r'total (net )?(operating )?(revenues?|sales)\b', re.I)
PART_YEAR = 'BORDERLINE (part of a year)'


def tag_words(tag):
    return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', (tag or '').split(':')[-1])


def column_period(label):
    """(months, 'YYYY-MM-DD') of a column label, or (0, None)"""
    m = COLUMN.match(label or '')
    return (int(m[1]), f'{m[4]}-{MONTHS.index(m[2]) + 1:02d}-{int(m[3]):02d}') if m and m[2] in MONTHS else (0, None)


def is_gross(l):
    """True when a row's own caption and tag say it is interest income and nothing else"""
    own = (l['tag'] or '').split(':')[-1] in INTEREST_TAGS and MUTANT != 'tag_name_as_words'      # "InterestIncomeOther" is interest from other assets, not other income
    return bool(l['class'] == 'interest_income' and re.match(r'(total )?interest (income\b|\(income\))', l['caption'], re.I)
                and not NOT_GROSS.search(l['caption'] + ('' if own else ' | ' + tag_words(l['tag']))))


def fact_months(f):
    return round((date.fromisoformat(f['end']) - date.fromisoformat(f['start'])).days / 30.4)


def income_floor(r):
    """(interest, revenue, '') for the newest period, or (None, None, why not). Interest income is one part of the income a set counts, so
    its share of revenue can break a limit and can never keep one. On the income statement both rows are taken only when their own caption
    and tag say what they are: a row that is net, or holds dividends or fees too, is not interest income; revenue is the row that calls
    itself the total, or the only revenue row there is, and no other revenue row is larger. Where the statement prints no such interest
    row, the figure the filing tags as interest income (`income_facts`, often in a note) is used, against revenue over the same months.
    A row has a caption; a tagged fact has a quote and a start."""
    inc = r.get('income_statement') or {}
    if any('IFRS captions' in str(c) for c in r.get('checks') or []):
        return None, None, 'N/A·CONFLICT: a foreign form: read the income statement'
    if not inc.get('scale') or not (r.get('evidence') or {}).get('income_statement'):
        return None, None, 'N/A·NOTFOUND: no income statement was read'
    label = (inc.get('columns') or [''])[0]
    months, ends = column_period(label)
    if ends != r.get('period') and MUTANT != 'column_unchecked':
        return None, None, f'N/A·REVIEW: the first column of the income statement ("{label[:60]}") does not end on the balance-sheet date {r.get("period")}'
    now = [dict(l, value=(l.get('values') or [None])[0]) for l in inc.get('lines') or []]
    named = [l for l in now if l['class'] in ('interest_income', 'interest_net', 'investment_income') and l['value']]
    gross = [l for l in named if l['value'] > 0 and (is_gross(l) or MUTANT == 'net_as_gross')]
    rev = [l for l in now if l['class'] == 'revenue' and l['value'] and l['value'] > 0 and
           not re.match(r'sales (and|&) (marketing|promotion|distribution)|sales, (general|marketing)', l['caption'], re.I)]      # an expense
    whole = [l for l in rev if 'Interest Expense' not in tag_words(l['tag']) and
             (TOTAL_REVENUE.match(l['caption']) or l['tag'] == 'us-gaap:Revenues' or (len(rev) == 1 and ONLY_REVENUE.fullmatch(l['caption'].strip())))]
    top = max(whole, key=lambda l: l['value'], default=None)
    if MUTANT == 'part_as_revenue' and rev:
        top = min(rev, key=lambda l: l['value'], default=None)
    elif top and top['value'] < max(l['value'] for l in rev):
        top = None
    facts = r.get('income_facts') or {}
    totals = {(f['tag'], f['value']) for f in facts.get('revenue') or [] if months == fact_months(f)}
    if not top and rev:         # "Revenue" printed again under each segment: the largest, where the filing tags that amount for the whole company
        big = max(rev, key=lambda l: l['value'])
        if ONLY_REVENUE.fullmatch(big['caption'].strip(' :')) and ((big['tag'], big['value']) in totals or MUTANT == 'segment_as_total'):
            top = big
    if gross and top:
        return max(gross, key=lambda l: l['value']), top, ''
    # a tag the statement prints under a caption that says more, or less, than interest income is not interest income alone in this filing
    mixed = {l['tag'] for l in now if not is_gross(l)} if MUTANT != 'mixed_caption_taken' else set()
    noted = max((f for f in facts.get('interest') or [] if f['tag'] not in mixed), key=lambda f: f['value'], default=None)
    if noted:
        total = next((f for f in facts.get('revenue') or [] if f['tag'] == 'us-gaap:Revenues'), None)
        if top and (months == fact_months(noted) or MUTANT == 'months_unmatched'):
            return noted, top, ''
        if total and total['start'] == noted['start'] and total['value'] > 0 and total['value'] >= max((l['value'] for l in rev), default=0):
            return noted, total, ''
    if not gross and not noted:
        return None, None, 'N/A·REVIEW: ' + (f'the income statement prints "{named[0]["caption"][:80]}" (tag {(named[0]["tag"] or "none").split(":")[-1][:60]}), which is not interest income alone: read its note'
                                             if named else 'the income statement prints no interest income row and the filing tags none: it may sit inside another row, read the notes')
    if top:
        return None, None, f'N/A·REVIEW: interest income is tagged for {fact_months(noted)} months, the first column of the income statement covers {months}: read both'
    return None, None, 'N/A·REVIEW: ' + ('no revenue row of the income statement says it is the total: ' + '; '.join(l['caption'][:60] for l in rev[:4])
                                         if rev else 'the income statement prints no revenue row above zero')


def income_test(rec, set_id):
    """B3 of one record under one set, from interest income alone: FAIL where that alone breaks the limit in a yearly report,
    `PART_YEAR` where it does so in part of a year, else N/A·NOTFOUND: the set's other counted income is not read, so never a PASS."""
    x = rec.get('income')
    if not x:
        return 'N/A·NOTFOUND'
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'criteria'))
    import evaluate
    ev = evaluate.build([set_id], 'all', str(Path(evaluate.__file__).parent / 'sets'))
    co = dict(rec['company'], lines={'rev_interest': x['interest']}, revenue={'total': x['revenue'], 'other_income': None})      # other income: not read, not zero
    got = {t['block']: t['status'] for t in ev.run(co)['leads'][set_id].get('tests', [])}.get('B3')
    if MUTANT == 'floor_passes' and got == 'PASS':
        return got
    if got != 'FAIL':
        return 'N/A·NOTFOUND'
    return 'FAIL' if x['months'] >= 12 or MUTANT == 'quarter_fails' else PART_YEAR


# ------------------------------------------------------------------ liquid and non-liquid assets: the illiquid floor (B4), judged at both ends
MORE = re.compile(r'\bother (current |non-?current |long[- ]term )?assets|prepa(id|yment)|held[- ]for[- ]sale|discontinued|deposit|deferred|'
                  r'\bnotes?\b(?! \d)|\bloans?\b|unbilled|contract assets?|net investment|regulatory|financing', re.I)              # a row that holds something else too
MADE = re.compile(r'inventor(y|ies)\b|property(, plant,?)?( and|,)? (plant|equipment)|\bplant\b|properties and equipment|machinery|^(rental )?equipment\b|'
                  r'^(land|buildings?)\b|accumulated depreciation|construction (work )?in progress', re.I)
RIGHT = re.compile(r'right[- ]of[- ]use|operating lease assets', re.I)
UNSEEN = re.compile(r'goodwill|intangible|^capitali[sz]ed [^,;(]*software|^(internal[- ]use|computer) software', re.I)
OWED = re.compile(r'^((trade|accounts|customer|other|and|&)\b[ ,-]*)*receivables?\b', re.I)
MIXED_CASH = re.compile(r'\bother\b[^,;(]*\bassets|prepa(id|yment)|held[- ]for[- ]sale|receivable|inventor', re.I)
SAFE_CASH = re.compile(r'cash|time deposit|certificates? of deposit|treasury (bill|note|bond|securit)|commercial paper|money[- ]market|debt securit|held[- ]to[- ]maturity', re.I)
MAY_BE_SHARES = re.compile(r'marketable|equity|equities|crypto|digital asset|surrender', re.I)
# Money owed, lent or held, whatever it was paid for: "Equipment installment plan receivables" and "Due from sale of plant" are no equipment.
CLAIM = re.compile(r'receivabl|\bloans?\b|\bnotes?\b(?! \d)|\bdeposits?\b|\bescrow|\bdue from\b|\badvances?\b|prepa(id|yment)|\binvest(ment|ee)s?\b|\bventures?\b|'
                   r'affiliate|\bsecurit(y|ies)\b|\bbonds?\b|\bmortgages?\b|\b(funds?|trusts?|trustees?|cash)\b|crypto|digital assets?|held[- ]for[- ]sale', re.I)
# The total a block of rows adds up to counts only when its caption names equipment and nothing else: every word is one of these, one of the first line.
EQUIPMENT_NOUNS = frozenset('property properties plant plants equipment machinery'.split())
EQUIPMENT_WORDS = EQUIPMENT_NOUNS | frozenset('total net gross of the and in at for less after before accumulated provision depreciation amortization depletion cost service held future use '
                                              'utility nonutility non regulated electric gas water land buildings construction work progress'.split())
# A caption that names nothing ("In service", "Customers", "Licenses") under a standard tag that does: the company's own filing says there what
# the row is. Only names of the us-gaap list, and only those that hold one kind: a tag of the company's own making and "short-term investments"
# (shares may be in it) say nothing here. The one that joins equipment with a right of use counts where a set takes both as non-liquid.
TAGGED = (('made+right', re.compile(r'PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAsset(After|Before)AccumulatedDepreciationAndAmortization')),
          ('made', re.compile(r'(PublicUtilities)?PropertyPlantAndEquipment(?!.*(RightOfUse|HeldForSale|AndOther))\w*|Inventory(Net|Gross|FinishedGoods|WorkInProcess|RawMaterials)(?!.*(AndOther|Advances))\w*')),
          ('unseen', re.compile(r'Goodwill|IntangibleAssetsNetExcludingGoodwill|FiniteLivedIntangibleAssetsNet|IndefiniteLived(IntangibleAssetsExcludingGoodwill|LicenseAgreements|FranchiseRights|Trademarks|TradeNames)|CapitalizedComputerSoftwareNet')),
          ('liquid', re.compile(r'AccountsReceivableNet(Current|Noncurrent)?|ReceivablesNetCurrent|ContractWithCustomerReceivableAfterAllowanceForCreditLoss(Current|Noncurrent)?')))
DEBT_SECURITIES = re.compile(r'us-gaap:(AvailableForSaleSecuritiesDebtSecurities|DebtSecuritiesAvailableForSale|DebtSecuritiesHeldToMaturity|HeldToMaturitySecurities)\w*')
# what a set's own words call non-liquid. A set that lists what is LIQUID leaves goodwill and intangibles outside the list; AAOIFI's
# "tangible assets, benefits and rights" and Meezan's list of stock and fixed assets do not name them, so there they stay unsorted
NON_LIQUID = {'dic-screen': ('made', 'right', 'unseen'), 'dic-screen-plain': ('made', 'right', 'unseen'), 'sec-srilanka': ('made', 'right', 'unseen'),
              'aaoifi-ss21': ('made', 'right'), 'bisb-bahrain': ('made', 'right')}


def asset_kind(l):
    """'liquid', 'made', 'right', 'made+right', 'unseen' or None (not sorted) for one asset row; only a row whose caption says what it is is sorted"""
    c, t = l['caption'], tag_words(l.get('tag'))
    if l['class'] == 'interest_bearing':
        if DEBT_SECURITIES.fullmatch(l.get('tag') or '') and MUTANT != 'debt_tag_unread':
            c = re.sub(r'\bmarketable\b', '', c, flags=re.I)                    # "Marketable securities" tagged as debt securities holds no shares
        both = f'{c} | {t}'
        return 'liquid' if SAFE_CASH.search(both) and not MAY_BE_SHARES.search(both) and not MIXED_CASH.search(c) else None
    if l['class'] not in ('other', 'excluded') or (MORE.search(c) and MUTANT != 'mixed_sorted'):
        return None
    hits = [k for k, rx in (('made', MADE), ('right', RIGHT), ('unseen', UNSEEN), ('liquid', OWED)) if rx.search(c)]
    if len(hits) > 1:
        return None
    name = str(l.get('tag') or '')
    name = name.split(':')[-1] if name.startswith('us-gaap:') or MUTANT == 'own_tag_trusted' else ''
    said = next((k for k, rx in TAGGED if rx.fullmatch(name)), None)
    if 'made' in (hits or [said or ''])[0].split('+') and CLAIM.search(c) and MUTANT != 'claim_is_equipment':
        return None
    if hits:                                                  # the caption and the tag name two kinds: neither is taken
        return hits[0] if said is None or hits[0] in said.split('+') or MUTANT == 'tag_conflict_ignored' else None
    return said if not re.search(r'\bother\b', c, re.I) or MUTANT == 'other_row_by_tag' else None


def counted(kind, kinds):
    """does a set that calls `kinds` non-liquid take this row? A row of two kinds only where it names both"""
    return bool(kind) and (any if MUTANT == 'one_of_two_enough' else all)(k in kinds for k in kind.split('+'))


def under_equipment(rows, scale):
    """ids of rows printed one after the other that add up to a printed total of property, plant and equipment: "Transmission" and
    "Distribution" say nothing by themselves, their total does. The total's caption names equipment and nothing else; no row of the block is
    sorted as something else, or names a claim, a holding or a lease in its caption or tag"""
    import sec_balance_sheet_screen as sbs
    out, block = set(), []
    for l in rows:
        if l['class'] != 'subtotal':
            block += [l] if l['value'] else []
            continue
        words = set(re.findall(r'[a-z]+|\d+', re.sub(r'\(notes? \d+\)', '', l['caption'].lower())))
        total = asset_kind(dict(l, **{'class': 'other'})) == 'made' and (bool(words & EQUIPMENT_NOUNS) and words <= EQUIPMENT_WORDS or MUTANT == 'block_total_any')
        fits = abs(sum(x['value'] for x in block) - l['value']) <= sbs.rounding_room(len(block), l['value'], scale)
        plain = all(x['class'] == 'other' and x.get('via') != 'xbrl_fact' and asset_kind(x) in (None, 'made') for x in block)
        named = [f"{x['caption']} | {tag_words(x.get('tag'))}" for x in block]
        claim = any(CLAIM.search(c) or MORE.search(c) or re.search(r'\bleases?\b|\brou\b|right[- ]of[- ]use', c, re.I) for c in named) and MUTANT != 'block_claim_taken'
        if total and len(block) > 1 and (fits or MUTANT == 'block_unsummed') and (plain or MUTANT == 'block_mixed') and not claim:
            out |= {id(x) for x in block}
        block = []
    return out


def adds_up(lines, side, total, scale):
    """the rows of one side, subtotals left out, add up to its printed total: none is missing and none is counted twice"""
    import sec_balance_sheet_screen as sbs
    rows = [l['value'] for l in lines if l.get('side') == side and l['class'] != 'subtotal' and l['value'] and l.get('via') != 'xbrl_fact']
    return bool(rows and total) and abs(sum(rows) - total) <= sbs.rounding_room(len(rows), total, scale)


# a subtotal in doubt: settled for a side whose rows add up to its total
SUBTOTAL_DOUBT = re.compile(r'does not equal the rows above it|was treated as a subtotal because')


WHOLE_EQUITY = 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest'
OWN_EQUITY = {'StockholdersEquity', 'Equity', 'PartnersCapital', 'MembersEquity'}
MINORITY = re.compile(r'minority ?interest|non-?controlling', re.I)
BETWEEN = re.compile(r'temporary ?equity|mezzanine|redeemable', re.I)          # printed between the liabilities and the equity, and neither
EQUITY_PART = re.compile(r'^(CommonStock|PreferredStock|AdditionalPaidIn|RetainedEarnings|AccumulatedOtherComprehensive|AccumulatedDistributions|'
                         r'TreasuryStock|UnearnedESOP|CommonUnit|LimitedPartners|GeneralPartners)')


def liabilities_left(lines, ta, scale):
    """All liabilities of a balance sheet that prints no total of them: (the rows taken off total assets, amount, None), or (None, None, why).
    Total assets less all equity (minority interests in it) and less what stands between the two. Given only where the liability rows add up
    to the same amount: on 104 saved balance sheets that do print a total it gave that total 94 times, none 10 times, and never another."""
    name = lambda l: str(l.get('tag') or '').split(':')[-1]
    is_ = lambda rx, l: rx.search(f'{l["caption"]} {name(l)}')
    body = [l for l in lines if l.get('side') in ('liability', 'equity') and l['value'] and l.get('via') != 'xbrl_fact']
    equity = [l for l in body if name(l) == WHOLE_EQUITY]
    if not equity and (MUTANT == 'minority_forgotten' or not any(is_(MINORITY, l) for l in body)):
        equity = [l for l in body if name(l) in OWN_EQUITY]
    if len({l['value'] for l in equity}) != 1:
        return None, None, 'no single row of all equity to take off total assets'
    between = [l for l in body if is_(BETWEEN, l) and l['class'] != 'subtotal' and l is not equity[0]]
    off = {id(l) for l in between}
    owed = sum(l['value'] for l in body if l['side'] == 'liability' and l['class'] != 'subtotal' and id(l) not in off
               and name(l) not in OWN_EQUITY | {WHOLE_EQUITY} and not is_(MINORITY, l) and not EQUITY_PART.search(name(l)))
    less = [equity[0]] + (between if MUTANT != 'between_owed' else [])
    left = ta - sum(l['value'] for l in less)
    if abs(owed - left) > 2 * scale and MUTANT != 'left_unmatched':
        return None, None, f'its liability rows add up to {owed:,.0f}, total assets less equity is {left:,.0f}'
    return less, left, None


def floor_rule(set_id):
    """(comparator, threshold, divides by market value) of the set's illiquid floor, or None: the set has none"""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'criteria'))
    import evaluate
    st = evaluate.build([set_id], 'all', str(Path(evaluate.__file__).parent / 'sets')).sets[set_id].state
    if st('B4', 'threshold').value is None:
        return None
    return st('B4', 'comparator').value, st('B4', 'threshold').value, st('B4', 'denominator').value == 'market_value_plus_liabilities', st('B4', 'basis').value == 'liquid'


def floor_test(rec, set_id):
    """The illiquid floor and the par rule of one record under one set, or None: no such test, or nothing read. Every asset row is
    liquid, non-liquid or not sorted. The engine judges twice, with the unsorted rows all liquid and all non-liquid; a result counts
    only where both agree. -> {'floor', 'par' (None: the set has no par rule), 'low', 'high': (share, expr), 'open': [captions]}"""
    x, rule = rec.get('assets'), floor_rule(set_id)
    if not x or not rule:
        return None
    import evaluate
    ev = evaluate.build([set_id], 'all', str(Path(evaluate.__file__).parent / 'sets'))
    ta, kinds, rows = rec['company']['total_assets'], NON_LIQUID.get(set_id, ('made',)), x['rows']
    less = [r for r in rows if r['kind'] is None and r['value'] < 0]              # an allowance no row claims: taken from both ends
    hard = [r for r in rows if counted(r['kind'], kinds)] + less
    soft = [r for r in rows if r['kind'] == 'liquid'] + (less if MUTANT != 'allowance_dropped' else [])
    low, high = sum(r['value'] for r in hard), ta - sum(r['value'] for r in soft)
    if low < 0:                                               # depreciation of a row that is not sorted: the least there can be is none
        hard, low = [], 0.0
    if MUTANT == 'unsorted_nonliquid':
        low = high
    if MUTANT == 'unsorted_liquid':
        high = low
    spot, owed = (rec['company'].get('mcap') or {}).get('spot'), x['liabilities']

    def read(nl, price):
        co = dict(rec['company'], non_liquid=nl, price=price, shares=1, liabilities={'total': owed and owed['value']})
        return {t['test']: t['status'] for t in ev.run(co)['leads'][set_id].get('tests', []) if t['block'] == 'B4'}
    # the par rule per company, not per share: market value against net liquid assets. With no market value, a price of 0 passes only
    # where net liquid assets are below zero, and then every price passes
    a, b = read(low, spot or 0.0), read(high, spot or 0.0)
    out = {k: a.get(k) if a.get(k) == b.get(k) else 'N/A·REVIEW' for k in ('floor', 'b4b')}
    if out['b4b'] == 'FAIL' and not spot and MUTANT != 'no_price_fails':
        out['b4b'] = 'N/A·NOTOOL'
    if x['held'] and MUTANT != 'floor_open_ignored':
        out = {k: v and 'N/A·REVIEW' for k, v in out.items()}
    if x.get('held_owed') and MUTANT != 'owed_doubt_ignored':
        out['b4b'] = out['b4b'] and 'N/A·REVIEW'
        if rule[2] and MUTANT != 'owed_doubt_floor':              # a floor taken of market value and liabilities reads them too
            out['floor'] = 'N/A·REVIEW'
    if x['stale'] and MUTANT != 'floor_stale_passes':
        out = {k: 'BORDERLINE' if v == 'PASS' else v for k, v in out.items()}
    ids = lambda part: '+'.join(r['id'] for r in part) or '0'
    lo, hi = f'({ids(hard)})/{rec["ta_id"]}', f'({rec["ta_id"]}-({ids(soft)}))/{rec["ta_id"]}'
    return {'floor': out['floor'], 'par': out['b4b'], 'low': (low / ta, lo), 'high': (high / ta, hi),
            'open': [r['caption'] for r in sorted(rows, key=lambda r: -r['value']) if not counted(r['kind'], kinds + ('liquid',)) and r['value'] > 0]}


def need(d, key, where):
    if not isinstance(d, dict) or key not in d or d[key] in (None, ''):
        raise InputError(f'{where}: `{key}` is missing')
    return d[key]


def cover_count(r):
    """The share count a price may be multiplied with: one class, common shares in US dollars, no depositary shares; else why not"""
    sh = (r.get('shares_outstanding') or {}).get('values') or []
    said = ' '.join(map(str, r.get('checks') or []))
    no = ('the cover gave no count of its common shares' if not sh else 'its cover counts several share classes' if len(sh) > 1 and MUTANT != 'classes_added' else
          'its cover names depositary shares' if 'depositary shares' in said and MUTANT != 'depositary_priced' else
          'its statements are not in US dollars' if (r.get('balance_sheet') or {}).get('currency') != 'USD' and MUTANT != 'currency_mixed' else None)
    return {'na': no} if no else {'shares': sum(x['shares'] for x in sh), 'as_of': sh[0].get('as_of'), 'url': (r.get('evidence') or {}).get('cover')}


def convert_one(r, n, assets=True):
    """One ticker's screen JSON -> (record, next E number). Raises InputError on a malformed one."""
    tk = need(r, 'ticker', 'screen file')
    if 'error' in r:
        # no answer from the SEC is not "this company has no filing": it says nothing about the company
        na = 'N/A·NOTOOL' if r.get('unread') and MUTANT != 'outage_is_nofiling' else 'N/A·NOFILING'
        why = 'the SEC did not answer, so its filing was not read (this is not "no filing"; run again): ' if na == 'N/A·NOTOOL' else ''
        return ({'ticker': tk, 'status': na, 'gaps': [f'{na}: {why}{str(r["error"])[:160]}'], 'elines': [],
                 'calcs': [], 'company': None, 'checks': []}, n)
    ev = need(r, 'evidence', tk)
    url = need(ev, 'balance_sheet', f'{tk}.evidence')
    bs = need(r, 'balance_sheet', tk)
    scale = float(need(bs, 'scale', f'{tk}.balance_sheet'))
    if scale <= 0:
        raise InputError(f'{tk}: scale {scale} is not positive')
    as_of = need(r, 'period', tk)
    lines = need(r, 'lines', tk)
    ta = need(r, 'total_assets', tk)
    elines, calcs, gaps, groups, rows, known = [], [], [], {}, [], {}

    def add(caption, value, row=None):
        nonlocal n
        if row and row.get('factors'):                      # shares times the amount per share: two records, and the sum cites their product
            ids = []
            for x in row['factors']:
                if MUTANT != 'factor_unsourced' and not (x.get('url') and _carries(x)):
                    raise InputError(f'{tk}: {caption}: an XBRL value with no source record that carries it; run the screen again')
                elines.append(eline(f'E{n}', x['url'], x['quote'], x['value'], tk, as_of, f' tag={x["tag"]}'))
                ids.append(f'E{n}')
                n += 1
            return '*'.join(ids)
        part = (row or {}).get('left_of')                     # what one amount of the data file holds over rows named before it: its own record, and the sum says the rest
        if part:
            over = [lines[i] for i in part['less']]
            if MUTANT != 'left_unchecked' and (any(id(l) not in known for l in over) or abs(part['value'] * part['times'] - sum(l['value'] for l in over) - value) > max(1.0, 1e-9 * abs(value))):
                raise InputError(f'{tk}: {caption}: the amount left over does not follow from the rows it names; run the screen again')
            own = add(caption, part['value'], {k: v for k, v in row.items() if k != 'left_of'})
            return '(' + '-'.join([own if part['times'] == 1 else f'{own}*{part["times"]:.10g}'] + [known[id(l)] for l in over]) + ')'
        eid = f'E{n}'
        n += 1
        page, quote = url, page_quote(row, value, scale, caption)          # the statement page and what it prints
        if row and row.get('via') == 'xbrl_fact' and MUTANT != 'xbrl_on_face':
            src = row.get('source') or {}
            page, quote, said = src.get('url'), src.get('quote') or '', src.get('income_row')
            if said:                                          # the filing tags it under a name of its own: the page of the income statement prints it
                quote = page_quote(said, value, float(said['scale']))
            if MUTANT != 'xbrl_unsourced' and not (said and page == ev.get('income_statement') or page and _carries({'tag': row.get('tag') or '', 'value': value, 'quote': quote, 'url': page})):
                raise InputError(f'{tk}: {caption}: an XBRL value with no source record that carries it; run the screen again')
        blank = value == 0 and (row or {}).get('value_column_blank') and MUTANT != 'blank_unsaid'      # its quote is the caption alone: say why
        elines.append(eline(eid, page, quote, value, tk, (row or {}).get('as_of') or as_of, ' note="blank in this column"' if blank else ''))
        return eid

    ta_id = add('Total assets', ta, {'printed': (r.get('totals_printed') or {}).get('total_assets')})
    for l in lines:
        key = (l.get('side'), l.get('class'))
        if key in COUNTED:
            eid = add(l['caption'], l['value'], l)
            g = COUNTED[key]
            if MUTANT == 'review_counted':
                pass
            groups.setdefault(g, []).append((eid, l['value']))
            rows.append((eid, l['caption'], g))
            known[id(l)] = eid
        elif key in REVIEW:
            eid = add(l['caption'], l['value'], l)
            if key[0] == 'liability':
                known[id(l)] = eid
            gaps.append(f'N/A·REVIEW: {l["caption"]} [{eid}] is a row to read in the filing\'s note before it is counted'
                        + (': it is owed to former owners out of future tax savings, and whether that counts as debt is for your own rule'
                           if re.search(r'tax receivable|\btra\b', l['caption'], re.I) else ''))
            if MUTANT == 'review_counted':
                groups.setdefault('ib' if key[0] == 'asset' else 'debt', []).append((eid, l['value']))
        elif key in SHOWN:
            eid = add(l['caption'], l['value'], l)
            gaps.append(f'not counted: {l["caption"]} [{eid}] is an operating lease (never in the DIC debt numerator)')
    facts, fact_calcs = {}, []                                  # --facts: equity and interest expense, each from its own XBRL record
    for name in FACT_INPUTS if 'fact_inputs' in r else ():
        d = r['fact_inputs'].get(name) or {'na': 'N/A·NOTFOUND: the screen file has no entry for it'}
        if 'na' in d:
            gaps.append(f'{d["na"]} [{name}]')
            continue
        expr = ''
        for sign, x in d['parts']:
            if not (x.get('url') and _carries(x)):
                raise InputError(f'{tk}: {name}: an XBRL fact with no record that carries it; run the screen again')
            elines.append(eline(f'E{n}', x['url'], x['quote'], x['value'], tk, x['end'],
                                f' tag={x["tag"]} period={x["start"] + ".." if x.get("start") else ""}{x["end"]}'))
            expr += ('-' if sign < 0 else '+' if expr else '') + f'E{n}'
            n += 1
        facts[name] = d['value'] if MUTANT != 'fact_invented' else d['value'] + 1
        fact_calcs.append({'name': name, 'expr': expr, 'value': facts[name]})
        if d.get('note'):
            gaps.append(f'{name}: {d["note"]}')
    interest, revenue, why = income_floor(r)
    income = None
    if interest:
        ids, iscale = [], float(r['income_statement']['scale'])
        for l in (interest, revenue):
            ids.append(f'E{n}')
            if 'quote' in l:
                if not (l.get('url') and _carries(l)):
                    raise InputError(f'{tk}: {l.get("tag")}: an XBRL fact with no record that carries it; run the screen again')
                elines.append(eline(f'E{n}', l['url'], l['quote'], l['value'], tk, l['end'], f' tag={l["tag"]} period={l["start"]}..{l["end"]}'))
            else:
                elines.append(eline(f'E{n}', ev['income_statement'], page_quote(l, l['value'], iscale), l['value'], tk, as_of))
            n += 1
        income = {'interest': interest['value'], 'revenue': revenue['value'], 'ids': ids,
                  'months': next((fact_months(l) for l in (interest, revenue) if 'quote' in l), column_period(r['income_statement']['columns'][0])[0])}
        fact_calcs.append({'name': 'interest_income_over_revenue', 'expr': f'{ids[0]}/{ids[1]}', 'value': interest['value'] / revenue['value']})
    elif 'income_statement' in r:
        gaps.append(f'{why} [interest income over revenue]')
    if 'exp_interest' in facts:
        gaps.append('N/A·NOTFOUND: a test of interest expense against revenue is not decided here '
                    '(give `revenue` only together with its interest income and other counted lines: a line left out reads as zero)')
    sorted_rows = None
    if assets and any('IFRS captions' in str(c) for c in r.get('checks') or []):
        gaps.append('N/A·CONFLICT: a foreign form: read the balance sheet [non-liquid assets]')
    elif assets:
        import run_s                                            # its table says which open check leaves the asset side unread
        checks = [str(c) for c in r.get('checks') or []]
        stale = [c for c in checks if c.startswith('the latest statement is')]
        sorted_rows = {'rows': [], 'liabilities': None, 'stale': stale,
                       'held': [c[:120] for c in checks if c not in stale and 'B2' in run_s.undecided(c, True) and not c.startswith('life insurance')]}
        doubts = [c for c in sorted_rows['held'] if SUBTOTAL_DOUBT.search(c)]
        if doubts and (adds_up(lines, 'asset', ta, scale) or MUTANT == 'sum_unchecked'):      # a subtotal in doubt says nothing about these rows then
            sorted_rows['held'] = [c for c in sorted_rows['held'] if c not in doubts]
            # the price test also reads what is owed: `liabilities_left` adds the rows up itself where no total is printed
            if r.get('total_liabilities') and not adds_up(lines, 'liability', r['total_liabilities'], scale):
                sorted_rows['held_owed'] = doubts
        equipment = under_equipment([l for l in lines if l.get('side') == 'asset'], scale)
        for l in lines:
            if l.get('side') != 'asset' or l.get('class') == 'subtotal' or not l['value']:
                continue
            if l.get('via') == 'xbrl_fact' and MUTANT != 'fact_is_a_row':         # tagged in the filing, no row of the balance sheet: it may be inside one
                continue
            kind_ = asset_kind(l) or ('made' if id(l) in equipment else None)
            eid = known.get(id(l)) or (add(l['caption'], l['value'], l) if kind_ or l['value'] < 0 else None)
            sorted_rows['rows'].append({'id': eid, 'caption': l['caption'][:70], 'value': l['value'], 'kind': kind_})
        if r.get('total_liabilities'):
            sorted_rows['liabilities'] = {'id': add('Total liabilities', r['total_liabilities'], {'printed': (r.get('totals_printed') or {}).get('total_liabilities')}), 'value': r['total_liabilities']}
        else:
            less, left, why = liabilities_left(lines, ta, scale)
            if less:
                expr = '-'.join([ta_id] + [known.get(id(l)) or add(l['caption'], l['value'], l) for l in less])
                calcs.append({'name': 'total_liabilities', 'expr': expr, 'value': left})
                sorted_rows['liabilities'] = {'id': f'({expr})', 'value': left}
            else:
                sorted_rows['no_liabilities'] = why
    for c in r.get('checks') or []:
        gaps.append(f'screen check: {str(c)[:200]}')
        if str(c).startswith('finance-lease XBRL lookup failed'):
            gaps.append('N/A·NOTOOL: finance leases were not read: the debt sum and its ratio may be short of them')
    gaps.append(f'market-value tests: {NOTOOL}')
    # no `main_activity`: the screen reads statements, not what the company does, and "other" would be read as a finding (never a pass)
    company = {'total_assets': ta, 'lines': {}, **({'main_activity': 'other'} if MUTANT == 'business_assumed' else {}), 'about': f'{tk}: from the screen, E-lines {ta_id}..E{n - 1}'}
    ids = lambda g: [e for e, _ in groups.get(g, [])]
    for g, rows_g in sorted(groups.items()):
        s = sum(v for _, v in rows_g)
        calcs.append({'name': f'{g}_total', 'expr': '+'.join(ids(g)), 'value': s})
        company['lines'][EVAL_LINES[g]] = s
    calcs += fact_calcs
    held = None
    if facts or MUTANT != 'rows_need_facts':
        import run_s                                            # its table says which open check leaves which test undecided (it imports this file)
        put = lambda lines: dict(company, lines=dict(lines, **{k: v for k, v in facts.items() if k.startswith('exp_')}),
                                 **{k: v for k, v in facts.items() if not k.startswith('exp_')})
        still = [str(c)[:120] for c in r.get('checks') or [] if 'IFRS captions' in str(c) or run_s.undecided(str(c))]
        more = {}
        for l in lines:
            if (l.get('side'), l.get('class')) in REVIEW:
                k = run_s.REVIEW_AS[l['side']]
                more[k] = more.get(k, 0) + l['value']
        if (still or more) and MUTANT != 'open_ignored':
            held = {'low': put(company['lines']), 'high': put({k: company['lines'].get(k, 0) + more.get(k, 0) for k in {**company['lines'], **more}}), 'open': still,
                    **({} if facts else {'tests': ['B1', 'B2']})}      # with no fact read, the rows and checks speak of debt and cash alone, never of the business
            if facts:
                gaps.append(f'{", ".join(facts)}: printed above and not put in the company file, where a row still to read would count as zero: '
                            'judge with `screen_to_evidence.py --judge <set>` (both ways; an open check is never a pass)')
        else:
            company = put(company['lines'])
    for g in ('debt', 'ib'):
        if g not in groups:
            gaps.append(f'N/A·NOROWS: the balance sheet prints no {"debt" if g == "debt" else "interest-bearing asset"} row counted here')
    num_ids = [e for g in ('debt', 'hybrid', 'finance_lease', 'lease_unspecified') for e in ids(g)]
    if len(num_ids) > len(ids('debt')) and MUTANT != 'debt_in_parts':          # leases or preferred stock too: the whole sum has its own line
        calcs.append({'name': 'debt_counted', 'expr': '+'.join(num_ids),
                      'value': sum(v for g in ('debt', 'hybrid', 'finance_lease', 'lease_unspecified') for _, v in groups.get(g, []))})
    if num_ids:
        calcs.append({'name': 'debt_numerator_over_total_assets', 'expr': f'({"+".join(num_ids)})/{ta_id}',
                      'value': sum(v for g in ('debt', 'hybrid', 'finance_lease', 'lease_unspecified') for _, v in groups.get(g, [])) / ta,
                      'note': 'of TOTAL ASSETS, information only: DIC divides by market capitalisation'})
    if ids('ib'):
        calcs.append({'name': 'interest_bearing_over_total_assets', 'expr': f'({"+".join(ids("ib"))})/{ta_id}',
                      'value': sum(v for _, v in groups['ib']) / ta,
                      'note': 'of TOTAL ASSETS, information only: DIC divides by market capitalisation'})
    if MUTANT == 'invented':
        calcs.append({'name': 'invented', 'expr': ta_id, 'value': ta * 1.01})
    return ({'ticker': tk, 'status': 'READ', 'as_of': as_of, 'elines': elines, 'calcs': calcs, 'gaps': gaps,
             'company': company, 'checks': list(r.get('checks') or []), 'ta_id': ta_id, 'count': cover_count(r),
             **({'income': income} if income else {}), **({'assets': sorted_rows} if sorted_rows else {}), **({'held_inputs': held} if held else {})}, n)


def read_inputs(in_dir):
    d = Path(in_dir)
    files = sorted(d.glob('*.json')) if d.is_dir() else []
    if not files:
        raise InputError(f'{in_dir}: no <TICKER>.json files (an unreadable or empty input is an error, never a pass)')
    out = []
    for f in files:
        try:
            out.append(json.loads(f.read_text(encoding='utf-8')))
        except (OSError, ValueError) as e:
            raise InputError(f'{f.name}: unreadable ({type(e).__name__})')
    return out


def convert(results, start=1, assets=False):
    """assets: also sort the asset rows for the illiquid floor (B4), each with its E-line; off for a set that has no such test"""
    n, recs = start, []
    for r in results:
        rec, n = convert_one(r, n, assets)
        recs.append(rec)
    return recs


def render_evidence(recs, sub='###'):
    out = ['## Evidence (S job; every number below is a script reading of a filing, `tool=script`)', '']
    for rec in recs:
        out.append(f'{sub} {rec["ticker"]}: {rec["status"]}' if sub else f'**{rec["ticker"]}: {rec["status"]}**')
        out += rec['elines']
        for c in rec['calcs']:
            v = c['value']
            if c['name'] in FACT_INPUTS:                        # an amount, also when it is small, zero or below zero
                out.append(f'⟨CALC:{c["expr"]}⟩ {c["name"]} = {v:,.0f}')
                continue
            out.append(f'⟨CALC:{c["expr"]}⟩ {c["name"]} = {v:,.0f}' if abs(v) >= 10 and c['name'] != 'interest_income_over_revenue' else f'⟨CALC:{c["expr"]}⟩ {c["name"]} = {100 * v:.1f}%')
        out += [f'- {g}' for g in rec['gaps']]
        out.append('')
    return '\n'.join(out)


# ------------------------------------------------------------------ recheck: every CALC from its E-lines alone
EL = re.compile(r'^\[([EU]\d+)\].*?\bvalue=(-?\d+(?:\.\d+)?)\b')
CALC = re.compile(r'^⟨CALC:([^⟩]+)⟩ (\S+) = (-?[\d,.]+)(%?)\s*$')


def recheck_text(text):
    vals, errs, n = {}, [], 0
    for ln in text.splitlines():
        m = EL.match(ln)
        if m:
            vals[m.group(1)] = float(m.group(2))
    for ln in text.splitlines():
        m = CALC.match(ln)
        if not m:
            continue
        n += 1
        expr, name, shown, pct = m.groups()
        try:
            got = eval(re.sub(r'[EU]\d+', lambda t: repr(vals[t.group(0)]), expr), {'__builtins__': {}}, {})
        except (KeyError, SyntaxError, ZeroDivisionError):
            errs.append(f'{name}: ⟨CALC:{expr}⟩ cites an E-id with no E-line (or is not arithmetic)')
            continue
        want = float(shown.replace(',', ''))
        have = round(got * 100, 1) if pct else round(got)
        if abs(have - want) > (0.05 if pct else 0.5) and MUTANT != 'recheck_blind':
            errs.append(f'{name}: the line says {shown}{pct}, its E-lines give {have:,}{pct}')
    if not n:
        errs.append('no ⟨CALC⟩ line found: an empty recheck is not a pass')
    return errs


def worst(b4):
    """one status for the block: its floor and, where the set has one, its par rule; the first that is not a pass speaks"""
    got = [v for v in (b4['floor'], b4['par']) if v]
    return next((v for want in ('FAIL', 'BORDERLINE', 'N/A') for v in got if v.startswith(want)), 'PASS')


def why(got, seen, set_id, said={}):
    """`--judge` in words: one line per test with the engine's own figure and limit, then the result. Three people who started at README read
    the bare "B1 BORDERLINE" of debt at 5% as an error, or judged by hand and called it a pass (2026-12-27)."""
    out, names = [], {'B7': 'what the company does'}
    for f in (Path(__file__).resolve().parent.parent / 'criteria' / 'sets' / set_id).glob('*/standard.md'):
        names.update({b: n.strip() for b, n in re.findall(r'^\| (B\d+\w*) \| ([^|]+) \|', f.read_text(encoding='utf-8'), re.M) if b != 'B7'})
    for b, v in got.items():
        texts = [t['basis'] for t in seen if t['block'] == b]
        pct = sorted({m.groups() for x in texts for m in re.finditer(r'(\d+(?:\.\d+)?)% against (\S+ \d+(?:\.\d+)?%)', x)}, key=lambda g: float(g[0]))
        fig = ' to '.join(dict.fromkeys((pct[0][0] + '%', pct[-1][0] + '%'))) + ', limit ' + pct[0][1] if pct and len({g[1] for g in pct}) == 1 else ''
        if b in said:
            say = said[b]
        elif v.startswith('FAIL') or v == 'PASS':
            say = v + (': ' + fig if fig else '')
        else:
            missing = next((m.group(1) for x in texts for m in [re.search(r'denominator (\w+)[^;]* not in this run', x)] if m), None)
            say = 'open, not a pass: ' + ('nobody has read yet what the company does, or the reading left it open (business_reading.py)' if v == 'ACTIVITY-UNRESOLVED' else v if v == CLEARED else 'it takes a reading of the business and of its revenue rows (business_reading.py, revenue_reading.py)' if b == 'B7' and not fig else fig + ' on what was read; something the set counts was not read, or has two readings' if fig else
                                          f'{missing.replace("_", " ")} was not read' if missing else 'not read, or not settled by what was read')
        out.append(f'  {b} ({names[b]}) {say}' if b in names else f'  {b} {say}')
    failed, held = [b for b, v in got.items() if v.startswith('FAIL')], [b for b, v in got.items() if not v.startswith('FAIL') and v != 'PASS']
    if failed and MUTANT != 'result_forgets_fail':
        out.append(f'  RESULT: not allowed under {set_id}, it fails {", ".join(failed)}')
    elif held and MUTANT != 'result_forgets_open':
        out.append(f'  RESULT: not decided under {set_id}. No test fails, and it is no pass while these are open: {", ".join(held)}')
    else:
        out.append(f'  RESULT: no test this script judges fails or is open under {set_id}; what the set asks beyond them is in its standard.md')
    return out


def judge(rec, set_id, seen=None):
    """{block: status} of one record under one set; `seen`, a list, takes each test the engine ran, with its reason. Rows still to read are counted and left out, and a difference is BORDERLINE; while a
    check is open no test reads PASS."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'criteria'))
    import evaluate
    ev = evaluate.build([set_id], 'all', str(Path(evaluate.__file__).parent / 'sets'))

    entries = (ev.sets[set_id].values.get('B7') or {}).get('entries')

    def read(co):
        got = {}                                             # a block with several tests: the one that holds or fails it speaks
        for t in ev.run(co)['leads'][set_id].get('tests', []):
            if seen is not None:
                seen.append(t)
            got.setdefault(t['block'], []).append(t['status'])
        if entries and 'B7' not in got and rec.get('business_read'):
            got['B7'] = [CLEARED]                            # the engine lists no line for a test an open term keeps from PASS: say it was read
            return {b: v[0] if b == 'B7' else evaluate.first_label(v) for b, v in got.items()}
        return {b: v[-1] if MUTANT == 'last_test_speaks' else evaluate.first_label(v) for b, v in got.items()}

    def asked_only(co):
        """A reading that was never asked about an activity this set tests against the main business can fail the company, never clear it."""
        got = read(co)
        if rec.get('business_read') and MUTANT != 'business_unasked' and business_reading.main_business(entries) - set(rec.get('business_asked') or []) \
                and not str(got.get('B7')).startswith('FAIL'):
            got['B7'] = 'ACTIVITY-UNRESOLVED'
        return got
    rows = rec.get('revenue_rows')

    def with_rows(co):
        """The findings with what the revenue rows hold: a FAIL only on what they hold at least, no PASS unless what they hold at most
        passes, BORDERLINE between the two. A row of two listed activities fails a test only when every way to divide it does."""
        if not rows:
            return asked_only(co)
        put = lambda lines: asked_only(dict(co, revenue=rows['revenue'], lines=dict(co['lines'], **lines)))
        got, least = put(rows['at_most']), put(rows['at_least'])
        fails = lambda found, b: str(found.get(b)).startswith('FAIL')
        left = [b for b in ('B3', 'B7') if fails(got, b) and not fails(least, b)] if rows['shared'] and MUTANT != 'shared_unread' else []
        for lines in revenue_reading.splits(rows) if left else ():
            found = put(lines)
            left = [b for b in left if fails(found, b)]
            if not left or MUTANT == 'one_split_fails':
                break
        least = dict(least, **{b: got[b] for b in left})
        for b in ('B3', 'B7'):
            if str(least.get(b)).startswith('FAIL'):
                got[b] = least[b]
            elif str(got.get(b)).startswith('FAIL') and MUTANT != 'at_most_fails':
                got[b] = 'BORDERLINE'
        return got
    h = rec.get('held_inputs')
    b3 = income_test(rec, set_id)
    floor = {'B3': b3} if not b3.startswith('N/A') else {}
    b4 = floor_test(rec, set_id)
    if b4:
        floor['B4'] = worst(b4)
    if not h:
        got = with_rows(rec['company'])
        return {**got, **floor, **({'B3': got['B3']} if str(got.get('B3')).startswith('FAIL') else {})}
    low, high = with_rows(h['low']), with_rows(h['high'])
    out = {b: low[b] if low[b] == high.get(b) else 'BORDERLINE' for b in low}
    return {b: 'BORDERLINE' if v == 'PASS' and h['open'] and b in h.get('tests', out) and MUTANT != 'open_passes' else v for b, v in out.items()} | floor | (
        {'B3': out['B3']} if str(out.get('B3')).startswith('FAIL') else {})


def read_prices(typed, known):
    """{ticker: close}. TICKER=CLOSE is taken too, but Claude Code stops a command with NAME=value in it for approval, so an agent alone cannot run it (2026-12-27)."""
    out = {}
    for x in typed:
        m = re.fullmatch(r'(?:([A-Za-z0-9.\-]+)[:=])?(\d+(?:\.\d+)?)', x)
        if not m or not float(m.group(2)) or not (m.group(1) or len(known) == 1):
            raise InputError('--price takes the last close, such as 12.34; for several companies TICKER:CLOSE, once each')
        tk = (m.group(1) or known[0]).upper()
        if tk not in known or tk in out:
            raise InputError(f'--price: {tk} is ' + ('given twice' if tk in out else 'not in screen.json'))
        out[tk] = float(m.group(2))
    return out


def at_price(rec, set_id, price, got, seen):
    """The findings with a price a person typed: (findings, the engine's reasons, {test: words}, the line that shows the market value). It turns a
    test into a FAIL and nothing into a PASS: no month end was compared, so a split since the count would go unseen."""
    c = rec.get('count') or {'na': 'this folder was made by an older version: run the line before this one again'}
    if c.get('na'):
        return got, seen, {}, f'  price not used: {c["na"]}'
    value, tried = price * c['shares'], []
    put = lambda co: dict(co, mcap={'spot': value})
    h = rec.get('held_inputs')
    then = judge(dict(rec, company=put(rec['company']), **({'held_inputs': dict(h, low=put(h['low']), high=put(h['high']))} if h else {})), set_id, tried)
    asks = {t['block'] for t in seen if re.search(r'denominator \S*market\S* .*not in this run', t['basis'])}
    fell = [b for b, v in then.items() if (v.startswith('FAIL') or MUTANT == 'price_passes') and not str(got.get(b)).startswith('FAIL')]
    said = {b: 'open, not a pass: no breach at the price you gave; a pass takes the price file (SETUP.md, 2b)' for b in got if b in asks and b not in fell}
    line = f'{price:g} x {c["shares"]:,.0f} shares (cover, {c["as_of"]}) = {value / 1e6:,.1f} million USD. {c["url"] or ""}'.rstrip()
    if not asks and not fell:
        return got, seen, {}, '  price not used: no open test of this set waits for the market value alone'
    return ({**got, **{b: then[b] for b in fell}}, [t for t in seen if t['block'] not in fell] + [t for t in tried if t['block'] in fell], said,
            f'  market value at your price: {line}\n    A share split after that date makes it wrong: check for one before you rely on a FAIL here.')


def with_business(rec, folder):
    """The record with what a checked reading says the business is (`business_reading.py check`), in both readings of its open rows. No
    file: the record as it was, and the tests of the main business hold. A file of another company is an error, never a finding."""
    f = Path(folder, f'{rec["ticker"]}.business.json')
    if not rec.get('company') or not f.exists():
        return rec
    b = json.loads(f.read_text(encoding='utf-8'))
    said = b.get('company') if isinstance(b, dict) else None
    if b.get('ticker') != rec['ticker'] and MUTANT != 'business_of_another' or not isinstance(said, dict) or set(said) != {'main_activity', 'described_lines'}:
        raise InputError(f'{f.name}: not a checked reading of {rec["ticker"]} (business_reading.py check)')
    cik = [re.search(r'/edgar/data/0*(\d+)/', str(x)) for x in (b.get('url'), ' '.join(rec['elines']))]
    if all(cik) and cik[0].group(1) != cik[1].group(1) and MUTANT != 'business_of_another':
        raise InputError(f'{f.name}: its page is of filer {cik[0].group(1)}, the screen is of {cik[1].group(1)}')
    h = rec.get('held_inputs')
    if h and MUTANT != 'business_not_in_both':
        h = dict(h, low=dict(h['low'], **said), high=dict(h['high'], **said))
    return dict(rec, business_read=True, business_asked=b['asked'] if isinstance(b.get('asked'), list) else [], company=dict(rec['company'], **said), **({'held_inputs': h} if h else {}))


def evaluate_lines():
    """every revenue line the engine knows"""
    return [x for x in json.loads((Path(__file__).resolve().parent.parent / 'criteria' / 'blocks.json').read_text(encoding='utf-8'))['lines'] if x.startswith('rev_')]


def with_revenue(rec, folder):
    """The record with what a checked reading of its revenue rows holds (`revenue_reading.py check`). No file: the record as it was. It counts
    only beside the business reading of the same report, which says what no row holds."""
    f = Path(folder, f'{rec["ticker"]}.revenue.json')
    if not rec.get('company') or not f.exists():
        return rec
    b = json.loads(f.read_text(encoding='utf-8'))
    beside = Path(folder, f'{rec["ticker"]}.business.json')
    other = json.loads(beside.read_text(encoding='utf-8')) if beside.exists() else {}
    if b.get('ticker') != rec['ticker'] or not all(isinstance(b.get(k), dict) for k in ('revenue', 'at_least', 'at_most')) or not isinstance(b.get('shared'), list) or \
            (not rec.get('business_read') or not b.get('accession') or (other.get('section') or {}).get('accession') != b['accession']) and MUTANT != 'rows_without_business':
        raise InputError(f'{f.name}: not a checked reading of the revenue rows of {rec["ticker"]} beside the business reading of the same report (revenue_reading.py check)')
    return dict(rec, revenue_rows=b)


def run(in_dir, out_dir, start=1):
    recs = convert(read_inputs(in_dir), start, assets=True)
    text = render_evidence(recs)
    errs = recheck_text(text) if any(r['calcs'] for r in recs) else []
    if errs:
        raise InputError('; '.join(errs))
    od = Path(out_dir)
    od.mkdir(parents=True, exist_ok=True)
    (od / 'evidence.md').write_text(text, encoding='utf-8')
    (od / 'screen.json').write_text(json.dumps({'screen': 'screen/1', 'tickers': recs}, indent=1, ensure_ascii=False), encoding='utf-8')
    return recs


# ------------------------------------------------------------------ self-test
def fixture(tk='EX-AAA'):
    row = lambda side, cap, cls, v: {'side': side, 'caption': cap, 'tag': 'ex:Tag', 'value': v, 'class': cls, 'via': None}
    return {'ticker': tk, 'cik': 1000001, 'form': '10-Q', 'accession': '0001000001-26-000001', 'period': '2026-06-30',
            'evidence': {'balance_sheet': f'https://filings.example.org/{tk}/R2.htm'},
            'balance_sheet': {'scale': 1000.0, 'currency': 'USD'},
            'total_assets': 1000000000.0, 'checks': ['read the note before counting: Notes receivable'],
            'lines': [row('asset', 'Cash and cash equivalents', 'interest_bearing', 100000000.0),
                      row('asset', 'Notes receivable', 'review', 40000000.0),
                      row('liability', 'Term loan', 'debt', 150000000.0),
                      row('liability', 'Senior notes', 'debt', 50000000.0),
                      row('liability', 'Operating lease liability', 'operating_lease', 10000000.0),
                      row('liability', 'Accounts payable', 'other', 30000000.0)]}


def with_income(r, months=12, interest=60e6, revenue=1000e6, rows=None, end='Jun. 30, 2026'):
    """the fixture with an income statement: one interest row and one revenue row, or `rows` of (caption, tag, class, value)"""
    rows = rows or [('Total revenues', 'us-gaap:Revenues', 'revenue', revenue), ('Interest income', 'us-gaap:InvestmentIncomeInterest', 'interest_income', interest)]
    r['evidence']['income_statement'] = r['evidence']['balance_sheet'].replace('R2', 'R4')
    r['income_statement'] = {'report': 'Statements of Operations', 'columns': [f'{months} Months Ended {end}'], 'scale': 1000.0,
                             'lines': [{'caption': c, 'tag': t, 'class': k, 'values': [v]} for c, t, k, v in rows]}
    return r


def selftest():
    bad = []

    def expect(name, got, want):
        if got != want:
            bad.append(f'{name}: got {got!r}, wanted {want!r}')

    recs = convert([fixture(), {'ticker': 'EX-BBB', 'error': 'not in the SEC ticker map'}])
    a, b = recs
    expect('ticker read', a['status'], 'READ')
    expect('debt rows summed from their own E-lines', {c['name']: c['value'] for c in a['calcs']}['debt_total'], 200000000.0)
    expect('review row is a gap, not counted', {c['name']: c['value'] for c in a['calcs']}['ib_total'], 100000000.0)
    expect('review gap printed', any(g.startswith('N/A·REVIEW') for g in a['gaps']), True)
    expect('operating lease shown not counted', 'lease_unspecified' in a['company']['lines'], False)
    expect('market-value tests typed N/A', any('N/A·NOTOOL' in g for g in a['gaps']), True)
    un = convert([{'ticker': 'EX-UNR', 'error': 'URLError: timed out', 'unread': True}])[0]
    expect('no answer from the SEC is not "no filing"', (un['status'], 'did not answer' in un['gaps'][0], un['elines']), ('N/A·NOTOOL', True, []))
    expect('unreadable ticker has no E-line and a typed gap', (b['elines'], b['status']), ([], 'N/A·NOFILING'))
    expect('company carries only supported figures', sorted(a['company']['lines']), ['deposits_interest_bearing', 'loans'])
    expect('quote is the printed value', 'quote="Term loan 150,000"' in ' '.join(a['elines']), True)
    # each quote is the row as the page prints it: a footnote mark, a last zero, a bracket and a blank all stay; the run's own check finds it
    import sec_balance_sheet_screen as sbs
    page = sbs._page('Balance Sheets - USD ($) $ in Thousands', ([('', 2)], ['Jun. 30, 2026', 'Dec. 31, 2025']), [
        ('Cash and cash equivalents', None, ['935.0', '5.0']), ('Notes receivable, net of allowance', None, ['40.0', '5.0']), ('Other assets', None, ['25.0', '5.0']),
        ('Assets', 'us-gaap:Assets', ['1,000.0', '5.0']), ('Term loan', None, ['20.0', '5.0']), ('Senior notes, net', None, ['', '5.0']), ('Finance lease liability', None, ['$ 7.50', '5.0']),
        ('Total liabilities', 'us-gaap:Liabilities', ['27.5', '5.0'])], fn=True).replace('<sup></sup>', '<sup>[1]</sup>')
    _, _, scale_, rows_, tot_, _ = sbs.read_balance_sheet(page)
    pg = convert([dict(fixture(), balance_sheet={'scale': scale_, 'currency': 'USD'}, lines=rows_, checks=[], **tot_)])[0]
    said = [re.search(r'quote="(.*?)" value', ln).group(1) for ln in pg['elines']]
    expect('a quote is the row as the page prints it', said, ['Assets [1] 1,000.0', 'Cash and cash equivalents [1] 935.0', 'Notes receivable, net of allowance [1] 40.0',
                                                             'Term loan [1] 20.0', 'Senior notes, net [1]', 'Finance lease liability [1] $ 7.50'])
    expect("and the run's own check finds every one on the page", {verify_citations.verdict(q, verify_citations.visible(page))[0] for q in said}, {'VERIFIED'})
    for shape, cell, mark, want in (('a last zero', '935.0', '', 'Total assets 935.0'), ('a thousands comma and a last zero', '6,665.0', '', 'Total assets 6,665.0'),
                                    ('a footnote mark between the name and the number', '59,828', '[1]', 'Total assets [1] 59,828'), ('another name', '18,774.8', '', 'Assets 18,774.8')):
        pg_ = sbs._page('Balance Sheets - USD ($) $ in Thousands', None, [('Cash', None, cell), (want.split(' ' + (mark or cell))[0], 'us-gaap:Assets', cell),
                                                                          ('Term loan', None, '1')], fn=bool(mark)).replace('<sup></sup>', f'<sup>{mark}</sup>')
        _, _, k_, l_, t_, _ = sbs.read_balance_sheet(pg_)
        q_ = re.search(r'quote="(.*?)" value', convert([dict(fixture(), balance_sheet={'scale': k_}, lines=l_, checks=[], **t_)])[0]['elines'][0]).group(1)
        expect(f'{shape} stays in the quote, and the check finds it', (q_, verify_citations.verdict(q_, verify_citations.visible(pg_))[0]), (want, 'VERIFIED'))
    expect('a printed row that holds another number is not quoted for this value', page_quote({'caption': 'Term loan', 'printed': 'Term loan 21.0'}, 20000.0, 1000.0), 'Term loan 20')
    blank_ = lambda v, **k: [ln for ln in convert([dict(fixture(), checks=[], lines=[{'side': 'liability', 'caption': 'Term loan', 'tag': 'ex:Tag', 'value': v,
                                                                                       'class': 'debt', 'via': None, 'printed': 'Term loan', **k}])])[0]['elines'] if 'Term loan' in ln]
    expect('a row blank in this period says so beside its caption; a row that prints a number does not',
           [('quote="Term loan" value=0 ' in ln, ln.endswith(' note="blank in this column"')) for ln in blank_(0.0, value_column_blank=True) + blank_(5e6)], [(True, True), (False, False)])
    # the illiquid floor: every asset row liquid, non-liquid or not sorted, and the engine asked at both ends
    def sheet(rows, liabilities=600e6, checks=(), **k):
        row = lambda c, v, cls='other', t='ex:Tag': {'side': 'asset', 'caption': c, 'tag': t, 'value': v * 1e6, 'class': cls, 'via': None}
        return convert([dict(fixture(), lines=[row(*x) for x in rows], total_liabilities=liabilities, checks=list(checks), **k)], assets=True)[0]
    CASH, REC = ('Cash and cash equivalents', 200, 'interest_bearing'), ('Accounts receivable, net', 100)
    MADE_, GW, MIX = ('Property and equipment, net', 350), ('Goodwill', 250), ('Prepaid expenses and other current assets', 100)
    got = lambda rec, sid='dic-screen': (lambda b: (b['floor'], b['par'], round(b['low'][0], 3), round(b['high'][0], 3)))(floor_test(rec, sid))
    full = sheet([CASH, REC, MADE_, GW, MIX])
    expect('60% to 70% non-liquid passes; net liquid assets are below zero at both ends, so every price is above them', got(full), ('PASS', 'PASS', 0.6, 0.7))
    expect("AAOIFI's words do not name goodwill: there it is not sorted", got(full, 'aaoifi-ss21'), ('PASS', None, 0.35, 0.7))
    expect("Meezan's list names stock and fixed assets, not a right of use", got(sheet([CASH, REC, ('Operating lease right-of-use assets', 600), MIX]), 'psx-meezan')[0], 'N/A·REVIEW')
    expect('a set stated on the liquid share reads the same rows', got(full, 'sec-srilanka')[0], 'PASS')
    expect('a set without this test gives None', floor_test(full, 'derayah-opportunistic'), None)
    expect('the limit lies between the two ends: not decided', got(sheet([CASH, REC, ('Goodwill', 250), ('Other assets', 450)])), ('N/A·REVIEW', 'N/A·REVIEW', 0.25, 0.7))
    rich = sheet([('Cash and cash equivalents', 700, 'interest_bearing'), REC, ('Inventories', 200)], liabilities=100e6)
    expect('20% non-liquid fails at both ends; with no market value the par rule cannot fail', got(rich), ('FAIL', 'N/A·NOTOOL', 0.2, 0.2))
    paid = lambda v: dict(rich, company=dict(rich['company'], mcap={'spot': v}))
    expect('par rule: a market value above net liquid assets of 700 passes, one below fails', (got(paid(701e6))[1], got(paid(699e6))[1]), ('PASS', 'FAIL'))
    expect('by market value plus liabilities: 1 - 800/(2700+100) passes, 1 - 800/(900+100) fails, no market value is not decided',
           [got(paid(v), 'dic-screen-plain')[0] for v in (2700e6, 900e6)] + [got(rich, 'dic-screen-plain')[0]], ['PASS', 'FAIL', 'N/A·NOTFOUND'])
    expect('no total of the liabilities: no par rule', got(sheet([CASH, REC, MADE_, GW, MIX], liabilities=None))[1], 'N/A·NOTFOUND')
    # no "Total liabilities" on the page: total assets less all equity, where the liability rows add up to the same
    eq_ = lambda cap, v, tag, side='equity', cls='other': {'side': side, 'caption': cap, 'tag': f'us-gaap:{tag}', 'value': v * 1e6, 'class': cls, 'via': None}
    def owing(*more, owed=600):
        rec = dict(fixture(), total_liabilities=None, checks=[], lines=[{'side': 'asset', 'caption': c[0], 'tag': 'ex:Tag', 'value': c[1] * 1e6, 'class': (c[2:] or ('other',))[0], 'via': None}
                   for c in (CASH, REC, MADE_, GW, MIX)] + [eq_('Accounts payable', owed, 'AccountsPayableCurrent', 'liability'), *more])
        z = convert([rec], assets=True)[0]
        return next(((c['expr'], c['value'] / 1e6) for c in z['calcs'] if c['name'] == 'total_liabilities'), z['assets'].get('no_liabilities')), got(z)[1], recheck_text(render_evidence([z]))
    OWN_, NCI_ = eq_("Stockholders' equity attributable to EX-AAA", 390, 'StockholdersEquity', cls='subtotal'), eq_('Non-controlling interests', 10, 'MinorityInterest', 'liability')
    ALL_ = eq_("Total stockholders' equity", 400, WHOLE_EQUITY, 'liability', 'subtotal')
    expect('no total printed: total assets 1,000 less all equity 400, and the price test reads it', owing(OWN_, NCI_, ALL_), (('E1-E6', 600.0), 'PASS', []))
    expect('...one row of equity and no minority interest is all of it', owing(eq_("Total stockholders' equity", 400, 'StockholdersEquity', cls='subtotal')), (('E1-E6', 600.0), 'PASS', []))
    expect('...equity without the minority interest beside it is not all equity', owing(OWN_, NCI_, owed=610), ('no single row of all equity to take off total assets', 'N/A·NOTFOUND', []))
    expect('...what stands between the two is not owed', owing(eq_('Redeemable noncontrolling interests', 50, 'RedeemableNoncontrollingInterestEquityCarryingAmount', 'liability'), ALL_, owed=550),
           (('E1-E6-E7', 550.0), 'PASS', []))
    expect('...rows that add up to another amount give none, and say so', owing(ALL_, owed=500),
           ('its liability rows add up to 500,000,000, total assets less equity is 600,000,000', 'N/A·NOTFOUND', []))
    fact_ = dict(eq_('Cash value of life insurance (tagged at 2025-12-31)', 30, 'CashSurrenderValueOfLifeInsurance', 'asset', 'review'), via='xbrl_fact',
                 source={'url': 'https://www.sec.gov/x_htm.xml', 'quote': '<us-gaap:CashSurrenderValueOfLifeInsurance contextRef="c-1">30000000</us-gaap:CashSurrenderValueOfLifeInsurance>'})
    try:
        named = [x['caption'][:10] for x in convert([dict(fixture(), checks=[], lines=[fact_])], assets=True)[0]['assets']['rows']]
    except InputError as e:
        named = str(e)
    expect('a tagged amount the balance sheet shows no row for is no asset row', named, [])
    expect('an allowance no row claims comes off both ends', got(sheet([('Customers', 400), ('Less: allowance', -100), CASH, ('Goodwill', 500)]))[2:], (0.4, 0.9))
    expect('depreciation of a row that is not sorted: the lowest share is zero, never below', got(sheet([('In service', 900), ('Accumulated depreciation', -100), CASH]))[2:], (0.0, 0.8))
    expect('a row that holds two kinds is not sorted', [asset_kind({'caption': c, 'tag': t, 'class': k}) for c, t, k in (
        ('Restricted cash and other long-term assets', 'us-gaap:RestrictedCash', 'interest_bearing'), ('Inventories and other current assets', None, 'other'),
        ('Marketable securities', 'us-gaap:MarketableSecuritiesCurrent', 'interest_bearing'), ('Property held for sale', None, 'other'),
        ('Unbilled receivables', None, 'other'), ('Regulatory assets', None, 'other'), ('Investments', None, 'review'))], [None] * 7)
    expect('...and a row that says what it is, is', [asset_kind({'caption': c, 'tag': t, 'class': k}) for c, t, k in (
        ('Short-term investments', 'us-gaap:DebtSecuritiesAvailableForSaleCurrent', 'interest_bearing'), ('Trade accounts receivable, net', None, 'other'),
        ('Inventories', None, 'other'), ('Operating lease right-of-use assets', None, 'excluded'), ('Goodwill', None, 'excluded'))], ['liquid', 'liquid', 'made', 'right', 'unseen'])
    by_tag = lambda *rows: [asset_kind({'caption': c, 'tag': t, 'class': (k or ('other',))[0]}) for c, t, *k in rows]
    expect('a caption that names nothing, under a standard tag that does', by_tag(('In service', 'us-gaap:PublicUtilitiesPropertyPlantAndEquipmentPlantInService'),
           ('Materials and supplies', 'us-gaap:InventoryRawMaterialsAndSupplies'), ('Licenses', 'us-gaap:IndefiniteLivedLicenseAgreements'), ('Customers', 'us-gaap:AccountsReceivableNetCurrent')),
           ['made', 'made', 'unseen', 'liquid'])
    expect("...not under a tag of the company's own, nor one that may hold two kinds", by_tag(('In service', 'ex:PropertyPlantAndEquipmentNet'),
           ('Investments', 'us-gaap:ShortTermInvestments')), [None] * 2)
    JOINT = 'us-gaap:PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization'
    expect('equipment joined with a right of use is both; a caption that names one of them stands', by_tag(('Fixed assets, net', JOINT), ('Property and equipment, net', JOINT), ('Goodwill', JOINT)),
           ['made+right', 'made', None])
    joint = sheet([CASH, REC, ('Fixed assets, net', 600, 'other', JOINT), MIX])
    expect('...it counts where the set takes both, and is not sorted where it names one', [got(joint, k)[0] for k in ('dic-screen', 'aaoifi-ss21', 'psx-meezan')], ['PASS', 'PASS', 'N/A·REVIEW'])
    expect('capitalized software is an intangible; equipment that includes it stays equipment', by_tag(('Capitalized internal-use software, net', 'ex:Tag'), ('Property, equipment and internal-use software, net', None),
           ('Software licences receivable', None)), ['unseen', 'made', None])
    PPE = lambda v, c='Total property, plant and equipment': (c, v, 'subtotal')
    kinds_ = lambda *rows: [x['kind'] for x in sheet(list(rows))['assets']['rows']]
    LINES_ = [('Transmission', 400), ('Distribution', 300)]
    expect('rows that add up to a printed total of property, plant and equipment are that', kinds_(CASH, ('Total current assets', 200, 'subtotal'), *LINES_, PPE(700)), ['liquid', 'made', 'made'])
    expect('...not where they do not add up to it', kinds_(*LINES_, PPE(750)), [None, None])
    expect('...nor under a total of something else', kinds_(*LINES_, PPE(700, 'Total noncurrent assets')), [None, None])
    expect('...nor where a row of the block is something else', kinds_(*LINES_, REC, PPE(800)) + kinds_(('Transmission', 400), ('Investments', 300, 'review'), PPE(700)) + kinds_(('Transmission', 400), ('Goodwill', 300), PPE(700)),
           [None, None, 'liquid', None, None, None, 'unseen'])
    expect('...nor under a total whose caption names more than equipment', [kinds_((a, 300), (b, 500), PPE(800, c)) for a, b, c in (
        ('Due from affiliates', 'Aircraft', 'Total property and equipment and due from affiliates'), ('Escrow with trustee', 'Aircraft', 'Total property and equipment, including escrow'),
        ('Real estate loans, net', 'Buildings owned', 'Total real estate investments, property and equipment'), ('Other', 'Vessels', 'Total property, equipment and other, net'))],
        [[None, None], [None, None], [None, 'made'], [None, None]])
    expect('...nor where a row is a claim, a holding or a lease', [kinds_(('Vessels', 500), (c, 40), PPE(540, 'Total property and equipment')) for c in (
        'Investments in joint ventures', 'Due from affiliates', 'Loans to dealers', 'Escrow with trustee', 'Digital assets', 'Financing lease ROU asset')], [[None, None]] * 6)
    expect('money owed for equipment is no equipment; a note number is no note', by_tag(('Equipment installment plan receivables, net', None), ('Due from sale of plant', None), ('Escrow for plant', None),
           ('Advances for inventory', None), ('Aircraft deposits', 'us-gaap:PropertyPlantAndEquipmentOther'), ('Inventories (Note 7)', None)), [None] * 5 + ['made'])
    expect('...nor where the caption says that something else is in the row', by_tag(('Materials, supplies, and other', 'us-gaap:InventoryRawMaterialsAndSupplies')), [None])
    expect('...nor where caption and tag name two kinds', by_tag(('Inventories', 'us-gaap:AccountsReceivableNetCurrent')), [None])
    expect('marketable securities tagged as debt securities hold no shares; under another tag they may', by_tag(
           ('Marketable securities', 'us-gaap:AvailableForSaleSecuritiesDebtSecuritiesCurrent', 'interest_bearing'), ('Marketable securities', 'us-gaap:MarketableSecuritiesCurrent', 'interest_bearing'),
           ('Marketable debt and equity securities', 'us-gaap:AvailableForSaleSecuritiesDebtSecuritiesCurrent', 'interest_bearing')), ['liquid', None, None])
    doubt = ['"Total current liabilities" does not equal the rows above it — a component may be missing; read the page']
    owed_rec = lambda v, rows, total=600e6: convert([dict(fixture(), checks=doubt, total_liabilities=total, lines=[
        {'side': d, 'caption': c[0], 'tag': 'ex:Tag', 'value': c[1] * 1e6, 'class': (c[2:] or ('other',))[0], 'via': None} for d, c in [('asset', x) for x in rows] + [('liability', ('Accounts payable', v))]])], assets=True)[0]
    owes = lambda v, rows: got(owed_rec(v, rows))[:2]
    expect('a subtotal in doubt: settled where both sides add up to their totals', owes(600, [CASH, REC, MADE_, GW, MIX]), ('PASS', 'PASS'))
    expect('...the price test stays open where what is owed does not add up', owes(500, [CASH, REC, MADE_, GW, MIX]), ('PASS', 'N/A·REVIEW'))
    def priced(v, set_id):
        rec = owed_rec(v, [CASH, REC, MADE_, GW, MIX])
        rec['company']['mcap'] = {'spot': 900e6, 'avg_36m_month_end': 900e6}
        return got(rec, set_id)[0]
    expect('...and with a price: a floor taken of market value and liabilities is open too, one taken of total assets is not',
           [priced(500, 'dic-screen-plain'), priced(600, 'dic-screen-plain'), priced(500, 'dic-screen')], ['N/A·REVIEW', 'PASS', 'PASS'])
    expect('...and both where the asset rows do not', owes(600, [CASH, REC, MADE_, GW]), ('N/A·REVIEW', 'N/A·REVIEW'))
    expect('a side adds up within the rounding of its rows, and no further', [adds_up([{'side': 'asset', 'class': 'other', 'value': v * 1e6} for v in [10000] * 12 + [last]], 'asset', 130169e6, 1e6)
           for last in (10167, 10165)], [True, False])
    bad_sum = sheet([CASH, REC, MADE_, GW, MIX], checks=['asset rows sum to 900, Total assets is 1,000: a row was missed or double-counted'])
    expect('a sheet that does not add up decides nothing', got(bad_sum)[:2], ('N/A·REVIEW', 'N/A·REVIEW'))
    expect('an old statement: no PASS', got(sheet([CASH, REC, MADE_, GW, MIX], checks=['the latest statement is 300 days old: check EDGAR']))[:2], ('BORDERLINE', 'BORDERLINE'))
    expect('a foreign form: not sorted, and the gap says so', (lambda z: ('assets' in z, sum('[non-liquid assets]' in g for g in z['gaps'])))(sheet([CASH], checks=['IFRS captions: read'])), (False, 1))
    expect('each sorted row is its own E-line, the unsorted one is not', [re.search(r'quote="(.*?) [\d,]+" ', ln).group(1) for ln in full['elines']],
           ['Total assets', 'Cash and cash equivalents', 'Accounts receivable, net', 'Property and equipment, net', 'Goodwill', 'Total liabilities'])
    expect('--judge prints the block, and a failed floor speaks for it', (judge(full, 'dic-screen')['B4'], judge(rich, 'dic-screen')['B4']), ('PASS', 'FAIL'))
    # interest income over revenue: a floor of the income test, never a pass
    one = lambda **k: convert([with_income(fixture(), **k)])[0]
    REV, INT = ('Total revenues', 'us-gaap:Revenues', 'revenue', 1000e6), ('Interest income', 'us-gaap:InvestmentIncomeInterest', 'interest_income', 60e6)
    y = one()
    expect('interest income over revenue, each from its own E-line of the income statement',
           ([ln.split('quote=')[1] for ln in y['elines'][-2:]], ['R4.htm' in ln for ln in y['elines'][-2:]], recheck_text(render_evidence([y]))),
           (['"Interest income 60,000" value=60000000 subject=EX-AAA as_of=2026-06-30', '"Total revenues 1,000,000" value=1000000000 subject=EX-AAA as_of=2026-06-30'], [True, True], []))
    expect('6% of a year fails DIC; 4% decides nothing; 6% of a quarter is not a year; a set that also divides by other income is not decided',
           [income_test(one(**k), sid) for k, sid in (({}, 'dic-screen'), ({'interest': 40e6}, 'dic-screen'), ({'months': 3}, 'dic-screen'), ({}, 'derayah-opportunistic'))],
           ['FAIL', 'N/A·NOTFOUND', PART_YEAR, 'N/A·NOTFOUND'])
    seen = []
    got_ = judge(rich, 'dic-screen', seen)
    said = why(got_, seen, 'dic-screen')
    expect('--judge says every test in words, and a failed one speaks in the result', (len(said), said[-1].split(', it')[0], ' B4' in said[-1]), (len(got_) + 1, '  RESULT: not allowed under dic-screen', True))
    held_ = why({'B1': 'BORDERLINE', 'B2': 'PASS', 'B3': 'N/A·NOTFOUND'}, [
        {'block': 'B1', 'basis': 'B1: 5.0% against < 33.3% (s) → PASS (held)'}, {'block': 'B1', 'basis': 'B1: 7.2% against < 33.3% (s) → PASS'},
        {'block': 'B2', 'basis': 'B2: 11.4% against < 33.3% (s) → PASS'}, {'block': 'B3', 'basis': 'B3: denominator total_revenue (-) not in this run'}], 's')
    expect('an open test gives its range, its limit and that it is no pass', held_[0].split(' on what')[0], '  B1 open, not a pass: 5.0% to 7.2%, limit < 33.3%')
    expect('a pass gives its figure; a missing figure is named', held_[1:3], ['  B2 PASS: 11.4%, limit < 33.3%', '  B3 open, not a pass: total revenue was not read'])
    # a price typed by hand: it can fail a test against the market value, never pass one
    cover = {'values': [{'shares': 10e6, 'as_of': 'Jul. 30, 2026', 'class': None}]}
    def typed(price, set_id='dic-screen', **more):
        rec, seen_ = convert([dict(fixture(), checks=[], shares_outstanding=cover, **more)])[0], []
        return at_price(rec, set_id, price, judge(rec, set_id, seen_), seen_)
    def asked(*a):
        try:
            return read_prices(*a)
        except InputError:
            return 'refused'
    expect('a price is read bare for one company and by ticker for several', [asked(*a) for a in ((['12.5'], ['EX-A']), (['ex-a:12.5', 'EX-B=3'], ['EX-A', 'EX-B']), (['12.5'], ['EX-A', 'EX-B']), (['EX-C:1'], ['EX-A']), (['0'], ['EX-A']),
                                                                              (['-3'], ['EX-A']), ([''], ['EX-A']), (['1', '2'], ['EX-A']))], [{'EX-A': 12.5}, {'EX-A': 12.5, 'EX-B': 3.0}] + ['refused'] * 6)
    dear, cheap = typed(90), typed(60)
    expect('200 of debt at a market value of 600 fails, though the 36-month average was not read; at 900 it stays open', (cheap[0]['B1'], dear[0]['B1'], 'no breach at the price' in dear[2].get('B1', '')), ('FAIL', 'N/A·NOTFOUND', True))
    expect('...with its figure, limit and RESULT in words', [x for x in why(*cheap[:2], 'dic-screen', cheap[2]) if 'B1' in x], ['  B1 (interest-bearing debt) FAIL: 33.3%, limit < 30.0%', '  RESULT: not allowed under dic-screen, it fails B1'])
    expect('...and a set that reads the last close alone does not pass on it either', (typed(60, 'dic-screen-plain')[0]['B1'], typed(90, 'dic-screen-plain')[0]['B1']), ('FAIL', 'N/A·NOTFOUND'))
    expect('a set over total assets does not use it', typed(60, 'ftse-yasaar')[3], '  price not used: no open test of this set waits for the market value alone')
    for label, more in (('two classes', {'shares_outstanding': {'values': cover['values'] * 2}}), ('depositary shares', {'checks': ['the cover names depositary shares (ADS): x']}),
                        ('euros', {'balance_sheet': {'scale': 1000.0, 'currency': 'EUR'}}), ('no count', {'shares_outstanding': None})):
        rec_ = convert([dict(dict(fixture(), checks=[], shares_outstanding=cover), **more)])[0]
        expect(f'a price is not used with {label}', at_price(rec_, 'dic-screen', 1, judge(rec_, 'dic-screen'), [])[3].startswith('  price not used: '), True)
    expect('an unread business is said in words', why({'B7': 'ACTIVITY-UNRESOLVED'}, [], 's')[0], '  B7 (what the company does) open, not a pass: nobody has read yet what the company does, or the reading left it open (business_reading.py)')
    expect('the result with open tests is no pass', held_[3], '  RESULT: not decided under s. No test fails, and it is no pass while these are open: B1, B3')
    expect('--judge prints the failed income test', judge(y, 'dic-screen').get('B3'), 'FAIL')
    expect('--judge prints it too while a row is still to read', judge(dict(y, held_inputs={'low': y['company'], 'high': y['company'], 'open': []}), 'dic-screen').get('B3'), 'FAIL')
    expect('the company file carries neither figure: another test would read the rest as zero', ('revenue' in y['company'], 'rev_interest' in y['company']['lines']), (False, False))
    expect('interest above revenue prints as a share', 'interest_income_over_revenue = 6000.0%' in render_evidence([one(revenue=1e6)]), True)
    for name, k in {
            'a net row': {'rows': [REV, ('Interest income, net', 'us-gaap:InterestIncomeExpenseNet', 'interest_net', 60e6)]},
            'a plain caption over a net tag': {'rows': [REV, ('Interest income', 'us-gaap:InterestIncomeExpenseNet', 'interest_income', 60e6)]},
            'interest and dividends in one row': {'rows': [REV, ('Interest and dividend income', 'us-gaap:InvestmentIncomeInterestAndDividend', 'interest_income', 60e6)]},
            'interest and other income in one row': {'rows': [REV, ('Interest and other income', 'us-gaap:OtherNonoperatingIncome', 'interest_income', 60e6)]},
            'income from equity interests': {'rows': [REV, ('Income from equity interests', 'us-gaap:IncomeLossFromEquityMethodInvestments', 'interest_income', 60e6)]},
            'no interest row': {'rows': [REV]},
            'interest below zero': {'interest': -60e6},
            'no revenue row': {'rows': [INT]},
            'two revenue rows, neither a total': {'rows': [('Sales of products', 'ex:P', 'revenue', 700e6), ('Sales of services', 'ex:S', 'revenue', 300e6), INT]},
            'a total smaller than one of its parts': {'rows': [('Total revenues, segment A', 'ex:A', 'revenue', 300e6), ('Sales of services', 'ex:S', 'revenue', 700e6), INT]},
            'the only revenue row names one product': {'rows': [('Sales of products', 'ex:P', 'revenue', 700e6), INT]},
            'revenue net of interest expense': {'rows': [('Total net revenue', 'us-gaap:RevenuesNetOfInterestExpense', 'revenue', 700e6), INT]},
            'a column that ends on another day': {'end': 'Jun. 30, 2025'}}.items():
        z = one(**k)
        expect(f'{name}: no share, and the gap says why', ('income' in z, sum('[interest income over revenue]' in g for g in z['gaps'])), (False, 1))
    # interest income the filing tags and the statement does not print by itself
    fact = lambda v, tag='InvestmentIncomeInterest', start='2025-07-01': {
        'tag': f'us-gaap:{tag}', 'value': v, 'start': start, 'end': '2026-06-30', 'url': 'https://filings.example.org/EX-AAA/ex_htm.xml',
        'quote': f'<us-gaap:{tag} contextRef="c-1" decimals="-3" id="f-1" unitRef="usd">{v:.0f}</us-gaap:{tag}>'}
    tagged = lambda rows, interest, revenue=None, months=12: convert([dict(with_income(fixture(), months, rows=rows), income_facts={'interest': interest, 'revenue': [revenue] if revenue else []})])[0]
    share = lambda z: z.get('income') and (z['income']['interest'], z['income']['revenue'], z['income']['months'], income_test(z, 'dic-screen'))
    w = tagged([REV], [fact(60e6), fact(20e6, 'InterestIncomeOther')])
    expect('a tagged figure stands in for a row the statement does not print, quoted from the tagged file, the larger of two',
           (share(w), 'ex_htm.xml' in w['elines'][-2] and ' tag=us-gaap:InvestmentIncomeInterest period=2025-07-01..2026-06-30' in w['elines'][-2],
            'R4.htm' in w['elines'][-1], recheck_text(render_evidence([w]))), ((60e6, 1000e6, 12, 'FAIL'), True, True, []))
    NETTED, PARTS = ('Interest expense, net', 'us-gaap:InterestIncomeExpenseNet', 'interest_net', -9e6), ('Sales of products', 'ex:P', 'revenue', 700e6)
    CONTRACT = 'RevenueFromContractWithCustomerExcludingAssessedTax'
    AGAIN = lambda v: ('Revenue', f'us-gaap:{CONTRACT}', 'revenue', v)
    for name, got, want in (
            ('beside a net row of another tag', tagged([REV, NETTED], [fact(60e6)]), (60e6, 1000e6, 12, 'FAIL')),
            ('the statement\'s own row goes first', tagged([REV, INT], [fact(90e6)]), (60e6, 1000e6, 12, 'FAIL')),
            ('under the limit decides nothing', tagged([REV], [fact(40e6)]), (40e6, 1000e6, 12, 'N/A·NOTFOUND')),
            ('no total row, the tagged revenue of the same dates', tagged([PARTS], [fact(60e6)], fact(1000e6, 'Revenues')), (60e6, 1000e6, 12, 'FAIL')),
            ('tagged revenue of other dates', tagged([PARTS], [fact(60e6)], fact(1000e6, 'Revenues', '2026-01-01')), None),
            ('tagged revenue below a printed row', tagged([PARTS], [fact(60e6)], fact(600e6, 'Revenues')), None),
            ('a year of interest beside a quarter of revenue', tagged([REV], [fact(60e6)], months=3), None),
            ('the statement prints that tag as "Interest and other income"',
             tagged([REV, ('Interest and other income', 'us-gaap:InvestmentIncomeInterest', 'interest_income', 60e6)], [fact(60e6)]), None),
            ('the statement prints that tag as a net row', tagged([REV, ('Interest, net', 'us-gaap:InvestmentIncomeInterest', 'interest_net', 60e6)], [fact(60e6)]), None),
            ('a printed row with its sign turned round', tagged([REV, ('Interest income', 'us-gaap:InvestmentIncomeInterest', 'interest_income', -60e6)], [fact(60e6)]), (60e6, 1000e6, 12, 'FAIL')),
            ('"Interest (income)"', tagged([REV, ('Interest (income)', 'us-gaap:InvestmentIncomeInterest', 'interest_income', -60e6)], [fact(60e6)]), (60e6, 1000e6, 12, 'FAIL')),
            ('"Interest income (expense)" is a net row', tagged([REV, ('Interest income (expense)', 'us-gaap:InterestIncomeOther', 'interest_income', 60e6)], [fact(60e6, 'InterestIncomeOther')]), None),
            ('the tag for interest from other assets', tagged([REV, ('Interest income', 'us-gaap:InterestIncomeOther', 'interest_income', 60e6)], []), (60e6, 1000e6, 12, 'FAIL')),
            ('revenue printed again under each segment', tagged([AGAIN(1000e6), AGAIN(700e6), AGAIN(300e6), INT], [], fact(1000e6, CONTRACT)), (60e6, 1000e6, 12, 'FAIL')),
            ('two segments and no whole', tagged([AGAIN(700e6), AGAIN(300e6), INT], [], fact(1000e6, CONTRACT)), None),
            ('nothing tagged', tagged([REV], []), None)):
        expect(f'tagged interest income: {name}', (share(got), sum('[interest income over revenue]' in g for g in got['gaps'])), (want, 0 if want else 1))
    try:
        tagged([REV], [dict(fact(60e6), value=50e6)])
        bad.append('a tagged interest figure whose record does not carry its value was written as evidence')
    except InputError:
        pass
    expect('"Sales and marketing" is an expense, not a second revenue row',
           'income' in one(rows=[('Net sales', 'ex:N', 'revenue', 1000e6), ('Sales and marketing', 'us-gaap:SellingAndMarketingExpense', 'revenue', 90e6), INT]), True)
    frn = with_income(fixture())
    frn['checks'] = ['IFRS captions: read the statement']
    expect('a foreign form: no share', 'income' in convert([frn])[0], False)
    text = render_evidence(recs)
    expect('recheck passes the true text', recheck_text(text), [])
    expect('recheck catches an edited CALC', bool(recheck_text(text.replace('debt_total = 200,000,000', 'debt_total = 201,000,000'))), True)
    expect('recheck catches an edited E-line', bool(recheck_text(text.replace('value=150000000', 'value=151000000'))), True)
    expect('recheck catches a CALC citing a missing E-id', bool(recheck_text(text.replace('⟨CALC:E4+E5⟩', '⟨CALC:E4+E99⟩'))), True)
    expect('recheck of no CALC is an error', bool(recheck_text('nothing')), True)
    priced = '[E1] x value=2.500000 s\n[U1] x value=4 s\n⟨CALC:E1*U1⟩ cap = 10\n'
    expect('recheck reads a decimal price and a file row', recheck_text(priced), [])
    expect('recheck catches an edited file row', bool(recheck_text(priced.replace('value=4', 'value=5'))), True)
    d = Path(tempfile.mkdtemp())
    atexit.register(shutil.rmtree, d, ignore_errors=True)    # a planted defect may stop this test with an error: the folder goes all the same
    try:
        read_inputs(d)
        bad.append('an empty input directory passed')
    except InputError:
        pass
    (d / 'x.json').write_text('{broken')
    try:
        read_inputs(d)
        bad.append('a broken input file passed')
    except InputError:
        pass
    (d / 'x.json').write_text(json.dumps({'ticker': 'EX-CCC', 'lines': []}))
    try:
        convert(read_inputs(d))
        bad.append('a screen file with no balance sheet passed')
    except InputError:
        pass
    # EX-LSE (made up): a finance lease that is an XBRL fact with no row on the statement. Its E-line cites the page that has it.
    rec = '<us-gaap:FinanceLeaseLiability contextRef="c-1" decimals="-3" id="f-1" unitRef="usd">25000000</us-gaap:FinanceLeaseLiability>'
    api = 'https://data.example.org/EX-LSE/ex_htm.xml'
    lse = fixture('EX-LSE')
    lse['lines'].append({'side': 'liability', 'caption': 'Finance lease liabilities (an XBRL fact)', 'tag': 'us-gaap:FinanceLeaseLiability',
                         'value': 25000000.0, 'class': 'finance_lease', 'via': 'xbrl_fact', 'source': {'url': api, 'quote': rec}})
    x = convert([lse])[0]
    ln = next((e for e in x['elines'] if 'value=25000000 ' in e), '')
    q = re.search(r' url=(\S+) quote="([^"]*)"', ln)
    served = '<xbrl>' + rec + '</xbrl>'
    expect('an XBRL value cites the page that carries it, and the quote is on that page',
           (q.group(1), verify_citations.verdict(q.group(2), verify_citations.readable(served))[0]) if q else None, (api, 'VERIFIED'))
    cv = {c['name']: c['value'] for c in x['calcs']}
    expect('the XBRL lease stays in the debt sum', cv.get('finance_lease_total'), 25000000.0)
    expect('the debt counted is the sum its ratio divides, leases included',
           (cv.get('debt_counted'), round(cv['debt_numerator_over_total_assets'] * x['company']['total_assets'], 2)), (225000000.0, 225000000.0))
    for label, src in (('no source', None), ('a source that does not carry the value', {'url': api, 'quote': rec.replace('25000000', '1')})):
        lse['lines'][-1]['source'] = src
        try:
            convert([lse])
            bad.append(f'an XBRL value with {label} was written as evidence')
        except InputError:
            pass
    # EX-PRF (made up): preferred stock as shares times the amount per share, two records; EX-INS: an amount from SEC's concept service, with its own date
    el = lambda tag, v: {'tag': f'us-gaap:{tag}', 'value': float(v), 'url': api, 'quote': f'<us-gaap:{tag} contextRef="c-1" id="f-1">{v}</us-gaap:{tag}>'}
    prf = fixture('EX-PRF')
    prf['lines'].append({'side': 'equity', 'caption': 'Preferred stock (2,000 shares at 25,000.50 each)', 'tag': 'us-gaap:PreferredStockLiquidationPreference', 'value': 50001000.0,
                         'class': 'hybrid', 'via': 'xbrl_fact', 'factors': [el('PreferredStockSharesOutstanding', '2000'), el('PreferredStockLiquidationPreference', '25000.5')]})
    x = convert([prf])[0]
    expect('a product of two facts: both records cited, the sum rechecks', (next(c['expr'] for c in x['calcs'] if c['name'] == 'hybrid_total'), [e.split(' value=')[1].split()[0] for e in x['elines'][-2:]],
           recheck_text(render_evidence([x]))), ('E7*E8', ['2000', '25000.5'], []))
    prf['lines'][-1]['factors'][1]['value'] = 26000.0
    try:
        convert([prf])
        bad.append('a factor whose record does not carry its value was written as evidence')
    except InputError:
        pass
    # EX-LFT (made up): what an amount of the data file holds over the rows named; its record, the sum, and both ways of judging, without --facts
    lft = fixture('EX-LFT')
    lft['checks'], owed = [], [(i, l) for i, l in enumerate(lft['lines']) if (l['side'], l['class']) == ('liability', 'debt')]
    note, room = 'a loan of the notes', sum(l['value'] for _, l in owed)
    more = {'side': 'liability', 'caption': note, 'tag': 'us-gaap:NotesPayableCurrent', 'value': 900e6 - room, 'class': 'review', 'via': 'xbrl_fact', 'source': el('NotesPayableCurrent', '900000000'),
            'left_of': {'value': 900e6, 'times': 1, 'less': [i for i, _ in owed]}}
    lft['lines'] = [l for l in lft['lines'] if l['class'] != 'review'] + [more]
    more['left_of']['less'] = [lft['lines'].index(l) for _, l in owed]
    x = convert([lft])[0]
    expect('a loan over the debt found: its own record, and the row says how it was worked out',
           ([e.split(' value=')[1].split()[0] for e in x['elines'] if 'NotesPayableCurrent' in e], sum(bool(re.search(r'\[\(E\d+(-E\d+)+\)\]', g)) for g in x['gaps'] if note in g)), (['900000000'], 1))
    worth = {'spot': 2e9, 'avg_36m_month_end': 2e9}
    valued = lambda rec: dict(rec, company=dict(rec['company'], mcap=worth), **({'held_inputs': dict(rec['held_inputs'], **{k: dict(rec['held_inputs'][k], mcap=worth) for k in ('low', 'high')})} if rec.get('held_inputs') else {}))
    by_mv = lambda rec: judge(valued(rec), 'dic-screen').get('B1')
    expect('--judge without --facts: a row to read that would cross the limit holds the debt test; without it the test passes, and the business is not touched',
           (by_mv(x), by_mv(convert([dict(lft, lines=lft['lines'][:-1])])[0]), x.get('held_inputs', {}).get('tests')), ('BORDERLINE', 'PASS', ['B1', 'B2']))
    inc_ = dict(lft, evidence=dict(lft['evidence'], income_statement='https://x.example/R4.htm'))
    said = {'caption': 'Interest and other charges', 'printed': 'Interest and other charges 45', 'scale': 1e6}
    pg = dict(more, value=45e6 * 80 - room, tag='ex:Charges', source={'url': 'https://x.example/R4.htm', 'quote': None, 'income_row': said}, left_of=dict(more['left_of'], value=45e6, times=80))
    x = convert([dict(inc_, lines=lft['lines'][:-1] + [pg])])[0]
    expect('a cost under a tag of the company\'s own cites the page of the income statement and its printed row', [('url=https://x.example/R4.htm quote="Interest and other charges 45" value=45000000' in e) for e in x['elines'] if 'R4.htm' in e], [True])
    for label, wrong in (('an amount left over that its rows do not give', dict(more, value=more['value'] - 1e6)), ('a record that does not carry the amount', dict(more, source=el('NotesPayableCurrent', '1')))):
        try:
            convert([dict(lft, lines=lft['lines'][:-1] + [wrong])])
            bad.append(f'{label} was written as evidence')
        except InputError:
            pass
    svc = 'https://data.example.org/us-gaap/CashSurrenderValueOfLifeInsurance.json'
    ins = lambda **k: convert([dict(fixture('EX-INS'), lines=fixture()['lines'] + [dict({'side': 'asset', 'caption': 'Cash value of life insurance', 'tag': 'us-gaap:CashSurrenderValueOfLifeInsurance',
                                    'value': 22000000.0, 'class': 'review', 'via': 'xbrl_fact', 'as_of': '2025-12-31', 'source': {'url': svc, 'quote': '"end":"2025-12-31","val":22000000'}}, **k)])])[0]
    ln = next((e for e in ins()['elines'] if 'value=22000000 ' in e), '')
    expect('an amount from the concept service cites its record and its own date', (f'url={svc} ' in ln, ln.endswith('as_of=2025-12-31')), (True, True))
    for k in ({'value': 23000000.0}, {'tag': 'us-gaap:BankOwnedLifeInsurance'}):
        try:
            ins(**k)
            bad.append(f'a concept record that does not carry {k} was written as evidence')
        except InputError:
            pass
    tra = convert([dict(fixture(), lines=fixture()['lines'] + [{'side': 'liability', 'caption': 'Tax receivable agreements liability', 'tag': 'ex:T', 'value': 9e6, 'class': 'review', 'via': None}])])[0]
    expect('a tax receivable agreement: the row says whose rule decides', [g for g in tra['gaps'] if 'your own rule' in g and 'Tax receivable' in g] != [], True)
    # --facts (invented): two equities, one of them worked out, and interest expense; then judged by a set that divides by book equity
    fact = lambda tag, v, start=None: {'tag': f'us-gaap:{tag}', 'value': float(v), 'start': start, 'end': '2026-06-30', 'url': 'https://data.example.org/ex_htm.xml',
                                       'quote': f'<us-gaap:{tag} contextRef="c-1" decimals="-3" id="f-1" unitRef="usd">{v}</us-gaap:{tag}>'}
    eq, out_, ie = fact('StockholdersEquity', 1200000000), fact('MinorityInterest', 100000000), fact('InterestExpense', 9000000, '2026-01-01')
    fx = dict(fixture('EX-FCT'), fact_inputs={'book_equity': {'value': 1.2e9, 'parts': [[1, eq]]}, 'book_equity_total': {'value': 1.3e9, 'parts': [[1, eq], [1, out_]]},
                                              'exp_interest': {'value': 9e6, 'parts': [[1, ie]]}})
    fx['checks'], fx['lines'] = [], [l for l in fx['lines'] if l['class'] != 'review']      # nothing left to read
    y = convert([fx])[0]
    expect('--facts: the company file holds the three inputs', (y['company'].get('book_equity'), y['company'].get('book_equity_total'),
                                                                y['company']['lines'].get('exp_interest')), (1.2e9, 1.3e9, 9e6))
    ln = next(x for x in y['elines'] if 'InterestExpense' in x)
    expect('--facts: the quote verifies on the filing, and not on one that prints another value',
           [verify_citations.verdict(re.search(r'quote="([^"]*)"', ln).group(1), f'<xbrl>{ie["quote"].replace("9000000", v)}</xbrl>')[0] == 'VERIFIED' for v in ('9000000', '9100000')], [True, False])
    expect('--facts: revenue is not put there (a revenue line left out would read as zero and pass)', 'revenue' in y['company'], False)
    expect('--facts: every input rechecks from its own E-lines', recheck_text(render_evidence([y])), [])
    expect('--facts: an E-line names its tag and its period', any(' tag=us-gaap:InterestExpense period=2026-01-01..2026-06-30' in e for e in y['elines']), True)
    expect('--facts: a set that divides by book equity is judged from the script-made file; its revenue test stays unread', judge(y, 'jo-iftaa-ase'),
           {'B1': 'PASS', 'B2': 'PASS', 'B3': 'N/A·NOTFOUND', 'B7': 'ACTIVITY-UNRESOLVED'})
    bare = convert([fixture()])[0]
    expect('without --facts the same set reads N/A throughout, and the business, which the screen never reads, is held',
           judge(bare, 'jo-iftaa-ase'), {'B1': 'N/A·NOTFOUND', 'B2': 'N/A·NOTFOUND', 'B3': 'N/A·NOTFOUND', 'B7': 'ACTIVITY-UNRESOLVED'})
    import evaluate                                          # judge put criteria/ on the path
    said = evaluate.build(['usccb-sri'], 'all', str(Path(evaluate.__file__).parent / 'sets')).run(bare['company'])['leads']['usccb-sri']['tests']
    expect('no line says what the main business is not: the screen has not read it (usccb-sri: gambling, tobacco, cannabis)',
           [t['test'] for t in said if t['block'] == 'B7' and t['status'] == 'PASS'], [])
    beer = dict(bare['company'], activities={'act_alcohol': {'largest_segment': True}}, revenue={'total': 100, 'other_income': 0},
                lines=dict(bare['company']['lines'], rev_alcohol=60))
    expect('a block with several tests: the failed one speaks, not the last one', judge(dict(bare, company=beer, held_inputs=None), 'jo-iftaa-ase')['B7'], 'FAIL')
    read_ = Path(tempfile.mkdtemp())                         # a checked reading of the business section beside the screen's output
    atexit.register(shutil.rmtree, read_, ignore_errors=True)
    try:
        every = sorted(business_reading.PLAIN)
        put = lambda said, tk=bare['ticker'], url='', asked=every: (read_ / f'{bare["ticker"]}.business.json').write_text(
            json.dumps({'ticker': tk, 'url': url, 'asked': asked, 'company': said}), encoding='utf-8')
        b7 = lambda r: judge(with_business(r, read_), 'alrajhi-capital')['B7']
        expect('no reading of the business: held', b7(bare), 'ACTIVITY-UNRESOLVED')
        put({'main_activity': 'other', 'described_lines': []})
        expect('read, and no excluded line of business named: said in words, never PASS', b7(bare), CLEARED)
        hb = with_business(dict(bare, held_inputs={'low': bare['company'], 'high': bare['company'], 'open': []}), read_)
        expect('with rows still to read, the reading is in both readings', judge(hb, 'alrajhi-capital')['B7'], CLEARED)
        expect('a set that states no business rule says nothing about it', 'B7' in judge(with_business(bare, read_), 'aaoifi-ss21'), False)
        dic = lambda: judge(with_business(bare, read_), 'dic-screen')['B7']
        expect('the default set, read, and no excluded line named', dic(), CLEARED)
        for label, main_, want in (('a casino', 'act_gambling', 'FAIL'), ('a maker of weapons', 'act_weapons_conventional', 'ACTIVITY-UNRESOLVED'),
                                   ('a meat packer', 'act_meat_slaughter_unstated', 'ACTIVITY-UNRESOLVED'), ('a business the reader cannot tell', 'unclear', 'ACTIVITY-UNRESOLVED')):
            put({'main_activity': main_, 'described_lines': ['act_gambling' if main_ == 'unclear' else main_]})
            expect(f'the default set, {label}', dic(), want)
        put({'main_activity': 'act_alcohol', 'described_lines': ['act_alcohol']})
        expect('the main business is an excluded one: the test fails', b7(bare), 'FAIL')
        put({'main_activity': 'act_alcohol', 'described_lines': ['act_alcohol']}, asked=['act_alcohol'])
        expect('it fails too where the reading was not asked about another activity', b7(bare), 'FAIL')
        for label, asked in (('about music', [x for x in every if x != 'act_music']), ('about anything it can name', None)):
            put({'main_activity': 'other', 'described_lines': []}, asked=asked)
            expect(f'a reading that was not asked {label}: held, never cleared', b7(bare), 'ACTIVITY-UNRESOLVED')
            expect(f'the same ({label}) with rows still to read', judge(with_business(dict(bare, held_inputs={'low': bare['company'], 'high': bare['company'], 'open': []}), read_), 'alrajhi-capital')['B7'],
                   'ACTIVITY-UNRESOLVED')
        # the revenue rows beside it: a FAIL on what they hold at least, no PASS on anything else than what they hold at most
        put({'main_activity': 'other', 'described_lines': ['act_alcohol']})
        page = json.loads((read_ / f'{bare["ticker"]}.business.json').read_text(encoding='utf-8'))
        (read_ / f'{bare["ticker"]}.business.json').write_text(json.dumps(dict(page, section={'accession': 'A-1'})), encoding='utf-8')
        zero = {c: 0 for c in evaluate_lines()}
        def beer_rows(least, most, tk=bare['ticker'], acc='A-1', shared=(), **more):
            (read_ / f'{bare["ticker"]}.revenue.json').write_text(json.dumps({'ticker': tk, 'accession': acc, 'shared': [{'lines': list(c), 'value': v} for c, v in shared], 'revenue': {'total': 100, 'other_income': None},
                                                                             'at_least': dict(zero, rev_alcohol=least, **more), 'at_most': dict(zero, rev_alcohol=most, **more)}), encoding='utf-8')
        both = lambda r=bare: with_revenue(with_business(r, read_), read_)
        for label, least, most, want in (('wholly beer, over the limit', 10, 10, 'FAIL'), ('partly beer: under the limit or over it', 0, 10, 'BORDERLINE'), ('over the limit either way', 6, 10, 'FAIL')):
            beer_rows(least, most)
            expect('ftse-yasaar, a row ' + label, judge(both(), 'ftse-yasaar')['B7'], want)
            expect('the same with asset rows still to read', judge(both(dict(bare, held_inputs={'low': bare['company'], 'high': bare['company'], 'open': ['x']})), 'ftse-yasaar')['B7'], want)
        # a row that holds two listed activities and nothing else: a FAIL only where every way to divide it fails
        for label, lines, v, want in (('both counted, over the limit', ('rev_alcohol', 'rev_tobacco'), 10, 'FAIL'), ('both counted, under it', ('rev_alcohol', 'rev_tobacco'), 4, 'BORDERLINE'),
                                      ('one counted, and all of it may be the other', ('rev_defence_non_weapon', 'rev_tobacco'), 10, 'BORDERLINE'),
                                      ('one counted, the last way over the limit', ('rev_alcohol', 'rev_defence_non_weapon'), 10, 'BORDERLINE')):
            beer_rows(0, 0, shared=[(lines, v)])
            page_ = json.loads((read_ / f'{bare["ticker"]}.revenue.json').read_text(encoding='utf-8'))
            page_['at_most'].update({c: v for c in lines})
            (read_ / f'{bare["ticker"]}.revenue.json').write_text(json.dumps(page_), encoding='utf-8')
            expect('derayah-opportunistic, a shared row, ' + label, judge(both(), 'derayah-opportunistic')['B7'], want)
        beer_rows(0, 3, rev_interest=None)
        expect('under the limit, interest never read: held, not passed', judge(both(), 'ftse-yasaar')['B7'], 'ACTIVITY-UNRESOLVED')
        for label, kw in (('another company', {'tk': 'EX-OTH'}), ('another report than the business reading', {'acc': 'A-2'}), ('no report named', {'acc': None})):
            beer_rows(0, 3, **kw)
            try:
                both()
                bad.append(f'revenue rows of {label}: accepted')
            except InputError:
                pass
        (read_ / f'{bare["ticker"]}.revenue.json').unlink()
        # a cannabis grower under usccb-sri, every other finding of that set in hand: only the main business is left to say
        import evaluate
        es = evaluate.build(['usccb-sri'], 'all', str(Path(evaluate.__file__).parent / 'sets')).sets['usccb-sri'].values['B7']['entries']
        lines = {c for a in es for c in (evaluate.REG_ACTS[a].get('revenue_classes') or [])}
        clean = dict(bare, held_inputs=None, company=dict(bare['company'], revenue={'total': 100, 'other_income': 0, 'segments_reconcile': True}, lines=dict(bare['company']['lines'], **{c: 0 for c in lines}),
                                        activities={a: {'tie': False, 'producer': False} for a in es}))
        us = lambda grown: judge(with_business(dict(clean, company=dict(clean['company'], lines=dict(clean['company']['lines'], rev_cannabis_recreational=grown))), read_), 'usccb-sri').get('B7')
        got = []
        for main_, asked in (('other', every), ('other', [x for x in every if x != 'act_cannabis_recreational']), ('act_cannabis_recreational', every)):
            put({'main_activity': main_, 'described_lines': [] if main_ == 'other' else [main_]}, asked=asked)
            got.append(us(0 if main_ == 'other' else 90))
        expect('usccb-sri: asked and not cannabis, not asked about cannabis, a cannabis grower', got, ['PASS', 'ACTIVITY-UNRESOLVED', 'FAIL'])
        for label, said, tk, url in (('another company', {'main_activity': 'other', 'described_lines': []}, 'EX-OTH', ''), ('half a reading', {'main_activity': 'other'}, bare['ticker'], ''),
                                     ("another filer's page", {'main_activity': 'other', 'described_lines': []}, bare['ticker'], 'https://www.sec.gov/Archives/edgar/data/999999999/1/a.htm')):
            put(said, tk, url)
            try:
                got = b7(dict(bare, elines=[bare['elines'][0].replace('https://filings.example.org/', 'https://www.sec.gov/Archives/edgar/data/111/')]))
            except InputError:
                got = 'refused'
            expect(f'a reading of {label} is refused', got, 'refused')
    finally:
        shutil.rmtree(read_)
    gap = dict(fx, fact_inputs=dict(fx['fact_inputs'], book_equity_total={'na': 'N/A·REVIEW: a row to read'}))
    z = convert([gap])[0]
    expect('--facts: an input the filing does not give is a typed gap, is not in the file, and the test is not decided',
           ('book_equity_total' in z['company'], 'N/A·REVIEW: a row to read [book_equity_total]' in z['gaps'], judge(z, 'jo-iftaa-ase')['B1']), (False, True, 'N/A·NOTFOUND'))
    big = dict(fx, lines=fx['lines'] + [{'side': 'asset', 'caption': 'Long-term investments', 'tag': 'ex:Tag', 'value': 90000000.0, 'class': 'review', 'via': None}],
               checks=['read the note before counting: Long-term investments'])
    w = convert([big])[0]
    expect('--facts: a row still to read keeps the inputs out of the company file, and moves the test over its line: BORDERLINE',
           ('book_equity' in w['company'], judge(w, 'jo-iftaa-ase')['B1']), (False, 'BORDERLINE'))
    fgn = convert([dict(fx, lines=[l for l in fx['lines'] if l['class'] == 'other'], checks=['20-F: IFRS captions — the classes are less reliable; read the statement'])])[0]
    expect('--facts: debt rows the screen could not class do not read as no debt: never a PASS', (judge(fgn, 'jo-iftaa-ase')['B1'], 'book_equity' in fgn['company']), ('BORDERLINE', False))
    lost = convert([dict(fx, lines=fx['lines'] + [{'side': 'liability', 'caption': 'Bank loan', 'tag': 'ex:Tag', 'value': 4e8, 'class': 'debt', 'via': None}], checks=['a check this script does not know'])])[0]
    expect('--facts: a FAIL stands while a check is open', judge(lost, 'jo-iftaa-ase')['B1'], 'FAIL')
    try:
        convert([dict(fx, fact_inputs={'book_equity': {'value': 5.0, 'parts': [[1, dict(eq, quote=ie['quote'])]]}})])
        bad.append('--facts: a fact whose record does not carry its value was written as evidence')
    except InputError:
        pass
    recs2 = convert([fixture()])
    expect('a clean run rechecks clean (an invented figure would not)', recheck_text(render_evidence(recs2)), [])
    shutil.rmtree(d, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: screen_to_evidence')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    try:
        if argv[:1] == ['--recheck']:
            errs = recheck_text(Path(argv[1], 'evidence.md').read_text(encoding='utf-8'))
            for e in errs:
                print('refused: ' + e)
            print('recheck ok' if not errs else f'{len(errs)} refusal(s)')
            return 1 if errs else 0
        if argv[:1] == ['--judge']:
            typed = []
            while '--price' in argv:
                i = argv.index('--price')
                typed += argv[i + 1:i + 2] or ['']
                del argv[i:i + 2]
            prices = read_prices(typed, [r['ticker'].upper() for r in json.loads(Path(argv[2], 'screen.json').read_text(encoding='utf-8'))['tickers']])
            for rec in json.loads(Path(argv[2], 'screen.json').read_text(encoding='utf-8'))['tickers']:
                rec = with_revenue(with_business(rec, argv[2]), argv[2])
                seen = []
                got, said, line = judge(rec, argv[1], seen) if rec['company'] else {}, {}, None
                if got and rec['ticker'].upper() in prices:
                    got, seen, said, line = at_price(rec, argv[1], prices[rec['ticker'].upper()], got, seen)
                print(f'{rec["ticker"]} {argv[1]}: ' + (' · '.join(f'{b} {v}' for b, v in got.items()) or rec['status']))
                for c in (rec.get('held_inputs') or {}).get('open', []):
                    print(f'  open: {c}')
                if line:
                    print(line)
                if got:
                    print('\n'.join(why(got, seen, argv[1], said)))
            return 0
        if len(argv) >= 3 and argv[1] == '--out-dir':
            start = int(argv[argv.index('--start') + 1]) if '--start' in argv else 1
            recs = run(argv[0], argv[2], start)
            print(f'{len(recs)} ticker(s): {sum(len(r["elines"]) for r in recs)} E-line(s) written to {argv[2]}')
            return 0
    except (InputError, OSError, ValueError, IndexError) as e:
        print(f'error: {e}')
        return 1
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
