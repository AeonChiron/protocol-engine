---
type: stage
status: draft
description: Day to day: the guide answers, misses get the smallest next step, changes go to the job owner.
updated: 2026-12-20
---
# 06_run - run and adjust

One job: Day to day: the guide answers, misses get the smallest next step, changes go to the job owner.

## Inputs
- Working (this run): `clients/<you>/CONTEXT.md`
- Working (this run): `clients/<you>/calendar/steps.json`
- Working (this run): `clients/<you>/log.md` (last entries only)
- Reference (every run): `_shared/client/jobs.md`
- Reference (every run): `_shared/client/voice.md`

Do NOT load: other stages' prompts, other clients, the whole `_shared/` folder, expert sources beyond the seated members' cards.

## Process
1. If a working input is missing or empty, stop and say which.
Each AI call below is one prompt file (all paths from the workspace root); the harness fills its slots from the client record and pastes in only the references listed above.
2. Prompt: `stages/06_run/prompts/guide.md`

## Outputs
- `clients/<you>/log.md` (appended)
- `clients/<you>/calendar/steps.json` (sessions marked done)

## Check
The person marks each session done or missed; a miss gets the smallest next step, never a catch-up pile.
