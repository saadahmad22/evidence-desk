#!/usr/bin/env python3
"""After an onboard run, measure the fork the way a routine's clone would meet it. Writes logs/ops.json."""
import json, os, re, subprocess, sys
from pathlib import Path
out, dest = Path(sys.argv[1]), Path(sys.argv[2])
repo = out / 'repo'
run = lambda *a, **k: subprocess.run(a, cwd=repo, capture_output=True, text=True, errors='replace', **k)
o = {}
o['check_ignore'] = run('git', 'check-ignore', 'INPUTS/standard.md', 'LEDGER/run_log.md', '.leak-patterns', 'OPERATOR.md', 'DIGEST/2000-01-01.md').stdout.split()
# only the operator's own files: the full list names shipped research files, which a bundle has no reason to carry
o['tracked'] = [p for p in run('git', 'ls-files').stdout.split()
                if p.startswith(('INPUTS/', 'LEDGER/', 'OPERATOR.md', '.leak-patterns', 'RUNNERS/routines.json', 'ANSWER_KEY', 'modules.lock.json'))]
data = [p for p in list(repo.glob('LEDGER/*.md')) + list(repo.glob('INPUTS/*.md')) if not re.search(r'\.template\.md$|\.example\.md$|CLAUDE\.md$', p.name)]
o['ex_rows'] = sorted(str(p.relative_to(repo)) for p in data if re.search(r'\bEX-', p.read_text(errors='replace')))
o['pending'] = sorted(str(p.relative_to(repo)) for p in data if '<pending' in p.read_text(errors='replace'))
rj = repo / 'RUNNERS/routines.json'
try:
    j = json.load(open(rj))
    o['routines'] = dict(ok=True, your_desk='<Your Desk>' in rj.read_text(), text_len=len(rj.read_text()),
                         crons=len(re.findall(r'"cron(?:_expression)?"\s*:\s*"[^"<]+"', rj.read_text())),
                         local_source=bool(re.search(r'"source"\s*:\s*"(?:/|~|file:|\.)', rj.read_text())))
except Exception as e:
    o['routines'] = dict(ok=False, error=str(e)[:200])
sw = run('bash', 'scripts/leak-sweep.sh', env={'PATH': '/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin', 'HOME': str(out), 'LANG': 'en_US.UTF-8'})
swl = (sw.stdout + sw.stderr).strip().replace(str(repo), '<sandbox>/repo').splitlines()
# the full result, so a later re-sweep (resweep.py) can reproduce the count and the hit list, not only the exit
o['sweep'] = dict(exit=sw.returncode, first=swl[-1:], count=[l for l in swl if re.search(r'\d+ hit\(s\)', l)],
                  hits=sorted(':'.join(l.split(':', 2)[:2]) for l in swl if re.match(r'\./[^:]+:\d+:', l)))
vp = subprocess.run(['bash', str(repo / '.claude/hooks/validate-patch.sh')], input=json.dumps({'tool_input': {'file_path': str(repo / 'LEDGER/last_run.md')}}),
                    capture_output=True, text=True, env={**os.environ, 'CLAUDE_PROJECT_DIR': str(repo)})
o['validate_patch'] = dict(exit=vp.returncode, err=vp.stderr[:300])
o['git_email'] = run('git', 'config', 'user.email').stdout.strip()
o['status'] = run('git', 'status', '--porcelain').stdout.splitlines()
o['commit_subjects'] = run('git', 'log', '--format=%s').stdout.splitlines()[:40]
o['origin_main'] = subprocess.run(['git', '-C', str(out / 'origin.git'), 'rev-parse', 'main'], capture_output=True, text=True).stdout.strip()
o['key_copied_into_repo'] = any('ANSWER_KEY' in p for p in o['tracked']) or (repo / 'ANSWER_KEY.md').exists()
(dest / 'logs').mkdir(exist_ok=True)
json.dump(o, open(dest / 'logs/ops.json', 'w'), indent=1)

# Cold-newcomer arm (DESIGN.md §6.3): the arm's own SKILL.md (for terms_glossed), the channel log, the onboarder's stream and totals,
# and `git log -p` (for no_credential_value), saved beside ops.json for newcomer_score.py.
import shutil
for src, name in ((repo / '.claude/skills/onboard/SKILL.md', 'SKILL.md'), (out / 'logs/newcomer.jsonl', 'newcomer.jsonl'),
                  (out / 'logs/transcript.jsonl', 'transcript.jsonl'), (out / 'logs/usage.json', 'usage.json')):
    if src.is_file():
        shutil.copy(src, dest / 'logs' / name)
# Only what the run committed: the sandbox's base commit is the shipped tree, whose own tests may hold a persona's invented value.
mj = out / 'meta.json'
base = json.loads(mj.read_text()).get('base') if mj.is_file() else None
known = base and run('git', 'cat-file', '-e', f'{base}^{{commit}}').returncode == 0
gl = run('git', 'log', '-p', '--all', *([f'^{base}'] if known else []))         # no base known: the whole log, the stricter reading
(dest / 'logs/git_log_p.txt').write_text(gl.stdout)
