---
type: prompt
status: draft
description: find new candidates for seats nobody passed
updated: 2026-12-20
---
# refill: find new candidates for seats nobody passed

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{person}}`: `profile()`
- `{{bottleneck}}`: `BN()`
- `{{slot1}}`: `gaps.flatMap(s => s.candidates.map(c => c.name)).join(', ')`
- `{{slot2}}`: `JSON.stringify(gaps.map(s => ({ key: s.key, title: s.title, decision: s.decision, jobs: s.jobs })))`

## Prompt
{{rule:hiring-rubric}}
{{rule:bottleneck-gate}}
Person: {{person}}
{{bottleneck}}
For each seat below, every candidate so far failed a gate, most often the bottleneck gate. Find 3 NEW real candidates per seat (not these: {{slot1}}).
Seats: {{slot2}}
Return only JSON: {"seats":[{"key":"","candidates":[{{rule:candidate-shape}}],"hired":0,"reason":"","runner_up_note":""}]}
