---
name: offload-bulk
description: Send many-row, same-cheap-question work — screening a candidate list, classifying rows, looking up one field for dozens of tickers — to a cheaper bulk-LLM platform via a browser session, using the KIT + numbered-batches + one-JSON-reply pattern, instead of spending agent subagents on it. Use for anything that is many rows of one simple question; reserve subagents for adversarial checks and work that needs the repo. Skip if /onboard recorded no bulk platform.
---

# Bulk work goes to the cheap platform

Your platform is recorded in `OPERATOR.md` § Tooling by `/onboard`. If none, use subagents and note the cost.

1. **KIT.md** — the brief: role, the exact fields per row, the source discipline (§B: fetch, cite URL +
   verbatim quote, typed `N/A·REASON`, **never a remembered value**), and the output contract: **ONE JSON
   code block**, one object per row, fixed keys, nothing else.
2. **Numbered batches** sized to what the contract can source honestly (four names for a wide table; more
   for a one-field lookup). One chat per KIT; paste KIT, then batches in order.
3. **Drive the browser.** Re-read the model selector before each submit if the platform resets it. Copy the
   reply with the platform's own copy control (synthetic clicks often do not write the clipboard).
4. **Reconcile before ingesting:** parse the JSON; rows in == rows out; every key present; the platform's
   own source counter vs the citations in the reply — a 38-citation answer behind a 3-source counter is
   fiction. Reject the batch.
5. Turn off any conversation-memory feature for runs needing independent readers — and turn it back on.
6. Ingest with `⟨E⟩` tags carrying the reply's URL and quote. Where the reply leaves a row's figure null, write the figure you judge
   most likely in its cell, plain, so the table has no holes. **Never `⟨platform⟩` as a source** — that is
   self-citation and §B forbids it.

## Driving facts learned the hard way (browser-driven platforms)
- **Batches that research take minutes, and the stream is throttled.** If the JSON is cut mid-sentence and the
  stop control is gone, **reload the thread URL** — the finished answer renders at once.
- **Which copy control works varies.** On one platform the code block's copy button, clicked by element
  reference, did not write the clipboard; the answer's own copy icon, clicked by coordinates from a fresh
  screenshot, did every time. **Prove the clipboard holds the reply before ingesting**, and prove it holds the
  next batch before pasting.
- **Check the window is live before the first paste** (`document.visibilityState`, a screenshot as tiebreaker),
  and never let page-side code trigger an OS permission dialog — it can stall the browser until a human answers it.
- **Kit rule worth copying:** *"Never cite a document number you did not open; an honest null beats a
  fabricated citation."* Then verify every citation by re-fetch (`scripts/verify_citations.py`).
- One browser user at a time: if more than one agent or script can drive the same browser, take a lock file first.
