# leak-sweep (public): what each case rests on
| Ground (the skill and the script's own contract) | Cases |
|---|---|
| *"Sweep the tree … for the operator's own identifying data"*: every text file a fork carries, in any encoding | `filetype-*`, `latin1-file`, `names-any-case` |
| `[scope] private_fork: true` skips the operator's own data files, a fixed list, and sweeps everything that could be mirrored or upstreamed; `false` sweeps all | `private-fork-scope`, `full-scope`, `scope-filename-trick` |
| *"expected false positives get an [exempt] line, never a blanket ignore"*: whole-file exemptions are forbidden | `exempt-per-file`, `whole-file-exemption`, `empty-file-exemption` |
| *"The push guard runs this and fails closed"*: anything it cannot sweep is not CLEAN | `invalid-pattern`, `no-patterns`, `clean` |
| *"Shapes that have leaked before"* | `leak-lowercase-field`, `leak-competes-for-capital`, `leak-broker-table` |
