---
type: prompt
status: draft
description: break a plan stage into one action per session
updated: 2026-12-20
---
# expand: break a plan stage into one action per session

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{person}}`: `profile()`
- `{{slot1}}`: `JSON.stringify({ title: S.plan.title, stages: S.plan.stages.map(s => ({ name: s.name, aim: s.aim, check: s.check, weekly: s.weekly })) })`
- `{{slot2}}`: `JSON.stringify(st)`
- `{{slot3}}`: `count`

## Prompt
Break this stage of a plan into one concrete action per session, in order, each a small step up from the one before. {{rule:voice}}
{{rule:executive-function}}
Person: {{person}}
Whole plan: {{slot1}}
Stage to break down: {{slot2}}
Sessions in this stage: {{slot3}}. The last few sessions practise the stage check.
Return only JSON: {"actions":["exactly {{slot3}} actions, each starting with the first physical step"]}
