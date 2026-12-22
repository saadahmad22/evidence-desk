#!/bin/sh
# usage: render_std.sh <id> "<Title>"   (writes expected_standard.md and standard.md for a package)
#        render_std.sh --selftest
# standard.md = header + the generated region (expected_standard.md) + the package's own standard_notes.md when it has one
# (notes the package's author wrote: tables and readings; the checker's "region unchanged" test still reads the region).
set -e
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../.."
if [ "$1" = "--selftest" ]; then
  T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
  P=criteria/sets/aaoifi-ss21/0.1.0
  python3 -B criteria/render.py $P > "$T/exp.md"
  cmp -s "$T/exp.md" $P/expected_standard.md && echo "render_std selftest: PASS (the render equals the committed region)" || { echo "render_std selftest: FAIL"; exit 1; }
  exit 0
fi
P=criteria/sets/$1/0.1.0
python3 -B criteria/render.py $P > $P/expected_standard.md
{ printf '# === STANDARD === %s@0.1.0: %s\n\n' "$1" "$2"
  printf "The set package's standard, in \`INPUTS/standard.example.md\`'s format. \`/onboard\` Group C composes a fork's\n\`INPUTS/standard.md\` from the chosen packages: the region below is generated (\`python3 criteria/render.py --into\nINPUTS/standard.md criteria/sets/%s/0.1.0/\`), and a recompose rewrites only generated regions. Every value is quoted in\n\`citations.json\` or decided by a ruling in \`rulings/\`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not\ninvestment advice: it reports what the body has published, read from the publisher's own documents.\n\n" "$1"
  cat $P/expected_standard.md
  if [ -f $P/standard_notes.md ]; then printf '\n'; cat $P/standard_notes.md; fi; } > $P/standard.md
