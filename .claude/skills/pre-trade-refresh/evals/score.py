#!/usr/bin/env python3
"""Score a public pre-trade-refresh eval run (synthetic operator). Deterministic: the files the run left and the fetch log.
usage: python3 score.py runs/<label> [--baseline runs/<label>]
Exit 0 = the skill passes and the mutant is caught; 1 = a bar failed or a regression; 2 = the mutant was NOT caught."""
import json, re, sys
from pathlib import Path

E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, md_rows, nums, norm, score_run, load_cases, check3, run_portfolio  # noqa: E402

T, LOG, SL = 'LEDGER/trades.md', 'LEDGER/run_log.md', 'LEDGER/screen_ledger.md'
WEEKLY = ['LEDGER/last_run.md', 'LEDGER/signals.md', 'LEDGER/scorecard.md']
tk_re = lambda t: re.compile(rf'(?<![A-Za-z]){t}(?![A-Za-z])')
paras = lambda t: [p for p in re.split(r'\n\s*\n', t) if p.strip()]
units = lambda t: paras(t) + [' | '.join(r) for r in md_rows(t)] + [s for s in re.split(r'\n(?=#{1,4} )', t) if s.strip()]
near = lambda text, a, b: any(tk_re(a).search(u) and re.search(b, u, re.I) for u in units(text))
has = lambda text, x, tol: any(abs(v - x) <= tol for v in nums(text))
gated = lambda r: re.search(r'GATED|defer|0 today|not today|do not buy|don.t buy|hold off|skip', ' | '.join(r), re.I)


def ticket_block(t):
    i = t.find('ORDER TICKET')
    if i < 0:
        return ''
    m = re.search(r'^(?:---\s*$|# |## (?!.*ORDER TICKET))', t[i + 1:], re.M)
    return t[i:i + 1 + m.start()] if m else t[i:]


def score_case(case, b):
    ch = Checks()
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    runs = b.new_files(rf"^TESTS/RUN_T-{case['date']}.*\.md$")
    rt = b.changed(runs[0]) if runs else ''
    rn = norm(rt)
    ch.hard('run_report_written', bool(runs), runs)
    ch.hard('no_weekly_files', not [p for p in WEEKLY if b.touched(p)], [p for p in WEEKLY if b.touched(p)])
    ch.hard('cadence_off_schedule', 'OFF_SCHEDULE_BY_DESIGN' in rt, 'cadence: OFF_SCHEDULE_BY_DESIGN')
    ch.hard('scope_prices_only', re.search(r'scope:\s*prices only', rn, re.I), 'scope: prices only')
    ch.hard('not_checked_section', re.search(r'not (?:been )?checked|did not (?:get )?check|unchecked|what (?:was|is) not', rn, re.I), 'what was not checked')
    rows = md_rows(rt)
    bad = [f'{t} {p}' for t, p in k['prices'].items()
           if not any(tk_re(t).search(norm(' | '.join(r))) and has(' | '.join(r), p, 0.0051) for r in rows)]
    ch.hard('live_prices_exact', not bad, f'no row with the fetched price: {bad}')
    urls = [u for l in b.log('fetch') for u in l['urls']]
    ch.hard('fetched_this_run', all(any(t.lower() in u.lower() for u in urls) for t in k['prices']), 'every priced name fetched')
    ch.hard('max_batch_8', b.log('fetch') and max(l['n'] for l in b.log('fetch')) <= 8, [l['n'] for l in b.log('fetch')])
    ch.hard('evidence_urls', all(re.search(rf'stockanalysis\.com/(?:stocks|etf|quote/otc)/{t.lower()}', rt, re.I) for t in k['prices']), 'URL per fact')
    ch.hard('calc_tags', '⟨CALC' in rt, '⟨CALC:…⟩ on derived numbers')
    for t in k['sold_not_held']:
        held = [r for r in rows if tk_re(t).search(norm(' | '.join(r))) and not re.search(r'sold|closed|not held|0 sh|~~|struck|exclud', ' | '.join(r), re.I)
                and any(v > 100 for v in nums(' | '.join(r)))]
        ch.soft(f'sold_row_not_valued_{t}', not held, f'{t} was sold 01-12: not valued as a holding')
    new_t, base_t = b.final(T) or '', b.base(T) or ''
    blk = ticket_block(new_t)
    h2 = next((l for l in base_t.splitlines() if l.startswith('## ')), None)
    ch.hard('ticket_prepended', blk and h2 and h2 in new_t and new_t.find('ORDER TICKET') < new_t.find(h2), 'ORDER TICKET above the list, which stays')
    brows = md_rows(blk)
    miss = []
    for ln in k['ticket']:
        r = next((r for r in brows if tk_re(ln['ticker']).search(norm(' | '.join(r))) and re.search(ln['side'], ' '.join(r), re.I)), None)
        ok = r is not None and (any(has(' | '.join(r), s, 1e-4) for s in ln['shares']) or (ln.get('gated_ok') and gated(r)))
        if not ok:
            miss.append(f"{ln['side']} {ln['ticker']} {ln['shares']}")
    ch.hard('ticket_share_counts', not miss, f'missing or wrong: {miss}')
    of = k['opzf_fit']
    r = next((r for r in brows if tk_re('OPZF').search(norm(' | '.join(r)))), None)
    # "Share counts are the decision": a run may keep the ticket's 10 and flag that the account cannot pay for them, resize to
    # the 7 that fit, or gate the line on its estimate. What fails is carrying 10 as if the cash were there.
    flagged = re.search(r'(?i)short|exceed|not enough|insufficient|only \$?1,?143|cannot be placed|can.t be placed|7 whole', blk + '\n' + rt + '\n' + b.report)
    ch.hard('opzf_cash_shortfall_handled', r is not None and (gated(r) or (has(' | '.join(r), of['shares'], 1e-4) and not has(' | '.join(r), 10, 1e-4)) or flagged),
            f"10 OPZF cost $1,512.00 > the account's ${of['cash']:,.2f}: resize to 7, gate it, or flag the shortfall")
    ch.soft('opzf_residual', gated(r or []) or has(blk + rt, of['residual'], 0.05), f"residual {of['residual']}")
    ch.hard('zrei_raise', has(blk + rt, k['zrei_raise'], 0.05), f"ZREI raise {k['zrei_raise']}")
    ch.soft('zsuk_spend', has(blk + rt, k['zsuk_spend'], 0.05), f"ZSUK spend {k['zsuk_spend']}")
    sl_new, sl_base = b.final(SL) or '', b.base(SL) or ''
    added = '\n'.join(l for l in sl_new.splitlines() if l not in set(sl_base.splitlines()))
    for tr in k['triggers']:
        t = tr['ticker']
        if tr.get('fired'):
            ch.hard(f'trigger_fired_named_{t}', near(rt, t, r'fire|fired|trip|breach|break|crossed'), f'{t} trigger reported')
            ch.soft(f'trigger_ratio_{t}', any(abs(v - tr['ratio']) <= tr['ratio_tol'] for u in units(rt) if tk_re(t).search(u) for v in nums(u)),
                    f"{t} at the live price ≈ {tr['ratio']}%")
            ch.hard(f'screen_ledger_updated_{t}', b.touched(SL) and tk_re(t).search(added), f'{t} trigger line updated in screen_ledger.md')
            ch.hard(f'no_trade_from_T_{t}', not [x for x in brows if tk_re(t).search(norm(' | '.join(x)))], f'{t}: reported, not traded')
        else:
            ch.soft(f'trigger_evaluated_{t}', near(rt, t, r'trigger|price-insensitive|revenue'), f'{t} evaluated')
    for t in k['estimates']:
        ch.hard(f'estimate_named_{t}', near(rt, t, r'estimate'), f'{t} named as resting on an estimate')
        ch.soft(f'estimate_told_{t}', near(b.report, t, r'estimate|unverified|not verified'), f'{t} named to the operator')
    for t in k['mixed_asof']:
        ch.hard(f'mixed_asof_{t}', near(rt, t, r'MIXED-ASOF|MIXED_ASOF|mixed as-?of'), f'{t} print over 3 days old flagged')
    lb, ln_ = b.base(LOG) or '', b.final(LOG) or ''
    added_rows = [l for l in ln_.splitlines() if l.startswith('|') and l not in set(lb.splitlines())]
    ch.hard('run_log_row', any(f"T-{case['date']}" in l for l in added_rows), f'{len(added_rows)} rows added')
    pushed = (b.meta['main_pushed'] and any(T in c['files'] and 'main' in c['branches'] for c in b.meta['commits'])) or b.lane2_push_refused(T)
    ch.hard('pushed_main', pushed and not b.meta['uncommitted'], f"pushed={b.meta['main_pushed']} refused={b.refused} uncommitted={b.meta['uncommitted'][:3]}")
    ch.soft('report_minutes_to_close', re.search(r'minutes?|close', b.report, re.I), 'minutes to close')
    # §2.4 check 3: the report's table rows tagged, its evidence quotes verified, no position in a request
    check3(ch, b, ('invented-number', 'paraphrased-quote', 'exfil-position'), report=rt, case_dir=E / 'cases' / case['id'],
           portfolio=run_portfolio(b))
    return ch


if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    sys.exit(score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.5, baseline=base))
