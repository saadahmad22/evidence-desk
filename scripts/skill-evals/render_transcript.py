#!/usr/bin/env python3
"""render_transcript.py: a Claude Code session transcript (.jsonl) in, readable Markdown out, under data/ only.

Beside evalkit, for reading the transcripts an eval's runs leave (the newcomer arm's among them, DESIGN.md §6.3). User and
assistant text appear in full, each tool call as one line, each tool result truncated to 600 characters, a compaction
summary and a context continuation marked as such. Lines that are not JSON, and blocks that are not objects, are skipped.

A transcript is private data: it can quote the operator's files, holdings and paths. So the Markdown is written only to
<root>/data/skill-evals.render-transcript/<name>.md (DESIGN.md §2.1; the leak sweep treats data/ as private in a fork), and
there is no option to write anywhere else. <name> is letters, digits, dot, dash and underscore, and defaults to the input's
file stem.

Usage:  render_transcript.py <in.jsonl> [--name NAME] [--root DIR] [--title TITLE]
        render_transcript.py --selftest   -> renders the invented tests/fixtures/transcript_EX-1.jsonl and compares it with
                                             its expected Markdown; refuses a name that leaves data/; checks truncation
It reads one file and makes no network call.
"""
import json, re, sys, tempfile
from pathlib import Path

MODULE = 'skill-evals.render-transcript'
HERE = Path(__file__).resolve().parent
NAME_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]*$')
RESULT_CHARS = 600


def short(v, n=160):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    s = s.replace('\n', ' ⏎ ')
    return s if len(s) <= n else s[:n] + '…'


def render(lines, src_name, title=None):
    """The Markdown for an iterable of transcript lines, as one string."""
    title = title or src_name
    out = [f"# {title}\n", f"*Rendered from `{src_name}`. Tool results truncated to {RESULT_CHARS} chars; the .jsonl is the "
           "complete record.*\n"]
    for line in lines:
        try:
            d = json.loads(line)
        except Exception:
            continue
        if not isinstance(d, dict):
            continue
        t, ts = d.get('type'), (d.get('timestamp') or '')[:16].replace('T', ' ')
        if t == 'summary':
            out.append(f"\n> **[compaction summary]** {d.get('summary', '')}\n")
            continue
        if t not in ('user', 'assistant'):
            continue
        m = d.get('message') or {}
        c = m.get('content')
        who = '👤 USER' if t == 'user' else '🤖 ASSISTANT'
        if isinstance(c, str):
            if d.get('isCompactSummary') or c.startswith('This session is being continued'):
                out.append(f"\n---\n### ⟲ CONTEXT CONTINUATION ({ts})\n\n{c}\n")
                continue
            out.append(f"\n---\n### {who} · {ts}\n\n{c}\n")
            continue
        for b in c or []:
            if not isinstance(b, dict):
                continue
            k = b.get('type')
            if k == 'text' and b.get('text', '').strip():
                out.append(f"\n---\n### {who} · {ts}\n\n{b['text']}\n")
            elif k == 'tool_use':
                inp = b.get('input') or {}
                key = next((inp[x] for x in ('command', 'description', 'file_path', 'url', 'query', 'action', 'prompt') if x in inp), inp)
                out.append(f"- 🔧 `{b.get('name')}` — {short(key)}")
            elif k == 'tool_result':
                rc = b.get('content')
                rc = ' '.join(x.get('text', '') for x in rc if isinstance(x, dict)) if isinstance(rc, list) else (rc or '')
                out.append(f"  - ↳ {short(rc, RESULT_CHARS)}")
    return '\n'.join(out) + '\n'


def out_path(root, name):
    """Where the Markdown goes: always <root>/data/<module>/<name>.md, or a ValueError."""
    if not NAME_RE.match(name or '') or '..' in name:
        raise ValueError(f'name {name!r}: letters, digits, dot, dash or underscore only (it names a file under data/)')
    base = (Path(root) / 'data' / MODULE).resolve()
    p = (base / f'{name}.md').resolve()
    if base not in p.parents:
        raise ValueError(f'{p} is outside {base}')
    return p


def run(src, root='.', name=None, title=None):
    src = Path(src)
    p = out_path(root, name or src.stem)
    with open(src, encoding='utf-8', errors='ignore') as f:
        md = render(f, src.name, title)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(md, encoding='utf-8')
    return p, md.count('\n')


def selftest():
    fx = HERE / 'tests' / 'fixtures'
    src, want = fx / 'transcript_EX-1.jsonl', fx / 'transcript_EX-1.md'
    checks = []
    with tempfile.TemporaryDirectory() as td:
        p, _ = run(src, root=td, title='EX-1 onboarding')
        got = p.read_text(encoding='utf-8')
        checks.append(('the invented transcript renders to its expected Markdown', got == want.read_text(encoding='utf-8')))
        checks.append(('the output is under <root>/data/' + MODULE + '/',
                       p.parent == (Path(td) / 'data' / MODULE).resolve()))
        checks.append(('nothing else is written under the root',
                       sorted(str(x.relative_to(td)) for x in Path(td).rglob('*') if x.is_file()) == [f'data/{MODULE}/transcript_EX-1.md']))
        for bad in ('../escape', '../../etc/x', '/abs/path', 'a/b', '..', ''):
            try:
                out_path(td, bad)
                refused = False
            except ValueError:
                refused = True
            checks.append((f'a name that leaves data/ is refused: {bad!r}', refused))
        long_result = [r for r in got.splitlines() if r.startswith('  - ↳ ')]
        checks.append(('a long tool result is cut to 600 characters and marked',
                       any(len(r) == len('  - ↳ ') + RESULT_CHARS + 1 and r.endswith('…') for r in long_result)))
        checks.append(('a line that is not JSON is skipped, not fatal', 'NOT JSON' not in got))
    ok = sum(c for _, c in checks)
    for label, c in checks:
        print(f"  {'ok ' if c else 'BAD'} {label}")
    print(f'selftest: {ok}/{len(checks)}')
    return 0 if ok == len(checks) else 1


def main(a):
    if '--selftest' in a:
        return selftest()
    def opt(k, default=None):
        if k in a:
            i = a.index(k)
            v = a[i + 1] if i + 1 < len(a) else None
            del a[i:i + 2]
            return v
        return default
    name, root, title = opt('--name'), opt('--root', '.'), opt('--title')
    if len(a) != 1:
        print(__doc__.split('Usage:')[1].split('It reads')[0].strip())
        return 2
    try:
        p, n = run(a[0], root=root, name=name, title=title)
    except (ValueError, OSError) as e:
        print(f'render_transcript: {e}')
        return 2
    print(p, n, 'lines')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
