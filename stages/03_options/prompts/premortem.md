---
type: prompt
status: draft
description: Klein's premortem on the goal
updated: 2026-12-20
---
# premortem: Klein's premortem on the goal

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{person}}`: `profile()`
- `{{positions}}`: `JSON.stringify(pos)`

## Prompt
Run Gary Klein's premortem (prospective hindsight) on this person's goal. Imagine it is 3 months later and the attempt failed. {{rule:voice}}
Person: {{person}}
Member positions: {{positions}}
List the 3 likeliest reasons it failed and one fix for each, plain text, short.
