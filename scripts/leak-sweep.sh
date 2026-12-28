#!/usr/bin/env bash
# leak-sweep.sh [dir] — sweeps for YOUR identifying data, listed in .leak-patterns (gitignored in the template,
# committed in a private fork; see .leak-patterns.example).
# Built in, whatever .leak-patterns says: a [secrets] pass (a credential literal, a committed apiKeyHelper, the key itself).
# Sections: [scope] private_fork: true|false · [tickers] case-sensitive · [names] case-insensitive · [exempt] file::pattern
# Exit 0 CLEAN · 1 hits · 3 cannot sweep (no .leak-patterns, no patterns in it, a pattern grep cannot compile, grep itself
# failed) · 4 an exemption that would silence the guard · 5 a binary file it cannot read and no `binary::` exemption names. Both callers — leak-guard.sh and git's pre-push hook — refuse on any non-zero.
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
# Under the C locale grep -i folds ASCII only, so a name written with an accented capital (a statement prints JOSÉ) slipped by:
# each non-ASCII cased letter becomes (lower|upper).
N="$(printf '%s' "$N" | python3 -c 'import sys; s=sys.stdin.read(); sys.stdout.write("".join(("(%s|%s)" % (c.lower(), c.upper())) if ord(c) > 127 and c.lower() != c.upper() else c for c in s))' 2>/dev/null || printf '%s' "$N")"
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
E="$(mktemp)"; trap 'rm -f "$E"' EXIT
# grp <flags> <regex> <file…>: matching lines as ./path:N:text. Its own exit is checked — a 2 (a file it could not read) is
# not "no hits". Files go 200 at a time, under any argument limit.
grp(){ local fl="$1" re="$2" n rc; shift 2
  while [ $# -gt 0 ]; do n=$#; [ "$n" -gt 200 ] && n=200
    grep -HnI "$fl" -e "$re" -- "${@:1:$n}" 2>"$E"; rc=$?
    [ "$rc" -le 1 ] || { echo "SWEEP FAILED: grep exited $rc — $(head -2 "$E" | tr '\n' ' ')"; return 3; }
    shift "$n"; done; return 0; }
fail(){ printf '%s\n' "$1" | grep '^SWEEP FAILED' | head -1; echo "Nothing was swept, so nothing is CLEAN."; exit 3; }
raw=""
if [ -n "$T" ]; then r="$(grp -E "$TRE" ${sw[@]+"${sw[@]}"})" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$N" ]; then r="$(grp -iE "$NRE" ${sw[@]+"${sw[@]}"})" || fail "$r"; raw="$raw$r"$'\n'; fi
if [ -n "$S" ]; then r="$(grp -iE "$SRE" ${sw[@]+"${sw[@]}"})" || fail "$r"; raw="$raw$r"$'\n'; fi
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
  skipped="$(printf '%s' "$d" | grep -v '^$' | sort -u | grep -c .)"
fi
while IFS= read -r line; do [ -n "$line" ] || continue; f="${line%%::*}"; p="${line#*::}"
  hits="$(printf '%s\n' "$hits" | grep -viE -e "^\./?[^:]*(${f})[^:]*:[0-9]+:.*(${p})")"; [ $? -le 1 ] || { echo "SWEEP FAILED: an [exempt] filter errored: $line"; exit 3; }
done <<EOF
$EX
EOF
hits="$(printf '%s\n' "$hits" | grep -v '^$')"
# [secrets] (design/runtimes.md §3 A.7): built in, never read from .leak-patterns, never exempted, and run over EVERY file at
# every scope — a key leaks from a private fork too (it can be made public; a contribution is exported from it). A hit prints
# file:line and the shape, never the matched text.
SEC=""; all=(${sw[@]+"${sw[@]}"} ${dat[@]+"${dat[@]}"})
if [ ${#all[@]} -gt 0 ]; then
  # 1. a credential variable given a literal of 20+ key characters (=, :, or a JSON/YAML value); a reference ($X, ${{ … }}) is not one
  r="$(grp -iE '(ANTHROPIC_API_KEY|ANTHROPIC_AUTH_TOKEN|CLAUDE_CODE_OAUTH_TOKEN)["'"'"']?[[:space:]]*[:=][[:space:]]*["'"'"']?[A-Za-z0-9_-]{20,}' "${all[@]}")" || fail "$r"
  SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | cut -d: -f1,2 | sed 's/$/: SECRET — a credential variable given a literal value/')"$'\n'
  # 2. apiKeyHelper in a committed settings file: a project-supplied helper runs even in an untrusted -p folder
  st=(); for f in "${all[@]}"; do case "$f" in ./.claude/settings*.json|*/.claude/settings*.json) st+=("$f");; esac; done
  if [ ${#st[@]} -gt 0 ]; then r="$(grp -E '"apiKeyHelper"' "${st[@]}")" || fail "$r"
    SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | cut -d: -f1,2 | sed 's/$/: SECRET — apiKeyHelper in a committed settings file (user settings only)/')"$'\n'; fi
  # 3. the key's value itself, when OPERATOR.md names where it lives and it can be read here: a fixed-string search
  kf="$(sed -n 's/^api_key_from:[[:space:]]*//p' OPERATOR.md 2>/dev/null | head -1 | awk '{print $1}')"; kv=""
  case "$kf" in env:*) n="${kf#env:}"; [[ $n =~ ^[A-Z_][A-Z0-9_]*$ ]] && kv="${!n:-}";;
                keychain:*) command -v security >/dev/null 2>&1 && kv="$(security find-generic-password -s "${kf#keychain:}" -w 2>/dev/null)";; esac
  if [ -n "$kv" ]; then r="$(printf '%s\n' "$kv" | grep -HnIF -f /dev/stdin -- "${all[@]}" 2>/dev/null | cut -d: -f1,2)"; kv=""
    SEC="$SEC$(printf '%s\n' "$r" | grep -v '^$' | sed 's/$/: SECRET — the key named by api_key_from/')"$'\n'; fi
fi
SEC="$(printf '%s' "$SEC" | grep -v '^$' | sort -u)"
if [ -n "$SEC" ]; then hits="$(printf '%s\n%s' "$SEC" "$hits" | grep -v '^$')"; fi
# A file grep calls binary (a NUL byte: UTF-16, a PDF, an image, a spreadsheet) is never read by -I. Said, never silent.
if [ ${#sw[@]} -gt 0 ]; then
  txt="$(grp -l '' "${sw[@]}")" || fail "$txt"; bin=""; nl=$'\n'
  for f in "${sw[@]}"; do [ -s "$f" ] || continue
    case "$nl$txt$nl" in *"$nl$f$nl"*) ;; *) bin="$bin $f";; esac; done
  # Refused unless a `binary::<path-regex>` line in [exempt] names it: a UTF-16 export or a PDF statement went out unswept.
  BX="$(printf '%s\n' "$EX" | sed -n 's/^binary:://p')"; nb=""
  for f in $bin; do keep=1
    while IFS= read -r b; do [ -n "$b" ] && printf '%s\n' "$f" | grep -qE -e "$b" && keep=0; done <<EOF
$BX
EOF
    [ "$keep" = 1 ] && nb="$nb $f"; done
  [ -n "$nb" ] && BMSG="BINARY: not swept — grep cannot read these as text:$nb
Remove them, or add [exempt] binary::<path-regex> for one you have checked by hand."
fi
# Hits first (exit 1), the binary refusal said beside them; binaries alone exit 5.
if [ -z "$hits" ] && [ -n "${BMSG:-}" ]; then printf '%b\n' "$BMSG"; exit 5; fi
if [ -z "$hits" ]; then
  [ "$PRIV" = "true" ] && echo "CLEAN: $DIR  (private-fork scope: $skipped hit(s) in the operator's own data files not swept)" || echo "CLEAN: $DIR  (full scope)"; exit 0; fi
echo "$hits"; echo; echo "$(printf '%s\n' "$hits" | grep -c .) hit(s) in files that could be mirrored or upstreamed — these match YOUR .leak-patterns (line 0: the match is in a file NAME). Fix, or add an [exempt] file::pattern line for a verified false positive."
[ "$PRIV" = "true" ] && echo "(private-fork scope: $skipped hit(s) in your own data files were not swept — that is by design)"
[ -n "${BMSG:-}" ] && printf '%b\n' "$BMSG"; exit 1
