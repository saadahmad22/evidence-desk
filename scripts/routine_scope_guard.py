#!/usr/bin/env python3
"""routine_scope_guard.py — a routine commit may only touch what its routine writes.

Why: a weekly-brief run was meant to add one file, its brief. It committed a stale working tree on top of a current HEAD and
deleted dozens of files and reverted dozens more — the shared rules, the prompts, the operator's file, the ledger. Nothing
stopped it. Every routine's output is a short, known list, so anything else in a routine commit is the sign of that failure.

What each routine writes, read from RUNNERS/routine_<L>.md § Write back (Lane 1 to main, Lane 2 on a PR branch — both are
pushed, so both are in scope) and from REFERENCE/CLAUDE.md § 1 (dated research a run generates, never overwritten):
  W  TESTS/RUN_W-<date>.md · LEDGER/ last_run, signals, run_log, scorecard, themes · PR: screen_ledger, theses, watchlist,
     adjustment, trades
  X  TESTS/RUN_X-<instrument>-<date>.md · LEDGER/ run_log, x_queue · PR: theses, screen_ledger, trades
  D  TESTS/RUN_D-<date>.md · LEDGER/ run_log, themes · PR: watchlist · REFERENCE/discovery_<date>.md (a run's full working)
  M  TESTS/RUN_M-<date>.md · LEDGER/ run_log, last_run, themes · PR: theses, screen_ledger, trades, INPUTS/portfolio.md ·
     REFERENCE/lookthrough_<date>.md (M4's look-through)
  Q  TESTS/RUN_Q-<date>.md · LEDGER/ run_log, last_run, allocation_rules · PR: trades, watchlist, INPUTS/portfolio.md
  B  DIGEST/<date>.md — the weekly brief, nothing else
  No routine writes REFERENCE/standard_research_<date>.md (the operator's own research into the standard) — a human commit.

The enforced scope is that table's union for the research letters, not each letter's own row: a refused push loses a cloud
run's evidence with its clone, so the line is drawn where the failure lives — a deletion, or a change to anything that is not
run output — not at which letter wrote which ledger file:
  B          : add/modify DIGEST/ only
  W X D M Q  : add/modify LEDGER/ (never its CLAUDE.md or *.template.md), TESTS/ (never its CLAUDE.md),
               INPUTS/portfolio.md; ADD REFERENCE/lookthrough_*.md and REFERENCE/discovery_*.md (dated, never overwritten).
               Never delete, never rename, never touch rules, prompts, runners, scripts, hooks or OPERATOR.md.
A commit is a routine commit when its subject starts with "<LETTER>-YYYY-MM-DD" — the convention in RUNNERS/_SHARED.md
(`git commit -m "<LETTER>-<date>: …"`). Other commits (a human, an interactive session, /onboard) are not checked here.
A merge commit is judged against its first parent, the branch it was made on: `git diff-tree <merge>` alone prints nothing for
a merge, so a routine-subject merge that deleted the shared rules and the operator's file passed as clean.

Usage: routine_scope_guard.py [REV...]    (default origin/main..HEAD; a single commit C means C^..C, or C alone for a root
       commit; several revs go to git log as given — the pre-push hook passes NEW ^<the remote's tip> ^<that remote's main>,
       so only commits not yet on that remote are judged)
Exit 0 = clean, 2 = violation (printed), 1 = git error.
"""
import re, subprocess, sys

RESEARCH = [
    (re.compile(r'^LEDGER/(?!CLAUDE\.md$)(?![^/]*\.template\.md$)[^/]+$'), 'AM'),
    (re.compile(r'^TESTS/(?!CLAUDE\.md$)'), 'AM'),
    (re.compile(r'^INPUTS/portfolio\.md$'), 'AM'),
    (re.compile(r'^REFERENCE/(lookthrough|discovery)_[^/]+\.md$'), 'A'),
]
SCOPE = {'B': [(re.compile(r'^DIGEST/'), 'AM')]}
for L in 'WXDMQ':
    SCOPE[L] = RESEARCH
SUBJ = re.compile(r'^([BWXDMQ])-\d{4}-\d\d-\d\d')


def allowed(letter, status, path):
    """True when routine <letter> may make a change of git <status> (A, M, D, R…) to <path>."""
    return any(rx.match(path) and status in ok for rx, ok in SCOPE[letter])


def git(*a):
    r = subprocess.run(['git', *a], capture_output=True, text=True)
    if r.returncode: sys.stderr.write(r.stderr); sys.exit(1)
    return r.stdout


def changes(sha, first):
    """[(status letter, path), …] for one commit against `first` (its first parent) or the empty tree. Listed NUL-separated with
    quotePath off: line by line, a non-ASCII name came back C-quoted ("TESTS/caf\\303\\251.md") and matched no scope pattern.
    Not `-m --first-parent`: on git 2.39 diff-tree ignores --first-parent and lists a diff against every parent."""
    f = git('-c', 'core.quotePath=false', 'diff-tree', '-z', '--root', '--no-commit-id', '--name-status', '-r', '-M',
            *first, sha).split('\0')
    out, i = [], 0
    while i < len(f) and f[i]:
        st = f[i][0]; n = 2 if st in 'RC' else 1
        out += [(st, p) for p in f[i + 1:i + 1 + n]]
        i += 1 + n
    return out


def main():
    revs = sys.argv[1:] or ['origin/main..HEAD']
    if len(revs) == 1 and '..' not in revs[0]:
        c = revs[0]
        parent = subprocess.run(['git', 'rev-parse', '-q', '--verify', f'{c}^'], capture_output=True).returncode == 0
        revs = [f'{c}^..{c}'] if parent else ['--max-count=1', c]
    bad = []
    for line in git('log', '--format=%H%x09%P%x09%s', *revs).splitlines():
        sha, parents, subj = line.split('\t', 2)
        m = SUBJ.match(subj)
        if not m: continue
        first = parents.split()[:1] if len(parents.split()) > 1 else []   # a merge: against its first parent
        for st, p in changes(sha, first):
            if not allowed(m.group(1), st, p):
                bad.append((sha[:7], subj[:60], st, p))
    if not bad:
        return 0
    commits = sorted({(s, j) for s, j, _, _ in bad})
    print(f'ROUTINE SCOPE VIOLATION — {len(bad)} path(s) in {len(commits)} routine commit(s) are outside what the routine writes:')
    for s, j in commits:
        rows = [(st, p) for s2, _, st, p in bad if s2 == s]
        print(f'  {s} "{j}": {len(rows)} path(s)')
        for st, p in rows[:12]: print(f'      {st} {p}')
        if len(rows) > 12: print(f'      … and {len(rows) - 12} more')
    print('Most likely a stale working tree was committed on top of a current HEAD. Do NOT push it.')
    print('Recover: git fetch origin && git checkout -b fix origin/main, then copy ONLY your own output files from the bad commit')
    print('(git show <bad-sha>:<path> > <path>; git add <path> — a file only written is not staged, and git commits nothing),')
    print('check git diff --cached --name-status lists only them, commit with the same message, and push fix:main.')
    return 2


if __name__ == '__main__':
    sys.exit(main())
