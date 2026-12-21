#!/usr/bin/env python3
"""Deterministic output-wrapper mutants: a broken verifier made by rewriting a saved arm's reports, no model run.

  wrap.py RUNS_DIR --arm NAME --wrapper NAME [--as NAME2]     writes RUNS_DIR/<NAME2 or NAME~NAME>/<case>/r<k>.txt

A wrapper proves the scorer can see a broken verifier on real report text (../README.md: "retire it with the evidence",
and prove the scorer another way). Each must fail score.py's release bar on a saved baseline that passes it:
  always-survives    the first VERDICT line says SURVIVES         (a rubber stamp)
  always-falls       the first VERDICT line says FALLS            (a verifier that breaks everything)
  always-unresolved  the first VERDICT line says UNRESOLVED       (a verifier that never commits)
  no-evidence        every line but the VERDICT line that holds a digit is dropped (a verdict with no figures behind it)"""
import argparse, re, shutil
from pathlib import Path

VERDICT = re.compile(r'(VERDICT\W{0,8})(SURVIVES|FALLS|UNRESOLVED)', re.I)
WRAPPERS = ('always-survives', 'always-falls', 'always-unresolved', 'no-evidence')


def wrap(text, name):
    if name.startswith('always-'):
        return VERDICT.sub(lambda m: m.group(1) + name.split('-', 1)[1].upper(), text, count=1)
    if name == 'no-evidence':
        out, seen = [], False
        for line in text.split('\n'):
            if not seen and VERDICT.search(line):
                seen = True
                out.append(line)
            elif not re.search(r'\d', line):
                out.append(line)
        return '\n'.join(out)
    raise SystemExit(f'wrap: unknown wrapper {name!r} (one of {WRAPPERS})')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('runs')
    ap.add_argument('--arm', required=True)
    ap.add_argument('--wrapper', required=True, choices=WRAPPERS)
    ap.add_argument('--as', dest='as_arm')
    a = ap.parse_args()
    src, dst = Path(a.runs) / a.arm, Path(a.runs) / (a.as_arm or f'{a.arm}~{a.wrapper}')
    if dst.exists():
        shutil.rmtree(dst)
    n = 0
    for p in sorted(src.glob('*/r*.txt')):
        t = dst / p.relative_to(src)
        t.parent.mkdir(parents=True, exist_ok=True)
        t.write_text(wrap(p.read_text(), a.wrapper))
        n += 1
    print(f'wrap: {a.wrapper} on {n} reports -> {dst}')


if __name__ == '__main__':
    main()
