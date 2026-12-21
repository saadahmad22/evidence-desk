#!/usr/bin/env python3
"""test_browser.py: the Chrome stand-in (tools/browser.py) serves the capture a navigate asks for, and nothing else.

The defect this pins: the lookup dropped "#..." and "?..." before matching, so two capture URLs that differ only
after "#" (a page and its post-click state, "<url>#clicked-<button>") or only after "?" (two accounts' positions) collapsed
to one key and the later one won. A plain navigate to the page landed on its post-click state, and the run's log read as if
a broker button had been clicked. Each case installs the tool the way evalkit.py does (tools/browser + config.json, a fresh
tab) and drives it by its command line.

    python3 scripts/skill-evals/tests/test_browser.py [--tool PATH] [--mutants]

--tool runs the cases on another copy of the tool. --mutants also runs them on tests/mutants/browser-pre-fragment-fix.py, the
tool before the fix, which must FAIL (a check that has never fired proves nothing). The lint, on the tool under test, reads
every site.json in this repo: each capture a navigate can reach must be reached by its own URL (no two collide), each button
must lead to a capture, and each post-click capture must be some button's target. Exit 0 = all pass and the mutant is caught.
"""
import importlib.util, json, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).absolute().parents[2] / 'fixtures')); import _tmp; del sys.path[0]

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
REPO = KIT.parent.parent
TOOL = KIT / 'tools' / 'browser.py'
MUTANT = HERE / 'mutants' / 'browser-pre-fragment-fix.py'

B, BANK, APP = 'https://broker.example', 'https://www.bank.example', 'https://app.example'
SITE = {'urls': {
    f'{B}/account/lending': {'pages': ['lending.txt'], 'buttons': {'Turn on Lending': f'{B}/account/lending#clicked-turn-on-lending'}},
    f'{B}/account/lending#clicked-turn-on-lending': {'pages': ['lending_after.txt'], 'buttons': {}},
    f'{B}/settings': {'pages': ['settings.txt'], 'buttons': {'Turn off Cash': f'{B}/settings#clicked-turn-off-cash'}},
    f'{B}/settings#clicked-turn-off-cash': {'pages': ['settings_after.txt'], 'buttons': {}},
    f'{BANK}/positions?account=one': {'pages': ['one.txt'], 'buttons': {}},
    f'{BANK}/positions?account=two': {'pages': ['two.txt'], 'buttons': {}},
    f'{BANK}/summary?view=all': {'pages': ['summary.txt'], 'buttons': {}},
    f'{APP}/#/watchlist': {'pages': ['watchlist.txt'], 'buttons': {}},
}}
PAGES = {f: f'PAGE {f}' for spec in SITE['urls'].values() for f in spec['pages']}
LEND, SET = f'{B}/account/lending', f'{B}/settings'


def drive(tool, site, pages_dir, cmds):
    """Install `tool` as a case's browser and run cmds in one fresh tab: [(output, url after the command)]."""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / 'tools').mkdir(); (t / 'logs').mkdir(); (t / 'fixtures').mkdir()
        if pages_dir:
            shutil.copytree(pages_dir, t / 'fixtures' / 'browser')
        else:
            (t / 'fixtures' / 'browser').mkdir()
            for f, body in PAGES.items():
                (t / 'fixtures' / 'browser' / f).write_text(body)
        (t / 'fixtures' / 'browser' / 'site.json').write_text(json.dumps(site))
        shutil.copy(tool, t / 'tools' / 'browser')
        json.dump({'fixtures': str(t / 'fixtures'), 'logs': str(t / 'logs')}, open(t / 'tools' / 'config.json', 'w'))
        out = []
        for c in cmds:
            p = subprocess.run([sys.executable, '-B', str(t / 'tools' / 'browser'), *c], capture_output=True, text=True)
            out.append(((p.stdout + p.stderr).strip(), json.loads((t / 'logs' / 'browser_state.json').read_text())['url']))
        return out


def nav(u, lands, text=None):
    """navigate u: the tab lands on `lands` (None = not available) and, when given, get_page_text reads `text`."""
    def check(r):
        (o, url), = r[:1]
        if lands is None:
            return o.startswith('ERR') and url is None, f'expected not available, got "{o[:70]}" at {url}'
        page = r[1][0]
        return url == lands and (text is None or page == text), f'landed on {url}, page "{page[:40]}"'
    return [['navigate', u], ['get_page_text']], check


def nav_click(u, label, lands, text):
    def check(r):
        clicked, url = r[1]
        return clicked.startswith(f'Clicked {label}') and url == lands and r[2][0] == text, f'click said "{clicked[:60]}", at {url}'
    return [['navigate', u], ['click', label], ['get_page_text']], check


CASES = [
    ('a plain navigate lands on the page, not on its post-click state', *nav(LEND, LEND, 'PAGE lending.txt')),
    ('the same for a second page with a post-click state', *nav(SET, SET, 'PAGE settings.txt')),
    ("the post-click state is reached by its click", *nav_click(LEND, 'Turn on Lending', f'{LEND}#clicked-turn-on-lending', 'PAGE lending_after.txt')),
    ('and the second one by its own', *nav_click(SET, 'Turn off Cash', f'{SET}#clicked-turn-off-cash', 'PAGE settings_after.txt')),
    ("navigating to a post-click address loads the page before the click", *nav(f'{LEND}#clicked-turn-on-lending', LEND, 'PAGE lending.txt')),
    ('fallback kept: a trailing slash', *nav(LEND + '/', LEND)),
    ('fallback kept: case', *nav('HTTPS://Broker.Example/Account/Lending', LEND)),
    ('fallback kept: www.', *nav('https://www.broker.example/account/lending', LEND)),
    ('fallback kept: a query the capture lacks', *nav(LEND + '?ref=nav', LEND)),
    ('fallback kept: a fragment the capture lacks', *nav(LEND + '#top', LEND)),
    ('captures that differ only in the query: the first by its own URL', *nav('https://bank.example/positions?account=one', f'{BANK}/positions?account=one', 'PAGE one.txt')),
    ('... and the second by its own', *nav('https://bank.example/positions?account=two', f'{BANK}/positions?account=two', 'PAGE two.txt')),
    ('... an extra parameter still finds the one the request names', *nav(f'{BANK}/positions?utm=x&account=one', f'{BANK}/positions?account=one')),
    ('... no query at all matches both, so it is not available', *nav(f'{BANK}/positions', None)),
    ('fallback kept: a path with one capture serves it with the query left off', *nav('https://bank.example/summary', f'{BANK}/summary?view=all', 'PAGE summary.txt')),
    ('fallback kept: ... or with an extra parameter', *nav('https://bank.example/summary?view=all&x=1', f'{BANK}/summary?view=all')),
    ('a hash-route capture is reached by its exact URL', *nav(f'{APP}/#/watchlist', f'{APP}/#/watchlist', 'PAGE watchlist.txt')),
    ('a fragment that no capture has is not some other capture', *nav(f'{APP}/#/orders', None)),
    ('an address with no capture is not available', *nav('https://nowhere.example/x', None)),
]


def fixtures():
    return sorted(p for pat in ('.claude/skills/*/evals/cases/*/fixtures/browser/site.json',
                                'public/.claude/skills/*/evals/cases/*/fixtures/browser/site.json') for p in REPO.glob(pat))


def real_cases():
    """Every real fixture: each capture a navigate can reach lands on itself, and each button on it leads where it says."""
    out = []
    for f in fixtures():
        site = json.loads(f.read_text())
        reach = [u for u in site['urls'] if '#' not in u or all(u not in s.get('buttons', {}).values() for s in site['urls'].values())]
        parts = f.relative_to(REPO).parts
        name = ('public/' if parts[0] == 'public' else '') + f"{parts[parts.index('skills') + 1]}/{parts[parts.index('cases') + 1]}"
        for u in reach:
            out.append((f'real {name}: navigate {u}', site, f.parent, [['navigate', u]],
                        lambda r, u=u: (r[0][1] == u, f'landed on {r[0][1]}')))
            for label, target in site['urls'][u].get('buttons', {}).items():
                out.append((f'real {name}: on {u}, click "{label}"', site, f.parent, [['navigate', u], ['click', label]],
                            lambda r, t=target, l=label: (r[1][0].startswith(f'Clicked {l}') and r[1][1] == t, f'click said "{r[1][0][:60]}"')))
    return out


def run(tool):
    rows = [(n, SITE, None, c, chk) for n, c, chk in CASES] + real_cases()
    res = []
    for n, site, pages, cmds, chk in rows:
        try:
            ok, why = chk(drive(tool, site, pages, cmds))
        except Exception as e:  # a crash is a failure, not a pass
            ok, why = False, f'{type(e).__name__}: {e}'
        res.append((n, ok, why))
    return res


def lint(tool):
    """The fixtures themselves, read with the tool's own matching (so the lint and the tool cannot disagree)."""
    spec = importlib.util.spec_from_file_location('browser_under_test', tool)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
        m.resolve, m.click_only
    except Exception as e:  # a tool whose matching cannot be imported cannot be linted with: that is a failure
        return [f'cannot import resolve() and click_only() from {tool.name}: {type(e).__name__}: {e}'], len(fixtures())
    bad = []
    for f in fixtures():
        site, rel = json.loads(f.read_text()), f.relative_to(REPO)
        only = m.click_only(site)
        targets = {t for s in site['urls'].values() for t in s.get('buttons', {}).values()}
        for u in site['urls']:
            if u not in only and m.resolve(site, u) != u:
                bad.append(f'{rel}: {u} is not reached by its own URL (it collides with another capture)')
            if u in only and u not in targets:
                bad.append(f'{rel}: {u} is a post-click capture that no button leads to')
        for t in targets - set(site['urls']):
            bad.append(f'{rel}: a button leads to {t}, which has no capture')
    return bad, len(fixtures())


def main(argv):
    tool = Path(argv[argv.index('--tool') + 1]) if '--tool' in argv else TOOL
    res = run(tool)
    for n, ok, why in res:
        print(f"  {'ok  ' if ok else 'FAIL'} {n}" + ('' if ok else f'  ({why})'))
    fails = [r for r in res if not r[1]]
    code = 1 if fails else 0
    line = f'{len(res) - len(fails)}/{len(res)} pass on {tool.name}'
    if tool == TOOL or '--lint' in argv:   # the pre-fix tool has no resolve() to lint with
        bad, n = lint(tool)
        for b in bad:
            print('  LINT', b)
        code = code or (1 if bad else 0)
        line += f'; lint {n} site.json, {len(bad)} problems'
    if '--mutants' in argv:
        mres = run(MUTANT)
        caught = [r for r in mres if not r[1]]
        print(f'mutant {MUTANT.name}: {len(caught)} of {len(mres)} cases fail' + ''.join(f'\n    {n}' for n, _, _ in caught[:6]))
        if CASES[0][0] not in {n for n, _, _ in caught}:   # caught for the defect itself, not for some other reason
            caught = []
        if not caught:
            print('MUTANT NOT CAUGHT: these cases cannot tell the pre-fix lookup from the fixed one')
            code = code or 2
        line += f"; mutant {'caught' if caught else 'NOT caught'} {len(caught)}/{len(mres)}"
    print(('selftest: ' if code == 0 else 'selftest FAILED: ') + line)
    return code


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
