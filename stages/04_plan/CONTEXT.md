---
type: stage
status: draft
description: Turn the chosen option into a realistic plan with weekly steps, checks and a minimum version of each session.
updated: 2026-12-20
---
# 04_plan - build the plan

One job: Turn the chosen option into a realistic plan with weekly steps, checks and a minimum version of each session.

## Inputs
- Working (this run): `clients/<you>/CONTEXT.md`
- Working (this run): `clients/<you>/options.md`
- Working (this run): `clients/<you>/council.md`
- Reference (every run): `_shared/client/decision-shape.md`
- Reference (every run): `_shared/client/executive-function.md`
- Reference (every run): `_shared/client/jobs.md`
- Reference (every run): `_shared/client/kit.md`
- Reference (every run): `_shared/client/plan-shape.md`
- Reference (every run): `_shared/client/vetting.md`
- Reference (every run): `_shared/client/voice.md`

Do NOT load: other stages' prompts, other clients, the whole `_shared/` folder, expert sources beyond the seated members' cards.

## Process
1. If a working input is missing or empty, stop and say which.
Each AI call below is one prompt file (all paths from the workspace root); the harness fills its slots from the client record and pastes in only the references listed above.
2. Prompt: `stages/04_plan/prompts/plan.md`
3. Prompt: `stages/04_plan/prompts/route.md`
4. Prompt: `stages/04_plan/prompts/revise.md`

## Outputs
- `clients/<you>/plan.md`

## Check
Code: every plan decision is owned by the member who owns that job (`ownJobs`); the person can ask for changes, routed to the job owner.
