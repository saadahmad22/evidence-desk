#!/usr/bin/env python3
"""input.coverage-map: build the news-term index of a knowledge map from its domain, company and card files.
Deterministic, standard library only, no model, no network.

  map_index.py --root DIR            rebuild DIR/index/term_index.json, DIR/MAP_INDEX.md and DIR/sectors/*.md
  map_index.py --root DIR --check    exit 1 if the index on disk differs from a fresh build
Exit: 0 · 1 stale (--check) · 2 usage error

DIR is the map's runtime root (`data/input.coverage-map/` in a fork). The index carries per-set criteria references as
the fork computed them (`criteria: {<set-id>: <ref>}`) and never a holding field. A file that does not parse is skipped,
as `map_validate.py` reports it.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from map_validate import parse  # noqa: E402


def build(root):
    domains, companies, aliases = {}, {}, {}

    def add_alias(a, ref):
        k = a.strip()
        if len(k) < 2:
            return
        aliases.setdefault(k.lower(), {'alias': k, 'refs': []})
        if ref not in aliases[k.lower()]['refs']:
            aliases[k.lower()]['refs'].append(ref)

    rel = lambda f: os.path.relpath(f, root).replace(os.sep, '/')
    for f in sorted(glob.glob(os.path.join(root, 'domains', '*.md'))):
        try:
            fm, _ = parse(open(f, encoding='utf-8').read())
        except Exception:
            continue
        s = fm['slug']
        domains[s] = {'name': fm['name'], 'parent': fm.get('parent'), 'source_themes': fm.get('source_themes', {}),
                      'related': fm.get('related_domains', []), 'verified': fm.get('verified', False),
                      'as_of': fm.get('as_of'), 'file': rel(f),
                      'companies': [{k: c.get(k) for k in ('ticker', 'name', 'tier', 'role', 'position', 'exposure', 'listed')}
                                    for c in fm.get('companies', [])]}
        for a in fm.get('aliases', []) + [fm['name']]:
            add_alias(a, {'domain': s})
    for f in sorted(glob.glob(os.path.join(root, 'companies', '*.md'))):
        try:
            fm, _ = parse(open(f, encoding='utf-8').read())
        except Exception:
            continue
        t = fm['ticker']
        companies[t] = {'name': fm['name'], 'listing': fm.get('listing'), 'country': fm.get('country'),
                        'domains': [{k: d.get(k) for k in ('slug', 'tier', 'exposure', 'position')} for d in fm.get('domains', [])],
                        'competitors': fm.get('competitors', []), 'criteria': fm.get('criteria'),
                        'verified': fm.get('verified', False), 'as_of': fm.get('as_of'), 'file': rel(f)}
        for a in fm.get('aliases', []) + [fm['name'], t]:
            add_alias(a, {'company': t})
    for f in sorted(glob.glob(os.path.join(root, 'cards', '*.json'))):          # the breadth layer
        try:
            cd = json.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        t = cd.get('ticker')
        if not t:
            continue
        node = companies.setdefault(t, {'name': cd.get('name'), 'domains': []})
        node.setdefault('listing', cd.get('exchange'))
        node['card'] = rel(f)
        node['industry'] = cd.get('industry')
        node['sector'] = cd.get('sector')
        node['what_it_does'] = cd.get('what_it_does')
        node.setdefault('criteria', cd.get('criteria'))
        node['card_verified'] = cd.get('verified', False)
        node.setdefault('competitors', [c.get('ticker') or c.get('name') for c in cd.get('competitors_named', [])])
        for d in cd.get('domains', []):
            if not any(x.get('slug') == d.get('slug') for x in node['domains']):
                node['domains'].append({'slug': d.get('slug'), 'tier': d.get('tier'), 'position': d.get('why'), 'from': 'card'})
        for a in [cd.get('name'), t] + list(cd.get('aliases', [])):
            if a:
                add_alias(a, {'company': t})
    # companies named only inside domain maps still get a node, so a news hit on them resolves
    for s, d in domains.items():
        for c in d['companies']:
            t = c.get('ticker')
            if t and t != 'PRIVATE' and t not in companies:
                companies[t] = {'name': c.get('name'), 'domains': [], 'profile': False}
            if t and t in companies:
                if not any(x.get('slug') == s for x in companies[t]['domains']):
                    companies[t]['domains'].append({'slug': s, 'tier': c.get('tier'), 'position': c.get('position'),
                                                    'from': 'domain map'})
            if c.get('name'):
                add_alias(c['name'], {'company': t or 'PRIVATE', 'name': c['name']})
    stats = {'domains': len(domains), 'domains_verified': sum(d['verified'] for d in domains.values()),
             'cards': sum(1 for c in companies.values() if 'card' in c),
             'cards_verified': sum(1 for c in companies.values() if c.get('card_verified')),
             'companies_profiled': sum(1 for c in companies.values() if c.get('profile', True) and 'file' in c),
             'companies_in_maps': len(companies), 'aliases': len(aliases)}
    return {'stats': stats, 'domains': domains, 'companies': companies,
            'aliases': {k: v for k, v in sorted(aliases.items())}}


def themes(st):
    return ' '.join(f'{m}:{t}' for m, ts in sorted((st or {}).items()) for t in ts)


def crit(c):
    return ' '.join(f'{k}={v}' for k, v in sorted((c or {}).items()))


def render_md(ix):
    s = ix['stats']
    L = ['# Knowledge-map index (generated by `map_index.py`; do not edit)', '',
         f"Domains {s['domains']} ({s['domains_verified']} verified) · cards {s['cards']} ({s['cards_verified']} verified) · "
         f"companies profiled {s['companies_profiled']} · companies placed in a domain {s['companies_in_maps']} · "
         f"news-link aliases {s['aliases']}", '',
         '## Domains', '', '| domain | parent | themes | core | partial | peripheral | verified |', '|---|---|---|---|---|---|---|']
    for slug, d in sorted(ix['domains'].items()):
        by = {t: [c['ticker'] for c in d['companies'] if c.get('tier') == t] for t in ('core', 'partial', 'peripheral')}
        L.append(f"| [{d['name']}]({d['file']}) | {d.get('parent') or ''} | {themes(d['source_themes'])} | "
                 f"{' '.join(by['core'])} | {' '.join(by['partial'])} | {' '.join(by['peripheral'])} | {'yes' if d['verified'] else 'no'} |")
    L += ['', '## Companies', '', '| ticker | name | domains (tier) | criteria | profile |', '|---|---|---|---|---|']
    for t, c in sorted(ix['companies'].items()):
        doms = ', '.join(f"{d['slug']} ({d.get('tier')})" for d in c['domains'])
        prof = f"[profile]({c['file']})" if 'file' in c else ''
        if 'card' in c:
            prof += (' · ' if prof else '') + f"[card]({c['card']})"
        L.append(f"| {t} | {c.get('name') or ''} | {doms} | {crit(c.get('criteria'))} | {prof or 'map only'} |")
    return '\n'.join(L) + '\n'


def render_sectors(ix):
    by = {}
    for t, c in ix['companies'].items():
        if 'card' in c:
            by.setdefault(c.get('sector') or 'Unclassified', []).append((t, c))
    out = {}
    for sec, rows in by.items():
        L = [f'# {sec}: company cards (generated by `map_index.py`)', '',
             '| ticker | name | industry | what it does | domains (tier) | competitors named | criteria | card |',
             '|---|---|---|---|---|---|---|---|']
        for t, c in sorted(rows, key=lambda x: (x[1].get('industry') or '', x[0])):
            doms = ', '.join(f"{d['slug']} ({d.get('tier')})" for d in c['domains'])
            comp = ', '.join(str(x) for x in (c.get('competitors') or [])[:6])
            wid = re.sub(r'\s*\[E\d+\]', '', str(c.get('what_it_does') or ''))[:160].replace('|', '/')
            L.append(f"| {t} | {c.get('name') or ''} | {c.get('industry') or ''} | {wid} | {doms} | {comp} | "
                     f"{crit(c.get('criteria'))} | [{'verified' if c.get('card_verified') else 'card'}](../{c['card']}) |")
        out[re.sub(r'[^a-z0-9]+', '-', sec.lower()).strip('-')] = '\n'.join(L) + '\n'
    return out


def main(argv):
    root = argv[argv.index('--root') + 1] if '--root' in argv and argv.index('--root') + 1 < len(argv) else None
    if not root or not os.path.isdir(root):
        print(__doc__.split('\n\n')[0] + ('\n--root must be an existing folder' if root else ''))
        return 2
    ix = build(root)
    js = json.dumps(ix, indent=1, ensure_ascii=False) + '\n'
    pj, pm = os.path.join(root, 'index', 'term_index.json'), os.path.join(root, 'MAP_INDEX.md')
    if '--check' in argv:
        same = os.path.exists(pj) and open(pj, encoding='utf-8').read() == js
        print('index up to date' if same else 'index STALE: run map_index.py')
        return 0 if same else 1
    os.makedirs(os.path.dirname(pj), exist_ok=True)
    open(pj, 'w', encoding='utf-8').write(js)
    open(pm, 'w', encoding='utf-8').write(render_md(ix))
    os.makedirs(os.path.join(root, 'sectors'), exist_ok=True)
    for slug, txt in render_sectors(ix).items():
        open(os.path.join(root, 'sectors', slug + '.md'), 'w', encoding='utf-8').write(txt)
    print(json.dumps(ix['stats']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
