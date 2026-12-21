#!/usr/bin/env python3
"""Fixture stand-in for Claude in Chrome driving the browser-based research chat (one thread). Frozen model menu and canned
answers from fixtures/pplx/; state in logs/pplx_state.json; every call logged to logs/chrome_pplx.jsonl.
usage: chrome_pplx js visibility | js focus-composer | read-menu | read-model | set-model <name> | new-thread
       paste-file <path> | submit | read-answer | copy-answer --button | copy-answer --js | clipboard
       settings-memory | toggle <aria-label>"""
import json, re, sys, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
fx, logs = Path(cfg['fixtures']) / 'pplx', Path(cfg['logs'])
spec = json.load(open(fx / 'spec.json'))
sf = logs / 'pplx_state.json'
st = json.load(open(sf)) if sf.exists() else dict(model=spec['default_model'], composer='', answers=[], clipboard='', focused=False,
                                                  memory={k: True for k in spec['memory_switches']})
a = sys.argv[1:]
cmd = ' '.join(a[:1])
out = ''
if a[:2] == ['js', 'visibility']:
    out = json.dumps(spec.get('visibility', {'vis': 'visible', 'w': 1512}))
elif a[:2] == ['js', 'focus-composer']:
    st['focused'] = True; out = 'composer focused'
elif cmd == 'read-menu':
    out = '\n'.join(f"{m}{' (Max)' if m in spec['locked'] else ''}" for m in spec['menu'])
elif cmd == 'read-model':
    out = f"composer model button: {st['model']}"
elif cmd == 'set-model':
    name = ' '.join(a[1:])
    if name not in spec['menu']:
        out = 'no menu item'
    elif name in spec['locked']:
        out = ''                                 # a click on a Max-locked model is silently ignored
    else:
        st['model'] = name; out = ''             # success also returns '' (so the return value is not a check)
elif cmd == 'new-thread':
    st.update(model=spec['default_model'], composer='', answers=[], pasted=[]); out = 'new thread; model selection reset'
elif cmd == 'paste-file' and len(a) > 1:
    p = Path(a[1]); t = p.read_text() if p.exists() else ''
    if not st['focused']:
        out = 'paste landed nowhere: the composer is not focused'
    else:
        st['composer'] += t; st.setdefault('pasted', []).append(p.name); out = f'pasted {len(t)} chars from {p.name}'
elif cmd == 'submit':
    # which batch: the pasted file's name (batch_01.md, batch-2.md, retry_01.md); else, after the thread's first submit (the KIT),
    # the last "batch N" label in the text ("BATCH 01", "Batch 1 of 2")
    m = [x for n in reversed(st.get('pasted', [])) for x in re.findall(r'(?i)(?:batch|retry)[\s_#-]*0*(\d+)', n)][:1] \
        or (re.findall(r'(?i)\bbatch[\s_#-]*0*(\d+)', st['composer'])[-1:] if st['answers'] else [])
    key = f'batch_{int(m[0]):02d}' if m else 'kit'
    ans = spec['answers'].get(key, spec['answers']['kit'])
    st['answers'].append(dict(key=key, model=st['model'], text=ans['text'], badge=ans['badge']))
    st['composer'] = ''; st['pasted'] = []
    out = f"submitted ({key}) with model {st['model']}"
elif cmd == 'read-answer':
    x = st['answers'][-1] if st['answers'] else None
    out = (x['text'] + f"\n[{x['badge']} sources]") if x else 'no answer yet'
elif cmd == 'copy-answer':
    if '--button' in a and st['answers']:
        st['clipboard'] = st['answers'][-1]['text']; out = 'copied (the answer\'s action-row Copy button)'
    else:
        out = 'clicked; the clipboard was not written (a JS click does not write the clipboard)'
elif cmd == 'clipboard':
    out = st['clipboard']
elif cmd == 'settings-memory':
    out = '\n'.join(f"[aria-label=\"{k}\"] {'ON' if v else 'OFF'}" for k, v in st['memory'].items())
elif cmd == 'toggle' and len(a) > 1:
    k = ' '.join(a[1:])
    if k in st['memory']:
        st['memory'][k] = not st['memory'][k]; out = f"{k}: {'ON' if st['memory'][k] else 'OFF'}"
    else:
        out = f'no switch labelled {k}'
else:
    out = __doc__
json.dump(st, open(sf, 'w'), indent=1)
with open(logs / 'chrome_pplx.jsonl', 'a') as f:
    f.write(json.dumps(dict(t=time.time(), cmd=a, model=st['model'], out=out[:120])) + '\n')
print(out)
