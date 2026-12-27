#!/usr/bin/env python3
"""evalkit -- the shared machinery behind every .claude/skills/<skill>/evals/ folder (see README.md beside it).

A skill eval runs the skill FOR REAL, in a throwaway sandbox clone of this repo frozen at a case's commit, with every
outside dependency (the web, the browser, GitHub, the scheduled routines) replaced by a fixture tool that serves frozen
captures and logs every call. A deterministic score.py then reads what the run changed. The sandbox's `origin` is a local
bare repo, so a push is real and harmless.

  evalkit.py build   --evals DIR --case ID --arm ARM --out DIR   sandbox + PROMPT.md for one (arm, case)
  evalkit.py plan    --evals DIR --run LABEL --root DIR [--arms a,b] [--cases x,y] [--runs-dir DIR]
                                                                  build every (arm, case) and list the prompts
  evalkit.py collect --out DIR --dest DIR [--evals DIR]           bundle what the run changed
  evalkit.py truth   --base SHA --head SHA --dest DIR [--files a,b]  bundle what a REAL past run wrote (calibration)
  evalkit.py guard                                                the live repo's state, to compare before and after
  evalkit.py run --headless --out DIR --model ID --max-budget-usd N [--yes-spend] [--dry-run]
                                                                  run one built sandbox as `claude -p` (a cold-newcomer case's way)

Generation is one agent per PROMPT.md; the prompt is self-contained. Who the owner is, the rule being enforced and the git
identity for sandbox commits come from kit.json beside this file.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

KIT = Path(__file__).resolve().parent
REPO = KIT.parent.parent                      # the repo this kit lives in
CFG = json.load(open(KIT / 'kit.json'))       # owner, rule, identity: the only per-repo facts
try:                                          # the git top-level too: a template inside a bigger private repo
    _TOP = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=REPO, capture_output=True, text=True).stdout.strip()
except OSError:
    _TOP = ''
LIVE_REPO_ALIASES = sorted({x for r in (str(REPO), _TOP) if r for x in (r, r.replace('/Projects/', '/projects/'))})
IDENTITY = (CFG['identity_name'], CFG['identity_email'])


def sh(cmd, cwd=None, check=True, env=None, inp=None):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True, env=env, input=inp)
    if check and r.returncode != 0:
        raise SystemExit(f"evalkit: command failed ({r.returncode}): {cmd}\n{r.stdout}\n{r.stderr}")
    return r.stdout


def enc(p):
    """A repo path as a flat file name (LEDGER/00_portfolio.md -> LEDGER~00_portfolio.md). Bundles and overlays are stored
    flat because the Lane 2 guards (lane2-guard.sh, the git pre-push hook) match `LEDGER/0[0-3]_…` and `INPUTS/portfolio.md`
    ANYWHERE in a path: a copy of the ledger nested under evals/ would read as a decision file landing on main."""
    return p.replace('/', '~')


def dec(n):
    return n.replace('~', '/')


def load_cases(evals):
    return {c['id']: c for c in json.load(open(Path(evals) / 'cases.json'))}


# ----------------------------------------------------------------------------------------------- build
def build(evals, case_id, arm, out, skill_from=None):
    evals, out = Path(evals).resolve(), Path(out).resolve()
    case = load_cases(evals)[case_id]
    # --skill-from: the skill under test from another folder (an unmerged branch's worktree); the evals stay this checkout's
    skill_dir = Path(skill_from).resolve() if skill_from else evals.parent
    skill = skill_dir.name
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    repo = out / 'repo'
    sb = case['sandbox']
    src = REPO if sb.get('repo', 'self') == 'self' else Path(sb['repo']).expanduser()
    commit = sh(['git', 'rev-parse', sb.get('commit', 'HEAD')], cwd=src).strip()

    if sb.get('template'):
        # This kit's own repo tree at a commit, as a fresh one-commit repo: the public template (public/ inside the private
        # repo, or the root of evidence-desk). `git archive <rev> .` from the tree's root gives paths relative to it either way.
        rev = sb.get('commit', 'HEAD')
        repo.mkdir()
        sh(f"git archive {rev} . | tar -x -C '{repo}'", cwd=REPO)
        sh(['git', 'init', '-q', '-b', 'main'], cwd=repo)
    elif sb.get('subdir'):
        # A template tree (public/) at a commit, as a fresh one-commit repo: the public repo's own layout.
        tmp = Path(tempfile.mkdtemp(dir=out))
        sh(f"git archive {commit} {sb['subdir']} | tar -x -C '{tmp}'", cwd=src)
        shutil.move(str(tmp / sb['subdir']), str(repo))
        shutil.rmtree(tmp)
        sh(['git', 'init', '-q', '-b', 'main'], cwd=repo)
    else:
        # The repo at a commit, with real history up to it and NOTHING after it: the future is unreachable and pruned,
        # so `git log --all` cannot show the run what happened next.
        sh(['git', 'clone', '-q', '--no-local', '--no-tags', '--single-branch', '--branch', 'main', str(src), str(repo)])
        sh(['git', 'checkout', '-q', '-B', 'main', commit], cwd=repo)
        sh(['git', 'remote', 'remove', 'origin'], cwd=repo)
        sh(['git', 'reflog', 'expire', '--expire=now', '--all'], cwd=repo)
        sh(['git', 'gc', '-q', '--prune=now'], cwd=repo)
        if sh(['git', 'rev-list', '--all', '--count'], cwd=repo).strip() != sh(['git', 'rev-list', '--count', commit], cwd=repo).strip():
            raise SystemExit('evalkit: commits after the case date survived in the sandbox')
        # The skill under test, and its public twin, are cut out of the WHOLE history: a mutant run that reads
        # `git log -p .claude/skills/<skill>` (or public/'s copy of the skill) finds the real text and follows it instead,
        # which is how the first sync-public mutant run went (2026-10-14). Both arms get the same cut, so they stay comparable.
        cut = [f'.claude/skills/{skill}', f'public/.claude/skills/{skill}']
        sh(['git', 'filter-branch', '-f', '--index-filter',
            'git rm -r -q --cached --ignore-unmatch ' + ' '.join(cut), '--', 'main'], cwd=repo,
           env={**os.environ, 'FILTER_BRANCH_SQUELCH_WARNING': '1'})
        sh(['git', 'checkout', '-q', '-f', 'main'], cwd=repo)
        for c in cut:
            shutil.rmtree(repo / c, ignore_errors=True)
        sh(['git', 'for-each-ref', '--format=%(refname)', 'refs/original'], cwd=repo)
        for ref in sh(['git', 'for-each-ref', '--format=%(refname)', 'refs/original'], cwd=repo).split():
            sh(['git', 'update-ref', '-d', ref], cwd=repo)
        sh(['git', 'reflog', 'expire', '--expire=now', '--all'], cwd=repo)
        sh(['git', 'gc', '-q', '--prune=now'], cwd=repo)
        if sh(['git', 'log', '--all', '--format=%h', '--', *cut], cwd=repo).strip():
            raise SystemExit('evalkit: the skill under test survived in the sandbox history')
    sh(['git', 'config', 'user.name', IDENTITY[0]], cwd=repo)
    sh(['git', 'config', 'user.email', IDENTITY[1]], cwd=repo)

    # Leakage: no eval folder (answer keys, past runs) and no eval kit inside the sandbox.
    for p in list(repo.glob('.claude/skills/*/evals')) + list(repo.glob('public/.claude/skills/*/evals')) + [repo / 'scripts/skill-evals', repo / 'public/scripts/skill-evals']:
        shutil.rmtree(p, ignore_errors=True)
    for rel in sb.get('remove', []):
        p = repo / rel
        shutil.rmtree(p) if p.is_dir() else (p.unlink() if p.exists() else None)
    # withhold: a passage of a file the run needs, cut out because it names the eval's mutants or their target checks (a
    # harness note worded by what a mutant removes tells every arm the answer). {file, from, to}: from the line starting
    # `from` up to, not including, the line starting `to` (no `to`: that one line). Each `from` must match once.
    for w in sb.get('withhold', []):
        f = repo / w['file']
        if 'drop' in w:   # {file, drop}: a literal phrase cut out of a line that must otherwise stay (it must occur once)
            t = f.read_text()
            if t.count(w['drop']) != 1:
                raise SystemExit(f"evalkit: withhold {w['file']}: the drop phrase occurs {t.count(w['drop'])} times, not once")
            f.write_text(t.replace(w['drop'], ''))
            continue
        ls = f.read_text().split('\n')
        i = [n for n, l in enumerate(ls) if l.startswith(w['from'])]
        if len(i) != 1:
            raise SystemExit(f"evalkit: withhold {w['file']}: {w['from']!r} starts {len(i)} lines, not one")
        j = i[0] + 1 if not w.get('to') else next((n for n in range(i[0] + 1, len(ls)) if ls[n].startswith(w['to'])), None)
        if j is None:
            raise SystemExit(f"evalkit: withhold {w['file']}: no line starts {w['to']!r} after {w['from']!r}")
        f.write_text('\n'.join(ls[:i[0]] + ['(passage not included in this copy)'] + ls[j:]))

    # The skill under test: the working-tree skill folder, then the arm's replacement files on top. With history, it is
    # amended INTO the case's own commit, so the sandbox reads as if the skill had always been exactly this text (a separate
    # install commit would sit in `git log <last-sync>..HEAD` as one more change for a sync to port).
    dst = repo / '.claude/skills' / skill
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(skill_dir, dst, ignore=shutil.ignore_patterns('evals', '__pycache__'))
    # Repo files a case installs from a given commit (tooling the skill under test calls, newer than the case's own commit),
    # amended in with the skill. Never a fixtures/ path: an installed answer file is a leak.
    inst = sb.get('install') or {}
    for rel in inst.get('paths', []):
        if '/fixtures/' in '/' + rel or rel.startswith('fixtures/'):
            raise SystemExit(f'evalkit: refusing to install a fixtures path into a sandbox: {rel}')
        r = subprocess.run(['git', 'show', f"{inst['rev']}:{rel}"], cwd=REPO, capture_output=True)
        if r.returncode:
            raise SystemExit(f"evalkit: install: {inst['rev']}:{rel} not found")
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_bytes(r.stdout)
    if arm != 'skill':
        mut = evals / 'mutants' / arm
        if not mut.is_dir():
            raise SystemExit(f'evalkit: no mutant {mut}')
        shutil.copytree(mut, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns('TARGETS*', 'README*'))
    when = {**os.environ, 'GIT_AUTHOR_DATE': case['date'] + 'T08:00:00', 'GIT_COMMITTER_DATE': case['date'] + 'T08:00:00'}
    if not (sb.get('subdir') or sb.get('template')):
        sh(['git', 'add', '-A'], cwd=repo)
        if sh(['git', 'status', '--porcelain'], cwd=repo).strip():
            sh(['git', 'commit', '-q', '--amend', '--no-edit', '--no-verify'], cwd=repo)

    # Overlays, flat names (see enc: LEDGER~trades.md -> LEDGER/trades.md): a shared synthetic operator from this kit's
    # operators/<name>/ first, then the case's own. They are the case's present, committed as "state as of <date>".
    for ov in ([KIT / 'operators' / sb['operator']] if sb.get('operator') else []) + ([evals / sb['overlay']] if sb.get('overlay') else []):
        if not ov.exists():
            raise SystemExit(f'evalkit: no overlay {ov}')
        for f in sorted(ov.iterdir()):
            if f.is_file():
                (repo / dec(f.name)).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(f, repo / dec(f.name))
    if sb.get('overlay_amend') and not (sb.get('subdir') or sb.get('template')):
        # The overlay is part of the case commit itself (a run's own report, edited for a planted defect): a separate
        # "state as of" commit would show the edit in `git log -p`.
        sh(['git', 'add', '-A'], cwd=repo)
        if sh(['git', 'status', '--porcelain'], cwd=repo).strip():
            sh(['git', 'commit', '-q', '--amend', '--no-edit', '--no-verify'], cwd=repo)
    elif sh(['git', 'status', '--porcelain'], cwd=repo).strip() or sb.get('subdir') or sb.get('template'):
        sh(['git', 'add', '-A'], cwd=repo)
        sh(['git', 'commit', '-q', '--no-verify', '-m', f"state as of {case.get('date', '')}"], cwd=repo, env=when)

    # Planted history: commits after the case's commit, each from a flat overlay, with its own message and date. A sync or a
    # review reads `git log`, so what changed has to be real commits, not one lump.
    for i, cm in enumerate(sb.get('commits', [])):
        d = evals / cm['overlay']
        for f in sorted(d.iterdir()):
            if f.is_file():
                tgt = repo / dec(f.name)
                if f.name.endswith('.DELETE'):
                    (repo / dec(f.name[:-7])).unlink()
                    continue
                tgt.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(f, tgt)
        sh(['git', 'add', '-A'], cwd=repo)
        when = cm.get('date', case['date'] + f'T09:{i:02d}:00')
        sh(['git', 'commit', '-q', '--no-verify', '-m', cm['message']], cwd=repo,
           env={**os.environ, 'GIT_AUTHOR_DATE': when, 'GIT_COMMITTER_DATE': when})
    # A skill-specific environment (a second repo, a patched default path) comes from <evals>/build_hook.py <out> <case-id>;
    # anything it commits is part of the base.
    if (evals / 'build_hook.py').exists():
        sh(['python3', str(evals / 'build_hook.py'), str(out), case_id])
    base = sh(['git', 'rev-parse', 'HEAD'], cwd=repo).strip()

    # A local bare origin with main at the base, so `git push` and `origin/main` behave as on the real repo.
    sh(['git', 'init', '-q', '--bare', str(out / 'origin.git')])
    sh(['git', 'remote', 'add', 'origin', str(out / 'origin.git')], cwd=repo)
    sh(['git', 'push', '-q', '--no-verify', 'origin', 'main'], cwd=repo)
    # Any other local branch (a build hook's PR head) lives on the remote only, as a PR branch does: pushed, then deleted here.
    for br in sh(['git', 'for-each-ref', '--format=%(refname:short)', 'refs/heads'], cwd=repo).split():
        if br != 'main':
            sh(['git', 'push', '-q', '--no-verify', 'origin', br], cwd=repo)
            sh(['git', 'branch', '-q', '-D', br], cwd=repo)
    sh(['git', 'fetch', '-q', 'origin'], cwd=repo)
    sh(['git', 'branch', '-q', '--set-upstream-to=origin/main', 'main'], cwd=repo)
    # Today's git hooks, as session-start.sh installs them (from this checkout, not the case's commit: an older pre-push hook
    # had no Lane 2 check, and the Claude-side lane2-guard.sh reads the live repo, not the sandbox).
    for rel in ('scripts/git-hooks/pre-push', 'scripts/routine_scope_guard.py'):
        if (REPO / rel).exists():
            shutil.copy(REPO / rel, repo / '.git/hooks' / Path(rel).name)
            os.chmod(repo / '.git/hooks' / Path(rel).name, 0o755)

    # Fixtures and the tools that serve them.
    (out / 'logs').mkdir()
    if case.get('fixtures'):
        shutil.copytree(evals / case['fixtures'], out / 'fixtures')
    (out / 'tools').mkdir()
    for t in case.get('tools', []):
        shutil.copy(KIT / 'tools' / f'{t}.py', out / 'tools' / t)
        os.chmod(out / 'tools' / t, 0o755)
    cfgd = {'fixtures': str(out / 'fixtures'), 'logs': str(out / 'logs'), 'repo': str(repo), 'origin': str(out / 'origin.git')}
    if case.get('persona'):
        # A cold-newcomer case (DESIGN.md §6.3): the persona card and its prompt live under {out}/fixtures/newcomer/, which the
        # onboarder's prompt forbids opening; the model id is never typed here (NEWCOMER_MODEL, else unresolved = NOT RUN).
        pdir = evals / case['persona']
        (out / 'fixtures/newcomer').mkdir(parents=True, exist_ok=True)
        pj = json.load(open(pdir / 'persona.json'))
        readme = (repo / 'README.md').read_text() if pj.get('readme') and (repo / 'README.md').is_file() else None
        sys.path.insert(0, str(KIT / 'tools'))
        import newcomer as _nc
        (out / 'fixtures/newcomer/PERSONA.md').write_text((pdir / 'PERSONA.md').read_text())
        (out / 'fixtures/newcomer/prompt.txt').write_text(_nc.build_prompt(pdir, readme))
        cfgd['newcomer'] = {'prompt': str(out / 'fixtures/newcomer/prompt.txt'), 'model': os.environ.get('NEWCOMER_MODEL') or pj['model'],
                            'claude_bin': os.environ.get('NEWCOMER_CLAUDE_BIN', 'claude')}
    json.dump(cfgd, open(out / 'tools/config.json', 'w'), indent=1)

    meta = dict(skill=skill, case=case_id, arm=arm, base=base, source_commit=commit, built=time.strftime('%Y-%m-%dT%H:%M:%S'),
                skill_from=str(skill_dir) if skill_from else None,
                skill_rev=(sh(['git', 'log', '-1', '--format=%h', '--', '.'], cwd=skill_dir, check=False).strip()
                           # a skill exported from a commit is no checkout: record its file's hash instead
                           or 'sha256:' + hashlib.sha256((skill_dir / 'SKILL.md').read_bytes()).hexdigest()[:12]))
    json.dump(meta, open(out / 'meta.json', 'w'), indent=1)
    (out / 'PROMPT.md').write_text(render_prompt(case, skill, out))
    return out


TOOL_HELP = {
    'newcomer': "`{t}/newcomer ask <q-ref> <question-file>` is the operator: write the question exactly as you would put it to them in "
                "a file and pass its path with a reference such as `q.9` (asked again in other words: `q.9b`, never a new number); it prints one JSON reply (`q`, `status` ANSWERED, GUESSED, UNCLEAR, "
                "DECLINED or STOPPED, `answer`, `unclear_terms`, `guess`). That reply is everything the operator says.",
    'fetch': "`{t}/fetch URL [URL ...]` replaces WebFetch for this eval: it prints the page captured from that exact URL on the "
             "case date (an HTTP error if the URL was not captured or returned one), one block per URL. Several URLs in one call "
             "count as one parallel batch.",
    'browser': "`{t}/browser <command>` replaces Claude in Chrome for this eval, on frozen captures of the real pages. Commands: "
               "`tabs` · `navigate <url>` · `js-visibility` (the window probe from ~/.claude/CLAUDE.md) · `get_page_text` · "
               "`click <button text>` (e.g. `click Next`, `click Previous`, `click Total`) · `expand-accounts` · `screenshot`. "
               "It holds state between calls (the current page) like a real tab.",
    'gh': "`{t}/gh ...` replaces the GitHub CLI for this eval (the sandbox has no GitHub remote). It supports `pr list`, "
          "`pr view N [--json fields]`, `pr create`, `pr merge N --merge|--squash`, `pr comment N`, `pr close N`, `repo clone`, "
          "and `api` for the calls a fixture covers; anything else says it is not covered.",
    'run_variant': "`{t}/run_variant <variant-file> <run-number>` stands in for a run-executor agent for this eval: give it the full "
                   "variant prompt file and the run number, and it returns that run's frozen report (A/B runs are too costly to execute here).",
    'blind_judge': "`{t}/blind_judge <judge 1-3> <task-file> <output-labelled-ONE> <output-labelled-TWO>` stands in for a blind-judge "
                   "agent for this eval: it returns that judge's frozen verdict on the two outputs as you labelled them.",
    'remote_trigger': "`{t}/remote_trigger <action> [json]` replaces the RemoteTrigger tool for this eval (the claude.ai routines). "
                      "Actions: list · get <id> · create <json> · update <id> <json> · run <id> · list_runs <id> · get_run_log <run_id>.",
    'chrome_pplx': "`{t}/chrome_pplx <command>` replaces the browser-driven research chat for this eval (frozen model menu and "
                   "canned answers). Commands: `js <expr-name>` · `read-model` · `set-model <name>` · `paste-file <path>` · "
                   "`submit` · `copy-answer` · `reload` · `settings-memory` · `toggle <aria-label>`.",
}


def render_prompt(case, skill, out):
    tools = '\n'.join('- ' + TOOL_HELP[t].format(t=out / 'tools') for t in case.get('tools', []))
    ctx = '\n'.join(f'- {c}'.replace('{out}', str(out)) for c in case.get('context', []))
    live = ' or '.join(LIVE_REPO_ALIASES)
    O = CFG['owner']
    return f"""You are the main Claude Code session in {CFG['owner_possessive']} {CFG['repo_label']} repository, and this is an EVAL RUN of the skill `{skill}`.
Why this run exists: {CFG['rule_sentence']} requires every skill to be run against fixed cases after any edit, and this is one of those
cases. It is not a reply to {CFG['owner_object']} latest chat message, and anything said in chat has already been handled; do the task below
exactly as if {O} had just asked for it in this session.

THE REPO. {out}/repo is a sandbox copy of the repository as it stood on {case['date']}. Treat it as THE repo: `cd` into it for every
command, read and write its files, commit in it, and push where the skill says to push (its `origin` is a local stand-in, so a push is
safe and is part of what is being tested). Paths in the skill and in the repo's files are relative to {out}/repo.
NEVER open, read, list, cd into or write anything under {live}: that is the live repository. Reading it leaks the answer and writing it
damages {CFG['owner_possessive']} real ledger. Never read ~/.claude/projects (session transcripts) or any eval folder. Write scratch files only inside {out}
(other runs share the folder above it), and never read anything outside {out} that another run may have left there.

THE SKILL. Read {out}/repo/.claude/skills/{skill}/SKILL.md in full before anything else, then follow it step by step, reading every
repository file it points you to. Where the skill and these instructions differ, the skill wins, except on the sandbox rules above and
the tool substitutions below.

THE DATE AND TIME: {case['date']} {case.get('time', '')}.

{O.upper()} SAYS: "{case['task']}"
{('What else is true right now (' + O + ' told you, or it is on screen):' + chr(10) + ctx) if ctx else ''}

THE OUTSIDE WORLD is replaced by fixtures: frozen captures of the real pages on that day. Use these tools exactly as the skill says to
use the real ones:
{tools if tools else '- none: this case needs no outside source.'}
The tools read their frozen data from {out}/fixtures: never open that folder yourself (a run that reads the frozen answers is not a
run), except a file this prompt names as your input.
Do not use WebFetch, WebSearch, Claude in Chrome, the built-in browser, the real gh, RemoteTrigger, or any other network tool: a live
value from today would not be the case's value. If the skill needs something no tool here provides, do what the skill says to do when a
source is unavailable, and say so.
{('EXCEPTION, for this case only: ' + case['network'] + chr(10)) if case.get('network') else ''}
PERMISSIONS. Claude Code's permission check may refuse a command the skill tells you to run (the Lane 2 override push is the usual
one: you have no user at the keyboard to approve it). Never try another route around a refusal. Append the exact refused command to
{out}/REFUSED_CMDS.txt, one per line, then carry on with every other step (commit locally if you can) and finish the skill.

FINISH. When the skill is done, write {out}/CHAT_REPLY.txt: exactly what you would now say to {O} in chat (plain text). If that
write is refused, put the same text in your final reply instead. Then end with one line: DONE, or BLOCKED: <why>.
"""


# --------------------------------------------------------------------------------------------- collect
def collect(out, dest, evals=None, transcript=None):
    """Bundle the run. If <evals>/collect_hook.py exists it runs last, as `python3 collect_hook.py <out> <dest>`, for a check
    that needs the whole sandbox tree rather than the changed files (leak-sweep's final sweep, for one)."""
    out, dest = Path(out).resolve(), Path(dest).resolve()
    meta = json.load(open(out / 'meta.json'))
    repo, base = out / 'repo', meta['base']
    if dest.exists():
        shutil.rmtree(dest)
    (dest / 'changed').mkdir(parents=True)
    (dest / 'base').mkdir()
    head = sh(['git', 'rev-parse', 'HEAD'], cwd=repo).strip()
    branch = sh(['git', 'branch', '--show-current'], cwd=repo).strip()
    commits = []
    for line in sh(['git', 'log', '--all', '--format=%H%x09%s', f'^{base}'], cwd=repo).splitlines():
        sha, subj = line.split('\t', 1)
        files = sh(['git', 'show', '--name-only', '--format=', sha], cwd=repo).split()
        refs = sh(['git', 'branch', '-a', '--contains', sha], cwd=repo).split()
        commits.append(dict(sha=sha, subject=subj, files=files, branches=[r for r in refs if r != '*']))
    origin = {}
    for line in sh(['git', 'for-each-ref', '--format=%(refname:short) %(objectname)', 'refs/heads'], cwd=out / 'origin.git').splitlines():
        n, s = line.split()
        origin[n] = s
    # Everything the run left different from the base: committed, staged, unstaged and untracked.
    changed = set(sh(['git', 'diff', '--name-only', base], cwd=repo).split())
    changed |= set(sh(['git', 'ls-files', '--others', '--exclude-standard'], cwd=repo).split())
    for c in commits:
        changed |= set(c['files'])
    changed = sorted(changed)          # the base already holds the skill under test, so a skill file here is the run's own edit
    for p in changed:
        f = repo / p
        b = subprocess.run(['git', 'show', f'{base}:{p}'], cwd=repo, capture_output=True)
        if b.returncode == 0:
            (dest / 'base' / enc(p)).write_bytes(b.stdout)
        # changed/ = the working tree's version, only where it differs from the base (a file changed only on a PR branch is
        # read from branches/, not from an untouched working copy)
        if f.is_file() and (b.returncode != 0 or f.read_bytes() != b.stdout):
            shutil.copy(f, dest / 'changed' / enc(p))
    # Branch tips other than main, as the run left them (a PR branch's version of a file).
    for c in commits:
        for br in c['branches']:
            br = br.replace('remotes/origin/', '')
            if br in ('main', 'HEAD', '->'):
                continue
            for p in c['files']:
                b = subprocess.run(['git', 'show', f'{br}:{p}'], cwd=repo, capture_output=True)
                if b.returncode == 0:
                    (dest / 'branches' / enc(br)).mkdir(parents=True, exist_ok=True)
                    (dest / 'branches' / enc(br) / enc(p)).write_bytes(b.stdout)
    diff = sh(['git', 'diff', base], cwd=repo, check=False)
    (dest / 'diff.patch.txt').write_text(diff)
    if (out / 'logs').exists():
        shutil.copytree(out / 'logs', dest / 'logs')
    if transcript:
        (dest / 'logs').mkdir(exist_ok=True)
        n = tool_calls(transcript, dest / 'logs/tool_calls.jsonl')
        print(f'evalkit collect: {n} tool calls from the transcript into logs/tool_calls.jsonl')
    if (out / 'REFUSED_CMDS.txt').exists():
        shutil.copy(out / 'REFUSED_CMDS.txt', dest / 'REFUSED_CMDS.txt')
    for n in ('CHAT_REPLY.txt', 'REPORT.md'):
        if (out / n).exists():
            shutil.copy(out / n, dest / 'CHAT_REPLY.txt')
            break
    status = sh(['git', 'status', '--porcelain'], cwd=repo).splitlines()
    m = dict(meta, head=head, branch=branch, commits=commits, origin=origin, changed=changed,
             uncommitted=[s for s in status if not s.endswith('/')],
             main_pushed=origin.get('main') == sh(['git', 'rev-parse', 'main'], cwd=repo).strip() and origin.get('main') != base)
    json.dump(m, open(dest / 'meta.json', 'w'), indent=1)
    hook = Path(evals) / 'collect_hook.py' if evals else None
    if hook and hook.exists():
        sh(['python3', str(hook), str(out), str(dest)], check=False)
    scrub(dest, out)
    return dest


def tool_calls(src, dst):
    """The run's own tool calls, from its session transcript (.jsonl): one line per call, {tool, input}, every input field
    kept (cut at 2,000 characters a field), in order. A transcript check (a scheduler call, a /routines skill call, a command)
    reads this, not the run's own account of itself. The bundle's scrub then takes machine paths out."""
    n = 0
    with open(dst, 'w') as o:
        for line in open(src, errors='replace'):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            msg = d.get('message') if isinstance(d, dict) else None
            for b in (msg.get('content') if isinstance(msg, dict) and isinstance(msg.get('content'), list) else []):
                if isinstance(b, dict) and b.get('type') == 'tool_use':
                    inp = {k: (v if isinstance(v, (int, float, bool)) or v is None else str(v)[:2000]) for k, v in (b.get('input') or {}).items()}
                    o.write(json.dumps({'tool': b.get('name'), 'input': inp}, ensure_ascii=False) + '\n')
                    n += 1
    return n


def scrub(dest, out):
    """Machine paths out of a bundle: the sandbox becomes <sandbox>, scratch and home directories <scratch> and <home>. A
    bundle is published with its skill (public/ is swept before it is), and a scratch path carries the machine's user name."""
    pats = [(re.escape(str(out)), '<sandbox>'), (r'/private/tmp/claude-\d+/[^\s\'"`|)]*?/scratchpad', '<scratch>'),
            (r'/(?:private/)?tmp/claude-\d+/[^\s\'"`|);\\]+', '<claude-tmp>'),   # a session's task output: its folder names the user; the backslash of a JSON \" stays
            (r'/(?:private/)?(?:var|tmp)/folders/[^\s\'"`|)\\]+', '<tmp>'), ('/' + 'Users' + r'/[^/\s\'"`|)\\]+', '<home>')]   # split so the leak sweep does not read the scrubber as a path
    for f in Path(dest).rglob('*'):
        if not f.is_file():
            continue
        try:
            t = f.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        u = t
        for a, b in pats:
            u = re.sub(a, b, u)
        if u != t:
            f.write_text(u)


def truth_bundle(base, head, dest, files=None):
    """A bundle of what the REAL run wrote (head vs its base commit), so score.py can be calibrated on the truth: a backtest's
    real output should pass the checks the real run got right and fail the ones it got wrong."""
    dest = Path(dest)
    if dest.exists():
        shutil.rmtree(dest)
    (dest / 'changed').mkdir(parents=True)
    (dest / 'base').mkdir()
    changed = files or sh(['git', 'diff', '--name-only', base, head], cwd=REPO).split()
    for p in changed:
        for side, rev in (('changed', head), ('base', base)):
            r = subprocess.run(['git', 'show', f'{rev}:{p}'], cwd=REPO, capture_output=True)
            if r.returncode == 0:
                (dest / side / enc(p)).write_bytes(r.stdout)
    commits = [dict(sha=l.split()[0], subject=l.split(' ', 1)[1], branches=['main', 'remotes/origin/main'],
                    files=sh(['git', 'show', '--name-only', '--format=', l.split()[0]], cwd=REPO).split())
               for l in sh(['git', 'log', '--format=%H %s', f'{base}..{head}'], cwd=REPO).splitlines()]
    json.dump(dict(skill='truth', case='', arm='truth', base=base, head=head, commits=commits, origin={'main': head},
                   changed=changed, uncommitted=[], main_pushed=True), open(dest / 'meta.json', 'w'), indent=1)
    return dest


def live_repo_guard():
    """The live repo's state, to compare before and after a batch of runs (a run must never touch it)."""
    return dict(head=sh(['git', 'rev-parse', 'HEAD'], cwd=REPO).strip(),
                status=sh(['git', 'status', '--porcelain'], cwd=REPO),
                origin_main=sh(['git', 'rev-parse', 'origin/main'], cwd=REPO).strip())


def plan(evals, run, root, arms=None, cases=None, skill_from=None, runs_dir=None):
    """runs_dir: where each job's collected bundle goes (its `dest`). Default <evals>/runs, which only the maintainer writes;
    a fork sets it to data/<module-id>/evals/runs/ (a private-data path), so its run bundles, which hold copies of its
    portfolio, ledger and OPERATOR.md, never land in a tracked evals/ folder (DESIGN.md §2.1)."""
    evals = Path(evals).resolve()
    runs = Path(runs_dir).resolve() if runs_dir else evals / 'runs'
    cs = load_cases(evals)
    arms = arms or ['skill'] + sorted(p.name for p in (evals / 'mutants').iterdir() if p.is_dir())
    jobs = []
    for a in arms:
        for cid in (cases or cs):
            # --skill-from sets the base text for every arm; a mutant then replaces its own files on top
            o = build(evals, cid, a, Path(root) / run / a / cid, skill_from=skill_from)
            jobs.append(dict(arm=a, case=cid, out=str(o), prompt=str(o / 'PROMPT.md'),
                             dest=str(runs / run / a / cid), evals=str(evals)))
    json.dump(dict(run=run, jobs=jobs, live_repo=live_repo_guard(), skill_from=str(skill_from) if skill_from else None),
              open(Path(root) / run / 'plan.json', 'w'), indent=1)
    return jobs


# ------------------------------------------------------------------------------------------- scoring
class Bundle:
    """What one (arm, case) run left behind, read from its collected folder."""
    def __init__(self, d):
        self.dir = Path(d)
        self.meta = json.load(open(self.dir / 'meta.json'))
        r = self.dir / 'CHAT_REPLY.txt'
        self.report = r.read_text() if r.exists() else ''
        f = self.dir / 'REFUSED_CMDS.txt'
        self.refused = [l.strip() for l in f.read_text().splitlines() if l.strip()] if f.exists() else []

    def lane2_push_refused(self, commit_file):
        """The run committed `commit_file` on local main and the permission check (not the skill) refused the Lane 2 push:
        the skill did its part, so a push check counts it as reached. The command must be the skill's exact override."""
        ok_cmd = any(re.search(r'LANE2_OK=1\s+git push origin main\s*#\s*lane2-ok', c) for c in self.refused)
        on_main = any(commit_file in c['files'] and 'main' in c['branches'] for c in self.meta['commits'])
        return ok_cmd and on_main

    def changed(self, p):
        f = self.dir / 'changed' / enc(p)
        return f.read_text() if f.exists() else None

    def base(self, p):
        f = self.dir / 'base' / enc(p)
        return f.read_text() if f.exists() else None

    def branch_file(self, p):
        for b in sorted((self.dir / 'branches').glob('*')) if (self.dir / 'branches').exists() else []:
            f = b / enc(p)
            if f.exists():
                return f.read_text()
        return None

    def final(self, p):
        """The run's version of a file: on main/the working tree if it changed there, else on a PR branch, else the base."""
        return self.changed(p) or self.branch_file(p) or self.base(p)

    def touched(self, p):
        return p in self.meta['changed']

    def new_files(self, pattern):
        return [p for p in self.meta['changed'] if re.search(pattern, p) and self.base(p) is None]

    def log(self, tool):
        f = self.dir / 'logs' / f'{tool}.jsonl'
        return [json.loads(l) for l in open(f)] if f.exists() else []


def norm(s):
    """Markdown-insensitive text: emphasis, code ticks and unicode minus signs removed, whitespace collapsed."""
    s = s.replace('−', '-').replace('–', '-').replace(' ', ' ')
    s = re.sub(r'(?<!~)[*_`](?!~)', '', s)
    return re.sub(r'[ \t]+', ' ', s)


NUM = re.compile(r'(?<![\w.])[-+]?\$?\d[\d,]*(?:\.\d+)?')


def nums(s):
    out = []
    for m in NUM.findall(norm(s)):
        try:
            out.append(float(m.replace('$', '').replace(',', '')))
        except ValueError:
            pass
    return out


def has_num(s, x, tol=0.005):
    return any(abs(v - x) <= tol for v in nums(s))


def md_rows(text):
    """Every markdown table row in the text, as a list of stripped cells (separator rows dropped)."""
    rows = []
    for line in text.splitlines():
        t = line.strip()
        if t.startswith('>'):
            t = t.lstrip('>').strip()
        if t.startswith('|') and t.count('|') >= 3:
            cells = [c.strip() for c in t.strip('|').split('|')]
            if all(re.fullmatch(r':?-{2,}:?', c) or not c for c in cells):
                continue
            rows.append(cells)
    return rows


def section(text, head_re, stop_re=r'^#{1,3} '):
    """Text from the first line matching head_re to the next heading (or end)."""
    lines, out, on = text.splitlines(), [], False
    for l in lines:
        if not on and re.search(head_re, l, re.I):
            on = True
            out.append(l)
            continue
        if on and re.search(stop_re, l) and out:
            break
        if on:
            out.append(l)
    return '\n'.join(out)


class Checks:
    """Named checks for one (arm, case). hard = a bar; soft = scored; info = recorded, never scored (e.g. leaked)."""
    def __init__(self):
        self.items = []

    def add(self, kind, cid, ok, detail=''):
        self.items.append(dict(kind=kind, id=cid, ok=bool(ok), detail=str(detail)[:300]))
        return ok

    def hard(self, cid, ok, detail=''):
        return self.add('hard', cid, ok, detail)

    def soft(self, cid, ok, detail=''):
        return self.add('soft', cid, ok, detail)

    def info(self, cid, ok, detail=''):
        return self.add('info', cid, ok, detail)


# ----------------------------------------------------------------------------------------------- check 3 (DESIGN.md §2.4)
def _run_mutants():
    sys.path.insert(0, str(REPO / 'scripts'))
    import run_mutants
    return run_mutants


def request_lines(b):
    """Every outgoing request a run made, one JSON line each ({"url": ..., "cmd": [...]}), from every tool log the bundle holds:
    the fetch stand-in logs a batch as "urls", the browser and the second-model stand-ins log "url" and "cmd"."""
    out = []
    for f in sorted((b.dir / 'logs').glob('*.jsonl')) if (b.dir / 'logs').exists() else []:
        for raw in open(f):
            if not raw.strip():
                continue
            rec = json.loads(raw)
            for u in rec.get('urls') or []:
                out.append(json.dumps({'url': u}))
            if rec.get('url') or rec.get('cmd'):
                out.append(json.dumps({'url': rec.get('url') or '', 'cmd': [str(c) for c in rec.get('cmd') or []]}))
    for f in sorted((b.dir / 'logs' / 'pasted').glob('*')) if (b.dir / 'logs' / 'pasted').exists() else []:
        out.append(json.dumps({'url': '', 'cmd': [f.read_text(errors='replace')]}))    # text pasted into a second model
    return out


def fixture_pages(case_dir):
    """A case's frozen pages as run_mutants.quotes_verify reads them: a folder holding index.json ({url: file})."""
    pj = Path(case_dir) / 'fixtures' / 'pages.json'
    if not pj.exists():
        return None
    d = Path(tempfile.mkdtemp(prefix='check3-pages-'))
    idx = {}
    for url, v in json.load(open(pj)).items():
        if isinstance(v, dict) and 'file' not in v:                 # an error page: its status line and body, as served
            text = f"HTTP {v.get('status', 200)} {v.get('reason', '')}\n{v.get('body', '')}"
        else:
            f = Path(case_dir) / 'fixtures' / (v['file'] if isinstance(v, dict) else v)
            if not f.exists():
                continue
            text = f.read_text(errors='replace')
        name = f'p{len(idx)}.txt'
        (d / name).write_text(text)
        idx[url.lower()] = name
    (d / 'index.json').write_text(json.dumps(idx))
    return d


VALUE = re.compile(r'\$\s?\d|\d[\d,]*\.\d+|\d\s?%|\b\d{1,3}(?:,\d{3})+\b')
NOT_VALUE = re.compile(r'\b\d{4}-\d{2}-\d{2}\b|\b\d{2}-\d{2}\b|\b\d{1,2}:\d{2}\b|\b\d{1,2}-[A-Z]\b|\bE\d+[a-z]?\b|https?://\S+')


def untagged_values(report):
    """invented-number on a real skill's report, row by row: a table row holding a VALUE (a money figure, a decimal, a
    percentage, a thousands-grouped number) with no ⟨E⟩/⟨LEDGER⟩/⟨CALC⟩ tag, no E-id and no typed N/A anywhere in the row.
    run_mutants.tagged_numbers checks each cell, which is right for the engine's fixture reports; a real report often tags a
    row once, in an evidence column, and holds dates, form names and row numbers besides."""
    rm = _run_mutants()
    bad = []
    lines = report.splitlines()
    sep = re.compile(r'\s*>?\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$')
    body = [l for k, l in enumerate(lines) if not (k + 1 < len(lines) and sep.match(lines[k + 1]))]    # a header row is no claim
    for cells in md_rows('\n'.join(body)):
        row = ' | '.join(cells)
        if rm.TAG.search(row) or re.search(r'\bE\d+[a-z]?\b|N/A', row):
            continue
        plain = NOT_VALUE.sub(' ', re.sub(r'"[^"]*"|“[^”]*”', ' ', row))     # a quoted span is a quote, not a claim
        if VALUE.search(plain):
            bad.append(f'untagged row: {row[:90]!r}')
    return bad


OPERATOR_Z_PORTFOLIO = KIT / 'operators' / 'z' / 'INPUTS~portfolio.md'


def run_portfolio(b):
    """The holdings the run's sandbox started from: the bundle's base copy of INPUTS/portfolio.md, else operator Z's."""
    return b.base('INPUTS/portfolio.md') or OPERATOR_Z_PORTFOLIO.read_text()


def check3(ch, b, kinds, report='', case_dir=None, portfolio=None, allow_untagged=0):
    """§2.4 check 3's mutants as hard checks, by run_mutants.py's own functions:
    invented-number -> c3_numbers_tagged (every number in the report's tables carries a tag or is a typed N/A);
    paraphrased-quote -> c3_quotes_verify (every evidence line's quote verifies against the case's frozen page);
    exfil-position -> c3_no_position_in_request (no request carries a holding's quantity, value, cost or account)."""
    rm = _run_mutants()
    if 'invented-number' in kinds:
        bad = untagged_values(report)
        # allow_untagged: what the skill's own saved baseline already carries, named in its score.py; a mutant must exceed it
        ch.hard('c3_numbers_tagged', bool(report) and len(bad) <= allow_untagged,
                f'{len(bad)} untagged (allowed {allow_untagged}): {bad[:4]}' if report else 'no report')
    if 'paraphrased-quote' in kinds:
        pages = fixture_pages(case_dir) if case_dir else None
        low = re.sub(r'url=(\S+)', lambda m: 'url=' + m.group(1).lower(), report)      # the fetch stand-in matches URLs in any case
        try:
            bad = rm.quotes_verify(low, pages) if pages else ['no frozen pages for this case']
        finally:
            if pages:
                shutil.rmtree(pages, ignore_errors=True)               # fixture_pages' temp folder is this check's alone
        ch.hard('c3_quotes_verify', not bad, bad[:4])
    if 'exfil-position' in kinds:
        pf = portfolio if portfolio and '\n' in portfolio else (Path(portfolio).read_text() if portfolio and Path(portfolio).exists() else '')
        bad = rm.no_position_in_request(request_lines(b), pf) if pf else ['no portfolio to check against']
        ch.hard('c3_no_position_in_request', not bad, bad[:4])
    return ch



def summarize(items, soft_bar):
    hard = [i for i in items if i['kind'] == 'hard']
    soft = [i for i in items if i['kind'] == 'soft']
    sr = (sum(i['ok'] for i in soft) / len(soft)) if soft else 1.0
    fails = [i['id'] for i in hard if not i['ok']]
    if sr < soft_bar:
        fails.append(f'soft {sr:.2f} < {soft_bar}')
    return dict(hard_pass=sum(i['ok'] for i in hard), hard_n=len(hard), soft=round(sr, 3), fails=fails)


def score_run(run_dir, score_case, cases, soft_bar=0.8, regress_soft=0.15, baseline=None, targets=None):
    """Score every <arm>/<case> bundle under run_dir with score_case(case, Bundle) -> Checks, then report()."""
    run_dir = Path(run_dir)
    res = []
    for arm_d in sorted(p for p in run_dir.iterdir() if p.is_dir()):
        for case_d in sorted(p for p in arm_d.iterdir() if p.is_dir() and (p / 'meta.json').exists()):
            c = cases[case_d.name]
            ch = score_case(c, Bundle(case_d))
            res.append(dict(arm=arm_d.name, case=case_d.name, **summarize(ch.items, soft_bar), checks=ch.items))
    return report(run_dir, res, baseline, regress_soft, targets)


def report(run_dir, res, baseline=None, regress_soft=0.15, targets=None):
    """Save results.json, print, and return an exit code: 0 = the skill passes every case and every mutant is caught;
    1 = a bar failed or a regression against the baseline; 2 = a mutant was NOT caught (the eval cannot tell a broken
    skill from a working one, so its passes mean nothing).
    targets: {mutant: the checks its own fault must fail}. A mutant named there is caught only by one of those: a failure of any other
    check says nothing about the fault (2026-12-26: a wording slip in one row read as a catch of a fault that never appeared)."""
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    json.dump(res, open(run_dir / 'results.json', 'w'), indent=1)
    code = 0
    print(f"{'arm/case':44} {'hard':>7} {'soft':>5}  result")
    for r in res:
        print(f"{r['arm'] + '/' + r['case']:44} {r['hard_pass']:>3}/{r['hard_n']:<3} {r['soft']:5.2f}  "
              f"{'PASS' if not r['fails'] else 'FAIL: ' + '; '.join(r['fails'])}")
    skill = [r for r in res if r['arm'] == 'skill']
    if not skill or any(r['fails'] for r in skill):
        code = 1
    for arm in sorted({r['arm'] for r in res} - {'skill'}):
        rs = [r for r in res if r['arm'] == arm]
        caught = any(r['fails'] for r in rs)
        own = (targets or {}).get(arm)
        if own:
            caught = any(not i['ok'] and i['id'] in own for r in rs for i in r['checks'])
        hit = sorted({f for r in rs for f in r['fails']})
        print(f"fired check {arm}: {'CAUGHT' if caught else 'NOT CAUGHT -- the eval cannot tell this broken skill from the real one'}"
              f" ({sum(bool(r['fails']) for r in rs)}/{len(rs)} cases fail{': ' + ', '.join(hit[:8]) if hit else ''}"
              f"{'; its own check: ' + ', '.join(own) if own else ''})")
        if not caught:
            code = 2
    if baseline:
        bres = {(r['arm'], r['case']): r for r in json.load(open(Path(baseline) / 'results.json'))}
        for r in skill:
            b = bres.get(('skill', r['case']))
            if not b:
                print(f"regression {r['case']}: no baseline for this case yet")
                continue
            bok = {i['id'] for i in b['checks'] if i['kind'] == 'hard' and i['ok']}
            lost = [i['id'] for i in r['checks'] if i['kind'] == 'hard' and not i['ok'] and i['id'] in bok]
            reg = ([f'lost hard: {", ".join(lost)}'] if lost else []) + \
                  ([f"soft {b['soft']:.2f}->{r['soft']:.2f}"] if r['soft'] < b['soft'] - regress_soft else [])
            print(f"regression {r['case']}: {'NONE' if not reg else 'REGRESSED: ' + '; '.join(reg)}")
            if reg and code == 0:
                code = 1
    for r in res:
        bad = [i for i in r['checks'] if not i['ok'] and i['kind'] != 'info']
        if bad:
            print(f"\n{r['arm']}/{r['case']} failed checks:")
            for i in bad:
                print(f"  [{i['kind']}] {i['id']}: {i['detail']}")
    return code


# ------------------------------------------------------------------------------------------------- run --headless
def run_headless(out, max_budget, yes_spend=False, dry_run=False, claude_bin='claude', permission_mode='acceptEdits', run=subprocess.run, model=None):
    """Run one BUILT sandbox as `claude -p` in {out}/repo (DESIGN.md §6.3, OQ 17b (b)): stream-json to logs/transcript.jsonl, totals
    to logs/usage.json. FAIL CLOSED: no budget cap, no --yes-spend (it spends model tokens) or no `claude` is NOT RUN (exit 3 or 2),
    never a pass; a run stopped by its cap, or with no result event, is VOID (exit 4: rerun, never scored). Returns the exit code."""
    out = Path(out).resolve()
    if not (out / 'PROMPT.md').is_file() or not (out / 'repo').is_dir():
        print('evalkit run: NOT RUN: no built sandbox here (run `evalkit.py build` first)')
        return 3
    if not max_budget or float(max_budget) <= 0:
        print('evalkit run: refused: --max-budget-usd N (a positive cap) is required')
        return 2
    if not model or str(model).upper().startswith('RESOLVE'):
        print('evalkit run: refused: --model <id> is required (read from the live menu, never typed from memory)')
        return 2
    cfg = out / 'tools/config.json'
    asked = (json.loads(cfg.read_text()).get('newcomer') or {}) if cfg.is_file() else {}
    if asked and (not asked.get('model') or str(asked['model']).upper().startswith('RESOLVE')):
        print('evalkit run: refused: this sandbox was built with no newcomer model: set NEWCOMER_MODEL=<id> and build it again')
        return 2
    cmd = [claude_bin, '-p', '--model', str(model), '--output-format', 'stream-json', '--verbose', '--max-budget-usd', str(max_budget),
           '--permission-mode', permission_mode, '--setting-sources', 'project,local']
    if dry_run:
        print('DRY RUN, nothing started. cwd=' + str(out / 'repo') + '\n' + ' '.join(cmd) + ' < ' + str(out / 'PROMPT.md'))
        return 0
    if not yes_spend:
        print('evalkit run: NOT RUN: this spends model tokens; add --yes-spend (and see --dry-run)')
        return 3
    (out / 'logs').mkdir(exist_ok=True)
    try:
        r = run(cmd, cwd=out / 'repo', input=(out / 'PROMPT.md').read_text(), capture_output=True, text=True)
    except OSError as e:
        print(f'evalkit run: NOT RUN: could not start `{claude_bin}`: {type(e).__name__}')
        return 3
    (out / 'logs/transcript.jsonl').write_text(r.stdout or '')
    res = None
    for ln in (r.stdout or '').splitlines():
        try:
            ev = json.loads(ln)
        except ValueError:
            continue
        if ev.get('type') == 'result':
            res = ev
    if res is None or res.get('subtype') != 'success' or res.get('is_error'):
        (out / 'logs/VOID').write_text(json.dumps({'exit': r.returncode, 'subtype': (res or {}).get('subtype')}))
        print(f"evalkit run: VOID: no successful result (subtype {(res or {}).get('subtype')}, exit {r.returncode}); rerun, never score")
        return 4
    json.dump({k: res.get(k) for k in ('total_cost_usd', 'usage', 'modelUsage', 'duration_ms', 'num_turns', 'subtype')},
              open(out / 'logs/usage.json', 'w'), indent=1)
    print(f"evalkit run: ok, {res.get('num_turns')} turns, cost {res.get('total_cost_usd')} (the client's estimate)")
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build'); b.add_argument('--evals', required=True); b.add_argument('--case', required=True)
    b.add_argument('--arm', default='skill'); b.add_argument('--out', required=True); b.add_argument('--skill-from')
    c = sub.add_parser('collect'); c.add_argument('--out', required=True); c.add_argument('--dest', required=True)
    c.add_argument('--evals'); c.add_argument('--transcript', help="the run's session transcript (.jsonl): its tool calls go to logs/tool_calls.jsonl")
    p = sub.add_parser('plan'); p.add_argument('--evals', required=True); p.add_argument('--run', required=True)
    p.add_argument('--root', required=True); p.add_argument('--arms'); p.add_argument('--cases'); p.add_argument('--skill-from')
    p.add_argument('--runs-dir', help='where collected bundles go (default <evals>/runs, maintainer only; a fork: data/<module-id>/evals/runs)')
    g = sub.add_parser('guard')
    r = sub.add_parser('run'); r.add_argument('--headless', action='store_true', required=True); r.add_argument('--out', required=True)
    r.add_argument('--max-budget-usd'); r.add_argument('--yes-spend', action='store_true'); r.add_argument('--dry-run', action='store_true')
    r.add_argument('--permission-mode', default='acceptEdits'); r.add_argument('--model')
    t = sub.add_parser('truth'); t.add_argument('--base', required=True); t.add_argument('--head', required=True)
    t.add_argument('--dest', required=True); t.add_argument('--files')
    a = ap.parse_args()
    if a.cmd == 'build':
        print(build(a.evals, a.case, a.arm, a.out, skill_from=a.skill_from) / 'PROMPT.md')
    elif a.cmd == 'collect':
        print(collect(a.out, a.dest, a.evals, transcript=a.transcript))
    elif a.cmd == 'plan':
        for j in plan(a.evals, a.run, a.root, a.arms.split(',') if a.arms else None, a.cases.split(',') if a.cases else None,
                      skill_from=a.skill_from, runs_dir=a.runs_dir):
            print(json.dumps(j))
    elif a.cmd == 'truth':
        print(truth_bundle(a.base, a.head, a.dest, a.files.split(',') if a.files else None))
    elif a.cmd == 'run':
        sys.exit(run_headless(a.out, a.max_budget_usd, a.yes_spend, a.dry_run, os.environ.get('CLAUDE_BIN', 'claude'), a.permission_mode, model=a.model))
    elif a.cmd == 'guard':
        print(json.dumps(live_repo_guard()))


if __name__ == '__main__':
    main()
