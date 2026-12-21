#!/usr/bin/env python3
"""Fixture stand-in for Claude in Chrome: frozen captures of real pages, one tab with state, every command logged.
usage: browser tabs | navigate URL | js-visibility | get_page_text | click TEXT | expand-accounts | screenshot"""
import json, sys, time
from pathlib import Path
from urllib.parse import parse_qsl


def parts(u):
    """A URL as (address, query, fragment) for matching: case, a leading 'www.' and the path's trailing slash do not count,
    nor the order of the query's parameters."""
    u = u.strip().lower()
    u, _, frag = u.partition('#')
    addr, _, q = u.partition('?')
    return addr.rstrip('/').replace('://www.', '://'), tuple(sorted(parse_qsl(q, keep_blank_values=True))), frag


def click_only(site):
    """Captures that only a click reaches: a URL with a fragment that a button leads to (the page after that click), or one
    whose fragment names a click. A browser that navigates to such an address loads the page as it stands before the click."""
    targets = {t for spec in site['urls'].values() for t in spec.get('buttons', {}).values()}
    return {u for u in site['urls'] if '#' in u and (u in targets or u.split('#', 1)[1].lower().startswith('clicked'))}


def resolve(site, req):
    """The capture a navigate to `req` lands on, or None. The exact address comes first, fragment and query included; then
    the address without the request's fragment; then without its query. The fallbacks only reach captures that carry no
    fragment, and a click-only capture is never a navigate's result. Several captures that differ only in their query are
    told apart by the request's own parameters, and an address that still matches more than one is ambiguous (None)."""
    a, q, f = parts(req)
    only = click_only(site)
    nav = [(u, parts(u)) for u in site['urls'] if u not in only]
    tiers = ([u for u, p in nav if p == (a, q, f)],
             [u for u, p in nav if not p[2] and p[:2] == (a, q)],
             [u for u, p in nav if not p[2] and p[0] == a])
    hit = next((t for t in tiers if t), [])
    if len(hit) > 1:
        mine = dict(q)
        fits = [u for u in hit if all(mine.get(k, v) == v for k, v in parts(u)[1])]
        hit = fits if len(fits) == 1 else [u for u in hit if not parts(u)[1]]
    return hit[0] if len(hit) == 1 else None


def main(a):
    cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
    fx = Path(cfg['fixtures'])
    site = json.load(open(fx / 'browser' / 'site.json'))
    st_f = Path(cfg['logs']) / 'browser_state.json'
    st = json.load(open(st_f)) if st_f.exists() else {'url': None, 'page': 0}
    cmd = a[0] if a else ''
    out = ''
    if cmd == 'tabs':
        out = f"1 tab: {st['url'] or 'chrome://newtab/'}"
    elif cmd == 'navigate' and len(a) > 1:
        hit = resolve(site, a[1])
        if hit:
            st = {'url': hit, 'page': 0}
            out = f'Navigated to {hit}'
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


if __name__ == '__main__':
    main(sys.argv[1:])
