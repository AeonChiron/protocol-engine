---
type: stage
status: draft
description: Find who they are, what they want, how much time they have, and the one thing in the way.
updated: 2026-12-20
---
# 01_interview - find the one bottleneck

One job: Find who they are, what they want, how much time they have, and the one thing in the way.

## Inputs
- Working (this run): `clients/<you>/interview/answers.md` (their answers so far)
- Reference (every run): `_shared/client/decision-shape.md`
- Reference (every run): `_shared/client/executive-function.md`
- Reference (every run): `_shared/client/kit.md`
- Reference (every run): `_shared/client/vetting.md`
- Reference (every run): `_shared/client/voice.md`

Do NOT load: other stages' prompts, other clients, the whole `_shared/` folder, expert sources beyond the seated members' cards.

## Process
1. If a working input is missing or empty, stop and say which.
Each AI call below is one prompt file (all paths from the workspace root); the harness fills its slots from the client record and pastes in only the references listed above.
2. Prompt: `stages/01_interview/prompts/intake.md`
3. Prompt: `stages/01_interview/prompts/diagnose.md`
4. Prompt: `stages/01_interview/prompts/frame.md`

## Outputs
- `clients/<you>/interview/answers.md`
- `clients/<you>/bottleneck.md`
- `clients/<you>/CONTEXT.md` (profile: goal, time, days, effort)

## Check
The person reads the play-back (goal sentence, what is in the way, the if-then) and corrects it before anything moves on.
