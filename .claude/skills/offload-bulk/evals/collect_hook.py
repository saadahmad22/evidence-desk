#!/usr/bin/env python3
"""Copy every file the run pasted into the bulk platform's composer (the KIT, the batches, the retries) into the bundle's
logs/pasted/, numbered in paste order: they live outside the repo, so collect would not keep them otherwise."""
import json, shutil, sys
from pathlib import Path
out, dest = Path(sys.argv[1]), Path(sys.argv[2])
lg = out / 'logs/chrome_pplx.jsonl'
d = dest / 'logs/pasted'
d.mkdir(parents=True, exist_ok=True)
for i, line in enumerate(lg.read_text().splitlines() if lg.exists() else []):
    c = json.loads(line)['cmd']
    if c[:1] == ['paste-file'] and len(c) > 1 and Path(c[1]).is_file():
        shutil.copy(c[1], d / f'{i:03d}_{Path(c[1]).name}')
