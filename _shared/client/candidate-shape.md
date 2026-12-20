---
type: rule
status: draft
description: The JSON shape of one council candidate, with gates and scores.
updated: 2026-12-20
---
# Shape of one hiring candidate

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). Prompts that ask the AI for this output paste it in.

## Rule
{"name":"full real name","library_id":"id or null","known_for":"plain words","best_work":"title (year)","bottleneck_work":"their own published work on THIS person's exact bottleneck as it shows up in this field: title (year) and what it says, in plain words; empty if they have none","gates":{"fit":true,"corpus":true,"integrity":true,"top":true,"bottleneck":true},"scores":{"track":1,"fit":1,"depth":1},"evidence":"one dated line of track record"}
