---
name: leak-sweep
description: Sweep the tree (or a re-cloned remote copy) for the operator's own identifying data before anything is pushed or shared — using their .leak-patterns file — and read the hits rather than counting them. Use before any push to a repo that is or may become public, before sending a file out, and when the push guard blocks. Run as `/leak-sweep` or `/leak-sweep <dir>`.
---

# Leak sweep

`scripts/leak-sweep.sh [dir]` reads `.leak-patterns` (gitignored; `/onboard` writes it): `[tickers]`
case-sensitive — and, for tickers of 4+ characters, also as a whole segment of an identifier in any case (`entry_abcd`) —
`[names]` case-insensitive, `[exempt] file::pattern` for verified false positives. **The push
guard runs this and fails closed without the file.**

1. Run it. **Read every hit**; expected false positives get an `[exempt]` line, never a blanket ignore.
2. **Prose checks grep cannot do:** every paragraph describing "the reference book / portfolio" — would the
   facts *combined* let a reader reconstruct a position? Structure is fine; statistics are not.
3. **Dates** that are your run dates rather than a document's own provenance. **Git author** is the no-reply
   address. **History** is fresh — a repo with your data in any ancestor commit is unpublishable regardless of
   its tree.
4. For a remote: clone it to a temp dir, sweep **that**, delete it.
5. Anything real: fix, re-run, and add the *shape* of the leak here so the next sweep looks for it.

## Shapes that have leaked before
A lowercase field name (`entry_<ticker>`) a case-sensitive sweep missed · "competes for capital with
<holding>" lines · a portfolio's effective-N and factor count stated as context · a broker-availability table
naming the operator's brokers · a personal email as commit author · a section applying the screen to real
positions · **a masked run report — re-identifiable from its events; regenerate, never redact.** · a
"fictional" example built from the real book with only the names swapped (share counts, prices, cost bases,
trigger thresholds, real ratios of real names) — examples use visibly synthetic round numbers instead · a
statistic in an example config copied from the live pattern file · real prices of a real holding kept in a
"live-tested failure" anecdote · an anecdote quoting a real ticket resize or a real look-through percentage ·
research that analyses exactly the held fund set, or says "your actual portfolio" / "your standard" /
"your scholar" · a private file layout surviving as a fallback path in a script · a selftest fixture built from a
researched (not held) name's filing with only the figures changed, swept CLEAN because `[tickers]` listed only the holdings:
every name you keep a thesis or a watch line on belongs in `[tickers]`, and a fixture is a made-up sheet, never a real one
re-numbered.
