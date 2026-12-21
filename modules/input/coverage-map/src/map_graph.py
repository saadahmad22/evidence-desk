#!/usr/bin/env python3
"""input.coverage-map: the graph check. Checks a fork's theme graphs and the links of its knowledge map: no dangling
link, and each theme's value chain mapped from the materials to the services, every listed company resolved in the
declared universe. Standard library only, no model, no network.

  map_graph.py --root DIR --themes FILE --module ID [--universe FILE] [--theme T<n>] [--queue N] [--json]
               [--defer-min N]
  map_graph.py --universe FILE --sic-list CODE          every universe company with this SIC code, and exit
  map_graph.py --selftest                               (the module's selftest.py runs it on the invented root)
Exit: 0 every rule passes · 1 a rule fails · 2 NOT CHECKED (no universe, or a universe with no SIC codes), never a pass

DIR is the map's root (`data/input.coverage-map/` in a fork). A theme graph is DIR/graphs/<theme id>.json (the README's
"Theme graph"). FILE is a theme list in the shape of research/THEMES.md (`| T<n> | theme | ... | status |`); ID is the
input module whose themes the map keys (`source_themes: {<ID>: [...]}`). The universe is the declared universe
(scripts/build_universe.py's Universe/1: ticker, cik, exchange and, for the SIC rules, sic).

Link rules (a dangling link fails):
  L1 every edge's `from` and `to` is a layer id in some graph;
  L2 every slug a layer names in `domains` is a domain file (or a merged slug whose target is one);
  L3 every domain's `related_domains`, and every company profile's and card's `domains[].slug`, resolve the same way;
  L4 every theme id a domain keys under ID is in the theme list; every graph file is a theme in the list, and names it.
Coverage rules:
  R1 every active theme in the list has a graph file;
  R2 every company a domain maps to the theme (its `source_themes` under ID) is in the theme's graph, listed or excluded;
  R3 a graph has >= 6 layers over >= 4 tiers, including materials and one of infrastructure / services;
  R4 every layer states why it belongs, cites a source, and lists a company or says why none is listed (`no_listed`);
  R5 every US company is in the universe, its CIK the universe's; a foreign one names its exchange;
  R6 SIC completeness: every universe company whose SIC is one of a layer's codes is in the theme's graph (any layer) or
     excluded from that layer with a reason;
  R7 no code left off to dodge R6: a SIC code that 2 or more of a layer's own US companies carry must be on its sic list.
     Only a code with more than --defer-min (150) companies may instead be deferred (sic_deferred: [{code, reason}]); the
     report shows each deferral as coverage debt, once per theme however many layers defer it;
  R8 a foreign company's ticker carries its exchange suffix (EX-FOO.DE, EX-0001.T), so it can never clash with a US ticker
     (map_ids.py writes it);
  R9 (report only, a NOTE) a SIC code that 2 or more of a theme's US companies carry, each in a different layer, and that
     no layer lists or defers: R7 reads one layer at a time and cannot see it.
It also reports, per theme, the profile coverage (a company with DIR/companies/<TICKER>.md counts) and, with --queue N,
the companies without a profile that most themes share: the profile queue.
"""
import argparse, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from map_ids import R8                                             # noqa: E402  the normalizer's one spelling
from map_validate import parse as front_matter                     # noqa: E402

TIERS = {'materials', 'components', 'equipment', 'systems', 'software', 'infrastructure', 'services', 'end-market'}
MIN_LAYERS, MIN_TIERS = 6, 4


def tnorm(t):
    return re.sub(r'[./ ]', '-', str(t or '').strip().upper())      # the universe's one spelling of a US class share


def ident(c):
    """A graph company's id: a US listing in the universe's spelling, a foreign one as written (its suffix kept)."""
    t = str(c.get('ticker', '')).strip().upper()
    return tnorm(t) if c.get('listing', 'US') == 'US' else t


def list_themes(path):
    """{theme id: status} from a theme list's table (the first row naming each id)."""
    out = {}
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^\|\s*(T\d+)\s*\|', line)
        if not m or m.group(1) in out:
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        out[m.group(1)] = cells[-1].lower() if len(cells) > 2 else 'active'
    return out


def load_map(root):
    """(domains {slug: front matter}, profiles {ticker: front matter}, cards {ticker: card}, merged {old: into})."""
    def fms(pattern):
        out = {}
        for f in sorted(glob.glob(os.path.join(root, pattern))):
            try:
                out[os.path.splitext(os.path.basename(f))[0]] = (front_matter(open(f, encoding='utf-8').read())[0]
                                                                 if f.endswith('.md') else json.load(open(f)))
            except ValueError:
                out[os.path.splitext(os.path.basename(f))[0]] = {}
        return out
    mp = os.path.join(root, 'merged.json')
    merged = {k: (v or {}).get('into') for k, v in json.load(open(mp)).items()} if os.path.exists(mp) else {}
    return fms('domains/*.md'), fms('companies/*.md'), fms('cards/*.json'), merged


def check(root, themes_file, module, universe=None, only=None, defer_min=150):
    errors, notes, report = [], [], {}
    themes = list_themes(themes_file)
    domains, profiles, cards, merged = load_map(root)
    resolves = lambda s: s in domains or (s in merged and merged[s] in domains)
    sec = None
    by_sic = {}
    if universe is not None:
        sec = {tnorm(c['ticker']): (str(c.get('cik', '')).lstrip('0'), c.get('sic')) for c in universe.get('companies', [])}
        for tk, (_, s) in sec.items():
            if s not in (None, ''):
                by_sic.setdefault(str(s), set()).add(tk)
    sic_ok = sec is not None and bool(by_sic)
    # the map's own links (L3, L4)
    mapped = {}                                                        # theme -> tickers the domains map to it
    for slug, fm in domains.items():
        for r in fm.get('related_domains') or []:
            if not resolves(r):                                        # L3
                errors.append(f'domains/{slug}: related domain {r!r} has no domain file (a dangling link)')
        for tid in ((fm.get('source_themes') or {}).get(module) or []):
            if tid not in themes:                                      # L4
                errors.append(f'domains/{slug}: theme {tid!r} under {module} is not in the theme list (a dangling link)')
                continue
            mapped.setdefault(tid, set()).update(tnorm(c.get('ticker')) for c in fm.get('companies') or []
                                                 if c.get('ticker') and c.get('ticker') != 'PRIVATE')
    for what, files in (('companies', profiles), ('cards', cards)):
        for t, fm in files.items():
            for d in fm.get('domains') or []:
                if isinstance(d, dict) and d.get('slug') and not resolves(d['slug']):   # L3
                    errors.append(f'{what}/{t}: domain {d["slug"]!r} has no domain file (a dangling link)')
    gfiles = {os.path.splitext(os.path.basename(f))[0]: f for f in glob.glob(os.path.join(root, 'graphs', '*.json'))}
    graphs = {}
    for stem, f in sorted(gfiles.items()):
        try:
            graphs[stem] = json.load(open(f, encoding='utf-8'))
        except ValueError as e:
            errors.append(f'{stem}: not valid JSON ({e})')
            continue
        if stem not in themes:                                         # L4
            errors.append(f'graphs/{stem}.json: no theme {stem} in the theme list (an orphan graph)')
        elif graphs[stem].get('theme') != stem:
            errors.append(f'graphs/{stem}.json: names theme {graphs[stem].get("theme")!r}, not {stem}')
    layer_ids = {l.get('id') for g in graphs.values() for l in g.get('layers') or []}
    for stem, g in sorted(graphs.items()):
        for e in g.get('edges') or []:                                 # L1, DANGLING-EDGE
            for end in ('from', 'to'):
                if e.get(end) not in layer_ids:
                    errors.append(f'{stem}: edge {end} {e.get(end)!r} is no layer in any graph (a dangling link)')
    done = set(profiles)
    for tid in sorted(themes, key=lambda t: int(t[1:])):
        if only and tid != only:
            continue
        if tid not in graphs:
            if tid not in gfiles and themes[tid] != 'retired':        # R1
                errors.append(f'{tid}: no graph file (graphs/{tid}.json)')
            continue
        g = graphs[tid]
        layers = g.get('layers') or []
        listed, excluded = set(), set()
        tiers = {l.get('tier') for l in layers}
        if len(layers) < MIN_LAYERS or len(tiers & TIERS) < MIN_TIERS or 'materials' not in tiers or \
                not tiers & {'infrastructure', 'services'}:            # R3
            errors.append(f'{tid}: {len(layers)} layers over tiers {sorted(t for t in tiers if t)}; needs >= {MIN_LAYERS} '
                          f'over >= {MIN_TIERS}, with materials and infrastructure or services')
        in_graph = {ident(c) for l in layers for c in l.get('companies') or []}
        ids = [l.get('id') for l in layers]
        if len(ids) != len(set(ids)):
            errors.append(f'{tid}: duplicate layer ids')
        sic_gap = sic_total = 0
        debt_codes = {}                                                # code -> companies, once per theme
        code_layers, theme_codes = {}, set()                           # R9: code -> layers its companies sit in
        for l in layers:
            lid = l.get('id', '?')
            if l.get('tier') not in TIERS:
                errors.append(f'{tid}/{lid}: tier {l.get("tier")!r} is not one of {sorted(TIERS)}')
            if not str(l.get('why', '')).strip() or not l.get('sources'):   # R4
                errors.append(f'{tid}/{lid}: needs a why and at least one source')
            for s in l.get('domains') or []:                           # L2
                if not resolves(s):
                    errors.append(f'{tid}/{lid}: domain {s!r} has no domain file (a dangling link)')
            cos = l.get('companies') or []
            if not cos and not str(l.get('no_listed', '')).strip():
                errors.append(f'{tid}/{lid}: no company and no no_listed reason')
            for c in cos:
                tk = ident(c)
                listed.add(tk)
                if c.get('listing', 'US') == 'US':                     # R5
                    if sec is None:
                        continue
                    if tk not in sec:
                        errors.append(f'{tid}/{lid}: {tk} is not in the declared universe')
                    elif str(c.get('cik', '')).lstrip('0') != sec[tk][0]:
                        errors.append(f'{tid}/{lid}: {tk} CIK {c.get("cik")} != universe {sec[tk][0]}')
                elif not str(c.get('exchange', '')).strip():
                    errors.append(f'{tid}/{lid}: foreign {tk} names no exchange')
                elif not R8.fullmatch(str(c.get('ticker', '')).strip().upper()):                # R8
                    errors.append(f'{tid}/{lid}: foreign {tk} needs an exchange suffix (e.g. EX-FOO.DE, EX-0001.T); '
                                  f'map_ids.py writes it')
            exc = {str(x.get('ticker', '')).strip().upper(): str(x.get('reason', '')).strip() for x in l.get('excluded') or []}
            for tk, why in exc.items():
                if not why:
                    errors.append(f'{tid}/{lid}: excluded {tk} gives no reason')
            exc_ids = set(exc) | {tnorm(t) for t in exc}                # either spelling of a class share
            excluded |= exc_ids
            if sic_ok:                                                 # R7
                codes = [str(sec[t][1]) for t in (tnorm(c.get('ticker', '')) for c in cos if c.get('listing', 'US') == 'US')
                         if t in sec and sec[t][1] not in (None, '')]
                listed_codes = {str(x) for x in l.get('sic') or []}
                theme_codes |= listed_codes | {str(x.get('code', '')) for x in l.get('sic_deferred') or []}
                for code in set(codes):
                    code_layers.setdefault(code, set()).add(lid)
                deferred = {str(x.get('code', '')): str(x.get('reason', '')).strip() for x in l.get('sic_deferred') or []}
                for code in sorted({c for c in codes if codes.count(c) >= 2} - listed_codes):
                    size = len(by_sic.get(code, ()))
                    if deferred.get(code) and size > defer_min:
                        debt_codes[code] = size                        # visible coverage debt, not a pass in disguise
                        continue
                    errors.append(f'{tid}/{lid}: {codes.count(code)} of its companies carry SIC {code} ({size} companies), '
                                  f'not on its sic list' + (f' (only codes over {defer_min} companies may be deferred)'
                                                           if code in deferred else ''))   # SIC-NOT-DODGED
            if l.get('sic') and sic_ok:                                # R6
                universe_l = set().union(*(by_sic.get(str(s), set()) for s in l['sic']))
                missing = sorted(universe_l - in_graph - exc_ids)     # listed in any layer of the theme counts
                sic_total += len(universe_l)
                sic_gap += len(missing)
                if missing:                                            # SIC-COMPLETENESS
                    errors.append(f'{tid}/{lid}: {len(missing)} SIC {l["sic"]} companies neither listed nor excluded: '
                                  + ' '.join(missing[:12]) + (' ...' if len(missing) > 12 else ''))
        for code, lids in sorted(code_layers.items()):                # R9, report only
            if len(lids) >= 2 and code not in theme_codes:             # CROSS-LAYER-SIC
                notes.append(f'{tid}: R9 (report only): SIC {code} ({len(by_sic.get(code, ()))} companies) is carried by '
                             f'companies in {len(lids)} layers ({", ".join(sorted(lids))}) and is on no layer\'s sic list')
        debt = sum(debt_codes.values())
        miss = sorted(mapped.get(tid, set()) - listed - excluded)
        if miss:                                                       # R2
            errors.append(f'{tid}: map companies missing from the graph: {" ".join(miss)}')
        report[tid] = {'layers': len(layers), 'tiers': len(tiers & TIERS), 'companies': len(listed),
                       'profiled': len(listed & done), 'sic_universe': sic_total, 'sic_gap': sic_gap, 'sic_debt': debt,
                       'listed': sorted(listed)}
    unchecked = not sic_ok
    if sec is None:
        notes.append('R5/R6/R7 NOT CHECKED: no declared universe (--universe)')
    elif not by_sic:
        notes.append('R6/R7 NOT CHECKED: the declared universe carries no SIC codes')
    return errors, notes, report, unchecked


def main(argv):
    if '--selftest' in argv:
        import subprocess
        return subprocess.run([sys.executable, '-B', os.path.join(HERE, 'selftest.py'), '--only', 'graph']).returncode
    ap = argparse.ArgumentParser()
    ap.add_argument('--root')
    ap.add_argument('--themes')
    ap.add_argument('--module')
    ap.add_argument('--universe')
    ap.add_argument('--theme')
    ap.add_argument('--queue', type=int, default=0)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--defer-min', type=int, default=150)
    ap.add_argument('--sic-list')
    a = ap.parse_args(argv)
    universe = json.load(open(a.universe, encoding='utf-8')) if a.universe else None
    if a.sic_list:
        if universe is None:
            print('--sic-list needs --universe', file=sys.stderr)
            return 2
        for c in sorted(universe.get('companies', []), key=lambda c: c['ticker']):
            if str(c.get('sic', '')) == a.sic_list:
                print(f'{c["ticker"]}\t{c.get("cik", "")}\t{c.get("exchange", "")}\t{c.get("name", "")}')
        return 0
    if not (a.root and a.themes and a.module):
        print('usage: map_graph.py --root DIR --themes FILE --module ID [--universe FILE] ...', file=sys.stderr)
        return 2
    errors, notes, report, unchecked = check(a.root, a.themes, a.module, universe, a.theme, a.defer_min)
    if a.json:
        print(json.dumps({'errors': errors, 'notes': notes, 'report': report}, indent=1))
    else:
        tot = set().union(*(set(r['listed']) for r in report.values())) if report else set()
        done = set(load_map(a.root)[1])
        for tid, r in report.items():
            print(f'{tid}: {r["layers"]} layers / {r["tiers"]} tiers, {r["companies"]} companies, {r["profiled"]} profiled, '
                  f'SIC gap {r["sic_gap"]}/{r["sic_universe"]}' + (f', deferred SIC debt {r["sic_debt"]}' if r['sic_debt'] else ''))
        print(f'all themes: {len(tot)} companies, {len(tot & done)} profiled ({100 * len(tot & done) / max(1, len(tot)):.0f}%)')
        for n in notes:
            print('NOTE: ' + n)
        for e in errors:
            print('FAIL: ' + e)
        if a.queue:
            count = {}
            for r in report.values():
                for tk in r['listed']:
                    count[tk] = count.get(tk, 0) + 1
            q = sorted((t for t in count if t not in done), key=lambda t: (-count[t], t))[:a.queue]
            print('profile queue (themes, ticker): ' + ', '.join(f'{count[t]} {t}' for t in q))
    if errors:
        return 1
    return 2 if unchecked else 0                                       # NOT-CHECKED-IS-NOT-PASS


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
