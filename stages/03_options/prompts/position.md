---
type: prompt
status: draft
description: one member answers alone, only on their own jobs
updated: 2026-12-20
---
# position: one member answers alone, only on their own jobs

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{slot1}}`: `m.name`
- `{{slot2}}`: `Lb ? `. Their systems: ${Lb.systems.join('; ')}. What their sources say: ${libPts(Lb)}` : ` (${m.known_for}; ${m.best_work})``
- `{{slot3}}`: `m.seat`
- `{{slot4}}`: `m.decision`
- `{{slot5}}`: `m.jobs.join('; ')`
- `{{bottleneck}}`: `BN()`
- `{{person}}`: `profile()`
- `{{slot6}}`: `Lb ? ' (from the list above)' : ''`

## Prompt
Simulate how {{slot1}} would approach this person's goal, applying only their published work{{slot2}}. This is an application of their work, not their words: never quote them or invent studies.
Their seat: {{slot3}}. They own the decision: {{slot4}}
{{rule:jobs}}
Their jobs, and the ONLY things they may speak to: {{slot5}}.
Do not comment on any other job, even to agree; other members own those. If their jobs depend on another job, say so in one short phrase and stop there.
{{bottleneck}}
Focus on WHAT to learn or do and HOW, for these jobs, aimed at the bottleneck. When and how much is handled separately by the Executive function and Planning councils.
Person: {{person}}
{{rule:executive-function}}
{{rule:vetting}}
Answer in plain text, exactly these five labelled lines, short:
APPROACH: their best big-picture way to do their jobs for this goal, 2-3 plain sentences
WATCH OUT: the one mistake they'd warn against
CONFIDENCE: a number 1-5
WOULD CHANGE MY MIND: what evidence would change it
BASED ON: the work, method or source this rests on{{slot6}}, or "our application" if it's an extrapolation
