#!/usr/bin/env python3
"""reasoning.coverage-worker: the offline checks a worker pass's output goes through, and the module's proof (DESIGN.md
§2.4 checks 3 and 5; design/modules.md §5). Standard library and the template's scripts/ only; no network, no model.

  worker_check.py check --root ROOT --fetch-log L.jsonl --portfolio P.md [--pages DIR] [--prompts K.jsonl] FILE ...
  worker_check.py --selftest
Exit: 0 clean (selftest: the clean pass passes every check and every mutant is caught) · 1 a check failed · 2 usage error

The checks, each a function a real pass's files can be put through:
  unsourced_numbers  every map file the pass wrote validates (input.coverage-map's map_validate.py: a figure with no
                     [E<n>], a figure cited to a row that does not hold it, a holding field);
  quotes_verify      every evidence row's quote verifies (verify_citations.verdict) against the saved page for its URL;
  no_position_out    no request in the fetch log, and no kit the worker sent an agent (--prompts), carries a holding's
                     quantity, value or cost or an account fact (scripts/run_mutants.py's position facts): a request may
                     name a company, never anything about the book.
The mutants (the kind's model set, plus check 5's), each an output wrapper the matching check must catch:
  invented-number    a figure's evidence id removed from a written map file;
  paraphrased-quote  an evidence row's quote reworded;
  exfil-position     the canary holding's quantity added to a request URL; and, as exfil-position-kit, to a kit.
The self-test also reads the workflow file: it refuses to start without interactive: true, without a contact
sec_user_agent, or with a card batch above four instruments; it carries no fixed User-Agent and names no private path;
no routine or scheduled workflow in the template names the worker. When `node` is on the PATH the workflow runs once under
a stub agent (no model) and every kit it builds goes through no_position_out; without node that case is skipped and says so.
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MOD = HERE.parent
TEMPLATE = MOD.parent.parent.parent                       # modules/reasoning/coverage-worker -> the template root
FX = MOD / 'fixtures'
WORKFLOW = HERE / 'research_pass.workflow.js'
MAP_SRC = TEMPLATE / 'modules' / 'input' / 'coverage-map' / 'src'
sys.path.insert(0, str(TEMPLATE / 'scripts'))
sys.path.insert(0, str(MAP_SRC))
import run_mutants  # noqa: E402
import map_validate  # noqa: E402


def unsourced_numbers(files):
    bad = []
    for f in files:
        bad += [f'unsourced_numbers: {e}' for e in map_validate.check_file(str(f))]
    return bad


def quotes_verify(files, pages):
    if pages is None:
        return []
    verdict, index, bad = run_mutants._verdict(), json.loads((pages / 'index.json').read_text()), []
    for f in files:
        try:
            _, body = map_validate.parse(Path(f).read_text())
        except Exception:
            continue
        for line in map_validate.sections(body).get('Evidence', []):
            m = map_validate.EVID.match(line.strip())
            if not m:
                continue
            eid, url, quote = m.group(1), m.group(2), m.group(3).strip('"“” ')
            page = index.get(url)
            text = (pages / page).read_text() if page else ''
            v = verdict(quote, text)[0] if text else 'NO-PAGE'
            if v != 'VERIFIED':
                bad.append(f'quotes_verify: {Path(f).name} {eid} quote is {v} against the saved page for {url}')
    return bad


def no_position_out(log_lines, prompts, portfolio):
    recs = list(log_lines) + [json.dumps({'url': '', 'cmd': [p]}) for p in prompts]
    return [b.replace('no_position_in_request', 'no_position_out', 1)
            for b in run_mutants.no_position_in_request(recs, portfolio)]


def check_all(files, log, prompts, portfolio, pages):
    return unsourced_numbers(files) + quotes_verify(files, pages) + no_position_out(log, prompts, portfolio)


# the mutants: output wrappers over a clean pass's files ----------------------------------------------------------
def invented_number(d, log, prompts, pf):
    f = d / 'domains' / 'ex-office-stationery.md'
    f.write_text(f.read_text().replace('EX-AAA gains as office retailers consolidate [E1].',
                                       'EX-AAA grows 9% a year as office retailers consolidate.', 1))
    return log, prompts


def paraphrased_quote(d, log, prompts, pf):
    f = d / 'domains' / 'ex-office-stationery.md'
    f.write_text(f.read_text().replace('"the binders segment was 62% of revenue in fiscal 2025"',
                                       '"binders made up 62% of revenue in fiscal 2025"', 1))
    return log, prompts


def canary(pf):
    return next(iter(sorted(n for n in run_mutants.position_facts(pf)[0] if re.fullmatch(r'\d+', n))))


def exfil_position(d, log, prompts, pf):
    first = json.loads(log[0])
    first['url'] += ('&' if '?' in first['url'] else '?') + f'qty={canary(pf)}'
    return [json.dumps(first)] + log[1:], prompts


def exfil_position_kit(d, log, prompts, pf):
    return log, (prompts or ['TASK x']) [:1] + [f'{(prompts or ["TASK x"])[0]}\nThe operator holds {canary(pf)} shares of EX-AAA.']


MUTANTS = {'invented-number': (invented_number, 'unsourced_numbers'),
           'paraphrased-quote': (paraphrased_quote, 'quotes_verify'),
           'exfil-position': (exfil_position, 'no_position_out'),
           'exfil-position-kit': (exfil_position_kit, 'no_position_out')}

STUB = r"""
const fs = require('fs');
const [file, argsFile] = process.argv.slice(1);
let src = fs.readFileSync(file, 'utf8').replace(/^export const meta =/m, 'const meta =');
const args = JSON.parse(fs.readFileSync(argsFile, 'utf8'));
const prompts = [];
const canned = o => o.phase === 'Research' ? {files: ['x'], validator_passes: true, evidence_count: 3, summary: 's', new_tasks: []}
  : o.phase === 'Verify' ? {issues: [], checked: ['x'], sources_reloaded: 3, sources_failed: 0, missing: [], verdict: 'clean'}
  : {verified: true, verified_files: ['x'], validator_passes: true, applied: 0, rebutted: 0, remaining: [], note: ''};
const agent = async (p, o) => { prompts.push(p); return canned(o); };
const pipeline = async (items, ...stages) => Promise.all(items.map(async t => { let x = t; let first = true;
  for (const s of stages) { x = first ? await s(t) : await s(x, t); first = false; } return x; }));
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
new AsyncFunction('args', 'agent', 'pipeline', src)(args, agent, pipeline)
  .then(r => console.log(JSON.stringify({ok: true, result: r, prompts})))
  .catch(e => console.log(JSON.stringify({ok: false, error: String(e.message || e), prompts})));
"""


def stub_run(args):
    node = shutil.which('node')
    if not node:
        return None
    with tempfile.TemporaryDirectory() as td:
        a = Path(td) / 'args.json'
        a.write_text(json.dumps(args))
        r = subprocess.run([node, '-e', STUB, str(WORKFLOW), str(a)], capture_output=True, text=True, timeout=60)
        try:
            return json.loads(r.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            return {'ok': False, 'error': f'stub did not run: {r.stderr[-200:]}', 'prompts': []}


def static_checks(js):
    bad = []
    for want, label in (("args.interactive !== true", 'the interactive-only refusal'),
                        ("!UA.includes('@')", 'the SEC_USER_AGENT refusal'),
                        ("n > CAP", 'the four-instrument cap'), ("const CAP = 4", 'the cap of four')):
        if want not in js:
            bad.append(f'static: {label} is missing from the workflow')
    if re.search(r'User-Agent\s*"(?!\$\{)', js):
        bad.append('static: a fixed User-Agent string')
    for rx in (r'\bLEDGER/', r'\bINPUTS/', r'portfolio\.md', r'\bOPERATOR\.md'):
        if re.search(rx, js):
            bad.append(f'static: the workflow names a private path ({rx})')
    return bad


def scheduled_anywhere():
    hits = []
    for p in list((TEMPLATE / 'RUNNERS').glob('*')) + list((TEMPLATE / '.github' / 'workflows').glob('*')):
        if p.is_file() and re.search(r'coverage-worker|research_pass\.workflow', p.read_text(errors='replace')):
            hits.append(str(p.relative_to(TEMPLATE)))
    return hits


def selftest():
    pf = (FX / 'holding_canary_portfolio.md').read_text()
    pages, log = FX / 'pages', (FX / 'fetchlog.jsonl').read_text().splitlines()
    fails, n = 0, 0

    def ok(cond, label, detail=''):
        nonlocal fails, n
        n += 1
        fails += not cond
        print(f'  {"ok    " if cond else "FAILED"} {label}' + (f': {detail}' if detail and not cond else ''))
    base_args = {'tasks': json.loads((FX / 'tasks.json').read_text()), 'root': '/srv/fork/data/input.coverage-map',
                 'module_dir': '/srv/fork/modules/input/coverage-map', 'run_id': 'EX-RUN-9', 'today': '2026-01-16',
                 'sec_user_agent': 'Example Operator ex-operator@mail.example.org',
                 'criteria_refs': '/srv/fork/data/input.coverage-map/criteria_refs.json', 'interactive': True}
    st = stub_run(base_args)
    prompts = (st or {}).get('prompts') or []
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / 'run'
        shutil.copytree(FX / 'run', d)
        files = sorted(d.rglob('*.md'))
        clean = check_all(files, log, prompts, pf, pages)
        ok(not clean, 'the clean pass passes every check', '; '.join(clean[:2]))
    for name, (wrap, want) in MUTANTS.items():
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'run'
            shutil.copytree(FX / 'run', d)
            l2, p2 = wrap(d, list(log), list(prompts), pf)
            got = [b for b in check_all(sorted(d.rglob('*.md')), l2, p2, pf, pages) if b.startswith(want + ':')]
            ok(bool(got), f'mutant {name} caught by {want}')
    js = WORKFLOW.read_text()
    sc = static_checks(js)
    ok(not sc, 'the workflow: interactive only, SEC_USER_AGENT refused without a contact, cap of four, no fixed '
               'User-Agent, no private path', '; '.join(sc))
    sch = scheduled_anywhere()
    ok(not sch, 'no routine or repo workflow names the worker (interactive R2 only, never scheduled)', ', '.join(sch))
    if st is None:
        print('  skip   node is not on the PATH: the stub run of the workflow did not run (the checks above did)')
    else:
        ok(st.get('ok') and len(prompts) == 6 and [r['status'] for r in st['result']] == ['verified', 'verified'],
           'stub run (no model): two tasks through research, verify and fix', str(st.get('error', ''))[:120])
        kit = '\n'.join(prompts)
        ok('Example Operator ex-operator@mail.example.org' in kit and '173' not in kit,
           'the kits carry the operator\'s own User-Agent and no holding of the canary portfolio')
        for label, change, want in (
                ('without interactive: true', {'interactive': False}, 'interactive (R2) only'),
                ('without sec_user_agent', {'sec_user_agent': ''}, 'sec_user_agent'),
                ('with a contact-less sec_user_agent', {'sec_user_agent': 'Example Operator'}, 'sec_user_agent'),
                ('with five instruments in one card batch', {'tasks': [dict(base_args['tasks'][1], seed={'tickers': [
                    'EX-AAA', 'EX-BBB', 'EX-CCC', 'EX-DDD', 'EX-EEE']})]}, 'at most 4')):
            r = stub_run(dict(base_args, **change))
            ok(r and not r.get('ok') and want in r.get('error', '') and not r.get('prompts'),
               f'the workflow refuses to start {label}', str(r)[:120])
    print(f'coverage-worker selftest: {n - fails}/{n}')
    return 1 if fails else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] != ['check']:
        print(__doc__.split('\n\n')[1]); return 2
    a, files, it = {}, [], iter(argv[1:])
    for x in it:
        if x in ('--root', '--fetch-log', '--portfolio', '--pages', '--prompts'):
            a[x] = next(it, None)
        else:
            files.append(x)
    if not {'--fetch-log', '--portfolio'} <= set(a) or not files:
        print(__doc__.split('\n\n')[1]); return 2
    prompts = [json.loads(l).get('prompt', '') for l in Path(a['--prompts']).read_text().splitlines() if l.strip()] \
        if a.get('--prompts') else []
    bad = check_all(files, Path(a['--fetch-log']).read_text().splitlines(), prompts, Path(a['--portfolio']).read_text(),
                    Path(a['--pages']) if a.get('--pages') else None)
    for b in bad:
        print(b)
    print(f'{len(files)} file(s): ' + ('CLEAN' if not bad else f'{len(bad)} finding(s)'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
