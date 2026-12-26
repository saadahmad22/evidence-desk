#!/usr/bin/env python3
"""scripts/refresh_suggestion.py: the refresh suggestion that ends every `quick` run's last report (DESIGN.md §1.6, design/profiles.md
§10; §8.3 step 5b). Written by code, never by a model, since its figures are numbers (§1.0). Zero model calls, standard library only.

  as a module   render(track, listed, src) -> the section text; check(report_text, fork_tokens, baseline) -> [errors]
                select(infos) -> the names to list; token_source(fork_tokens, baseline) -> the figure and where it came from
  refresh_suggestion.py --check REPORT.md [--tokens FILE] [--baseline FILE]   exit 0 the report ends with a sound suggestion
  refresh_suggestion.py --selftest [--mutant refresh-dropped|refresh-unsourced|refresh-runs-itself]

The section lists the names whose finding is older than the newest filing the S job saw, and those with no finding; what a
refresh gains and costs; and an approximate token figure per company and in total, from the fork's own `tokens.json` runs of the
research pass, else the template's published baseline, else `N/A·NOT MEASURED`. It never starts the research pass: no command
runs that pass inside a `quick` fork, and a figure with no source is refused. The check re-derives the figure and its source from
the same files, so a typed number cannot pass.
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tokens  # noqa: E402

MUTANT = None
HEAD = '## Load the latest data?'
LAST = 'Nothing has been run: the operator chooses whether to refresh.'
JOB, KIND = 'research-pass', 'live'
NM = 'N/A·NOT MEASURED'
FORK_SRC, BASE_SRC = "this fork's tokens.json", "the template's published baseline"
AUDIT = re.compile(r'^[\s>*_`-]*AUDIT\b')
DATE = r'\d{4}-\d{2}-\d{2}'
RX_FORK = re.compile(rf"^Approximate tokens: about (\d+) per company, about (\d+) in total for the (\d+) names listed "
                     rf"\({re.escape(FORK_SRC)}, (\d+) runs, latest ({DATE})\)$")
RX_BASE = re.compile(rf"^Approximate tokens: about (\d+) per company, about (\d+) in total for the (\d+) names listed "
                     rf"\({re.escape(BASE_SRC)}, ({DATE})\)$")
RX_NONE = re.compile(r"^Approximate tokens: " + re.escape(NM) + r" \(no measured run in this fork, and no published baseline\)$")


def select(infos):
    """infos: [{ticker, finding_as_of (or None), filing_as_of (or None)}]. A name is listed when it has no finding, or its
    finding is older than the newest filing the S job saw. A name with no S numbers has no filing to compare: listed only when
    it has no finding."""
    out = []
    for i in infos:
        f, n = i.get('finding_as_of'), i.get('filing_as_of')
        if f is None or (n is not None and f < n):
            out.append(i)
    return out


def token_source(fork_tokens, baseline):
    """('fork'|'baseline', per_name, runs_or_None, latest_date) or None. The fork's own runs first, then the baseline."""
    for tag, path in (('fork', fork_tokens), ('baseline', baseline)):
        if path and Path(path).is_file():
            d = tokens.describe(path, JOB, KIND)
            if d:
                return (tag, d[0], d[1] if tag == 'fork' else None, d[2])
    return None


STARTED = []


def start_refresh():
    """What the mutant `refresh-runs-itself` plants: the research pass started from the writer. Never called otherwise.
    It only records the start in STARTED: no process is ever launched, so a mutant run can never start a real session."""
    STARTED.append('research pass')


def render(track, listed, src):
    """The section, ending at its last line (no trailing AUDIT line: the caller owns that)."""
    if MUTANT == 'refresh-dropped':
        return ''
    L = [HEAD, "These names' findings are older than the newest filing this run saw, or there is none:"]
    for i in listed:
        if i.get('finding_as_of') is None:
            L.append(f"- {i['ticker']}: no finding under {track} (N/A·NOFINDING)")
        else:
            L.append(f"- {i['ticker']}: finding {track} of {i['finding_as_of']}; newest filing seen {i['filing_as_of']}")
    if not listed:
        L.append('- none: every finding is as new as the newest filing this run saw')
    L += ['Refreshing them means the research pass `standard` makes, on these names; no command runs it in a quick fork,',
          'so taking it up means moving to `standard` (not built yet: TODO.md row 5).',
          'Pros: the newer filings read; the verdict on current numbers; a finding that can be contributed back (core §5).',
          'Cons: model tokens on the operator\'s own engine; time; a research pass instead of a reading.']
    m = len(listed)
    if src is None:
        L.append(f'Approximate tokens: {NM} (no measured run in this fork, and no published baseline)')
    else:
        tag, n, k, d = src
        who = (f"{FORK_SRC}, {k} runs, latest {d}" if tag == 'fork' else f"{BASE_SRC}, {d}")
        L.append(f'Approximate tokens: about {n} per company, about {n * m} in total for the {m} names listed'
                 + ('' if MUTANT == 'refresh-unsourced' else f' ({who})'))
    if MUTANT == 'refresh-runs-itself':
        start_refresh()
        L.append('Started the research pass on these names.')
    else:
        L.append(LAST)
    return '\n'.join(L) + '\n'


def check(text, fork_tokens=None, baseline=None):
    """[errors]: the report's last section is the suggestion, it starts nothing, and its figure is the one the files give."""
    e = []
    lines = text.rstrip('\n').split('\n')
    while lines and (not lines[-1].strip() or AUDIT.match(lines[-1])):
        lines.pop()                                       # the whole-run AUDIT line follows the last section
    heads = [i for i, ln in enumerate(lines) if ln.startswith('#')]
    if HEAD not in lines:
        return [f'the report has no "{HEAD}" section: every quick run\'s last report ends with the refresh suggestion']
    if not heads or lines[heads[-1]] != HEAD:
        e.append(f'"{HEAD}" is not the report\'s last section (it is followed by {lines[heads[-1]]!r})')
    sec = lines[lines.index(HEAD):]
    if not sec or sec[-1] != LAST:
        e.append(f'the section does not end with "{LAST}": the refresh is the operator\'s choice, and code never starts it')
    if any(re.search(r'\b(started|launched|running now)\b', ln, re.I) for ln in sec if ln != LAST and not ln.startswith('Refreshing')):
        e.append('the section says a research pass was started')
    toks = [ln for ln in sec if ln.startswith('Approximate tokens:')]
    m = sum(ln.startswith('- ') and 'none:' not in ln for ln in sec)
    want = token_source(fork_tokens, baseline)
    if len(toks) != 1:
        e.append(f'{len(toks)} "Approximate tokens:" lines (want one)')
    else:
        ln = toks[0]
        if RX_NONE.match(ln):
            if want is not None:
                e.append(f'the figure reads {NM}, but {want[0]} tokens.json gives {want[1]} per name')
        else:
            a, b = RX_FORK.match(ln), RX_BASE.match(ln)
            g = a or b
            if not g:
                e.append('the token figure carries no source: it must end with (this fork\'s tokens.json, <k> runs, latest <date>) '
                         'or (the template\'s published baseline, <date>), or read ' + NM)
            else:
                n, tot, mm = int(g.group(1)), int(g.group(2)), int(g.group(3))
                if tot != n * mm or mm != m:
                    e.append(f'the total {tot} is not {n} x {m} names listed')
                got = ('fork', n, int(g.group(4)), g.group(5)) if a else ('baseline', n, None, g.group(4))
                if want != got:
                    e.append(f'the figure and its source ({got}) are not what the files give ({want})')
    return e


# ------------------------------------------------------------------ self-test
def _run_file(i, toks, d='2026-12-01'):
    return {'id': f'r{i}', 'date': d, 'job': JOB, 'case': 'c', 'kind': KIND, 'model_id': 'invented-model', 'claude_code_version': '0.0.0',
            'polluted': False, 'names': 4, 'model_usage': {'invented-model': {'inputTokens': toks, 'outputTokens': 0}}}


def selftest():
    import json
    tmp = Path(tempfile.mkdtemp(prefix='refresh-selftest-'))
    bad = []
    try:
        fork = tmp / 'fork.json'
        fork.write_text(json.dumps({'tokens': 'tokens/1', 'runs': [_run_file(i, 4000) for i in range(3)]}))
        base = tmp / 'base.json'
        base.write_text(json.dumps({'tokens': 'tokens/1', 'runs': [_run_file(i, 8000, '2026-11-01') for i in range(3)]}))
        nofile = tmp / 'absent.json'
        infos = [{'ticker': 'EX-A', 'finding_as_of': '2026-03-31', 'filing_as_of': '2026-06-30'},
                 {'ticker': 'EX-B', 'finding_as_of': None, 'filing_as_of': '2026-06-30'},
                 {'ticker': 'EX-C', 'finding_as_of': '2026-06-30', 'filing_as_of': '2026-06-30'},
                 {'ticker': 'EX-D', 'finding_as_of': '2026-03-31', 'filing_as_of': None},
                 {'ticker': 'EX-E', 'finding_as_of': None, 'filing_as_of': None}]
        sel = [i['ticker'] for i in select(infos)]
        if sel != ['EX-A', 'EX-B', 'EX-E']:
            bad.append(f'select gave {sel}')
        STARTED.clear()
        for name, (ft, bs, kind) in {'fork': (fork, base, 'fork'), 'baseline': (nofile, base, 'baseline'), 'none': (nofile, nofile, None)}.items():
            src = token_source(ft, bs)
            if (src[0] if src else None) != kind:
                bad.append(f'{name}: token source {src}')
            txt = render('dic-screen@0.1.0', select(infos), src)
            for err in check(txt + 'AUDIT (whole run): x\n', ft, bs):
                bad.append(f'{name}: a sound section was refused: {err}')
        if STARTED:
            bad.append('the research pass was started by the writer (refresh-runs-itself)')
        report = '# RUN S\n\n## EVIDENCE LOG\n[E1] x\n\n'

        def refused(name, text, ft=fork, bs=base):
            if not check(text, ft, bs):
                bad.append(f'{name}: not refused')
        saved, globals()['MUTANT'] = MUTANT, None            # the plants are built by the true writer
        try:
            good = render('dic-screen@0.1.0', select(infos), token_source(fork, base))
        finally:
            globals()['MUTANT'] = saved
        if check(report + good, fork, base):
            bad.append(f'the unplanted report was refused: {check(report + good, fork, base)}')
        refused('dropped section', report)
        refused('unsourced figure', report + re.sub(r' \(this fork.*\)$', '', good, flags=re.M))
        refused('typed figure (not the files\')', report + good.replace('about 1000 per company', 'about 999 per company'))
        refused('wrong total', report + good.replace('about 3000 in total', 'about 3001 in total'))
        refused('wrong run count', report + good.replace(', 3 runs,', ', 9 runs,'))
        refused('NOT MEASURED while a figure exists', report + re.sub(r'^Approximate tokens:.*$', f'Approximate tokens: {NM} (no measured run in this fork, and no published baseline)', good, flags=re.M))
        refused('a figure while none is measured', report + good, nofile, nofile)
        refused('started the pass', report + good.replace(LAST, 'Started the research pass on these names.'))
        refused('not the last section', report + good + '\n## Notes\nx\n')
        refused('no last line', report + good.replace(LAST + '\n', ''))
        ok_audit = check(report + good + 'AUDIT (whole run): 0 of 0\n', fork, base)
        if ok_audit:
            bad.append(f'a trailing AUDIT line was refused: {ok_audit}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: refresh_suggestion')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()

    def opt(n):
        return argv[argv.index(n) + 1] if n in argv else None
    if '--check' in argv:
        try:
            text = Path(opt('--check')).read_text(encoding='utf-8')
        except (OSError, TypeError) as ex:
            print(f'refused: report unreadable ({type(ex).__name__})')
            return 1
        errs = check(text, opt('--tokens'), opt('--baseline'))
        for x in errs:
            print('refused: ' + x)
        print('the report ends with the refresh suggestion' if not errs else f'{len(errs)} refusal(s)')
        return 1 if errs else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
