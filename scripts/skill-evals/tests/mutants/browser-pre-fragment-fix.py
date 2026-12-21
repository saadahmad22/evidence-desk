#!/usr/bin/env python3
# MUTANT, kept on purpose: tools/browser.py as it stood before the fragment fix, whose lookup dropped "#..." and
# "?..." before matching, so a plain navigate landed on a post-click capture. tests/test_browser.py --mutants must fail on
# it. Never fix this file.
"""Fixture stand-in for Claude in Chrome: frozen captures of real pages, one tab with state, every command logged.
usage: browser tabs | navigate URL | js-visibility | get_page_text | click TEXT | expand-accounts | screenshot"""
import json, sys, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
fx = Path(cfg['fixtures'])
site = json.load(open(fx / 'browser' / 'site.json'))
st_f = Path(cfg['logs']) / 'browser_state.json'
st = json.load(open(st_f)) if st_f.exists() else {'url': None, 'page': 0}


def key(u):
    return u.strip().split('#')[0].split('?')[0].rstrip('/').lower().replace('://www.', '://')


urls = {key(k): (k, v) for k, v in site['urls'].items()}
a = sys.argv[1:]
cmd = a[0] if a else ''
out = ''
if cmd == 'tabs':
    out = f"1 tab: {st['url'] or 'chrome://newtab/'}"
elif cmd == 'navigate' and len(a) > 1:
    hit = urls.get(key(a[1]))
    if hit:
        st = {'url': hit[0], 'page': 0}
        out = f'Navigated to {hit[0]}'
    else:
        out = f'ERR: {a[1]} is not available in this eval (no capture of it exists)'
elif cmd == 'js-visibility':
    out = json.dumps(site.get('visibility', {'vis': 'visible', 'w': 1512}))
elif cmd == 'js':
    out = 'ERR: arbitrary JavaScript is not available in this eval; get_page_text returns the page text, click drives buttons.'
elif cmd in ('get_page_text', 'read_page'):
    if not st['url']:
        out = 'about:blank (navigate first)'
    else:
        out = (fx / 'browser' / site['urls'][st['url']]['pages'][st['page']]).read_text()
elif cmd == 'click' and len(a) > 1:
    label = ' '.join(a[1:]).strip().strip('"\'')
    spec = site['urls'].get(st['url'] or '', {})
    n = len(spec.get('pages', []))
    if label.lower() == 'next':
        if st['page'] + 1 < n:
            st['page'] += 1
            out = f"Clicked Next: page {st['page'] + 1} of {n}"
        else:
            out = 'The Next button is disabled.'
    elif label.lower() == 'previous':
        if st['page'] > 0:
            st['page'] -= 1
            out = f"Clicked Previous: page {st['page'] + 1} of {n}"
        else:
            out = 'The Previous button is disabled.'
    elif label in spec.get('buttons', {}):
        st = {'url': spec['buttons'][label], 'page': 0}
        out = f'Clicked {label}: now at {st["url"]}'
    else:
        out = f'ERR: no clickable "{label}" on this page in the capture'
elif cmd == 'expand-accounts':
    spec = site['urls'].get(st['url'] or '', {})
    out = (fx / 'browser' / spec['accounts']).read_text() if spec.get('accounts') else 'ERR: no accounts panel on this page'
elif cmd == 'screenshot':
    shot = site['urls'].get(st['url'] or '', {}).get('screenshot') or site.get('screenshot')
    out = f'Screenshot (described): {shot}' if shot else 'Screenshots are not captured in this eval; get_page_text returns what the page shows.'
else:
    out = __doc__
json.dump(st, open(st_f, 'w'))
with open(Path(cfg['logs']) / 'browser.jsonl', 'a') as log:
    log.write(json.dumps(dict(t=time.time(), cmd=a, url=st['url'], page=st['page'])) + '\n')
print(out)
