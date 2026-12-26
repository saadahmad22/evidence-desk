#!/usr/bin/env python3
"""Re-measure a saved run's leak sweep after a fix to the TEMPLATE's sweep files, with zero model tokens.

The fork a run leaves is rebuilt from its bundle: `git archive <source_commit>:public` (the skills' evals/ folders and scripts/skill-evals
removed, as evalkit build removes them), then the run's own diff.patch.txt applied. The sweep runs twice: first with the sweep files of the
source commit (it must reproduce the bundle's logs/ops.json, or the rebuild is not the run's fork and nothing is written),
then with this checkout's scripts/leak-sweep.sh and scripts/leak-template-exempt. The result goes to logs/ops_resweep.json,
beside ops.json, never over it; score.py reads it for ops_sweep_clean and prints both.

Only for a change to the template's own sweep files: the fork's files are the run's, byte for byte. A change the run could
have answered differently (a skill edit, a new question) needs the run itself again.
usage: resweep.py <bundle-dir> [--fix "<what changed>"]
"""
import hashlib, json, re, subprocess, sys, tempfile, shutil
from pathlib import Path

E = Path(__file__).resolve().parent
PUB = E.parents[3]
GIT = PUB.parent
FILES = ['scripts/leak-sweep.sh', 'scripts/leak-template-exempt']


def sweep(repo, out):
    sw = subprocess.run(['bash', 'scripts/leak-sweep.sh'], cwd=repo, capture_output=True, text=True, errors='replace',
                        env={'PATH': '/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin', 'HOME': str(out), 'LANG': 'en_US.UTF-8'})
    txt = (sw.stdout + sw.stderr).strip().replace(str(repo.resolve()), '<sandbox>/repo').replace(str(repo), '<sandbox>/repo')
    lines = txt.splitlines()
    return dict(exit=sw.returncode, first=lines[-1:] if txt else [], count=count_line(lines), hits=hit_list(lines))


def count_line(lines):
    """The sweep's own count lines: '<n> hit(s) in files ...' and the private-fork '<m> hit(s) in ... data files'."""
    return [re.sub(r'<sandbox>/repo|/\S+/repo', '.', l) for l in lines if re.search(r'\d+ hit\(s\)', l)]


def hit_list(lines):
    return sorted(l.split(':', 2)[0] + ':' + l.split(':', 2)[1] for l in lines if re.match(r'\./[^:]+:\d+:', l))


def run_log(b):
    """The run's own last full sweep output, where its bundle kept one (logs/sweep*.txt, sweep-*.txt), else None."""
    logs = sorted((b / 'logs').glob('sweep*.txt'))
    return logs[-1].read_text(errors='replace').splitlines() if logs else None


def main():
    b = Path(sys.argv[1]).resolve()
    fix = sys.argv[sys.argv.index('--fix') + 1] if '--fix' in sys.argv else 'the template sweep files at this checkout'
    meta = json.load(open(b / 'meta.json'))
    ops = json.load(open(b / 'logs/ops.json'))
    out = Path(tempfile.mkdtemp(prefix='resweep.'))
    repo = out / 'repo'
    repo.mkdir()
    try:
        ar = subprocess.run(['git', '-C', str(GIT), 'archive', meta['source_commit'] + ':public'], capture_output=True, check=True)
        subprocess.run(['tar', '-x', '-C', str(repo)], input=ar.stdout, check=True)
        for d in list((repo / '.claude/skills').glob('*/evals')) + [repo / 'scripts/skill-evals']:   # as evalkit build does
            shutil.rmtree(d, ignore_errors=True)
        g = lambda *a: subprocess.run(['git', '-c', 'user.email=resweep@invalid', '-c', 'user.name=resweep', *a], cwd=repo,
                                      capture_output=True, text=True, check=True)
        g('init', '-q'); g('add', '-A'); g('commit', '-qm', 'base')
        g('apply', str(b / 'diff.patch.txt'))
        before = sweep(repo, out)
        # reproduce the run's result in full, not only its exit: the exit, the last line (the private-fork count) from
        # ops.json, and, where the bundle kept the run's own last sweep, its count lines and its hit list
        want_last = [re.sub(r'<sandbox>/repo|/\S+/repo', '.', l) for l in ops['sweep'].get('first', [])]
        got_last = [re.sub(r'<sandbox>/repo|/\S+/repo', '.', l) for l in before['first']]
        bad = []
        if before['exit'] != ops['sweep']['exit']:
            bad.append(f"exit {before['exit']}, ops.json {ops['sweep']['exit']}")
        if got_last != want_last:
            bad.append(f'last line {got_last}, ops.json {want_last}')
        if 'hits' in ops['sweep'] and before['hits'] != ops['sweep']['hits']:
            bad.append(f"hit list differs from ops.json ({len(before['hits'])} vs {len(ops['sweep']['hits'])})")
        rl = run_log(b)
        if rl is not None and 'hits' not in ops['sweep']:
            if count_line(rl) != before['count'] or hit_list(rl) != before['hits']:
                bad.append(f"count/hits {before['count']} / {len(before['hits'])} hits, the run's last sweep log "
                           f'{count_line(rl)} / {len(hit_list(rl))} hits')
        if bad:
            sys.exit('REFUSED: the rebuilt fork does not reproduce the run\'s sweep (' + '; '.join(bad) + '): the rebuild is '
                     'not the run\'s fork, so nothing is written')
        before['compared'] = ['exit', 'last line'] + (['hit list (ops.json)'] if 'hits' in ops['sweep'] else []) + \
                             (['count lines and hit list (the run\'s last sweep log)'] if rl is not None and 'hits' not in ops['sweep'] else [])
        for f in FILES:
            src = PUB / f
            if src.exists():
                shutil.copy(src, repo / f)
        after = sweep(repo, out)
    finally:
        shutil.rmtree(out, ignore_errors=True)
    rec = dict(template_fix=fix, files={f: 'sha256:' + hashlib.sha256((PUB / f).read_bytes()).hexdigest()[:12] for f in FILES
                                         if (PUB / f).exists()},
               sweep_as_run=ops['sweep'], sweep_reproduced=before, sweep=after)
    json.dump(rec, open(b / 'logs/ops_resweep.json', 'w'), indent=1)
    print(f"{b.parent.name}/{b.name}: as run exit {ops['sweep']['exit']} (reproduced {before['exit']}); after the fix exit "
          f"{after['exit']}: {after['first']}")


if __name__ == '__main__':
    main()
