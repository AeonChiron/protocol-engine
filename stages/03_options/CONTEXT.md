---
type: stage
status: draft
description: Each member answers alone on their own jobs, a premortem looks for failure, then a few options are offered with one recommended.
updated: 2026-12-20
---
# 03_options - find the big-picture options

One job: Each member answers alone on their own jobs, a premortem looks for failure, then a few options are offered with one recommended.

## Inputs
- Working (this run): `clients/<you>/CONTEXT.md`
- Working (this run): `clients/<you>/bottleneck.md`
- Working (this run): `clients/<you>/council.md`
- Reference (every run): `_shared/client/decision-shape.md`
- Reference (every run): `_shared/client/executive-function.md`
- Reference (every run): `_shared/client/jobs.md`
- Reference (every run): `_shared/client/kit.md`
- Reference (every run): `_shared/client/vetting.md`
- Reference (every run): `_shared/client/voice.md`

Do NOT load: other stages' prompts, other clients, the whole `_shared/` folder, expert sources beyond the seated members' cards.

## Process
1. If a working input is missing or empty, stop and say which.
Each AI call below is one prompt file (all paths from the workspace root); the harness fills its slots from the client record and pastes in only the references listed above.
2. Prompt: `stages/03_options/prompts/position.md`
3. Prompt: `stages/03_options/prompts/premortem.md`
4. Prompt: `stages/03_options/prompts/options.md`

## Outputs
- `clients/<you>/options.md` (positions, options, the chosen one)

## Check
Code: every decision names who vetted it or a system with a track record, or is marked experiment; the person picks the option.
