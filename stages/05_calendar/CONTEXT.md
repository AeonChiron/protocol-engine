---
type: stage
status: draft
description: Lay the plan out as sessions on real dates at the right time scale, and break a stage into one action per session when it starts.
updated: 2026-12-20
---
# 05_calendar - lay it out on dates

One job: Lay the plan out as sessions on real dates at the right time scale, and break a stage into one action per session when it starts.

## Inputs
- Working (this run): `clients/<you>/plan.md`
- Working (this run): `clients/<you>/CONTEXT.md`
- Reference (every run): `_shared/client/executive-function.md`
- Reference (every run): `_shared/client/voice.md`

Do NOT load: other stages' prompts, other clients, the whole `_shared/` folder, expert sources beyond the seated members' cards.

## Process
1. If a working input is missing or empty, stop and say which.
Each AI call below is one prompt file (all paths from the workspace root); the harness fills its slots from the client record and pastes in only the references listed above.
2. Prompt: `stages/05_calendar/prompts/expand.md`

## Outputs
- `clients/<you>/calendar/steps.json`

## Check
The person picks the week shape (steady, early, menu) and sees it before it is saved.
