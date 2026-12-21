#!/usr/bin/env python3
"""/contribute's export (DESIGN.md §4.2 "Pushing back", steps 1-8; §4.3 gates 1, 3 and 6). Standard library only, no model.

Never pushes from the private copy: its history holds positions. It clones central fresh, outside the private copy, copies in
only what is named, and leaves a swept commit on a `contrib/` branch. Steps 9 and 10 (the push to the operator's public fork
of central, and `gh pr create --body-file`) are printed for the skill to run after the operator's yes.

  1. clones upstream fresh into --clone, a directory outside the private copy (refused inside it);
  2. sets the clone's user.name and user.email to the fork's, refusing unless the email is *@users.noreply.github.com (a
     fresh clone lacks /onboard q.1's local config; a personal global email is refused), and checks the commit's author and
     committer emails after it is made;
  3. reads each named module's manifest and refuses before anything is copied: `private: true`; a path in §4.1's private
     column (leak-sweep.sh's DATA_RE and the NEW private paths); a `criteria/sets/**` value with `source: user-authored`
     or a manifest with `authority: user`; a `tradebooks/<id>/` or an `evals/runs/` entry absent from upstream;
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
        python3 scripts/contribute.py --selftest     each planted leak refused at its gate, on a fixture template and fork
Exit:   0 the commit is made and swept (steps 9-10 printed) · 1 refused (the gate and the reason printed) · 2 usage
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
NOREPLY = re.compile(r'^[^@\s]+@users\.noreply\.github\.com$')
RUN_ID = re.compile(r'\bRUN_[A-Z]+-\d{4}-\d{2}-\d{2}')
RUNDIR = re.compile(r'evals/runs/\d{4}-\d{2}-\d{2}')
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
    p = Path(fork) / rel
    if p.is_file():
        return [rel]
    if not p.is_dir():
        raise Refused(1, f'{rel}: not in the fork')
    return sorted(str(f.relative_to(fork)) for f in p.rglob('*') if f.is_file() and '.git' not in f.parts)


def upstream_has(clone, rel):
    return bool(git('ls-tree', '-r', '--name-only', 'HEAD', '--', rel, cwd=clone, check=False))


def refuse_private(fork, clone, rels):
    """step 3: §4.1's private column, read from paths and manifests before anything is copied"""
    pre = private_re()
    for rel in rels:
        if pre.match(rel) or re.search(r'(^|/)data/', rel):
            raise Refused(1, f'{rel} is private data (§4.1, DATA_RE)')
        if rel == 'catalog/INDEX.md':
            raise Refused(1, 'catalog/INDEX.md is regenerated by central, never contributed')
        if rel == 'schemas/kinds.local.json':
            raise Refused(1, 'schemas/kinds.local.json: a fork\'s own kind reaches central only with its first graduating module')
        m = re.match(r'(.*?evals/runs/[^/]+)/', rel)
        if m and not upstream_has(clone, m.group(1)):
            raise Refused(1, f'{m.group(1)}: a fork-built eval run (absent upstream) never leaves the fork')
        m = re.match(r'(tradebooks/[^/]+)/', rel)
        if m and not upstream_has(clone, m.group(1)):
            raise Refused(1, f'{m.group(1)}: a tradebook absent upstream is the fork\'s own')
        text = (Path(fork) / rel).read_text(errors='replace')
        if rel.startswith('criteria/sets/') and re.search(r'"source"\s*:\s*"user-authored"', text):
            raise Refused(1, f'{rel}: a user-authored value never leaves the fork')
        if rel.endswith('manifest.json'):
            try:
                mj = json.loads(text)
            except ValueError:
                raise Refused(1, f'{rel}: unreadable manifest')
            if mj.get('private') is True:
                raise Refused(1, f'{rel}: the module is private: true')
            if (mj.get('criteria') or {}).get('authority') == 'user' or mj.get('authority') == 'user':
                raise Refused(1, f'{rel}: an authority: user set never leaves the fork')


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
            j = scrub(j)
            if rel.endswith('manifest.json') and isinstance(j.get('eval'), dict) and j['eval'].get('baseline'):
                j['eval']['baseline'] = None             # an eval run-dir date: CI sets the baseline at merge
            new = json.dumps(j, indent=1, ensure_ascii=False) + '\n'
            if new != text:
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


def sweep(clone, rels, pr_dir):
    """step 7: every exported file in full, and the PR title and body, with the clone's leak-sweep.sh"""
    with tempfile.TemporaryDirectory() as st:
        for rel in rels:
            (Path(st) / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(Path(clone) / rel, Path(st) / rel)
        for f in ('PR_TITLE.txt', 'PR_BODY.md'):
            shutil.copy(Path(pr_dir) / f, Path(st) / f)
        r = subprocess.run(['bash', str(Path(clone) / 'scripts/leak-sweep.sh'), st], capture_output=True, text=True,
                           cwd=st)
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
    if finding:
        key, sv = finding
        draft = fork / 'data/findings-drafts' / sv / f'{key}.json'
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
    sweep(clone, dests, pr)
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
        (shutil.copytree(s, up_w / p, ignore=shutil.ignore_patterns('__pycache__', 'runs')) if s.is_dir()
         else shutil.copy(s, up_w / p))
    (up_w / 'maps').mkdir()
    shutil.copy(Path(template_root) / 'scripts/fixtures/findings/maps/ex-domain-tools.json', up_w / 'maps/ex-domain-tools.json')
    fx = up_w / 'criteria/tests/fixtures-central.md'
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
    case('a contributor whose [tickers] include a central fixture\'s name (EXFIX) exports cleanly', None, M, None)
    case('a ticker in a fixture of the module (gate 3)', w('modules/input/ex-notes/fixture.md', 'ZZQXV 40 shares\n'), M, 3, 'ZZQXV')
    case('a run-id field (gate 1)', w('modules/input/ex-notes/notes.md', 'source_run: RUN_W-2099-01-05\n'), M, 1, 'run id')
    case('a fork\'s eval bundle holding a portfolio copy (gate 1)',
         w('modules/input/ex-notes/evals/runs/2099-01-05/portfolio.md', '| ZZQXV | 40 |\n'), M, 1, 'eval run')
    case('a personal global git email (gate 1)', lambda fork: git('config', 'user.email', 'jane@example.com', cwd=fork), M, 1,
         'no-reply')
    case('an account suffix in a comment (gate 3)', w('modules/input/ex-notes/notes.py', '# paid from acct x4321\n'), M, 3,
         'acct')
    case('a private: true module (gate 1)', w('modules/input/ex-notes/manifest.json',
                                             json.dumps({"id": "input.ex-notes", "version": "0.1.0", "private": True})), M, 1,
         'private: true')
    case('a private data path named (gate 1)', None, {'modules': ['INPUTS/portfolio.md']}, 1, 'private data')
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
    for label, setup, kw, want, needle in cases:
        with tempfile.TemporaryDirectory() as td:
            up, fork, body = build_fixture(td)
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
                os.environ.clear(); os.environ.update(env)
            passed = got == want and (needle is None or needle in msg)
            if passed and want is None and 'modules' in kw:
                mj = json.loads((clone / 'modules/input/ex-notes/manifest.json').read_text())
                passed = mj['eval']['baseline'] is None and 'source_commit' not in mj and msg == 'contrib/input.ex-notes-0.1.0' \
                    and not (clone / 'INPUTS').exists() and 'private_fork: false' in (clone / '.leak-patterns').read_text() \
                    and 'findings/' not in (clone / '.leak-patterns').read_text()
            if passed and want is None and 'finding' in kw:
                passed = (clone / 'findings/dic-screen@0.1.0/EX-CO12/2099-03-31.json').exists() and \
                    msg == 'contrib/finding-dic-screen-0.1.0-EX-CO12-2099-03-31'
            n += 1; ok += passed
            print(f"  {'ok ' if passed else 'BAD'} {label}: {'exported' if got is None else msg[:100]}")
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
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] == ['--selftest']:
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
