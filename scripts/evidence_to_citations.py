#!/usr/bin/env python3
"""Turn an input module's evidence lines into the citations JSON that scripts/verify_citations.py reads (DESIGN.md §1.1;
design/modules.md §1). Standard library only; no network.

Usage:  python3 scripts/evidence_to_citations.py REPORT_OR_ELINES.md --out citations.json
        python3 scripts/evidence_to_citations.py --selftest
Exit:   0 every E-line accepted and the JSON written · 1 any E-line refused (nothing is written) · 2 usage error

An E-line is `_CORE.md` §B2's evidence line with the module fields of §1.1:
  [E12] tool=fetch module=news-digest-acm@0.1.0 kind=article access=public url=https://… quote="…" → lead: …  as_of=2026-…
Indented lines that follow continue the line above. A value with spaces is double-quoted. It refuses an E-line that
  * lacks module, kind, access, url, quote or as_of (and, for a kind whose entry in schemas/kinds.json names more
    item_fields, any of those);
  * names a kind (kind=) that no entry in schemas/kinds.json lists among its item kinds;
  * is kind analyst or social without claim=statement (any kind's required_values, in general);
  * has an access other than public | licensed | paywalled, a url that is not a full http(s) URL, or an empty quote;
  * has a quote= that would be cut: opened by a quotation mark that does not close it, or with a double quote inside it that
    is not written \\" ;
  * holds "[E<n>] tool=" (or module=, kind=, url=) where it is not read, as in a table row: no evidence line is left out unsaid.
A FAILED fetch (`→ FAILED: …`) carries no quote and is not a citation: it is skipped, never refused, since the gap it
records is a typed N/A in the report. Lines in a fenced block or not, anywhere in the file, are read, also as a bullet, a numbered
item or in backticks.
"""
import json, os, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ['module', 'kind', 'access', 'url', 'quote', 'as_of']
ACCESS = {'public', 'licensed', 'paywalled'}
START = re.compile(r'^\s*\[(E\d+[a-z]?)\]\s+(.*)$')
PAIR = re.compile(r'([a-z_]+)=("(?:[^"\\]|\\.)*"|\S+)')
# the same line as a bullet, a numbered item or in backticks: read only with its fields, so that a list of E-ids in prose is not
WRAPPED = re.compile(r'^\s*(?:(?:[-*+]|\d+[.)])\s+)?(`?)\[(E\d+[a-z]?)\]\s+((?:tool|module|kind|url)=.*)$')
UNREAD = re.compile(r'\[(E\d+[a-z]?)\][*_`]*\s+(?:tool|module|kind|url)=')
MUT = os.environ.get('E2C_MUTANT')                         # selftest only: one rule taken out at a time


def registry(root=ROOT):
    kinds = json.load(open(Path(root) / 'schemas/kinds.json'))['kinds']
    by_item = {}
    for k in kinds:
        for ik in k.get('item_kinds') or []:
            by_item[ik] = k
    return by_item


def elines(text, unread=None):
    """[(eid, body)] with continuation lines joined. unread, a list, gets the E-id of every line that looks like evidence and is
    neither read as a line of its own nor inside one."""
    out, cur = [], None
    for line in text.splitlines():
        m, w = START.match(line), None if MUT == 'wrapped-line' else WRAPPED.match(line)
        if m or w:
            cur = [m.group(1), m.group(2), ''] if m else [w.group(2), w.group(3), w.group(1)]; out.append(cur)
        elif cur and line.startswith((' ', '\t')) and line.strip() and not line.strip().startswith('```'):
            cur[1] += ' ' + line.strip()
        else:
            cur = None
            if unread is not None and MUT != 'unread-line':
                unread += UNREAD.findall(line)
    # a line that opened with a backtick loses the one that closes it
    return [(e, ''.join(body.rsplit('`', 1)) if tick else body) for e, body, tick in out]


def miscut(body):
    """why the quote= of this line would not be read whole, or None."""
    m = next((m for m in PAIR.finditer(body) if m.group(1) == 'quote'), None)
    if not m:
        return None
    v, rest = m.group(2), body[m.end():]
    bare = len(v) > 1 and v[-1] == {"'": "'", '‘': '’', '“': '”', '«': '»'}.get(v[0])     # 'p:71.85', one word, is whole
    if MUT != 'curly-quote' and (v[0] in "“”‘’„«'" and not bare or v[0] == '"' and (len(v) < 2 or v[-1] != '"')):
        return 'opens with a quotation mark and is not closed by it'
    # text glued to the closing quote, or one quotation mark left over before the arrow or the next field
    if MUT != 'inner-quote' and v[0] == '"' and (rest[:1].strip() or re.split(r'→|\s[a-z_]+=', rest)[0].count('"') % 2):
        return 'has a double quote inside it: write it \\"'
    return None


def fields(body):
    f = {}
    for k, v in PAIR.findall(body):
        if v.startswith('"'): v = v[1:-1].replace('\\"', '"')
        f.setdefault(k, v)
    return f


def convert(text, by_item):
    """(citations, refusals)."""
    cites, bad = [], []
    unread = []
    for eid, body in elines(text, unread):
        if re.search(r'→\s*FAILED', body):
            continue
        if why := miscut(body):
            bad.append(f'{eid}: the quote {why}')
        f = fields(body)
        miss = [k for k in BASE if not f.get(k)]
        entry = by_item.get(f.get('kind'))
        if f.get('kind') and entry is None:
            bad.append(f'{eid}: kind={f["kind"]!r} is not an item kind of any entry in schemas/kinds.json')
        if entry:
            miss += [k for k in entry.get('item_fields', []) if k not in miss and not f.get(k)
                     and k not in ('kind', 'module')]
            for k, v in (entry.get('required_values') or {}).items():
                if f.get(k) != v:
                    bad.append(f'{eid}: kind {f.get("kind")} requires {k}={v} (got {f.get(k)!r}): a rating or an '
                               f'allegation is what its author said, never a fact')
        if miss:
            bad.append(f'{eid}: missing {", ".join(miss)}')
        if f.get('access') and f['access'] not in ACCESS:
            bad.append(f'{eid}: access={f["access"]!r} is not public | licensed | paywalled')
        if f.get('url') and not re.match(r'^https?://[^\s/]+\.[^\s/]+', f['url']):
            bad.append(f'{eid}: url={f["url"]!r} is not a full URL')
        if f.get('module') and not re.match(r'^[a-z0-9.-]+@[0-9]+\.[0-9]+\.[0-9]+$', f['module']):
            bad.append(f'{eid}: module={f["module"]!r} is not <module-id>@<version>')
        if not any(b.startswith(eid + ':') for b in bad):
            cites.append({'id': eid, 'tier': f['kind'], 'url': f['url'], 'quote': f['quote'],
                          'module': f['module'], 'access': f['access'], 'as_of': f['as_of']})
    bad += [f'{eid}: an evidence line that is not read: start the line with [{eid}]' for eid in unread]
    return cites, bad


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if len(argv) != 3 or argv[1] != '--out':
        print(__doc__.split('\n\n')[0]); return 2
    cites, bad = convert(open(argv[0]).read(), registry())
    for b in bad: print('REFUSED', b)
    if bad:
        print(f'{len(bad)} refusal(s): nothing written'); return 1
    if not cites:
        print('no E-lines with a quote: nothing written'); return 1
    json.dump({'citations': cites}, open(argv[2], 'w'), indent=1, ensure_ascii=False)
    print(f'wrote {len(cites)} citation(s) to {argv[2]}'); return 0


def selftest():
    reg = registry()
    good = ('[E12] tool=fetch module=news-digest-acm@0.1.0 kind=article access=public '
            'url=https://digest.example.org/item/7\n      quote="EX-CO1 opened a second plant" → lead: ex-theme   as_of=2026-01-14')
    analyst = ('[E14] tool=fetch module=analyst-ex-notes@0.1.0 kind=analyst access=licensed licence=EX-TERMS-1 '
               'publisher="EX Research" author="A. Writer" claim=statement url=https://notes.example.org/n/1 '
               'quote="We rate EX-CO1 buy, target 50" → statement only   as_of=2026-01-10')
    cases = [
        ('a complete E-line is accepted', good, 0),
        ('a FAILED fetch is skipped, not refused', good + '\n[E13] tool=fetch url=https://x.example.org/y → FAILED: 404', 0),
        ('an analyst line with every field is accepted', analyst, 0),
    ]
    for k in BASE:   # one case per §1.1 field
        cases.append((f'an E-line missing {k}', re.sub(rf'\b{k}=("[^"]*"|\S+)', '', good), 1))
    cases += [
        ('a kind outside schemas/kinds.json', good.replace('kind=article', 'kind=podcast'), 1),
        ('an analyst line without claim=statement', analyst.replace('claim=statement ', ''), 1),
        ('an analyst line with claim=fact', analyst.replace('claim=statement', 'claim=fact'), 1),
        ('an analyst line missing its publisher', analyst.replace('publisher="EX Research" ', ''), 1),
        ('a social line without claim=statement', analyst.replace('kind=analyst', 'kind=social')
            .replace('claim=statement ', 'platform=ex-site posted_at=2026-01-09 '), 1),
        ('access outside public|licensed|paywalled', good.replace('access=public', 'access=leaked'), 1),
        ('a bare domain, not a full URL', good.replace('url=https://digest.example.org/item/7', 'url=digest.example.org'), 1),
        ('bulleted, numbered and backticked lines are read', f'- {good}\n2. {good.replace("E12", "E13")}\n`' +
            good.replace('E12', 'E14') + '`', 0),
        ('a bulleted line with no as_of is refused', '- ' + good.replace(' as_of=2026-01-14', ''), 1),
        ('a list of E-ids in prose is not evidence', good + '\n- [E12] shows the second plant', 0),
        ('an E-line in a table row is refused, never left out', good + '\n| [E15] tool=fetch url=https://x.example.org/y |', 1),
        ('a quote in curly quotes', good.replace('"EX-CO1 opened a second plant"', '“EX-CO1 opened a second plant”'), 1),
        ('curly quotes inside straight ones pass', good.replace('a second plant"', 'a “second” plant"'), 0),
        ('a single-quoted word is whole', good.replace('"EX-CO1 opened a second plant"', "'EX-CO1'"), 0),
        ('two quoted passages on one line pass as before', good.replace('plant"', 'plant" · "a third"'), 0),
        ('a quote that is never closed', good.replace('plant"', 'plant'), 1),
        ('an unescaped inner quote', good.replace('a second', 'a "second"'), 1),
        ('an unescaped inner quote after a space', good.replace('a second plant', 'a 5" wide plant'), 1),
        ('an escaped inner quote passes', good.replace('a second', 'a \\"second\\"'), 0),
        ('one bad line refuses the whole file', good + '\n' + good.replace('[E12]', '[E15]').replace(' as_of=2026-01-14', ''), 1),
    ]
    ok = 0
    with tempfile.TemporaryDirectory() as td:
        for label, text, want in cases:
            src, out = Path(td) / 'in.md', Path(td) / 'out.json'
            if out.exists(): out.unlink()
            src.write_text(text)
            cites, bad = convert(text, reg)
            got = 1 if bad or not cites else 0
            wrote_ok = (want == 0) or not out.exists()
            if 'are read' in label:
                wrote_ok = [c['id'] for c in cites] == ['E12', 'E13', 'E14'] and cites[-1]['as_of'] == '2026-01-14'
            passed = got == want and wrote_ok
            ok += passed
            print(f"  {'ok ' if passed else 'BAD'} {label}: {'accepted' if not bad else bad[0][:90]}")
        # the written JSON is what verify_citations.py reads: the flat {citations: [{id, tier, url, quote}]} format
        import contextlib, io
        quiet = contextlib.redirect_stdout(io.StringIO())
        src.write_text(good)
        with quiet: code = main([str(src), '--out', str(out)])
        doc = json.load(open(out)) if out.exists() else {}
        shape = code == 0 and doc.get('citations') and all({'id', 'tier', 'url', 'quote'} <= set(c) for c in doc['citations'])
        ok += bool(shape)
        print(f"  {'ok ' if shape else 'BAD'} exit 0 writes verify_citations.py's flat citations format")
        out.unlink(); src.write_text(analyst.replace('claim=statement ', ''))
        with contextlib.redirect_stdout(io.StringIO()): code = main([str(src), '--out', str(out)])
        refused = code == 1 and not out.exists()
        ok += refused
        print(f"  {'ok ' if refused else 'BAD'} exit 1 on a refused line, and nothing written")
    n = len(cases) + 2
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
