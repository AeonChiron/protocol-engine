---
type: stage
status: draft
description: Seat the people whose own work fits this exact bottleneck, and give every job exactly one owner.
updated: 2026-12-20
---
# 02_council - hire the council

One job: Seat the people whose own work fits this exact bottleneck, and give every job exactly one owner.

## Inputs
- Working (this run): `clients/<you>/CONTEXT.md`
- Working (this run): `clients/<you>/bottleneck.md`
- Working (this run): `library/CONTEXT.md` and the cards of the named candidates only (in TreeHouse: its built-in library list)
- Reference (every run): `_shared/client/bottleneck-gate.md`
- Reference (every run): `_shared/client/candidate-shape.md`
- Reference (every run): `_shared/client/hiring-rubric.md`
- Reference (every run): `_shared/client/jobs.md`
- Reference (every run): `_shared/client/kit.md`

Do NOT load: other stages' prompts, other clients, the whole `_shared/` folder, expert sources beyond the seated members' cards.

## Process
1. If a working input is missing or empty, stop and say which.
Each AI call below is one prompt file (all paths from the workspace root); the harness fills its slots from the client record and pastes in only the references listed above.
2. Prompt: `stages/02_council/prompts/hire.md`
3. Prompt: `stages/02_council/prompts/rater.md`
4. Prompt: `stages/02_council/prompts/refill.md`
5. Prompt: `stages/02_council/prompts/jobs.md`
6. Prompt: `stages/02_council/prompts/specialist.md`

## Outputs
- `clients/<you>/council.md` (who, why, which jobs)

## Check
Code: a hire must pass every gate, the bottleneck gate included, and the second rater (bn > 2); every job has one owner or an on-call specialist.
