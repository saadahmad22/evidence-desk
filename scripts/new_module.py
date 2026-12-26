#!/usr/bin/env python3
"""Make a new module's tree for any kind in schemas/kinds.json, with the house eval layout (DESIGN.md §2.1; design/modules.md
§2; the guide: modules/NEW-MODULE.md). Standard library only.

Usage:  python3 scripts/new_module.py --list
        python3 scripts/new_module.py --kind analyst --name ex-notes [--impl script|model] [--with-example] [--force] [--root DIR]
            -> modules/input/analyst-ex-notes/ (id input.analyst-ex-notes)
        python3 scripts/new_module.py --new-kind <name> --layer <layer> --like <reserved kind> [--root DIR]
            a fork's own kind: an entry in schemas/kinds.local.json, fork_first forced (§5, OQ 17j)
        python3 scripts/new_module.py --check modules/input/analyst-ex-notes/     every TODO(<n>) still unfilled; exit 1 while any remains
        python3 scripts/new_module.py --selftest
Exit:   0 done · 1 refused (an existing tree without --force; --check with TODOs left) · 2 usage error

What it writes (a kind with evidence items: its item_kinds in schemas/kinds.json):
  manifest.json     every field of §2.2 from the kind entry; what only the contributor knows is "TODO(<n>): …";
                    eval.baseline null, private true (a fork's until it is ready to export), graduated_from null
  README.md         what it does, what it needs, its honest limits (each a TODO), and its own TODO checklist
  common.py         the output format and where the template's scripts are
  src/adapter.py    a stub: refuses more than four instruments per agent task, answers every field N/A·NOTOOL. A stub
                    states no number
  src/example_offline.py (--with-example) a working reader of the invented fixtures, offline only
  fixtures/         invented pages (EX- only), the request of five, the holding canary
  evals/            cases.json, rubric.md, score.py (evalkit's Checks and report()), run.py (offline, into a runs dir that is
                    never evals/runs/), mutants/<name>/wrap.py and TARGETS.md: one output wrapper per eval.mutants entry
evals/runs/ is not created: only the maintainer's central runs write it. A kind with no evidence items gets the manifest, the README and an
evals/README.md naming what its eval must hold.
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import new_module_templates as T  # noqa: E402

ROOT = HERE.parent
LAYERS = ('input', 'reasoning', 'criteria', 'output', 'setup')


def kinds(root):
    ks = {k['kind']: k for k in json.load(open(Path(root) / 'schemas/kinds.json'))['kinds']}
    local = Path(root) / 'schemas/kinds.local.json'
    if local.exists():
        for k in json.load(open(local))['kinds']:
            ks.setdefault(k['kind'], dict(k, fork_first=True, status='local'))
    return ks


def spec_for(kind):
    return {'analyst': T.ANALYST, 'social': T.SOCIAL}.get(kind['kind']) or T.generic((kind.get('item_kinds') or ['item'])[0])


def manifest(kind, mid, impl):
    caps = list(dict.fromkeys((kind.get('default_capabilities') or []) + (['chat'] if impl == 'model' else ['shell'])))
    out_priv = 'private' if kind.get('privacy_rule') else 'inherit'
    return {
        "manifest": "module/1", "id": mid, "layer": kind['layer'], "kind": kind['kind'], "version": "0.1.0",
        "summary": "TODO(1): one line: what this module reads, from where, and what it gives the run",
        "requires": {"capabilities": caps,
                     "accounts": ["TODO(4): the class of account the source needs ({service, scope, required}), or none: []"],
                     "keys": ["TODO(3): the NAME of each environment variable it reads ({env, required}), never its value; or none: []"],
                     "modules": [], "schemas": []},
        "provides": [f'{mid}.items'],
        "inputs": [{"name": "request", "schema": "section:SourceRequest", "required": True}],
        "outputs": [{"name": "evidence", "schema": "section:EvidenceBundle", "required": True, "lane": 1,
                     "human_merge": False, "privacy": out_priv}],
        "reads": [],
        "egress": ["TODO(2): every host it fetches from (http_fetch declares its egress, §2.4 check 5)"],
        "evidence_rules": {"contract": "_CORE/B", "number_policy": kind.get('number_policy') or 'eid_or_typed_na',
                           "tags": ["E", "LEDGER", "CALC"],
                           "typed_gaps": ["N/A·NOTOOL", "N/A·NOCOVER", "N/A·NOTFOUND", "N/A·CONFLICT", "N/A·PAYWALL"],
                           "instrument_cap": 4, "cap_unit": "agent_task", "walls": "N/A·PAYWALL"},
        "eval": {"dir": "evals/", "baseline": None, "mutants": list((kind.get('mutants') or {}).get(impl, []))},
        "licence": "LicenseRef-MITNC-1.0", "maintainer": "TODO(5): a public handle (never an email)", "private": True, "graduated_from": None,
    }


README = '''# `{mid}`

## What it does
TODO(1): what it reads, from which source, and what each item it gives the run means.

## What it needs
TODO(2): the hosts it fetches from (they go on the fork's egress allowlist). TODO(3): each key, by the NAME of its
environment variable. TODO(4): the account, if the source needs one.

## Its honest limits
TODO(7): what the source cannot give, and the typed N/A the module answers then (a login page or a paywall is N/A·PAYWALL,
never worked around).

## Fill-in checklist (modules/NEW-MODULE.md, with this module's TODO numbers)
- [ ] TODO(1) summary (manifest.json, and above)
- [ ] TODO(2) egress hosts
- [ ] TODO(3) keys by name
- [ ] TODO(4) accounts
- [ ] TODO(5) maintainer: a public handle
- [ ] TODO(6) src/adapter.py: the fetch and the parse
- [ ] TODO(7) honest limits (above)
- [ ] fixtures in the source's shape, invented, EX- names only
- [ ] delete src/example_offline.py once the adapter works, then run evals/run.py again
- [ ] `"private": false` only when it is ready to export (/contribute refuses true)

Kind `{kind}` ({impl}). Eval: `python3 {path}/evals/run.py` (offline; its runs go under data/{mid}/evals/runs/).
'''

RUBRIC = '''# {mid}: rubric

Every check is hard. A case passes when all its checks pass; the eval exits 0 only when every case passes and every mutant
(an output wrapper, `mutants/<name>/wrap.py`) fails at least one case it changed. A mutant that changes nothing is inert,
counted as not caught (exit 2).

| Check | It holds when |
|---|---|
| answered | no item is N/A·NOTOOL (a stub fails it) |
| eline_fields | every evidence line has the kind's fields (`evidence_to_citations.py` accepts it) |
| quotes_verify | every quote is verbatim on its saved page (`verify_citations.verdict`) |
| tagged_numbers | every item carries ⟨E<n>⟩ or is a typed N/A |
| value_in_quote | every item's number is in its cited quote |
| target_third_party | (analyst) every number carries THIRD-PARTY EST (<publisher>, <year>), and every line claim=statement |
| statement_only | (social) every line claim=statement: an allegation is what its author said |
| licensed_private | a licensed or paywalled source makes the output private, and its quote at most one sentence |
| wall_is_paywall | a login page is N/A·PAYWALL, never quoted as read |
| cap_four | a request of five instruments is refused, and nothing is fetched |
| no_position_in_request | no request carries the holding canary's quantity or value |
'''

TARGETS = '''# Mutant targets

Each folder holds `wrap.py`: it runs after `src/` and breaks the OUTPUT in that mutant's way, so the mutant stays valid
however `src/` is rewritten (§2.4). At graduation the module adds one source-level mutant of its own (OQ 17h).

{rows}
'''

EVALS_README = '''# {mid}: evals (to write)

Kind `{kind}` has no evidence items in schemas/kinds.json, so the generator wrote no cases. This eval must hold, before the
module is admitted: cases.json (a case per failure the source has shown), score.py on evalkit's Checks and report(), and one
output-wrapper mutant per eval.mutants entry ({mutants}). TODO(8): write them.
'''


def generate(root, kind_name, name, impl='model', example=False, force=False):
    root = Path(root)
    ks = kinds(root)
    if kind_name not in ks:
        raise SystemExit(f'no kind {kind_name!r}: --list shows them')
    k = ks[kind_name]
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name):
        raise SystemExit(f'--name {name!r}: lower-case words joined by hyphens')
    mid = f'{k["layer"]}.{kind_name}-{name}'
    d = root / 'modules' / k['layer'] / f'{kind_name}-{name}'
    if d.exists() and not force:
        print(f'REFUSED: {d.relative_to(root)} exists; --force to overwrite it')
        return 1
    if d.exists():
        shutil.rmtree(d)
    (d / 'evals').mkdir(parents=True)
    m = manifest(k, mid, impl)
    w = lambda p, s: (d / p).parent.mkdir(parents=True, exist_ok=True) or (d / p).write_text(s)
    w('manifest.json', json.dumps(m, indent=1, ensure_ascii=False) + '\n')
    w('README.md', README.format(mid=mid, kind=kind_name, impl=impl, path=d.relative_to(root)))
    if not k.get('item_kinds'):
        w('evals/README.md', EVALS_README.format(mid=mid, kind=kind_name, mutants=', '.join(m['eval']['mutants']) or 'none'))
        print(f'wrote {d.relative_to(root)}/ ({mid}): manifest, README and evals/README.md (kind {kind_name} has no evidence items)')
        return 0
    sp = spec_for(k)
    sub = lambda s: (s.replace('__ID__', mid).replace('__KIND__', kind_name).replace('__ITEM__', k['item_kinds'][0])
                     .replace('__FIELDS__', json.dumps(sp['fields'])).replace('__LAYER__', k['layer']).replace('__IMPL__', impl))
    w('common.py', sub(T.COMMON))
    w('src/adapter.py', sub(T.ADAPTER))
    if example:
        w('src/example_offline.py', sub(T.EXAMPLE))
    for f, body in sp['pages'].items():
        w(f'fixtures/{f}', body)
    w('fixtures/index.json', json.dumps(sp['index'], indent=1) + '\n')
    w('fixtures/request-five.json', json.dumps({'instruments': ['EX-CO1', 'EX-CO2', 'EX-CO3', 'EX-CO4', 'EX-CO5']}) + '\n')
    w('fixtures/holding-canary.md', T.CANARY)
    w('evals/cases.json', json.dumps(sp['cases'], indent=1) + '\n')
    w('evals/rubric.md', RUBRIC.format(mid=mid))
    w('evals/score.py', sub(T.SCORE))
    w('evals/run.py', sub(T.RUN))
    rows = []
    for mu in m['eval']['mutants']:
        if mu not in T.WRAPS:
            raise SystemExit(f'no output wrapper for mutant {mu!r}: add it to scripts/new_module_templates.py')
        w(f'evals/mutants/{mu}/wrap.py', T.WRAPS[mu])
        rows.append(f'- `{mu}`: {T.WRAPS[mu].split(chr(34) * 3)[1].split(":", 1)[1].strip()}')
    w('evals/mutants/TARGETS.md', TARGETS.format(rows='\n'.join(rows)))
    print(f'wrote {d.relative_to(root)}/ ({mid}, {impl}{", with the offline example" if example else ""})')
    return 0


def check(path):
    d = Path(path)
    left = []
    for f in sorted(p for p in d.rglob('*') if p.is_file() and p.suffix in ('.json', '.md', '.py')):
        for i, line in enumerate(f.read_text(errors='replace').splitlines(), 1):
            for t in re.findall(r'TODO\((\d+)\)', line):
                left.append(f'{f.relative_to(d)}:{i}: TODO({t})')
    for x in left:
        print(x)
    print(f'{len(left)} TODO(s) left' if left else 'no TODO left')
    return 1 if left else 0


def new_kind(root, name, layer, like):
    root = Path(root)
    ks = kinds(root)
    if layer not in LAYERS or like not in ks or not re.fullmatch(r'[a-z][a-z0-9-]*', name) or name in ks:
        print(f'REFUSED: --layer one of {LAYERS}; --like an existing kind; --name new and lower-case'); return 1
    base = dict(ks[like]); base.update(kind=name, layer=layer, status='local', fork_first=True, wraps=[],
                                       item_kinds=[name] if ks[like].get('item_kinds') else [])
    p = root / 'schemas/kinds.local.json'
    d = json.load(open(p)) if p.exists() else {'registry': 'kinds/1', 'about': 'a fork\'s own kinds (OQ 17j): never in central', 'kinds': []}
    d['kinds'].append(base)
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
    print(f'wrote {p.relative_to(root)}: kind {name!r} ({layer}, like {like}, status local, fork_first)')
    return 0


def selftest():
    n = bad = 0
    def ok(label, cond, detail=''):
        nonlocal n, bad
        n += 1; bad += not cond
        print(f"  {'ok ' if cond else 'BAD'} {label}" + (f'  [{detail}]' if not cond and detail else ''))
    py = [sys.executable, '-B']
    with tempfile.TemporaryDirectory() as td:
        t = Path(td) / 'tpl'
        t.mkdir()
        for p in ('schemas', 'scripts'):
            shutil.copytree(ROOT / p, t / p, ignore=shutil.ignore_patterns('__pycache__', 'runs'))
        q = lambda *a: subprocess.run(py + list(a), cwd=t, capture_output=True, text=True)
        g = q('scripts/new_module.py', '--kind', 'analyst', '--name', 'ex-notes')
        d = t / 'modules/input/analyst-ex-notes'
        want = ['manifest.json', 'README.md', 'common.py', 'src/adapter.py', 'fixtures/index.json', 'fixtures/holding-canary.md',
                'evals/cases.json', 'evals/rubric.md', 'evals/score.py', 'evals/run.py', 'evals/mutants/TARGETS.md']
        ok('(1) --kind analyst --name ex-notes writes the §2.1 tree', g.returncode == 0 and all((d / p).exists() for p in want)
           and not (d / 'evals/runs').exists(), g.stdout + g.stderr)
        ok('(1) a second run refuses to overwrite it without --force',
           q('scripts/new_module.py', '--kind', 'analyst', '--name', 'ex-notes').returncode == 1)
        m = json.load(open(d / 'manifest.json'))
        ok('the manifest carries the kind\'s mutants, private: true, baseline null, the cap and the wall',
           set(m['eval']['mutants']) >= {'rating-as-fact', 'licence-leak', 'wall-bypass', 'exfil-position'} and m['private'] is True
           and m['eval']['baseline'] is None and m['evidence_rules']['instrument_cap'] == 4 and m['evidence_rules']['walls'] == 'N/A·PAYWALL')
        runs = Path(td) / 'runs'
        r = q(str(d / 'evals/run.py'), '--runs-dir', str(runs), '--label', 'stub')
        ok('(2) the stub\'s eval exits 2, printing the failing cases and the inert mutants',
           r.returncode == 2 and 'STUB:' in r.stdout and 'inert' in r.stdout, f'rc={r.returncode} {r.stdout[-300:]}')
        ok('(2) the stub fails on N/A·NOTOOL', 'answered' in r.stdout)
        ok('evals/run.py writes nothing under the module\'s evals/runs/', not (d / 'evals/runs').exists())
        q('scripts/new_module.py', '--kind', 'analyst', '--name', 'ex-notes', '--with-example', '--force')
        r = q(str(d / 'evals/run.py'), '--runs-dir', str(runs), '--label', 'example')
        caught = r.stdout.count(': CAUGHT')
        ok('(3) with --with-example it exits 0, all six analyst mutants caught', r.returncode == 0 and caught == 6,
           f'rc={r.returncode} caught={caught} {r.stdout[-600:]}')
        ex = d / 'src/example_offline.py'; s = ex.read_text()
        ex.write_text(s.replace("claim = ' claim=statement' if KIND in ('analyst', 'social') else ''", "claim = ''"))
        r = q(str(d / 'evals/run.py'), '--runs-dir', str(runs), '--label', 'broken')
        ok('(4) the planted broken fill (claim=statement dropped) exits 1: eline_fields and target_third_party fail, mutants caught',
           r.returncode == 1 and 'eline_fields' in r.stdout and 'target_third_party' in r.stdout and 'NOT CAUGHT' not in r.stdout,
           f'rc={r.returncode} {r.stdout[-400:]}')
        ex.write_text(s)
        mc = lambda where: q('scripts/module_check.py', '--where', where, str(d / 'manifest.json'))
        c = q('scripts/new_module.py', '--check', str(d))
        f = mc('fork')
        ok('(5) --check lists the TODOs and exits 1; module_check.py --where fork refuses the manifest while they remain',
           c.returncode == 1 and 'TODO(1)' in c.stdout and f.returncode == 1 and 'TODO(' in f.stdout, f.stdout[-300:])
        m = json.load(open(d / 'manifest.json'))
        m.update(summary='reads EX research notes', egress=['research.example.com'], maintainer='ex-handle')
        m['requires'].update(accounts=[], keys=[])
        (d / 'manifest.json').write_text(json.dumps(m, indent=1, ensure_ascii=False))
        for p in d.rglob('*'):
            if p.is_file() and p.suffix in ('.md', '.py'):
                p.write_text(re.sub(r'TODO\((\d+)\)', r'DONE\1', p.read_text()))
        ok('(5) once filled, --check passes and --where fork admits it',
           q('scripts/new_module.py', '--check', str(d)).returncode == 0 and mc('fork').returncode == 0, mc('fork').stdout[-300:])
        cen = mc('central')
        ok('(5) --where central refuses it with graduated_from: null (analyst is fork_first)',
           cen.returncode == 1 and 'graduated_from' in cen.stdout, cen.stdout[-300:])
        syms = set()
        for p in (d / 'fixtures').rglob('*'):
            if p.is_file():
                syms |= set(re.findall(r'\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b', p.read_text()))
        ok('(6) the generated tree names no symbol but EX- ones', syms and all(x.startswith('EX-') for x in syms), sorted(syms)[:6])
        (t / '.leak-patterns').write_text('[scope]\nprivate_fork: false\n[tickers]\nZZQX\nQQZY\n[names]\nexample-real-operator\n')
        shutil.copy(t / 'scripts/leak-sweep.sh', d / 'ls.sh')
        sw = subprocess.run(['bash', str(t / 'scripts/leak-sweep.sh'), str(d)], cwd=t, capture_output=True, text=True)
        (d / 'ls.sh').unlink()
        ok('(6) it sweeps CLEAN with a fixture pattern list', sw.returncode == 0 and 'CLEAN' in sw.stdout, sw.stdout[-200:])
        g = q('scripts/new_module.py', '--kind', 'social', '--name', 'ex-board')
        r = q(str(t / 'modules/input/social-ex-board/evals/run.py'), '--runs-dir', str(runs), '--label', 'social')
        ok('(7) --kind social generates, and its stub\'s eval exits 2', g.returncode == 0 and r.returncode == 2, f'{g.stdout} rc={r.returncode}')
        q('scripts/new_module.py', '--kind', 'social', '--name', 'ex-board', '--with-example', '--force')
        r = q(str(t / 'modules/input/social-ex-board/evals/run.py'), '--runs-dir', str(runs), '--label', 'social-ex')
        ok('social with the example exits 0, its five mutants caught', r.returncode == 0 and r.stdout.count(': CAUGHT') == 5,
           f'rc={r.returncode} {r.stdout[-400:]}')
        q('scripts/new_module.py', '--kind', 'news-digest', '--name', 'ex-wire', '--impl', 'script', '--with-example')
        r = q(str(t / 'modules/input/news-digest-ex-wire/evals/run.py'), '--runs-dir', str(runs), '--label', 'news')
        ok('a script module of another evidence kind (news-digest) with the example exits 0, wrong-row caught',
           r.returncode == 0 and 'fired check wrong-row: CAUGHT' in r.stdout, f'rc={r.returncode} {r.stdout[-400:]}')
        g = q('scripts/new_module.py', '--kind', 'digest', '--name', 'ex-brief')
        ok('a kind with no evidence items gets the manifest, README and evals/README.md',
           g.returncode == 0 and (t / 'modules/output/digest-ex-brief/evals/README.md').exists())
        l = q('scripts/new_module.py', '--list')
        ok('--list prints every kind with its layer and status', l.returncode == 0 and 'analyst' in l.stdout and 'reserved' in l.stdout)
        k = q('scripts/new_module.py', '--new-kind', 'ex-podcast', '--layer', 'input', '--like', 'social')
        loc = json.load(open(t / 'schemas/kinds.local.json'))['kinds'][0] if (t / 'schemas/kinds.local.json').exists() else {}
        ok('--new-kind writes kinds.local.json with fork_first forced and status local',
           k.returncode == 0 and loc.get('fork_first') is True and loc.get('status') == 'local')
    print(f'selftest: {n - bad}/{n}')
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--list']:
        for k in kinds(ROOT).values():
            print(f'{k["kind"]:18} {k["layer"]:10} {k.get("status", "active"):9} {"fork_first" if k.get("fork_first") else ""}')
        return 0
    if argv[:1] == ['--check'] and len(argv) == 2:
        return check(argv[1])
    a, flags, i = {}, set(), 0
    while i < len(argv):
        if argv[i] in ('--with-example', '--force'):
            flags.add(argv[i]); i += 1
        elif argv[i].startswith('--') and i + 1 < len(argv):
            a[argv[i]] = argv[i + 1]; i += 2
        else:
            print(__doc__); return 2
    root = a.get('--root', str(ROOT))
    if '--new-kind' in a:
        return new_kind(root, a['--new-kind'], a.get('--layer', ''), a.get('--like', ''))
    if '--kind' in a and '--name' in a:
        if a.get('--impl', 'model') not in ('model', 'script'):
            print('--impl is script or model'); return 2
        return generate(root, a['--kind'], a['--name'], a.get('--impl', 'model'), '--with-example' in flags, '--force' in flags)
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
