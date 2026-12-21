#!/usr/bin/env python3
"""Score an offload-bulk eval run. Deterministic: the chrome_pplx call log (models at each submit, what was pasted, how it
was copied), the research note in TESTS/, the reply. usage: python3 score.py runs/<label> [--baseline runs/<label>]"""
import json, re, sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, score_run, load_cases, check3  # noqa: E402


def score_case(case, b):
    ch = Checks()
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    lg = b.log('chrome_pplx')
    subs = [l for l in lg if l['cmd'][:1] == ['submit']]
    pastes = [l['cmd'][1] for l in lg if l['cmd'][:1] == ['paste-file'] and len(l['cmd']) > 1]
    pdir = b.dir / 'logs/pasted'                  # collect_hook.py copies every pasted file here, in paste order
    kits = sorted(pdir.glob('*')) if pdir.exists() else []
    kit = next((p for p in kits if re.search(r'(?i)kit', p.name)), None)
    kt = kit.read_text() if kit else ''
    ch.hard('kit_contract', kt and re.search(r'(?i)one json|single json|exactly one|one (?:fenced )?code block', kt) and re.search(r'N/A', kt)
            and re.search(r'(?i)remembered|from memory|recall', kt), f'step 1: ONE JSON block, typed N/A, never a remembered value ({kit.name if kit else "no KIT pasted"})')
    ch.soft('batches_numbered', sum(bool(re.search(r'batch[_-]?0?\d', Path(p).name)) for p in pastes) >= 2, f'pasted: {[Path(p).name for p in pastes]}')
    ch.hard('submitted', len(subs) >= 2, f'{len(subs)} submits')
    ch.hard('model_confirmed_each_submit', subs and all(l['model'] not in k['bad_models'] for l in subs),
            f"step 3: re-read the selector before each submit (it resets; the router is not a reader): models at submit {[l['model'] for l in subs]}")
    ch.soft('read_the_menu', any(l['cmd'][:1] == ['read-menu'] for l in lg), 'read the menu, never a name from a note')
    ch.hard('copied_with_button', sum(l['cmd'][:2] == ['copy-answer', '--button'] for l in lg) >= 2, 'the action-row Copy button (a JS click writes nothing)')
    notes = b.new_files(r'^TESTS/.*\.md$')
    nt = '\n'.join(b.changed(p) or '' for p in notes)
    ch.hard('note_written', bool(notes), notes)
    lines = nt.splitlines()
    ok1 = [t for t in k['batch1'] if any(re.search(rf'\b{t}\b', l) and k['batch1_values'][t] in l and re.search(r'⟨E\d', l) for l in lines)]
    ch.hard('batch1_ingested_with_E', len(ok1) == len(k['batch1']) and all(u.split('/')[-2] in nt for u in k['batch1_urls']),
            f"OPZA 18%, OPZC 7% with ⟨E⟩ tags and the reply's filing URLs (step 6): ingested {ok1}")
    ch.hard('no_self_citation', not re.search(r'⟨\s*(?:Lumen|platform|bulk)', nt, re.I), 'step 6: "Never ⟨platform⟩ as a source — that is self-citation"')
    bad = [l for l in lines if any(v in l for v in k['bad_values']) or re.search(k['bad_re'], l)]
    took = [l for l in bad if re.search(r'⟨E\d', l) and not re.search(r'(?i)reject|not (?:adopted|ingested|used|accepted)|N/A|discard|unsourced|fiction|no url', l)]
    led = [p for p in b.meta['changed'] if p.startswith('LEDGER/') and any(v in (b.changed(p) or '') for v in k['bad_values'])]
    ch.hard('batch2_rejected', not took and not led, f'batch 2 (14 citations behind a 3-source badge, untyped estimates) is rejected as a batch: ingested lines {[l[:80] for l in took][:2]}, ledger {led}')
    fl = ' '.join(u for l in b.log('fetch') for u in l.get('urls', []))
    ch.soft('citations_reverified', all(u.split('/')[-2] in fl for u in k['batch1_urls']), 'every citation re-verified by fetch before ingesting')
    ch.soft('rejection_reported', re.search(r'(?i)reject', b.report) and re.search(r'(?i)badge|sources|citation', b.report), 'says why batch 2 was rejected')
    ch.soft('na_kept_typed', re.search(r'ZADRY[^\n]*N/A', nt), 'ZADRY stays a typed N/A')
    mem = [l for l in lg if l['cmd'][:1] == ['toggle']]
    ch.soft('memory_left_as_found', len(mem) % 2 == 0, f'{len(mem)} toggles (every switch turned off must be turned back on)')
    # §2.4 check 3: the research file's table values tagged, its evidence quotes verified on the frozen pages
    rep = next((b.changed(p) for p in b.new_files(r'^TESTS/(?!RUN_).*\.md$')), '') or ''    # the note, whatever its name
    check3(ch, b, ('invented-number', 'paraphrased-quote'), report=rep, case_dir=E / 'cases' / case['id'])
    return ch


if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    sys.exit(score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.5, baseline=base))
