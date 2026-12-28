#!/usr/bin/env python3
"""/contribute's export (DESIGN.md §4.2 "Pushing back", steps 1-8; §4.3 gates 1, 3 and 6). Standard library only, no model.

Never pushes from the private copy: its history holds positions. It clones central fresh, outside the private copy, copies in
only what is named, and leaves a swept commit on a `contrib/` branch. Steps 9 and 10 (the push to the operator's public fork
of central, and `gh pr create --body-file`) are printed for the skill to run after the operator's yes.

  1. clones upstream fresh into --clone, a directory outside the private copy (refused inside it);
  2. sets the clone's user.name and user.email to the fork's, refusing unless the email is *@users.noreply.github.com (a
     fresh clone lacks /onboard q.1's local config; a personal global email is refused), and checks the commit's author and
     committer emails after it is made;
  3. refuses before anything is copied every path that is not of an exportable shape (SHAPES, an allow-list; FIXES only
     for a file upstream already holds); at any depth and in any case INPUTS, LEDGER, HISTORY, data, .git, TESTS/RUN_*,
     settings.local.json, .env* and other hidden names; a file with a `private: true` manifest in its folder or any above
     it; a path in §4.1's private column (leak-sweep.sh's DATA_RE and the NEW private paths); a `criteria/sets/**` value
     with `source: user-authored` or a manifest with `authority: user`; a `tradebooks/<id>/` or an `evals/runs/` entry absent from upstream;
     `catalog/INDEX.md`; `schemas/kinds.local.json`. For a finding: its pinned set version must be in upstream's catalogue
     and its company in upstream's maps (finding_check.py, run against the clone), and the operator's yes to the handle
     being shown beside that company and set (--yes-handle) is required;
  4. copies in only the named paths (a finding: its one draft, to findings/<set-id>@<version>/<company-key>/<as_of>.json),
     strips operational metadata by schema (a manifest's eval.baseline, source_commit, claim and build stamps), and refuses
     a run id (`RUN_<letter>-<date>`) or an eval run-dir date anywhere else. A figure's as_of stays;
     a new-info change passes new_info_check.py against the clone (no company added to a map, no per-company record);
  5. copies the fork's .leak-patterns into the clone's root with `private_fork: false`, keeping only the [exempt] lines whose
     file part matches only paths upstream holds, and none under findings/ (8c (ii)(a));
  6. installs scripts/git-hooks/pre-push and scripts/routine_scope_guard.py from the clone into its hooks folder, refusing
     if core.hooksPath is set or another pre-push hook is there;
  7. writes the PR title and body to files outside the clone, then sweeps them and every exported file in full with the
     clone's leak-sweep.sh and the fork's patterns: exit 0 required (exported paths only: central's company names would hit
     a contributor's [tickers] in the rest of the clone);
  8. commits on `contrib/<module-id>-<version>` (a finding: `contrib/finding-<set-id>-<version>-<company-key>-<as_of>`).

Usage:  python3 scripts/contribute.py --fork DIR --upstream URL|PATH --clone DIR --title T --body-file F
            (--module PATH ... | --finding COMPANY-KEY SET@VERSION [--yes-handle] | --new-info PATH ...)
        python3 scripts/contribute.py --selftest [--mutant NAME]     each planted leak refused at its gate, on a fixture template
          and fork; NAME: inputs-open, no-normalise, links-followed, any-shape, case-exact, parent-unread, fix-unheld
Exit:   0 the commit is made and swept (steps 9-10 printed) · 1 refused (the gate and the reason printed) · 2 usage
"""
import json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
NOREPLY = re.compile(r'^[^@\s]+@users\.noreply\.github\.com$')
RUN_ID = re.compile(r'\bRUN_[A-Z]+-\d{4}-\d{2}-\d{2}')
RUNDIR = re.compile(r'evals/runs/\d{4}-\d{2}-\d{2}')
MUTANT = None       # --selftest --mutant NAME: one rule switched off, and the selftest must fail
# the operator's own wherever they sit, whatever their case (this disk may ignore it)
PRIVATE_SEGMENTS = ('inputs', 'ledger', 'history', 'data', '.git', 'settings.local.json', 'operator.md',
                    'modules.lock.json')
EXT = r'\.(?:py|sh|js|md|json|jsonl|tsv|csv|txt|html|xml|yml|yaml)'
# what may leave a fork, by root and file shape; anything else is refused
SHAPES = tuple(re.compile(x) for x in (
    r'modules/(?:setup|input|criteria|reasoning|output)/[^/]+/.+' + EXT,
    r'criteria/.+' + EXT,
    r'maps/.+\.json',
    r'tradebooks/[^/]+/.+' + EXT,
    r'(?:profiles|schemas)/.+\.(?:json|md)',
    r'scripts/.+' + EXT,
    r'scripts/git-hooks/pre-push',
    r'\.claude/(?:skills|agents|hooks|commands)/.+' + EXT,
))
# a fix: only to a file upstream already holds
FIXES = tuple(re.compile(x) for x in (
    r'[A-Z][A-Za-z_-]*\.(?:md|example\.md)', r'modules/[^/]+\.md', r'(?:PROMPTS|RUNNERS|REFERENCE|design|catalog)/.+\.(?:md|json)',
    r'research/.+\.md', r'findings/.+\.json'))
NOT_COPIED = ('__pycache__', '.DS_Store')
STAMPS = ('source_commit', 'claimed_at', 'claim_stamp', 'built_at', 'build_stamp', 'built_by')


class Refused(Exception):
    def __init__(self, gate, msg):
        super().__init__(f'gate {gate}: {msg}')
        self.gate = gate


def git(*a, cwd=None, check=True, env=None):
    r = subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, env=env)
    if check and r.returncode:
        raise Refused(1, f'git {" ".join(a[:2])} failed: {r.stderr.strip()[:200]}')
    return r.stdout.strip()


def private_re():
    import module_check
    return module_check.PRIVATE_RE


def inside(p, root):
    p, root = Path(p).resolve(), Path(root).resolve()
    return p == root or root in p.parents


def files_under(fork, rel):
    """the files a named path holds, each as a normalised path from the fork's root: `./x`, `a/../x` and `x` are one name"""
    norm = os.path.normpath(rel) if MUTANT != 'no-normalise' else rel
    if os.path.isabs(norm) or norm == '..' or norm.startswith('..' + os.sep):
        raise Refused(1, f'{rel}: name a path inside the fork, from its root')
    p = Path(fork) / norm
    if p.is_file():
        found = [p]                                    # itself a link: refused below
    elif p.is_dir():
        found = [f for f in p.rglob('*') if f.is_symlink() or f.is_file()]
    else:
        raise Refused(1, f'{rel}: not in the fork')
    out = []
    for f in found:
        parts = f.relative_to(fork).parts
        if p.is_dir() and any(x in NOT_COPIED for x in f.relative_to(p).parts):
            continue
        if MUTANT != 'links-followed' and any(Path(fork, *parts[:i + 1]).is_symlink() for i in range(len(parts))):
            raise Refused(1, f'{"/".join(parts)}: a symbolic link; the file it points at may be private')
        out.append('/'.join(parts))
    return sorted(out)


def upstream_has(clone, rel):
    return bool(git('ls-tree', '-r', '--name-only', 'HEAD', '--', rel, cwd=clone, check=False))


def private_name(rel):
    """the private name a path holds, at any depth and in any case; '' when it holds none"""
    parts = rel.split('/')
    low = [x if MUTANT == 'case-exact' else x.casefold() for x in parts]       # casefold: `inputs/x` opens INPUTS/x
    for i, x in enumerate(low):
        if x in PRIVATE_SEGMENTS and not (MUTANT == 'inputs-open' and x == 'inputs'):
            return parts[i]
        if x.startswith('.') and not (i == 0 and x == '.claude'):              # .env, .env.local, any hidden file
            return parts[i]
        if x.startswith('run_') and 'tests' in low[:i]:
            return f'TESTS/{parts[i]}'
        if x in ('portfolio.md', 'prices.csv') or x.startswith('ledger-') or re.fullmatch(r'run_[a-z]{1,2}-.*\.(?:md|json)', x):
            return parts[i]                                                    # a private record under another folder
    return ''


LICENCE = 'LicenseRef-MITNC-1.0'
# a file's own licence line: the tag at the head of a line or comment, so a string that only quotes one is not read
SPDX = re.compile(rb'^[ \t]*(?:#|//|/\*+|\*|<!--|;|--)?[ \t]*SPDX-License-Identifier:[ \t]*([^\r\n]*?)[ \t]*(?:\*/|-->)?[ \t]*\r?$', re.M)


def content_gate(clone, rels):
    """what a file says, whatever its name: a private key, a licence that is not ours, or a map that its own export schema refuses
    (`position`, a note on a sale)"""
    import export_schema
    for rel in rels:
        if re.search(rb'-----BEGIN [A-Z ]*PRIVATE KEY-----', (clone / rel).read_bytes()):
            raise Refused(1, f'{rel}: a private key')
        for said in SPDX.findall((clone / rel).read_bytes()):
            if said.decode('utf-8', 'replace') != LICENCE and MUTANT != 'licence-unread':
                raise Refused(1, f'{rel}: its licence line says {said.decode("utf-8", "replace")!r}; a contribution comes in under {LICENCE}')
        if Path(rel).name.casefold() == 'manifest.json' and MUTANT != 'licence-unread':
            try:
                mj = json.loads((clone / rel).read_text())
            except ValueError:
                mj = None                                  # private_above has read it already
            if isinstance(mj, dict) and mj.get('licence', LICENCE) != LICENCE:
                raise Refused(1, f'{rel}: licence {mj["licence"]!r}; a contribution comes in under {LICENCE}')
        if MUTANT == 'map-unread' or not rel.startswith('maps/') or not rel.endswith('.json'):
            continue
        try:
            m = json.loads((clone / rel).read_text())
        except ValueError as e:
            raise Refused(1, f'{rel}: not JSON ({e})')
        beside = [json.loads(f.read_text()) for f in sorted((clone / rel).parent.glob('*.json')) if f != clone / rel]
        if isinstance(m, dict) and m.get('schema') == 'Universe/1':
            if not upstream_has(clone, rel) or git('diff', '--name-only', 'HEAD', '--', rel, cwd=clone, check=False):
                raise Refused(1, f'{rel}: a company list is the maintainer\'s to add; export the map alone')
            continue
        lists = [u for u in beside if isinstance(u, dict) and u.get('schema') == 'Universe/1']
        if not lists:
            raise Refused(1, f'{rel}: no declared company list (Universe/1) beside it upstream, so the map cannot be checked')
        tried = [export_schema.check_file(str(clone / rel), u) for u in lists]
        if all(tried):
            raise Refused(1, f'{rel}: export_schema.py: ' + '; '.join(min(tried, key=len)[:3]))


def exportable(clone, rel):
    if MUTANT == 'any-shape' or any(r.fullmatch(rel) for r in SHAPES):
        return True
    return any(r.fullmatch(rel) for r in FIXES) and (MUTANT == 'fix-unheld' or upstream_has(clone, rel))


def private_above(fork, rel):
    """every manifest.json in the file's folder or above it (its own included): none may mark it private"""
    parts = rel.split('/')
    for i in range(len(parts) - 1, -1, -1):
        d = Path(fork, *parts[:i])
        for m in sorted(x for x in d.iterdir() if x.name.casefold() == 'manifest.json' and x.is_file()):
            if MUTANT == 'parent-unread' and m != Path(fork) / rel:
                continue
            where = m.relative_to(fork).as_posix()
            try:
                mj = json.loads(m.read_text(errors='replace'))
            except ValueError:
                mj = None
            if not isinstance(mj, dict):
                raise Refused(1, f'{rel}: unreadable manifest {where}')
            if mj.get('private', False) is not False:
                raise Refused(1, f'{rel}: the module is private: true ({where})')
            criteria = mj.get('criteria')
            if (isinstance(criteria, dict) and criteria.get('authority') == 'user') or mj.get('authority') == 'user':
                raise Refused(1, f'{rel}: an authority: user set never leaves the fork ({where})')


def refuse_private(fork, clone, rels):
    """step 3: the allow-list and §4.1's private column, read from paths and manifests before anything is copied"""
    pre = re.compile(private_re().pattern, re.I)
    for rel in rels:
        low = rel.casefold()
        hit = private_name(rel)
        if hit:
            raise Refused(1, f'{rel} is private data: nothing named {hit} leaves the fork, at any depth')
        if pre.match(rel):
            raise Refused(1, f'{rel} is private data (§4.1, DATA_RE)')
        if low == 'catalog/index.md':
            raise Refused(1, 'catalog/INDEX.md is regenerated by central, never contributed')
        if low == 'schemas/kinds.local.json':
            raise Refused(1, 'schemas/kinds.local.json: a fork\'s own kind reaches central only with its first graduating module')
        m = re.match(r'(.*?evals/runs/[^/]+)/', rel, re.I)
        if m and not upstream_has(clone, m.group(1)):
            raise Refused(1, f'{m.group(1)}: a fork-built eval run (absent upstream) never leaves the fork')
        m = re.match(r'(tradebooks/[^/]+)/', rel, re.I)
        if m and not upstream_has(clone, m.group(1)):
            raise Refused(1, f'{m.group(1)}: a tradebook absent upstream is the fork\'s own')
        if not exportable(clone, rel):
            raise Refused(1, f'{rel}: not an exportable path (the allow-list in contribute.py names the roots and file shapes)')
        private_above(fork, rel)
        if low.startswith('criteria/sets/') and re.search(r'"source"\s*:\s*"user-authored"',
                                                          (Path(fork) / rel).read_text(errors='replace')):
            raise Refused(1, f'{rel}: a user-authored value never leaves the fork')


def strip_metadata(dst, rel):
    """step 4: strip operational metadata by schema; refuse what cannot be stripped deterministically"""
    p = Path(dst) / rel
    text = p.read_text(errors='replace')
    if rel.endswith('.json'):
        try:
            j = json.loads(text)
        except ValueError:
            j = None
        if isinstance(j, dict):
            def scrub(x):
                if isinstance(x, dict):
                    return {k: scrub(v) for k, v in x.items() if k not in STAMPS}
                if isinstance(x, list):
                    return [scrub(v) for v in x]
                return x
            had = json.dumps(j)
            j = scrub(j)
            if rel.endswith('manifest.json') and isinstance(j.get('eval'), dict) and j['eval'].get('baseline'):
                j['eval']['baseline'] = None             # an eval run-dir date: the maintainer sets the baseline at merge
            new = json.dumps(j, indent=1, ensure_ascii=False) + '\n'
            if json.dumps(j) != had:                 # nothing stripped: the file's own bytes stay, no reformatting in the PR
                p.write_text(new)
                text = new
    for i, line in enumerate(text.splitlines(), 1):
        if RUN_ID.search(line) or RUNDIR.search(line):
            raise Refused(1, f'{rel}:{i}: operational metadata (a run id or an eval run-dir date): {line.strip()[:80]}')


def clean_patterns(fork, clone):
    """step 5: the fork's patterns, private_fork: false, [exempt] lines kept only for upstream files and none under findings/"""
    src = Path(fork) / '.leak-patterns'
    if not src.exists():
        raise Refused(2, 'the fork has no .leak-patterns: nothing can be swept, and unknown is not clean')
    up = git('ls-tree', '-r', '--name-only', 'HEAD', cwd=clone).splitlines()
    out, sec = [], None
    for line in src.read_text().splitlines():
        s = line.strip()
        if s.startswith('['):
            sec = s
        elif sec == '[scope]' and s.startswith('private_fork:'):
            line = 'private_fork: false'
        elif sec == '[exempt]' and '::' in s and not s.startswith('#'):
            f = s.split('::', 1)[0]
            try:
                hits = [u for u in up if re.search(f, './' + u) or re.search(f, u)]
            except re.error:
                hits = []
            if not hits or any(h.startswith('findings/') for h in hits) or 'findings/' in f:
                continue
        out.append(line)
    (Path(clone) / '.leak-patterns').write_text('\n'.join(out) + '\n')


def install_hooks(clone):
    """step 6"""
    if git('config', '--get', 'core.hooksPath', cwd=clone, check=False):
        raise Refused(6, 'core.hooksPath is set: the pre-push hook would not run')
    hd = Path(clone) / git('rev-parse', '--git-path', 'hooks', cwd=clone)
    hd.mkdir(parents=True, exist_ok=True)
    pp = hd / 'pre-push'
    if pp.exists():
        raise Refused(6, f'another pre-push hook is installed ({pp}): merge the two by hand')
    for s, d in (('scripts/git-hooks/pre-push', 'pre-push'), ('scripts/routine_scope_guard.py', 'routine_scope_guard.py')):
        if not (Path(clone) / s).exists():
            raise Refused(6, f'{s} missing from upstream: the push cannot be walled')
        shutil.copy(Path(clone) / s, hd / d)
        os.chmod(hd / d, 0o755)


def sweep(clone, rels, pr_dir, fork):
    """step 7: every exported file in full, and the PR title and body, with the clone's leak-sweep.sh"""
    with tempfile.TemporaryDirectory() as st:
        for rel in rels:
            (Path(st) / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(Path(clone) / rel, Path(st) / rel)
        for f in ('PR_TITLE.txt', 'PR_BODY.md'):
            shutil.copy(Path(pr_dir) / f, Path(st) / f)
        (Path(st) / 'COMMIT_AUTHOR.txt').write_text(git('config', 'user.name', cwd=clone) + '\n')   # published with the commit
        # the key the fork's OPERATOR.md names is looked for too: neither the clone nor the staging folder holds that file
        r = subprocess.run(['bash', str(Path(clone) / 'scripts/leak-sweep.sh'), st], capture_output=True, text=True,
                           cwd=st, env=dict(os.environ, LEAK_OPERATOR_MD='' if MUTANT == 'operator-unread' else str(Path(fork) / 'OPERATOR.md')))
        if r.returncode:
            hits = [l for l in r.stdout.splitlines() if l.startswith('./')][:5]
            raise Refused(3, f'leak-sweep.sh exit {r.returncode}: ' + ('; '.join(hits) or r.stdout.strip()[-200:]))


def export(fork, upstream, clone, title, body, modules=(), finding=None, yes_handle=False, new_info=(), out=print):
    fork, clone = Path(fork).resolve(), Path(clone).resolve()
    if inside(clone, fork):
        raise Refused(1, f'the clone {clone} is inside the private copy: clone outside it')
    if clone.exists() and any(clone.iterdir()):
        raise Refused(1, f'{clone} is not empty')
    email = git('config', 'user.email', cwd=fork, check=False)
    name = git('config', 'user.name', cwd=fork, check=False) or 'contributor'
    if not NOREPLY.match(email or ''):
        raise Refused(1, f'the fork\'s git email ({email or "unset"}) is not a GitHub no-reply address: set '
                         'user.email to <id>+<handle>@users.noreply.github.com (/onboard q.1)')
    if finding and not yes_handle:
        raise Refused(1, f'the PR will show your GitHub handle beside {finding[0]} and {finding[1]}: rerun with --yes-handle '
                         'once you have said yes (8c (ii)(a))')
    git('clone', '-q', str(upstream), str(clone))                                         # step 1
    git('config', 'user.email', email, cwd=clone); git('config', 'user.name', name, cwd=clone)   # step 2
    rels, dests = [], []
    if modules or new_info:
        for m in list(modules) + list(new_info):
            rels += files_under(fork, m)
        refuse_private(fork, clone, rels)                                                     # step 3
        for rel in rels:                                                                      # step 4
            (clone / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(fork / rel, clone / rel)
            strip_metadata(clone, rel)
        dests = rels
        if new_info:
            import new_info_check
            with tempfile.TemporaryDirectory() as base:
                subprocess.run(['git', 'archive', 'HEAD', '-o', f'{base}/u.tar'], cwd=clone, check=True)
                subprocess.run(['tar', 'xf', f'{base}/u.tar', '-C', base], check=True)
                bad, _ = new_info_check.check(base, clone, rels)
            if bad:
                raise Refused(1, 'new-info: ' + '; '.join(bad))
        content_gate(clone, rels)
    if finding:
        key, sv = finding
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.-]*', key) or not re.fullmatch(r'[a-z0-9][a-z0-9+-]*@\d+\.\d+\.\d+', sv):
            raise Refused(1, f'{key} {sv}: a company key and a set@version, never a path')
        draft =fork / 'data/findings-drafts' / sv / f'{key}.json'
        if not draft.exists():
            raise Refused(1, f'no draft at {draft.relative_to(fork)} (/contribute --finding drafts it there first)')
        import finding_check
        f = json.loads(draft.read_text())
        dest = f'findings/{sv}/{key}/{f.get("as_of")}.json'
        bad = finding_check.check(f, path=dest, maps=clone / 'maps', root=clone / 'criteria/sets')
        if bad:
            raise Refused(1, 'finding_check.py: ' + '; '.join(bad))
        if (clone / dest).exists():
            raise Refused(1, f'{dest} is already in central: a second file with the same as_of is refused')
        (clone / dest).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(draft, clone / dest)
        dests = [dest]
    if not dests:
        raise Refused(1, 'nothing named to export')
    clean_patterns(fork, clone)                                                               # step 5
    install_hooks(clone)                                                                      # step 6
    pr = Path(str(clone) + '.pr')                                                             # step 7
    pr.mkdir(exist_ok=True)
    (pr / 'PR_TITLE.txt').write_text(title + '\n')
    shutil.copy(body, pr / 'PR_BODY.md')
    sweep(clone, dests, pr, fork)
    if finding:                                                                               # step 8
        k, sv = finding
        sid, ver = sv.split('@')
        branch = f'contrib/finding-{sid}-{ver}-{k}-{json.loads((clone / dests[0]).read_text())["as_of"]}'
    else:
        mf = next((clone / r for r in dests if r.endswith('manifest.json')), None)
        mj = json.loads(mf.read_text()) if mf else {}
        branch = f'contrib/{mj.get("id") or Path(dests[0]).parts[0]}-{mj.get("version") or "new-info"}'
    git('checkout', '-q', '-b', branch, cwd=clone)
    git('add', '--', *dests, cwd=clone)
    git('commit', '-q', '-m', title, cwd=clone)
    ae, ce = git('log', '-1', '--format=%ae %ce', cwd=clone).split()
    if not (NOREPLY.match(ae) and NOREPLY.match(ce)):
        raise Refused(1, f'the export commit\'s author or committer email is not a no-reply address ({ae}, {ce})')
    out(f'EXPORTED {len(dests)} file(s) on {branch} in {clone}')
    out(f'  step 9:  git -C {clone} push -u <your public fork of central> {branch}')
    out(f'  step 10: gh pr create --repo <central> --head <you>:{branch} --title "$(cat {pr}/PR_TITLE.txt)" '
        f'--body-file {pr}/PR_BODY.md')
    return branch


# ------------------------------------------------------------------ the fixture template and fork, and the self-test
TPL_PARTS = ('scripts', 'criteria', 'schemas', 'LICENSE')


def build_fixture(td, template_root=HERE.parent):
    """an upstream (a bare repo built from the template's checker parts, plus an invented map and module) and a private fork"""
    td = Path(td)
    up_w = td / 'up-work'
    up_w.mkdir()
    for p in TPL_PARTS:
        s = Path(template_root) / p
        (shutil.copytree(s, up_w / p, ignore=shutil.ignore_patterns('__pycache__', 'runs', 'fixtures', 'skill-evals')) if s.is_dir()
         else shutil.copy(s, up_w / p))
    # the one fixture folder kept: an [exempt] line reading findings/ matches it upstream, so only its rule drops the line
    shutil.copytree(Path(template_root) / 'scripts/fixtures/findings', up_w / 'scripts/fixtures/findings')
    (up_w / 'maps').mkdir()
    shutil.copy(Path(template_root) / 'scripts/fixtures/findings/maps/ex-domain-tools.json', up_w / 'maps/ex-domain-tools.json')
    shutil.copy(Path(template_root) / 'scripts/fixtures/export_schema/universe.json', up_w / 'maps/ex-list.universe.json')
    fx = up_w / 'criteria/tests/fixtures-central.md'
    fx.parent.mkdir(parents=True, exist_ok=True)
    fx.write_text('# A central fixture naming EXFIX, an invented company central holds research on\n')
    env = dict(os.environ, GIT_AUTHOR_NAME='central', GIT_AUTHOR_EMAIL='central@users.noreply.github.com',
               GIT_COMMITTER_NAME='central', GIT_COMMITTER_EMAIL='central@users.noreply.github.com')
    for a in (['init', '-q', '-b', 'main'], ['add', '-A'], ['commit', '-q', '-m', 'central']):
        subprocess.run(['git', *a], cwd=up_w, check=True, env=env, capture_output=True)
    up = td / 'up.git'
    subprocess.run(['git', 'clone', '-q', '--bare', str(up_w), str(up)], check=True)
    fork = td / 'fork'
    subprocess.run(['git', 'clone', '-q', str(up), str(fork)], check=True)
    git('config', 'user.email', '1234+ex-handle@users.noreply.github.com', cwd=fork)
    git('config', 'user.name', 'ex-handle', cwd=fork)
    (fork / 'INPUTS').mkdir()
    (fork / 'INPUTS/portfolio.md').write_text('| ZZQXV | 40 |\n')
    (fork / 'INPUTS/prices.csv').write_text('ZZQXV,2026-01-02,40,\n')
    mod = fork / 'modules/input/ex-notes'
    mod.mkdir(parents=True)
    (mod / 'manifest.json').write_text(json.dumps({"id": "input.ex-notes", "version": "0.1.0", "layer": "input", "kind": "news",
                                                   "private": False, "source_commit": "abc123",
                                                   "eval": {"dir": "evals/", "baseline": "runs/2099-01-05-baseline",
                                                            "mutants": []}}, indent=1))
    (mod / 'notes.py').write_text('# reads a public feed; every value invented\nprint("ok")\n')
    (fork / '.leak-patterns').write_text('[scope]\nprivate_fork: true\n[tickers]\nZZQXV\nEXFIX\n[names]\nacct[ ._-]?x?4321\n'
                                         '[exempt]\ncriteria/tests/fixtures-central\\.md::EXFIX\n'
                                         'findings/::EX-CO12\n')
    d = fork / 'data/findings-drafts/dic-screen@0.1.0'
    d.mkdir(parents=True)
    shutil.copy(Path(template_root) / 'scripts/fixtures/findings/findings/dic-screen@0.1.0/EX-CO12/2099-03-31.json',
                d / 'EX-CO12.json')
    body = td / 'body.md'
    body.write_text('Adds an invented notes module.\n')
    return up, fork, body


def copy_fixture(template, td):
    """one case's own copy; the export reads the checkers from its clone, never from the fork, so those are not copied"""
    fork = str(Path(template) / 'fork')
    unread = lambda d, names: [n for n in names if d == fork and n in ('scripts', 'criteria', 'schemas')]
    for name in ('up.git', 'fork', 'body.md'):
        s = Path(template) / name
        shutil.copytree(s, Path(td) / name, symlinks=True, ignore=unread) if s.is_dir() else shutil.copy(s, Path(td) / name)
    return Path(td) / 'up.git', Path(td) / 'fork', Path(td) / 'body.md'


def selftest():
    ok = n = 0
    cases = []
    def case(label, setup, kw, want_gate, needle=None):
        cases.append((label, setup, kw, want_gate, needle))
    M = {'modules': ['modules/input/ex-notes']}
    Fd = {'finding': ('EX-CO12', 'dic-screen@0.1.0'), 'yes_handle': True}
    w = lambda rel, s: (lambda fork: (Path(fork) / rel).parent.mkdir(parents=True, exist_ok=True) or (Path(fork) / rel).write_text(s))
    case('a module exports: swept, committed on contrib/input.ex-notes-0.1.0, its baseline and source_commit stripped',
         None, M, None)
    case('a module named by a roundabout path exports as itself', None, {'modules': ['modules/../modules/input/ex-notes']}, None)
    case('a contributor whose [tickers] include a central fixture\'s name (EXFIX) exports cleanly', None, M, None)
    case('a ticker in a fixture of the module (gate 3)', w('modules/input/ex-notes/fixture.md', 'ZZQXV 40 shares\n'), M, 3, 'ZZQXV')
    case('a run-id field (gate 1)', w('modules/input/ex-notes/notes.md', 'source_run: RUN_W-2099-01-05\n'), M, 1, 'run id')
    case('a fork\'s eval bundle holding a portfolio copy (gate 1)',
         w('modules/input/ex-notes/evals/runs/2099-01-05/book.md', '| ZZQXV | 40 |\n'), M, 1, 'eval run')
    case('a personal global git email (gate 1)', lambda fork: git('config', 'user.email', 'jane@example.com', cwd=fork), M, 1,
         'no-reply')
    case('an account suffix in a comment (gate 3)', w('modules/input/ex-notes/notes.py', '# paid from acct x4321\n'), M, 3,
         'acct')
    os.environ['EXFIX_KEY'] = 'exk_' + 'EXAMPLEonly' * 3           # invented: the value the case below looks for
    case('the value of the key the fork\'s OPERATOR.md names, in a module (gate 3)',
         lambda fork: (w('OPERATOR.md', 'api_key_from: env:EXFIX_KEY\n')(fork),
                       w('modules/input/ex-notes/notes.md', os.environ['EXFIX_KEY'] + '\n')(fork)), M, 3, 'notes.md')
    case('a commit author name the patterns list (gate 3)', lambda fork: (git('config', 'user.name', 'acct 4321', cwd=fork)), M, 3, 'COMMIT_AUTHOR')
    case('a private: true module (gate 1)', w('modules/input/ex-notes/manifest.json',
                                             json.dumps({"id": "input.ex-notes", "version": "0.1.0", "private": True})), M, 1,
         'private: true')
    case('a private data path named (gate 1)', None, {'modules': ['INPUTS/portfolio.md']}, 1, 'private data')
    case('the price file named (gate 1)', None, {'modules': ['INPUTS/prices.csv']}, 1, 'private data')
    plain = w('INPUTS/prices-old.csv', 'date,close\n2026-01-02,40\n')          # no pattern hits it: only gate 1 can refuse
    for path in ('INPUTS/prices-old.csv', './INPUTS/prices-old.csv', 'inputs/prices-old.csv', 'modules/../INPUTS/prices-old.csv'):
        # its own spelling is written too: a case-sensitive disk (Linux) has no inputs/ beside INPUTS/
        case(f'{path} named (gate 1)', lambda fork, p=path: (plain(fork), w(p.replace('modules/../', ''), 'date,close\n')(fork)),
             {'modules': [path]}, 1, 'private data')
    case('a symbolic link in a module to a private file (gate 1)',
         lambda fork: (plain(fork), os.symlink('../../../INPUTS/prices-old.csv', Path(fork) / 'modules/input/ex-notes/seed.csv')), M, 1,
         'symbolic link')
    case('a path outside the fork (gate 1)', None, {'modules': ['../body.md']}, 1, 'inside the fork')
    case('a set-scoped finding exports to findings/dic-screen@0.1.0/EX-CO12/2099-03-31.json', None, Fd, None)
    case('a finding without the yes to the handle being shown', None, {'finding': Fd['finding']}, 1, 'handle')
    case('a finding on a company the contributor\'s own patterns name, an [exempt] line under findings/ dropped (gate 3)',
         lambda fork: (Path(fork) / '.leak-patterns').write_text(
             (Path(fork) / '.leak-patterns').read_text().replace('[names]\n', '[names]\nEX-CO12\n')), Fd, 3, 'EX-CO12')
    case('a finding whose company central\'s maps do not hold', lambda fork: (Path(fork) / 'data/findings-drafts/dic-screen@0.1.0/EX-CO12.json').write_text(
         (Path(fork) / 'data/findings-drafts/dic-screen@0.1.0/EX-CO12.json').read_text().replace('"EX-CO12"', '"EX-CO98"')),
         Fd, 1, 'finding_check')
    case('a new-info change adding a company to a map (gate 1)',
         lambda fork: (Path(fork) / 'maps/ex-domain-tools.json').write_text(json.dumps({"domain": "ex-domain-tools",
             "companies": [{"key": "EX-CO12"}, {"key": "EX-CO3"}, {"key": "EX-CO77"}]})),
         {'new_info': ['maps/ex-domain-tools.json']}, 1, 'adds EX-CO77')
    case('a new-info change carrying a per-company record (gate 1)',
         w('maps/companies/EX-CO3.json', json.dumps({"company": "EX-CO3", "revenue": 90})),
         {'new_info': ['maps/companies/EX-CO3.json']}, 1, 'per-company')
    case('a clone inside the private copy', None, dict(M, _clone_inside=True), 1, 'inside the private copy')
    case('core.hooksPath set (gate 6)', None, dict(M, _hookspath=True), 6, 'hooksPath')
    notes = 'modules/input/ex-notes'
    mine = 'date,close\n2026-01-02,40\n'
    for rel, needle in ((f'{notes}/fixtures/INPUTS/seed.csv', 'private data'), (f'{notes}/fixtures/inputs/seed.csv', 'private data'),
                        (f'{notes}/Ledger/trades.md', 'private data'), (f'{notes}/a/b/history/x.json', 'private data'),
                        (f'{notes}/TESTS/run_w.md', 'private data'), (f'{notes}/.env', 'private data'),
                        (f'{notes}/.ENV.local', 'private data'), (f'{notes}/.git/config', 'private data'),
                        (f'{notes}/.claude/settings.local.json', 'private data'), (f'{notes}/Data/x.json', 'private data'),
                        (f'{notes}/seed.sqlite', 'not an exportable'), ('TESTS/notes.md', 'not an exportable'),
                        ('notes/plan.md', 'not an exportable'), ('modules/loose/a.py', 'not an exportable'),
                        ('PLAN.md', 'not an exportable'), ('research/screened/companies.tsv', 'not an exportable'),
                        ('research/notes.md', 'not an exportable'), ('schemas/modules.lock.json', 'private data'),
                        (f'{notes}/Operator.md', 'private data')):
        case(f'{rel} in the fork (gate 1)', w(rel, mine), {'modules': [notes if rel.startswith(notes) else rel]}, 1, needle)
    for rel in ('.git/config', '.claude/settings.local.json', '.env', 'TESTS/RUN_W.md'):
        case(f'{rel} named (gate 1)', None if rel.startswith('.git/') else w(rel, mine), {'modules': [rel]}, 1, 'private data')
    for what, said, needle in (('private: true', '{"private": true}', 'private: true'),
                               ('private: "true"', '{"private": "true"}', 'private: true'),
                               ('authority: user', '{"authority": "user"}', 'authority: user')):
        case(f'a file below a manifest saying {what}, the file named alone (gate 1)',
             lambda fork, b=said: (w(f'{notes}/manifest.json', b)(fork), w(f'{notes}/src/a.py', 'x = 1\n')(fork)),
             {'modules': [f'{notes}/src/a.py']}, 1, needle)
    case('a private manifest above a nearer public one (gate 1)',
         lambda fork: (w(f'{notes}/manifest.json', '{"private": true}')(fork), w(f'{notes}/f/manifest.json', '{}')(fork)),
         {'modules': [f'{notes}/f']}, 1, 'private: true')

    ex = Path(__file__).resolve().parent / 'fixtures/export_schema'
    good = json.loads((ex / 'map_good.json').read_text())
    def bad_map(**kv):
        return json.dumps({**good, 'companies': [{**good['companies'][0], **kv}] + good['companies'][1:]})
    at = 'maps/ex-good.json'
    case('a map its schema admits, the company list upstream, exports', w(at, json.dumps(good)), {'modules': [at]}, None)
    case('a map holding a position (gate 1)', w(at, bad_map(position='400 shares')), {'modules': [at]}, 1, 'export_schema')
    f0 = dict(good['companies'][0]['facts'][0], superseded='2099-01-01', superseded_by='my position 400 shares, sold')
    case('a map whose fact notes a sale (gate 1)', w(at, bad_map(facts=[f0] + good['companies'][0]['facts'][1:])), {'modules': [at]}, 1, 'export_schema')
    case('a private key under an ordinary name (gate 1)', w(f'{notes}/fixtures/k.txt', '-----BEGIN RSA ' + 'PRIVATE KEY-----\nx\n'), {'modules': [notes]}, 1, 'private key')
    spdx = 'SPDX-License-' 'Identifier: '
    case('a vendored file under another licence (gate 1)', w(f'{notes}/notes.py', f'# {spdx}GPL-3.0-only\nprint("ok")\n'), {'modules': [notes]}, 1, 'licence')
    case('a file under our licence exports', w(f'{notes}/notes.py', f'# {spdx}LicenseRef-MITNC-1.0\nprint("ok")\n'), {'modules': [notes]}, None)
    case('a manifest under another licence (gate 1)', w(f'{notes}/manifest.json', json.dumps({"id": "input.ex-notes", "version": "0.1.0", "licence": "MIT"})), {'modules': [notes]}, 1, 'licence')
    for rel in (f'{notes}/fixtures/portfolio.md', f'{notes}/prices.csv', f'{notes}/RUN_S-2026-01-02.md', f'{notes}/ledger-2026/x.md'):
        case(f'{rel} in the fork (gate 1)', w(rel, mine), {'modules': [notes]}, 1, 'private data')

    def run(numbered):
        label, setup, kw, want, needle = numbered[1]
        with tempfile.TemporaryDirectory() as td:
            up, fork, body = copy_fixture(template, td)
            if setup:
                setup(fork)
            kw = dict(kw)
            clone = Path(fork) / 'export' if kw.pop('_clone_inside', False) else Path(td) / 'clone'
            hp = kw.pop('_hookspath', False)
            env = os.environ.copy()
            if hp:
                os.environ.update(GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='core.hooksPath', GIT_CONFIG_VALUE_0='/nonexistent')
            try:
                branch = export(fork, up, clone, 'contrib: ex', body, out=lambda *_: None, **kw)
                got, msg = None, branch
            except Refused as e:
                got, msg = e.gate, str(e)
            finally:
                if hp:                      # the other cases run in threads: a cleared environment has no PATH
                    os.environ.clear(); os.environ.update(env)
            passed = got == want and (needle is None or needle in msg)
            if passed and want is None and 'modules' in kw and notes in kw['modules']:
                mj = json.loads((clone / 'modules/input/ex-notes/manifest.json').read_text())
                passed = mj['eval']['baseline'] is None and 'source_commit' not in mj and msg == 'contrib/input.ex-notes-0.1.0' \
                    and not (clone / 'INPUTS').exists() and 'private_fork: false' in (clone / '.leak-patterns').read_text() \
                    and 'findings/' not in (clone / '.leak-patterns').read_text()
            if passed and want is None and 'finding' in kw:
                passed = (clone / 'findings/dic-screen@0.1.0/EX-CO12/2099-03-31.json').exists() and \
                    msg == 'contrib/finding-dic-screen-0.1.0-EX-CO12-2099-03-31'
            return passed, f"  {'ok ' if passed else 'BAD'} {label}: {'exported' if got is None else msg[:100]}"

    with tempfile.TemporaryDirectory() as tt:
        template = Path(tt)
        build_fixture(template)
        for r in ('up.git', 'fork'):            # one pack each: unpacked, every case copied and deleted about 1,600 object files
            subprocess.run(['git', 'repack', '-a', '-d', '-q'], cwd=template / r, check=True, capture_output=True)
            subprocess.run(['git', 'prune-packed', '-q'], cwd=template / r, check=True, capture_output=True)
        numbered = list(enumerate(cases))
        alone = [c for c in numbered if '(gate 6)' in c[1][0]]          # it sets the process's environment
        with ThreadPoolExecutor(max_workers=6) as pool:
            done = []
            for r in pool.map(run, [c for c in numbered if c not in alone]):
                done.append(r)
                if not r[0] and os.environ.get('SELFTEST_STOP_AT_FAIL'):       # a mutant is caught by its first failed case
                    pool.shutdown(cancel_futures=True); print(r[1]); print('selftest: stopped at the first failure')
                    return 1
        for passed, line in done + [run(c) for c in alone]:
            n += 1; ok += passed
            print(line)
    # gate 6: the pre-push installed in the clone refuses a commit that adds a ticker, made after the export's own sweep
    with tempfile.TemporaryDirectory() as td:
        up, fork, body = build_fixture(td)
        clone = Path(td) / 'clone'
        branch = export(fork, up, clone, 'contrib: ex', body, out=lambda *_: None, **M)
        (clone / 'modules/input/ex-notes/later.md').write_text('ZZQXV\n')
        git('add', '-A', cwd=clone); git('commit', '-q', '-m', 'a later edit', cwd=clone)
        pub = Path(td) / 'pubfork.git'
        subprocess.run(['git', 'init', '-q', '--bare', str(pub)], check=True)
        r = subprocess.run(['git', 'push', '-q', str(pub), branch], cwd=clone, capture_output=True, text=True)
        p = r.returncode != 0 and 'leak' in (r.stderr + r.stdout).lower()
        n += 1; ok += p
        print(f"  {'ok ' if p else 'BAD'} a ticker committed after the export is refused by the installed pre-push (gate 6)")
    print(f'selftest: {ok}/{n}' if ok == n else f'selftest FAIL: {n - ok} wrong of {n}')
    return 0 if ok == n else 1


def main(argv):
    global MUTANT
    if argv[:1] == ['--selftest']:
        if argv[1:2] == ['--mutant']:
            MUTANT = argv[2]
        return selftest()
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--fork', required=True); ap.add_argument('--upstream', required=True)
    ap.add_argument('--clone', required=True); ap.add_argument('--title', required=True)
    ap.add_argument('--body-file', required=True)
    ap.add_argument('--module', action='append', default=[]); ap.add_argument('--new-info', action='append', default=[])
    ap.add_argument('--finding', nargs=2, metavar=('COMPANY_KEY', 'SET_AT_VERSION'))
    ap.add_argument('--yes-handle', action='store_true')
    a = ap.parse_args(argv)
    if sum(bool(x) for x in (a.module, a.new_info, a.finding)) != 1:
        print('contribute.py: name one of --module, --finding or --new-info'); return 2
    try:
        export(a.fork, a.upstream, a.clone, a.title, a.body_file, a.module, tuple(a.finding) if a.finding else None,
               a.yes_handle, a.new_info)
    except Refused as e:
        print(f'REFUSED at {e}'); return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
