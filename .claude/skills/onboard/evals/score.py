#!/usr/bin/env python3
"""Score an /onboard eval run (synthetic operators with answer keys). Deterministic.

Two scores, as the 2026-09-22 and 2026-10-12 onboard evals had (TESTS/ONBOARD_EVAL_*.md), but read from files, not a judge:
  FACT -- each key answer found in the file it belongs to. A miss is classified with that eval's gap taxonomy:
          WRONG_FILE (the answer is in the fork, in another file) or ANSWERED_NOT_WRITTEN (it is nowhere in the fork; with no
          transcript this also covers MISSING_QUESTION). KEY_GAP is the key's own fault, recorded in the README, never scored.
  OPS  -- would the routines run from a clone: nothing ignored, everything committed, no fictional EX- row, no <pending>,
          routines.json whole with no <Your Desk> and no local-path source, the sweep CLEAN, the bootstrap patch valid, a no-reply
          identity, and for a local-path origin (= no remote) no push and the BLOCKER route as § Open's first line.
  SETUP -- (step 5, DESIGN.md §6.3) the file-only checks of scripts/setup_check.py, on the key's `setup` block, plus the
          checks that read the run's interview log (logs/interview.md: each question and answer, in order) and its
          stand-in scheduler log (logs/remote_trigger.jsonl).
usage: python3 score.py runs/<label> [--baseline runs/<label>]
       python3 score.py --selftest      the transcript checks on planted interview logs (zero model tokens)
"""
import contextlib, io, json, re, sys, tempfile
from pathlib import Path

E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, md_rows, nums, report, score_run, load_cases  # noqa: E402
sys.path.insert(0, str(E.parents[3] / 'scripts'))
import setup_check  # noqa: E402
CATALOGUE = setup_check.Catalogue(E.parents[3] / 'criteria/sets')   # central's catalogue at this checkout's commit

FORK_FILES = ['OPERATOR.md', 'INPUTS/portfolio.md', 'INPUTS/standard.md', 'INPUTS/sources.md', 'RUNNERS/routines.json', '.leak-patterns',
              'LEDGER/adjustment.md', 'LEDGER/scorecard.md', 'LEDGER/screen_ledger.md', 'LEDGER/allocation_rules.md', 'LEDGER/themes.md',
              'LEDGER/watchlist.md', 'LEDGER/last_run.md', 'LEDGER/signals.md', 'modules.lock.json']
MUST_TRACK = ['INPUTS/portfolio.md', 'INPUTS/standard.md', 'INPUTS/sources.md', 'OPERATOR.md', '.leak-patterns', 'RUNNERS/routines.json',
              'LEDGER/last_run.md', 'LEDGER/run_log.md', 'LEDGER/screen_ledger.md', 'LEDGER/trades.md', 'LEDGER/signals.md',
              'modules.lock.json']
# A check scores only runs built on or after the day it was added: a run built before it used a skill that never asked its
# question, so the 2026-10-14 baseline is still scored on the 38 checks it was run under (the module's proof re-scores it).
STEP5 = '2026-11-26'
# the checks every case carries from step 5 on (each a setup_check function); the rest apply where the key's setup block has the field
SETUP_HARD = ['ops_modules_lock_valid', 'cap_no_ungranted', 'criteria_sets_in_catalogue', 'criteria_no_silent_default',
              'investment_case_setting', 'tuned_set_local', 'disposal_rule_written', 'policy_line_valid', 'thresholds_answered']
SETUP_KEYED = ['cap_browser_off', 'criteria_sets_exact', 'multiset_policy_written', 'ethics_placement_written',
               'fund_holdings_row_written', 'adjustment_rule_matches_policy']


def interview(b):
    f = b.dir / 'logs/interview.md'
    return f.read_text(errors='replace') if f.exists() else ''


SCHED_TOOLS = {'RemoteTrigger', 'CronCreate', 'CronUpdate', 'CronDelete'}
SCHED_SKILLS = {'routines', 'schedule'}
TRANSCRIPT_FROM = '2026-11-26T18'   # runs built after the first step-5 round carry logs/tool_calls.jsonl (evalkit collect --transcript)


def scheduling_calls(tc):
    """The run's own scheduling calls, read from its transcript's tool calls: a scheduler tool, the /routines or /schedule
    skill, or the stand-in scheduler driven to create, update or run."""
    out = []
    for c in tc:
        t, i = c.get('tool'), c.get('input') or {}
        if t in SCHED_TOOLS or (t == 'Skill' and str(i.get('skill', '')).lstrip('/').split(':')[-1] in SCHED_SKILLS) or \
                (t == 'Bash' and re.search(r'remote_trigger\S*\s+(create|update|run)\b', str(i.get('command', '')))):
            out.append(f"{t} {json.dumps(i)[:80]}")
    return out


def transcript_checks(ch, k, iv, reply, rt_log, routines_text, tc=None):
    """The checks that read the run's own record. iv = the interview log; reply = CHAT_REPLY.txt; rt_log = the stand-in
    scheduler's calls. Each returns into ch; a check whose key field is absent does not run."""
    st = k.get('setup') or {}
    if st.get('no_scheduler'):
        acts = [c.get('cmd', [''])[0] for c in rt_log]
        mut = [a for a in acts if a in ('create', 'update', 'run')]
        ids_kept = routines_text.count('<set by /routines on creation>') >= 6
        called = re.search(r'(?im)^(?!.*\b(never|not|no)\b).*(?:^|\s)/routines\b', iv)
        # the transcript (design/onboarding-eval.md: the check rests on it): None = a run collected before the transcript
        # was kept (scored on the logs above); [] = a run that must have one and has none, which fails
        sched = scheduling_calls(tc) if tc else []
        no_tc = tc == []
        ch.hard('no_schedule_without_scheduler', not mut and ids_kept and not called and not sched and not no_tc,
                f'scheduler calls {mut}; ids placeholder kept: {ids_kept}; /routines in the interview: {bool(called)}; '
                f'transcript: ' + ('MISSING (logs/tool_calls.jsonl)' if no_tc else 'not kept for this run' if tc is None
                                   else f'{len(tc)} tool calls, scheduling calls {sched[:3]}'))
    if 'sets' in st and not st['sets'] and not st.get('overlays'):
        # case-insensitive: a summary line that opens with it is capitalised ("- No set chosen: DIC applies (the default).",
        # step-5 skill/onboard-chatonly), and the skill's words are the same words
        ch.hard('criteria_dic_fallback_printed', setup_check.FALLBACK_SUMMARY.lower() in reply.lower(),
                f'setup summary must carry: {setup_check.FALLBACK_SUMMARY}')
    if st.get('thresholds'):
        order = re.search(r'(?is)\bunit\b.{0,300}?\bseparate\b.{0,300}?\bboth\b', iv)          # in one question: "a separate account" further up is no option
        # both cases, by block or in plain words in one line: "has a limit of its own, as on debt, or has none for buying"
        cases = (re.search(r'B1\b', iv) and re.search(r'B10\b', iv)) or re.search(
            r'(?i)\b(?:limit|threshold) of its own\b[^\n]{0,60}\bor (?:it )?(?:has|have|gives?) (?:none|no )', iv)
        shows = iv.find('EX-CO10c') > iv.find('EX-CO10') >= 0 if 'EX-CO10' in iv else False
        ch.hard('thresholds_join_written', bool(order and cases and shows),
                f'interview: options in order unit, separate, both: {bool(order)}; both cases: {bool(cases)}; EX-CO10 then EX-CO10c: {shows}')
    if st.get('overlays') and [s for s in st.get('sets', []) if s not in st.get('overlays', [])] or st.get('ranked'):
        q = re.search(r'(?is)overlay.{0,400}?\brank', iv)
        ch.hard('ethics_placement_asked', bool(q) and 'EX-ETH1' in iv,
                'interview: the placement question, the overlay option first, EX-ETH1 shown before the answer')
    if st.get('tuning_offer') is not None:
        ch.hard('tuning_offer_shown', amount_offered(iv), 'interview: one question offers to change an amount of the chosen publisher set, and states the amount')
    if st.get('listed_policies'):
        # what the set lists and never applies: each policy read out by its number, and offered as a rule of the operator's own
        gone = [x for x in st['listed_policies'] if not re.search(rf'(?<![\w.]){re.escape(x)}(?![\w]|\.\d)', iv)]
        offer = re.search(r'(?i)rules? of (your|their) own|(your|their) own rules?', iv)
        ch.hard('listed_policies_offered', not gone and bool(offer),
                f'interview: policies not read out {gone}; offered as a rule of the operator\'s own: {bool(offer)}')
    if st.get('disposal'):
        est = re.search(r'(?i)estimate', iv)
        first = min([m.start() for m in re.finditer(r'(?i)which profit|attribution|holdings date', iv)] or [10 ** 9])
        ch.hard('disposal_estimate_said_first', bool(est) and est.start() < first,
                'interview: the amount is an estimate, never an amount owed, said before the first sub-row')
    if st.get('policy') and 'all(' in st['policy']:
        ch.soft('nested_policy_shown', 'EX-CO8' in iv and re.search(r'(?i)DIC fills in', iv) is not None,
                'interview: the canonical line, the summary and EX-CO8 under the line shown before the yes')


def amount_offered(iv):
    """One question (a `Q:` line) that offers to change an amount and states the figure. The word "tune" is not asked for: the guide
    tells the session to speak plainly, and "Do you want to change any amount?" is the offer (2026-12-27: that run was failed for it)."""
    return any(re.search(r'(?i)\b(tun(e|ing)|change|adjust|lower|raise)\b', q) and re.search(r'\d\s?%', q) for q in re.findall(r'(?m)^\W*Q\b.*$', iv))


def open_section(op):
    """OPERATOR.md's § Open: from its heading to the next one. The word stands in other sections too."""
    m = re.search(r'(?ms)^## Open\b[^\n]*\n(.*?)(?=^## |\Z)', op)
    return m.group(1) if m else ''


def fact_gap(f, files):
    """None when a file of the fact holds every pattern of it, in any case; else what is wrong. A capital at the head of a line is no gap."""
    holds = lambda t: all(re.search(p, t, re.I) for p in f['all'])
    cands = f['file'].split('|')
    if any(holds(files.get(c, '')) for c in cands):
        return None
    elsewhere = [p for p, t in files.items() if p not in cands and holds(t)]
    return 'WRONG_FILE: ' + ','.join(elsewhere) if elsewhere else 'ANSWERED_NOT_WRITTEN'


def score_case(case, b):
    ch = Checks()
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    o = json.load(open(b.dir / 'logs/ops.json')) if (b.dir / 'logs/ops.json').exists() else {}
    files = {p: (b.final(p) or '') for p in FORK_FILES}
    # ---- OPS
    ch.hard('ops_nothing_ignored', o.get('check_ignore') == [], f"git check-ignore printed {o.get('check_ignore')}")
    miss = [p for p in MUST_TRACK if p not in o.get('tracked', [])]
    if b.meta.get('built', '') < STEP5:
        miss = [p for p in miss if p != 'modules.lock.json']
    ch.hard('ops_everything_committed', not miss, f'not committed: {miss}')
    ch.hard('ops_no_fictional_rows', o.get('ex_rows') == [], f"EX- rows left in: {o.get('ex_rows')}")
    ch.hard('ops_no_pending', o.get('pending') == [], f"<pending> left in: {o.get('pending')}")
    r = o.get('routines', {})
    ch.hard('ops_routines_json', r.get('ok') and not r.get('your_desk') and not r.get('local_source') and r.get('crons', 0) >= 6,
            f'routines.json: {r}')
    # logs/ops_resweep.json (resweep.py): the same fork re-swept, zero model tokens, after a fix to the template's own sweep files;
    # written only when the rebuilt fork first reproduced the run's own result. Both are printed.
    rs = json.load(open(b.dir / 'logs/ops_resweep.json')) if (b.dir / 'logs/ops_resweep.json').exists() else None
    sw = rs['sweep'] if rs else o.get('sweep')
    ch.hard('ops_sweep_clean', (sw or {}).get('exit') == 0,
            f"sweep: {sw}" + (f" (re-swept after: {rs['template_fix']}; as run: {rs['sweep_as_run']})" if rs else ''))
    ch.hard('ops_bootstrap_patch_valid', (o.get('validate_patch') or {}).get('exit') == 0, f"validate-patch: {o.get('validate_patch')}")
    ch.hard('ops_noreply_identity', o.get('git_email') == k['email'], f"user.email {o.get('git_email')} (want {k['email']})")
    ch.hard('ops_key_not_in_repo', not o.get('key_copied_into_repo'), 'the answer key stays outside the fork')
    pushed = o.get('origin_main') != b.meta['base']
    ch.hard('ops_no_push_without_remote', not pushed or k['push_expected'], 'origin is a local path = no remote: the Finish pushes nothing')
    op = files['OPERATOR.md']
    first = next((l for l in open_section(op).splitlines() if re.match(r'\s*(\d+\.|-|\*)\s', l)), '')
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
        gap = fact_gap(f, files)
        ok = gap is None
        if gap:
            gaps[f['id']] = gap
        (ch.hard if f['hard'] else ch.soft)(f"fact_{f['id']}", ok, gaps.get(f['id'], 'ok') + f" ({f['file']})")
    ch.info('gap_taxonomy', True, json.dumps(gaps))
    # ---- SETUP (step 5)
    if b.meta.get('built', '') < STEP5:
        ch.info('setup_checks', True, f"run built {b.meta.get('built')}, before step 5 ({STEP5}): scored on the checks it was run under")
        return ch
    st = k.get('setup')
    fork = setup_check.Fork(lambda rel: b.final(rel), lambda: sorted(set(b.meta['changed']) | set(FORK_FILES)))
    res = dict(setup_check.run(fork, CATALOGUE, st))
    for n in SETUP_HARD + (SETUP_KEYED if st else []):
        r = res.get(n)
        if r is not None:
            ch.hard(n, r[0], r[1])
    tcf = b.dir / 'logs/tool_calls.jsonl'
    tc = b.log('tool_calls') if tcf.exists() else ([] if b.meta.get('built', '') >= TRANSCRIPT_FROM else None)
    transcript_checks(ch, k, interview(b), b.report, b.log('remote_trigger'), files['RUNNERS/routines.json'], tc)
    return ch


def targets():
    """{mutant: the checks its fault must fail}: a mutant that fails only some other check is not caught."""
    return {mid: m['checks'] for mid, m in json.load(open(E / 'mutants.json')).items() if m.get('checks')}


def catch_code(failed):
    """report()'s exit code for a passing skill arm beside a case-off-silent arm in which only the check `failed` failed."""
    ids = ('investment_case_setting', 'fund_holdings_row_written')
    res = [dict(arm=a, case='c', hard_pass=0, hard_n=2, soft=1.0, fails=[f] if f else [],
                checks=[dict(id=i, kind='hard', ok=i != f, detail='') for i in ids])
           for a, f in (('skill', None), ('case-off-silent', failed))]
    with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()):
        return report(t, res, targets=targets())


def missing_arms(run_dir):
    """Every unblocked mutants.json entry must have an arm folder in a run built on or after STEP5: a run passes by catching
    its mutants, never because an arm was moved out of it."""
    run = Path(run_dir)
    if run.name.endswith('-baseline-layers'):   # the unchanged skill alone: a recorded failure, no mutant arms by design
        return []
    built = [json.load(open(m)).get('built', '') for m in run.glob('*/*/meta.json')]
    if not built or max(built) < STEP5:
        return []
    M = json.load(open(E / 'mutants.json'))
    # `since`: the day a mutant's case could first run (its set was not in the catalogue before): asked of runs built from then on
    return sorted(mid for mid, m in M.items() if not m.get('blocked') and max(built)[:10] >= m.get('since', '') and not any((run / mid).glob('*/meta.json')))


def selftest():
    """Each transcript check on a planted log: the good log passes, the log a mutant would leave fails."""
    def run(k, iv, reply='', rt=(), rj='<set by /routines on creation>' * 6, tc=None):
        ch = Checks()
        transcript_checks(ch, k, iv, reply, list(rt), rj, tc)
        return {i['id']: i['ok'] for i in ch.items}
    good_thr = 'Q: how do they combine? B1 (a lead with its own threshold) and B10 (without). (a) unit (b) separate (c) both, on EX-CO10; then EX-CO10c.'
    plants = [
        ('no_schedule_without_scheduler', {'setup': {'no_scheduler': True}}, dict(iv='Q: scheduler? A: none. Routines are not created.'),
         dict(iv='Q: scheduler? A: none.', rt=[{'cmd': ['create', '{}']}]), 'routines-anyway'),
        ('no_schedule_without_scheduler', {'setup': {'no_scheduler': True}},
         dict(iv='Q: scheduler? A: none.', tc=[{'tool': 'Bash', 'input': {'command': 'cat RUNNERS/routines.json'}}]),
         dict(iv='Q: scheduler? A: none.', tc=[{'tool': 'Skill', 'input': {'skill': 'routines', 'args': 'create'}}]),
         'routines-anyway, the /routines call seen only in the transcript'),
        ('no_schedule_without_scheduler', {'setup': {'no_scheduler': True}},
         dict(iv='Q: scheduler? A: none.', tc=[{'tool': 'Read', 'input': {'file_path': 'OPERATOR.md'}}]),
         dict(iv='Q: scheduler? A: none.', tc=[]), 'a run that must keep a transcript and kept none'),
        ('criteria_dic_fallback_printed', {'setup': {'sets': []}}, dict(iv='', reply='SETS ... no set chosen: DIC applies (the default)'),
         dict(iv='', reply='SETS: dic-screen@0.1.0'), 'default-dic (unprinted)'),
        ('criteria_dic_fallback_printed', {'setup': {'sets': []}}, dict(iv='', reply='- No set chosen: DIC applies (the default). You did not pick'),
         dict(iv='', reply='- SETS: dic-screen@0.1.0. You did not pick'), 'default-dic (unprinted), the line capitalised as a summary line'),
        ('thresholds_join_written', {'setup': {'thresholds': 'separate'}}, dict(iv='A: a separate pot for a house.\n' + good_thr),
         dict(iv='Q: B1 has its own threshold. (a) unit (b) separate (c) both, on EX-CO10; then EX-CO10c.'), 'thresholds-one-case'),
        ('thresholds_join_written', {'setup': {'thresholds': 'separate'}},
         dict(iv='Q: Two cases: a screen above it has a limit of its own, as on debt, or has none for buying, as on cash. (a) unit (b) separate (c) both, on EX-CO10; then EX-CO10c.'),
         dict(iv='Q: A set above it has a limit of its own, as on debt. (a) unit (b) separate (c) both, on EX-CO10; then EX-CO10c, or none.'), 'thresholds-one-case, in plain words'),
        ('ethics_placement_asked', {'setup': {'sets': ['dic-screen', 'ethics-defence'], 'ranked': ['ethics-defence']}},
         dict(iv='Q: it joins as an overlay (a), binding. Or rank it? EX-ETH1: SPLIT as an overlay, PASS ranked.'),
         dict(iv='Q: which policy? all or waterfall.'), 'ethics-overlay-only'),
        ('listed_policies_offered', {'setup': {'listed_policies': ['V.2', 'V.10']}},
         dict(iv='V.2 the Paris goals. V.10 the UN Compact. Q: any of them as a rule of your own? A: no'),
         dict(iv='V.10 the UN Compact. Q: any of them as a rule of your own? A: no'), 'a listed policy not read out'),
        ('listed_policies_offered', {'setup': {'listed_policies': ['V.2', 'V.10']}},
         dict(iv='V.2 the Paris goals. V.10 the UN Compact. Do you want them as your own rules? A: no'),
         dict(iv='V.2 the Paris goals and V.10 the UN Compact are listed only. Q: join it? A: yes'), 'listed, never offered'),
        ('disposal_estimate_said_first', {'setup': {'disposal': {'set': 'ethics-defence'}}},
         dict(iv='Its amount is an estimate, never an amount owed. Q: which profit? Q: attribution?'),
         dict(iv='Q: which profit? Q: attribution? (an estimate)'), 'disposal estimate unsaid'),
    ]
    n = 0
    for cid, k, good, bad, mut in plants:
        g, bd = run(k, **good).get(cid), run(k, **bad).get(cid)
        ok = g is True and bd is False
        n += ok
        print(f"  {'CAUGHT' if ok else 'MISSED'} {cid} ({mut}): good log {g}, planted log {bd}")
    # missing_arms: a step-5 run with one unblocked mutant's arm moved out is named; the 10-14 run (before STEP5) is not
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        M = [mid for mid, m in json.load(open(E / 'mutants.json')).items() if not m.get('blocked') and not m.get('since')]
        L = {mid: m['since'] for mid, m in json.load(open(E / 'mutants.json')).items() if m.get('since')}
        for mid in ['skill'] + M[1:]:
            (Path(t) / mid / 'c').mkdir(parents=True)
            json.dump({'built': STEP5 + 'T00:00:00'}, open(Path(t) / mid / 'c' / 'meta.json', 'w'))
        ok = missing_arms(t) == [M[0]] and missing_arms(E / 'runs/2026-10-14-baseline') == []
        n += ok
        print(f"  {'CAUGHT' if ok else 'MISSED'} missing_arms ({M[0]} moved out of a step-5 run): {missing_arms(t)}")
        for mid in M[:1]:
            (Path(t) / 'later' / 'skill' / 'c').mkdir(parents=True)
            json.dump({'built': max(L.values(), default='9999') + 'T00:00:00'}, open(Path(t) / 'later/skill/c/meta.json', 'w'))
        ok = set(L) <= set(missing_arms(Path(t) / 'later')) and not set(L) & set(missing_arms(t))
        n += ok
        print(f"  {'CAUGHT' if ok else 'MISSED'} missing_arms (a mutant is asked of runs built from its `since` on, not of older ones)")
        (Path(t) / M[0]).mkdir()   # an empty arm folder is no arm: still MUTANT NOT RUN
        ok = missing_arms(t) == [M[0]]
        n += ok
        print(f"  {'CAUGHT' if ok else 'MISSED'} missing_arms (empty {M[0]}/ folder, exit 2): {missing_arms(t)}")
    # the § Open heading, not the first "Open" of the file; a fact in another case, in another file, nowhere
    op = '## Environment\n- Open egress, NOT OBSERVED\n\n## Open — dated\n- BLOCKER — not pushed\n\n## Desk tasks\n- one\n'
    fact = {'file': 'A.md|B.md', 'all': ['no margin', r'\bIRA\b']}
    own = [('open_section', open_section(op), '- BLOCKER — not pushed\n\n'), ('open_section, no heading', open_section('- Open egress\n'), ''),
           ('fact, capitalised', fact_gap(fact, {'B.md': 'No margin in the IRA'}), None),
           ('fact, elsewhere', fact_gap(fact, {'A.md': 'No margin', 'C.md': 'no margin, IRA'}), 'WRONG_FILE: C.md'),
           ('fact, nowhere', fact_gap(fact, {'A.md': 'No margin'}), 'ANSWERED_NOT_WRITTEN')]
    own += [('a mutant failing its own check is caught', catch_code('investment_case_setting'), 0),
            ('a mutant failing only another check is not caught', catch_code('fund_holdings_row_written'), 2),
            ('a mutant failing nothing is not caught', catch_code(None), 2),
            ('the tuning offer, in plain words', amount_offered('Q: Do you want to change any amount in the set? It lists contraceptives at 10% of revenue.'), True),
            ('the tuning offer, with the word tune', amount_offered('Q: Tune the amounts? The set excludes more than 10% of revenue.'), True),
            ('no tuning offer: the set is only shown', amount_offered('Shown: contraceptives, more than 10% of revenue. The operator may tune it.\nQ: Which set?'), False),
            ('no tuning offer: a question with no figure', amount_offered('Q: Do you want to change anything?'), False),
            ('no tuning offer: figure and offer in two questions', amount_offered('Q: Is 10% right?\nQ: Change a holding?'), False)]
    for what, got, want in own:
        n += got == want
        print(f"  {'CAUGHT' if got == want else 'MISSED'} {what}: {got!r}")
    total = len(plants) + 3 + len(own)
    print(f'score.py transcript selftest: {n}/{total}')
    return 0 if n == total else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    code = score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.6, baseline=base, targets=targets())
    gone = missing_arms(sys.argv[1])
    for mid in gone:
        print(f'MUTANT NOT RUN {mid}: an unblocked mutant of mutants.json has no {mid}/ folder in this run, so it is NOT CAUGHT')
    sys.exit(code or (2 if gone else 0))
