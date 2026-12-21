#!/usr/bin/env python3
"""input.coverage-map: the module's proof (DESIGN.md §8.2's knowledge-map tests that can run in central). No network.

  selftest.py            every case below; exit 0 only if all pass
Cases:
  1 the validator's self-test: the good files pass and every mutant fails (invented-number and wrong-row among them);
  2 from an invented root (fixtures/root, copied to a scratch folder holding an empty TESTS/), the index builder builds an
    index, the linker links one headline to the domain and the companies it names, the queue refills from the declared
    universe at most four instruments per card batch, and every file validates;
  3 no output carries a holding field, even when an input file was given one (the index takes named fields only);
  4 the ported scripts name no repo path outside their --root (no LEDGER/, INPUTS/, TESTS/, REFERENCE/ path), no fixed
    User-Agent and no person's words; the full grep for the source system's own file names runs outside this template
    (the equivalence tool beside the source scripts), since listing them here would publish them;
  5 the graph check (map_graph.py) and its identifier normalizer (map_ids.py), on the invented root plus the theme graphs,
    theme list and SIC-coded universe in fixtures/graph/: a complete map passes; a planted dangling link (an edge, a
    layer's domain, a related domain, a card's domain, a theme id, an orphan graph) fails; each coverage rule R1-R9 fires
    on its planted case; no universe is NOT CHECKED (exit 2), never a pass.
  selftest.py --only graph   case 5 alone (map_graph.py --selftest runs this)
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MOD = HERE.parent
PORTS = ['map_validate.py', 'map_index.py', 'map_link.py', 'map_queue.py', 'map_graph.py', 'map_ids.py']
HOLDING = re.compile(r'"(held|holding|holdings|shares_held|quantity|cost_basis|market_value|position_size)"\s*:')
HEADLINE = 'EX-AAA opens a ring binder plant as thermal label demand grows'


def run(args, cwd):
    return subprocess.run([sys.executable, '-B'] + args, cwd=cwd, capture_output=True, text=True)


def main():
    fails, n = 0, 0

    def ok(cond, label, detail=''):
        nonlocal fails, n
        n += 1
        fails += not cond
        print(f'  {"ok    " if cond else "FAILED"} {label}' + (f': {detail}' if detail and not cond else ''))

    if '--only' in sys.argv and 'graph' in sys.argv:
        graph_cases(ok)
        print(f'coverage-map graph selftest: {n - fails}/{n}')
        return 1 if fails else 0

    r = run([str(HERE / 'map_validate.py'), '--selftest'], HERE)
    ok(r.returncode == 0, 'validator self-test: every mutant still fails', r.stdout[-300:])
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'TESTS').mkdir()                                   # the template's TESTS/, empty
        shutil.copytree(HERE, td / 'src', ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copytree(MOD / 'fixtures', td / 'fixtures')
        root = td / 'data' / 'input.coverage-map'
        shutil.copytree(MOD / 'fixtures' / 'root', root)
        r = run(['src/map_index.py', '--root', str(root)], td)
        ix = root / 'index' / 'term_index.json'
        ok(r.returncode == 0 and ix.exists(), 'the index builder builds an index from an invented root', r.stdout + r.stderr)
        r2 = run(['src/map_index.py', '--root', str(root), '--check'], td)
        ok(r2.returncode == 0, 'a fresh build equals the index on disk (--check)', r2.stdout)
        r = run(['src/map_link.py', '--root', str(root), '--json', HEADLINE], td)
        try:
            out = json.loads(r.stdout)
        except ValueError:
            out = {}
        doms = {d['slug']: d for d in out.get('domains', [])}
        ok('ex-label-printers' in doms and [c['ticker'] for c in doms['ex-label-printers']['core']] == ['EX-BBB']
           and 'ex-office-stationery' in doms and [c['ticker'] for c in out.get('companies_named', [])] == ['EX-AAA'],
           'the linker links one headline to its domains and the company it names', r.stdout[:200] + r.stderr)
        r = run(['src/map_queue.py', '--root', str(root), 'refill', '--universe', 'fixtures/universe.json',
                 '--scan-rules', 'fixtures/scan_rules.json', '--now', '2026-01-17T00:00:00+00:00'], td)
        q = json.loads((root / 'work_queue.json').read_text())
        cards = [t for t in q['tasks'] if t['type'] == 'cards']
        ok(r.returncode == 0 and cards and all(len(t['seed']['tickers']) <= 4 for t in cards),
           'refill: card batches from the declared universe, at most four instruments each', r.stdout + r.stderr)
        r = run(['src/map_queue.py', '--root', str(root), 'refill', '--now', '2026-01-17T00:00:00+00:00', '--min-cards', '99'], td)
        ok(r.returncode == 0 and 'skipped cards: no --universe' in r.stderr,
           'refill without a universe file skips the card step and says so', r.stderr)
        r = run(['src/map_queue.py', '--root', str(root), 'claim', '--run', 'EX-RUN-3', '--n', '2', '--now',
                 '2026-01-17T00:00:00+00:00'], td)
        ok(r.returncode == 0 and len(json.loads(r.stdout or '[]')) == 2, 'claim hands out two tasks', r.stdout + r.stderr)
        r = run(['src/map_validate.py', '--root', str(root), '--queue', '--scan-rules', 'fixtures/scan_rules.json'], td)
        ok(r.returncode == 0, 'every map file and the queue validate', r.stdout[-300:])
        (td / 'bad_rules.json').write_text(json.dumps({'input.news-digest-example': {'id_pattern': 'EX-DOI-[0-9]+'}}))
        r = run(['src/map_validate.py', '--root', str(root), str(root / 'scans' / 'input.news-digest-example-2026-06.md'),
                 '--scan-rules', str(td / 'bad_rules.json')], td)
        ok(r.returncode == 1, "a scan whose ids fail its source module's identifier rule is refused", r.stdout[-200:])
        outs = [p for p in root.rglob('*') if p.is_file() and p.suffix in ('.json', '.md')
                and not str(p.relative_to(root)).startswith(('domains', 'companies', 'cards', 'scans'))]
        held = [str(p.relative_to(root)) for p in outs if HOLDING.search(p.read_text())]
        held += ['the linker output'] if HOLDING.search(json.dumps(out)) else []
        ok(outs and not held, f'no output carries a holding field ({len(outs) + 1} outputs read)', ', '.join(held))
        # a holding field planted in an input file never reaches the index or the linker
        f = root / 'companies' / 'EX-AAA.md'
        f.write_text(f.read_text().replace('"country": "US",', '"country": "US", "held": true, "quantity": 437,', 1))
        r = run(['src/map_index.py', '--root', str(root)], td)
        r2 = run(['src/map_link.py', '--root', str(root), '--json', HEADLINE], td)
        r3 = run(['src/map_validate.py', '--root', str(root), str(f)], td)
        ok(r.returncode == 0 and not HOLDING.search(ix.read_text()) and not HOLDING.search(r2.stdout) and r3.returncode == 1,
           'a holding field planted in an input is refused by the validator and never reaches the index or a link')
        empty = list((td / 'TESTS').iterdir())
        ok(not empty, 'the ports ran with TESTS/ empty, and left it empty')
    texts = {p: (HERE / p).read_text() for p in PORTS}
    bad = [f'{p}: {m.group(0)}' for p, t in texts.items()
           for m in re.finditer(r'\b(LEDGER|INPUTS|TESTS|REFERENCE|PROMPTS|RUNNERS)/|User-Agent\s*[:=]\s*["\'][^"\']+|'
                                r'\(owner|["“][a-z ]+, \d{4}-\d{2}-\d{2}', t)]
    ok(not bad, 'the ports name no repo path outside --root, no fixed User-Agent, no person\'s words', '; '.join(bad[:3]))
    graph_cases(ok)
    print(f'coverage-map selftest: {n - fails}/{n}')
    return 1 if fails else 0


def graph_cases(ok):
    """Case 5: the graph check and the identifier normalizer, each rule on its planted case (ported tests)."""
    import copy
    gx = MOD / 'fixtures' / 'graph'
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'TESTS').mkdir()
        root = td / 'data' / 'input.coverage-map'
        shutil.copytree(MOD / 'fixtures' / 'root', root)
        shutil.copytree(gx / 'graphs', root / 'graphs')
        good = {t: json.loads((gx / 'graphs' / f'{t}.json').read_text()) for t in ('T1', 'T2')}
        nouni = td / 'nosic.json'
        u = json.loads((gx / 'universe.json').read_text())
        nouni.write_text(json.dumps(dict(u, companies=[{k: v for k, v in c.items() if k != 'sic'} for c in u['companies']])))

        def write(tid, g):
            (root / 'graphs' / f'{tid}.json').write_text(json.dumps(g))

        def gate(universe=str(gx / 'universe.json'), defer_min='150'):
            args = [str(HERE / 'map_graph.py'), '--root', str(root), '--themes', str(gx / 'themes.md'),
                    '--module', 'input.news-digest-example', '--queue', '5', '--defer-min', defer_min]
            r = run(args + (['--universe', universe] if universe else []), td)
            return r.returncode, r.stdout + r.stderr

        def edit(path, old, new):
            p = root / path
            t = p.read_text()
            assert old in t, (path, old)
            p.write_text(t.replace(old, new, 1))
            return t

        rc, out = gate()
        ok(rc == 0, 'graph: a complete map passes (exit 0)', out[-300:])
        ok('T1: 6 layers / 6 tiers, 3 companies, 1 profiled' in out, 'graph: the report counts profiled companies', out[:200])
        ok('profile queue' in out and 'EX-BBB' in out.split('queue')[1] and 'EX-AAA' not in out.split('queue')[1],
           'graph: the queue lists companies without a profile')
        # the link rules: a planted dangling link fails, each kind
        g = copy.deepcopy(good['T1'])
        g['edges'].append({'from': 'T1.l2', 'to': 'T7.nowhere', 'why': 'x'})
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and "edge to 'T7.nowhere' is no layer in any graph" in out, 'graph L1: a planted dangling edge fails', out[-200:])
        write('T1', good['T1'])
        g = copy.deepcopy(good['T1'])
        g['layers'][1]['domains'] = ['ex-no-such-domain']
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and "domain 'ex-no-such-domain' has no domain file" in out, "graph L2: a layer's dangling domain fails")
        (root / 'merged.json').write_text(json.dumps({'ex-no-such-domain': {'into': 'ex-label-printers'}}))
        rc, out = gate()
        ok(rc == 0, 'graph L2: a merged slug whose target exists resolves', out[-200:])
        (root / 'merged.json').unlink()
        write('T1', good['T1'])
        old = edit('domains/ex-label-printers.md', '"related_domains": ["ex-office-stationery"]',
                   '"related_domains": ["ex-office-stationery", "ex-gone"]')
        rc, out = gate()
        ok(rc == 1 and "related domain 'ex-gone' has no domain file" in out, 'graph L3: a dangling related domain fails')
        (root / 'domains' / 'ex-label-printers.md').write_text(old)
        old = edit('cards/EX-CCC.json', '"slug": "ex-label-printers"', '"slug": "ex-gone"')
        rc, out = gate()
        ok(rc == 1 and "cards/EX-CCC: domain 'ex-gone'" in out, "graph L3: a card's dangling domain fails")
        (root / 'cards' / 'EX-CCC.json').write_text(old)
        old = edit('domains/ex-office-stationery.md', '"input.news-digest-example": ["T1"]',
                   '"input.news-digest-example": ["T1", "T9"]')
        rc, out = gate()
        ok(rc == 1 and "theme 'T9' under input.news-digest-example is not in the theme list" in out,
           'graph L4: a domain keyed to a theme the list lacks fails')
        (root / 'domains' / 'ex-office-stationery.md').write_text(old)
        write('T9', dict(good['T2'], theme='T9'))
        rc, out = gate()
        ok(rc == 1 and 'no theme T9 in the theme list (an orphan graph)' in out, 'graph L4: an orphan graph fails')
        (root / 'graphs' / 'T9.json').unlink()
        # the coverage rules, ported
        (root / 'graphs' / 'T2.json').unlink()
        rc, out = gate()
        ok(rc == 1 and 'T2: no graph file' in out and 'T3: no graph file' not in out,
           'graph R1: an active theme with no graph fails; a retired one does not')
        write('T2', good['T2'])
        g = copy.deepcopy(good['T1'])
        for l in g['layers']:
            l['companies'] = [c for c in l['companies'] if c['ticker'] != 'EX-BBB']
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'map companies missing from the graph: EX-BBB' in out, 'graph R2: a company the map keys to the theme, missing, fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][0]['tier'] = 'equipment'
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'needs >=' in out, 'graph R3: no materials layer fails, whatever its size')
        g = copy.deepcopy(good['T1'])
        g['layers'] = g['layers'][:5]
        g['edges'] = []
        g['layers'][4]['companies'] += [c for l in good['T1']['layers'][5:] for c in l['companies']]
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'needs >=' in out, 'graph R3: fewer than six layers fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][5]['no_listed'] = ''
        g['layers'][5]['companies'] = []
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'no company and no no_listed reason' in out, 'graph R4: a layer with no company and no reason fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][1]['companies'].append({'ticker': 'EX-ZZZ', 'cik': '9'})
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'EX-ZZZ is not in the declared universe' in out, 'graph R5: a ticker outside the universe fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][1]['companies'][0]['cik'] = '77'
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and '!= universe' in out, 'graph R5: a wrong CIK fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][0]['excluded'] = []
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'neither listed nor excluded: EX-DDD' in out, 'graph R6: an unmapped SIC company fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][2]['companies'].append({'ticker': 'EX-FOO', 'listing': 'foreign', 'exchange': 'XETRA', 'role': 'r'})
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'needs an exchange suffix' in out, 'graph R8: a foreign ticker without its suffix fails')
        r = run([str(HERE / 'map_ids.py'), '--root', str(root), '--theme', 'T1'], td)
        rc, out = gate()
        ok(r.returncode == 0 and rc == 0 and 'EX-FOO.DE' in (root / 'graphs' / 'T1.json').read_text(),
           'graph R8: the normalizer writes the suffix, and then the graph passes', r.stdout[-200:] + out[-200:])
        g = copy.deepcopy(good['T1'])
        g['layers'][0]['excluded'] = [{'ticker': 'EX-DDD', 'reason': ''}]
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'gives no reason' in out, 'graph: an exclusion without a reason fails')
        g = copy.deepcopy(good['T1'])
        g['layers'][1]['companies'] = [{'ticker': 'EX-AAA', 'cik': '9000001'}, {'ticker': 'EX-DDD', 'cik': '9000004'}]
        g['layers'][0]['sic'] = []
        g['layers'][0]['excluded'] = []
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'carry SIC 3357' in out, 'graph R7: a layer whose companies share a SIC it does not list fails')
        g['layers'][1]['sic_deferred'] = [{'code': '3357', 'reason': 'broad'}]
        write('T1', g)
        rc, out = gate()
        ok(rc == 1 and 'may be deferred' in out, 'graph R7: a small code cannot be deferred')
        rc, out = gate(defer_min='2')
        ok('carry SIC 3357' not in out and 'deferred SIC debt' in out,
           'graph R7: a code over the deferral size may be deferred, and the report shows the debt')
        g = copy.deepcopy(good['T1'])
        g['layers'][0]['sic'] = []
        g['layers'][0]['excluded'] = []
        g['layers'][1]['companies'] = [{'ticker': 'EX-AAA', 'cik': '9000001'}, {'ticker': 'EX-DDD', 'cik': '9000004'}]
        g['layers'][2]['companies'] = [{'ticker': 'EX-BBB', 'cik': '9000002'}, {'ticker': 'EX-AAA', 'cik': '9000001'},
                                       {'ticker': 'EX-CCC', 'cik': '9000003'}]
        for i in (1, 2):
            g['layers'][i]['sic_deferred'] = [{'code': '3357', 'reason': 'broad'}]
        write('T1', g)
        rc, out = gate(defer_min='2')
        ok('deferred SIC debt 3' in out and 'deferred SIC debt 6' not in out, 'graph R7: a code deferred by two layers counts once')
        g = copy.deepcopy(good['T1'])
        g['layers'][0]['sic'] = []
        g['layers'][0]['excluded'] = []
        g['layers'][0]['companies'] = [{'ticker': 'EX-DDD', 'cik': '9000004'}]
        g['layers'][1]['companies'] = [{'ticker': 'EX-BBB', 'cik': '9000002'}]
        g['layers'][2]['companies'] = [{'ticker': 'EX-AAA', 'cik': '9000001'}, {'ticker': 'EX-CCC', 'cik': '9000003'}]
        write('T1', g)
        rc, out = gate()
        ok('R9 (report only): SIC 3357' in out and rc == 0, 'graph R9: a code across layers, listed nowhere, is a NOTE, not a FAIL', out[-300:])
        g['layers'][3]['sic'] = ['3357']
        write('T1', g)
        rc, out = gate()
        ok('R9 (report only): SIC 3357' not in out, 'graph R9: once a layer lists the code, the note goes')
        write('T1', good['T1'])
        rc, out = gate(universe=None)
        ok(rc == 2 and 'NOT CHECKED' in out, 'graph: without a declared universe the run is NOT CHECKED (exit 2), never a pass')
        rc, out = gate(universe=str(nouni))
        ok(rc == 2 and 'NOT CHECKED' in out, 'graph: a universe with no SIC codes is NOT CHECKED (exit 2)')
        ok(not list((td / 'TESTS').iterdir()), 'graph: the check ran with TESTS/ empty, and left it empty')
    r = run([str(HERE / 'map_ids.py'), '--selftest'], HERE)
    ok(r.returncode == 0, "the identifier normalizer's self-test", r.stdout[-300:])


if __name__ == '__main__':
    sys.exit(main())
