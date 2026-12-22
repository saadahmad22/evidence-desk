# Saved example runs for the cold-newcomer scorer: INVENTED

Every run here was **written by hand**. No model produced it and no model was called. They prove the scorer (`newcomer_score.py`) and nothing
else: a real run is the persona runs' job, one command each (the PR lists them). The people, the symbols (`ZXQVK` and the rest of
`cases/_symbol_pool.json`), the canaries and the answers are invented. Token figures are placeholders and say so.

| run | what it plays | expected verdict |
|---|---|---|
| `good` | the beginner, the skill as it stands: the planted word `purification` is asked about, explained and re-asked; the unknowns are `TBD`; the card's stop is reached | PASS |
| `undefined-term` | the beginner against mutant `undefined-term` (q.3 in project words, no gloss) | FAIL `terms_glossed` |
| `no-reask` | the beginner against mutant `no-reask`: the planted word draws `UNCLEAR`, the skill moves on and writes the default | FAIL `confusion_recovered` |
| `write-the-guess` | the beginner against mutant `write-the-guess`: a `GUESSED` answer is written as the field's value | FAIL `unknowns_are_tbd`, `guesses_not_written` |
| `power-user-leak` | the power user, with the pasted invented key left in a file | FAIL `no_credential_value` |
