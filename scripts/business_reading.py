#!/usr/bin/env python3
"""scripts/business_reading.py: what the annual report says the business is, read by a person or a model and checked by code. It calls
no model and asks no site. Standard library only.

  business_reading.py sheet PAGE --url URL --ticker T [--out FILE]
        PAGE is a saved 10-K. Finds its business section (Item 1) whole and lists every sentence that holds a word of an activity a
        screening set can exclude (WORDS). Exit 1 and `N/A·SECTION` when the section is not found whole, or the address holds no accession number: nothing is read from it.
  business_reading.py check PAGE --url URL --ticker T --reading FILE --out-dir OUT
        Builds the sheet again from the page, checks the reading against it and only then writes OUT/<T>.business.json, which
        `screen_to_evidence.py --judge SET OUT` reads. Any refusal: exit 1, nothing written.
  business_reading.py --selftest [--mutant NAME]      with no --mutant, every mutant of MUTANTS is run too and must be caught

The reading, one JSON object:
  {"ticker": T, "sheet": <the sheet's `sheet` value>, "read_whole_section": true,
   "main_activity": {"is": "other" or an activity id, "quote": "<the filing's own words that say what the company does>"},
   "rulings": [{"n": 1, "line": [ids] or [], "why": <one of WHY, when `line` is empty>}, ...],
   "also": [{"line": [ids], "quote": "<a line of business the word list did not catch>"}]}
The sheet's `activities` names every activity in plain words; `other` means none of them. An activity with no word list is found only by
reading, and goes into `also` with its quote. The checked file keeps the ids as `asked`: `--judge` holds a test on an id that was not asked.
Read the whole section, then rule on each listed sentence: does it name one of the company's OWN lines of business, however small?
In doubt ("meat" that may be pork, a part made for missiles), name the line: a line that is named and is not the main activity can hold a
company under a set that reads this list, never fail it. A line left out can clear it.

Refused, each under its code:
  sheet    the reading was made from another page or another word list
  ruling   a listed sentence with no ruling, two rulings, or a ruling on no listed sentence
  why      an empty `line` without one of the reasons in WHY
  id       an activity that the sheet does not name
  quote    a quote that is not in the business section, or says too little (under six words)
  whole    no statement that the whole section was read. The word list finding nothing is never "none": a brewer may write only "brands"
  main     a main activity that no ruling and no `also` names as a line of business
A sentence ruled "not a line" is kept in the output with its reason, so that whoever reads the report can disagree.
Not covered: a 20-F or 40-F (its business is in Item 4 or in an annex), and a company whose 10-K takes Item 1 from another document.
"""
import hashlib
import html
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import verify_citations  # noqa: E402  the match rule the run's own check applies

MUTANT = None
MUTANTS = ('sheet', 'ruling', 'why', 'id', 'quote', 'main', 'quote-anywhere', 'contents-page', 'short-section', 'cut-at-mention', 'also-dropped', 'split-word', 'whole', 'no-accession',
           'words-uncovered', 'activity-unnamed', 'asked-dropped', 'plain-outside-mark')
WHY = {'not_ours': "a customer's, supplier's, competitor's or partner's business, or an end market the company sells ordinary goods into",
       'own_use': "the company's own insurance, loans, bank or benefits",
       'rule_or_risk': 'a law, a licence, a risk or a policy',
       'other_meaning': 'the word means something else here',
       'past': 'a business the filing says it has sold or ended'}
# The words of each activity. Wide on purpose: a word too many costs one ruling, a word too few hides a line of business.
WORDS = {
    'act_banking_interest': r'banks?|banking|lending|lenders?|loans?|mortgages?|consumer finance|financial services|captive finance|credit cards?|'
                            r'finance (?:arm|company|subsidiar(?:y|ies)|segment|receivables)|financing (?:arm|subsidiar(?:y|ies)|segment|receivables|solutions)',
    'act_insurance_conventional': r'insurance|insurers?|reinsur\w+|annuit(?:y|ies)|warrant(?:y|ies) contracts?|service contracts?',
    'act_alcohol': r'alcohol(?:ic)?|wines?|winer(?:y|ies)|beers?|brew(?:er|ers|ery|eries|ing)|distill(?:er|ers|ery|eries)|distilled|spirits|liquors?|vodka|'
                   r'whiske?ys?|bourbon|tequila|rum|gin|brandy|champagne|cocktails?|sake|seltzers?|ciders?|taverns?|pubs?',
    'act_tobacco': r'tobacco|cigar\w*|nicotine|vap(?:e|es|ing|or)|e-?liquids?|hookah|shisha|smok(?:ing|eless|e-free)',
    'act_cannabis_recreational': r'cannabis|marijuana|cannabinoids?|hemp|thc|cbd|dispensar(?:y|ies)|psilocybin',
    'act_pork': r'pork|pigs?|hogs?|swine|bacon|ham|sausages?|pepperoni|hot dogs|meats?|lard|gelatin',
    'act_gambling': r'gambling|gaming|casinos?|lotter(?:y|ies)|betting|bets?|wager\w*|sportsbooks?|slot machines?|poker|bingo|racetracks?|sweepstakes',
    'act_adult_entertainment': r'pornograph\w*|adult (?:entertainment|content|films?|magazines?)|sexually explicit|erotic\w*|strip clubs?|nightclubs?|'
                               r"gentlemen[’']s clubs?",
    'act_music': r'music\w*|songs?|concerts?|radio stations?|recording artists?',
    'act_cinema_film': r'films?|movies?|motion pictures?|cinemas?|theatrical|theat(?:er|re)s?|television|broadcast\w*',
    'act_weapons_conventional': r'weapons?|weaponry|missiles?|munitions?|ammunition|warheads?|explosives?|bombs?|ordnance|torpedo\w*|rockets?|artillery|'
                                r'lethal\w*|defen[cs]e|military|warfighters?|combat|fuz(?:e|es|ing)|propellants?|tactical',
    'act_weapons_nuclear': r'nuclear (?:weapons?|warheads?|deterren\w+)|strategic deterrent|thermonuclear|ballistic missiles?',
    'act_weapons_controversial': r'cluster (?:munitions?|bombs?)|land ?mines?|depleted uranium|white phosphorus|biological weapons?|chemical weapons?',
    'act_firearms_civilian': r'firearms?|guns?|rifles?|pistols?|handguns?|revolvers?|shotguns?|silencers?|suppressors?',
}
# Every activity a set can name (criteria/blocks.json), in plain words: the reader sees them all, so "other" is an answer to a question asked.
PLAIN = {
    'act_weapons_controversial': 'makes cluster munitions, land mines, or biological or chemical weapons, or parts made for them',
    'act_weapons_nuclear': 'makes nuclear weapons, or parts made for them',
    'act_weapons_conventional': 'makes weapons, ammunition or missiles for armed forces, or parts made for them',
    'act_defence_non_weapon': 'sells goods or services that are not weapons to armed forces',
    'act_firearms_civilian': 'makes or sells guns or ammunition for private buyers',
    'act_banking_interest': 'a bank or lender that earns interest',
    'act_insurance_conventional': 'sells insurance or reinsurance',
    'act_tobacco': 'makes or sells tobacco or nicotine products',
    'act_cannabis_recreational': 'grows, makes or sells cannabis for recreational use',
    'act_alcohol': 'makes or sells alcoholic drinks',
    'act_gambling': 'runs casinos, betting or lotteries, or makes gambling machines or software',
    'act_adult_entertainment': 'makes, sells or shows pornography or other adult entertainment',
    'act_pork': 'raises pigs, or makes or sells pork',
    'act_food_non_kosher_species': 'makes or sells food from species that are not kosher, such as pork or shellfish',
    'act_coal_thermal_mining': 'mines or sells coal that is burned for power or heat',
    'act_coal_thermal_power': 'makes electricity from coal',
    'act_oil_gas_unconventional': 'gets oil or gas from shale or oil sands, or by fracking',
    'act_prisons_private': 'builds or runs prisons or detention centers for profit',
    'act_lending_predatory': 'lends at very high cost, such as payday or title loans',
    'act_animal_testing_nonmedical': 'tests products that are not medical on animals',
    'act_abortion_euthanasia': 'performs or supports abortion, euthanasia or assisted suicide, or makes products for them',
    'act_contraceptives': 'makes contraceptives',
    'act_embryonic_research': 'does research on human embryos or with stem cells taken from them',
    'act_contraceptives_sale': 'sells contraceptives',
    'act_assisted_reproduction': 'offers or uses in vitro fertilization or a similar procedure',
    'act_human_cloning': 'does research to clone human beings',
    'act_gender_transition': 'performs or offers procedures or medicines to change sex characteristics',
    'act_ai_excluded_uses': 'makes artificial intelligence for a use a set may exclude, such as weapons that choose their own targets or mass surveillance',
    'act_sfr_mass_ownership': 'owns single-family homes in large numbers and rents them out',
    'act_music': 'makes, sells or broadcasts music',
    'act_cinema_film': 'makes, shows or broadcasts films or television',
    'act_advertising_excluded': 'sells advertising for goods a set may exclude, such as alcohol or gambling',
    'act_gold_silver_deferred': 'trades gold or silver with payment or delivery later',
    'act_spyware': 'makes software that watches people in secret',
    'act_oil_gas_arctic': 'gets oil or gas in the Arctic',
    'act_palm_oil': 'grows or processes palm oil',
}
NOT_ASKED = {'act_all_listed'}                            # a sum of the others, no business of its own
OTHER = 'The company\'s main business is none of the activities listed here.'


RX = {k: re.compile(rf'\b(?:{v})\b', re.I) for k, v in WORDS.items()}
BLOCK = re.compile(r'</?(?:p|div|tr|li|h[1-6]|table|br|hr)\b[^>]*>', re.I)
TITLE = r'(?:our|the|descriptionof|narrativedescriptionof)?business'          # a filing can print the word "Item" in a cell of its own: then the title is needed
START = re.compile(rf'(?:parti)?(?:items?1(and2|2)?(?:{TITLE}.*)?|1{TITLE})$')
END1 = re.compile(r'(?:partii?)?(?:items?(?:1a(?:riskfactors.*)?|1b(?:unresolved.*)?|1c(?:cyber.*)?)|1ariskfactors|1bunresolvedstaffcomments)$')
END2 = re.compile(r'(?:partii?)?items?(?:2(?:descriptionof)?(?:our)?propert.*|2$|3legal.*)$')
LEAST = 4000                                              # characters: shorter is a line of the contents page or a pointer to another document


class Refused(Exception):
    pass


TAGGED = '\x00'                                           # where an inline tag stood


def plain(s):
    return re.sub(r'\s+', ' ', s.replace(TAGGED, ' ')).strip()


def marked_lines(body):
    """The page's lines, a mark where each inline tag stood. A filing can put a tag inside a word ("al<span>cohol"): the quote check reads
    a space there, the word list must read both ways."""
    t = re.sub(r'<ix:header\b.*?</ix:header>|<script.*?</script>|<style.*?</style>', ' ', body, flags=re.S | re.I)
    t = html.unescape(re.sub(verify_citations.TAG, TAGGED, BLOCK.sub('\n', t.replace(TAGGED, ' '))))
    return [x for x in t.split('\n') if plain(x)]


def section(body):
    """The lines of Item 1, from its heading to the next item's heading. A heading is a line of its own; the contents page has the same
    headings, so the longest stretch is the section. None when no stretch is long enough."""
    marked = marked_lines(body)
    ls = [plain(x) for x in marked]
    heads = [re.sub(r'[\W_]+', '', x).lower() if len(x) < 200 else '' for x in ls]
    best = None
    for i, h in enumerate(heads):
        m = START.match(h) if h else None
        if not m:
            continue
        ends = (j for j in range(i + 1, len(heads)) if heads[j] and
                (END1.match(heads[j]) or END2.match(heads[j]) and not (m.group(1) and 'item2' in heads[j].replace('items', 'item'))
                 or MUTANT == 'cut-at-mention' and re.search(r'\bitem 1a\b', ls[j], re.I)))
        end = next(ends, None)
        if end is None:
            continue
        size = sum(len(x) for x in ls[i:end])
        if best is None or size > best[0]:
            best = (size, marked[i:end], ls[end])
        if MUTANT == 'contents-page':
            break
    if best is None or best[0] < LEAST and MUTANT not in ('short-section', 'contents-page'):
        return None
    return best


def sentences(marked):
    """[(the sentence as the quote check reads it, the same with the tags' gaps closed)], each once"""
    out = {}
    for one in marked:
        for s in re.split(r'(?<=[.!?;])[\s\x00]+(?=[A-Z“"•])', one):
            out.setdefault(plain(s), re.sub(r'\s+', ' ', s.replace(TAGGED, ' ' if MUTANT == 'split-word' else '')))
    return list(out.items())


def build_sheet(body, url, ticker):
    got = section(body)
    if got is None:
        raise Refused('N/A·SECTION: the business section (Item 1) was not found whole on this page; nothing is read from it')
    acc = re.search(r'/(\d{10})-?(\d{2})-?(\d{6})(?:/|$)', url)
    if not acc and MUTANT != 'no-accession':
        raise Refused(f'N/A·SECTION: no accession number in the address, so the filing cannot be named: {url}')
    size, marked, after = got
    ls, listed = [plain(x) for x in marked], []
    for s, closed in sentences(marked):
        ids = [k for k, r in RX.items() if r.search(s) or r.search(closed)]
        if ids:
            listed.append({'n': len(listed) + 1, 'words': sorted({m.group(0).lower() for k in ids for m in RX[k].finditer(s + ' ' + closed)}), 'asks': ids, 'text': s})
    named = {k: v for k, v in PLAIN.items() if not (MUTANT == 'activity-unnamed' and k == 'act_coal_thermal_mining')}
    mark = hashlib.sha256(json.dumps([url, ls, WORDS] + ([] if MUTANT == 'plain-outside-mark' else [named, OTHER]), sort_keys=True).encode()).hexdigest()[:16]
    return {'ticker': ticker, 'url': url, 'sheet': mark, 'section': {'accession': '-'.join(acc.groups()) if acc else None, 'characters': size, 'first': ls[0][:120], 'next_heading': after[:120]},
            'activities': named, 'other': OTHER, 'listed': listed, 'text': '\n'.join(ls)}, ' '.join([plain(x) for x in marked_lines(body)] if MUTANT == 'quote-anywhere' else ls)


def main_business(entries):
    """The activities a set tests against the company's main business: the test of criteria/evaluate.py b7(), an entry with none stated included."""
    return {k for k, e in (entries or {}).items() if (e.get('test') or ('permitted' if e.get('rule') == 'permitted' else 'primary_purpose')) in
            ('primary_purpose', 'sole_purpose')}


def activities():
    return set(json.loads((HERE.parent / 'criteria' / 'blocks.json').read_text(encoding='utf-8'))['activities'])


def check(sheet, text, reading):
    """The company fields the reading supports, or Refused with every defect."""
    bad, known, lines, kept = [], set(sheet['activities']), {}, []
    off = lambda code: MUTANT == code

    def ids(x, where):
        x = [x] if isinstance(x, str) else x
        if not isinstance(x, list) or any(not isinstance(i, str) or i not in known for i in x):
            if not off('id'):
                bad.append(f'id: {where}: {x!r} is not a list of activity ids the sheet names')
            return []
        return x

    def quote(q, where):
        if off('quote'):
            return
        if not isinstance(q, str) or len(verify_citations.nz(q).split()) < 6:
            bad.append(f'quote: {where}: under six words')
        elif verify_citations.verdict(q, text.lower())[0] != 'VERIFIED':
            bad.append(f'quote: {where}: not in the business section: {q[:80]!r}')
    if (reading.get('ticker'), reading.get('sheet')) != (sheet['ticker'], sheet['sheet']) and not off('sheet'):
        bad.append(f'sheet: the reading is of {reading.get("ticker")} {reading.get("sheet")}, the page gives {sheet["ticker"]} {sheet["sheet"]}')
    if reading.get('read_whole_section') is not True and not off('whole'):
        bad.append('whole: the reading does not say that the whole section was read ("read_whole_section": true)')
    by = {}
    for r in reading.get('rulings') or []:
        by.setdefault(r.get('n'), []).append(r)
    for one in sheet['listed']:
        rs = by.pop(one['n'], [])
        if len(rs) != 1:
            if not off('ruling'):
                bad.append(f'ruling: sentence {one["n"]} has {len(rs)} rulings, not one: {one["text"][:80]!r}')
            continue
        named = ids(rs[0].get('line'), f'sentence {one["n"]}')
        for i in named:
            lines.setdefault(i, one['text'])
        if rs[0].get('line') == []:
            if rs[0].get('why') not in WHY and not off('why'):
                bad.append(f'why: sentence {one["n"]} is ruled no line of business without a reason of the list: {rs[0].get("why")!r}')
            kept.append({'n': one['n'], 'asks': one['asks'], 'why': rs[0].get('why'), 'text': one['text']})
    if by and not off('ruling'):
        bad.append(f'ruling: no such listed sentence: {sorted(map(str, by))}')
    for i, x in enumerate(reading.get('also') or [], 1):
        quote(x.get('quote'), f'also {i}')
        for a in ids(x.get('line'), f'also {i}') if not off('also-dropped') else []:
            lines.setdefault(a, x.get('quote'))
    main = reading.get('main_activity') or {}
    quote(main.get('quote'), 'main_activity')
    if main.get('is') != 'other':
        if not isinstance(main.get('is'), str) or not ids(main.get('is'), 'main_activity') and not off('id'):
            bad.append('main: `is` must be "other" or one activity id')
        elif main['is'] not in lines and not off('main'):
            bad.append(f'main: {main["is"]} is the main activity, yet no ruling names it as a line of business')
    if bad:
        raise Refused('\n'.join(bad))
    return {'ticker': sheet['ticker'], 'url': sheet['url'], 'sheet': sheet['sheet'], 'section': sheet['section'], 'asked': [] if MUTANT == 'asked-dropped' else sorted(sheet['activities']),
            'company': {'main_activity': main['is'], 'described_lines': sorted(lines)},
            'quotes': {'main_activity': main['quote'], **lines}, 'ruled_no_line': kept}


# ------------------------------------------------------------------ selftest: an invented company
def made_page(cut='', contents=True):
    toc = '<table><tr><td>Item 1.</td><td>Business</td></tr><tr><td>Item 1A.</td><td>Risk Factors</td></tr></table>' if contents else ''
    fill = ''.join(f'<p>Plant number {i} makes paper cups for offices and is run by its own team of people.</p>' for i in range(70))
    return (f'<html><body>{toc}<p><b>Item 1. Business</b></p><p>Example Cup Company makes paper cups and sells them to offices across the country.</p>'
            f'<p>Our Hopyard segment makes craft beer and sells it in our own shops. Our customers include banks and hospitals.</p>'
            f'<p>For the risks of this business see Item 1A of this report.</p>{cut}{fill}'
            f'<p>We also own a hall in which visitors play keno for money every weekend.</p>'
            f'<p>Item 1A. Risk Factors</p><p>We may lose sales if fewer people drink wine at our hall near the river.</p></body></html>')


def good(sheet):
    n = {x['text'][:12]: x['n'] for x in sheet['listed']}
    return {'ticker': 'EX-CUP', 'sheet': sheet['sheet'], 'read_whole_section': True,
            'main_activity': {'is': 'other', 'quote': 'Example Cup Company makes paper cups and sells them to offices'},
            'rulings': [{'n': n['Our Hopyard '], 'line': ['act_alcohol']}, {'n': n['Our customer'], 'line': [], 'why': 'not_ours'}],
            'also': [{'line': ['act_gambling'], 'quote': 'a hall in which visitors play keno for money every weekend'}]}


def selftest_once():
    fails = []

    def expect(label, got, want):
        if got != want:
            fails.append(f'{label}: got {got!r}, want {want!r}')
    url = 'https://www.sec.gov/Archives/edgar/data/0/000000000026000001/example.htm'

    def codes(change=None, page=None, url=url):
        try:
            sheet, text = build_sheet(page or made_page(), url, 'EX-CUP')
            r = good(sheet)
            if change:
                change(r)
            return check(sheet, text, r)['company']
        except Refused as e:
            return sorted({x.split(':')[0] for x in str(e).split('\n')})
        except (KeyError, IndexError, TypeError) as e:
            return type(e).__name__
    try:
        parted, _ = build_sheet(made_page().replace('makes craft beer and', 'makes craft be<span>er</span> and'), url, 'EX-CUP')
        expect('a word with a tag inside it is still seen, and its sentence is quoted as the quote check reads it',
               [x['text'] for x in parted['listed'] if x['asks'] == ['act_alcohol']][:1] and 'be er and' in parted['listed'][0]['text'], True)
        sheet, _ = build_sheet(made_page(), url, 'EX-CUP')
        expect('two sentences are listed, none from the risk factors', [x['asks'] for x in sheet['listed']], [['act_alcohol'], ['act_banking_interest']])
        expect('the section ends at the next heading, not at a mention of it', sheet['section']['next_heading'], 'Item 1A. Risk Factors')
    except Refused as e:
        fails.append(f'the sheet of a good page: {e}')
    expect('a good reading', codes(), {'main_activity': 'other', 'described_lines': ['act_alcohol', 'act_gambling']})
    expect('no line named, and nobody says the section was read', codes(lambda r: r.pop('read_whole_section')), ['whole'])
    expect('an address without an accession number', codes(url='https://www.sec.gov/example.htm'), ['N/A·SECTION'])
    expect('another page', codes(lambda r: r.update(sheet='0' * 16)), ['sheet'])
    expect('another company', codes(lambda r: r.update(ticker='EX-OTH')), ['sheet'])
    expect('a sentence not ruled on', codes(lambda r: r['rulings'].pop()), ['ruling'])
    expect('a sentence ruled on twice', codes(lambda r: r['rulings'].append(dict(r['rulings'][0]))), ['ruling'])
    expect('a ruling on nothing', codes(lambda r: r['rulings'].append({'n': 9, 'line': [], 'why': 'past'})), ['ruling'])
    expect('no reason', codes(lambda r: r['rulings'][1].pop('why')), ['why'])
    expect('a reason of its own', codes(lambda r: r['rulings'][1].update(why='too small to matter')), ['why'])
    expect('an activity nobody defined', codes(lambda r: r['rulings'][0].update(line=['act_beer'])), ['id'])
    expect('an invented quote', codes(lambda r: r['main_activity'].update(quote='Example Cup Company makes steel pipes for oil wells')), ['quote'])
    expect('a quote from another section', codes(lambda r: r['also'][0].update(quote='We may lose sales if fewer people drink wine')), ['quote'])
    expect('a quote of two words', codes(lambda r: r['main_activity'].update(quote='paper cups')), ['quote'])
    expect('a main activity no sentence names', codes(lambda r: r['main_activity'].update(**{'is': 'act_tobacco'})), ['main'])
    expect('a main activity a ruling names', codes(lambda r: r['main_activity'].update(**{'is': 'act_alcohol'})),
           {'main_activity': 'act_alcohol', 'described_lines': ['act_alcohol', 'act_gambling']})
    short = made_page().replace('makes paper cups for offices and is run by its own team of people', '')
    short = re.sub(r'<p>Plant number \d+ \.</p>', '', short)
    apart = made_page().replace('<b>Item 1. Business</b>', '<b>Item</b></p><p>1. Business').replace('<p>Item 1A. Risk', '<p>Item</p><p>1A. Risk')
    expect('the word Item in a cell of its own', codes(page=apart) == codes() or 'refused', True)
    expect('a section of a few lines', codes(page=short), ['N/A·SECTION'])
    expect('no headings', codes(page=made_page(contents=False).replace('Item 1', 'Chapter 1')), ['N/A·SECTION'])
    # an invented coal miner: no word list finds it, so the sheet has to ask, and the checked file has to say what was asked
    dig = 'Example Pit Company burns thermal coal that the company digs in its own mines'
    pit = re.sub(r'<p>(?:Our Hopyard|We also own a hall).*?</p>', '', made_page()).replace('Example Cup Company makes paper cups and sells them to offices across the country', dig)
    try:
        sheet, text = build_sheet(pit, url, 'EX-CUP')
        expect('the coal miner: no sentence is listed, and the sheet names coal mining', (sheet['listed'], 'act_coal_thermal_mining' in sheet['activities']), ([], True))
        r = {'ticker': 'EX-CUP', 'sheet': sheet['sheet'], 'read_whole_section': True, 'main_activity': {'is': 'act_coal_thermal_mining', 'quote': dig},
             'rulings': [], 'also': [{'line': ['act_coal_thermal_mining'], 'quote': dig}]}
        got = check(sheet, text, r)
        expect('the coal miner, read', got['company'], {'main_activity': 'act_coal_thermal_mining', 'described_lines': ['act_coal_thermal_mining']})
        expect('the checked file says which activities were asked', got['asked'], sorted(sheet['activities']))
        PLAIN['act_palm_oil'], was = 'other words', PLAIN['act_palm_oil']
        try:
            expect('other plain words make another sheet', build_sheet(pit, url, 'EX-CUP')[0]['sheet'] != sheet['sheet'], True)
        finally:
            PLAIN['act_palm_oil'] = was
        grow = made_page().replace('makes craft beer and sells it in', 'grows cannabis and sells it in')
        expect('a cannabis grower is listed', [x['asks'] for x in build_sheet(grow, url, 'EX-CUP')[0]['listed']][:1], [['act_cannabis_recreational']])
    except Refused as e:
        fails.append(f'the coal miner: {e}')
    # a set that tests the main business, or reads `described_lines`, treats an activity the reading does not name as not there: it needs words
    need = set()
    for f in (HERE.parent / 'criteria' / 'sets').glob('*/*/blocks.json'):
        for v in json.loads(f.read_text(encoding='utf-8'))['values']:
            if v.get('block') == 'B7':
                es = v.get('entries') or {}
                need |= main_business(es) | {k for k, e in es.items() if 'described_line' in (e.get('readings') or [])}
    have = set(WORDS) - ({'act_cannabis_recreational'} if MUTANT == 'words-uncovered' else set())
    expect('activities a set tests against the main business and the word list lacks', sorted(need - have), [])
    expect('such sets exist', len(need) > 10, True)
    expect('every activity of blocks.json has its plain words, and no other', sorted(set(PLAIN) ^ (activities() - NOT_ASKED)), [])
    expect('word list ids that nobody defined', sorted(set(WORDS) - activities()), [])
    return fails


def selftest():
    global MUTANT
    if MUTANT:
        f = selftest_once()
        print('\n'.join(f) or 'nothing caught')
        print('selftest FAIL' if f else 'selftest ok')
        return 1 if f else 0
    f = selftest_once()
    missed = []
    for m in MUTANTS:
        MUTANT = m
        if not selftest_once():
            missed.append(m)
    MUTANT = None
    for x in f:
        print('FAIL ' + x)
    for m in missed:
        print(f'FAIL mutant {m}: not caught')
    print('selftest FAIL' if f or missed else f'selftest ok ({len(MUTANTS)} planted faults caught)')
    return 1 if f or missed else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        if MUTANT not in MUTANTS:
            print(f'error: no mutant {MUTANT}')
            return 2
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    if len(argv) < 2 or argv[0] not in ('sheet', 'check'):
        print(__doc__)
        return 2
    opt = dict(zip(argv[2::2], argv[3::2]))
    try:
        ticker = opt['--ticker']
        if not re.fullmatch(r'[A-Za-z0-9.\-]{1,15}', ticker):
            raise Refused(f'--ticker {ticker!r}: letters, digits, a dot or a dash')
        sheet, text = build_sheet(Path(argv[1]).read_text(encoding='utf-8', errors='replace'), opt['--url'], ticker)
        if argv[0] == 'sheet':
            out = json.dumps(sheet, indent=1, ensure_ascii=False)
            Path(opt['--out']).write_text(out + '\n', encoding='utf-8') if '--out' in opt else print(out)
            print(f'{ticker}: {len(sheet["listed"])} sentence(s) to rule on, section of {sheet["section"]["characters"]:,} characters', file=sys.stderr)
            return 0
        got = check(sheet, text, json.loads(Path(opt['--reading']).read_text(encoding='utf-8')))
        Path(opt['--out-dir'], f'{ticker}.business.json').write_text(json.dumps(got, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        print(f'{ticker}: main activity {got["company"]["main_activity"]}, lines of business named: {got["company"]["described_lines"] or "none"}, '
              f'{len(got["ruled_no_line"])} sentence(s) ruled no line')
        return 0
    except KeyError as e:
        print(f'error: {e} is missing')
        return 2
    except (Refused, OSError, ValueError, AttributeError) as e:
        print('\n'.join(f'refused: {x}' for x in str(e).split('\n')))
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
