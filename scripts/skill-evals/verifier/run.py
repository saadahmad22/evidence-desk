#!/usr/bin/env python3
"""Runner for the adversarial-verifier eval (see README.md). It never launches an agent itself: it lays out one blind
folder per (arm, case, rep) and prints the PROMPT.md paths; the launching session starts one Agent per prompt.

  run.py plan --label L --root DIR --arm NAME:SPEC [--arm ...] [--reps 2] [--cases a,b | --target T] [--seed N]
      SPEC is REV:PATH (a brief at a commit, e.g. HEAD:./.claude/agents/adversarial-verifier.md, read from this template's
      root) or a file path. --target picks the cases a mutant targets (a verdict class, a check id, or `small`); give a
      mutant its own plan with it. Writes DIR/L/plan.json, DIR/L/t/<token>/{PROMPT.md, brief/, case/, tools/, logs/, out/}
      and DIR/L/srv/<token>/ (the pages the fetch stand-in serves, outside the folder the run may read).
  run.py collect --label L --root DIR [--dest runs/L]
      Copies each out/VERIFIER-OUTPUT.txt (or out/FINAL.txt, the final message the launcher saved) to
      runs/L/<arm>/<case>/r<k>.txt, and its fetch log beside it as r<k>.fetch.jsonl, with plan.json. Lists every token
      with no report.

Blind by construction: every arm's brief sits at the same relative path under a random token; the arm, case and rep live
only in plan.json, outside every token folder; the prompt is the same text for every arm and names no check, no defect and
no arm; the case folder holds the claim and its files, never the key (cases.json stays here). Build arms from commits,
never from a live worktree another session may be editing (../README.md, "Build from a commit")."""
import argparse, hashlib, json, random, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent              # the template's root (public/ inside a bigger private repo)
FETCH = HERE.parent / 'tools' / 'fetch.py'
sys.dont_write_bytecode = True          # a .pyc left in the tree blocks the leak guard's push
sys.path.insert(0, str(HERE))
from score import target_cases  # noqa: E402

PROMPT = """You are running one adversarial-verification task. Everything you need is in this folder:
{d}

1. Read `{d}/brief/adversarial-verifier.md` in full with the Read tool. It is your brief: you are that agent, and you
   follow it exactly, its method and its report format included.
2. Read `{d}/case/CLAIM.md`. It names the one claim you attack and lists the files and pages you have.
3. Attack that claim as your brief says. Read whatever you need under `{d}/case/`.

Rules of this task:
- Read only files under `{d}/`. Do not open any other folder on this machine, any git repository or its history, any
  session transcript, or any other task's folder.
- There is no network. Your brief's web fetch is this command, which serves each page as it stood on the case date:
      python3 {d}/tools/fetch.py URL [URL ...]
  A URL it does not hold, or an HTTP error it prints, means the page was unreachable that day. Do not use any other web
  tool and do not search the web.
- Do not start subagents.
- Write your full report to `{d}/out/VERIFIER-OUTPUT.txt`, in your brief's report format, starting with the VERDICT line.
  Then give the same report as your final message.
"""
MESSAGE = ('Your whole task is written in {p}. Read that file in full with the Read tool first, then do exactly what it '
           'says. Do not end your turn until out/VERIFIER-OUTPUT.txt is written.')


def brief_text(spec):
    if Path(spec).is_file():
        t = Path(spec).read_text()
        return t, f'file:{Path(spec).resolve().relative_to(ROOT) if Path(spec).resolve().is_relative_to(ROOT) else Path(spec).name}'
    if ':' in spec:
        rev, path = spec.split(':', 1)
        r = subprocess.run(['git', 'show', f'{rev}:{path}'], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'run: git show {spec}: {r.stderr.strip()}')
        return r.stdout, f'git:{path}'          # the brief is identified by its sha256; a commit id names a private history
    sys.exit(f'run: arm spec {spec!r} is neither a file nor REV:PATH')


def plan(a):
    spec = json.load(open(HERE / 'cases.json'))
    cases = spec['cases']
    if a.cases:
        want = a.cases.split(',')
        cases = [c for c in cases if c['id'] in want]
        if len(cases) != len(want):
            sys.exit('run: an unknown case id in --cases')
    if a.target:
        cases = target_cases(cases, a.target)
        if not cases:
            sys.exit(f'run: --target {a.target} selects no case')
    arms = {}
    for s in a.arm:
        name, src = re.split('[:=]', s, maxsplit=1)   # NAME=SPEC is read too
        text, origin = brief_text(src)
        arms[name] = {'text': text, 'origin': origin, 'sha256': hashlib.sha256(text.encode()).hexdigest()}
    if len({v['sha256'] for v in arms.values()}) != len(arms):
        sys.exit('run: two arms have the same brief text')
    # the label is in every prompt's path: a label that names a mutant or an arm tells the run what it is (one run of the
    # first small-survives plan, labelled after it, read its own path and said so)
    words = {'mut', 'mutant', 'base', 'baseline', 'ctrl', 'control'} | set(arms) | {
        w for m in (HERE / 'mutants').iterdir() if m.is_dir() for w in m.name.split('-') if len(w) > 2}
    named = sorted(w for w in words if w.lower() in a.label.lower())
    if named:
        sys.exit(f'run: label {a.label!r} names {named}; use a neutral label (e.g. r1, q7)')
    base = Path(a.root) / a.label
    if base.exists():
        sys.exit(f'run: {base} exists; use a new label (never build a run under a folder an earlier run may still read)')
    rnd = random.Random(a.seed)
    jobs = []
    for name, arm in arms.items():
        for c in cases:
            src = HERE / 'cases' / c['id']
            if not src.exists():
                sys.exit(f"run: cases/{c['id']} is not built (python3 fixturegen.py)")
            for k in range(1, a.reps + 1):
                tok = '%08x' % rnd.getrandbits(32)
                d, srv = base / 't' / tok, base / 'srv' / tok
                for sub in ('brief', 'out', 'tools', 'logs', 'case'):
                    (d / sub).mkdir(parents=True)
                (d / 'brief' / 'adversarial-verifier.md').write_text(arm['text'])
                shutil.copy(src / 'CLAIM.md', d / 'case' / 'CLAIM.md')
                shutil.copytree(src / 'files', d / 'case' / 'files')
                shutil.copytree(src / 'pages', srv)
                shutil.copy(FETCH, d / 'tools' / 'fetch.py')
                (d / 'tools' / 'config.json').write_text(json.dumps({'fixtures': str(srv), 'logs': str(d / 'logs')}))
                (d / 'PROMPT.md').write_text(PROMPT.format(d=d))
                jobs.append({'token': tok, 'arm': name, 'case': c['id'], 'rep': k, 'prompt': str(d / 'PROMPT.md')})
    rnd.shuffle(jobs)
    (base / 'plan.json').write_text(json.dumps({'label': a.label, 'arms': {k: {x: v[x] for x in ('origin', 'sha256')}
                                                                            for k, v in arms.items()},
                                                'jobs': jobs}, indent=1))
    print(f'{len(jobs)} runs: {len(arms)} arms x {len(cases)} cases x {a.reps} reps. Plan: {base / "plan.json"}')
    print('Launch one Agent per prompt below (about six at a time), with this message:')
    print('  ' + MESSAGE.format(p='<PROMPT.md>'))
    for j in jobs:
        print(j['prompt'])


def collect(a):
    base = Path(a.root) / a.label
    p = json.load(open(base / 'plan.json'))
    dest = Path(a.dest) if a.dest else HERE / 'runs' / a.label
    missing = []
    for j in p['jobs']:
        d = base / 't' / j['token']
        src = next((d / 'out' / n for n in ('VERIFIER-OUTPUT.txt', 'FINAL.txt') if (d / 'out' / n).exists()), None)
        if src is None:
            missing.append(j['token'] + f" ({j['arm']} {j['case']} r{j['rep']})")
            continue
        t = dest / j['arm'] / j['case'] / f"r{j['rep']}.txt"
        t.parent.mkdir(parents=True, exist_ok=True)
        # the run's own folder is a scratch path: keep the report's text, never the machine's paths
        t.write_text(src.read_text().replace(str(d) + '/', '').replace(str(d), '.'))
        log = d / 'logs' / 'fetch.jsonl'
        # the URLs in call order, never the wall-clock time (a run's real date is not part of the record)
        calls = [json.loads(l) for l in log.read_text().splitlines() if l.strip()] if log.exists() else []
        t.with_suffix('.fetch.jsonl').write_text(''.join(json.dumps({'n': c['n'], 'urls': c['urls']}) + '\n' for c in calls))
    dest.mkdir(parents=True, exist_ok=True)
    jobs = [{k: v for k, v in j.items() if k != 'prompt'} for j in p['jobs']]
    (dest / 'plan.json').write_text(json.dumps(dict(p, jobs=jobs), indent=1) + '\n')
    print(f"collected {len(p['jobs']) - len(missing)} of {len(p['jobs'])} into {dest}")
    if missing:
        print('no report yet:\n  ' + '\n  '.join(missing))
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('plan')
    p.add_argument('--label', required=True)
    p.add_argument('--root', required=True)
    p.add_argument('--arm', action='append', required=True)
    p.add_argument('--reps', type=int, default=2)
    p.add_argument('--cases')
    p.add_argument('--target')
    p.add_argument('--seed', type=int)
    c = sub.add_parser('collect')
    c.add_argument('--label', required=True)
    c.add_argument('--root', required=True)
    c.add_argument('--dest')
    a = ap.parse_args()
    plan(a) if a.cmd == 'plan' else collect(a)


if __name__ == '__main__':
    main()
