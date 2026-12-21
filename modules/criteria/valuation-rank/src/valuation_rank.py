#!/usr/bin/env python3
"""criteria.valuation-rank: deterministic fundamentals, valuation and a transparent composite rank for every name of a
declared universe (a lens, kind `lens`). NO model reads or judges a number here: every figure is parsed from an SEC
response in the cache (input.sec-companyfacts, scripts/sec_companyfacts.py) or a month-end row of input.prices-monthly,
or it is null with a reason and a typed gap code.

A SHORTLIST, NEVER A DECISION. A high rank is arithmetic on filed numbers and month-end prices. It is not an investment
case (DESIGN.md §1.3: why the business compounds, evidence the edge is real, valuation against growth, the next dated test,
a kill condition, why it beats the core holding or waiting), and it says nothing about any criteria set: a set's status is
the fork's, carried here only as the reference the universe file gives (`criteria: {<set-id>: <status ref>}`), never read,
never scored.

INPUTS (each an argument; nothing is read from the fork's ledger, its watchlist or its positions):
  --universe U.json   {"universe": "universe/1", "names": [{"symbol": "EX-CO1", "cik": 9990001,
                       "criteria": {"<set-id>": "<status ref>"}, "source": "<why it is on the list>"}]}. Only those keys:
                       a holding field (shares, weight, account, cost, held) is refused.
  --prices DIR        per symbol, <symbol>.series.jsonl (the output of input.prices-monthly `series`) and, when the
                       symbol has split, <symbol>.splits.csv (the file that series was built with).
  --cache DIR         the SEC response cache (default <root>/data/input.sec-companyfacts/<as-of>/).
  --as-of YYYY-MM-DD  the run's date, resolved once (default today): price rows after it are not read, and the balance
                       sheet's age is counted to it.

FUNDAMENTALS (SEC companyfacts, us-gaap):
  * Annual = 10-K / 10-K/A (20-F / 40-F when a foreign filer tags us-gaap), fp FY, 350-380 days. One value per period
    end: the LATEST-FILED fact. A comparative repeated with the same value is a duplicate (dropped, counted); a later
    filing with another value is a restatement (the later value kept, the period listed in restated_periods).
  * Fiscal years: the latest 6 distinct annual period ends (>= 300 days apart) across revenue, operating income and net
    income; 5 are shown, the 6th is a 5-year CAGR's base year.
  * ONE TAG PER FILER per concept: the latest fiscal year's tag (first in DUR_TAGS' order that has it) for every year it
    covers; a year it does not cover falls back in order, flagged <CONCEPT>_TAG_SWITCH. Another revenue tag > 2% larger or
    smaller for the same period is flagged REV_TAG_SMALLER_THAN_<tag> / REV_TAG_LARGER_THAN_<tag> (the chosen tag may be
    a component, or a gross figure). Diluted EPS untagged (a multi-class filer tags it per class) = net income / diluted
    shares, flagged EPS_DERIVED_NI_OVER_DILUTED_SHARES. No listed capex tag for the latest year: the company-specific
    tag from the 10-K's own instance (CAPEX_COMPANY_TAG), else FCF null (CAPEX_UNTAGGED).
  * TTM = latest FY + current YTD (10-Q, starting the day after that FY ends) - prior-year YTD, all on one tag; no 10-Q
    after the latest FY: TTM = FY. The span in days is recorded and flagged outside 360-370 (TTM_SPAN_<n>D), never
    rescaled. Latest diluted shares = the latest 10-Q's 3-month figure.
  * Balance sheet (instants at one date, latest filed): cash = CashAndCashEquivalentsAtCarryingValue, else Cash, else the
    restricted-inclusive total (fallbacks flagged); equity = StockholdersEquity (fallback incl. NCI); total debt = the
    LARGEST of every tag decomposition that applies at the date (debt_at), DEBT_RULES_DISAGREE when > 10% above the first,
    plus finance leases (carried from the last date within 400 days when a 10-Q omits them); the instrument tags are a
    cross-check, used and flagged DEBT_TAGS_DISAGREE when > 10% above (a convertible tagged only as an instrument).
    THIS DEBT FIGURE IS FOR EV AND THE ROIC PROXY ONLY, never a screen's numerator (that is the SEC screen, line by line).
  * Derived: revenue and EPS CAGR 3y / 5y (null when either end <= 0, with the reason); operating margin each year;
    FCF = OCF - capex - capitalised software; FCF margin; ROIC PROXY = operating income x (1 - 0.21) / (debt + equity -
    cash) (ending capital, statutory 21%, null when capital <= 0); annualised diluted-share change.
  * Splits: every per-share and share-count fact is put on today's share basis with the declared splits (EPS divided,
    shares multiplied, by every split dated after the fact's filing date), the basis of input.prices-monthly's
    close_adj. The splits file is the operator's: a spin-off is not a split and must not be in it.

PRICES AND VALUATION (input.prices-monthly, month-end rows, close_adj):
  * The price is the latest row on or before --as-of (the series' last row is its last trading day). Market cap = the
    cover count (dei:EntityCommonStockSharesOutstanding, latest, its rows of one filing summed) x price, when the cover
    date is within 150 days of the latest balance sheet; else the latest diluted weighted count (COVER_SHARES_STALE /
    COVER_SHARES_UNTAGGED). A cover count outside 0.8-1.25x diluted is kept and flagged SHARE_COUNT_MISMATCH. EV = market
    cap + debt - cash.
  * Trailing P/E (price / TTM diluted EPS; null when EPS <= 0), EV/EBIT, FCF yield (TTM FCF / market cap), P/S; P/E at
    each of the last 5 fiscal year-ends (the month-end close on or before the year-end, within 10 days; for a year-end
    inside a month, a 52/53-week calendar, the first month-end within 7 days after it, flagged in that row's
    close_basis) and today's P/E as a percentile of those (>= 3 positive ones), BOTH ON EPS AT THE STATUTORY 21% (pretax
    x 0.79 / diluted shares; the filed P/E is kept for display, and a filer with no pretax tag keeps the filed basis,
    PE_V3_ON_FILED_EPS). TAX_BENEFIT_IN_TTM_EPS / NET_INCOME_ABOVE_PRETAX_TTM mark a flattered filed EPS. FCF yield on
    the latest FY's FCF is shown beside the TTM one (FCF_TTM_VS_FY at > 1.5x or a sign change).

RANK (rank.json, RANK.md). Each component is a cross-sectional percentile (0-100, ties averaged) over every scorable name
that has it:
  QUALITY (equal weights, needs >= 4 of 6)             VALUATION (equal weights, needs >= 2 of 3)
    q1 revenue CAGR 5y (else the longest span >= 3y)     v1 FCF yield TTM                         higher is better
    q2 operating margin, 5-year average                  v2 EV/EBIT TTM, lower better; EBIT <= 0 scores 0
    q3 operating-margin trend (OLS slope, pp/yr)         v3 today's 21%-tax P/E as a percentile of its own 5-year range,
    q4 ROIC proxy (TTM, else latest FY)                     lower better; EPS <= 0 scores 0
    q5 FCF margin (TTM, else latest FY)
    q6 annualised diluted-share change (lower is better)
  COMPOSITE = 0.5 x QUALITY + 0.5 x VALUATION. A missing component of a name that meets the minimums scores the neutral 50
  (marked imputed: dropping it would count it at the mean of the name's other components). Fewer components than the
  minimum, a balance sheet older than 270 days, a stale companyfacts that could not be repaired, no price series, or no
  SEC us-gaap data -> "insufficient data" (listed with the reasons, never dropped). Sensitivities: the whole
  cross-section re-ranked with v1/q5 on FY FCF, and with v3 on the filed EPS.

TRACED. Before anything is written, every period value, cash, equity, cover count and price in every record is checked
against the response or row it cites (trace()): a value with no source fact is `invented-number`, a value read from
another period, tag or row is `wrong-row`, and either stops the run (exit 1, nothing written).

WHERE IT WRITES. Only under <root>/data/ (--root DIR, default the current folder): --out, default
<root>/data/criteria.valuation-rank/<as-of>/, must lie inside <root>/data/criteria.valuation-rank/, and a cache that is
written (online) inside <root>/data/input.sec-companyfacts/; anything else is refused (exit 2). An --offline cache is only
read, so a recorded cache may sit anywhere. Outputs: valuation.json (every record), rank.json, RANK.md. An --out that
exists and is not empty is refused (exit 2, nothing fetched or written) unless --update; a run that does not finish
removes the --out folder if it created it.

IDENTITY. A fetch needs SEC_USER_AGENT (sec_balance_sheet_screen.user_agent() refuses without one: no default of any
kind); --offline reads the cache only and needs none. No output records the User-Agent.

Usage:
  python3 modules/criteria/valuation-rank/src/valuation_rank.py --selftest       the fixtures, offline
  python3 modules/criteria/valuation-rank/src/valuation_rank.py --mutants        each rule broken in a copy: the selftest must fail
  python3 modules/criteria/valuation-rank/src/valuation_rank.py run --universe U.json --prices DIR
        [--root DIR] [--cache DIR] [--out DIR] [--update] [--offline] [--as-of YYYY-MM-DD]
Exit: 0 · 1 a check failed (a trace problem, a selftest case) · 2 usage or a refusal.
"""
import bisect, csv, datetime as dt, json, math, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODDIR = os.path.dirname(HERE)
PUBLIC = os.path.normpath(os.path.join(MODDIR, '..', '..', '..'))
sys.dont_write_bytecode = True
sys.path.append(os.path.join(PUBLIC, 'scripts'))      # appended, never prepended: nothing there may shadow the stdlib
import sec_companyfacts as scf                          # noqa: E402  the SEC cache and XBRL facts (input.sec-companyfacts)
import sec_balance_sheet_screen as sbs                  # noqa: E402  user_agent(): refuses without SEC_USER_AGENT

MODULE = 'criteria.valuation-rank'
OUTPUTS = ('valuation.json', 'rank.json', 'RANK.md')
TAX = 0.21
D, days, years_back, tag_facts, dur, is_annual, latest_filed = (scf.D, scf.days, scf.years_back, scf.tag_facts, scf.dur,
                                                                scf.is_annual, scf.latest_filed)
ANNUAL_FORMS, QUARTERLY_FORMS, ALL_FORMS = scf.ANNUAL_FORMS, scf.QUARTERLY_FORMS, scf.ALL_FORMS
UNIVERSE_FIELDS = {'symbol', 'cik', 'criteria', 'source'}
SYMBOL_RX = re.compile(r'^[A-Za-z0-9][A-Za-z0-9.\-]{0,19}$')

DUR_TAGS = {
    'revenue': ['RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenues', 'SalesRevenueNet',
                'RevenueFromContractWithCustomerIncludingAssessedTax'],
    'operating_income': ['OperatingIncomeLoss'],
    'net_income': ['NetIncomeLoss', 'ProfitLoss', 'NetIncomeLossAvailableToCommonStockholdersBasic'],
    'eps_diluted': ['EarningsPerShareDiluted', 'EarningsPerShareBasicAndDiluted'],
    'ocf': ['NetCashProvidedByUsedInOperatingActivities', 'NetCashProvidedByUsedInOperatingActivitiesContinuingOperations'],
    'capex': ['PaymentsToAcquirePropertyPlantAndEquipment', 'PaymentsToAcquireProductiveAssets',
              'PaymentsForCapitalImprovements', 'PaymentsToAcquireOtherProductiveAssets',
              'PaymentsToAcquireOtherPropertyPlantAndEquipment'],
    'cap_software': ['PaymentsToDevelopSoftware', 'PaymentsForSoftware'],
    'diluted_shares': ['WeightedAverageNumberOfDilutedSharesOutstanding',
                       'WeightedAverageNumberOfShareOutstandingBasicAndDiluted'],
    'interest_expense': ['InterestExpense', 'InterestExpenseNonoperating', 'InterestExpenseDebt'],
    'pretax_income': ['IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest',
                      'IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments'],
    'income_tax': ['IncomeTaxExpenseBenefit', 'IncomeTaxExpenseBenefitContinuingOperations'],
}
UNIT = {'eps_diluted': 'USD/shares', 'diluted_shares': 'shares'}
PER_SHARE = {'eps_diluted'}
SHARE_COUNT = {'diluted_shares'}
CASH_TAGS = ['CashAndCashEquivalentsAtCarryingValue', 'Cash', 'CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents']
EQ_TAGS = ['StockholdersEquity', 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest']


# ============================================================================================================ helpers
def finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def r6(x):
    return None if x is None else round(x, 6)


def factor_after(splits, d):
    """The product of every declared split dated after d: a per-share figure of d is divided by it, a count multiplied."""
    f = 1.0
    for s_d, k in splits:
        if s_d > d:
            f *= k
    return f


# ============================================================================================================ XBRL views
def dedupe(facts, keyf):
    """One fact per key: the latest filed. (chosen by key, stats): a same-value repeat is a duplicate, another value a
    restatement (the later-filed value wins)."""
    groups = {}
    for f in facts:
        groups.setdefault(keyf(f), []).append(f)
    out, dup, rest = {}, 0, []
    for k, fs in groups.items():
        out[k] = latest_filed(fs)
        dup += len(fs) - 1
        if len({f['val'] for f in fs}) > 1:
            rest.append(k)
    return out, {'duplicates_dropped': dup, 'restated_periods': sorted(rest)}


def view(f, tag):
    return {'val': f['val'], 'tag': tag, 'start': f.get('start'), 'end': f['end'], 'accn': f.get('accn'),
            'form': f.get('form'), 'filed': f.get('filed')}


def concept_annual(cf, tags, unit='USD'):
    """{period end: view}, one tag per filer (the latest period's), a period it does not cover from the first tag in
    order that has it, marked 'lead_tag'. Also the dedupe stats, odd units, and every tag's own annual facts."""
    per, stats, odd = {}, {}, {}
    for t in tags:
        fs, u = tag_facts(cf, t, unit)
        if u and u.startswith('OTHER_UNIT'):
            odd[t] = u
        per[t], stats[t] = dedupe([f for f in fs if is_annual(f)], lambda f: f['end'])
    out = {}
    ends = sorted(set().union(*[set(v) for v in per.values()]))
    lead = next((t for t in tags if ends and ends[-1] in per[t]), None)
    for e in ends:
        if lead and e in per[lead]:
            out[e] = view(per[lead][e], lead)
            continue
        for t in tags:
            if e in per[t]:
                out[e] = dict(view(per[t][e], t), lead_tag=lead)
                break
    return out, {t: s for t, s in stats.items() if s['duplicates_dropped'] or s['restated_periods']}, odd, per


def fiscal_year_ends(series, n=6):
    ends = sorted({e for s in series for e in s}, reverse=True)
    kept = []
    for e in ends:
        if not kept or days(e, kept[-1]) >= 300:
            kept.append(e)
        if len(kept) == n:
            break
    return kept


def ttm_from(facts, fy, tag):
    """TTM on one tag: FY + current YTD - prior-year YTD. (value, basis) or (None, reason)."""
    fy_end, fy_start = fy['end'], fy['start']
    q = [f for f in facts if f.get('form') in QUARTERLY_FORMS and f.get('start') and f['end'] > fy_end and dur(f) < 350]
    if not q:
        return fy['val'], {'basis': 'FY', 'fy_end': fy_end, 'tag': tag, 'span_days': dur(fy) + 1}
    last = max(f['end'] for f in q)
    cur = [f for f in q if f['end'] == last and abs(days(fy_end, f['start']) - 1) <= 10]
    if not cur:
        return None, 'TTM_NO_YTD'
    cur = latest_filed(cur)
    target = years_back(last, 1)
    prior = [f for f in facts if f.get('form') in QUARTERLY_FORMS and f.get('start') and abs(days(f['start'], fy_start)) <= 10
             and abs(days(target, f['end'])) <= 10]
    if not prior:
        return None, 'TTM_NO_PRIOR_YTD'
    prior = latest_filed(prior)
    span = (dur(fy) + 1) + (dur(cur) + 1) - (dur(prior) + 1)        # a 52/53-week calendar can make it 371
    return fy['val'] + cur['val'] - prior['val'], {
        'basis': 'FY+YTD-priorYTD', 'tag': tag, 'fy_end': fy_end, 'fy_accn': fy['accn'], 'span_days': span,
        'ytd': [cur['start'], cur['end'], cur['val'], cur['accn']],
        'prior_ytd': [prior['start'], prior['end'], prior['val'], prior['accn']],
        'filed_dates': [fy.get('filed'), cur.get('filed'), prior.get('filed')]}


def ttm(cf, tags, unit, fy_view, per_tag):
    """TTM on the latest FY value's tag first, then the others (each attempt uses one tag for all three parts)."""
    if fy_view is None:
        return None, 'NO_FY_VALUE'
    order = [fy_view['tag']] + [t for t in tags if t != fy_view['tag']]
    reason = None
    for t in order:
        fy = per_tag.get(t, {}).get(fy_view['end'])
        if fy is None:
            continue
        fs, _ = tag_facts(cf, t, unit)
        v, b = ttm_from(fs, fy, t)
        if v is not None:
            return v, b
        reason = reason or b
    return None, reason or 'TTM_UNAVAILABLE'


def latest_quarter_value(cf, tags, unit, after):
    """The latest 3-month (80-100 day) value from a 10-Q ending after `after`, first tag in order that has one."""
    for t in tags:
        fs, _ = tag_facts(cf, t, unit)
        q = [f for f in fs if f.get('form') in QUARTERLY_FORMS and f.get('start') and f['end'] > after and 80 <= dur(f) <= 100]
        if q:
            last = max(f['end'] for f in q)
            return view(latest_filed([f for f in q if f['end'] == last]), t)
    return None


def instant(cf, tag, d, unit='USD', tax='us-gaap'):
    fs, _ = tag_facts(cf, tag, unit, tax)
    fs = [f for f in fs if not f.get('start') and f['end'] == d and f.get('form') in ALL_FORMS]
    return view(latest_filed(fs), tag) if fs else None


def first_instant(cf, tags, d):
    for t in tags:
        v = instant(cf, t, d)
        if v is not None:
            return v
    return None


def instant_dates(cf, tag):
    fs, _ = tag_facts(cf, tag, 'USD')
    return sorted({f['end'] for f in fs if not f.get('start') and f.get('form') in ALL_FORMS})


DEBT_GROUPS = {   # max within a group (alternative tagging of the same instruments), summed across groups
    'convertible': [['ConvertibleNotesPayable'], ['ConvertibleDebt'], ['ConvertibleLongTermNotesPayable',
                    'ConvertibleNotesPayableCurrent'], ['ConvertibleDebtNoncurrent', 'ConvertibleDebtCurrent']],
    'notes': [['NotesPayable'], ['LongTermNotesPayable', 'NotesPayableCurrent'], ['SeniorNotes'], ['SeniorLongTermNotes']],
    'revolver': [['LineOfCredit'], ['LongTermLineOfCredit', 'LinesOfCreditCurrent']],
    'loans': [['LoansPayable'], ['LongTermLoansPayable', 'LoansPayableCurrent'], ['SecuredDebt'], ['UnsecuredDebt'],
              ['OtherLongTermDebt']],
    'short': [['ShortTermBorrowings'], ['CommercialPaper']],
}
# OtherLongTermDebtNoncurrent/Current are NOT instrument tags: filers use them for the same line as LongTermDebtNoncurrent,
# for a revolver also tagged LineOfCredit, for a term loan, and for "other long-term obligations" that are not debt. They
# stand in for LongTermDebtNoncurrent/Current only when those are untagged at the date.
LEASE_CARRY_DAYS = 400


def lease_at(cf, d):
    """(finance-lease liability, source date, carried?): FinanceLeaseLiability, else Noncurrent + Current; a date with no
    finance-lease tag (a 10-Q often leaves the lease note out) carries the latest earlier value within LEASE_CARRY_DAYS."""
    def at(x):
        fl = instant(cf, 'FinanceLeaseLiability', x)
        if fl is not None:
            return fl['val']
        parts = [instant(cf, t, x) for t in ('FinanceLeaseLiabilityNoncurrent', 'FinanceLeaseLiabilityCurrent')]
        return sum(p['val'] for p in parts if p) if any(parts) else None
    v = at(d)
    if v is not None:
        return v, d, False
    prior = sorted({x for t in ('FinanceLeaseLiability', 'FinanceLeaseLiabilityNoncurrent', 'FinanceLeaseLiabilityCurrent')
                    for x in instant_dates(cf, t) if x < d and days(x, d) <= LEASE_CARRY_DAYS})
    if prior:
        pv = at(prior[-1])
        if pv:
            return pv, prior[-1], True
    return 0.0, None, False


def debt_at(cf, d):
    """(total debt, detail, flags). For EV and the ROIC proxy only. Every decomposition that applies at d is computed on
    one basis (finance leases added where the tag excludes them; short-term = the larger of ShortTermBorrowings and
    CommercialPaper, since commercial paper usually sits inside short-term borrowings):
      1 LongTermDebt + short-term, unless LongTermDebt = noncurrent + current + short-term already
      2 noncurrent (LongTermDebtNoncurrent, else OtherLongTermDebtNoncurrent) + current (DebtCurrent, else the current
        portion + short-term), ONLY when a noncurrent figure is tagged at d (a current portion alone is not a total)
      3 LongTermDebtAndCapitalLeaseObligations + current, and ...IncludingCurrentMaturities + short-term (leases included)
      4 a current portion only, when nothing above applies (marked current_only)
      5 DebtLongtermAndShorttermCombinedAmount
    The largest of 1-5 is used, DEBT_RULES_DISAGREE when > 10% (and > $1M) above the first that applies. Then the
    instrument tags (max within a group, summed across groups) and hierarchy + convertibles are a cross-check: used only
    when > 10% above, flagged DEBT_TAGS_DISAGREE."""
    g = lambda t: instant(cf, t, d)
    seen = {}

    def v(t):
        x = g(t)
        if x is not None:
            seen[t] = x['val']
        return x['val'] if x is not None else None

    z = lambda *xs: float(sum(x for x in xs if x))
    ltd, nc, cur, dc = v('LongTermDebt'), v('LongTermDebtNoncurrent'), v('LongTermDebtCurrent'), v('DebtCurrent')
    stb, cp = v('ShortTermBorrowings'), v('CommercialPaper')
    onc = v('OtherLongTermDebtNoncurrent') if nc is None else None
    oc = v('OtherLongTermDebtCurrent') if cur is None else None
    clnc, clc = v('LongTermDebtAndCapitalLeaseObligations'), v('LongTermDebtAndCapitalLeaseObligationsCurrent')
    cltot = v('LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities')
    comb = v('DebtLongtermAndShorttermCombinedAmount')
    lease, lease_date, carried = lease_at(cf, d)
    noncur = nc if nc is not None else onc
    curltd = cur if cur is not None else oc
    short = float(max(x for x in (stb, cp) if x is not None)) if (stb is not None or cp is not None) else 0.0
    same = lambda a, b: a is not None and b is not None and abs(a - b) <= 0.001 * max(abs(a), abs(b), 1.0)
    # one current line tagged twice (the current portion equal to short-term borrowings) counts once
    current_all = dc if dc is not None else (max(z(curltd), short) if same(curltd, short) else z(curltd) + short)
    flags, cands = [], []                       # (rule, total on the lease-included basis, leases inside?, current only?)
    if ltd is not None:
        inside = short > 0 and noncur is not None and abs(ltd - (noncur + z(curltd) + short)) <= 0.005 * max(abs(ltd), 1.0)
        cands.append(('LongTermDebt' + (' (short-term already inside)' if inside else ' + short-term'),
                      ltd + (0.0 if inside else short) + lease, False, False))
    if noncur is not None:
        cands.append(('noncurrent' + (' (OtherLongTermDebtNoncurrent)' if nc is None else '') + ' + current',
                      noncur + current_all + lease, False, False))
    if clnc is not None or clc is not None:
        cur3 = (max(clc + short, dc) if dc is not None else clc + short) if clc is not None else current_all
        # some filers use it for the TOTAL (LongTermDebt + finance leases): with no current tag of its own and equal to
        # another decomposition's total, nothing is added to it
        if clc is None and dc is None and clnc is not None and any(abs(clnc - c[1]) <= 0.005 * max(c[1], 1.0) for c in cands):
            cur3 = 0.0
        cands.append(('LongTermDebtAndCapitalLeaseObligations + current, leases included', z(clnc) + cur3, True, False))
    if cltot is not None:
        cands.append(('...IncludingCurrentMaturities + short-term, leases included', cltot + short, True, False))
    if not cands and any(x is not None for x in (curltd, dc, stb, cp)):
        cands.append(('current portion only', current_all + lease, False, True))
    if comb is not None:
        cands.append(('DebtLongtermAndShorttermCombinedAmount', comb + lease, False, False))
    inst, inst_comps = 0.0, {}
    for grp, alts in DEBT_GROUPS.items():
        best = 0.0
        for alt in alts:
            vals = [g(t) for t in alt]
            s = sum(x['val'] for x in vals if x is not None)
            if any(x is not None for x in vals) and s > best:
                best = s
                inst_comps[grp] = {t: x['val'] for t, x in zip(alt, vals) if x is not None}
        inst += best
    if not cands and not inst_comps:
        flags.append('DEBT_NONE_TAGGED_AT_DATE')
        return 0.0 + lease, {'rule': 'none tagged', 'primary_rule': None, 'components': dict(seen), 'finance_leases': lease,
                             'candidates': {}, 'current_only': False}, \
            flags + ([f'FIN_LEASE_CARRIED_FROM_{lease_date}'] if carried and lease else [])
    primary = cands[0] if cands else ('instrument tags', inst + lease, False, False)
    used = max(cands, key=lambda c: c[1]) if cands else primary
    if used[1] > primary[1] * 1.10 and used[1] - primary[1] > 1e6:
        flags.append(f'DEBT_RULES_DISAGREE(first rule {primary[0]} {primary[1]:.0f} < {used[0]} {used[1]:.0f}; used the larger)')
    xc = []
    if inst_comps and cands:
        xc.append(('instrument tags', inst + lease, False, False))
        conv = sum(inst_comps.get('convertible', {}).values())
        if conv and inst + lease > used[1] * 1.10:
            xc.append(('hierarchy + convertibles', used[1] + conv, used[2], False))
        best = max(xc, key=lambda c: c[1])
        if best[1] > used[1] * 1.10 and best[1] - used[1] > 1e6:
            flags.append(f'DEBT_TAGS_DISAGREE(hierarchy {used[0]} {used[1]:.0f} < {best[0]} {best[1]:.0f}; used the larger)')
            used = best
    lease_used = None if used[2] else lease
    if carried and lease_used:
        flags.append(f'FIN_LEASE_CARRIED_FROM_{lease_date}')
    comps = dict(seen)
    for grp in inst_comps.values():
        comps.update({f'instrument:{k}': x for k, x in grp.items()})
    if lease_used:
        comps['finance_leases' + (f' (carried from {lease_date})' if carried else '')] = lease_used
    return used[1], {'rule': used[0], 'primary_rule': primary[0], 'components': comps, 'finance_leases': lease_used,
                     'candidates': {c[0]: c[1] for c in cands + xc}, 'current_only': used[3]}, flags


# ============================================================================================================ maths
def cagr(a, b, n):
    """(rate, reason). a = start value, b = end value, n = years."""
    if a is None or b is None:
        return None, 'MISSING_END'
    if a <= 0:
        return None, 'START_NONPOSITIVE'
    if b <= 0:
        return None, 'END_NONPOSITIVE'
    return (b / a) ** (1.0 / n) - 1.0, None


def ols_slope(ys):
    """Slope per step of ys (oldest first), None if < 3 points."""
    pts = [(i, y) for i, y in enumerate(ys) if y is not None]
    if len(pts) < 3:
        return None
    mx = sum(i for i, _ in pts) / len(pts)
    my = sum(y for _, y in pts) / len(pts)
    den = sum((i - mx) ** 2 for i, _ in pts)
    return sum((i - mx) * (y - my) for i, y in pts) / den if den else None


def pct_ranks(values, higher_better=True):
    """{key: percentile 0..100} over the finite values; ties get their average rank; n = 1 -> 50."""
    items = sorted((v, k) for k, v in values.items() if finite(v))
    n = len(items)
    out = {}
    i = 0
    while i < n:
        j = i
        while j + 1 < n and items[j + 1][0] == items[i][0]:
            j += 1
        avg = (i + j) / 2.0
        for m in range(i, j + 1):
            p = 50.0 if n == 1 else 100.0 * avg / (n - 1)
            out[items[m][1]] = p if higher_better else 100.0 - p
        i = j + 1
    return out


def own_percentile(now, hist):
    """Where `now` sits among hist (share below, ties half), 0..100; needs >= 3 history points and a finite now."""
    h = [x for x in hist if finite(x)]
    if now is None or not finite(now):
        return None, 'PE_NOW_UNAVAILABLE'
    if len(h) < 3:
        return None, f'PE_HISTORY_{len(h)}_OF_5'
    return 100.0 * (sum(x < now for x in h) + 0.5 * sum(x == now for x in h)) / len(h), None


# ============================================================================================================ prices
def read_prices(prices_dir, symbol, as_of):
    """(chart or None, why). The chart: rows (date, close_adj, src) of input.prices-monthly's series up to as_of, the
    declared splits, and flags. Each row's close_adj must sit on the splits file's basis: close / close_adj = the product
    of the splits after that date, else the series and the splits disagree (PRICES_SPLITS_MISMATCH)."""
    sp = os.path.join(prices_dir, f'{symbol}.series.jsonl')
    if not os.path.isfile(sp):
        return None, 'NO_PRICE_SERIES(no ' + os.path.basename(sp) + ')'
    splits = []
    spl = os.path.join(prices_dir, f'{symbol}.splits.csv')
    if os.path.isfile(spl):
        with open(spl, newline='') as f:
            splits = sorted((D(r['date']), float(r['ratio'])) for r in csv.DictReader(f))
    rows = []
    for line in open(sp, encoding='utf-8'):
        if not line.strip():
            continue
        x = json.loads(line)
        d_ = D(x['date'])
        if d_ <= as_of:
            rows.append((d_, float(x['close_adj']), x.get('src'), float(x['close'])))
    rows.sort()
    if not rows:
        return None, 'NO_PRICE_SERIES(no row on or before the as-of date)'
    bad = [str(r[0]) for r in rows if abs(r[3] / factor_after(splits, r[0]) - r[1]) > 1e-6 * max(1.0, abs(r[1]))]
    flags = [f'PRICES_SPLITS_MISMATCH({bad[0]}: close / close_adj is not the splits file\'s factor)'] if bad else []
    return {'rows': [(r[0], r[1], r[2]) for r in rows], 'dates': [r[0] for r in rows], 'splits': splits,
            'file': os.path.basename(sp), 'flags': flags}, None


def on_or_before(ch, d, tol=10):
    """(date, close, src) of the last row on or before d, within tol days; else None."""
    i = bisect.bisect_right(ch['dates'], D(d)) - 1
    if i < 0:
        return None
    row = ch['rows'][i]
    return row if days(row[0], d) <= tol else None


def fye_close(ch, d):
    """(row, basis) for a fiscal year-end: the month-end row on or before it within 10 days, else (a year-end inside a
    month) the first row after it within 7 days; else (None, None)."""
    r = on_or_before(ch, d)
    if r is not None:
        return r, 'on or before'
    i = bisect.bisect_right(ch['dates'], D(d))
    if i < len(ch['rows']) and days(d, ch['rows'][i][0]) <= 7:
        return ch['rows'][i], f'{days(d, ch["rows"][i][0])}d after the year-end (the month-end close)'
    return None, None


# ============================================================================================================ per name
def fundamentals(cf, splits, as_of, extra_tags=None):
    """Every SEC-derived number for one filer, each with its provenance; null_reasons for every null. extra_tags appends
    tags to a concept's list (a company-specific capex tag, 'ext:<name>')."""
    out = {'flags': [], 'null_reasons': {}, 'dedupe_stats': {}}
    out['splits'] = [[str(d), k] for d, k in splits]
    nr = out['null_reasons']
    series, per_tags = {}, {}
    tagmap = {k: list(v) + list((extra_tags or {}).get(k, [])) for k, v in DUR_TAGS.items()}
    for k, tags in tagmap.items():
        s, st, odd, per = concept_annual(cf, tags, UNIT.get(k, 'USD'))
        series[k], per_tags[k] = s, per
        if st:
            out['dedupe_stats'][k] = st
        if odd and not s:
            out['flags'].append(f'{k.upper()}_NON_USD_UNITS({";".join(odd.values())})')
    ends = fiscal_year_ends([series['revenue'], series['operating_income'], series['net_income']])
    out['fy_ends'] = ends
    if not ends:
        nr['all'] = 'NO_ANNUAL_FACTS'
        return out
    latest = ends[0]

    def norm(k, v, filed):
        if v is None:
            return None
        f = factor_after(splits, D(filed)) if filed else 1.0
        return v / f if k in PER_SHARE else v * f if k in SHARE_COUNT else v

    years = []
    for e in ends:
        y = {'end': e}
        for k in DUR_TAGS:
            v = series[k].get(e)
            y[k] = norm(k, v['val'], v['filed']) if v else None
            y[k + '_src'] = v
        if y['cap_software'] is None:
            y['cap_software_note'] = 'untagged -> 0'
        if y['eps_diluted'] is None and y['net_income'] is not None and y['diluted_shares']:
            y['eps_diluted'] = y['net_income'] / y['diluted_shares']
            y['eps_diluted_src'] = {'tag': 'DERIVED:net_income/diluted_shares', 'end': e}
            if 'EPS_DERIVED_NI_OVER_DILUTED_SHARES' not in out['flags']:
                out['flags'].append('EPS_DERIVED_NI_OVER_DILUTED_SHARES')
        # EPS at the statutory 21% on pretax income: the basis of the P/E own-range score, so a tax benefit neither
        # flatters today's P/E nor a history year's
        y['eps_norm'] = (y['pretax_income'] * (1 - TAX) / y['diluted_shares']) if y['pretax_income'] is not None and \
            y['diluted_shares'] else None
        if y['revenue_src']:
            for t in DUR_TAGS['revenue']:
                alt = per_tags['revenue'].get(t, {}).get(e)
                if t != y['revenue_src']['tag'] and alt and y['revenue']:
                    if alt['val'] > y['revenue'] * 1.02:
                        y.setdefault('flags', []).append(f'REV_TAG_SMALLER_THAN_{t}({alt["val"]:.0f})')
                    elif alt['val'] < y['revenue'] * 0.98:
                        y.setdefault('flags', []).append(f'REV_TAG_LARGER_THAN_{t}({alt["val"]:.0f})')
        for k in ('revenue', 'operating_income', 'net_income', 'ocf', 'capex', 'pretax_income'):
            src = y.get(k + '_src') or {}
            if src.get('lead_tag'):
                y.setdefault('flags', []).append(f'{k.upper()}_TAG_SWITCH({e}: {src["tag"]}; the latest year uses '
                                                 f'{src["lead_tag"]})')
        years.append(y)
    out['years'] = years
    for i, y in enumerate(years):
        for fl in y.get('flags', []):
            if fl in out['flags']:
                continue
            if i == 0 or fl.startswith('REVENUE_TAG_SWITCH') or fl.startswith('REV_TAG_'):
                out['flags'].append(fl if i == 0 or fl.startswith('REVENUE_TAG_SWITCH') else f'{fl} [{y["end"]}]')

    eq_dates = sorted(set(instant_dates(cf, EQ_TAGS[0])) | set(instant_dates(cf, EQ_TAGS[1])))
    bs_latest = eq_dates[-1] if eq_dates else None

    def balance(d):
        if d is None:
            return None
        eq, cash = first_instant(cf, EQ_TAGS, d), first_instant(cf, CASH_TAGS, d)
        debt, dinfo, dflags = debt_at(cf, d)
        liab = instant(cf, 'Liabilities', d)
        b = {'date': d, 'equity': eq['val'] if eq else None, 'equity_src': eq, 'cash': cash['val'] if cash else None,
             'cash_src': cash, 'debt': debt, 'debt_detail': dinfo, 'flags': list(dflags),
             'liabilities': liab['val'] if liab else None}
        if cash and cash['tag'] != CASH_TAGS[0]:
            b['flags'].append(f'CASH_TAG_{cash["tag"]}')
        if liab and debt is not None and debt > liab['val'] * 1.001:
            b['flags'].append('DEBT_EXCEEDS_LIABILITIES')
        return b

    for y in years[:5]:
        y['balance'] = balance(y['end'])
    out['balance_latest'] = balance(bs_latest)
    if bs_latest is None:
        nr['balance_latest'] = 'NO_EQUITY_INSTANT'
    out['balance_age_days'] = days(bs_latest, as_of) if bs_latest else None

    t = {}
    for k, tags in tagmap.items():
        if k == 'diluted_shares':
            continue
        fyv = series[k].get(latest)
        v, b = ttm(cf, tags, UNIT.get(k, 'USD'), fyv, per_tags[k])
        if v is None and fyv is not None:
            t[k], t[k + '_basis'] = norm(k, fyv['val'], fyv['filed']), {'basis': 'FY (TTM fallback)', 'why': b}
            out['flags'].append(f'TTM_FALLBACK_FY_{k}({b})')
        elif v is None:
            t[k], t[k + '_basis'] = None, b
            nr['ttm_' + k] = b
        else:
            filed = max(x for x in b.get('filed_dates', [fyv['filed']]) if x) if isinstance(b, dict) else fyv['filed']
            if k in PER_SHARE and isinstance(b, dict) and len({factor_after(splits, D(x)) for x in
                                                               b.get('filed_dates', []) if x}) > 1:
                out['flags'].append('TTM_EPS_SPANS_A_SPLIT')
            t[k], t[k + '_basis'] = norm(k, v, filed), b
    if t.get('cap_software') is None:
        t['cap_software'] = 0.0
        t['cap_software_basis'] = 'untagged -> 0'
    lq = latest_quarter_value(cf, DUR_TAGS['diluted_shares'], 'shares', latest)
    ds_fy = series['diluted_shares'].get(latest)
    if lq:
        t['diluted_shares'], t['diluted_shares_basis'] = norm('diluted_shares', lq['val'], lq['filed']), lq
    elif ds_fy:
        t['diluted_shares'], t['diluted_shares_basis'] = norm('diluted_shares', ds_fy['val'], ds_fy['filed']), ds_fy
    else:
        t['diluted_shares'] = None
        nr['diluted_shares_latest'] = 'UNTAGGED'
    if t.get('eps_diluted') is None and t.get('net_income') is not None and t.get('diluted_shares'):
        t['eps_diluted'] = t['net_income'] / t['diluted_shares']
        t['eps_diluted_basis'] = 'DERIVED: TTM net income / latest diluted shares'
        nr.pop('ttm_eps_diluted', None)
        if 'EPS_DERIVED_NI_OVER_DILUTED_SHARES' not in out['flags']:
            out['flags'].append('EPS_DERIVED_NI_OVER_DILUTED_SHARES')
    out['ttm'] = t

    cover_rows = [f for f in (tag_facts(cf, 'EntityCommonStockSharesOutstanding', 'shares', 'dei')[0])
                  if f.get('form') in ALL_FORMS]
    if cover_rows:
        last = max(f['end'] for f in cover_rows)
        same = [f for f in cover_rows if f['end'] == last]
        accn = latest_filed(same)['accn']
        vals = [f for f in same if f['accn'] == accn]
        n = sum(f['val'] for f in vals) * factor_after(splits, D(last))
        out['cover_shares'] = {'val': n, 'end': last, 'accn': accn, 'rows_summed': len(vals)}
    else:
        out['cover_shares'] = None

    rev = [y['revenue'] for y in years]                  # latest first
    eps = [y['eps_diluted'] for y in years]
    der = {}
    for n_ in (3, 5):
        if len(years) > n_:
            der[f'rev_cagr_{n_}y'], r_ = cagr(rev[n_], rev[0], n_)
            der[f'eps_cagr_{n_}y'], e_ = cagr(eps[n_], eps[0], n_)
            if r_:
                nr[f'rev_cagr_{n_}y'] = r_
            if e_:
                nr[f'eps_cagr_{n_}y'] = e_
        else:
            der[f'rev_cagr_{n_}y'] = der[f'eps_cagr_{n_}y'] = None
            nr[f'rev_cagr_{n_}y'] = nr[f'eps_cagr_{n_}y'] = f'ONLY_{len(years)}_FISCAL_YEARS'
    for y in years:
        y['op_margin'] = y['operating_income'] / y['revenue'] if y['operating_income'] is not None and y['revenue'] else None
        y['fcf'] = (y['ocf'] - y['capex'] - (y['cap_software'] or 0.0)) if y['ocf'] is not None and y['capex'] is not None \
            else None
        y['fcf_margin'] = y['fcf'] / y['revenue'] if y['fcf'] is not None and y['revenue'] else None
        b = y.get('balance')
        if b and y['operating_income'] is not None and None not in (b['debt'], b['equity'], b['cash']):
            ic = b['debt'] + b['equity'] - b['cash']
            y['invested_capital'] = ic
            y['roic_proxy'] = y['operating_income'] * (1 - TAX) / ic if ic > 0 else None
        else:
            y['roic_proxy'] = None
    m5 = [y['op_margin'] for y in years[:5]]
    have = [m for m in m5 if m is not None]
    der['op_margin_avg_5y'] = sum(have) / len(have) if len(have) >= 3 else None
    der['op_margin_avg_n'] = len(have)
    sl = ols_slope(list(reversed(m5)))
    der['op_margin_trend_pp_per_yr'] = sl * 100 if sl is not None else None
    if der['op_margin_avg_5y'] is None:
        nr['op_margin_avg_5y'] = f'ONLY_{len(have)}_MARGINS'
    if sl is None:
        nr['op_margin_trend_pp_per_yr'] = f'ONLY_{len(have)}_MARGINS'
    der['growth_for_score'], der['growth_span'] = der.get('rev_cagr_5y'), 5 if der.get('rev_cagr_5y') is not None else None
    if der['growth_for_score'] is None:
        for n_ in (4, 3):
            if len(years) > n_:
                g_, _ = cagr(rev[n_], rev[0], n_)
                if g_ is not None:
                    der['growth_for_score'], der['growth_span'] = g_, n_
                    out['flags'].append(f'GROWTH_SPAN_{n_}Y')
                    break
    sh = [y['diluted_shares'] for y in years]
    der['share_change_5y'] = (sh[0] / sh[5] - 1) if len(sh) > 5 and sh[0] and sh[5] else None
    der['dilution_ann'], der['dilution_span'] = None, None
    for n_ in (5, 4, 3):
        if len(sh) > n_ and sh[0] and sh[n_]:
            der['dilution_ann'], der['dilution_span'] = (sh[0] / sh[n_]) ** (1.0 / n_) - 1, n_
            if n_ != 5:
                out['flags'].append(f'DILUTION_SPAN_{n_}Y')
            break
    if der['share_change_5y'] is None:
        nr['share_change_5y'] = 'SHARES_MISSING_AT_AN_END' if len(sh) > 5 else f'ONLY_{len(years)}_FISCAL_YEARS'
    if t.get('ocf') is not None and t.get('capex') is not None:
        t['fcf'] = t['ocf'] - t['capex'] - (t.get('cap_software') or 0.0)
    else:
        t['fcf'] = None
        nr['ttm_fcf'] = 'CAPEX_UNTAGGED' if t.get('capex') is None else 'OCF_UNTAGGED'
        if t.get('capex') is None:
            out['flags'].append('CAPEX_UNTAGGED(no listed capex tag; likely a company-specific tag)')
    t['fcf_margin'] = t['fcf'] / t['revenue'] if t.get('fcf') is not None and t.get('revenue') else None
    t['op_margin'] = t['operating_income'] / t['revenue'] if t.get('operating_income') is not None and t.get('revenue') \
        else None
    bl = out['balance_latest']
    if bl and t.get('operating_income') is not None and None not in (bl['debt'], bl['equity'], bl['cash']):
        ic = bl['debt'] + bl['equity'] - bl['cash']
        t['invested_capital'] = ic
        t['roic_proxy'] = t['operating_income'] * (1 - TAX) / ic if ic > 0 else None
        if ic <= 0:
            nr['roic_proxy'] = 'INVESTED_CAPITAL_NONPOSITIVE'
    else:
        t['roic_proxy'] = None
        nr['roic_proxy'] = 'INPUT_MISSING'
    if bl:
        for fl in bl['flags']:
            out['flags'].append(fl)
        ie = t.get('interest_expense')
        if bl['debt'] == 0 and ie and ie > 0:
            out['flags'].append(f'DEBT_ZERO_WITH_INTEREST({ie:.0f})')
        if (bl.get('debt_detail') or {}).get('current_only') and ie and ie > 0:
            out['flags'].append(f'DEBT_CURRENT_ONLY(only a current portion is tagged at {bl["date"]}, interest {ie:.0f})')
    sp = (t.get('revenue_basis') or {}).get('span_days') if isinstance(t.get('revenue_basis'), dict) else None
    t['span_days'] = sp
    if sp is not None and not 360 <= sp <= 370:
        out['flags'].append(f'TTM_SPAN_{sp}D')
    pti, tx, ni = t.get('pretax_income'), t.get('income_tax'), t.get('net_income')
    t['eps_norm'] = pti * (1 - TAX) / t['diluted_shares'] if pti is not None and t.get('diluted_shares') else None
    if t['eps_norm'] is None:
        nr['ttm_eps_norm'] = 'PRETAX_UNTAGGED' if pti is None else 'DILUTED_SHARES_MISSING'
    above = ni is not None and ni > 0 and pti is not None and (pti <= 0 or ni > 1.15 * pti)
    nums = (f'net income {ni:.0f} vs pretax {pti:.0f}; income tax {tx if tx is None else round(tx)}'
            if ni is not None and pti is not None else f'income tax {tx if tx is None else round(tx)}')
    if tx is not None and tx < 0:
        out['flags'].append(f'TAX_BENEFIT_IN_TTM_EPS({nums})')
    elif above:
        out['flags'].append(f'NET_INCOME_ABOVE_PRETAX_TTM({nums}: discontinued operations or equity income in the filed EPS)')
    ffy = years[0].get('fcf')
    if t.get('fcf') is not None and ffy is not None:
        a, b = t['fcf'], ffy
        if (a > 0) != (b > 0) or (min(abs(a), abs(b)) > 0 and max(abs(a), abs(b)) / min(abs(a), abs(b)) > 1.5) or \
                (min(abs(a), abs(b)) == 0 and max(abs(a), abs(b)) > 0):
            out['flags'].append(f'FCF_TTM_VS_FY(TTM {a:.0f} vs FY {b:.0f})')
    der['roic_for_score'] = t.get('roic_proxy') if t.get('roic_proxy') is not None else years[0].get('roic_proxy')
    der['fcf_margin_for_score'] = t.get('fcf_margin') if t.get('fcf_margin') is not None else years[0].get('fcf_margin')
    der['fcf_margin_fy'] = years[0].get('fcf_margin')
    out['derived'] = der
    return out


def market(fund, ch):
    """Valuation from the latest month-end close and the SEC numbers."""
    m = {'null_reasons': {}, 'flags': list(ch.get('flags') or []) if ch else []}
    nr = m['null_reasons']
    last = ch['rows'][-1] if ch and ch['rows'] else None
    m['close'] = last[1] if last else None
    m['close_date'] = str(last[0]) if last else None
    m['close_src'] = last[2] if last else None
    if last is None:
        nr['close'] = 'NO_PRICE'
        return m
    if fund is None or not fund.get('fy_ends'):
        return m
    t, bl = fund['ttm'], fund.get('balance_latest')
    cov, dil = fund.get('cover_shares'), t.get('diluted_shares')
    bs_date = (bl or {}).get('date')
    current = bool(cov) and (bs_date is None or days(cov['end'], bs_date) <= 150)
    shares, basis = None, None
    if cov and current:
        shares, basis = cov['val'], 'cover (dei)'
        if dil and not 0.8 <= cov['val'] / dil <= 1.25:
            m['flags'].append(f'SHARE_COUNT_MISMATCH(cover {cov["val"]:.0f} on {cov["end"]} vs latest diluted {dil:.0f}: '
                              f'issuance/buyback after the TTM period, or a tag scale error)')
    elif dil:
        shares, basis = dil, 'latest diluted weighted'
        m['flags'].append(f'COVER_SHARES_STALE({cov["end"]})' if cov else
                          'COVER_SHARES_UNTAGGED(no cover count in companyfacts or the latest filing; diluted weighted used)')
    elif cov:
        shares, basis = cov['val'], 'cover (dei), stale'
    m['shares'], m['shares_basis'] = shares, basis
    price = last[1]
    m['market_cap'] = price * shares if shares else None
    if m['market_cap'] is None:
        nr['market_cap'] = 'NO_SHARE_COUNT'
    debt, cash = (bl or {}).get('debt'), (bl or {}).get('cash')
    m['ev'] = m['market_cap'] + debt - cash if m['market_cap'] is not None and debt is not None and cash is not None else None
    if m['ev'] is None:
        nr['ev'] = 'MCAP_DEBT_OR_CASH_MISSING'
    eps, oi, rev, fcf = t.get('eps_diluted'), t.get('operating_income'), t.get('revenue'), t.get('fcf')
    m['pe'] = price / eps if eps and eps > 0 else None
    if m['pe'] is None:
        nr['pe'] = 'EPS_NONPOSITIVE' if eps is not None else 'EPS_MISSING'
    m['ev_ebit'] = m['ev'] / oi if m['ev'] is not None and oi and oi > 0 else None
    m['ebit_nonpositive'] = oi is not None and oi <= 0
    if m['ev_ebit'] is None:
        nr['ev_ebit'] = 'EBIT_NONPOSITIVE' if m['ebit_nonpositive'] else 'EV_OR_EBIT_MISSING'
    m['fcf_yield'] = fcf / m['market_cap'] if fcf is not None and m['market_cap'] else None
    if m['fcf_yield'] is None:
        nr['fcf_yield'] = 'FCF_OR_MCAP_MISSING'
    fy0 = (fund.get('years') or [{}])[0]
    m['fcf_yield_fy'] = fy0.get('fcf') / m['market_cap'] if fy0.get('fcf') is not None and m['market_cap'] else None
    m['ps'] = m['market_cap'] / rev if m['market_cap'] and rev and rev > 0 else None
    en = t.get('eps_norm')
    m['pe_norm'] = price / en if en and en > 0 else None
    m['pe_basis'] = 'pretax x 0.79' if en is not None else 'filed EPS'
    if en is None:
        m['flags'].append(f'PE_V3_ON_FILED_EPS({fund.get("null_reasons", {}).get("ttm_eps_norm", "pretax or shares missing")})')
    hist = []
    for y in fund['years'][:5]:
        px, cb = fye_close(ch, y['end'])
        row = {'fy_end': y['end'], 'close_date': str(px[0]) if px else None, 'close': px[1] if px else None,
               'close_src': px[2] if px else None, 'close_basis': cb}
        for lab, e in (('', y['eps_diluted']), ('_norm', y.get('eps_norm'))):
            if px is None:
                pe, why = None, 'NO_PRICE_AT_FYE'
            elif e is None:
                pe, why = None, 'EPS_MISSING'
            elif e <= 0:
                pe, why = None, 'EPS_NONPOSITIVE'
            else:
                pe, why = px[1] / e, None
            row.update({'eps' + lab: e, 'pe' + lab: pe, 'reason' + lab: why})
        hist.append(row)
    m['pe_history'] = hist
    lab = '_norm' if en is not None else ''
    now, now_eps = (m['pe_norm'], en) if en is not None else (m['pe'], eps)
    m['pe_hist_n'] = sum(1 for h in hist if h['pe' + lab] is not None)
    m['eps_nonpositive_v3'] = now_eps is not None and now_eps <= 0
    if now is None:
        m['pe_pctile_own'] = None
        nr['pe_pctile_own'] = 'PE_NOW_NULL(' + ('EPS_NONPOSITIVE' if m['eps_nonpositive_v3'] else 'EPS_MISSING') + ')'
    else:
        m['pe_pctile_own'], why = own_percentile(now, [h['pe' + lab] for h in hist])
        if why:
            nr['pe_pctile_own'] = why
    m['pe_pctile_own_filed'] = own_percentile(m['pe'], [h['pe'] for h in hist])[0] if m['pe'] is not None else None
    m['eps_nonpositive_filed'] = eps is not None and eps <= 0
    return m


# ============================================================================================================ gaps, trace
def gap_code(reason):
    """A null reason mapped onto _CORE.md §B3's registry. A metric that cannot exist on these inputs (a multiple on
    earnings <= 0, a CAGR from a base <= 0) is NOCOVER; a fetch that did not answer is NOTOOL; a value looked for and
    not there is NOTFOUND."""
    r = str(reason)
    if re.search(r'OFFLINE_NOT_CACHED|HTTP_|FETCH_ERROR|NOT_JSON|INDEX_|INSTANCE_UNAVAILABLE', r):
        return 'N/A·NOTOOL'
    if re.search(r'NONPOSITIVE', r):
        return 'N/A·NOCOVER'
    return 'N/A·NOTFOUND'


def gaps(rec):
    """{field: '<registry code> (<reason>; searched <what>)'} for every null the record explains."""
    out = {}
    for part, what in (('fund', 'SEC companyfacts and the newer filings\' instances in the cache'),
                       ('mkt', 'the SEC figures above and the price series ' + str((rec.get('prices') or {}).get('file')))):
        for k, why in sorted(((rec.get(part) or {}).get('null_reasons') or {}).items()):
            out[f'{part}.{k}'] = f'{gap_code(why)} ({why}; searched {what})'
    for why in rec.get('unscorable_reasons', []):
        out.setdefault('record', [])
        out['record'].append(f'{gap_code(why)} ({why})')
    return out


def _find(cf, src, unit):
    fs, _ = tag_facts(cf, src['tag'], unit, 'us-gaap' if ':' not in src['tag'] else 'ext')
    return [f for f in fs if f.get('accn') == src.get('accn') and f['end'] == src['end'] and f.get('start') == src.get('start')]


def trace(rec, cf, ch):
    """Every period value, cash, equity, cover count and price checked against what it cites. [problem, ...]."""
    bad = []
    fund = rec.get('fund') or {}
    splits = (ch or {}).get('splits') or []
    for y in fund.get('years') or []:
        for k in DUR_TAGS:
            v, src = y.get(k), y.get(k + '_src')
            if v is None:
                continue
            where = f'{rec["symbol"]} {y["end"]} {k}'
            if not isinstance(src, dict) or not src.get('tag'):
                bad.append(f'{where}: invented-number: {v!r} cites no source fact')
                continue
            if src['tag'].startswith('DERIVED:'):
                continue
            hits = _find(cf, src, UNIT.get(k, 'USD'))
            if not hits:
                bad.append(f'{where}: invented-number: no fact {src["tag"]} {src.get("start")}..{src["end"]} in {src.get("accn")}')
                continue
            f_ = factor_after(splits, D(src['filed'])) if src.get('filed') else 1.0
            want = src['val'] / f_ if k in PER_SHARE else src['val'] * f_ if k in SHARE_COUNT else src['val']
            if src['end'] != y['end'] or not any(h['val'] == src['val'] for h in hits) or \
                    abs(want - v) > 1e-9 * max(1.0, abs(v)):
                bad.append(f'{where}: wrong-row: {v!r} is not the value of {src["tag"]} for {y["end"]} it cites')
        b = y.get('balance') or {}
        for k in ('cash', 'equity'):
            v, src = b.get(k), b.get(k + '_src')
            if v is None:
                continue
            hits = _find(cf, src, 'USD') if isinstance(src, dict) and src.get('tag') else []
            if not hits:
                bad.append(f'{rec["symbol"]} {y["end"]} {k}: invented-number: {v!r} cites no source fact')
            elif src['end'] != b['date'] or v != src['val'] or not any(h['val'] == v for h in hits):
                bad.append(f'{rec["symbol"]} {y["end"]} {k}: wrong-row: {v!r} is not {src["tag"]} at {b["date"]}')
    cov = fund.get('cover_shares')
    if cov:
        rows = [f for f in tag_facts(cf, 'EntityCommonStockSharesOutstanding', 'shares', 'dei')[0]
                if f['end'] == cov['end'] and f.get('accn') == cov['accn']]
        if not rows or abs(sum(f['val'] for f in rows) * factor_after(splits, D(cov['end'])) - cov['val']) > 1e-6:
            bad.append(f'{rec["symbol"]} cover shares: wrong-row: {cov["val"]!r} is not the cover rows of {cov["accn"]}')
    m = rec.get('mkt') or {}
    by_src = {r[2]: r for r in (ch or {}).get('rows') or []}
    pts = [('close', m.get('close'), m.get('close_src'), m.get('close_date'))] + \
        [(f'P/E row {h["fy_end"]}', h.get('close'), h.get('close_src'), h.get('close_date')) for h in m.get('pe_history') or []]
    for lab, v, src, d_ in pts:
        if v is None:
            continue
        r = by_src.get(src)
        if r is None:
            bad.append(f'{rec["symbol"]} {lab}: invented-number: {v!r} cites no row of the price series ({src!r})')
        elif r[1] != v or str(r[0]) != d_:
            bad.append(f'{rec["symbol"]} {lab}: wrong-row: {v!r} on {d_} is not row {src} ({r[1]} on {r[0]})')
    return bad


# ============================================================================================================ rank
QUALITY = [('q1_growth', 'growth_for_score', True), ('q2_op_margin_avg', 'op_margin_avg_5y', True),
           ('q3_op_margin_trend', 'op_margin_trend_pp_per_yr', True), ('q4_roic_proxy', 'roic_for_score', True),
           ('q5_fcf_margin', 'fcf_margin_for_score', True), ('q6_dilution', 'dilution_ann', False)]
VALUATION = [('v1_fcf_yield', 'fcf_yield', True), ('v2_ev_ebit', 'ev_ebit', False), ('v3_pe_own_pctile', 'pe_pctile_own', False)]
MIN_Q, MIN_V, MAX_BS_AGE = 4, 2, 270
NEUTRAL = 50.0
VARIANT_FY_FCF = {'q5_fcf_margin': ('fund', 'fcf_margin_fy'), 'v1_fcf_yield': ('mkt', 'fcf_yield_fy')}
VARIANT_V3_FILED = {'v3_pe_own_pctile': ('mkt', 'pe_pctile_own_filed'), '_v3_worst': ('mkt', 'eps_nonpositive_filed')}


def rank(recs, variant=None, write=True):
    """Adds rec['score'] to every record (write=True). Percentiles are over every scorable name that has the component; a
    missing component of a name that meets the minimum counts scores the NEUTRAL 50 (marked imputed); EBIT <= 0 scores v2
    0 and EPS <= 0 scores v3 0 (the worst multiple, not a missing one). variant: {component: ('fund'|'mkt', key)}
    replaces a component's input for a sensitivity (write=False returns {symbol: (rank, composite)})."""
    raw = {}
    for name, key, _ in QUALITY:
        src, k = (variant or {}).get(name, ('fund', key))
        raw[name] = {t: ((r.get(src) or {}).get('derived', {}) if src == 'fund' else (r.get(src) or {})).get(k)
                     for t, r in recs.items() if r.get('scorable')}
    for name, key, _ in VALUATION:
        src, k = (variant or {}).get(name, ('mkt', key))
        raw[name] = {t: ((r.get(src) or {}).get('derived', {}) if src == 'fund' else (r.get(src) or {})).get(k)
                     for t, r in recs.items() if r.get('scorable')}
    pct = {}
    for name, _, hb in QUALITY + VALUATION:
        pct[name] = pct_ranks(raw[name], hb)
    worst = {}
    for t, r in recs.items():
        m = r.get('mkt') or {}
        if r.get('scorable') and m.get('ebit_nonpositive') and m.get('ev') is not None:
            pct['v2_ev_ebit'][t] = 0.0
            worst.setdefault(t, []).append('v2_ev_ebit')
        if r.get('scorable') and m.get((variant or {}).get('_v3_worst', ('mkt', 'eps_nonpositive_v3'))[1]):
            pct['v3_pe_own_pctile'][t] = 0.0
            worst.setdefault(t, []).append('v3_pe_own_pctile')
    res = {}
    for t, r in recs.items():
        s = {'components': {}, 'insufficient_reasons': []}
        if not r.get('scorable'):
            s['insufficient_reasons'] = list(r.get('unscorable_reasons', []))
        for name, _, _ in QUALITY + VALUATION:
            s['components'][name] = {'value': r6(raw[name].get(t)) if raw[name].get(t) is not None else None,
                                     'pctile': round(pct[name][t], 2) if t in pct[name] else None, 'imputed': False}
            if name in worst.get(t, []):
                s['components'][name]['scored_worst'] = True
        qn = [n for n, _, _ in QUALITY if s['components'][n]['pctile'] is not None]
        vn = [n for n, _, _ in VALUATION if s['components'][n]['pctile'] is not None]
        s['n_quality'], s['n_valuation'] = len(qn), len(vn)
        if r.get('scorable'):
            if len(qn) < MIN_Q:
                s['insufficient_reasons'].append(f'QUALITY_COMPONENTS_{len(qn)}_OF_6')
            if len(vn) < MIN_V:
                s['insufficient_reasons'].append(f'VALUATION_COMPONENTS_{len(vn)}_OF_3')
        s['quality'] = s['valuation'] = None
        if len(qn) >= MIN_Q and len(vn) >= MIN_V:
            for name, _, _ in QUALITY + VALUATION:
                if s['components'][name]['pctile'] is None:
                    s['components'][name]['pctile'], s['components'][name]['imputed'] = NEUTRAL, True
            s['quality'] = sum(s['components'][n]['pctile'] for n, _, _ in QUALITY) / len(QUALITY)
            s['valuation'] = sum(s['components'][n]['pctile'] for n, _, _ in VALUATION) / len(VALUATION)
        s['imputed'] = [n for n, _, _ in QUALITY + VALUATION if s['components'][n]['imputed']]
        s['composite'] = 0.5 * s['quality'] + 0.5 * s['valuation'] if not s['insufficient_reasons'] and \
            s['quality'] is not None else None
        s['full_data'] = len(qn) == 6 and len(vn) == 3
        res[t] = s
    scored = sorted((t for t in recs if res[t]['composite'] is not None), key=lambda t: (-res[t]['composite'], t))
    for i, t in enumerate(scored, 1):
        res[t]['rank'] = i
    if not write:
        return {t: (res[t].get('rank'), res[t]['composite']) for t in recs}
    for t in recs:
        recs[t]['score'] = res[t]
    return scored


def sensitivities(recs):
    for key, var in (('fy_fcf', VARIANT_FY_FCF), ('v3_filed_eps', VARIANT_V3_FILED)):
        alt = rank(recs, var, write=False)
        for t, r in recs.items():
            r['score'].setdefault('sensitivity', {})[key] = {'rank': alt[t][0], 'composite': r6(alt[t][1])}


# ============================================================================================================ universe, one name
def read_universe(path):
    """(names, refusal or None). Only the declared keys; a holding field is refused, and so is a duplicate symbol."""
    try:
        u = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError) as e:
        return None, f'REFUSED: the universe file {path} is not readable JSON ({type(e).__name__})'
    if not isinstance(u, dict) or u.get('universe') != 'universe/1' or not isinstance(u.get('names'), list):
        return None, 'REFUSED: a universe file is {"universe": "universe/1", "names": [...]}'
    out, seen = [], set()
    for i, n in enumerate(u['names']):
        extra = sorted(set(n) - UNIVERSE_FIELDS) if isinstance(n, dict) else ['(not an object)']
        if extra:
            return None, (f'REFUSED: names[{i}] carries {", ".join(extra)}: a universe names instruments only '
                          f'({", ".join(sorted(UNIVERSE_FIELDS))}); a holding, weight or account never enters this lens')
        s = n.get('symbol')
        if not isinstance(s, str) or not SYMBOL_RX.match(s) or s in seen:
            return None, f'REFUSED: names[{i}] symbol {s!r} is missing, not a plain symbol, or listed twice'
        if n.get('cik') is not None and not (isinstance(n['cik'], int) and n['cik'] > 0):
            return None, f'REFUSED: names[{i}] cik {n.get("cik")!r} is not a positive integer or null'
        crit = n.get('criteria') or {}
        if not isinstance(crit, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in crit.items()):
            return None, f'REFUSED: names[{i}] criteria is {{"<set-id>": "<status ref>"}}, references only'
        seen.add(s)
        out.append({'symbol': s, 'cik': n.get('cik'), 'criteria': crit, 'source': n.get('source')})
    return out, None


def compute_name(n, cache, prices_dir, as_of):
    """One name's record from the cache and its price series; (record, the augmented companyfacts, the chart)."""
    r = {'symbol': n['symbol'], 'cik': n['cik'], 'criteria': n['criteria'], 'source': n['source'], 'raw': {},
         'unscorable_reasons': []}
    ch, why = read_prices(prices_dir, n['symbol'], as_of)
    r['prices'] = {'file': ch['file'], 'rows': len(ch['rows'])} if ch else {'file': None, 'why': why}
    if ch is None:
        r['unscorable_reasons'].append(why)
    elif ch['flags']:
        r['unscorable_reasons'].append('PRICES_SPLITS_MISMATCH')
    splits = ch['splits'] if ch else []
    fund, cf = None, {}
    if n['cik']:
        cf, path, e = scf.companyfacts(cache, n['cik'])
        r['raw']['sec_companyfacts'] = path
        if cf is None:
            cf = {}
            r['filer_class'] = 'NO_SEC_XBRL'
            r['unscorable_reasons'].append(f'NO_SEC_XBRL({e})')
        else:
            cls_, us_end, ifrs_end = scf.taxonomy_state(cf)
            r['filer_class'], r['taxonomy_latest_fy'] = cls_, {'us-gaap': us_end, 'ifrs-full': ifrs_end}
            if cls_ == 'US_GAAP':
                cf, finfo = scf.augment(cache, cf, n['cik'])
                fund = fundamentals(cf, splits, as_of)
                if fund['null_reasons'].get('ttm_fcf') == 'CAPEX_UNTAGGED':
                    cf, xtag, xwhy = scf.capex_ext(cache, cf, n['cik'], finfo)
                    finfo['capex_ext'] = {'tag': xtag, 'why': xwhy}
                    if xtag:
                        fund = fundamentals(cf, splits, as_of, extra_tags={'capex': [xtag]})
                        fund['flags'].append(f'CAPEX_COMPANY_TAG({xtag[4:]}, read from the filings\' XBRL instances)')
                    else:
                        fund['flags'].append(f'CAPEX_EXT_NOT_FOUND({xwhy})')
                fund['flags'] = finfo['flags'] + fund['flags']
                r['filings'] = finfo
                r['raw']['sec_submissions'] = finfo['submissions_raw']
                if finfo['unscorable']:
                    r['unscorable_reasons'].append(finfo['unscorable'])
                if fund.get('balance_age_days') is not None and fund['balance_age_days'] > MAX_BS_AGE:
                    r['unscorable_reasons'].append(f'STALE_BALANCE_SHEET({fund["balance_latest"]["date"]})')
                if not fund.get('fy_ends'):
                    r['unscorable_reasons'].append('NO_ANNUAL_FACTS')
                if any('NON_USD' in f for f in fund['flags']):
                    r['unscorable_reasons'].append('NON_USD_UNITS')
            else:
                r['unscorable_reasons'].append(cls_)
    else:
        r['filer_class'] = 'NO_SEC_XBRL'
        r['unscorable_reasons'].append('NO_SEC_XBRL(no CIK in the universe file)')
    r['fund'] = fund
    r['mkt'] = market(fund, ch) if ch and ch['rows'] else None
    r['scorable'] = not r['unscorable_reasons'] and fund is not None and r['mkt'] is not None
    r['gaps'] = gaps(r)
    return r, cf, ch


# ============================================================================================================ outputs
def f_pct(x, d=1):
    return '—' if x is None else f'{x * 100:.{d}f}%'


def f_num(x, d=1):
    return '—' if x is None else f'{x:.{d}f}'


def f_money(x):
    if x is None:
        return '—'
    return f'${x / 1e9:.2f}B' if abs(x) >= 1e9 else f'${x / 1e6:.0f}M'


def comp_cell(c, kind, n=None):
    v, p = c['value'], c['pctile']
    if c.get('imputed'):
        return f'— ({p:.0f}*)'
    if c.get('scored_worst') and v is None:
        return '≤0 (0)'
    if v is None:
        return '—'
    s = {'pct': f'{v * 100:.1f}%', 'pp': f'{v:+.2f}pp', 'x': f'{v:.1f}x'}.get(kind) or (f'{v:.0f}' + (f' n{n}' if n is not None else ''))
    return f'{s} ({p:.0f})' if p is not None else s


KINDS = {'q1_growth': 'pct', 'q2_op_margin_avg': 'pct', 'q3_op_margin_trend': 'pp', 'q4_roic_proxy': 'pct',
         'q5_fcf_margin': 'pct', 'q6_dilution': 'pct', 'v1_fcf_yield': 'pct', 'v2_ev_ebit': 'x', 'v3_pe_own_pctile': 'n'}


def rec_flags(r):
    return sorted(set((r.get('fund') or {}).get('flags', []) + (r.get('mkt') or {}).get('flags', [])))


def crit_cell(r):
    return ', '.join(f'{k}: {v}' for k, v in sorted((r.get('criteria') or {}).items())) or '—'


def table(rows, recs):
    hdr = ['#', 'Symbol', 'Composite', 'Quality', 'Value', 'Rev CAGR 5y', 'Op mgn avg', 'Mgn trend', 'ROIC proxy', 'FCF mgn',
           'Dilution/yr', 'FCF yld', 'EV/EBIT', 'P/E own pctl (21% tax)', 'P/E filed / 21% tax', 'FCF yld FY',
           '# if FY FCF / filed-EPS v3', 'Mkt cap', 'Criteria refs (the fork\'s)', 'Flags']
    out = ['| ' + ' | '.join(hdr) + ' |', '|' + '---|' * len(hdr)]
    for t in rows:
        r = recs[t]
        s, m = r['score'], r.get('mkt') or {}
        c = s['components']
        fl = [re.sub(r'\(.*', '', x) for x in rec_flags(r)]
        out.append('| ' + ' | '.join([
            str(s.get('rank', '')), f'**{t}**', f_num(s['composite']), f_num(s['quality']), f_num(s['valuation'])] +
            [comp_cell(c[n], KINDS[n], m.get('pe_hist_n') if n == 'v3_pe_own_pctile' else None) for n, _, _ in QUALITY + VALUATION] +
            [f'{f_num(m.get("pe"))} / {f_num(m.get("pe_norm"))}', f_pct(m.get('fcf_yield_fy')),
             ' / '.join(str((s.get('sensitivity', {}).get(k) or {}).get('rank') or '—') for k in ('fy_fcf', 'v3_filed_eps')),
             f_money(m.get('market_cap')), crit_cell(r), ', '.join(sorted(set(fl)))[:120]]) + ' |')
    return out


def caveats(recs):
    c = ['A rank is arithmetic on filed numbers and month-end prices, relative to THIS universe: a high quality score means '
         'better than these peers, not good in absolute terms. It is not an investment case and decides nothing.',
         'Criteria refs are the fork\'s own per-set references, carried as given; this lens never reads, recomputes or '
         'scores a criteria status.',
         'Total debt is for EV and the ROIC proxy, not a screen\'s numerator: the largest tag decomposition at the date, '
         'cross-checked against the instrument tags; operating leases excluded, finance leases included. Cash is cash and '
         'equivalents; short-term investments are not netted, so EV is conservative for cash-rich names.',
         'ROIC is a proxy: TTM operating income x 0.79 over ENDING capital (debt + equity - cash), no goodwill or lease '
         'adjustment.',
         'TTM EPS is FY + YTD - prior YTD of diluted EPS, an approximation when the share count moves.',
         'Prices are month-end closes (input.prices-monthly): a fiscal year-end inside a month reads the month-end close '
         'within 7 days after it (close_basis in the P/E history). No dividends: no total return is computed here.',
         'The P/E own-range percentile uses at most 5 year-end points, so it moves in steps of 100/n (nN); missing '
         'components score the neutral 50 (marked *).',
         'Fundamentals carry the latest-filed value per period; restated_periods in valuation.json lists each restatement.',
         'Every null carries a registry gap code with what was searched (gaps in valuation.json).']
    for prefix, what in (
            ('SHARE_COUNT_MISMATCH', 'cover count differs from the latest diluted count by > 25%; market cap uses the cover count'),
            ('COVER_SHARES_STALE', 'cover count old; the latest diluted count is used'),
            ('DEBT_TAGS_DISAGREE', 'the instrument tags ran > 10% above the hierarchy and were used'),
            ('DEBT_RULES_DISAGREE', 'two tag decompositions differ by > 10%; the larger is used'),
            ('COMPANYFACTS_LAGGED', 'a filing newer than companyfacts was read from its own XBRL instance'),
            ('CAPEX_COMPANY_TAG', 'capex read from a company-specific tag in the filing\'s own instance'),
            ('CAPEX_UNTAGGED', 'no capex tag: FCF, FCF margin and FCF yield null'),
            ('FCF_TTM_VS_FY', 'TTM FCF and the latest fiscal year\'s FCF differ by > 1.5x or in sign'),
            ('TAX_BENEFIT_IN_TTM_EPS', 'TTM income tax is a benefit; the filed P/E is flattered'),
            ('NET_INCOME_ABOVE_PRETAX_TTM', 'TTM net income > 1.15x pretax with tax paid; the filed P/E is flattered'),
            ('PE_V3_ON_FILED_EPS', 'no pretax tag: v3 on the filed EPS'),
            ('TTM_SPAN_', 'TTM covers other than 360-370 days of flows; not rescaled')):
        names = sorted(t for t, r in recs.items() if any(f.startswith(prefix) for f in rec_flags(r)))
        if names:
            c.append(f'{prefix}: {", ".join(names)}: {what}.')
    return c


def write_rank_md(recs, scored, meta, out):
    insuff = sorted(t for t, r in recs.items() if r['score']['composite'] is None)
    L = [f'# RANK: {os.path.basename(out)} (deterministic numbers; `{MODULE}`)', '',
         '> **A shortlist, never a decision.** A rank here is arithmetic on filed numbers and month-end prices. It is not '
         'an investment case (why the business compounds, evidence the edge is real, valuation against growth, the next '
         'dated test, a kill condition, why it beats the core holding or waiting), and it reads no criteria set: the '
         'criteria refs column is the fork\'s own reference, carried as given.', '',
         f'Generated {meta["generated"]} · as of {meta["as_of"]} · month-end closes of {meta["price_date"]} · universe '
         f'{meta["universe"]} names, {meta["scored"]} ranked, {len(insuff)} "insufficient data", {meta["full_data"]} with '
         f'all 9 components.', '',
         '## How the composite is built',
         'Each component is a cross-sectional percentile (0–100, ties averaged) over every scorable name that has it. '
         '**Quality** = the mean of six: q1 revenue CAGR 5y (the longest span ≥3y if not, flagged `GROWTH_SPAN_*`), q2 '
         '5-year average operating margin, q3 operating-margin trend (OLS slope, pp/yr), q4 ROIC proxy, q5 TTM FCF margin, '
         'q6 annualised diluted-share change (lower is better); ≥4 of 6 needed. **Valuation** = the mean of three: v1 TTM '
         'FCF yield, v2 EV/EBIT (lower better), v3 today\'s P/E as a percentile of its own P/E at the last 5 fiscal '
         'year-ends (lower better), on EPS at the statutory 21%; ≥2 of 3 needed. A missing component scores the neutral '
         '50, shown `— (50*)`; EBIT ≤ 0 scores v2 0 and EPS ≤ 0 scores v3 0, shown `≤0 (0)`. **Composite = 50% quality + '
         '50% valuation.** Cells read `value (percentile)`. `# if FY FCF / filed-EPS v3` is the rank when the whole '
         'cross-section is re-ranked with v1/q5 on FY FCF, or with v3 on the filed EPS: a rank that moves a long way on '
         'one of them is fragile.', '', '## Ranked']
    L += table(scored, recs)
    L += ['', '## Insufficient data (listed, not dropped)', '| Symbol | Why |', '|---|---|']
    for t in insuff:
        L.append(f'| {t} | {", ".join(recs[t]["score"]["insufficient_reasons"])} |')
    L += ['', '## Caveats (read before using any row)'] + [f'- {c}' for c in meta['caveats']] + ['']
    return '\n'.join(L)


def guard_out(out, update):
    if os.path.isdir(out) and os.listdir(out) and not update:
        return (f'REFUSED: {out} already exists and holds {len(os.listdir(out))} entries. A pass folder is never '
                f'overwritten by accident: give a new --out, or --update to rewrite {", ".join(OUTPUTS)} there.')
    if os.path.exists(out) and not os.path.isdir(out):
        return f'REFUSED: {out} exists and is not a folder.'
    return None


def run(universe, prices_dir, cache, as_of):
    """(recs, scored, trace problems)."""
    recs, problems = {}, []
    for n in universe:
        r, cf, ch = compute_name(n, cache, prices_dir, as_of)
        problems += trace(r, cf, ch)
        recs[n['symbol']] = r
    scored = rank(recs)
    sensitivities(recs)
    return recs, scored, problems


def write_outputs(recs, scored, out, as_of, universe_path):
    gen = scf.stamp()
    dates = sorted({r['mkt']['close_date'] for r in recs.values() if r.get('mkt') and r['mkt'].get('close_date')})
    meta = {'generated': gen, 'as_of': str(as_of), 'price_date': ', '.join(dates[-3:]) or '—', 'universe': len(recs),
            'scored': len(scored),
            'full_data': sum(1 for r in recs.values() if r['score'].get('full_data') and r['score']['composite'] is not None)}
    meta['caveats'] = caveats(recs)
    os.makedirs(out, exist_ok=True)
    json.dump({'module': MODULE, 'generated': gen, 'as_of': str(as_of), 'universe_file': os.path.basename(universe_path),
               'names': {t: r for t, r in sorted(recs.items())}}, open(os.path.join(out, 'valuation.json'), 'w'), indent=1,
              default=str)
    rk = {'module': MODULE, 'generated': gen, 'note': 'A shortlist, never a decision. See the module docstring for the method.',
          'method': {'quality': [n for n, _, _ in QUALITY], 'valuation': [n for n, _, _ in VALUATION],
                     'weights': 'equal within each half; composite = 0.5 quality + 0.5 valuation',
                     'missing_component': 'scored the neutral 50 (imputed) once the minimum counts are met',
                     'worst_multiple': 'EBIT <= 0 scores v2 0; EPS (21% tax basis) <= 0 scores v3 0',
                     'min_components': {'quality': MIN_Q, 'valuation': MIN_V}, 'max_balance_sheet_age_days': MAX_BS_AGE},
          'meta': meta,
          'ranked': [{'symbol': t, 'rank': recs[t]['score']['rank'], 'composite': r6(recs[t]['score']['composite']),
                      'quality': r6(recs[t]['score']['quality']), 'valuation': r6(recs[t]['score']['valuation']),
                      'components': recs[t]['score']['components'], 'full_data': recs[t]['score']['full_data'],
                      'imputed_neutral_50': recs[t]['score'].get('imputed'), 'sensitivity': recs[t]['score'].get('sensitivity'),
                      'pe_filed': r6((recs[t]['mkt'] or {}).get('pe')), 'pe_21pct_tax': r6((recs[t]['mkt'] or {}).get('pe_norm')),
                      'fcf_yield_ttm': r6((recs[t]['mkt'] or {}).get('fcf_yield')),
                      'fcf_yield_fy': r6((recs[t]['mkt'] or {}).get('fcf_yield_fy')),
                      'criteria': recs[t]['criteria'], 'flags': rec_flags(recs[t])} for t in scored],
          'insufficient_data': [{'symbol': t, 'reasons': r['score']['insufficient_reasons'], 'gaps': r['gaps'].get('record'),
                                 'components': r['score']['components']}
                                for t, r in sorted(recs.items()) if r['score']['composite'] is None]}
    json.dump(rk, open(os.path.join(out, 'rank.json'), 'w'), indent=1, default=str)
    open(os.path.join(out, 'RANK.md'), 'w').write(write_rank_md(recs, scored, meta, out))
    return meta


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return mutants()
    if argv[:1] != ['run']:
        print(__doc__)
        return 2
    a, flags, i = {}, set(), 1
    while i < len(argv):
        if argv[i] in ('--offline', '--update'):
            flags.add(argv[i][2:])
            i += 1
        elif argv[i].startswith('--') and i + 1 < len(argv):
            a[argv[i][2:]] = argv[i + 1]
            i += 2
        else:
            print(f'unknown argument {argv[i]!r}\n' + __doc__)
            return 2
    if 'universe' not in a or 'prices' not in a:
        print('run needs --universe U.json and --prices DIR\n' + __doc__)
        return 2
    as_of = D(a['as-of']) if a.get('as-of') else dt.date.today()
    root = os.path.abspath(a.get('root', '.'))
    out = os.path.abspath(a.get('out') or os.path.join(root, 'data', MODULE, str(as_of)))
    refusal = scf.under_data(out, root, MODULE) or guard_out(out, 'update' in flags)
    if refusal:
        print(refusal, file=sys.stderr)
        return 2
    universe, why = read_universe(a['universe'])
    if why:
        print(why, file=sys.stderr)
        return 2
    if not os.path.isdir(a['prices']):
        print(f'REFUSED: --prices {a["prices"]} is not a folder', file=sys.stderr)
        return 2
    offline = 'offline' in flags
    cache_dir = a.get('cache') or scf.default_cache(root, as_of)
    # a cache that is written (online) lives under <root>/data/input.sec-companyfacts/; offline it is only read, so a
    # recorded cache may stay an argument anywhere
    refusal = None if offline else scf.under_data(cache_dir, root, scf.MODULE)
    if refusal:
        print(refusal, file=sys.stderr)
        return 2
    ua = None if offline else sbs.user_agent()          # refuses (exit) without SEC_USER_AGENT, before any fetch
    cache = scf.Cache(cache_dir, offline=offline, ua=ua)
    created = not os.path.exists(out)
    try:
        recs, scored, problems = run(universe, a['prices'], cache, as_of)
        cache.write_log()
        if problems:
            for p in problems:
                print(p, file=sys.stderr)
            print(f'TRACE FAILED: {len(problems)} value(s) not traced to what they cite; nothing written', file=sys.stderr)
            if created and os.path.isdir(out):
                shutil.rmtree(out)
            return 1
        meta = write_outputs(recs, scored, out, as_of, a['universe'])
    except BaseException:
        if created and os.path.isdir(out):
            shutil.rmtree(out)
        raise
    print(json.dumps({'universe': meta['universe'], 'scored': meta['scored'], 'full_data': meta['full_data'],
                      'top': [(t, round(recs[t]['score']['composite'], 1)) for t in scored[:15]]}), file=sys.stderr)
    print(f'wrote {", ".join(OUTPUTS)} to {out}', file=sys.stderr)
    return 0


def selftest():
    sys.path.append(HERE)
    import selftest_valuation_rank as st                # src/selftest_valuation_rank.py: the fixtures and the cases
    return st.selftest(sys.modules[__name__])


def mutants():
    sys.path.append(HERE)
    import selftest_valuation_rank as st
    return st.mutants(os.path.abspath(__file__))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
