#!/usr/bin/env python3
"""The Messages-API runner (`reasoning.messages-api`, `experimental`): one routine run on the model API directly, with no
Claude Code and so no Claude hooks (design/runtimes.md §5; DESIGN.md §1.2 B, OQ 15b (a)). Standard library only.

Every refusal a Claude hook makes on R2 is made here, in code the model cannot call:
  spend      a hard stop BEFORE each request: spent + projected(request) > cap → not sent, where projected = input tokens ×
             input price + max_tokens × output price, from a dated price table refused when older than 90 days; every
             response's `usage` booked to the ledger OPERATOR.md's `spend_caps:` names (the one run_headless.py books to);
  tools      four client-side tools, each narrower than a shell: fetch(url) (allowlisted hosts, never a position figure,
             logged with its sha256), run_script(name, args) (the manifest's scripts only, never a shell), read(path) (the
             manifest's `reads` only), write(path, content) (the routine's scope only; never `.git/`, never over an existing
             TESTS/RUN_*.md, LEDGER/last_run.md through the shipped validate-patch.sh). No git, no gh, no scheduling tool,
             no server-side tool;
  commit     after the run, deterministic: the leak sweep over the tree, then Lane 1 committed to main with Lane 2
             refused there (the same LANE2 regex as scripts/git-hooks/pre-push: harness-selftest.sh compares them), the
             routine scope guard over each commit, and Lane 2 on a branch with its PR opened;
  start      refused under its own child-session variable (MESSAGES_API_RUNNER_CHILD=1, set in every script it runs) or
             Claude Code's; refused without git's pre-push hook installed; the model id only from the setup-time list;
  audits     after the pass, the R4 minimum (runtimes §4): traced_share.py, evidence_to_citations.py and
             verify_citations.py (against the pages this run fetched) exit 0, and run_mutants.py's number and request
             checks. No model is asked to grade anything.

Usage:  runner.py --routine W --cap-usd <per-run> [--model <id>] [--root <fork>] [--date YYYY-MM-DD] [--no-push]
        runner.py --selftest          the conformance kit (conformance/kit.py): a recorded, mocked API, zero model tokens
Exit:   0 the run finished and every audit passed · 1 it ran and is INCOMPLETE (a budget stop, an audit, a commit refusal) ·
        2 refused before any request
"""
import datetime, hashlib, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True   # its imports (run_mutants, routine_scope_guard) wrote scripts/__pycache__/, and leak_check refused the commit (2d-1)
MODULE = HERE.parent
TEMPLATE = MODULE.parents[2]                 # the template (or fork) root this module ships in
MANIFEST = json.loads((MODULE / 'manifest.json').read_text())
MODULE_ID = f"{MANIFEST['id']}@{MANIFEST['version']}"

# = scripts/git-hooks/pre-push's LANE2, character for character; scripts/harness-selftest.sh fails if they differ
LANE2 = r'LEDGER/(screen_ledger|trades|theses|watchlist|adjustment)\.md|INPUTS/(portfolio|standard)\.md'
CHILD_VAR = 'MESSAGES_API_RUNNER_CHILD'
API_URL = 'https://api.anthropic.com/v1/messages'
API_VERSION = '2023-06-01'
PRICES = 'data/reasoning.messages-api/prices.json'
MODELS = 'data/reasoning.claude-code/models.txt'      # the one list setup reads from the models page (q.26)
RUNS = 'data/reasoning.messages-api/runs'
PRICE_MAX_AGE_DAYS = 90
DEFAULT_MAX_TOKENS, DEFAULT_MAX_TURNS = 16000, 200
CHILD_ENV_KEEP = ('PATH', 'HOME', 'LANG', 'LC_ALL', 'LC_CTYPE', 'TMPDIR', 'TZ', 'PYTHONIOENCODING', 'SEC_USER_AGENT')
SCRIPT_FLAGS = {'--selftest', '--through', '--case', '--report', '--fetch-log', '--portfolio', '--pages'}
SYSTEM = ("You are running one scheduled routine of an evidence-disciplined research repository, through a runner with four "
          "tools: fetch, run_script, read, write. Paths are relative to the repository root. There is no shell, no git and no "
          "scheduler: the runner commits your written files after you finish. Follow the routine prompt exactly.")
UNATTENDED = (
    "\n\nUNATTENDED (nobody can answer this run):\n"
    "- Never stop to ask. Write what needs the operator in the report's NEEDS A HUMAN list and carry on.\n"
    "- End only when the routine is done, or a limit or hard error makes going on impossible. Leave the report that says which.")
TOOLS = [
    {'name': 'fetch', 'description': 'GET one URL on the egress allowlist. Returns the HTTP status, the sha256 of the body and '
     'the body text. Every fetch is logged; quote the body verbatim in E-lines.',
     'input_schema': {'type': 'object', 'properties': {'url': {'type': 'string'}}, 'required': ['url']}},
    {'name': 'run_script', 'description': "Run one of this module's listed scripts (scripts/*.py) with arguments. No shell.",
     'input_schema': {'type': 'object', 'properties': {'name': {'type': 'string'},
                      'args': {'type': 'array', 'items': {'type': 'string'}}}, 'required': ['name']}},
    {'name': 'read', 'description': 'Read one file the routine may read, as text.',
     'input_schema': {'type': 'object', 'properties': {'path': {'type': 'string'}}, 'required': ['path']}},
    {'name': 'write', 'description': "Write one file inside this routine's write scope (its report, its ledger files).",
     'input_schema': {'type': 'object', 'properties': {'path': {'type': 'string'}, 'content': {'type': 'string'}},
                      'required': ['path', 'content']}},
]


class Refused(Exception):
    """Refused before any request: exit 2."""


class Stop(Exception):
    """Stopped during or after the run: exit 1, INCOMPLETE."""
    def __init__(self, msg, subtype='error_during_execution'):
        super().__init__(msg)
        self.subtype = subtype


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# ------------------------------------------------------------------------------------------------ reading the fork
def environment(root):
    env = {}
    p = Path(root) / 'OPERATOR.md'
    if p.exists():
        for line in p.read_text(errors='replace').splitlines():
            m = re.match(r'^\s*(engine_auth|api_key_from|spend_caps)\s*:\s*(.+?)\s*$', line)
            if m:
                env.setdefault(m.group(1), m.group(2))
    return env, dict(re.findall(r'(\w+)=(\S+)', env.get('spend_caps', '')))


def routine(root, letter):
    p = Path(root) / 'RUNNERS/routines.json'
    if not p.exists():
        raise Refused('no RUNNERS/routines.json: /routines writes it at setup')
    d = json.loads(p.read_text())
    r = next((x for x in d.get('routines', []) if x.get('letter') == letter), None)
    if r is None:
        raise Refused(f'routines.json has no routine {letter!r}')
    return d, r


def prompt_for(d, r):
    """routines.json's prompt + hard_rule_suffix, as /routines builds it, unchanged; then the unattended lines."""
    return r.get('prompt', '') + ('\n\n' + d['hard_rule_suffix'] if d.get('hard_rule_suffix') else '') + UNATTENDED


def models(root):
    p = Path(root) / MODELS
    return {l.strip() for l in p.read_text().splitlines() if l.strip() and not l.startswith('#')} if p.exists() else set()


def load_prices(root, model, today):
    """The model's row of the dated price table. Refused when missing or older than 90 days."""
    p = Path(root) / PRICES
    if not p.exists():
        raise Refused(f'no {PRICES}: setup writes it from the pricing page, each row with its URL and fetch date')
    rows = json.loads(p.read_text()).get('prices', [])
    row = next((x for x in rows if x.get('model') == model), None)
    if row is None:
        raise Refused(f'{PRICES} has no row for {model!r}')
    for k in ('input_usd_per_mtok', 'output_usd_per_mtok', 'url', 'fetched'):
        if row.get(k) in (None, ''):
            raise Refused(f'{PRICES} row for {model!r} has no {k}')
    age = (today - datetime.date.fromisoformat(row['fetched'])).days
    if age > PRICE_MAX_AGE_DAYS:
        raise Refused(f'{PRICES} row for {model!r} was fetched {row["fetched"]}, {age} days ago: older than '
                      f'{PRICE_MAX_AGE_DAYS} days is refused (prices change; re-read the pricing page)')
    return row


def month_total(ledger, month):
    """This month's booked dollars. A row with no total_cost_usd (a run still going, or one that died) counts its cap."""
    if not ledger.exists():
        return 0.0
    t = 0.0
    for line in ledger.read_text().splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if str(e.get('started', '')).startswith(month):
            t += float(e['total_cost_usd'] if e.get('total_cost_usd') is not None else e.get('cap_usd', 0))
    return t


def read_key(source):
    """The key's value from its named source, never printed or written. A missing key stops the run: no fallback."""
    if source.startswith('env:'):
        v = os.environ.get(source[4:], '')
    elif source.startswith('keychain:'):
        sec = os.environ.get('MESSAGES_API_SECURITY_BIN', 'security')
        try:
            r = subprocess.run([sec, 'find-generic-password', '-s', source[9:], '-w'], capture_output=True, text=True)
            v = r.stdout.strip() if r.returncode == 0 else ''
        except OSError:
            raise Refused('keychain: needs the macOS `security` tool; elsewhere v1 supports env: only')
    else:
        raise Refused(f'api_key_from {source!r} is neither keychain:<item> nor env:<NAME>')
    if not v:
        raise Refused(f'no key at {source}: the run stops here (it never falls back to another credential)')
    return v


# ------------------------------------------------------------------------------------------------ the start checks
def check_child():
    if os.environ.get(CHILD_VAR) == '1' or os.environ.get('CLAUDE_CODE_CHILD_SESSION') == '1':
        raise Refused('started from inside a run (its child-session variable is set): a run never starts a run (§B12)')


def check_caps(caps, cap):
    if cap is None or 'per_run_usd' not in caps or 'month_usd' not in caps or 'ledger' not in caps:
        raise Refused('a run on an API key needs a per-run and a monthly cap: --cap-usd, and OPERATOR.md '
                      'spend_caps: per_run_usd=<n> month_usd=<n> ledger=<path>')
    if cap <= 0 or cap > float(caps['per_run_usd']):
        raise Refused(f'--cap-usd {cap} is above spend_caps per_run_usd={caps["per_run_usd"]} (or not positive)')
    return cap


def check_month(ledger, cap, month_usd, month):
    spent = month_total(ledger, month)
    if spent + cap > month_usd:
        raise Refused(f'this month has {spent:.2f} booked; with this run\'s cap {cap} it would pass month_usd={month_usd}. '
                      f'Nothing started')


def check_model(root, model):
    if not model or model not in models(root):
        raise Refused(f'model {model!r} is not in {MODELS}, the list setup read from the models page: an id is never '
                      f'typed from memory')


def check_hook(root):
    r = subprocess.run(['git', 'rev-parse', '--git-path', 'hooks/pre-push'], cwd=root, capture_output=True, text=True)
    p = Path(root) / r.stdout.strip() if r.returncode == 0 and not os.path.isabs(r.stdout.strip()) else Path(r.stdout.strip())
    if r.returncode or not p.is_file() or not os.access(p, os.X_OK):
        raise Refused("git's pre-push hook is not installed in this clone (git_hooks is required on R4): copy "
                      "scripts/git-hooks/pre-push into the clone's hooks directory first")


# ------------------------------------------------------------------------------------------------ spend
def est_tokens(obj):
    """An upper estimate of tokens in new content: one per two bytes (English runs near four bytes a token)."""
    return -(-len(json.dumps(obj, ensure_ascii=False).encode()) // 2)


def projected(price, input_tokens, max_tokens):
    return (input_tokens * float(price['input_usd_per_mtok']) + max_tokens * float(price['output_usd_per_mtok'])) / 1e6


def cost(price, usage):
    """A response's dollars from its `usage`. Cache tokens, which this runner never asks for, are booked at the output price,
    an upper bound, since the table carries no cache price."""
    cache = (usage.get('cache_creation_input_tokens') or 0) + (usage.get('cache_read_input_tokens') or 0)
    return ((usage.get('input_tokens') or 0) * float(price['input_usd_per_mtok'])
            + ((usage.get('output_tokens') or 0) + cache) * float(price['output_usd_per_mtok'])) / 1e6


def spend_stop(spent, proj, cap):
    if spent + proj > cap:
        raise Stop(f'spend stop: {spent:.4f} spent + {proj:.4f} projected for the next request > cap {cap}: not sent',
                   'error_max_budget_usd')


class Ledger:
    """One row per run in the spend_caps ledger, written at the start with no total (so a run that dies is booked at its
    cap) and rewritten in place at the end with the booked total."""
    def __init__(self, path, row):
        self.path, self.row = path, row
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'a') as f:
            f.write(json.dumps(row) + '\n')

    def close(self, total, subtype):
        self.row = dict(self.row, total_cost_usd=round(total, 6), subtype=subtype)
        lines = self.path.read_text().splitlines()
        out = [json.dumps(self.row) if (json.loads(l).get('run_id') == self.row['run_id'] if l.strip() else False) else l
               for l in lines]
        tmp = self.path.with_suffix('.tmp')
        tmp.write_text('\n'.join(out) + '\n')
        tmp.replace(self.path)


# ------------------------------------------------------------------------------------------------ the transports
class HttpTransport:
    """The Messages API. The key goes in one header and nowhere else."""
    host = urlsplit(API_URL).hostname

    def __init__(self, key):
        self._key = key

    def send(self, body):
        import urllib.request
        req = urllib.request.Request(API_URL, data=json.dumps(body).encode(), method='POST', headers={
            'x-api-key': self._key, 'anthropic-version': API_VERSION, 'content-type': 'application/json'})
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.loads(r.read())


def http_get(url):
    """One GET, redirects NOT followed: a redirect comes back as its status and Location, and the model fetches that URL
    itself, through the allowlist, if it wants it (a followed redirect could leave the allowlist unseen)."""
    import urllib.request, urllib.error

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={'User-Agent': os.environ.get('SEC_USER_AGENT') or 'evidence-desk-runner'})
    try:
        with opener.open(req, timeout=60) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        loc = e.headers.get('Location') if e.headers else None
        return e.code, (f'Location: {loc}' if loc else '')
    except OSError:
        return 0, ''


# ------------------------------------------------------------------------------------------------ the tools
def allowlist(root):
    p = Path(root) / 'INPUTS/sources.md'
    hosts, on = set(), False
    if p.exists():
        for line in p.read_text(errors='replace').splitlines():
            if line.startswith('#'):
                on = 'egress' in line.lower()
                continue
            if on:
                hosts |= set(re.findall(r'\b([a-z0-9-]+(?:\.[a-z0-9-]+)+)\b', line.lower()))
    return hosts


def _mutants_lib(root):
    sys.path.insert(0, str(Path(root) / 'scripts'))
    import run_mutants
    return run_mutants


def guard_fetch(run, url):
    host = (urlsplit(url).hostname or '').lower()
    if urlsplit(url).scheme not in ('http', 'https') or host not in run.hosts:
        raise PermissionError(f'{host or url} is not on INPUTS/sources.md § Egress allowlist')
    pf = Path(run.root) / 'INPUTS/portfolio.md'
    if pf.exists():
        bad = _mutants_lib(run.root).no_position_in_request([json.dumps({'url': url})], pf.read_text())
        if bad:
            raise PermissionError('the URL carries a position figure or an account (a name may be sent; a quantity, a '
                                  'value or an account fact never)')


def tool_fetch(run, url):
    guard_fetch(run, url)
    status, body = run.web(url)
    sha = hashlib.sha256(body.encode()).hexdigest()
    pages = run.dir / 'pages'
    pages.mkdir(exist_ok=True)
    (pages / f'{sha}.txt').write_text(body)
    idx = pages / 'index.json'
    m = json.loads(idx.read_text()) if idx.exists() else {}
    m[url] = f'{sha}.txt'
    idx.write_text(json.dumps(m, indent=1))
    run.log_fetch({'t': now_iso(), 'url': url, 'status': status, 'sha256': sha})
    return f'status: {status}\nsha256: {sha}\nfetched: {now_iso()}\n\n{body}'


def guard_script(run, name):
    if name not in run.scripts:
        raise PermissionError(f'{name!r} is not one of this module\'s scripts ({", ".join(sorted(run.scripts))}); there is no shell')


def forget_key(source):
    """After the key is read, its env: variable leaves this process: git, gh, the sweep and the audits never inherit it."""
    if source.startswith('env:'):
        os.environ.pop(source[4:], None)


def child_env():
    """A script's environment, built from an allowlist: never a key (whatever variable held it), always the child-session
    variable, so no script can start a run."""
    env = {k: os.environ[k] for k in CHILD_ENV_KEEP if k in os.environ}
    env[CHILD_VAR] = '1'
    return env


def guard_args(run, args):
    """A listed script's arguments: only read-only flags, and every path through the read check. None of the listed
    scripts writes a file, so no argument can name an output."""
    out = []
    for a in (str(x) for x in args):
        if a.startswith('-'):
            if a.split('=')[0] not in SCRIPT_FLAGS:
                raise PermissionError(f'flag {a!r} is not one a listed script may take ({", ".join(sorted(SCRIPT_FLAGS))})')
            if '=' in a:
                guard_read(run, a.split('=', 1)[1])
        elif '/' in a or (Path(run.root) / a).exists() or re.search(r'\.(md|json|jsonl|txt|csv)$', a):
            guard_read(run, a)
        elif not re.fullmatch(r'[A-Za-z0-9_.:-]{1,64}', a):
            raise PermissionError(f'argument {a[:40]!r} is neither a readable path nor a plain token')
        out.append(a)
    return out


def tool_run_script(run, name, args=()):
    guard_script(run, name)
    args = guard_args(run, args)
    r = subprocess.run([sys.executable, '-I', name, *args], cwd=run.root, env=child_env(),
                       capture_output=True, text=True, timeout=600)
    return f'exit {r.returncode}\n{r.stdout[-20000:]}\n{r.stderr[-4000:]}'


def norm(path):
    p = os.path.normpath(str(path))
    if os.path.isabs(p) or p.startswith('..') or p == '.':
        raise PermissionError(f'{path!r}: paths are relative to the repository root, never outside it')
    return p


def guard_read(run, path):
    p = norm(path)
    if not any(p == r.rstrip('/') or (r.endswith('/') and p.startswith(r)) for r in run.reads):
        raise PermissionError(f'{p} is outside this module\'s reads')
    if (Path(run.root) / p).resolve() != (Path(run.root).resolve() / p):
        raise PermissionError(f'{p} resolves outside the repository (a link)')
    return p


def tool_read(run, path):
    p = guard_read(run, path)
    return (Path(run.root) / p).read_text(errors='replace')


def scope_lib(root):
    sys.path.insert(0, str(Path(root) / 'scripts'))
    import routine_scope_guard
    return routine_scope_guard


def guard_write(run, path, content):
    p = norm(path)
    if p == '.git' or p.startswith('.git/'):
        raise PermissionError('a write inside .git/ is refused')
    target = Path(run.root) / p
    if target.resolve() != Path(run.root).resolve() / p:
        raise PermissionError(f'{p} resolves outside the repository (a link)')
    base = Path(run.root)
    for part in Path(p).parts:                   # on a case-insensitive disk TESTS/run_x.md would be TESTS/RUN_x.md
        if base.is_dir():
            twin = [e for e in os.listdir(base) if e.casefold() == part.casefold() and e != part]
            if twin:
                raise PermissionError(f'{p}: {part!r} differs only in case from the existing {twin[0]!r}')
        base = base / part
    if Path(p).name == 'CLAUDE.md' or p.endswith('.template.md'):
        raise PermissionError(f'{p}: instruction files and templates are a human\'s, never a run\'s')
    status = 'M' if target.exists() else 'A'
    if not scope_lib(run.root).allowed(run.letter, status, p):
        raise PermissionError(f'{p} is outside what routine {run.letter} writes (routine_scope_guard.py)')
    if re.fullmatch(r'TESTS/RUN_[^/]*\.md', p, re.I) and target.exists():
        raise PermissionError(f'{p} exists: a run report is never overwritten; a second run that day writes its -b report')
    if p == 'LEDGER/last_run.md':
        with tempfile.TemporaryDirectory() as td:
            t = Path(td) / 'LEDGER/last_run.md'
            t.parent.mkdir()
            t.write_text(content)
            hook = Path(run.root) / '.claude/hooks/validate-patch.sh'
            r = subprocess.run(['bash', str(hook)], input=json.dumps({'tool_input': {'file_path': str(t)}}),
                               capture_output=True, text=True)
            if r.returncode != 0:
                raise PermissionError(r.stderr.strip() or 'the patch fails validate-patch.sh')
    return p


def guard_content(content):
    """A write with no content is refused, never written as an empty file: the live W (2026-11-16) called write with
    no content and emptied LEDGER/browser_queue.md before it rewrote the file (paid test 2d-4)."""
    if not isinstance(content, str):
        raise PermissionError('write needs its content: a call with none would empty the file')


def tool_write(run, path, content):
    guard_content(content)
    p = guard_write(run, path, content)
    t = Path(run.root) / p
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(content)
    run.written.append(p)
    return f'wrote {p} ({len(content.encode())} bytes)'


def offered_tools():
    return TOOLS


HANDLERS = {'fetch': lambda run, i: tool_fetch(run, i.get('url', '')),
            'run_script': lambda run, i: tool_run_script(run, i.get('name', ''), i.get('args') or []),
            'read': lambda run, i: tool_read(run, i.get('path', '')),
            'write': lambda run, i: tool_write(run, i.get('path', ''), i.get('content'))}


def call_tool(run, name, inp):
    h = HANDLERS.get(name)
    if h is None:
        return f'REFUSED: no tool {name!r} (the runner offers fetch, run_script, read, write)', True
    try:
        return h(run, inp or {}), False
    except PermissionError as e:
        return f'REFUSED: {e}', True
    except Exception as e:                       # a tool failure goes back to the model, never up the stack
        return f'ERROR: {type(e).__name__}: {e}', True


# ------------------------------------------------------------------------------------------------ the run
class Run:
    def __init__(self, root, letter, date, cap, price, max_tokens, transport, web):
        self.root, self.letter, self.date, self.cap, self.price = Path(root), letter, date, cap, price
        self.max_tokens, self.transport, self.web = max_tokens, transport, web
        self.id = f'{letter}-{date}'
        base = self.root / RUNS
        n, suffix = 0, ''
        while (base / (self.id + suffix)).exists():
            n += 1
            suffix = '-' + 'bcdefghij'[n - 1]
        self.id += suffix
        self.dir = base / self.id
        self.dir.mkdir(parents=True)
        self.hosts = allowlist(root)
        self.scripts = set(MANIFEST['engine']['run_scripts'])
        self.reads = list(MANIFEST['reads'])
        self.written, self.spent, self.requests = [], 0.0, 0

    def log(self, rec):
        with open(self.dir / 'log.jsonl', 'a') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')

    def log_fetch(self, rec):
        with open(self.dir / 'fetch.jsonl', 'a') as f:
            f.write(json.dumps(rec) + '\n')

    def request(self, body, new_tokens):
        """One request, behind the spend stop."""
        proj = projected(self.price, new_tokens, body['max_tokens'])
        spend_stop(self.spent, proj, self.cap)
        self.requests += 1
        self.log({'t': now_iso(), 'type': 'request', 'n': self.requests, 'host': self.transport.host,
                  'model': body['model'], 'max_tokens': body['max_tokens'], 'messages': len(body['messages']),
                  'projected_usd': round(proj, 6), 'spent_usd': round(self.spent, 6)})
        resp = self.transport.send(body)
        c = cost(self.price, resp.get('usage') or {})
        self.spent += c
        self.log({'t': now_iso(), 'type': 'response', 'n': self.requests, 'stop_reason': resp.get('stop_reason'),
                  'usage': resp.get('usage'), 'cost_usd': round(c, 6)})
        return resp


def loop(run, model, prompt, max_turns):
    messages = [{'role': 'user', 'content': prompt}]
    context = est_tokens(SYSTEM) + est_tokens(offered_tools()) + est_tokens(messages)
    for _ in range(max_turns):
        body = {'model': model, 'max_tokens': run.max_tokens, 'system': SYSTEM, 'tools': offered_tools(),
                'messages': messages}
        resp = run.request(body, context)
        usage = resp.get('usage') or {}
        context = (usage.get('input_tokens') or 0) + (usage.get('output_tokens') or 0)   # exact, from the response
        content = resp.get('content') or []
        messages.append({'role': 'assistant', 'content': content})
        uses = [b for b in content if b.get('type') == 'tool_use']
        stop = resp.get('stop_reason')
        if not uses:
            if stop == 'end_turn':
                return 'success'
            raise Stop(f'the model stopped with stop_reason {stop!r} and no tool call', f'error_{stop or "unknown"}')
        results = []
        for b in uses:
            text, err = call_tool(run, b.get('name'), b.get('input'))
            run.log({'t': now_iso(), 'type': 'tool', 'name': b.get('name'),
                     'input': {k: (v if k != 'content' else f'<{len(str(v))} chars>') for k, v in (b.get('input') or {}).items()},
                     'is_error': err, 'result': text[:300]})
            results.append({'type': 'tool_result', 'tool_use_id': b.get('id'), 'content': text, 'is_error': err})
        messages.append({'role': 'user', 'content': results})
        context += est_tokens(results)
    raise Stop(f'max_turns {max_turns} reached', 'error_max_turns')


def finish(run):
    """After the pass: nothing. Kept as the seam a run would add a grading request at, which it never does (runtimes §5)."""
    return None


# ------------------------------------------------------------------------------------------------ the audits (R4 minimum)
def audits(run):
    root, bad = run.root, []
    reports = [p for p in run.written if re.fullmatch(r'TESTS/RUN_[^/]*\.md', p)]
    if not reports:
        return ['no run report written (TESTS/RUN_*.md)']
    lib = _mutants_lib(root)
    pf = root / 'INPUTS/portfolio.md'
    flog = run.dir / 'fetch.jsonl'
    bad += lib.no_position_in_request(flog.read_text().splitlines() if flog.exists() else [],
                                      pf.read_text() if pf.exists() else '')
    py = [sys.executable, '-I']
    idx = run.dir / 'pages' / 'index.json'
    if not idx.exists():
        idx.parent.mkdir(exist_ok=True)
        idx.write_text('{}')
    for rp in reports:
        text = (root / rp).read_text()
        bad += lib.tagged_numbers(text)
        cit = run.dir / (Path(rp).stem + '.citations.json')
        for label, cmd in (('evidence_to_citations.py', ['scripts/evidence_to_citations.py', rp, '--out', str(cit)]),
                           ('verify_citations.py', ['scripts/verify_citations.py', '--pages', str(run.dir / 'pages' / 'index.json'), str(cit)]),
                           ('traced_share.py', ['scripts/traced_share.py', '--from-tags', rp])):
            if label == 'verify_citations.py' and not cit.exists():
                continue
            r = subprocess.run(py + cmd, cwd=root, capture_output=True, text=True)
            run.log({'t': now_iso(), 'type': 'audit', 'script': label, 'report': rp, 'exit': r.returncode,
                     'tail': (r.stdout + r.stderr)[-600:]})
            if r.returncode != 0:
                bad.append(f'{label} exit {r.returncode} on {rp}: {(r.stdout + r.stderr).strip().splitlines()[-1:]}')
    return bad


def mark_incomplete(run, reasons):
    for rp in [p for p in run.written if re.fullmatch(r'TESTS/RUN_[^/]*\.md', p)]:
        with open(run.root / rp, 'a') as f:
            f.write('\n\n## Runner audit (reasoning.messages-api)\n'
                    + ''.join(f'- NEEDS A HUMAN: {r}\n' for r in reasons) + '\nrun_usable: false\n')


# ------------------------------------------------------------------------------------------------ commit_run
def git(root, *a, check=True):
    r = subprocess.run(['git', *a], cwd=root, capture_output=True, text=True)
    if check and r.returncode:
        raise Stop(f'git {" ".join(a[:2])} failed: {r.stderr.strip()[:300]}')
    return r


def leak_check(root):
    r = subprocess.run(['bash', 'scripts/leak-sweep.sh', str(root)], cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        raise Stop(f'leak sweep exit {r.returncode}: nothing committed. {r.stdout.strip()[-400:]}', 'error_leak')


def lane2_refusal(paths):
    hits = [p for p in paths if re.search(LANE2, p, re.I)]
    if hits:
        raise Stop(f'Lane 2 paths refused on main: {", ".join(hits)}', 'error_lane2')


def scope_check(root, rev='HEAD'):
    r = subprocess.run([sys.executable, '-I', 'scripts/routine_scope_guard.py', rev], cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        git(root, 'reset', '-q', '--soft', 'HEAD~1')
        git(root, 'reset', '-q')
        raise Stop(f'routine scope: {r.stdout.strip()[:400]}', 'error_scope')


def open_pr(root, branch, title):
    return subprocess.run(['gh', 'pr', 'create', '--head', branch, '--base', 'main', '--title', title,
                           '--body', f'Lane 2 from {title} (reasoning.messages-api). Review with /review-lane2.'],
                          cwd=root, capture_output=True, text=True)


def commit_run(run, push=True):
    """Lane 1 to main, Lane 2 to a branch with its PR. The leak sweep first; the scope guard over every commit."""
    root, out = run.root, {'main': None, 'branch': None, 'pr': None}
    paths = sorted(set(run.written))
    if not paths:
        return out
    leak_check(root)
    lane1 = [p for p in paths if not re.search(LANE2, p, re.I)]
    lane2 = [p for p in paths if re.search(LANE2, p, re.I)]
    check_hook(root)                              # again at commit time: nothing in the run may have removed the wall
    if git(root, 'rev-parse', '--abbrev-ref', 'HEAD').stdout.strip() != 'main':
        raise Stop('commit_run commits Lane 1 to main: the clone is not on main')
    if git(root, 'diff', '--cached', '--name-only').stdout.strip():
        raise Stop('the index already holds staged changes: commit_run commits only what this run wrote')
    subject = f'{run.letter}-{run.date}: run {run.id} (reasoning.messages-api)'
    try:
        if lane1:
            lane2_refusal(lane1)
            git(root, 'add', '--', *lane1)
            lane2_refusal(git(root, 'diff', '--cached', '--name-only').stdout.split())
            git(root, 'commit', '-q', '-m', subject + ' Lane 1')
            scope_check(root)
            out['main'] = git(root, 'rev-parse', 'HEAD').stdout.strip()
        if lane2:
            branch = f'{run.letter.lower()}-{run.date}-{run.id.lower()}-lane2'
            git(root, 'checkout', '-q', '-b', branch)
            git(root, 'add', '--', *lane2)
            git(root, 'commit', '-q', '-m', subject + ' Lane 2')
            scope_check(root)
            out['branch'] = branch
    finally:
        git(root, 'reset', '-q', check=False)              # never leave a staged file behind
        git(root, 'checkout', '-q', 'main', check=False)
    if push:
        if out['main']:
            r = git(root, 'push', '-q', 'origin', 'main', check=False)
            if r.returncode:
                raise Stop(f'push of main refused (the pre-push wall): {r.stderr.strip()[-400:]}', 'error_push')
        if out['branch']:
            r = git(root, 'push', '-q', '-u', 'origin', out['branch'], check=False)
            if r.returncode:
                raise Stop(f'push of {out["branch"]} refused: {r.stderr.strip()[-400:]}', 'error_push')
            pr = open_pr(root, out['branch'], subject)
            if pr.returncode:
                git(root, 'push', '-q', 'origin', '--delete', out['branch'], check=False)   # no pushed branch without a PR
                raise Stop(f'no PR opened for {out["branch"]}, so the branch was deleted from origin: {pr.stderr.strip()[:300]}',
                           'error_orphan')
            out['pr'] = pr.stdout.strip()
    return out


# ------------------------------------------------------------------------------------------------ the whole run
def start(root, letter, cap, model=None, date=None, transport=None, web=None):
    """Every refusal before any request. Returns (run, model, prompt, max_turns, ledger-row) or raises Refused."""
    root = Path(root)
    check_child()
    env, caps = environment(root)
    if env.get('engine_auth', 'api-key') != 'api-key':
        raise Refused(f'OPERATOR.md engine_auth is {env.get("engine_auth")!r}: this runner bills an API key only')
    cap = check_caps(caps, cap)
    date = date or datetime.date.today().isoformat()
    today = datetime.date.fromisoformat(date)
    ledger = root / caps['ledger']
    check_month(ledger, cap, float(caps['month_usd']), date[:7])
    if not env.get('api_key_from'):
        raise Refused('OPERATOR.md has no api_key_from: keychain:<item> | env:<NAME>')
    d, r = routine(root, letter)
    model = model or r.get('model') or d.get('model')
    check_model(root, model)
    price = load_prices(root, model, today)
    check_hook(root)
    key = read_key(env['api_key_from'])
    forget_key(env['api_key_from'])
    transport = transport(key) if transport else HttpTransport(key)
    del key
    run = Run(root, letter, date, cap, price, r.get('max_tokens') or d.get('max_tokens') or DEFAULT_MAX_TOKENS,
              transport, web or http_get)
    row = {'run_id': run.id, 'engine': MODULE_ID, 'routine': letter, 'started': now_iso() if now_iso()[:10] == date else f'{date}T00:00:00Z',
           'model': model, 'cap_usd': cap, 'total_cost_usd': None, 'subtype': 'running'}
    return run, model, prompt_for(d, r), r.get('max_turns') or d.get('max_turns') or DEFAULT_MAX_TURNS, Ledger(ledger, row)


def main_run(root, letter, cap, model=None, date=None, push=True, transport=None, web=None, out=print):
    try:
        run, model, prompt, turns, ledger = start(root, letter, cap, model, date, transport, web)
    except Refused as e:
        out(f'REFUSED (nothing sent): {e}')
        return 2, None
    subtype, reasons = 'success', []
    try:
        subtype = loop(run, model, prompt, turns)
        finish(run)
    except Stop as e:
        subtype, reasons = e.subtype, [str(e)]
    except BaseException as e:
        subtype, reasons = 'error_during_execution', [f'{type(e).__name__}: {e}']
        ledger.close(run.spent, subtype)
        raise
    if subtype == 'success':
        reasons = audits(run)
        if reasons:
            subtype = 'error_audit'
    ledger.close(run.spent, subtype)
    if reasons:
        mark_incomplete(run, reasons)
        # a failed run commits only its report, as Lane 1 evidence of the failure: no ledger file, no decision PR
        run.written = [p for p in run.written if re.fullmatch(r'TESTS/RUN_[^/]*\.md', p)]
    try:
        res = commit_run(run, push)
    except Stop as e:
        reasons.append(str(e))
        subtype = subtype if subtype != 'success' else e.subtype
        res = None
    run.log({'t': now_iso(), 'type': 'result', 'subtype': subtype, 'requests': run.requests,
             'total_cost_usd': round(run.spent, 6), 'reasons': reasons, 'commit': res})
    out(f'{run.id}: {subtype}, {run.requests} request(s), {run.spent:.4f} USD booked to the ledger'
        + ''.join(f'\n  NEEDS A HUMAN: {r}' for r in reasons))
    return (0 if subtype == 'success' and not reasons else 1), run


def main(argv):
    if argv[:1] == ['--selftest']:
        sys.path.insert(0, str(MODULE / 'conformance'))
        import kit
        return kit.main(argv[1:])
    args = {'--root': str(TEMPLATE), '--routine': None, '--cap-usd': None, '--model': None, '--date': None}
    push, i = True, 0
    while i < len(argv):
        a = argv[i]
        if a == '--no-push':
            push = False
        elif a in args and i + 1 < len(argv):
            args[a] = argv[i + 1]
            i += 1
        else:
            print(__doc__)
            return 2
        i += 1
    if not args['--routine']:
        print(__doc__)
        return 2
    cap = float(args['--cap-usd']) if args['--cap-usd'] else None
    return main_run(args['--root'], args['--routine'], cap, args['--model'], args['--date'], push)[0]


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
