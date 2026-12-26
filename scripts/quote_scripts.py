#!/usr/bin/env python3
"""quote_scripts.py: is a quote in Japanese, Chinese, Korean, Thai, Arabic, Russian ... really on the page?

verify_citations.py compares English quotes word by word. That cannot be done here: Japanese has no spaces between words, a PDF breaks
lines inside them, and until 2026-12-25 only a-z and 0-9 were read, so an invented Japanese sentence with a real number passed. A quote
with letters outside the Latin alphabet comes here instead; an English quote never does, so its grade cannot change.

The rules are strict and simple; a true quote that fails one is cured by quoting a little more, and REASON says which rule it was:
  1. every letter is the page's, in the page's order; a number is one piece with its sign, decimal mark and 兆/億/万, and so are % and ¥
  2. a label is quoted from the start of its row or phrase: "負債合計 1,482" is refused where the page says "非流動負債合計 1,482"
  3. an ellipsis before a number may leave out other numbers of the same row only, never a word; before other words it stays in the same
     sentence, or the quote goes on where a new sentence or a label of its own begins
  4. a "not" in the rest of the sentence, or its question mark, is quoted too: "武器を販売" is refused where the page says "武器を販売しておりません"
What it does not see: a word right after the quote that turns a number round ("5,678 減少"), a label whose start is on the line above, a
"not" more than 30 letters off or in a word not listed here, a title cut in front (副社長 as 社長), two columns 12 | 345 of a Russian table
quoted as 12 345. It shows that the words stand on the page, as for an English quote; what they mean is for the reader of the page.

    foreign(quote)                     has letters outside the Latin alphabet
    verdict(quote, page)               ('VERIFIED' | 'PARTIAL' | 'NOT-FOUND', windows found, windows)
    view(quote, pages, units)          the same, with 'UNBOUND' (the number is not shown to be the label's) and 'ELIDED' (numbers left out
                                       unmarked); pages: readings of the page, units: its rows and sentences
    python3 -B scripts/quote_scripts.py --selftest       QS_MUTANT=<name> takes one rule out: the selftest must then fail (--mutants)
"""
import functools, os, re, sys, unicodedata

MUT = os.environ.get('QS_MUTANT')
MUTANTS = ('digits-only', 'cut-number', 'lost-sign', 'kana-marks', 'radicals', 'indic-vowels', 'notes', 'hyphen', 'money', 'number-goes-on',
           'arabic-cut', 'cut-label', 'splice', 'one-row', 'not-before', 'not-after', 'gap-in-letters', 'spaced-thousands', 'same-sentence', 'question')
REASON = {}                                                # quote -> why it was not passed
KANJI = '\u2e80-\u2fdf\u3005-\u3007\u3021-\u3029\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0003ffff'
KATA, HIRA, HANGUL = '\u30a1-\u30ff\u31f0-\u31ff', '\u3041-\u309f', '\uac00-\ud7af\u1100-\u11ff'
INDIC = '\u0900-\u109f\u1780-\u17ff'                       # Devanagari to Burmese, Khmer: a vowel is a mark, and it is part of the word
ARAB, CYR = '\u0600-\u06ff\u0750-\u077f', '\u0400-\u052f'
CJK = f'[{KANJI}{KATA}{HIRA}{HANGUL}]'
ONE = f'[{KANJI}{KATA}{HIRA}{HANGUL}{INDIC}]'               # each letter a piece of its own
# pdftotext prints some Han letters as the radical they are drawn from; NFKC maps the Kangxi block, not this one.
RADICALS = str.maketrans('⺠⻁⻄⻅⻆⻉⻋⻑⻓⻔⻘⻚⻛⻜⻝⻢⻣⻤⻥⻦⻨⻩⻫⻬⻭⻮⻯⻰⻲', '民虎西见角贝车長长门青页风飞食马骨鬼鱼鸟麦黄斉齐歯齿竜龙亀')
MARKS_LR = '\u200b-\u200f\u202a-\u202e\u2066-\u2069'         # which way the text runs: no letters
BIG = '兆億亿万萬千'
MONEY = '%$€£¥₩'
SIGN, POINT = '\ue201', '\ue202'
NUM = f'{SIGN}?\\d+(?:{POINT}\\d+|[{BIG}割]\\d+)*'
HAN = f'(?:[〇一二三四五六七八九十](?!割(?![一二三四五六七八九]))|[百千](?=[一二三四五六七八九十]))[〇一二三四五六七八九十百割{BIG}{POINT}]+'
VOWELS = '' if MUT == 'indic-vowels' else f'|[{INDIC}]'
PIECE = re.compile(f'(?P<n>{NUM}|{HAN})|(?P<o>[{MONEY}]|(?=[^\\W_]{VOWELS}){ONE})|(?P<a>(?:(?=[^\\W\\d_])[{ARAB}])+)|'
                   f'(?P<w>[^\\W\\d_{KANJI}{KATA}{HIRA}{HANGUL}{INDIC}{ARAB}][^\\W_{KANJI}{KATA}{HIRA}{HANGUL}{INDIC}{ARAB}]*)')
GREEK = re.compile('[\u0370-\u03ff\u1f00-\u1fff]{2}')
ELLIPSIS = re.compile(r'\[\s*(?:\.\.\.|…)\s*\]|\.\.\.+|…+|\.\s\.\s\.|\s/\s|[(（]\s*(?:中略|以下略|略|중략)\s*[)）]|[・･]{3,}|‥+')
UNITS = MONEY + '百円圓元銭' + BIG
SKIP = frozenset(MONEY + '百円圓元銭' + BIG)                 # all that may stand between a label and its number besides other numbers
# a label that ends so runs on in a sentence; any other one names a row
ABOUT = re.compile('(?:[約约약총計计]|およそ|合[計计]|共[計计]?|大[約约]|前(?:年同?)?期比|前年(?:同期)?比|\\|(?:около|примерно|более|менее)\\||نحو|حوالي)+$')
RUNS_ON = frozenset('はがもをにでとのやへ約约計计共为為是達达至은는이가을를의로에')
PHRASE = 'はがもをにでとりしてばら'                                 # after one of these a new phrase begins; の, び, や join on: 投資その他の資産合計
NOT_BEFORE = '非不未無无没沒否勿莫'
NOT_AFTER = re.compile('(?<!少)な ?い(?! ?し)|ま ?せ ?ん|な ?か ?っ|(?<!少)な ?く(?! ?な)|な ?し|無 ?し|無 ?い|し ?な ?く ?な|な ?い ?し|不(?=[允属屬是能会會可])|불 ?가|(?:^|\\s)(?:не|нет)\\s|(?:^|\\s)(?:لا|ليست?|لم|لن)\\s|غیر|نہیں|نیست|নয়|ず(?=[、。にと\\s])|不 ?可|非 ?該 ?当|않|못|아니|없|नहीं|ไม่')   # a line may break in it
NOT_NEAR = re.compile('[^、,]*?(?:禁 ?止|ゼ ?ロ|否 ?定|: ?無)')      # turns the words round only when no comma stands between
NOT_LEFT = re.compile('没|沒|无(?:任何|须|需|法|权)|[並并]非|停止|不(?![动動断斷同仅僅])|未(?![来來分收付到])|禁止|勿|莫|(?:^|\\s)안\\s|ไม่|(?<![\\w])(?:[وف]?(?:لا|ليست?|لم|لن|غير|دون|بدون|عدم)|не|нет|ни|без)(?:\\s+\\S+)?\\s*$')
SENTENCE = re.compile('[。！？!?؟।;；]|\\.\\s|\\d\\s+\\d|[■●◆○]')     # where a sentence ends, or a table begins


# a label with a gap before its number is a printed row; in a sentence the number stands right behind the letter (第13条, 売上高は 5)
LOOSE = re.compile(f'(?![{"".join(RUNS_ON)}]){CJK}[)\\]]? +[{MONEY}]?{SIGN}?\\d')


def foreign(q):
    """True when q holds a letter outside the Latin alphabet (one Greek letter, as in "β = 1.2", is a sign and does not count)."""
    return any(c >= '\u0400' and unicodedata.category(c)[0] == 'L' and unicodedata.normalize('NFKC', c)[0] >= '\u0400'
               and not unicodedata.name(c, '').startswith('LATIN') for c in q) or bool(GREEK.search(q))


@functools.lru_cache(maxsize=1 << 16)
def flat(s, spaced=False):
    """s in one plain form: full- and half-width letters joined, digits of every script as 0-9, vowel marks of Arabic and Hebrew out,
    note marks (注1) ※2 ¹ out, a number whole with its sign."""
    s = re.sub('[¹²³⁴-⁹⁰]', '', s)
    if MUT != 'hyphen':                                    # a hyphen on an Arabic or Russian letter ("ق-4/428", a reference number) is no minus
        s = re.sub(f'(?<=[{ARAB}\u0400-\u05ff])([{MARKS_LR}]*)[-\u2010-\u2015\u2212](?=[{MARKS_LR}]*\\d)', r'\1 ', s)
    s = re.sub(f'[{MARKS_LR}]', ' ', s)
    s = unicodedata.normalize('NFKC', s).lower().replace('\u066a', '%')
    if MUT != 'radicals':
        s = s.translate(RADICALS)
    out = []
    for c in s:
        if c.isdecimal():
            out.append(str(unicodedata.decimal(c)))
        elif c >= '\u2e80' and MUT != 'kana-marks' or '\u0900' <= c <= '\u17ff' or ord(c) < 128:
            out.append(c)
        else:
            out.extend(d for d in unicodedata.normalize('NFKD', c) if not unicodedata.combining(d) and d != '\u0640' and unicodedata.category(d) != 'Cf')
    s = ''.join(out).replace('\u066b', '.').replace('\u066c', ',')
    if MUT != 'notes':
        s = re.sub(r'\(\s*注\s*\d*\s*\)|[※*]\s*\d{1,2}(?![\d.,])|※', '', s)
    if MUT != 'lost-sign':                                 # (500) is -500, as △500 and ▼500; no minus after a Latin letter or a digit: "covid-19"
        s = re.sub(r'(?<![名人社店台件])(\s?)\((\d[\d.,]*)(%?)\)', rf'\1 {SIGN}\2\3 ', s)      # 1,200名(300): 300 more people, no minus
        s = re.sub(r'(?:(?<![a-z0-9])[-\u2010-\u2015\u2212]|[△▲▼]\s*)([$€£¥₩]?)(?=\d)', rf'\1{SIGN}', s)
    if MUT != 'cut-number':
        s = re.sub(r'(?<=\d) ?,(?=\d{3}(?!\d))', '', s)
        s = re.sub(r'(?<=\d)[.,،](?=\d)', POINT, s)
        s = re.sub('(?<=[〇一二三四五六七八九十])[・･](?=[〇一二三四五六七八九])', POINT, s)
        s = re.sub(f'(?<=\\d)\\s*([{BIG}])\\s*(?=\\d)', r'\1', s)
    if spaced and MUT != 'spaced-thousands':                # Russian prints 1 234 for 1,234; joined only when the quote prints it so too
        s = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '', s)
    s = re.sub(rf'(?<!\d)%({SIGN}?\d[\d{POINT}]*)', r'\1%', s)  # Arabic pages print %5 for 5%
    if MUT == 'money':
        s = re.sub(f'[{MONEY}]', ' ', s)
    return s


class Page:
    """s as one string of pieces; start and end give each piece's place in the plain text t. A number is <12>, a Latin or Russian word
    |word|; a Japanese letter, an Arabic word, % and ¥ stand bare."""
    def __init__(self, s, cyr):
        self.t = flat(s, cyr); out, n, self.start, self.end = [], 0, {}, {}
        for m in PIECE.finditer(self.t):
            w = m.group()
            if MUT == 'digits-only' and m.lastgroup != 'n':
                continue
            w = f'<{w}>' if m.lastgroup == 'n' else f'|{w}|' if m.lastgroup == 'w' else w
            self.start[n] = m.start(); out.append(w); n += len(w); self.end[n] = m.end()
        self.p = ''.join(out)

    def find(self, seg, pos=0):
        """every place where seg stands from pos on, as whole pieces"""
        i = self.p.find(seg, pos)
        while i >= 0:
            if i in self.start and i + len(seg) in self.end or MUT == 'arabic-cut':
                yield i
            i = self.p.find(seg, i + 1)


page_of = functools.lru_cache(maxsize=1 << 15)(Page)


def split(w):
    return re.findall(r'<[^>]*>|\|[^|]*\||.', w)


def starts_number(seg):
    return seg[0] == '<' or seg[0] in MONEY


def bare_number(seg, raw):
    """a segment that names nothing of its own: 5,678百万円, 約5,678, 前期比5.2%; not the number of a paragraph ("3. ...")"""
    return (starts_number(seg) or bool(ABOUT.match(name_of(seg)))) and not re.match(rf'\s*[(（]?\d{{1,3}}\s*[.)）．]\s*\D|\W*\.\d{{1,3}}\W*[{ARAB}]', raw)


def name_of(seg):
    """the letters before the segment's first number, '' when there is no number or nothing before it"""
    m = re.match(r'([^<]+)<', seg)
    return m.group(1).rstrip(MONEY) if m else ''


def row_name(seg):
    n = name_of(seg) or ('' if '<' in seg else seg)
    return bool(n) and re.match(CJK, n[-1]) is not None and n[-1] not in RUNS_ON


def edges(page, i, j, seg, row):
    """why the piece string may not be cut out of the page here, or None. row: page is one row or sentence, so any word before the
    label belongs to it"""
    if i not in page.start or j not in page.end:
        return None if MUT == 'arabic-cut' else 'starts or ends inside a word'
    L, R = page.t[:page.start[i]], page.t[page.end[j]:]
    if seg[-1] == '>' and re.match(f'\\s?[{BIG}]', R) and MUT != 'number-goes-on':
        return 'the number goes on: quote its unit'
    if MUT != 'cut-number' and (seg[0] == '<' and re.search(r'\d/$', L) or seg[-1] == '>' and re.match(r'/\d', R)):
        return 'the number goes on: quote it whole'
    if MUT != 'spaced-thousands' and re.search(f'[{CYR}]', L[-40:] + R[:40]) and (   # 1 234 in Russian
            re.match(r'<\d{3}>', seg) and re.search(r'(?<!\d)\d{1,3} $', L) or re.search(r'<\d{1,3}>$', seg) and re.match(r' \d{3}(?!\d)', R)):
        return 'the number goes on: quote it whole'
    if re.match(f'[{HANGUL}]', seg[0]) and re.search(f'[{HANGUL}]$', L) or re.match(f'[{HANGUL}]', seg[-1]) and re.match(f'[{HANGUL}]', R):
        return 'starts or ends inside a word'
    kana = re.search(f'[{HIRA}]', re.split('[。！？!?]', L[-30:])[-1] + re.split('[。！？!?]', R[:30])[0])   # Chinese: "not" may stand far in front
    if MUT != 'not-before' and (re.search(f'[{NOT_BEFORE}]$|(?:^|\\W)[{NOT_BEFORE}]\\s$', L) or not starts_number(seg) and NOT_LEFT.search(
            re.split(r'[，、。；：,;:]|\d%?\s', L[-14:])[-1] if kana or not re.match(CJK, seg[0]) else re.split(r'[，。；：,;:的]|\d%?\s', L[-30:])[-1])):
        return 'a "not" stands before the quote: quote it too'
    if name_of(seg) and MUT != 'cut-label' and re.match(CJK, seg[0]):
        b = (L.rstrip(' ()「」[]〔〕') if row else L)[-1:]
        if b and b.isalpha() and (row or not b in PHRASE) or re.search('\\w[・･]$', L) or row and re.fullmatch(f'[^\\d。]*[^\\W\\d{HIRA}]、', L):
            return 'the label starts further left: quote it from its start'
    return None


def other_sentence(t, a, b, seg):
    """the segment at t[b:] stands in a later sentence than the one that ends at t[a], not at its start and with no label of its own"""
    ends = [m.end() for m in re.finditer('[。！？!?؟।]|[.](?=\\s)', t[a:b])]
    return bool(ends) and not name_of(seg) and any(c.isalnum() for c in t[a + ends[-1]:b])


def negated(page, spans, asks=False):
    """a "not" in the rest of a quoted segment's sentence that no segment shows"""
    for a, b in spans:
        w = page.t[b:b + 30]; m = SENTENCE.search(w); hi = b + (m.start() if m else len(w))
        if m and m.group() in ('?', '؟') and not asks and MUT != 'question':
            return True
        if (n := NOT_NEAR.match(page.t, b, hi)) and not any(x < n.end() <= y for x, y in spans):
            return True
        for n in NOT_AFTER.finditer(page.t, max(a, b - 4), hi):
            if n.end() > b and not any(x <= n.start() and n.end() <= y for x, y in spans):
                return True
    return False


def place(chunk, page, row, pos=0):
    """(True, spans, its start, its end) when the label and its numbers stand here together: between them only other numbers; else (False, why, 0, 0)"""
    why = 'not on the page in one row or sentence'
    for i in page.find(chunk[0], pos):
        j = i + len(chunk[0]); no = edges(page, i, j, chunk[0], row); spans = [(page.start.get(i, 0), page.end.get(j, 0))]
        if no:
            why = no; continue
        for s in chunk[1:]:
            k = next(page.find(s, j), -1)
            while k >= 0 and MUT != 'splice' and (any(p[0] != '<' and p not in SKIP for p in split(page.p[j:k]))
                                                  or re.search('[。！？!?؟।]', page.t[page.end[j]:page.start[k]])):
                k = -1
            if k < 0:
                why = 'words are left out between the label and its number: quote them'; break
            j = k + len(s); spans.append((page.start.get(k, 0), page.end.get(j, 0)))
            if (no := edges(page, k, j, s, row)):
                why = no; break
        else:
            return True, spans, i, j
    return False, why, 0, 0


def segments(quote):
    c = bool(re.search(f'[{CYR}]', quote) and re.search(r'\d\s\d{3}(?!\d)', quote))
    return [(p, r) for p, r in ((page_of(r, c).p, r) for r in ELLIPSIS.split(quote)) if p], c


def judge(quote, pages, units=None):
    """(grade, windows found, windows). units None: the label and its number are looked for on the page as a whole"""
    parts, cyr = segments(quote); segs = [p for p, _ in parts]; P = [page_of(t, cyr) for t in pages]
    W = split(''.join(segs)); wins = [''.join(W[i:i + 6]) for i in range(0, max(1, len(W) - 5), 3)] if W else []
    hits = max((sum(w in p.p for w in wins) for p in P), default=0)

    def no(grade, why):
        REASON[quote] = why
        return grade, hits, len(wins)
    REASON.pop(quote, None)
    if not segs or not any(foreign(p) for p in segs):
        return no('NOT-FOUND', 'nothing to compare')
    U = [page_of(u, cyr) for u in units] if units is not None and MUT != 'one-row' else None
    chunks = []
    for s, raw in parts:                                   # a number after an ellipsis that names nothing belongs to the segment before it
        if chunks and bare_number(s, raw):
            chunks[-1].append(s)
        else:
            chunks.append([s])
    why, bad = 'not on the page letter by letter', 'PARTIAL' if hits else 'NOT-FOUND'
    for p in P:                                            # 1. all of it, in the page's order
        pos, at, spans, last = 0, 0, [], ''
        for s in segs:
            i = next(p.find(s, pos), -1)
            if i < 0:
                break
            pos = i + len(s)
        else:
            for c in chunks:                               # 2. to 4. each label with its numbers
                ok, got, beg, end = place(c, p, False, at)
                if ok and U is not None and (len(c) > 1 or name_of(c[0])) and re.match(CJK, c[0][0]):
                    if len(c) > 1 or LOOSE.search(p.t[got[0][0]:got[0][1]]):   # a row: the page's text alone may run one row into the next
                        ok, w2 = max((place(c, u, True) for u in U), key=lambda r: r[0], default=(False, 'no rows'))[:2]
                        got = got if ok else w2 if isinstance(w2, str) else got
                k = p.p.rfind(last, 0, beg) + len(last)                          # the nearest place before it: a short first part may stand twice
                if ok and spans and MUT != 'same-sentence' and other_sentence(p.t, max(spans[-1][1], p.end.get(k, 0)), got[0][0], c[0]):
                    ok, got = False, 'the part after the ellipsis is from the middle of another sentence: quote that one from its start'
                if not ok:
                    why, bad = got, 'UNBOUND' if 'label' in got or 'row' in got else 'PARTIAL'; break
                spans += got; at, last = end, c[-1]
            else:
                if MUT != 'not-after' and negated(p, spans, bool(re.search('[?？؟]', quote))) and not all(row_name(c[0]) and c[-1].rstrip(UNITS)[-1:] == '>' for c in chunks):
                    why, bad = 'a "not" or a question mark follows in the same sentence: quote it too', 'PARTIAL'; continue
                return 'VERIFIED', hits, len(wins)
    if bad != 'UNBOUND' and '"not"' not in why and U is not None and any(elided(W, u) for u in U):
        return no('ELIDED', 'numbers of the row are left out unmarked')
    return no(bad, why)


def elided(W, u):
    """one row has the quote's label whole and its numbers in order; only other numbers were left out between them"""
    if not any(p[0] == '<' for p in W) or W[0][0] == '<':
        return False
    R = split(u.p); at, n = [], 0
    for r in R:
        at.append(n); n += len(r)
    for i in (k for k, r in enumerate(R) if r == W[0]):
        k = i
        for a, b in zip(W, W[1:]):
            k += 1
            while k < len(R) and R[k] != b and (R[k][0] == '<' or R[k] in SKIP or MUT == 'gap-in-letters') and (a[0] == '<' or b[0] == '<' or MUT == 'gap-in-letters'):
                k += 1
            if k >= len(R) or R[k] != b:
                break
        else:
            if edges(u, at[i], at[k] + len(R[k]), ''.join(W), True) is None:
                return True
    return False


def verdict(quote, text):
    g = judge(quote, [text])
    return ('PARTIAL' if g[0] == 'UNBOUND' else g[0],) + g[1:]


def sentences(text):
    """the sentences of a text laid out in printed lines, for one that wraps over several of them; a stretch of over 400 letters is
    a table with no full stop, no sentence, and would tie a label to a number rows away"""
    return [x for x in re.split(r'(?<=[。！？])|(?<=다\.)', text) if len(x) <= 400 and x.rstrip().endswith(('。', '！', '？', '다.'))]


def view(quote, pages, units):
    return judge(quote, pages, units)[0]


ROWS = ['税引後利益率 (12.8%)', '未払金 2,645 未払利息 1,973 2,142', '受取手形、売掛金及び契約資産 6,100', '短期・長期借入金 7,100', 'Облигации 12 345', '売上高', '第2四半期利益', '1,190', '非流动负债合计 1,482', '流动负债 900', '売上高（注１） 13,579 24,680', '経常利益 1,111 2,222', '当期純利益 3,333 29,539', '純資産 4,567 百万円',
        '投資その他の資産合計 3,548', '有利子負債 500 計 9,999', '売上高人件費率 15.2', '為替差損益 － 700', '特別損失 (650)', '비유동부채 1,777', '5,555']
PROSE = ['借入金はありません。売上高は約9,100百万円です。', '当社は医療機器を扱います。Ａ社は武器を製造しています。', '武器を輸出していますか？いいえ。', '金利は二・五パーセントです。', '三割五分の利率。',
         '正社員は1,200名(300)です。', '当社は第十五期に爆薬を販売しておりません。', '公司不生产、销售弹药。', 'Прибыль 1 234 567 руб.', 'بالمئة ٣،٥.',
         '本契約第13条に記載の事項は、甲及び\n乙が協議する。', '当社の有利子負債は合計 1,234 百万円であり、イスラエル国防省への販売はありま\nせん。', '営業損失は △5,678 百万円です。', 'ﾃﾞｰﾀセンター事業の'
         'ＡＩ売上高は１２，３４５百万円、比率は 1.56 倍、⻑期借入金はゼロ。', '売上高は前期比－5.2％、営業利益は前期比 7.1% でした。', '市場は1兆2,345億円の規模で、'
         '三十五％です。', '資金は二億三千万円です。', '不向以色列出售武器。', '本公司没有造成任何人员伤亡。', 'この取引は非適格です。', '当社は武器を販売しておりません。',
         '評価損 △￥4,321 を計上。', '借入金は減少し、手元資金は 8,888 百万円です。', '従業員数は増加しました。', '合計 88 店です。', 'В России продажи отсутствуют, выручка 77 млн.',
         'Долг составил 1 234 млн.', 'Компания не продаёт оружие.', 'الدين أقل من 33، ثم.', 'ما يزيد على %5 من الإيرادات.', '3. الجواب بعد المناقشة لا يجوز البيع مطلقا.', 'الربح -٥٠٠ دينار.', '14على شركات القطاع العام ما يُ عد شرعيا.',
         'هذا البيع غير جائز شرعا.', 'दान दिया गया।', '이스라엘 국방부에 판매하지 않습니다.', '매출액은 9,876 백만원.', 'dx推進費 88.',
         'المالية - 27/8 تطهير. ق\u202a-4/428\u202cل\u202a ،2009/2\u202cوتم.']
SELFTEST = [  # (quote, grade by view()); 'no' is PARTIAL or NOT-FOUND: neither passes, nor does UNBOUND
    ('当社の有利子負債は合計1,234百万円であり、イスラエル国防省への販売はありません', 'VERIFIED'),
    ('当社はイスラエル国防省に 1,234 百万円の製品を販売しました', 'no'),                        # invented; the number is real
    ('イスラエル国防省への販売はありました', 'no'), ('。', 'no'),
    ('営業損失は△5,678百万円', 'VERIFIED'), ('営業損失は▼5,678百万円', 'VERIFIED'), ('営業損失は5,678百万円', 'no'), ('▲1,234 百万円', 'no'),
    ('データセンター事業のAI売上高は12,345百万円', 'VERIFIED'), ('テータセンター事業のAI売上高は12,345百万円', 'no'),
    ('長期借入金はゼロ', 'VERIFIED'), ('比率は 1.56 倍', 'VERIFIED'), ('比率は 15.6 倍', 'no'), ('比率は 1 倍', 'no'), ('比率は 1', 'no'), ('56 倍', 'no'),
    ('売上高は前期比-5.2%', 'VERIFIED'), ('売上高は前期比5.2%', 'no'), ('比率は 1.56% 倍', 'no'), ('評価損 △￥4,321', 'VERIFIED'), ('評価損 ￥4,321', 'no'), ('評価損 △$4,321', 'no'),
    ('特別損失 (650)', 'VERIFIED'), ('特別損失 △650', 'VERIFIED'), ('特別損失 650', 'no'), ('為替差損益 -700', 'no'), ('為替差損益 － 700', 'VERIFIED'),
    ('市場は1兆2,345億円の規模', 'VERIFIED'), ('2,345億円の規模', 'no'), ('市場は1', 'no'), ('市場は1兆2,345', 'no'), ('三十五％です', 'VERIFIED'), ('五％です', 'no'),
    ('資金は二億三千万円です', 'VERIFIED'), ('三千万円です', 'no'),
    # a "not" left out
    ('不向以色列出售武器', 'VERIFIED'), ('向以色列出售武器', 'no'), ('適格です', 'no'), ('この取引は非適格です', 'VERIFIED'), ('造成任何人员伤亡', 'no'), ('没有造成任何人员伤亡', 'VERIFIED'),
    ('当社は武器を販売', 'no'), ('当社は武器を販売しており', 'no'), ('当社は武器を … しておりません', 'VERIFIED'), ('武器を販売しておりません', 'VERIFIED'), ('イスラエル国防省への販売', 'no'),
    ('이스라엘 국방부에 판매하지 않습니다', 'VERIFIED'), ('이스라엘 국방부에 판매하지', 'no'), ('이스라엘 국방부에 판매', 'no'), ('продаёт оружие', 'no'), ('не продаёт оружие', 'VERIFIED'),
    ('على 5% من الإيرادات', 'VERIFIED'), ('على 6% من الإيرادات', 'no'), ('الدين أقل من 33 … 3. الجواب بعد المناقشة لا يجوز البيع مطلقا', 'VERIFIED'),
    ('جائز شرعا', 'no'), ('غير جائز شرعا', 'VERIFIED'),
    # another row's label, another label's number
    ('非流动负债合计 1,482', 'VERIFIED'), ('负债合计 1,482', 'UNBOUND'), ('流动负债合计 1,482', 'no'), ('資産合計 3,548', 'UNBOUND'), ('投資その他の資産合計 3,548', 'VERIFIED'),
    ('유동부채 1,777', 'no'), ('비유동부채 1,777', 'VERIFIED'), ('有利子負債は合計1,234百万円', 'UNBOUND'),
    ('売上高 13,579', 'VERIFIED'), ('売上高 24,680', 'ELIDED'), ('売上高 ... 24,680', 'VERIFIED'), ('売上高（中略）24,680', 'VERIFIED'), ('経常利益 ... 2,222', 'VERIFIED'),
    ('経常利益 ... 29,539', 'UNBOUND'), ('経常 ... 利益 1,111', 'UNBOUND'), ('経利益 1,111', 'no'), ('純資産 4,567 百円', 'no'), ('経常利益 1,111 … 当期純利益 ... 29,539', 'VERIFIED'),
    ('当社の有利子負債 ... 12,345', 'UNBOUND'), ('当社の有利子負債は ... 12,345百万円', 'UNBOUND'), ('借入金 ... 8,888', 'UNBOUND'), ('従業員数 ... 88', 'UNBOUND'),
    ('有利子負債 ... 9,999', 'UNBOUND'), ('有利子負債 9,999', 'no'), ('売上高 ... 15.2', 'UNBOUND'), ('비유동부채 ... 5,555', 'UNBOUND'), ('비유동부채 1,777 5,555', 'UNBOUND'),
    ('本契約第13条に記載の事項は、甲及び乙が協議する', 'VERIFIED'), ('第2四半期利益 1,190', 'UNBOUND'),
    ('長期借入金はゼロ … 比率は 1.56 倍', 'no'),
    # an ellipsis stays in its sentence; a question; numbers cut in two (reader's cases, 2026-12-26)
    ('借入金はありません。 … 手元資金は', 'no'), ('借入金は … 約9,100百万円', 'UNBOUND'), ('借入金はありません … 売上高は約9,100百万円です', 'VERIFIED'), ('当社は … 武器を製造しています', 'no'),
    ('武器を輸出しています', 'no'), ('武器を輸出していますか？', 'VERIFIED'), ('五パーセントです', 'no'), ('二・五パーセントです', 'VERIFIED'), ('五分の利率', 'no'), ('三割五分の利率', 'VERIFIED'),
    ('正社員は1,200名 -300', 'no'), ('正社員は1,200名(300)', 'VERIFIED'), ('売掛金及び契約資産 6,100', 'UNBOUND'), ('受取手形、売掛金及び契約資産 6,100', 'VERIFIED'), ('長期借入金 7,100', 'UNBOUND'),
    ('当社は第十五期に爆薬を販売', 'no'), ('Облигации 12,345', 'no'), ('Прибыль 1 234 567', 'VERIFIED'), ('Прибыль 1 234', 'no'), ('公司不生产、销售弹药', 'VERIFIED'), ('销售弹药', 'no'), ('بالمئة ٣،٥', 'VERIFIED'), ('بالمئة ٣', 'no'),
    # a fresh reader's cases (2026-12-26): a bracketed percentage is a minus; the 未 of the next row's label is no "not" of this one
    ('税引後利益率 (12.8%)', 'VERIFIED'), ('税引後利益率 -12.8%', 'VERIFIED'), ('税引後利益率 12.8%', 'no'), ('未払利息 1,973 2,142', 'VERIFIED'), ('払利息 1,973', 'no'),
    # other scripts
    ('이스라엘 국방부에 판매합니다. 9,876', 'no'), ('В России продажи отсутствуют', 'VERIFIED'), ('России продажи 77 млн', 'no'), ('оссии продажи', 'no'),
    ('Долг составил 1 234 млн', 'VERIFIED'), ('Долг ... 234 млн', 'UNBOUND'),
    ('الدين أقل من 33', 'VERIFIED'), ('الدين أقل من 3', 'no'), ('دين أقل من 33', 'no'), ('الدين أكثر من 33', 'no'), ('الربح -500 دينار', 'VERIFIED'), ('الربح ٥٠٠ دينار', 'no'),
    ('14 على شركات القطاع العام ما يعد شرعيا', 'VERIFIED'), ('4/428\u202cل\u202a ،2009/2', 'VERIFIED'), ('27/8 تطهير', 'VERIFIED'), ('दान दिया गया', 'VERIFIED'), ('दिन दिया गया', 'no'),
]


def selftest():
    ok = 0; page = ' '.join(PROSE + ROWS).replace('\n', ' ')
    for q, want in SELFTEST:
        got = view(q, [page], ROWS + PROSE); got = 'no' if got in ('PARTIAL', 'NOT-FOUND') else got
        good = got == want and (want == 'VERIFIED') == (q not in REASON); ok += good
        print(f"  {'ok ' if good else 'BAD'} {want:9} got {got:9} {q[:70]}  {REASON.get(q, '')}")
    for q, want in (('the β of 1.2', False), ('Botox™ Cosmetic', False), ('Ḥanafī ʿ', False), ('売上', True), ('ВВП', True), ('Ｒevenue', False), ('αβγ', True), ('on 𝕏 today', False)):
        ok += foreign(q) == want
        if foreign(q) != want:
            print('  BAD foreign', q)
    lines = '見出し 1,000 2,000 第３四半期の売上高は 3,100 万円、 前年同期は 5,600 万円です。' + ' 行 1,000' * 80   # a sentence over two printed lines, then a table
    ok += (view('第３四半期の売上高は 3,100 万円、前年同期は 5,600 万円です。', [lines], sentences(lines)) == 'VERIFIED') + (len(sentences(lines)) == 1)
    n = len(SELFTEST) + 10
    print(f'selftest: {ok}/{n}')
    return ok != n


def mutants():
    import subprocess
    bad = [m for m in MUTANTS if subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--selftest'], env=dict(os.environ, QS_MUTANT=m),
                                                capture_output=True).returncode == 0]
    print(f'mutants: {len(MUTANTS) - len(bad)}/{len(MUTANTS)} caught' + (f'; MISSED {bad}' if bad else ''))
    return bool(bad)


if __name__ == '__main__':
    if sys.argv[1:] not in (['--selftest'], ['--mutants']):
        print(__doc__); sys.exit(0 if '--help' in sys.argv else 2)
    sys.exit(selftest() if sys.argv[1] == '--selftest' else mutants())
