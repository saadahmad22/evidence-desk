#!/usr/bin/env python3
"""Fixture stand-in for WebFetch: serves the page captured from each URL on the case date, logs every call.
usage: fetch URL [URL ...]   (several URLs in one call = one parallel batch)"""
import json, sys, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
fx = Path(cfg['fixtures'])
pages = json.load(open(fx / 'pages.json'))


def key(u):
    u = u.strip().split('#')[0].split('?')[0].lower().replace('http://', 'https://').replace('://www.', '://')
    return u if u.endswith('/') or '.' in u.rsplit('/', 1)[-1] else u + '/'


idx = {key(k): v for k, v in pages.items()}
urls = sys.argv[1:]
if not urls:
    sys.exit('usage: fetch URL [URL ...]')
with open(Path(cfg['logs']) / 'fetch.jsonl', 'a') as log:
    log.write(json.dumps(dict(t=time.time(), n=len(urls), urls=urls)) + '\n')
for u in urls:
    e = idx.get(key(u))
    print(f'===== {u}')
    if e is None:
        print('FETCH FAILED: nothing was captured from this URL on the case date; treat it as unreachable.')
    elif e.get('status', 200) != 200:
        print(f"HTTP {e['status']} {e.get('reason', '')}\n{e.get('body', '')}")
    else:
        print((fx / e['file']).read_text())
