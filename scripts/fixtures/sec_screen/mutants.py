#!/usr/bin/env python3
"""mutants.py: scripts/sec_balance_sheet_screen.py with one reading rule broken at a time; its --selftest must fail on every one.

"Never trust an unfired checker." Each mutant below puts back one way the screen used to lose debt (or mis-place a total)
and the selftest has to catch it. They live here, not in the script, because a mutant's pattern must appear exactly once
in the file it rewrites. Added with the subtotal fix (EX-LTD's long-term debt).

    python3 scripts/fixtures/sec_screen/mutants.py          exit 0 when every mutant is caught and the unmutated passes
"""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import _tmp; del sys.path[0]

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.normpath(os.path.join(HERE, '..', '..', 'sec_balance_sheet_screen.py'))

MUTANTS = {
    '--annual reads a 10-Q (unaudited accounts under a standard that reads audited ones)':
        ("(ANNUAL_FORMS if annual else ('10-Q', *ANNUAL_FORMS))", "('10-Q', *ANNUAL_FORMS)"),
    'invented-number: a debt figure no source row carries (a constant added to the debt sum)':
        ("    debt = tot('liability', 'debt')\n", "    debt = tot('liability', 'debt') + 1_000_000.0\n"),
    'kind rule off (a debt row equal to rows of other kinds is their subtotal: EX-LTD)':
        ("            subtotal = bool(k_found) and (line['_kind'] == 'other' or own_kind)\n",
         "            subtotal = bool(k_found)\n"),
    'half a unit of the scale, not the printed digit (27.4 "equals" 27.5: EX-LTD, FMC)':
        ("k >= 2 and abs(acc - v) < unit / 2)", "k >= 2 and abs(acc - v) < 0.5)"),
    '"..., Total" is not a total caption (XBRL\'s standard total label: EX-LTD\'s current liabilities)':
        ("TOTAL_CAPTION = re.compile(r'^total\\b|,\\s*total\\s*$', re.I)", "TOTAL_CAPTION = re.compile(r'^total\\b', re.I)"),
    "SEC's total-row style ignored (a styled total off its parts by rounding is counted twice)":
        ("'total_row': bool(TOTAL_ROW.search(attrs))", "'total_row': False"),
    'a current/non-current/equity total concept is not a mark (its total, off by rounding, is counted as a line)':
        (" or tl in TOTAL_TAGS)", ")"),
    'the style alone declares a total (RVTY: a styled lone property row dropped)':
        ("        declared = bool(TOTAL_CAPTION.search(cap) or ", "        declared = bool(TOTAL_CAPTION.search(cap) or r.get('total_row') or "),
    'a "Total" debt row that sums nothing is dropped (the old reading)':
        ("            subtotal = bool(k_found) or line['_kind'] == 'other' or not v\n", "            subtotal = True\n"),
    'side totals read after the last total (DE: a member\'s "Total Assets" taken as the statement\'s)':
        ("        if side != 'after' and is_side_total('assets', cap, tl):\n", "        if is_side_total('assets', cap, tl):\n"),
    'member rows never counted (EX-MBR: its long-term debt on no side)':
        ("        if cand and abs(gap) >= unit and ", "        if False and cand and abs(gap) >= unit and "),
    "member rows counted though their concept is on the face (DE's breakdown of Other assets)":
        ("and l['tag'] not in face_tags and after_side(l) == s]", "and after_side(l) == s]"),
    'a row after the last total with no heading is on no side (CR: its short-term borrowings)':
        ("        if liability_class(l['caption']) or liability_class(words(l['tag'])):\n            return 'liability'\n",
         "        if False:\n            return 'liability'\n"),
    'a parenthetical\'s "preferred" makes an equity row a hybrid (EX-20F: its common stock)':
        ("PREFERRED.search(PARENS.sub('', caption))", "PREFERRED.search(caption)"),
    'a common-stock concept may be a hybrid (EX-20F)':
        ("        if COMMON_TAG.search(tag or ''):\n            return ('other', None)\n", ""),
    'finance leases tagged only in XBRL are not added (one 10-Q read $9,185M as 0)':
        ("        return [row('finance_lease', t, v) for t, v in parts]\n", "        return []\n"),
    'an XBRL lease loses the record that carries it (the E-line would have nothing to quote)':
        ("            'source': (sources or {}).get(tag)}\n", "            'source': None}\n"),
    'a filing whose XBRL is refused reads as "the filer has no lease" (a refusal turns debt into zero)':
        ("    names = [x.get('name', '') for x in json.loads(get(base + 'index.json', ua))['directory']['item']]\n",
         "    try:\n        names = [x.get('name', '') for x in json.loads(get(base + 'index.json', ua))['directory']['item']]\n"
         "    except urllib.error.HTTPError:\n        return {'url': base, 'body': '', 'facts': {}}\n"),
    'a filing index that names no XBRL file reads as "the filer has no lease"':
        ("        raise ValueError(f'{len(inst)} instance files in the filing index')\n", "        return {'url': base, 'body': '', 'facts': {}}\n"),
    'a lease row is split by tags that do not add up to it (rent taken out of debt that is debt)':
        ("        if op and abs(fin + op - l['value']) <= 1.5 * step and not", "        if op and not"),
    'a lease row the tags split stays whole (rent counted as debt)':
        ("abs(fin + op - l['value']) <= 1.5 * step", "False"),
    'a lease part with its own row is taken out of the other row too':
        (" and not any(t in face for t in (F, O) if t != own):", ":"),
    'life insurance with no row and no amount is passed over in silence (a B2 of 28.9% read PASS, 35.7% was right)':
        ("    return [], True\n", "    return [], False\n"),
    'life insurance: only this filing\'s own balance is looked for':
        ("    for t in LIFE_TAGS[:2]:\n", "    for t in ():\n"),
    'life insurance: an amount of any age is taken':
        ("if not x.get('start') and x['val'] > 0\n                   and 0 <= (dt.date.fromisoformat(period) - dt.date.fromisoformat(x['end'])).days <= MAX_DAYS]",
         "if not x.get('start') and x['val'] > 0]"),
    'preferred stock: shares times the amount per share is ignored':
        ("    if each > 1.005 * max(", "    if False and each > 1.005 * max("),
    'preferred stock: shares times the amount per share replaces a larger tag':
        ("max(held, sum(v for _, v in owed)):", "held:"),
    'preferred stock: the terms of one class are not read':
        ("inst.get('classes', {}).get(t, [])", "[]"),
    'a funding liability is no row to read':
        ("\\bfunding (liabilit|obligation)|", ""),
    'a tax receivable agreement is no row to read':
        ("\\btax receivable agreements?\\b|", ""),
    'debt named apart in the notes does not say it may be counted already':
        ("(part if t in OTHER_DEBT_TAGS and sum(debt) >= v else what)", "what"),
    'screen() does not split the lease row':
        ("        lines, whole = split_leases(", "        _, whole = split_leases("),
    'screen() does not add the life insurance it found':
        ("        lines = lines + life\n", ""),
    'screen() does not say that no amount was found':
        ("        if no_amount:\n", "        if False:\n"),
    'screen() does not read the preferred count and terms':
        (", preferred_by_share(inst, f['period']))", ")"),
    'a row that names a lease does not stop the XBRL add (double count)':
        ("             (l['class'] in ('debt', 'lease', 'review') and re.search(r'lease',", "             (False and re.search(r'lease',"),
    'one half of a lease on the face hides the other half (45 read of 145)':
        ("    if T in face:\n        return []\n", "    if T in face or C in face or N in face:\n        return []\n"),
    'a row that names a lease holds any amount, however small the row':
        ("r[0] in (due, None) and r[1] >= 0.995 * v)", "True)"),
    'a half that may be inside a debt row is counted, not read':
        ("row('review' if maybe else 'finance_lease', t, v)", "row('finance_lease', t, v)"),
    "the filer's own list of rows is not used":
        ("        if at and all(at):\n", "        if False:\n"),
    'a loan under another name is left out in silence (floor plan, royalties sold, related party)':
        ("        if MAY_BE_DEBT.search(caption) and", "        if False and"),
    'debt that only its tag names is left out in silence':
        ("    got = [(t, facts[t]) for t in OTHER_DEBT_TAGS if facts.get(t) and", "    got = [(t, facts[t]) for t in () if facts.get(t) and"),
    'the same debt under its other tag is a second line':
        ("t not in face and not same(facts[t])]", "t not in face]"),
    'principal a little over the carrying value reads as unseen debt':
        ("total[1] > 1.1 * sum(", "total[1] > 1.0 * sum("),
    'preferred stock counts at par':
        ("    if sum(v for _, v in owed) <= 1.005 * held:\n", "    if True:\n"),
    'preferred at its preference is counted beside its own row':
        ("    return [l for l in lines if l not in rows] + [", "    return lines + ["),
    'a refusal is an error like another, and the next ticker is asked':
        ("class SecRefused(BaseException):", "class SecRefused(RuntimeError):"),
    'a 429 is tried again':
        ("            if e.code in (403, 429):", "            if e.code == 403:"),
    "a capitalization sheet's equity total does not close the equity block (WTRG, YORW and two other utilities: debt $0)":
        ("            side, window, local, eq_by_heading = 'liability', before + [len(lines) - 1], [len(lines) - 1], False\n",
         "            pass\n"),
    'a debt concept may sit in equity (YORW\'s LONG-TERM DEBT under a capitalization block with no subtotal)':
        ("        if side == 'equity' and DEBT_CONCEPT.search(tl):\n", "        if False:\n"),
    'the closed equity total is not a part ("Total capitalization" read as off its rows)':
        ("'liability', before + [len(lines) - 1], [len(lines) - 1], False", "'liability', [], [], False"),
    'the first period column is always the value column (CCI: a blank "Dec. 31, 2026" column, debt $0)':
        ("    vc = value_column(rows)\n", "    vc = 0\n"),
    'the fullest column always wins (a repaid loan\'s prior-period column read as this period)':
        ("return best if 2 * n.get(0, 0) < n[best] else 0", "return best"),
    'no alarm when debt reads $0 beside a debt-concept row with a value':
        ("    alarm = debt_zero_alarm(lines)\n", "    alarm = None\n"),
    'indebtedness is passed over in silence':
        ("|\\bindebtedness\\b|", "|"),
    'only the dollar sign is known (a first row in euros is read as a heading, in no sum)':
        ("MONEY_SIGN.sub(r'\\1', re.sub(r'\\[\\d+\\]', '', s or '').strip())", "re.sub(r'\\[\\d+\\]', '', s or '').strip().replace('$', '')"),
    'a printed amount that is not read as a number is passed over in silence':
        ("        if v is None and len(r['cells']) > vc and re.search(", "        if False and re.search("),
    'the fair value of shares is a share count (a warrant liability in no sum)':
        ("(?<!ValueOf)(?<!AmountOf)Shares(", "Shares("),
    'total capitalization is a debt line (PSEG: $67,130M for $25,634M)':
        ("        if CAPITALIZATION.match(cap) or tl == 'CapitalizationLongtermDebtAndEquity':\n", "        if False:\n"),
    'total capitalization by its concept alone (another tag, the same caption)':
        ("        if CAPITALIZATION.match(cap) or tl ==", "        if tl =="),
    'the debt before the equity block is no part of the capitalization':
        ("'liability', before + [len(lines) - 1]", "'liability', [len(lines) - 1]"),
    '"Current assets" without "total" is a line beside its parts (ENB)':
        ("bool(TOTAL_CAPTION.search(cap) or CURRENT_TOTAL.match(cap) and tl in CURRENT_TOTAL_TAGS)", "bool(TOTAL_CAPTION.search(cap))"),
    'depreciation printed positive is added (a utility)':
        (" or side == 'asset' and CONTRA_ASSET.match(cap)))", "))"),
    'rows that complete a subtotal stay out where no total liabilities is printed (CMS)':
        ("            if cand and any(l['side'] == s and '_short' in l", "            if False and any(l['side'] == s and '_short' in l"),
    'rows are taken for a subtotal they do not complete':
        ("abs(l['_short'][0] - sum(c['raw'] for c in cand)) <= unit / 2 for", "True for"),
    'a completed subtotal stays in doubt':
        ("                checks.remove(said)\n", "                pass\n"),
    'rounding excuses any number of units':
        ("return max(money, min(n / 4 * money, 1e-4 * abs(total)))", "return max(money, n / 4 * money)"),
    'rounding is one unit whatever the rows (GE: 13 rows, 2 units)':
        ("return max(money, min(n / 4 * money, 1e-4 * abs(total)))", "return money"),
    'member rows counted without closing the side (the partial set)':
        ("abs(sum(l['raw'] for l in cand) - gap) <= unit + 1e-9", "True"),
    'a cover count printed twice is added twice':
        ("why = 'printed twice'", 'why = None'),
    'a total beside its parts on the cover is added to them':
        ('    if len(v) > 2 and abs(2 * max(v) - sum(v)) <= 0.001 * max(v):', '    if False:'),
    'two share classes of one size are read as one':
        ("if blank(r) and (not r['tag'] or r['caption'].endswith('[Member]')):", "if blank(r) and r['caption'].endswith('[Member]'):"),
    "a subsidiary's shares are added to the parent's":
        ("why = 'another company'", 'why = None'),
    'special voting shares count as shares of the company':
        ("why = 'special voting'", 'why = None'),
    'preferred shares count as common':
        ("why = 'preferred'", 'why = None'),
    'common stock sold with preferred purchase rights is left out':
        ('w, re.I)) and not own.search(w):', 'w, re.I)):'),
    'swap units are added to the common stock':
        ("why = 'swap units'", 'why = None'),
    'treasury shares and warrants are added':
        ("why = 'treasury shares or warrants'", 'why = None'),
    'one class is added at two dates':
        ("why = 'an older date'", 'why = None'),
    'the older of two dates is kept':
        ('return d[0] > d[1]', 'return d[0] < d[1]'),
    'preferred named as a series of a class is added':
        ("or re.search(r'\\bclass \\w+ shares,? series \\d', w, re.I)", 'or None'),
    'a subsidiary named after the class is kept':
        ("any(o in [p_.strip() for p_ in (x['class'] or '').split('|')] for o in others)", "any((x['class'] or '').startswith(o + ' |') for o in others)"),
    'depositary shares are added to the ordinary shares they stand for':
        ("why = 'depositary shares'", 'why = None'),
    'a cover that names depositary shares gives no warning':
        ("    if names_depositary(page):", "    if False:"),
    'the depositary warning is given only when such a count is kept':
        ("    if names_depositary(page):", "    if any(DEPOSITARY.search(x['class'] or '') for x in shares):"),
    'a loan the notes alone carry is not looked for (40 read, 140 owed)':
        ("            lines = lines + notes_loan(lines, *named, totals['total_assets'])\n",
         ''),
    'interest that no debt found explains is not looked for':
        ("            lines = lines + unexplained_cost(lines, inst, named[0], f['period'], unit, totals['total_assets'])\n",
         ''),
    'a cost of interest only the page prints is dropped':
        ('        if cost and ta:\n',
         '        if False:\n'),
    'the same debt before its costs is counted twice':
        ('    same = facts[tag] <= GROSS * found or WHOLE_DEBT',
         '    same = WHOLE_DEBT'),
    'the tag of the whole debt is added to the debt it holds':
        ('    same = facts[tag] <= GROSS * found or WHOLE_DEBT.search(words(tag).lower())\n',
         '    same = facts[tag] <= GROSS * found\n'),
    'a row still to read and the loan it may hold are both counted':
        ("[x for x in owed if same or x[1]['class'] == 'review']",
         '[x for x in owed if same]'),
    'a leftover of rounding holds a company':
        ('    if left <= room:\n',
         '    if left <= 0:\n'),
    'money lent, an asset or a cost whose tag names a loan is one':
        (' and not NEVER_OWED_WORDS.search(name)', ''),
    'the property sold and rented back is a loan':
        ("    r'\\bbook value\\b': 'SaleLeasebackTransactionNetBookValue',", "    r'\\bno such word\\b': 'SaleLeasebackTransactionNetBookValue',"),
    'borrowed funds are no loan':
        (r"|\bborrowed funds\b", ''),
    'a loan by repurchase agreement is no loan':
        (r"repurchase(?! agreements\b)", 'repurchase'),
    'what may still be drawn is a loan':
        ("r'capacity|undrawn|",
         "r'undrawn|"),
    "equity counted with the debt is a loan (a water company's capitalization)":
        ("    r'\\bcapitali[sz]ation\\b':", "    r'\\bno such word\\b':"),
    'every liability but the debt is a loan':
        ("    r'\\bother than\\b':", "    r'\\bno such word\\b':"),
    'a net cost of interest is read as an income':
        ('    for tags, sign in ((INTEREST_COST, 1), (NET_INTEREST, -1)):\n        for t in tags:\n            hits',
         '    for tags, sign in ((INTEREST_COST, 1), (NET_INTEREST, 1)):\n        for t in tags:\n            hits'),
    'the year to date stands for the debt of today':
        ("            newest = max((f['start']",
         "            newest = min((f['start']"),
    "a filing's own dear loans explain nothing":
        ('    if found and dear and (',
         '    if False and ('),
    'a rate explains a debt that is not its loan':
        (' and (0.97 * found <= loan <= GROSS * found or 0.9 * debt <= loan <= GROSS * debt)',
         ''),
    "a rate of years ago explains today's interest":
        (" and first <= days.get(c.group(1), '') <= period",
         ''),
    'with no debt found the fee of a line is taken at five percent':
        ('RATE if found else BARE_RATE',
         'RATE'),
    'an income in brackets on the page is a cost':
        ("           and not re.search(r'income|earned|gain', l['caption'], re.I)]\n",
         '           ]\n'),
}


def run(path):
    # A mutant runs from a temporary copy: point its selftest at the real-page fixtures beside this file.
    return subprocess.run([sys.executable, '-B', path, '--selftest'], capture_output=True, text=True,
                          env={**os.environ, 'SEC_SCREEN_FIXTURES': HERE})


def main():
    src = open(SCRIPT, encoding='utf-8').read()
    stale = [n for n, (a, _) in MUTANTS.items() if src.count(a) != 1]
    if stale:
        print(f'mutant patterns not found exactly once in {SCRIPT}: {stale}')
        return 1
    base = run(SCRIPT)
    if base.returncode != 0:
        print('the unmutated selftest fails: no mutant result means anything until it passes\n' + base.stdout[-400:])
        return 1
    caught = 0
    with tempfile.TemporaryDirectory() as d:
        def one(k):                                           # each in its own folder, eight at a time
            a, b = MUTANTS[k]
            p = os.path.join(tempfile.mkdtemp(dir=d), 'sec_balance_sheet_screen.py')
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(src.replace(a, b))
            return run(p)
        with ThreadPoolExecutor(8) as pool:
            results = list(pool.map(one, MUTANTS))
        for n, r in zip(MUTANTS, results):
            ok = r.returncode != 0
            caught += ok
            print(f"  {'caught' if ok else 'MISSED'}  {n}" + ('' if ok else f"  ({r.stdout.strip().splitlines()[-1:]})"))
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


if __name__ == '__main__':
    sys.exit(main())
