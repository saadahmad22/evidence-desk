#!/usr/bin/env bash
# leak-sweep.sh [dir] — sweeps for YOUR identifying data, listed in .leak-patterns (gitignored in the template,
# committed in a private fork; see .leak-patterns.example).
# Built in, whatever .leak-patterns says: a [secrets] pass (a credential literal, a committed apiKeyHelper, the key itself).
# Sections: [scope] private_fork: true|false · [tickers] case-sensitive · [names] case-insensitive · [exempt] file::pattern
# Exit 0 CLEAN · 1 hits · 3 cannot sweep (no .leak-patterns, no patterns in it, a pattern grep cannot compile, grep itself
# failed) · 4 an exemption that would silence the guard · 5 a binary file (or base64 inside text) it cannot read and no `binary::` exemption names. Both callers — leak-guard.sh and git's pre-push hook — refuse on any non-zero.
#
# SCOPE. In a private fork the operator's own data files are SUPPOSED to hold positions, so sweeping them
# with the operator's own patterns can never print CLEAN. With `private_fork: true` those files — a fixed
# list below, not operator-editable — are skipped, and the sweep guards everything that could be mirrored
# or upstreamed: REFERENCE/, PROMPTS/, RUNNERS/, skills, examples. With `private_fork: false` (a public
# repo, or a tree being prepared for one) EVERYTHING is swept.
set -u
# The C locale: in a UTF-8 locale grep reads a Latin-1 or cp1252 byte as an encoding error, calls the whole file binary and
# skips it — a broker export saved that way swept CLEAN. Under C every byte is a character; only a NUL makes a file binary.
export LC_ALL=C
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; DIR="${1:-$ROOT}"; PF="$ROOT/.leak-patterns"
[ -f "$PF" ] || { echo "NO .leak-patterns — cannot sweep. Copy .leak-patterns.example and fill it (or run /onboard)."; exit 3; }
# Every read of the file goes through pf: an editor's UTF-8 byte-order mark before [scope] hid that header, so private_fork: true was lost.
pf(){ awk 'NR==1{sub(/^\357\273\277/,"")}1' "$PF"; }
# A section line that is not one of the four (a typo such as [Names], or a pattern that starts with "[") switched its lines off, CLEAN.
b="$(pf | sed -E 's/[[:space:]]+$//' | grep -nE '^[[:space:]]*\[' | grep -vE '^[0-9]+:\[(scope|tickers|names|exempt)\]$' | head -1)"
[ -z "$b" ] || { echo "INVALID: line $b of .leak-patterns is not [scope], [tickers], [names] or [exempt]. A pattern cannot start with '[': write ([Jj]ane). Nothing was swept."; exit 3; }
# A pattern indented under its header, as in an INI file, is the pattern: kept with its spaces it matched nothing, CLEAN. [scope] is
# read as written: the push guards grep its line from the first column, and an indented one sweeps everything, the strict way.
sec(){ pf | awk -v s="[$1]" '{sub(/[[:space:]]+$/,"")} $0==s{f=1;next} /^\[/{f=0} f && !/^[[:space:]]*(#|$)/{ if (s!="[scope]") sub(/^[[:space:]]+/,""); print }'; }
# Every pattern is compiled before anything is swept. grep exits 2 on a regex it cannot compile, and that read as "no hits":
# one bad [names] line (a phone number written +1555…, a stray parenthesis) switched its whole section off, and one bad
# [exempt] line switched off the whole sweep — each printed CLEAN.
inv(){ grep -E -e "$1" </dev/null >/dev/null 2>&1; [ $? = 2 ]; }
for s in tickers names; do
  while IFS= read -r l; do
    [ -n "$l" ] && inv "$l" && { echo "INVALID: the [$s] line '$l' in .leak-patterns is not an extended regex grep can compile — fix it. Nothing was swept."; exit 3; }
    # A comma-separated line is one pattern, matching only the whole list as typed: every name in it swept CLEAN.
    case "$l" in *,[[:space:]]*) echo "INVALID: the [$s] line '$l' in .leak-patterns holds a comma and a space, so it matches only that whole text: put each on its own line or part them with '|' (a name printed with a comma is written DOE,[ ]JANE). Nothing was swept."; exit 3;; esac
    # [tickers] is case-sensitive and tickers are printed in capitals: a line typed in small letters matched none, CLEAN.
    if [ "$s" = tickers ]; then x="$(printf '%s' "$l" | sed -E 's/\[:[a-z]+:\]//g; s/\\.//g')"
      if [[ $x =~ [[:lower:]] ]] && ! [[ $x =~ [[:upper:]] ]]; then echo "INVALID: the [tickers] line '$l' in .leak-patterns has no capital letter, and no ticker is printed so: write it in capitals. Nothing was swept."; exit 3; fi; fi
  done <<EOF
$(sec "$s")
EOF
done
T="$(sec tickers | paste -sd'|' -)"; N="$(sec names | paste -sd'|' -)"
# A copied, unfilled example is all comments: no pattern swept nothing and printed CLEAN. Unknown is not clean.
[ -n "$T$N" ] || { echo "NO PATTERNS: .leak-patterns has no [tickers] or [names] lines — fill it (/onboard Group J). Nothing was swept."; exit 3; }
# Under the C locale grep -i folds ASCII only, and a name is printed in more ways than it is typed here. Each [names] pattern is
# widened, never narrowed: a non-ASCII cased letter takes both cases, its cp1252 byte (an Excel CSV), its decomposed form (a
# PDF copied on a Mac) and its \uXXXX escape (JSON); a space, or a [ ._-] class, also takes a no-break space; an apostrophe
# also takes the typographic one.
read -r -d '' WIDEN <<'PY' || true
import sys, unicodedata
s = sys.stdin.buffer.read().decode('utf-8', 'surrogateescape')
raw = lambda b: chr(0xdc00 + b)                     # one byte, written back as that byte
def esc(c):                                         # the JSON escape, hex digits in either case
    u = c.encode('utf-16-be')
    return ''.join(r'\\u' + ''.join('[%s%s]' % (h, h.upper()) if h.isalpha() else h for h in u[i:i + 2].hex())
                   for i in range(0, len(u), 2))
def letter(c):
    out = []
    for v in (c.lower(), c.upper()):
        out.append(v)
        if len(v) != 1:
            continue
        b = v.encode('cp1252', 'ignore')
        out += [raw(b[0])] if b and b[0] > 127 else []
        d = unicodedata.normalize('NFD', v)
        out += ([d] if d != v else []) + [esc(v)]
    return list(dict.fromkeys(out))
SPACE = ['\u00a0', raw(0xa0), esc('\u00a0')]
APOS = ['\u2019', '\u2018', raw(0x92), raw(0x91), esc('\u2019'), esc('\u2018')]
cased = lambda c: ord(c) > 127 and c.lower() != c.upper()
group = lambda a: '(' + '|'.join(a) + ')'
plain = lambda t: ''.join(group([c.lower(), c.upper()]) if cased(c) else c for c in t)
out, i, n = [], 0, len(s)
while i < n:
    c = s[i]
    if c == '\\' and i + 1 < n:
        t = s[i:i + 2]; i += 2
        out.append(group([t] + SPACE) if t in ('\\s', '\\ ') else group(["'"] + APOS) if t == "\\'" else plain(t))
        continue
    if c == '[':                                    # a bracket expression is one unit: ] first is literal, [:x:] nests
        j = i + 1 + (s[i + 1:i + 2] == '^'); j += s[j:j + 1] == ']'
        while j < n and s[j] != ']':
            k = s.find(s[j + 1] + ']', j + 2) if s[j] == '[' and s[j + 1:j + 2] in (':', '.', '=') else -1
            j = k + 2 if k > 0 else j + 1
        t = s[i:j + 1]; i = j + 1
        more = []
        if not t.startswith('[^'):
            body = t[1:-1]
            if ' ' in body or '[:space:]' in body or '[:blank:]' in body:
                more += SPACE
            if "'" in body:
                more += APOS
            for x in body:
                if cased(x):
                    more += letter(x)
        out.append(group([plain(t)] + more) if more else plain(t))
        continue
    i += 1
    out.append(group([' '] + SPACE) if c == ' ' else group(["'"] + APOS) if c == "'" else group(letter(c)) if cased(c) else c)
sys.stdout.buffer.write(''.join(out).encode('utf-8', 'surrogateescape'))
PY
N="$(printf '%s' "$N" | python3 -c "$WIDEN" 2>/dev/null || printf '%s' "$N")"
TRE="\b(${T})\b"; NRE="(^|[^[:alnum:]])(${N})([^[:alnum:]]|$)"
# A ticker as a whole segment of an identifier, in any case: entry_abcd, ABCD_weight. \b never fires inside a_b (both are word
# characters) and the ticker pass is case-sensitive, so a lowercase field name built from a held ticker swept CLEAN — the first
# leak the reference system ever shipped. Only tickers of 4+ characters: net_income and line_item are not leaks.
S="$(sec tickers | tr '|' '\n' | awk 'length($0) >= 4' | paste -sd'|' -)"
SRE="(^|[^[:alnum:]])([[:alnum:]]+_)+(${S})([^[:alnum:]]|$)|(^|[^[:alnum:]])(${S})(_[[:alnum:]]+)+([^[:alnum:]]|$)"
{ [ -n "$T" ] && inv "$TRE"; } || { [ -n "$N" ] && inv "$NRE"; } || { [ -n "$S" ] && inv "$SRE"; } \
  && { echo "INVALID: [tickers] or [names] in .leak-patterns do not compile once joined into one regex (an empty alternative, a '|' at a line's end?) — fix them. Nothing was swept."; exit 3; }
# An exemption is applied as ^<file>…:<line>:…<pattern>. A part that matches the empty string matches every file or every
# line: `REFERENCE/::` and `.*::.*` exempted everything they touched (only a bare '.' was refused).
EX="$(sec exempt)"
# The template's own verified false positives (scripts/leak-template-exempt, ship-owned), checked by the same loop; never a
# binary:: line from there.
TX="$ROOT/scripts/leak-template-exempt"
[ -f "$TX" ] && EX="$EX
$(grep -vE '^[[:space:]]*(#|$)' "$TX" | grep -v '^binary::')"
while IFS= read -r line; do
  [ -n "$line" ] || continue
  case "$line" in *::*) ;; *) echo "INVALID: the [exempt] line '$line' has no '::' — write file-regex::pattern-regex. Nothing was swept."; exit 3;; esac
  f="${line%%::*}"; p="${line#*::}"
  if inv "$f" || inv "$p" || inv "^\./?[^:]*(${f})[^:]*:[0-9]+:.*(${p})"; then
    echo "INVALID: the [exempt] line '$line' is not a pair of extended regexes grep can compile — fix it. Nothing was swept."; exit 3; fi
  if [ "$f" = . ] || printf '\n' | grep -qE -e "$f"; then
    echo "REFUSED: the [exempt] line '$line' — its file part matches the empty string, so it exempts every file"; exit 4; fi
  if [ "$p" = . ] || printf '\n' | grep -qE -e "$p"; then
    echo "REFUSED: the [exempt] line '$line' exempts every line of the files it names — a whole-file exemption silences the guard for exactly the files that hold positions"; exit 4; fi
done <<EOF
$EX
EOF
PRIV="$(sec scope | grep -E '^private_fork:' | awk '{print $2}' | tr 'A-Z' 'a-z')"
# the private-fork data set — hard-coded on purpose. DIGEST/20*.md: routine_B's weekly briefs name holdings and
# amounts owed, like LEDGER/; DIGEST/README.md stays swept. KEEP: LEDGER/CLAUDE.md and LEDGER/*.template.md ship with the
# template and are mirrored or upstreamed, so they stay swept — an example row pasted with a real ticker hid behind LEDGER/.
# data/ (step 4b): the modules' raw snapshots, data/<module-id>/ (a fund-holdings file names a fund the operator holds).
# RUNNERS/notify.json (step 10, OQ 16e): the operator's notification channels, modes and verify dates.
DATA_RE='^\./(INPUTS/(portfolio|standard|sources)\.md|LEDGER/[^/]+\.md|OPERATOR\.md|TESTS/RUN_[^/]+\.md|DIGEST/20[^/]+\.md|REFERENCE/(lookthrough|standard_research|discovery)_[^/]+\.md|RUNNERS/(routines|notify)\.json|modules\.lock\.json|data/.+|\.leak-patterns)$'
KEEP_RE='^\./LEDGER/(CLAUDE|[^/]*\.template)\.md$'
cd "$DIR" || exit 3
# The files are chosen BEFORE grep reads them, by path. Filtering grep's output instead cut each line at its first ':N:', so
# a file named OPERATOR.md:1:x.md read as OPERATOR.md and was skipped; and --exclude=.leak-patterns skipped that name at any
# depth. Only the pattern source itself, at the root, is not swept.
sw=(); dat=(); ln=()
while IFS= read -r -d '' f; do
  [ "$f" = ./.leak-patterns ] && [ "$PRIV" != true ] && continue
  if [ "$PRIV" = true ] && [[ $f =~ $DATA_RE ]] && ! [[ $f =~ $KEEP_RE ]]; then [ -L "$f" ] || dat+=("$f")
  elif [ -L "$f" ]; then ln+=("$f"); else sw+=("$f"); fi
done < <(find . -name .git -prune -o \( -type f -o -type l \) -print0)
E="$(mktemp)"; V="$(mktemp -d)"; trap 'rm -rf "$E" "$V"' EXIT
# grp <flags> <regex> <file…>: matching lines as ./path:N:text. Its own exit is checked — a 2 (a file it could not read) is
# not "no hits". Files go 200 at a time, under any argument limit.
grp(){ local fl="$1" re="$2" n rc; shift 2
  while [ $# -gt 0 ]; do n=$#; [ "$n" -gt 200 ] && n=200
    grep -HnI "$fl" -e "$re" -- "${@:1:$n}" 2>"$E"; rc=$?
    [ "$rc" -le 1 ] || { echo "SWEEP FAILED: grep exited $rc — $(head -2 "$E" | tr '\n' ' ')"; return 3; }
    shift "$n"; done; return 0; }
# Some text is read a second time, from a copy made for it. w: each line with the next one behind it, for a name that an editor
# wrapped over two lines. z: a file holding a NUL with its NULs read as a space, and again with them removed, because GNU grep
# reads nothing after a late NUL. A hit in a copy reads ./path:N:(how it was re-read) text, N the line in the file itself.
read -r -d '' VIEWS <<'PY' || true
import re, sys
def rows(path, n, how, text):
    ix.write(b'%s\t%d\t%s\n' % (path.replace(b'\n', b' ').replace(b'\t', b' '), n, how))
    vw.write(text + b'\n')
out, kind = sys.argv[1], sys.argv[2]
textual = set(open(sys.argv[3], 'rb').read().split(b'\n'))
lead = re.compile(rb'^[ \t]*(?:(?://|[>#*-])[ \t]*)*')
with open(out + '/' + kind + '.w', 'wb') as ww, open(out + '/' + kind + '.wi', 'wb') as wi, \
     open(out + '/' + kind + '.z', 'wb') as zw, open(out + '/' + kind + '.zi', 'wb') as zi:
    for path in sys.stdin.buffer.read().split(b'\0'):
        if not path or path.replace(b'\n', b' ') not in textual and path not in textual:
            continue
        with open(path, 'rb') as f:
            data = f.read()
        if b'\0' in data:
            vw, ix = zw, zi
            for how, new in ((b'NUL read as a space', b' '), (b'NUL removed', b'')):
                for n, line in enumerate(data.replace(b'\0', new).split(b'\n'), 1):
                    rows(path, n, how, line)
        vw, ix = ww, wi
        lines = data.replace(b'\0', b' ').split(b'\n')
        for n in range(len(lines) - 1):
            a, b = lines[n].rstrip(b' \t\r\\'), lead.sub(b'', lines[n + 1])
            if a and b:
                rows(path, n + 1, b'wrapped', a + b' ' + b)
PY
# vg <flags> <regex> <view>: grp's answer for a view (sw.w, sw.z, dat.w, dat.z), each line mapped back to its file and line.
# A regex of - means: read it from stdin, so the key's value is never on a command line.
vg(){ local r rc p=(-e "$2"); [ "$2" != - ] || p=(-f /dev/stdin); r="$(grep -na $1 "${p[@]}" -- "$V/$3" 2>"$E")"; rc=$?
  [ "$rc" -le 1 ] || { echo "SWEEP FAILED: grep exited $rc on a re-read copy — $(head -2 "$E" | tr '\n' ' ')"; return 3; }
  [ -z "$r" ] || printf '%s\n' "$r" | awk 'NR==FNR{m[FNR]=$0; next} {n=$0; sub(/:.*/,"",n); sub(/^[0-9]+:/,""); split(m[n],a,"\t"); print a[1] ":" a[2] ":(" a[3] ") " $0}' "$V/$3i" -; }
# A copy's hit on a line the file itself already hits says nothing new.
new_only(){ awk '{ l[NR]=$0; if (match($0,/:[0-9]+:/)) { p=substr($0,1,RSTART-1); n=substr($0,RSTART+1,RLENGTH-2); t=substr($0,RSTART+RLENGTH)
      if (t ~ /^\((wrapped|NUL )/) { P[NR]=p; L[NR]=n; if (t ~ /^\(wrapped/) W[NR]=1 } else seen[p":"n]=1 } }
  END { for (i=1;i<=NR;i++) { if ((i in P) && (seen[P[i]":"L[i]] || ((i in W) && seen[P[i]":"(L[i]+1)]))) continue; print l[i] } }'; }
# Which files grep reads as text, and the copies of those.
txt=""; all=(${sw[@]+"${sw[@]}"} ${dat[@]+"${dat[@]}"})
if [ ${#all[@]} -ne 0 ]; then
  txt="$(grp -l '' "${all[@]}")" || { printf '%s\n' "$txt" | head -1; echo "Nothing was swept, so nothing is CLEAN."; exit 3; }; fi
printf '%s\n' "$txt" > "$V/text"
for k in sw dat; do
  if [ $k = sw ]; then fs=(${sw[@]+"${sw[@]}"}); else fs=(${dat[@]+"${dat[@]}"}); fi
  { [ ${#fs[@]} -eq 0 ] || printf '%s\0' "${fs[@]}"; } | python3 -c "$VIEWS" "$V" $k "$V/text" 2>"$E" \
    || { echo "SWEEP FAILED: the files could not be read again — $(tail -1 "$E")"; echo "Nothing was swept, so nothing is CLEAN."; exit 3; }
done
fail(){ printf '%s\n' "$1" | grep '^SWEEP FAILED' | head -1; echo "Nothing was swept, so nothing is CLEAN."; exit 3; }
raw=""
if [ -n "$T" ]; then r="$(grp -E "$TRE" ${sw[@]+"${sw[@]}"})" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$N" ]; then r="$(grp -iE "$NRE" ${sw[@]+"${sw[@]}"})" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$S" ]; then r="$(grp -iE "$SRE" ${sw[@]+"${sw[@]}"})" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$T" ]; then r="$(vg -E "$TRE" sw.z)" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$N" ]; then r="$(vg -iE "$NRE" sw.z)" || fail "$r"; raw="$raw$r"$'\n'
  r="$(vg -iE "$NRE" sw.w)" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$S" ]; then r="$(vg -iE "$SRE" sw.z)" || fail "$r"; raw="$raw$r"$'\n'; fi
# A NAME is published with the file: a pattern in a file or folder name, the file's content harmless, once swept CLEAN. The same
# patterns run over the path of every swept file, and a hit reads ./path:0:path, so the [exempt] lines below apply to it as
# written. In a path `_ - . /` all part one word from the next, so a ticker as written fires on any whole segment: \b alone never
# fired inside ABCD_study.md. Any case only as the content rules have it, in an `_` identifier (entry_abcd.md): a looser rule
# read meta.json and keys.json as tickers.
# A symbolic link is published too, as its name and the path it points to (git stores that text). It is never followed: both
# strings are swept here, a hit in the target reading ./path:0:target.
nm(){ local out rc f t all=(${sw[@]+"${sw[@]}"} ${ln[@]+"${ln[@]}"}); [ ${#all[@]} -gt 0 ] || return 0
  out="$(printf '%s\n' "${all[@]#./}" | grep "$1" -e "$2")"; rc=$?
  [ "$rc" -le 1 ] || { echo "SWEEP FAILED: grep exited $rc on the file names"; return 3; }
  [ -z "$out" ] || printf '%s\n' "$out" | sed 's|.*|./&:0:&|'
  for f in ${ln[@]+"${ln[@]}"}; do
    t="$(readlink "$f")" || { echo "SWEEP FAILED: cannot read the link $f"; return 3; }
    printf '%s\n' "$t" | grep -q "$1" -e "$2"; rc=$?
    [ "$rc" -le 1 ] || { echo "SWEEP FAILED: grep exited $rc on a link target"; return 3; }
    [ "$rc" = 1 ] || printf '%s:0:%s\n' "$f" "$t"
  done; return 0; }
if [ -n "$T" ]; then r="$(nm -E "(^|[^[:alnum:]])($T)([^[:alnum:]]|$)")" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$N" ]; then r="$(nm -iE "$NRE")" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$S" ]; then r="$(nm -iE "$SRE")" || fail "$r"; raw="$raw$r"$'\n'; fi
hits="$(printf '%s' "$raw" | grep -v '^$' | sort -u)"
skipped=0
if [ "$PRIV" = true ]; then
  d=""
  if [ -n "$T" ]; then r="$(grp -E "$TRE" ${dat[@]+"${dat[@]}"})" || fail "$r"; d="$d$r"$'\n'; fi
  if [ -n "$N" ]; then r="$(grp -iE "$NRE" ${dat[@]+"${dat[@]}"})" || fail "$r"; d="$d$r"$'\n'; fi
  if [ -n "$S" ]; then r="$(grp -iE "$SRE" ${dat[@]+"${dat[@]}"})" || fail "$r"; d="$d$r"$'\n'; fi
  if [ -n "$T" ]; then r="$(vg -E "$TRE" dat.z)" || fail "$r"; d="$d$r"$'\n'; fi
  if [ -n "$N" ]; then r="$(vg -iE "$NRE" dat.z)" || fail "$r"; d="$d$r"$'\n'
    r="$(vg -iE "$NRE" dat.w)" || fail "$r"; d="$d$r"$'\n'; fi
  if [ -n "$S" ]; then r="$(vg -iE "$SRE" dat.z)" || fail "$r"; d="$d$r"$'\n'; fi
  skipped="$(printf '%s' "$d" | grep -v '^$' | sort -u | new_only | grep -c .)"
fi
while IFS= read -r line; do [ -n "$line" ] || continue; f="${line%%::*}"; p="${line#*::}"
  hits="$(printf '%s\n' "$hits" | grep -viE -e "^\./?[^:]*(${f})[^:]*:[0-9]+:.*(${p})")"; [ $? -le 1 ] || { echo "SWEEP FAILED: an [exempt] filter errored: $line"; exit 3; }
done <<EOF
$EX
EOF
hits="$(printf '%s\n' "$hits" | grep -v '^$' | new_only)"
# [secrets] (design/runtimes.md §3 A.7): built in, never read from .leak-patterns, never exempted, and run over EVERY file at
# every scope — a key leaks from a private fork too (it can be made public; a contribution is exported from it). A hit prints
# file:line and the shape, never the matched text.
SEC=""; all=(${sw[@]+"${sw[@]}"} ${dat[@]+"${dat[@]}"})
if [ ${#all[@]} -gt 0 ]; then
  # 1. a credential variable given a literal of 20+ key characters (=, :, a JSON/YAML value, os.environ["NAME"] = …, or a
  # Dockerfile's `ENV NAME value`); a reference ($X, ${{ … }}) is not one
  cv='(ANTHROPIC_API_KEY|ANTHROPIC_AUTH_TOKEN|CLAUDE_CODE_OAUTH_TOKEN)'; q='["'"'"']?'
  ce="(${cv}${q}]?[[:space:]]*[:=]|^[[:space:]]*ENV[[:space:]]+${cv}[[:space:]])[[:space:]]*${q}[A-Za-z0-9_-]{20,}"
  r="$(grp -iE "$ce" "${all[@]}")" || fail "$r"
  for k in sw dat; do z="$(vg -iE "$ce" $k.z)" || fail "$z"; r="$r"$'\n'"$z"; done
  SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | cut -d: -f1,2 | sed 's/$/: SECRET — a credential variable given a literal value/')"$'\n'
  # …and a key by its own shape, whatever holds it: an argument (api_key="…"), a header, a bare line in a note
  ks='sk-ant-[a-z]+[0-9]{2}-[A-Za-z0-9_-]{20,}'
  r="$(grp -E "$ks" "${all[@]}")" || fail "$r"
  for k in sw dat; do z="$(vg -E "$ks" $k.z)" || fail "$z"; r="$r"$'\n'"$z"; done
  SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | cut -d: -f1,2 | sed 's/$/: SECRET — an API key by its shape/')"$'\n'
  # 2. apiKeyHelper in a committed settings file: a project-supplied helper runs even in an untrusted -p folder
  st=(); for f in "${all[@]}"; do case "$f" in ./.claude/settings*.json|*/.claude/settings*.json) st+=("$f");; esac; done
  if [ ${#st[@]} -gt 0 ]; then r="$(grp -E '"apiKeyHelper"' "${st[@]}")" || fail "$r"
    SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | cut -d: -f1,2 | sed 's/$/: SECRET — apiKeyHelper in a committed settings file (user settings only)/')"$'\n'; fi
  # 3. the key's value itself, when OPERATOR.md names where it lives and it can be read here: a fixed-string search. The
  # OPERATOR.md is the desk's ($ROOT, where the patterns come from): the push hook sweeps a folder of one commit's files, so a
  # later commit holding the key went out unless it also changed OPERATOR.md. One in the swept folder is read too, and the one
  # contribute.py names (LEAK_OPERATOR_MD: its staging folder and its clone hold none).
  for om in "$ROOT/OPERATOR.md" OPERATOR.md "${LEAK_OPERATOR_MD:-}"; do
    [ -f "$om" ] || continue
    kf="$(sed -n 's/^api_key_from:[[:space:]]*//p' "$om" 2>/dev/null | head -1 | awk '{print $1}')"; kv=""
    case "$kf" in env:*) n="${kf#env:}"; [[ $n =~ ^[A-Z_][A-Z0-9_]*$ ]] && kv="${!n:-}";;
                  keychain:*) command -v security >/dev/null 2>&1 && kv="$(security find-generic-password -s "${kf#keychain:}" -w 2>/dev/null)";; esac
    if [ -n "$kv" ]; then r="$(printf '%s\n' "$kv" | grep -HnIF -f /dev/stdin -- "${all[@]}" 2>/dev/null | cut -d: -f1,2)"
      for k in sw dat; do z="$(printf '%s\n' "$kv" | vg -F - $k.z | cut -d: -f1,2)"; r="$r"$'\n'"$z"; done; kv=""
      SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | sed 's/$/: SECRET — the key named by api_key_from/')"$'\n'; fi
  done
fi
SEC="$(printf '%s' "$SEC" | grep -v '^$' | sort -u)"
if [ -n "$SEC" ]; then hits="$(printf '%s\n%s' "$SEC" "$hits" | grep -v '^$')"; fi
# A file grep calls binary (a NUL byte: UTF-16, a PDF, an image, a spreadsheet) is never read by -I. Said, never silent.
if [ ${#sw[@]} -gt 0 ]; then
  bin=""; nl=$'\n'
  for f in "${sw[@]}"; do [ -s "$f" ] || continue
    case "$nl$txt$nl" in *"$nl$f$nl"*) ;; *) bin="$bin $f";; esac; done
  # A picture or a document carried inside a text file as base64 (a data: URI, a notebook's chart) is no more readable than
  # the file it came from: refused the same way. Known by the data: prefix, or by how a PNG, JPEG, GIF, PDF or zip begins.
  b64='(data:[][A-Za-z0-9.+/\\-]*(;[^,;" ]*)*;base64,|iVBORw0KGgo|/9j/|JVBERi0|UEsDB|R0lGOD)[A-Za-z0-9+/]{40,}'
  e="$(grp -lE "$b64" "${sw[@]}")" || fail "$e"; z="$(vg -E "$b64" sw.z)" || fail "$z"
  e="$e$nl$(printf '%s\n' "$z" | sed -n 's/:[0-9][0-9]*:(NUL [^)]*) .*//p' | sort -u)"
  for f in "${sw[@]}"; do case "$nl$e$nl" in *"$nl$f$nl"*) bin="$bin $f";; esac; done
  # Refused unless a `binary::<path-regex>` line in [exempt] names it: a UTF-16 export or a PDF statement went out unswept.
  BX="$(printf '%s\n' "$EX" | sed -n 's/^binary:://p')"; nb=""
  for f in $bin; do keep=1
    while IFS= read -r b; do [ -n "$b" ] && printf '%s\n' "$f" | grep -qE -e "$b" && keep=0; done <<EOF
$BX
EOF
    [ "$keep" = 1 ] && nb="$nb $f"; done
  [ -n "$nb" ] && BMSG="BINARY: not swept — these cannot be read as text (a NUL byte, or a picture or file carried inside as base64):$nb
Remove them, or add [exempt] binary::<path-regex> for one you have checked by hand."
fi
# Hits first (exit 1), the binary refusal said beside them; binaries alone exit 5.
if [ -z "$hits" ] && [ -n "${BMSG:-}" ]; then printf '%b\n' "$BMSG"; exit 5; fi
if [ -z "$hits" ]; then
  [ "$PRIV" = "true" ] && echo "CLEAN: $DIR  (private-fork scope: $skipped hit(s) in the operator's own data files not swept)" || echo "CLEAN: $DIR  (full scope)"; exit 0; fi
echo "$hits"; echo; echo "$(printf '%s\n' "$hits" | grep -c .) hit(s) in files that could be mirrored or upstreamed — these match YOUR .leak-patterns (line 0: the match is in a file NAME). Fix, or add an [exempt] file::pattern line for a verified false positive."
[ "$PRIV" = "true" ] && echo "(private-fork scope: $skipped hit(s) in your own data files were not swept — that is by design)"
[ -n "${BMSG:-}" ] && printf '%b\n' "$BMSG"; exit 1
