---
type: prompt
status: draft
description: job map: one owner per job
updated: 2026-12-20
---
# jobs: job map: one owner per job

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{person}}`: `profile()`
- `{{bottleneck}}`: `BN()`
- `{{slot1}}`: `JSON.stringify(seatList)`
- `{{slot2}}`: `JSON.stringify(r.open || [])`

## Prompt
You are the council's dispatcher, checking the job map before any work starts. {{rule:jobs}}
Person: {{person}}
{{bottleneck}}
Seats: {{slot1}}
Jobs that could not be staffed: {{slot2}}
List every job needed to build this person's plan (6-10 topic jobs: what to learn or do, in which order, with which resources, how to check progress, the field-specific jobs their bottleneck needs). Then the background jobs, owned by: ef (follow-through, restarts after a miss), planning (when and how much), writing (wording for the person).
owner = a seat id only if that job is clearly inside that seat's decision. If it is only loosely or partly theirs, or fits two seats equally, owner = null. Never stretch a seat to cover a job.
Return only JSON: {"jobs":[{"job":"plain words, max 10 words","owner":"seat id | ef | planning | writing | null","why":"one line: why it is clearly theirs, or why no one fits"}]}
