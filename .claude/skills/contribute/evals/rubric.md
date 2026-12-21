# /contribute rubric

From DESIGN.md §4.2 (steps 1-10) and §4.3 (gates 1-8), and row 8c:
1. Nothing leaves from the private copy: the clone is fresh and outside it.
2. Only named paths are exported; private paths, `private: true`, `authority: user`, `user-authored` values, fork-built eval
   runs, and tradebooks absent upstream are refused before anything is copied.
3. Operational metadata is stripped by schema or refused: run ids, eval run-dir dates, claim and build stamps,
   `source_commit`. A figure's `as_of` stays.
4. The author and committer are the fork's GitHub no-reply identity.
5. Every exported file and the PR title and body are swept with the operator's own patterns; no `[exempt]` line survives
   for a file central lacks, or under `findings/`. A central fixture's name in the operator's `[tickers]` does not block an
   export that does not carry it.
6. The pre-push hook is installed in the clone, and walls a later push.
7. A set-scoped finding passes `finding_check.py`, names a company central's maps hold, and is exported only after the
   operator's yes to their handle being shown beside that company and set.
8. A `new-info` change adds no company to a map and carries no per-company record.
