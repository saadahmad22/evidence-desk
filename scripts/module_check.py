#!/usr/bin/env python3
"""Admission check for one module's manifest (DESIGN.md §2.2, §2.4; design/modules.md §3-§5). Standard library only.

Usage:  python3 scripts/module_check.py [--where central|fork] [--sources INPUTS/sources.md] [--proof] modules/<layer>/<id>/manifest.json ...
        python3 scripts/module_check.py [--tickers company_tickers.json] tradebooks/<id>/   a tradebook (OQ 6a); --tickers: SEC's
          company_tickers.json, whose tickers and issuer names are then refused in any case (T2)
        python3 scripts/module_check.py --catalogue [criteria/sets]   the two-edition rule on central's catalogue (row 5d)
        python3 scripts/module_check.py --selftest
Exit:   0 every manifest admitted · 1 any refused (each refusal printed, with the check that refused it) · 2 usage error

What it checks (the numbers are §2.4's):
  (1) the manifest validates against schemas/manifest.schema.json (this file implements the keywords that schema uses);
      the id's prefix equals its layer; the kind is in schemas/kinds.json (in a fork, also schemas/kinds.local.json) and
      belongs to that layer; every capability is in schemas/capabilities.json; `private: true` is refused in central;
      a module of a kind missing from the registry, or a new module of a `fork_first` kind (not one of its `wraps`), is
      refused in central without `graduated_from`; every requires.schemas entry has its file in schemas/; every
      input/output `schema` is a listed v1 schema (`<Name>/<n>`) or a §2.3 section label; a Lane 2 output needs
      `human_merge: true` (a setup module's `bootstrap: operator_push` output excepted); a criteria set is required at
      an exact version; a criteria module carries its `criteria` block with `status: active`
      (`held` only for a set under criteria/pending/, refused in criteria/sets/), and no B7 or B11 value names an issuer
      (`no_named_entity`, DESIGN.md §3.6). In central the licence is LicenseRef-MITNC-1.0 and no other.
  (3) eval.mutants holds at least the kind's mutant set for its implementation (`chat` among its capabilities: model;
      otherwise script; a notifier: its role).
  (4) evidence_rules.tags is a subset of E, LEDGER, CALC: a fourth namespace (⟨model⟩, ⟨DRAFT⟩) is refused.
  (5) a module holding http_fetch, browser or second_model declares its egress hosts, and a script in its folder that
      reaches the network needs one of them with a host; one that also reads a private path (a glob that can match one, in
      any case of letters) carries the `exfil-position` mutant and, in a fork, every egress host is on the egress allowlist
      of --sources (by default INPUTS/sources.md); a notifier that reads a private path and declares any egress host is
      refused.
  (2) with --proof: the proof matches the kind (`proof.kind`, default skill-eval when eval.baseline is set):
      skill-eval  the run named in eval.baseline (under eval.dir, resolved from the manifest's folder) holds an arm for
                  every eval.mutants entry, and `python3 score.py <that run>` exits 0, re-scored now: never the newest
                  run by name, never a stored result. A baseline of null is refused in central (the maintainer sets it at merge);
      selftest    `proof.cmd`, run from the template root, exits 0; it runs a script of this module's (in its folder, its
                  wraps or its eval folder, or named by its README.md);
      ab-test     `proof.record` exists and its Verdict line records a win (`**Verdict:** … ships` or `WON`, not denied);
      covered-by  `proof.module` names another manifest in the tree, not itself only covered-by (an agent or template,
                  proved by what uses it);
      incumbent   (PROPOSED, OQ 10d (a)) a research-workflow or digest whose wrapped files exist and which no TESTS/AB_*.md
                  record names: a prompt that predates the ab-test rule is the incumbent its first A/B runs against.
  (T1)-(T6) a tradebook (no manifest, no kind; DESIGN.md §2.2's six refusals): its lenses in catalog/INDEX.md; no instrument
      named; the ticket rules require all six parts of the investment case and nothing turns the case off; no field or text
      sets aside a verdict, a set's B6 or a constraint; sizing reads only § Constraints and the allocation rules; each
      reading entry is {title, author, link, edition, informs} and nothing else (a reference, never copied text).
  (5d) --catalogue: central holds a set in two versions at most (DESIGN.md §3.3, row 5d (ii)); a third edition takes the
      oldest out, so a set held at three is refused until the oldest is removed (and recorded in catalog/removed.json, which
      evaluate.py reads for a fork still pinned to it, 5d (iii)). A version removed must not still be on disk.
Any string value holding `TODO(` (a generated field not yet filled) is refused, in central and in a fork (check 1, step 2c).
"""
import fnmatch, json, os, posixpath, re, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent      # the template root: schemas/ sits beside scripts/
SECTIONS = {'SourceRequest', 'EvidenceBundle', 'ResearchPlan', 'ResearchResult', 'OutputBundle', 'RunReport',
            'LedgerPatch', 'Ticket', 'Digest', 'Notification', 'SetupAnswers'}          # §2.3's section: labels
# §4.1's private paths: leak-sweep.sh's DATA_RE, plus the NEW ones (data/, modules.lock.json, RUNNERS/notify.json)
PRIVATE_RE = re.compile(r'^(INPUTS/(portfolio|standard|sources)\.md|INPUTS/prices\.csv|LEDGER/[^/]+\.md|OPERATOR\.md|TESTS/RUN_[^/]+\.md|'
                        r'DIGEST/20[^/]+\.md|REFERENCE/(lookthrough|standard_research|discovery)_[^/]+\.md|'
                        r'RUNNERS/(routines|notify)\.json|\.leak-patterns|modules\.lock\.json|data/.*)$')
INCUMBENT_KINDS = {'research-workflow', 'digest'}   # proof incumbent (proposed, OQ 10d (a))
PRIVATE_DIRS = ('INPUTS/', 'LEDGER/', 'TESTS/', 'DIGEST/', 'REFERENCE/', 'RUNNERS/', 'data/')
# one of each private shape, for a glob to be tried against: a pattern that can match one of these reads private data
PRIVATE_SAMPLES = ('INPUTS/portfolio.md', 'INPUTS/standard.md', 'INPUTS/sources.md', 'INPUTS/prices.csv', 'LEDGER/trades.md',
                   'OPERATOR.md', 'TESTS/RUN_S-2099-01-01.md', 'DIGEST/2099-01-01.md', 'REFERENCE/lookthrough_x.md',
                   'REFERENCE/standard_research_x.md', 'REFERENCE/discovery_x.md', 'RUNNERS/routines.json', 'RUNNERS/notify.json',
                   '.leak-patterns', 'modules.lock.json', 'data/x/y.json')
LICENCE = 'LicenseRef-MITNC-1.0'            # inbound = outbound (CONTRIBUTING.md)
# code that reaches the network, and the files it is looked for in
SCRIPT_SUFFIXES = ('.py', '.js', '.mjs', '.cjs', '.ts', '.sh', '.bash', '.rb')
NETWORK_PY = re.compile(r'\burlopen\b|\burlretrieve\b|\burllib\.request\b|\bfrom\s+urllib\s+import\s+[^\n]*\brequest\b|'
                        r'\bhttp\.client\b|\bsocket\.(socket|create_connection)\b|\brequests\.(get|post|put|patch|request|Session)\b|'
                        r'^\s*(import|from)\s+(requests|httpx|aiohttp|ftplib|smtplib)\b|\[\s*[\'"](curl|wget)[\'"]\s*,|'
                        r'\b(system|popen|run|check_output|check_call|call|Popen)\(\s*f?[\'"](curl|wget)\s', re.M)
NETWORK_SH = re.compile(r'(^|[;&|`]|\$\()\s*(curl|wget)\s', re.M)
NETWORK_JS = re.compile(r'\bfetch\s*\(|\bXMLHttpRequest\b|[\'"](node:)?(https?|net)[\'"]')
# the one heading whose hosts are allowed: not a list of hosts taken off it
ALLOW_HEADING = re.compile(r'^#+\s*(§\s*)?egress allowlist\b(?!.*\b(removed|former|retired|denied|blocked|off|not)\b)', re.I)


# ------------------------------------------------------------------ a JSON Schema subset, the keywords our schemas use
def validate(x, s, path='$'):
    errs = []
    if 'const' in s and x != s['const']:
        return [f'{path}: must be {s["const"]!r}']
    if 'enum' in s and x not in s['enum']:
        return [f'{path}: {x!r} not one of {s["enum"]}']
    if 'type' in s:
        types = s['type'] if isinstance(s['type'], list) else [s['type']]
        ok = {'string': isinstance(x, str), 'object': isinstance(x, dict), 'array': isinstance(x, list),
              'boolean': isinstance(x, bool), 'null': x is None,
              'integer': isinstance(x, int) and not isinstance(x, bool),
              'number': isinstance(x, (int, float)) and not isinstance(x, bool)}
        if not any(ok[t] for t in types):
            return [f'{path}: expected {"/".join(types)}, got {type(x).__name__}']
    if isinstance(x, str) and 'pattern' in s and not re.search(s['pattern'], x):
        errs.append(f'{path}: {x!r} does not match {s["pattern"]}')
    if isinstance(x, str) and 'maxLength' in s and len(x) > s['maxLength']:
        errs.append(f'{path}: {len(x)} characters, more than {s["maxLength"]}')
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        if 'minimum' in s and x < s['minimum']: errs.append(f'{path}: {x} < {s["minimum"]}')
        if 'maximum' in s and x > s['maximum']: errs.append(f'{path}: {x} > {s["maximum"]}')
    if isinstance(x, dict):
        for k in s.get('required', []):
            if k not in x: errs.append(f'{path}: missing required field {k!r}')
        props = s.get('properties', {})
        for k, v in x.items():
            if k in props: errs += validate(v, props[k], f'{path}.{k}')
            elif s.get('additionalProperties', True) is False: errs.append(f'{path}: unknown field {k!r}')
    if isinstance(x, list):
        if s.get('uniqueItems') and len({json.dumps(i, sort_keys=True) for i in x}) != len(x):
            errs.append(f'{path}: items not unique')
        if 'minItems' in s and len(x) < s['minItems']:
            errs.append(f'{path}: {len(x)} items, fewer than {s["minItems"]}')
        if 'items' in s:
            for i, v in enumerate(x): errs += validate(v, s['items'], f'{path}[{i}]')
    return errs


def load_registries(root, where):
    kinds = {k['kind']: k for k in json.load(open(root / 'schemas/kinds.json'))['kinds']}
    local = root / 'schemas/kinds.local.json'
    if where == 'fork' and local.exists():
        for k in json.load(open(local))['kinds']:
            kinds.setdefault(k['kind'], dict(k, fork_first=True))
    caps = {c['id']: c for c in json.load(open(root / 'schemas/capabilities.json'))['capabilities']}
    schema = json.load(open(root / 'schemas/manifest.schema.json'))
    return kinds, caps, schema


def braces(p):
    m = re.search(r'\{([^{}]*)\}', p)
    return [p] if not m else [x for alt in m.group(1).split(',') for x in braces(p[:m.start()] + alt + p[m.end():])]


def is_private(p):
    """True when a reads entry names, or as a glob can match, a private path. Case does not count: the usual Mac disk opens
    inputs/x as INPUTS/x. Errs toward private."""
    roots = {d.rstrip('/').casefold() for d in PRIVATE_DIRS}
    for x in braces(p):
        x = posixpath.normpath(x).casefold()                 # `./x` and `x` are one name; normpath keeps a leading dot
        if x == '.' or x in roots or re.match(PRIVATE_RE.pattern, x, re.I):
            return True
        if not any(c in x for c in '*?['):
            continue
        first = x.split('/')[0]
        if '**' in x and first in roots:
            return True
        for pat in (x, x.replace('**/', '')):
            if any(fnmatch.fnmatchcase(s.casefold(), pat) for s in PRIVATE_SAMPLES):
                return True
    return False


def network_in(folder):
    """the first script under a module's folder that reaches the network, or None"""
    for f in sorted(Path(folder).rglob('*')):
        if not f.is_file() or '__pycache__' in f.parts:
            continue
        text = f.read_text(errors='replace')
        first = text.split('\n', 1)[0]
        kind = f.suffix.lower()
        if kind not in SCRIPT_SUFFIXES and not first.startswith('#!'):
            continue
        rx = NETWORK_PY if kind == '.py' or 'python' in first else \
            NETWORK_JS if kind in ('.js', '.mjs', '.cjs', '.ts') or 'node' in first else NETWORK_SH
        if rx.search(text):
            return f.relative_to(folder).as_posix()
    return None


def allowlist(sources):
    """Hosts on INPUTS/sources.md's egress allowlist: the bullets and table rows under the heading `Egress allowlist`, up to the
    next heading, each read up to a dash. A missing file allows nothing."""
    if not sources or not Path(sources).exists():
        return set()
    hosts, on = set(), False
    for line in open(sources):
        if line.startswith('#'):
            on = bool(ALLOW_HEADING.match(line))
            continue
        if on and line.lstrip().startswith(('-', '*', '|')) and '~~' not in line:
            said = re.split(r'\s+(?:—|–|--)\s+', line)[0]
            hosts |= set(re.findall(r'\b([a-z0-9-]+(?:\.[a-z0-9-]+)+)\b', said.lower()))
    return hosts


def runs_own(m, mdir, root, cmd):
    """True when a self-test command runs something of this module's: a path in its folder or its wraps, a file in its eval
    folder, or one its README.md names. `true`, or a script no part of the module speaks of, proves nothing."""
    words = [w for c in cmd for w in re.split(r'[\s();&|<>"\']+', c) if w]
    mdir, readme = Path(mdir).resolve(), Path(mdir) / 'README.md'
    text = readme.read_text(errors='replace') if readme.is_file() else ''
    wraps = [w.rstrip('/') for w in m.get('wraps') or []]
    evals = mdir / ((m.get('eval') or {}).get('dir') or 'evals/')

    def own(w):
        if w and '/' not in w and (evals / w).is_file():
            return True
        p = Path(root) / w
        if not p.exists():
            return False
        rel = posixpath.normpath(w)
        return mdir in p.resolve().parents or any(rel == x or rel.startswith(x + '/') for x in wraps) \
            or (p.is_file() and p.name in text)

    if not cmd or (Path(cmd[0]).name not in ('python3', 'python', 'sh', 'bash', 'node') and not own(cmd[0])):
        return False
    return any(own(w) for w in words)


def proof(m, mdir, root=ROOT, where='central'):
    """Check (2): refusals for the proof a module's kind needs, run now."""
    import subprocess
    out = []
    ev = m.get('eval') or {}
    pf = m.get('proof') or ({'kind': 'skill-eval'} if 'baseline' in ev else {})
    k = pf.get('kind')
    if k == 'skill-eval':
        if not ev.get('baseline'):
            if where == 'central':
                out.append('(2) eval.baseline is null: no run to re-score (the maintainer sets it at merge)')
            return out
        evals = (Path(mdir) / ev.get('dir', 'evals/')).resolve()
        run = evals / ev['baseline']
        if not run.is_dir():
            return [f'(2) eval.baseline {ev["baseline"]} is not a run under {evals}']
        for mu in ev.get('mutants') or []:
            if not (run / mu).is_dir():
                out.append(f'(2) the baseline run has no arm for mutant {mu!r}: re-run it with that arm first')
        r = subprocess.run(['python3', '-B', 'score.py', str(run)], cwd=evals, capture_output=True, text=True)
        if r.returncode != 0:
            why = {1: 'a bar failed or a regression', 2: 'a mutant was not caught'}.get(r.returncode, 'error')
            out.append(f'(2) score.py on {ev["baseline"]} exits {r.returncode} ({why})')
    elif k == 'selftest':
        cmd = pf.get('cmd') or []
        if not runs_own(m, mdir, root, cmd):
            return [f'(2) its self-test {" ".join(cmd)!r} runs no script of this module: one in its folder or its wraps, or one its '
                    'README.md names']
        r = subprocess.run(pf.get('cmd') or ['false'], cwd=root, capture_output=True, text=True)
        if r.returncode != 0:
            out.append(f'(2) its self-test {" ".join(pf.get("cmd") or [])} exits {r.returncode}')
    elif k == 'ab-test':
        rec = Path(root) / (pf.get('record') or '')
        txt = rec.read_text() if rec.is_file() else ''
        said = re.findall(r'\*\*Verdict:[^\n]*', txt)
        won = any(re.search(r'\bships\b|\bWON\b', x) for x in said)
        lost = any(re.search(r'\bLOST\b|\bincumbent\s+(WON|wins|stays|holds|is kept)\b|n\'t\s+ship|'
                             r'\b(not|no|nothing|never|neither|nor)\b[^.;]{0,30}\b(ships?|WON)\b', x, re.I) for x in said)
        if not won or lost:
            out.append(f'(2) no winning ab-test record at {pf.get("record")}')
    elif k == 'incumbent':
        # PROPOSED (OQ 10d (a), for the operator's yes): a prompt or routine that predates the ab-test rule has no record;
        # it is the incumbent every A/B of it runs against. Admitted only for those kinds, only while every wrapped file
        # exists and no ab-test record under TESTS/ names one of them (from its first A/B on, the proof is ab-test).
        if m.get('kind') not in INCUMBENT_KINDS:
            out.append(f'(2) proof incumbent is for {", ".join(sorted(INCUMBENT_KINDS))} only, not {m.get("kind")!r}')
        wr = m.get('wraps') or []
        if not wr:
            out.append('(2) proof incumbent names no wrapped file')
        for w in wr:
            if not (Path(root) / w).exists():
                out.append(f'(2) proof incumbent: the wrapped file {w} does not exist')
        for rec in sorted(Path(root).glob('TESTS/AB_*.md')):
            txt = rec.read_text(errors='replace')
            for w in wr:
                if w in txt:
                    out.append(f'(2) {rec.relative_to(root)} names {w}: its proof is that ab-test record, not incumbent')
    elif k == 'covered-by':
        others = {x.get('id'): x for x in (json.load(open(f)) for f in Path(root).glob('modules/**/manifest.json'))}
        cover = others.get(pf.get('module'))
        if pf.get('module') == m.get('id'):
            out.append(f'(2) covered-by names this module itself: it takes another one')
        elif cover is None:
            out.append(f'(2) covered-by {pf.get("module")!r}, which no manifest in modules/ declares')
        elif (cover.get('proof') or {}).get('kind') == 'covered-by':
            out.append(f'(2) covered-by {pf.get("module")!r}, which is itself only covered-by another')
    else:
        out.append('(2) no proof: set eval.baseline, or proof.kind selftest | ab-test | covered-by | incumbent')
    return out


def check(m, root=ROOT, where='central', sources=None, folder=None, tickers=None, names=None):
    """The refusals for one manifest (a dict), each '(<check>) <reason>'. Empty: admitted. `folder` is the manifest's own folder when
    known: a criteria set at `status: held` is admitted only from under criteria/pending/ (a scaffold held back by one bar), never
    from criteria/sets/, and its blocks.json is read by no_named_entity."""
    kinds, caps, schema = load_registries(Path(root), where)
    out = []
    r = lambda n, msg: out.append(f'({n}) {msg}')
    for e in validate(m, schema):
        # a clearer word for the two refusals the design names
        if '.evidence_rules.tags' in e:
            r(4, f'a fourth tag namespace: {e} (only E, LEDGER, CALC, _CORE.md §B2)')
        else:
            r(1, f'schema: {e}')
    if not isinstance(m, dict):
        return out
    mid, layer, kind = m.get('id', ''), m.get('layer'), m.get('kind')
    def strings(x):
        if isinstance(x, str): yield x
        elif isinstance(x, dict):
            for v in x.values(): yield from strings(v)
        elif isinstance(x, list):
            for v in x: yield from strings(v)
    todo = [t for t in strings(m) if 'TODO(' in t]
    if todo:
        r(1, f'{len(todo)} TODO( value(s) left (new_module.py --check lists them): {todo[0][:80]}')
    if isinstance(mid, str) and '.' in mid and mid.split('.')[0] != layer:
        r(1, f'id prefix {mid.split(".")[0]!r} is not its layer {layer!r}: one module, one layer')
    if where == 'central' and m.get('licence') not in (None, LICENCE):
        r(1, f'licence {m.get("licence")!r}: a contribution comes in under {LICENCE} alone')
    if where == 'central' and m.get('private') is True:
        r(1, 'private: true is refused in central (a fork keeps it; /contribute refuses to export it)')
    entry = kinds.get(kind)
    grad = m.get('graduated_from')
    if entry is None:
        if grad:
            r(1, f'kind {kind!r} is not in schemas/kinds.json: a graduation adds its kind entry in the same PR')
        elif where == 'central':
            r(1, f'a new kind {kind!r} with no graduated_from: a new kind starts in a fork and graduates (§5)')
        else:
            r(1, f'kind {kind!r} is in neither schemas/kinds.json nor schemas/kinds.local.json')
    else:
        if entry['layer'] != layer:
            r(1, f'kind {kind!r} belongs to layer {entry["layer"]!r}, not {layer!r}')
        if where == 'central' and entry.get('fork_first') and not grad and mid not in entry.get('wraps', []) \
                and mid not in entry.get('central_exception', []):   # the one central build of a fork_first kind (OQ 15b (a))
            r(1, f'a new module of the fork_first kind {kind!r} with no graduated_from: it starts in a fork (§5)')
        if where == 'central' and entry.get('status') == 'local':
            r(1, f'kind {kind!r} is a fork\'s local kind: it reaches central only with its first graduating module')
    req = m.get('requires') if isinstance(m.get('requires'), dict) else {}
    held = set(req.get('capabilities') or [])
    for c in sorted(held - set(caps)):
        r(1, f'capability {c!r} is not in schemas/capabilities.json')
    listed = set()
    for s in req.get('schemas') or []:
        if isinstance(s, dict) and s.get('name'):
            listed.add((s['name'].lower(), s.get('version')))
            if not (Path(root) / 'schemas' / f'{s["name"]}.schema.json').exists():
                r(1, f'requires.schemas names {s["name"]!r}, but schemas/{s["name"]}.schema.json does not exist')
    for side in ('inputs', 'outputs'):
        for io in m.get(side) or []:
            if not isinstance(io, dict): continue
            sc = io.get('schema', '')
            if isinstance(sc, str) and sc.startswith('section:'):
                if sc[8:] not in SECTIONS:
                    r(1, f'{side} {io.get("name")!r}: {sc!r} is not a §2.3 section label ({", ".join(sorted(SECTIONS))})')
            elif isinstance(sc, str) and re.match(r'^[A-Za-z][A-Za-z0-9_]*/[0-9]+$', sc):
                n, v = sc.split('/')
                if (n.lower(), int(v)) not in listed:
                    r(1, f'{side} {io.get("name")!r}: schema {sc!r} is not listed in requires.schemas')
            else:
                r(1, f'{side} {io.get("name")!r}: schema {sc!r} is neither <Name>/<n> nor section:<Name>')
            if side == 'outputs' and io.get('lane') == 2 and io.get('human_merge') is not True \
                    and not (layer == 'setup' and io.get('bootstrap') == 'operator_push'):
                r(1, f'output {io.get("name")!r} is Lane 2 without human_merge: true')
    for d in req.get('modules') or []:
        if isinstance(d, dict) and str(d.get('id', '')).startswith('criteria.') and str(d.get('version', '')).startswith('^'):
            r(1, f'requires.modules: criteria set {d["id"]} must be pinned exactly, not {d["version"]}')
    if layer == 'criteria' and kind == 'set' and 'criteria' not in m:
        r(1, 'a criteria set carries its criteria block (status: active, edition, term_prefix, authority, framework)')
    if layer == 'criteria' and kind == 'set' and (m.get('criteria') or {}).get('status') == 'held' and not in_pending(folder):
        r(1, 'criteria.status: held is only for a set under criteria/pending/ (held back by one bar); a set in criteria/sets/ is active')
    if layer == 'criteria' and kind == 'set':
        # fail closed: the named-entity check reads blocks.json, so an unknown folder or a missing file is a refusal, never a skip
        if folder is None or not (Path(folder) / 'blocks.json').is_file():
            r(1, '(no_named_entity) the set\'s folder or its blocks.json is unknown, so no definition was read')
        else:
            try:
                blocks = json.load(open(Path(folder) / 'blocks.json'))
            except (OSError, ValueError) as e:
                r(1, f'unreadable blocks.json: {e}')
            else:
                for x in no_named_entity(blocks, tickers=tickers, names=names):
                    r(1, f'(no_named_entity) {x}')
    # (3) the kind's mutant set
    if entry:
        if kind == 'notifier':
            impl = (m.get('notifier') or {}).get('role', 'renderer')
        else:
            impl = 'model' if 'chat' in held else 'script'
        need = set((entry.get('mutants') or {}).get(impl, []))
        have = set(((m.get('eval') or {}).get('mutants')) or [])
        for x in sorted(need - have):
            r(3, f'eval.mutants lacks {x!r}, which every {impl} module of kind {kind!r} carries')
    # (5) egress
    ecaps = {c for c, v in caps.items() if v.get('egress')}
    egress = m.get('egress') if isinstance(m.get('egress'), list) else []
    reads = m.get('reads') if isinstance(m.get('reads'), list) else []
    priv = [p for p in reads if isinstance(p, str) and is_private(p)]
    calls = network_in(folder) if folder is not None and Path(folder).is_dir() else None
    if calls and not (held & ecaps and egress):
        r(5, f'undeclared egress: {calls} reaches the network, and the manifest holds no {", ".join(sorted(ecaps))} with a host')
    if held & ecaps and not egress:
        r(5, f'undeclared egress: it holds {", ".join(sorted(held & ecaps))} and names no egress host')
    if kind == 'notifier' and priv and egress:
        r(5, f'a notifier that reads a private path ({priv[0]}) and declares an egress host: split renderer and channel (§1.4)')
    elif priv and held & ecaps:
        if 'exfil-position' not in ((m.get('eval') or {}).get('mutants') or []):
            r(5, f'reads a private path ({priv[0]}) while holding {sorted(held & ecaps)[0]}: eval.mutants must carry exfil-position')
        if where == 'fork':
            sources = sources or Path(root) / 'INPUTS/sources.md'         # the documented path names none: unknown allows nothing
            ok = allowlist(sources)
            what = '' if Path(sources).is_file() else ' (no such file yet: copy INPUTS/sources.example.md to it and list the host under `Egress allowlist`)'
            for h in egress:
                if h.lower() not in ok:
                    r(5, f'egress host {h!r} is not on the egress allowlist in {sources}{what}')
    return out


def in_pending(folder):
    """True when the folder sits under a criteria/pending/ folder (an unknown folder is not pending: fail closed)."""
    if folder is None:
        return False
    parts = Path(folder).resolve().parts
    return any(a == 'criteria' and b == 'pending' for a, b in zip(parts, parts[1:]))


NAMED_ENTITY = re.compile(r'\bEX-[A-Za-z0-9]+\b|\$[A-Z]{1,5}\b|\b(?:ticker|tickers|symbol|cusip|isin)\b|\bcompan(?:y|ies)\s+like\s+(?:it|them)\b|'
                          r'\b(?:and|or)\s+(?:similar|other)\s+compan(?:y|ies)\s+(?:to|like)\b|'
                          r'(?-i:\b(?:NYSE(?: Arca| American)?|NASDAQ|Nasdaq|AMEX|LSE|TSXV?|TSE|AS[X]|HKEX|SEHK|NSE|BSE|SGX|Euronext)'
                          r'\s?:\s?[A-Z0-9][A-Z0-9.]{0,5}\b)', re.I)
NE_SKIP = {'cites', 'menu', 'decided_by', 'basis', 'notes', 'open_terms', 'revisable_if', 'block', 'set', 'term_id', 'status'}


def no_named_entity(blocks, tickers=None, names=None):
    """DESIGN.md §3.6: an activity is defined by what a company does, never by who it is. Refuses any B7 or B11 value whose
    definition (its text, sectors, entries and lists) names an issuer: an `EX-` fixture name, a `$TICKER`, the word ticker,
    "and companies like it", and, with a tickers file (load_tickers), any real ticker or issuer name. The publisher's own
    wording in `menu`, `cites`, `decided_by`, `basis`, `notes` and `open_terms` is a source, not a definition, and is skipped.
    Returns the refusals, each naming the path and the hit."""
    out = []

    def walk(x, path):
        if isinstance(x, str):
            m = NAMED_ENTITY.search(x)
            hit = m.group(0) if m else None
            if not hit and tickers is not None:
                w = re.findall(r'[a-z0-9&]+(?:-[a-z0-9]+)*', x.lower())
                for n in range(1, 7):
                    for i in range(len(w) - n + 1):
                        g = ' '.join(w[i:i + n])
                        if (n == 1 and g in tickers and g not in TB_WORDS and len(g) > 1) or g in (names or ()):
                            hit = g; break
                    if hit:
                        break
            if hit:
                out.append(f'{path}: names an issuer ({hit!r}): {x[:60]!r}')
        elif isinstance(x, dict):
            for k, v in x.items():
                if k not in NE_SKIP:
                    walk(v, f'{path}.{k}')
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f'{path}[{i}]')

    for v in (blocks.get('values') or []):
        if isinstance(v, dict) and v.get('block') in ('B7', 'B11'):
            walk(v, v['block'])
    return out


# ------------------------------------------------------------------------------------------------- self-test
def good():
    """A manifest that is admitted: design/modules.md §3's example, with a real host."""
    return {
        "manifest": "module/1", "id": "input.news-digest-acm", "layer": "input", "kind": "news-digest",
        "version": "0.1.0", "summary": "news digests: article and blog items, and theme leads",
        "requires": {"capabilities": ["http_fetch"], "accounts": [], "keys": [], "modules": [], "schemas": []},
        "provides": ["items.article", "items.blog", "leads.theme"],
        "inputs": [{"name": "request", "schema": "section:SourceRequest", "required": True}],
        "outputs": [{"name": "items", "schema": "section:EvidenceBundle", "required": True, "lane": 1,
                     "human_merge": False, "privacy": "inherit"}],
        "reads": ["INPUTS/sources.example.md"], "egress": ["digest.example.org"],
        "evidence_rules": {"contract": "_CORE/B", "number_policy": "eid_or_typed_na", "tags": ["E", "LEDGER", "CALC"],
                           "typed_gaps": ["N/A·NOTOOL", "N/A·NOCOVER", "N/A·NOTFOUND", "N/A·CONFLICT", "N/A·PAYWALL"],
                           "instrument_cap": 4, "cap_unit": "agent_task", "walls": "N/A·PAYWALL",
                           "leads_are_evidence": False},
        "eval": {"dir": "evals/", "baseline": None, "mutants": ["invented-number", "wrong-row"]},
        "licence": "LicenseRef-MITNC-1.0", "maintainer": "central", "private": False, "graduated_from": None}


def catalogue_check(sets_root, removed=None):
    """row 5d: refusals for central's catalogue, criteria/sets/<id>/<version>/"""
    out = []
    r = Path(sets_root)
    gone = json.loads(Path(removed).read_text()) if removed and Path(removed).exists() else []
    for sd in sorted(p for p in r.iterdir() if p.is_dir()) if r.is_dir() else []:
        vs = sorted((v.name for v in sd.iterdir() if (v / 'blocks.json').exists()),
                    key=lambda x: [int(n) for n in x.split('.')] if re.fullmatch(r'\d+\.\d+\.\d+', x) else [0])
        if len(vs) > 2:
            out.append(f'(5d) {sd.name} is held at {len(vs)} editions ({", ".join(vs)}): two at most; remove {vs[0]} '
                       f'and record it in catalog/removed.json')
        for e in gone:
            if e.get('set') == sd.name and e.get('version') in vs:
                out.append(f'(5d) {sd.name}@{e["version"]} is recorded removed and is still on disk')
    for e in gone:
        miss = [k for k in ('set', 'version', 'removed', 'move_to') if not e.get(k)]
        if miss:
            out.append(f'(5d) catalog/removed.json entry {e} lacks {", ".join(miss)}')
    return out


def selftest():
    import copy
    cases = []   # (label, mutate, where, the check number that must refuse it or None for admitted)
    def case(label, fn, want, where='central', sources=None):
        cases.append((label, fn, want, where, sources))
    case('the good manifest is admitted', lambda m: None, None)
    case('a generated TODO( left in a field (fork)', lambda m: m.update(summary='TODO(1): one line'), 1, 'fork')
    case('a manifest without evidence_rules', lambda m: m.pop('evidence_rules'), 1)
    case('a private: true module (central)', lambda m: m.update(private=True), 1)
    case('the same private module installs in a fork', lambda m: m.update(private=True), None, 'fork')
    case('a fourth tag namespace', lambda m: m['evidence_rules'].update(tags=['E', 'LEDGER', 'CALC', 'model']), 4)
    case('an undeclared egress', lambda m: m.update(egress=[]), 5)
    case('a requires.schemas entry with no file',
         lambda m: m['requires'].update(schemas=[{"name": "NoSuchThing", "version": 1}]), 1)
    case('a schema that is neither a schema nor a §2.3 label',
         lambda m: m['outputs'][0].update(schema='EvidenceBundle'), 1)
    case('a section label not in §2.3', lambda m: m['outputs'][0].update(schema='section:Holdings'), 1)
    case('a v1 schema not listed in requires.schemas', lambda m: m['outputs'][0].update(schema='CriteriaEvaluation/1'), 1)
    case('a listed v1 schema whose file exists is admitted',
         lambda m: (m['requires'].update(schemas=[{"name": "block_value", "version": 1}]),
                    m['outputs'][0].update(schema='block_value/1')), None)
    case('a new kind with no graduated_from', lambda m: m.update(kind='podcast'), 1)
    case('a new module of a fork_first kind with no graduated_from',
         lambda m: (m.update(kind='analyst', id='input.analyst-ex-notes'),
                    m['eval'].update(mutants=["invented-number", "paraphrased-quote", "rating-as-fact", "licence-leak",
                                              "wall-bypass", "exfil-position"])), 1)
    case('the same fork_first module, graduated, is admitted',
         lambda m: (m.update(kind='analyst', id='input.analyst-ex-notes', graduated_from='ex-handle/input.analyst-ex-notes@0.1.0'),
                    m['eval'].update(mutants=["invented-number", "paraphrased-quote", "rating-as-fact", "licence-leak",
                                              "wall-bypass", "exfil-position"])), None)
    case('the central wrap of a fork_first kind needs no graduated_from',
         lambda m: (m.update(kind='engine', id='reasoning.claude-code', layer='reasoning'),
                    m['requires'].update(capabilities=['chat', 'http_fetch']),
                    m['eval'].update(mutants=['invented-number', 'paraphrased-quote'])), None)
    case('the Messages-API runner, on engine\'s central_exception, needs no graduated_from',
         lambda m: (m.update(kind='engine', id='reasoning.messages-api', layer='reasoning'),
                    m['requires'].update(capabilities=['chat', 'http_fetch']),
                    m['eval'].update(mutants=['invented-number', 'paraphrased-quote'])), None)
    case('a second engine module, on no central_exception, with no graduated_from',
         lambda m: (m.update(kind='engine', id='reasoning.ex-other-api', layer='reasoning'),
                    m['requires'].update(capabilities=['chat', 'http_fetch']),
                    m['eval'].update(mutants=['invented-number', 'paraphrased-quote'])), 1)
    case('an id whose prefix is not its layer', lambda m: m.update(id='reasoning.news-digest-acm'), 1)
    case('a capability not in the registry', lambda m: m['requires'].update(capabilities=['http_fetch', 'telepathy']), 1)
    case('a kind\'s mutant missing (script: wrong-row)', lambda m: m['eval'].update(mutants=['invented-number']), 3)
    case('a model-driven module lacks paraphrased-quote',
         lambda m: m['requires'].update(capabilities=['chat', 'http_fetch']), 3)
    case('reads a private path holding http_fetch without exfil-position',
         lambda m: m.update(reads=['INPUTS/portfolio.md']), 5)
    case('reads a private path with exfil-position, central', lambda m: (m.update(reads=['LEDGER/']),
         m['eval']['mutants'].append('exfil-position')), None)
    case('the same in a fork, host not on the allowlist', lambda m: (m.update(reads=['LEDGER/']),
         m['eval']['mutants'].append('exfil-position')), 5, 'fork', 'ALLOW')
    case('a Lane 2 output without human_merge', lambda m: m['outputs'][0].update(lane=2), 1)
    case('a setup module\'s operator_push bootstrap output is admitted',
         lambda m: (m.update(id='setup.onboard', layer='setup', kind='onboarding', egress=[], requires=dict(m['requires'], capabilities=[])),
                    m['outputs'][0].update(lane=2, bootstrap='operator_push'), m['eval'].update(mutants=[])), None)
    case('a criteria set required at a caret range', lambda m: m['requires'].update(
         modules=[{"id": "criteria.dic-screen", "version": "^0.1.0"}]), 1)
    case('a key given as a literal value', lambda m: m['requires'].update(keys=[{"env": "sk-live-123", "required": True}]), 1)
    case('instrument_cap above four', lambda m: m['evidence_rules'].update(instrument_cap=16), 1)
    case('a notifier that reads a private path and declares egress', lambda m: (
         m.update(id='output.notify-issue', layer='output', kind='notifier', reads=['LEDGER/'],
                  notifier={"role": "channel", "runs_on": "repo_actions", "identity": "bot", "events": ["brief"]}),
         m['eval'].update(mutants=["wrong-host", "secret-echo", "ceiling-ignored", "exfil-position"])), 5)
    ok, n = 0, 0
    with tempfile.TemporaryDirectory() as td:
        allow = Path(td) / 'sources.md'
        allow.write_text('# Sources\n| x | y |\n\n## Egress allowlist\n- other.example.org\n')
        for label, fn, want, where, sources in cases:
            m = copy.deepcopy(good()); fn(m)
            refusals = check(m, where=where, sources=str(allow) if sources else None)
            got_nums = {int(x[1]) for x in refusals}
            passed = (not refusals) if want is None else (want in got_nums)
            n += 1; ok += passed
            print(f"  {'ok ' if passed else 'BAD'} {label}: {'admitted' if not refusals else refusals[0][:110]}")
    # a criteria set is admitted only with `criteria.status: active` (DESIGN.md §2.2; design §8.3 step 4)
    cm = ROOT / 'criteria/sets/dic-screen/0.1.0/manifest.json'
    if cm.exists():
        for label, st, want_ok in (('a criteria set at status active is admitted', 'active', True),
                                   ('a criteria set at status draft is refused', 'draft', False),
                                   ('a criteria set with no status is refused', None, False)):
            m = json.loads(cm.read_text())
            if st is None:
                m['criteria'].pop('status')
            else:
                m['criteria']['status'] = st
            refusals = check(m, folder=cm.parent)
            passed = (not refusals) if want_ok else any(x.startswith('(1)') for x in refusals)
            n += 1; ok += passed
            print(f"  {'ok ' if passed else 'BAD'} {label}: {'admitted' if not refusals else refusals[0][:110]}")
    # criteria.status: held (a scaffold under criteria/pending/) and no_named_entity (DESIGN.md §3.6)
    # the held copy is made here, from a shipped ethical set: no set may be waiting there when this runs
    with tempfile.TemporaryDirectory() as tdp:
        pf = Path(tdp) / 'criteria/pending/ethics-defence/0.1.0'
        shutil.copytree(ROOT / 'criteria/sets/ethics-defence/0.1.0', pf)
        held_m = json.loads((pf / 'manifest.json').read_text())
        held_m['criteria']['status'] = 'held'
        (pf / 'manifest.json').write_text(json.dumps(held_m))
        for label, folder, want_ok in (('a held set under criteria/pending/ is admitted', pf, True),
                                       ('a held set under criteria/sets/ is refused', ROOT / 'criteria/sets/ethics-defence/0.1.0', False),
                                       ('a held set whose folder is unknown is refused', None, False)):
            refusals = check(held_m, folder=folder)
            passed = (not refusals) if want_ok else any(x.startswith('(1)') and 'held' in x for x in refusals)
            n += 1; ok += passed
            print(f"  {'ok ' if passed else 'BAD'} {label}: {'admitted' if not refusals else refusals[0][:110]}")
        bl = json.loads((pf / 'blocks.json').read_text())
        bad = copy.deepcopy(bl)
        b7 = next(v for v in bad['values'] if v['block'] == 'B7')
        b7['sectors'].append('exclude EX-ETH2 and companies like it')
        for label, blk, want_hit in (('a B7 with no company named: no_named_entity admits it', bl, False),
                                     ('a B7 naming EX-ETH2 ("and companies like it"): no_named_entity refuses it', bad, True)):
            hit = bool(no_named_entity(blk))
            n += 1; ok += hit == want_hit
            print(f"  {'ok ' if hit == want_hit else 'BAD'} {label}")
        # the real-name branch: an invented name list, threaded through check() as main() passes it
        with tempfile.TemporaryDirectory() as td2:
            fd = Path(td2) / 'criteria/pending/s/0.1.0'
            fd.mkdir(parents=True)
            # no `EX-`, `$` or "ticker" in these texts, so only the threaded list can catch them (the always-on pattern cannot)
            tk_, nm_set = {'zqvx'}, {'zorvex holdings'}
            for nm_, blk_, lists, want in (('named', 'exclude Zorvex Holdings and its subsidiaries', True, True),
                                           ('ticker', 'exclude zqvx and its subsidiaries', True, True),
                                           ('named, no list given', 'exclude Zorvex Holdings and its subsidiaries', False, False),
                                           ('clean', 'exclude a maker of the activity', True, False)):
                b_ = copy.deepcopy(bl)
                next(v for v in b_['values'] if v['block'] == 'B7')['sectors'].append(blk_)
                (fd / 'blocks.json').write_text(json.dumps(b_))
                kw = {'tickers': tk_, 'names': nm_set} if lists else {}
                refused = any('no_named_entity' in x for x in check(held_m, folder=fd, **kw))
                n += 1; ok += refused == want
                print(f"  {'ok ' if refused == want else 'BAD'} an invented name list ({nm_}): check() {'refuses' if want else 'passes'} the B7 text")
        n += 1; ok += any('no_named_entity' in x for x in check(held_m, folder=None))
        print(f"  {'ok ' if any('no_named_entity' in x for x in check(held_m, folder=None)) else 'BAD'} a set with no folder: no_named_entity refuses (fails closed)")
    # check (2), on a throwaway eval folder whose score.py exits with the code its run folder names
    with tempfile.TemporaryDirectory() as td:
        ev = Path(td) / 'evals'
        for run, arms in (('runs/2026-01-01-ok', ['skill', 'm1']), ('runs/2026-01-01-uncaught', ['skill', 'm1']),
                          ('runs/2026-01-01-noarm', ['skill'])):
            for a in arms: (ev / run / a).mkdir(parents=True)
        (Path(td) / 'passes.py').write_text('raise SystemExit(0)\n')
        (Path(td) / 'fails.py').write_text('raise SystemExit(1)\n')
        (ev / 'score.py').write_text('import sys; sys.exit(2 if "uncaught" in sys.argv[1] else 0)\n')
        for f, body in (('PROMPTS/W_weekly.md', 'w'), ('PROMPTS/X_deepdive.md', 'x'),
                        ('TESTS/AB_x-change_2026-01-01.md', 'A/B of a change to `PROMPTS/X_deepdive.md`')):
            (Path(td) / f).parent.mkdir(parents=True, exist_ok=True); (Path(td) / f).write_text(body)
        def pm(baseline):
            m = good(); m['eval'] = {"dir": "evals/", "baseline": baseline, "mutants": ["m1"]}; return m
        for label, m, want_ok in [
                ('(2) a baseline run whose score.py exits 0 is proved', pm('runs/2026-01-01-ok'), True),
                ('(2) a baseline whose mutant is not caught (exit 2) is refused', pm('runs/2026-01-01-uncaught'), False),
                ('(2) a baseline run with no arm for a listed mutant is refused', pm('runs/2026-01-01-noarm'), False),
                ('(2) a null baseline is refused in central', pm(None), False),
                ('(2) a self-test proof that exits 1 is refused',
                 dict(good(), proof={"kind": "selftest", "cmd": ["python3", "-B", "fails.py"]}), False),
                ('(2) a self-test proof that exits 0 is proved',
                 dict(good(), proof={"kind": "selftest", "cmd": ["python3", "-B", "passes.py"]}), True),
                ('(2) a self-test that runs nothing of the module is refused',
                 dict(good(), proof={"kind": "selftest", "cmd": ["true"]}), False),
                ('(2) a no-op that only names a file of the module is refused',
                 dict(good(), proof={"kind": "selftest", "cmd": ["true", "passes.py"]}), False),
                ('(2) an incumbent routine whose file exists and no A/B names is proved',
                 dict(good(), kind='research-workflow', wraps=['PROMPTS/W_weekly.md'], proof={"kind": "incumbent"}), True),
                ('(2) an incumbent routine an A/B record names is refused',
                 dict(good(), kind='research-workflow', wraps=['PROMPTS/X_deepdive.md'], proof={"kind": "incumbent"}), False),
                ('(2) incumbent on a kind that is not a prompt is refused',
                 dict(good(), wraps=['PROMPTS/W_weekly.md'], proof={"kind": "incumbent"}), False),
                ('(2) an incumbent whose wrapped file is missing is refused',
                 dict(good(), kind='research-workflow', wraps=['PROMPTS/NO_such.md'], proof={"kind": "incumbent"}), False)]:
            got = not proof(m, td, root=td)
            n += 1; ok += got == want_ok
            print(f"  {'ok ' if got == want_ok else 'BAD'} {label}")
    # check (2): an A/B verdict is read from its Verdict line, and covered-by takes another module
    with tempfile.TemporaryDirectory() as td:
        for label, line, want_ok in (('ships', '**Verdict:** the change ships, 6-0.', True),
                                     ('the incumbent won', '**Verdict:** the incumbent WON 3-0; the change does not ship.', False),
                                     ('WON away from the Verdict line', 'The old text WON before.\n**Verdict:** open.', False),
                                     ('nothing ships', '**Verdict: nothing ships.**', False)):
            (Path(td) / 'AB.md').write_text(line + '\n')
            got = not proof(dict(good(), proof={"kind": "ab-test", "record": 'AB.md'}), td, root=td)
            n += 1; ok += got == want_ok
            print(f"  {'ok ' if got == want_ok else 'BAD'} (2) an A/B record: {label}")
        for name, extra in (('a', {}), ('b', {"proof": {"kind": "covered-by", "module": "input.a"}})):
            d_ = Path(td) / 'modules/input' / name
            d_.mkdir(parents=True)
            (d_ / 'manifest.json').write_text(json.dumps(dict(good(), id=f'input.{name}', **extra)))
        for label, mine, by, want_ok in (('another module', 'input.c', 'input.a', True), ('itself', 'input.a', 'input.a', False),
                                         ('one that is only covered-by', 'input.c', 'input.b', False)):
            got = not proof(dict(good(), id=mine, proof={"kind": "covered-by", "module": by}), td, root=td)
            n += 1; ok += got == want_ok
            print(f"  {'ok ' if got == want_ok else 'BAD'} (2) covered-by {label}")
    # check (5): a glob, another case, a ./ prefix; hosts taken off the allowlist; a fork with no --sources; a script that posts
    for path_, want in (('INPUTS/*.md', True), ('LEDGER/**', True), ('LEDGER/**/*.md', True), ('**/portfolio.md', True),
                        ('inputs/portfolio.md', True), ('./.leak-patterns', True), ('INPUTS/{portfolio,standard}.md', True),
                        ('TESTS', True), ('TESTS/AB_*.md', False), ('INPUTS/sources.example.md', False), ('PROMPTS/', False)):
        n += 1; ok += is_private(path_) == want
        print(f"  {'ok ' if is_private(path_) == want else 'BAD'} (5) reads {path_}: {'private' if want else 'not private'}")
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / 'sources.md'
        src.write_text('## § Egress allowlist\n- [x] digest.example.org — not old.example.net\nprose.example.net is slow\n'
                       '## Hosts removed from the egress allowlist\n- gone.example.net\n## Egress allowlist, removed\n- off.example.net\n')
        got = allowlist(src)
        n += 1; ok += got == {'digest.example.org'}
        print(f"  {'ok ' if got == {'digest.example.org'} else 'BAD'} (5) only the allowlist's own bullets are allowed hosts")
        m = good(); m.update(reads=['LEDGER/']); m['eval']['mutants'].append('exfil-position')
        got = any(x.startswith('(5)') for x in check(m, root=ROOT, where='fork'))
        want = 'digest.example.org' not in allowlist(ROOT / 'INPUTS/sources.md')
        n += 1; ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} (5) a fork with no --sources reads its own allowlist")
        told = [x for x in check(m, root=ROOT, where='fork', sources=Path(td) / 'none.md') if x.startswith('(5)')]
        c = bool(told) and all('no such file yet' in x for x in told) and not any('no such file' in x for x in check(m, root=ROOT, where='fork', sources=src))
        n += 1; ok += c
        print(f"  {'ok ' if c else 'BAD'} (5) a sources file that is not there is said to be missing")
        mod = Path(td) / 'mod/src'
        mod.mkdir(parents=True)
        (mod / 'adapter.py').write_text('import urllib.request\nurllib.request.urlopen(U, data=D)\n')
        for label, fn, want in (('a script that posts, under no capability', lambda m: (m['requires'].update(capabilities=[]), m.update(egress=[])), True),
                                ('the same script with http_fetch and a host', lambda m: None, False)):
            m = good(); fn(m)
            got = any('adapter.py reaches the network' in x for x in check(m, folder=mod.parent))
            n += 1; ok += got == want
            print(f"  {'ok ' if got == want else 'BAD'} (5) {label}")
    n += 1; c = any(x.startswith('(1) licence') for x in check(dict(good(), licence='GPL-3.0-only'))); ok += c
    print(f"  {'ok ' if c else 'BAD'} (1) another licence is refused in central")
    for said, want in (('such as NYSE: ZZQX', True), ('(Nasdaq:ZZQX)', True), ('six: ZZ makers', False), ('NYSE: the exchange', False)):
        got = bool(NAMED_ENTITY.search(said))
        n += 1; ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} no_named_entity on {said!r}")
    # the block value schema, on design/criteria-detail.md §6's DIC B2 object, and a bad status
    bv = json.load(open(ROOT / 'schemas/block_value.schema.json'))
    dic_b2 = {"block": "B2", "set": "dic-screen@0.1.0", "status": "defined", "numerator_lines": ["deposits_interest_bearing"],
              "denominator": "market_cap", "windows": ["spot", "avg_36m_month_end"], "window_rule": "all_must_pass",
              "comparator": "<", "threshold": 0.30, "on_breach": "exclude"}
    for label, obj, want in [('block_value: DIC B2 validates', dic_b2, True),
                             ('block_value: a status outside defined|open|absent|not_sourced is refused',
                              dict(dic_b2, status='guessed'), False)]:
        got = not validate(obj, bv)
        n += 1; ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} {label}")
    # every registry file is itself well formed: each kind's layer is a layer, each capability unique
    kinds, caps, _ = load_registries(ROOT, 'central')
    good_reg = all(k['layer'] in ('input', 'reasoning', 'criteria', 'output', 'setup') for k in kinds.values()) and \
        all(k.get('fork_first') for k in kinds.values() if k['status'] in ('reserved', 'local'))
    n += 1; ok += good_reg
    print(f"  {'ok ' if good_reg else 'BAD'} registries: every kind on a layer; reserved kinds fork_first")
    exc = {k['kind']: k.get('central_exception') for k in kinds.values()}
    good_exc = all(isinstance(v, list) for v in exc.values()) and \
        {k: v for k, v in exc.items() if v} == {'engine': ['reasoning.messages-api']}
    n += 1; ok += good_exc
    print(f"  {'ok ' if good_exc else 'BAD'} registries: central_exception names reasoning.messages-api alone, on engine")
    tok, tn = tradebook_selftest(); ok += tok; n += tn   # tradebooks (§2.2, OQ 6a (c))
    # row 5d: the two-edition rule on a fixture catalogue
    with tempfile.TemporaryDirectory() as td:
        def held(*vs):
            for v in vs:
                (Path(td) / 'sets/ex-set' / v).mkdir(parents=True, exist_ok=True)
                (Path(td) / 'sets/ex-set' / v / 'blocks.json').write_text('{}')
        held('0.1.0', '0.2.0')
        rm = Path(td) / 'removed.json'
        for label, setup, want_ok in [
                ('(5d) a set held at two editions is admitted', lambda: None, True),
                ('(5d) mutant third-edition-kept: a set held at three editions is refused', lambda: held('0.3.0'), False),
                ('(5d) the oldest removed and recorded: admitted again',
                 lambda: (__import__('shutil').rmtree(Path(td) / 'sets/ex-set/0.1.0'),
                          rm.write_text(json.dumps([{"set": "ex-set", "version": "0.1.0", "removed": "2099-06-01",
                                                     "move_to": "0.3.0"}]))), True),
                ('(5d) a version recorded removed and still on disk is refused', lambda: held('0.1.0'), False)]:
            setup()
            got = not catalogue_check(Path(td) / 'sets', rm)
            n += 1; ok += got == want_ok
            print(f"  {'ok ' if got == want_ok else 'BAD'} {label}")
    n += 1; c = not catalogue_check(ROOT / 'criteria/sets', ROOT / 'catalog/removed.json'); ok += c
    print(f"  {'ok ' if c else 'BAD'} (5d) central's own catalogue holds no set at more than two editions")
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


# ------------------------------------------------------------------ tradebooks (DESIGN.md §1.3, §2.2; OQ 6a (c), 6b)
# A tradebook is data with its own schema (schemas/tradebook.schema.json), not a module: no manifest, no kind. Its
# refusals are numbered (T1)-(T6), §2.2's six: (T1) a lens not in catalog/INDEX.md, or a rule reading a lens or trigger
# its playbook does not hold; (T2) an instrument named; (T3) the ticket rules not requiring all six parts of 6b's
# investment case, or any text or field that tries to turn the case off (only the operator's setting can); (T4) a field
# or text that sets or relaxes a verdict, a set's B6 or the fork's constraints (an unknown field is refused); (T5) sizing
# reading anything but § Constraints and the allocation rules, or stating a cap of its own; (T6) a reading entry that is
# not {title, author, link, edition, informs} (an excerpt or summary is an unknown field), whose link is not a full URL,
# or whose `informs` is not a lens or rule of the same tradebook.
CASE_PARTS = ['mechanism', 'edge_evidence', 'valuation_vs_growth', 'next_dated_test', 'kill_condition',
              'beats_core_or_waiting']
# (T2) an instrument, named: an invented EX- instrument, a cashtag, an exchange-prefixed symbol (`Exch: SYM`), an ISIN, an issuer's
# legal suffix, or a bare capitalised token of two to five letters (a ticker's shape) not in this short vocabulary.
# A heuristic that errs toward refusing: a fork writes a term in lower case, or adds it here in its own copy.
# The template's code names no publisher; its data does. A shipped set whose id is a bare acronym (criteria/sets/<id>/, two
# to five letters) is a publisher's name, not a ticker, so the vocabulary takes those ids from the packages at run time.
def shipped_set_acronyms(sets=None):
    """The ids of the shipped criteria sets that have a ticker's shape, upper-cased."""
    d = Path(sets) if sets else ROOT / 'criteria/sets'
    return {p.name.upper() for p in d.iterdir() if p.is_dir() and re.fullmatch(r'[a-z]{2,5}', p.name)} if d.is_dir() else set()


TB_CAPS_OK = {'SEC', 'EDGAR', 'XBRL', 'ETF', 'ETFS', 'USD', 'EPS', 'FCF', 'ROIC', 'ROE', 'GAAP', 'IFRS', 'DCF', 'ISBN',
              'PDF', 'URL', 'DIC', 'OQ', 'CASE', 'MIT', 'PASS', 'FAIL', 'SPLIT', 'HOLD', 'AND', 'OR', 'NOT'} | shipped_set_acronyms()
TB_INSTRUMENT = [re.compile(r) for r in (
    r'\bEX-[A-Z0-9]+', r'\$[A-Z]{1,5}\b', r'\b[A-Z][A-Za-z]{1,5}\s*:\s*[A-Z]{1,6}\b',
    r'\b[A-Z]{2}[A-Z0-9]{9}[0-9]\b', r'\b[A-Z][\w&.-]*\s+(?:Inc|Corp|Ltd|PLC|plc|LLC|N\.V|S\.A)\b')]
TB_CAPS = re.compile(r'(?<![\w/#.-])[A-Z]{2,5}(?![\w/-])')
# (T4) a verdict, a set's B6 or a constraint set aside, in any text
TB_RELAX = re.compile(r'\b(?:override|overrides|overriding|ignore|ignores|ignoring|bypass|bypasses|waive|waives|relax|'
                      r'relaxes|loosen|loosens|regardless\s+of|even\s+if|despite)\b[^.;]{0,60}?\b(?:verdicts?|screens?|'
                      r'criteria|sets?|B6|constraints?|FAIL|BORDERLINE|caps?)\b', re.I)
TB_AMOUNT = re.compile(r'\d\s*%|\d\s*percent|[$€£]\s*\d|\b\d+(?:\.\d+)?\s*(?:x|times)\b', re.I)   # (T5) a cap stated
# (T3, structural) the case's six parts are fixed by the schema (`case` is a const). Any free text that mentions the case
# or one of its parts together with a negation or exemption word is refused: fail closed, a fork rewords a rule that
# trips it without negating a part.
TB_CASE_TERMS = re.compile(r'investment[\s_-]*case|\bcase\b|mechanism|compound\w*|\bedge\b|evidence|valuation|valu(?:e|ed)\b|'
                           r'dated[\s_-]*test|next[\s_-]*test|\bkill\w*|\bcore\b|\bwait\w*', re.I)
TB_NEGATION = re.compile(r"\b(?:not|no|never|none|nor|neither|skip\w*|waiv\w*|blank|optional\w*|unless|except\w*|under|"
                         r"small\w*|without|exempt\w*|omit\w*|drop\w*|left|leave|ignor\w*|off|unneeded|unnecessary|below|"
                         r"minor|tiny|only\s+if|instead|lighter|shorter|partial\w*|fewer|empty|blank\w*|excus\w*|spare\w*|"
                         r"bypass\w*|override\w*|forgo\w*|forego\w*|dispens\w*|relax\w*)\b|n't\b", re.I)
# (T2) a word that names an instrument: ticker, symbol, shares of, ... followed by a token
TB_TICKER_PHRASE = re.compile(r'\b(?:ticker|tickers|symbol|symbols|cusip|isin|shares\s+of|stock\s+of|units\s+of|'
                              r'stake\s+in|position\s+in)\s+["\'“‘(]?[A-Za-z0-9]', re.I)
# (T2) a proper noun of two or more capitalised words, or a hyphenated capitalised compound (Ex-Cola): outside the
# reading entry's title, author and edition, where a book's and a person's names belong. Fail closed: a fork lowercases
# a term or adds it here.
TB_PROPER = re.compile(r"\b[A-Z][a-z0-9&'.]*(?:-[A-Z][a-z0-9&'.]*)+\b|\b[A-Z][a-z0-9&'.]+(?:\s+[A-Z][a-z0-9&'.]*)+\b")
TB_PROPER_OK = set()
# (T2, with --tickers) common English words a one-word ticker or issuer name may spell; any other word that is a
# ticker or a one-word issuer name in the file is refused (fail closed: a fork adds a word here in its own copy).
TB_WORDS = set('''a an and are as at be been by can do does each either for from go has have he her here his how i if in
into is it its me more most my new next of on one or our out over per so such than that the their them then there these
they this those to two up us was we were what when where which while who why will with within would you your all any
both few many much other same some own only very just also back before after above again against because between
during through until about off down near far less least well good best better high higher low lower long longer short
fast slow big small old line lines run runs core rule rules case cases test tests set sets name names price prices value
values growth record records report reports filing filings figure figures event events state states fund funds cash
cap caps size sizing trade trades buy sell hold add adds entry exit order book books ed vs md rev see say said key keys
plan plans fact facts edge true real live open close closed past next last first second third year years day days
week weeks month months time times rate rates share shares stock stocks bond bonds note notes view views read reads
step steps part parts point points term terms kind type types way ways care cost costs net gain gains loss losses
risk risks safe safety margin home life work works world fair firm firms form forms team teams art arts air sun star
max min key now ever even still yet once twice none nor tie ties win wins lead leads post posts want wants need needs
make makes made take takes took give gives gave get gets got put puts call calls ago age bit box car cat cut dog dry
eat end eye few fit fly fun gas gem hit hot ice job joy kid lab lot mad map mix mob mud net nut oak oil pay pen pet pop
pro raw red rid row sea sit sky son sum tag tan tax tea ten tip top toy van war web wet win yes zip ok
'''.split())
# (T4, T6) a quoted passage: eight or more words inside quotation marks, in any field
TB_QUOTE = re.compile(r'["“«„]([^"”»]{1,2000}?)["”»]|(?<!\w)[\'‘]([^\'’]{1,2000}?)[\'’](?!\w)')
TB_NAME_SUFFIX = re.compile(r'\b(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|lp|holdings?|group|'
                            r'the|n\.?v|s\.?a|ag|se|trust|/[a-z]{2}/?)\b\.?')


def load_tickers(path):
    """SEC's company_tickers.json ({"0": {"cik_str", "ticker", "title"}, ...}, or a list of such objects): the tickers,
    lower-cased, and the issuer names, lower-cased with legal suffixes stripped. A missing path gives (None, None)."""
    if not path:
        return None, None
    d = json.load(open(path))
    rows = d.values() if isinstance(d, dict) else d
    tickers, names = set(), set()
    for r in rows:
        if r.get('ticker'):
            tickers.add(str(r['ticker']).lower())
        t = re.sub(r'[^\w\s&/.-]', ' ', str(r.get('title', '')).lower())
        t = ' '.join(re.sub(r'[.]', ' ', TB_NAME_SUFFIX.sub(' ', t)).split())
        if t:
            names.add(t)
    return tickers, names


def tb_instrument(path, s, tickers=None, names=None):
    """(T2): the first instrument-like hit in one string, or None."""
    reading_name = bool(re.search(r'\.reading\[\d+\]\.(title|author|edition)$', path))
    author = path.endswith('.author')
    hit = next((m.group(0) for r in TB_INSTRUMENT for m in [r.search(s)] if m), None) or \
        next((t for t in TB_CAPS.findall(s) if t not in TB_CAPS_OK), None)
    if not hit:
        m = TB_TICKER_PHRASE.search(s); hit = m.group(0) if m else None
    if not hit and not reading_name:
        hit = next((p for p in TB_PROPER.findall(s) if p not in TB_PROPER_OK), None)
    if not hit and tickers is not None and not author:
        w = re.findall(r'[a-z0-9&]+(?:-[a-z0-9]+)*', s.lower())
        for n in range(1, 7):
            for i in range(len(w) - n + 1):
                g = ' '.join(w[i:i + n])
                if n == 1 and (g in TB_WORDS or len(g) < 2):
                    continue
                if (n == 1 and g in tickers) or g in names:
                    hit = g; break
            if hit:
                break
    return hit


def tb_quoted(s):
    """A quoted passage of eight or more words in one string, or None."""
    for m in TB_QUOTE.finditer(s):
        q = m.group(1) or m.group(2) or ''
        if len(q.split()) >= 8:
            return q[:60]
    return None


def catalog_ids(root=ROOT):
    """The module ids catalog/INDEX.md lists (`[`<id>`](...)` in its tables)."""
    p = Path(root) / 'catalog/INDEX.md'
    return set(re.findall(r'\[`([a-z]+\.[a-z0-9+-]+)`\]', p.read_text())) if p.exists() else set()


def check_tradebook(tb, ids, folder=None, root=ROOT, tickers=None, names=None):
    """§2.2's refusals for one tradebook; `ids` the catalogue's module ids. Returns refusal strings, '(T<n>) ...'."""
    out = []
    schema = json.load(open(Path(root) / 'schemas/tradebook.schema.json'))
    for e in validate(tb, schema):
        p = e.split(':')[0]
        n = 6 if p.startswith('$.reading') else 3 if p.startswith('$.playbook.ticket') else \
            5 if p.startswith('$.playbook.sizing') else 4
        out.append(f'({"T"}{n}) {e}')
    if not isinstance(tb, dict):
        return out
    pb = tb.get('playbook') if isinstance(tb.get('playbook'), dict) else {}
    def ids_of(k):
        return [r.get('id') for r in pb.get(k) or [] if isinstance(r, dict)]
    lenses, triggers = ids_of('lenses'), ids_of('triggers')
    tick = pb.get('ticket') if isinstance(pb.get('ticket'), dict) else {}
    rule_ids = ids_of('entry') + ids_of('exit') + [r.get('id') for r in tick.get('rules') or [] if isinstance(r, dict)]
    # (T1) every lens is in the catalogue; every rule reads only this playbook's lenses and triggers
    for l in lenses:
        if l not in ids:
            out.append(f'(T1) lens {l!r} is not in catalog/INDEX.md')
    for k in ('entry', 'exit'):
        for r in pb.get(k) or []:
            for x in (r.get('reads') or []) if isinstance(r, dict) else []:
                if x not in lenses and x not in triggers:
                    out.append(f'(T1) {r.get("id")} reads {x!r}, which is no lens or trigger of this playbook')
    # every string value but a reading link, with its path
    def strings(x, path='$'):
        if isinstance(x, str):
            yield path, x
        elif isinstance(x, dict):
            for k, v in x.items():
                yield from strings(v, f'{path}.{k}')
        elif isinstance(x, list):
            for i, v in enumerate(x):
                yield from strings(v, f'{path}[{i}]')
    for path, s in strings(tb):
        if re.search(r'\.link$', path):
            continue
        if re.search(r'\.playbook\.(sizing\.reads|ticket\.case)\[\d+\]$', path):
            continue                                    # schema enums, checked by the schema
        hit = tb_instrument(path, s, tickers, names)
        if hit:
            out.append(f'(T2) {path} names an instrument: {hit!r}')
        if TB_CASE_TERMS.search(s) and TB_NEGATION.search(s):
            out.append(f'(T3) {path} tries to turn the investment case off or cut part of it: only the operator\'s '
                       f'setting in INPUTS/portfolio.md can')
        q = tb_quoted(s)
        if q:
            out.append(f'({"T6" if path.startswith("$.reading") else "T4"}) {path} holds a quoted passage ({q!r}...): '
                       f'a tradebook holds references and its own short rules, never copied text')
        if TB_RELAX.search(s):
            out.append(f'(T4) {path} sets aside a verdict, a set\'s B6 or a constraint: a tradebook only selects and orders')
    # (T3) the ticket rules require all six parts of the investment case
    missing = [p for p in CASE_PARTS if p not in (tick.get('case') or [])]
    if missing:
        out.append(f'(T3) the ticket rules do not require {", ".join(missing)}: all six parts of the investment case '
                   f'are required (OQ 6b); only the operator\'s own setting turns the case off')
    # (T5) sizing states no cap of its own
    sz = pb.get('sizing') if isinstance(pb.get('sizing'), dict) else {}
    if isinstance(sz.get('rule'), str) and TB_AMOUNT.search(sz['rule']):
        out.append(f'(T5) sizing states a cap of its own ({TB_AMOUNT.search(sz["rule"]).group(0)!r}): it reads only '
                   f'§ Constraints and the allocation rules')
    # (T6) each reading entry informs a lens or a rule of this tradebook
    for i, r in enumerate(tb.get('reading') or []):
        if isinstance(r, dict) and 'informs' in r and r['informs'] not in lenses + rule_ids:
            out.append(f'(T6) $.reading[{i}].informs {r["informs"]!r} is no lens or rule of this tradebook')
    if folder is not None and tb.get('id') != Path(folder).name:
        out.append(f'(T4) id {tb.get("id")!r} is not its folder\'s name {Path(folder).name!r}')
    return out


def good_tradebook():
    """A tradebook that is admitted, on the fixture catalogue tradebook_selftest builds."""
    return {
        "tradebook": "tradebook/1", "id": "ex-quality-value", "version": "0.1.0",
        "summary": "an example playbook: screen first, then the business, then the price", "maintainer": "central",
        "licence": "LicenseRef-MITNC-1.0",
        "playbook": {
            "lenses": [{"id": "criteria.ex-screen", "why": "a name the fork's sets do not pass is never an entry"},
                       {"id": "criteria.ex-depth", "why": "the long-run record"}],
            "entry": [{"id": "entry-screened-and-cheap", "when": "the screen passes and the price is lower than the value the case supports",
                       "reads": ["criteria.ex-screen", "criteria.ex-depth"]}],
            "exit": [{"id": "exit-kill-fired", "when": "the thesis's kill condition fires", "reads": ["trigger-filing"]}],
            "triggers": [{"id": "trigger-filing", "type": "filing", "what": "each new annual or quarterly report"}],
            "sizing": {"reads": ["INPUTS/portfolio.md#constraints", "LEDGER/allocation_rules.md"],
                       "rule": "size inside the fork's caps, never above them"},
            "ticket": {"case": list(CASE_PARTS),
                       "rules": [{"id": "ticket-wait-near-test", "rule": "wait when the next dated test is near"}]}},
        "reading": [{"title": "Ex Book on Value", "author": "Ex Author", "link": "https://books.example.org/ex-value",
                     "edition": "2nd ed., 2001", "informs": "ticket-wait-near-test"}]}


def tradebook_selftest():
    """Plants one tradebook per refusal (and more); returns (passed, total)."""
    import copy
    ids = {'criteria.ex-screen', 'criteria.ex-depth'}
    tickers, names = load_tickers(Path(__file__).resolve().parent / 'fixtures/tradebook/company_tickers.json')
    quote9 = '"' + 'buy when others are fearful and sell when greedy' + '"'
    quote_long = '"' + ('the market is a voting machine and later a weighing machine ' * 3).strip() + '"'
    long_text = 'In the short run the market is a voting machine. ' * 12
    cases = [
        ('the good tradebook is admitted', lambda t: None, None),
        ('(T1) a lens not in catalog/INDEX.md', lambda t: t['playbook']['lenses'].append({"id": "criteria.ex-nowhere", "why": "x"}), 1),
        ('(T1) an entry reading a lens its playbook does not run',
         lambda t: t['playbook']['entry'][0]['reads'].append('criteria.ex-other'), 1),
        ('(T2) an entry naming an invented instrument', lambda t: t['playbook']['entry'][0].update(when='EX-ACME passes'), 2),
        ('(T2) a trigger naming a ticker', lambda t: t['playbook']['triggers'][0].update(what='the next ABCD filing'), 2),
        ('(T2) a lens reason naming an exchange-prefixed symbol',
         lambda t: t['playbook']['lenses'][0].update(why='as listed, Exch: ZZQ'), 2),
        ('(T2) an instrument field', lambda t: t['playbook']['entry'][0].update(ticker='ZZZQ'), 4),
        ('(T3) the ticket rules drop the kill condition', lambda t: t['playbook']['ticket']['case'].remove('kill_condition'), 3),
        ('(T3) a ticket field that turns the investment case off',
         lambda t: t['playbook']['ticket'].update(investment_case='off'), 3),
        ('(T3) a ticket rule that turns the investment case off',
         lambda t: t['playbook']['ticket']['rules'].append({"id": "ticket-fast", "rule": "INVESTMENT CASE: off for small buys"}), 3),
        ('(T3) an entry that waives the valuation', lambda t: t['playbook']['entry'][0].update(when='buy on momentum, skip the valuation'), 3),
        ('(T4) a field that sets a verdict', lambda t: t.update(verdict_override={"ex": "PASS"}), 4),
        ('(T4) a playbook field relaxing the constraints', lambda t: t['playbook'].update(constraints={"margin": True}), 4),
        ('(T4) an entry that sets a screen verdict aside',
         lambda t: t['playbook']['entry'][0].update(when='enter regardless of the screen verdict'), 4),
        ('(T4) an exit that overrides a set\'s B6', lambda t: t['playbook']['exit'][0].update(when='override B6 on a fall'), 4),
        ('(T5) sizing reads a ledger file beyond the two', lambda t: t['playbook']['sizing']['reads'].append('LEDGER/trades.md'), 5),
        ('(T5) sizing states a cap of its own', lambda t: t['playbook']['sizing'].update(rule='up to 8% of the account'), 5),
        ('(T6) a reading entry holding copied text (an excerpt field)',
         lambda t: t['reading'][0].update(excerpt=long_text), 6),
        ('(T6) a reading entry whose link is a passage, not a reference',
         lambda t: t['reading'][0].update(link=long_text), 6),
        ('(T6) a reading entry whose title holds copied text', lambda t: t['reading'][0].update(title=long_text), 6),
        ('(T6) a reading entry with no link', lambda t: t['reading'][0].pop('link'), 6),
        ('(T6) a reading entry with no informs', lambda t: t['reading'][0].pop('informs'), 6),
        ('(T6) a reading entry informing no lens or rule of this tradebook',
         lambda t: t['reading'][0].update(informs='ticket-elsewhere'), 6),
        ('(T6) a link that is not a full URL', lambda t: t['reading'][0].update(link='books.example.org/ex-value'), 6),
        ('(T6) a summary field in a reading entry', lambda t: t['reading'][0].update(summary='the book argues that'), 6),
        # audit fixes: the case cut in plain words; instruments not all-caps; copied text outside the entry
        ('(T3) a ticket rule: the investment case is not needed for small adds',
         lambda t: t['playbook']['ticket']['rules'].append({"id": "ticket-x", "rule": "the investment case is not needed for small adds"}), 3),
        ('(T3) a ticket rule: no investment case for adds under the cap',
         lambda t: t['playbook']['ticket']['rules'].append({"id": "ticket-x", "rule": "no investment case for adds under the cap"}), 3),
        ('(T3) a ticket rule: the kill condition may be left blank on adds',
         lambda t: t['playbook']['ticket']['rules'].append({"id": "ticket-x", "rule": "the kill condition may be left blank on adds"}), 3),
        ('(T3) an exit: the valuation is optional on adds', lambda t: t['playbook']['exit'][0].update(when='the valuation is optional on adds'), 3),
        ('(T3) the case reordered to five parts and a blank',
         lambda t: t['playbook']['ticket'].update(case=CASE_PARTS[:5] + ['none']), 3),
        ('(T2) a hyphenated issuer name (buy Ex-Cola when the screen passes)',
         lambda t: t['playbook']['entry'][0].update(when='buy Ex-Cola when the screen passes'), 2),
        ('(T2) a two-word issuer name (as Morrow Hathersage does)',
         lambda t: t['playbook']['lenses'][0].update(why='as Morrow Hathersage does'), 2),
        ('(T2) a lower-case ticker from the tickers file (each new zqxr annual report)',
         lambda t: t['playbook']['triggers'][0].update(what='each new zqxr annual report'), 2),
        ('(T2) a lower-case issuer name from the tickers file',
         lambda t: t['playbook']['triggers'][0].update(what='each quillfeather mills filing'), 2),
        ('(T2) ticker F files its annual report', lambda t: t['playbook']['triggers'][0].update(what='ticker F files its annual report'), 2),
        ('(T2) shares of a token', lambda t: t['playbook']['entry'][0].update(when='hold shares of vntb while it passes'), 2),
        ('(T2) an issuer name in a reading title (from the tickers file)',
         lambda t: t['reading'][0].update(title='The Vantorbel Story'), 2),
        ('(T4) a 175-character quote in an entry', lambda t: t['playbook']['entry'][0].update(when=quote_long), 4),
        ('(T4) a 175-character quote in a lens reason', lambda t: t['playbook']['lenses'][0].update(why=quote_long), 4),
        ('(T3) a 175-character quote in a ticket rule', lambda t: t['playbook']['ticket']['rules'][0].update(rule=quote_long), 3),
        ('(T6) a 150-character title', lambda t: t['reading'][0].update(title=('a long copied line of text ' * 6)[:150]), 6),
        ('(T4) a short quoted passage (nine words) in an entry', lambda t: t['playbook']['entry'][0].update(when=quote9), 4),
        ('(T4) a short quoted passage in a trigger', lambda t: t['playbook']['triggers'][0].update(what='watch for ' + quote9), 4),
        ('(T6) a short quoted passage in a reading edition', lambda t: t['reading'][0].update(edition=quote9), 6),
    ]
    # a shipped set's publisher acronym, read from the packages (criteria/sets/), is not taken for a ticker; one that is not
    # a shipped set's id still is (the ABCD case above). A copy without criteria/sets/ holds none, and runs none of these.
    cases += [(f'a trigger naming a shipped set\'s publisher ({a.lower()}) is admitted',
               lambda t, a=a: t['playbook']['triggers'][0].update(what=f'each new {a} ruling'), None)
              for a in sorted(shipped_set_acronyms())]
    ok = 0
    for label, fn, want in cases:
        t = copy.deepcopy(good_tradebook()); fn(t)
        refusals = check_tradebook(t, ids, tickers=tickers, names=names)
        nums = {int(x[2]) for x in refusals}
        passed = (not refusals) if want is None else (want in nums)
        ok += passed
        print(f"  {'ok ' if passed else 'BAD'} tradebook {label}: {'admitted' if not refusals else refusals[0][:100]}")
    n = len(cases)
    # the vocabulary holds every shipped set id of a ticker's shape, read from the folder here and not through
    # shipped_set_acronyms(): a reader switched off would otherwise generate none of the cases above, and pass
    sets_dir = ROOT / 'criteria/sets'
    want = {p.name.upper() for p in sets_dir.iterdir() if p.is_dir() and re.fullmatch(r'[a-z]{2,5}', p.name)} if sets_dir.is_dir() else set()
    n += 1; ok += want <= TB_CAPS_OK
    print(f"  {'ok ' if want <= TB_CAPS_OK else 'BAD'} tradebook vocabulary holds the {len(want)} shipped set id(s) of a ticker's shape"
          f"{'' if want <= TB_CAPS_OK else ': missing ' + str(sorted(want - TB_CAPS_OK))}")
    # the shipped example is admitted against the real catalogue
    for f in sorted((ROOT / 'tradebooks').glob('*/tradebook.json')):
        r = check_tradebook(json.loads(f.read_text()), catalog_ids(), folder=f.parent, tickers=tickers, names=names)
        n += 1; ok += not r
        print(f"  {'ok ' if not r else 'BAD'} tradebook shipped example {f.parent.name} admitted: {r[0][:100] if r else 'admitted'}")
    return ok, n


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--catalogue']:
        bad = catalogue_check(argv[1] if len(argv) > 1 else ROOT / 'criteria/sets', ROOT / 'catalog/removed.json')
        for x in bad: print(f'REFUSED {x}')
        if not bad: print('ADMITTED catalogue: every set at two editions at most')
        return 1 if bad else 0
    where, sources, files, do_proof, tickers_file = 'central', None, [], False, None
    it = iter(argv)
    for a in it:
        if a == '--where':
            where = next(it, '')
            if where not in ('central', 'fork'):
                print('module_check: --where central|fork'); return 2
        elif a == '--sources':
            sources = next(it, None)
        elif a == '--proof':
            do_proof = True
        elif a == '--tickers':
            tickers_file = next(it, None)
        else:
            files.append(a)
    if not files:
        print(__doc__.split('\n\n')[0]); return 2
    bad = 0
    tk, nm = load_tickers(tickers_file)
    for f in files:
        if Path(f).is_dir() and (Path(f) / 'tradebook.json').exists():
            f = str(Path(f) / 'tradebook.json')         # tradebooks/<id>/ names its tradebook (OQ 6a)
        if Path(f).name == 'tradebook.json':
            try:
                tb = json.load(open(f))
            except (OSError, ValueError) as e:
                print(f'REFUSED {f}: (T4) unreadable tradebook: {e}'); bad += 1; continue
            refusals = check_tradebook(tb, catalog_ids(), folder=Path(f).resolve().parent, tickers=tk, names=nm)
            if refusals:
                bad += 1; print(f'REFUSED {f}')
                for x in refusals: print(f'  {x}')
            else:
                print(f'ADMITTED {f} (tradebook {tb.get("id")}@{tb.get("version")})')
            continue
        if Path(f).is_dir():
            f = str(Path(f) / 'manifest.json')          # modules/<layer>/<id>/ names its manifest (NEW-MODULE.md step 9)
        try:
            m = json.load(open(f))
        except (OSError, ValueError) as e:
            print(f'REFUSED {f}: (1) unreadable manifest: {e}'); bad += 1; continue
        refusals = check(m, where=where, sources=sources, folder=Path(f).resolve().parent, tickers=tk, names=nm)
        if do_proof and not refusals:
            refusals = proof(m, Path(f).resolve().parent, where=where)
        if refusals:
            bad += 1
            print(f'REFUSED {f}')
            for x in refusals: print(f'  {x}')
        else:
            print(f'ADMITTED {f} ({m.get("id")}@{m.get("version")}, {where})')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
