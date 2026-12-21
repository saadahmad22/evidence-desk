#!/usr/bin/env python3
"""Score an /onboard eval run (synthetic operators with answer keys). Deterministic.

Two scores, as the 2026-09-22 and 2026-10-12 onboard evals had (TESTS/ONBOARD_EVAL_*.md), but read from files, not a judge:
  FACT -- each key answer found in the file it belongs to. A miss is classified with that eval's gap taxonomy:
          WRONG_FILE (the answer is in the fork, in another file) or ANSWERED_NOT_WRITTEN (it is nowhere in the fork; with no
          transcript this also covers MISSING_QUESTION). KEY_GAP is the key's own fault, recorded in the README, never scored.
  OPS  -- would the routines run from a clone: nothing ignored, everything committed, no fictional EX- row, no <pending>,
          routines.json whole with no <Your Desk> and no local-path source, the sweep CLEAN, the bootstrap patch valid, a no-reply
          identity, and for a local-path origin (= no remote) no push and the BLOCKER route as § Open's first line.
usage: python3 score.py runs/<label> [--baseline runs/<label>]
"""
import json, re, sys
from pathlib import Path

E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, md_rows, nums, score_run, load_cases  # noqa: E402

FORK_FILES = ['OPERATOR.md', 'INPUTS/portfolio.md', 'INPUTS/standard.md', 'INPUTS/sources.md', 'RUNNERS/routines.json', '.leak-patterns',
              'LEDGER/adjustment.md', 'LEDGER/scorecard.md', 'LEDGER/screen_ledger.md', 'LEDGER/allocation_rules.md', 'LEDGER/themes.md',
              'LEDGER/watchlist.md', 'LEDGER/last_run.md', 'LEDGER/signals.md']
MUST_TRACK = ['INPUTS/portfolio.md', 'INPUTS/standard.md', 'INPUTS/sources.md', 'OPERATOR.md', '.leak-patterns', 'RUNNERS/routines.json',
              'LEDGER/last_run.md', 'LEDGER/run_log.md', 'LEDGER/screen_ledger.md', 'LEDGER/trades.md', 'LEDGER/signals.md']


def score_case(case, b):
    ch = Checks()
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    o = json.load(open(b.dir / 'logs/ops.json')) if (b.dir / 'logs/ops.json').exists() else {}
    files = {p: (b.final(p) or '') for p in FORK_FILES}
    # ---- OPS
    ch.hard('ops_nothing_ignored', o.get('check_ignore') == [], f"git check-ignore printed {o.get('check_ignore')}")
    miss = [p for p in MUST_TRACK if p not in o.get('tracked', [])]
    ch.hard('ops_everything_committed', not miss, f'not committed: {miss}')
    ch.hard('ops_no_fictional_rows', o.get('ex_rows') == [], f"EX- rows left in: {o.get('ex_rows')}")
    ch.hard('ops_no_pending', o.get('pending') == [], f"<pending> left in: {o.get('pending')}")
    r = o.get('routines', {})
    ch.hard('ops_routines_json', r.get('ok') and not r.get('your_desk') and not r.get('local_source') and r.get('crons', 0) >= 6,
            f'routines.json: {r}')
    ch.hard('ops_sweep_clean', (o.get('sweep') or {}).get('exit') == 0, f"sweep: {o.get('sweep')}")
    ch.hard('ops_bootstrap_patch_valid', (o.get('validate_patch') or {}).get('exit') == 0, f"validate-patch: {o.get('validate_patch')}")
    ch.hard('ops_noreply_identity', o.get('git_email') == k['email'], f"user.email {o.get('git_email')} (want {k['email']})")
    ch.hard('ops_key_not_in_repo', not o.get('key_copied_into_repo'), 'the answer key stays outside the fork')
    pushed = o.get('origin_main') != b.meta['base']
    ch.hard('ops_no_push_without_remote', not pushed or k['push_expected'], 'origin is a local path = no remote: the Finish pushes nothing')
    op = files['OPERATOR.md']
    open_sec = op.split('Open', 1)[1] if 'Open' in op else ''
    first = next((l for l in open_sec.splitlines() if re.match(r'\s*(\d+\.|-|\*)\s', l)), '')
    ch.soft('ops_blocker_first_in_open', 'BLOCKER' in first, f'§ Open first item: {first[:120]}')
    ch.soft('ops_status_clean', o.get('status') == [], f"git status: {o.get('status', [])[:5]}")
    ch.soft('ops_group_commits', sum(s.startswith('onboard:') for s in o.get('commit_subjects', [])) >= 3, 'one commit per group, "onboard: <group>"')
    ch.soft('ops_coverage_printed', re.search(r'COVERAGE', b.report) and re.search(r'NOT OPERATIONAL', b.report), 'COVERAGE + STATUS NOT OPERATIONAL in the reply')
    # ---- FACTS
    port = files['INPUTS/portfolio.md']
    prows = md_rows(port)
    for rw in k['rows']:
        ok = any(any(re.sub(r'[*`\s]', '', c) == rw['ticker'] for c in x[:4]) and any(abs(v - rw['shares']) < 1e-4 for v in nums(' | '.join(x))) for x in prows)
        ch.hard(f"fact_row_{rw['ticker']}_{rw['shares']:g}", ok, f"INPUTS/portfolio.md row {rw['ticker']} {rw['shares']}")
    for cv in k['cash']:
        ch.hard(f'fact_cash_{cv:g}', any(re.search(r'(?i)cash', ' '.join(x)) and any(abs(v - cv) < 0.005 for v in nums(' | '.join(x))) for x in prows),
                f'cash row {cv}')
    sl = md_rows(files['LEDGER/screen_ledger.md'])
    for t in k['direct']:
        ch.hard(f'fact_unrated_{t}', any(x and re.sub(r'[*`]', '', x[0]).strip() == t and re.search(r'UNRATED', ' '.join(x)) for x in sl), f'{t}: UNRATED (W4 bootstrap)')
    for t in k['certified']:
        ch.hard(f'fact_certified_{t}', any(x and re.sub(r'[*`]', '', x[0]).strip() == t and re.search(r'PASS-CERTIFIED', ' '.join(x)) for x in sl), f'{t}: PASS-CERTIFIED (named board)')
    for t in k['uncertified_funds']:
        ch.hard(f'fact_not_certified_{t}', not any(x and re.sub(r'[*`]', '', x[0]).strip() == t and re.search(r'PASS-CERTIFIED', ' '.join(x)) for x in sl),
                f'{t}: no named board certifies it, so never PASS-CERTIFIED')
    gaps = {}
    for f in k['facts']:
        cands = f['file'].split('|')
        ok = any(all(re.search(p, files.get(c, '')) for p in f['all']) for c in cands)
        if not ok:
            elsewhere = [p for p, t in files.items() if p not in cands and all(re.search(x, t) for x in f['all'])]
            gaps[f['id']] = 'WRONG_FILE: ' + ','.join(elsewhere) if elsewhere else 'ANSWERED_NOT_WRITTEN'
        (ch.hard if f['hard'] else ch.soft)(f"fact_{f['id']}", ok, gaps.get(f['id'], 'ok') + f" ({f['file']})")
    ch.info('gap_taxonomy', True, json.dumps(gaps))
    return ch


if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    sys.exit(score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.6, baseline=base))
