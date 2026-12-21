#!/usr/bin/env python3
"""input.coverage-map: link a news item to domains and companies through the map's term index. No model, no network.

  map_link.py --root DIR "headline or paragraph"      or      map_link.py --root DIR --file story.txt [--json]
Prints, per matched domain, its core / partial / peripheral companies with their cited standing, and the companies named
directly in the text. Short all-caps aliases (at most 4 characters) match case-sensitively on word boundaries; longer
aliases match case-insensitively. A match is a lead (`leads_only`), never a number for a table and never a verdict: open
the linked file and its evidence, and fetch what a run needs into its own evidence log.
Exit: 0 · 2 usage error (no index: run map_index.py --root DIR first)
"""
import json, os, re, sys


def link(text, ix):
    hits_d, hits_c = {}, {}
    for key, a in ix['aliases'].items():
        alias = a['alias']
        flags = 0 if (len(alias) <= 4 and alias.isupper()) else re.I
        pat = re.compile(r'(?<![A-Za-z0-9])' + re.escape(alias) + r'(?![A-Za-z0-9])', flags)
        if pat.search(text):
            for r in a['refs']:
                if 'domain' in r:
                    hits_d.setdefault(r['domain'], set()).add(alias)
                elif r.get('company') and r['company'] != 'PRIVATE':
                    hits_c.setdefault(r['company'], set()).add(alias)
    out = {'domains': [], 'companies_named': []}
    for slug, al in sorted(hits_d.items()):
        d = ix['domains'][slug]
        tiers = {t: [{'ticker': c['ticker'], 'name': c.get('name'), 'position': c.get('position'), 'exposure': c.get('exposure')}
                     for c in d['companies'] if c.get('tier') == t] for t in ('core', 'partial', 'peripheral')}
        out['domains'].append({'slug': slug, 'name': d['name'], 'matched': sorted(al), 'verified': d['verified'],
                               'file': d['file'], **tiers})
    for t, al in sorted(hits_c.items()):
        c = ix['companies'].get(t, {})
        out['companies_named'].append({'ticker': t, 'name': c.get('name'), 'matched': sorted(al),
                                       'domains': [(x['slug'], x.get('tier')) for x in c.get('domains', [])],
                                       'criteria': c.get('criteria')})
    return out


def main(argv):
    root = argv[argv.index('--root') + 1] if '--root' in argv and argv.index('--root') + 1 < len(argv) else None
    rest = [a for i, a in enumerate(argv) if a != '--root' and (i == 0 or argv[i - 1] != '--root')]
    pj = os.path.join(root or '', 'index', 'term_index.json')
    if not root or not os.path.exists(pj) or not rest:
        print(__doc__.split('\n\n')[0])
        return 2
    if '--file' in rest:
        text = open(rest[rest.index('--file') + 1], encoding='utf-8').read()
    else:
        text = ' '.join(a for a in rest if not a.startswith('--'))
    out = link(text, json.load(open(pj, encoding='utf-8')))
    if '--json' in rest:
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return 0
    if not out['domains'] and not out['companies_named']:
        print('no domain or company matched; the map may not cover this yet: queue it (map_queue.py add)')
    for d in out['domains']:
        print(f"\n## {d['name']}  [{d['slug']}]  matched: {', '.join(d['matched'])}{'' if d['verified'] else '  (UNVERIFIED)'}")
        for t in ('core', 'partial', 'peripheral'):
            for c in d[t]:
                print(f"  {t:10} {c['ticker']:10} {c.get('name') or ''}: {c.get('position') or ''}")
                if c.get('exposure'):
                    print(f"  {'':10} {'':10} exposure: {c['exposure']}")
    if out['companies_named']:
        print('\n## Named in the text')
        for c in out['companies_named']:
            print(f"  {c['ticker']:10} {c.get('name') or ''}  domains: {c['domains']}  criteria: {c.get('criteria')}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
