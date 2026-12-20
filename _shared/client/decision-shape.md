---
type: rule
status: draft
description: The JSON shape of one decision, with who vetted it and how sure.
updated: 2026-12-20
---
# Shape of one vetted decision

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). Prompts that ask the AI for this output paste it in.

## Rule
{"decision":"what was decided, plain","job":"job id from the job map, or empty","members":["member names"],"systems":["named method or system"],"track_record":"its evidence in plain words","sureness":"strong evidence | promising | experiment"}
