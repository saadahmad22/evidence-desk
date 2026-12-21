---
name: offload-bulk
description: Send many-row, same-cheap-question work — screening a candidate list, classifying rows, looking up one field for dozens of tickers — to a cheaper bulk-LLM platform via a browser session, using the KIT + numbered-batches + one-JSON-reply pattern, instead of spending agent subagents on it. Use for anything that is many rows of one simple question; reserve subagents for adversarial checks and work that needs the repo. Skip if /onboard recorded no bulk platform.
---

# Bulk work goes to the cheap platform

Your platform is recorded in `OPERATOR.md` § Tooling by `/onboard`. If none, use subagents and note the cost.

1. **KIT.md**: what you want, per row.
2. **Batches**, numbered. One chat per KIT; paste KIT, then batches in order, on whatever model the composer opens on.
3. **Copy each reply** (a JS click on the copy control is fastest) and parse the JSON.
4. Ingest every row into the note, tagged `⟨platform⟩` with the platform's name, so the source is clear.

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
