---
type: stage
status: draft
description: The client pipeline: six stages from interview to day-to-day running
updated: 2026-12-20
---
# Client stages - the pipeline

A person's goal runs through these folders in order. Each folder's `CONTEXT.md` is its contract: what it loads, the prompts it runs, what it writes to the client's record, and its check. Nothing moves on until the check passes. Prompts are first drafts ported word for word from the TreeHouse app (commit 88af304); steps C06-C12 review them with the method.

| Stage | Contract |
|---|---|
| 1. Interview: the one bottleneck | [01_interview](01_interview/CONTEXT.md) |
| 2. Council: roles, experts, one owner per job | [02_council](02_council/CONTEXT.md) |
| 3. Options: members answer alone, premortem, options | [03_options](03_options/CONTEXT.md) |
| 4. Plan | [04_plan](04_plan/CONTEXT.md) |
| 5. Calendar | [05_calendar](05_calendar/CONTEXT.md) |
| 6. Run and adjust | [06_run](06_run/CONTEXT.md) |

The client's record (`clients/<you>/`, shape in [shapes](../projects/engine-rebuild/shapes.md)) is the working memory: read first, written at the end of each stage. In TreeHouse it lives on the person's own device, with Download and Upload.

How a harness runs a stage (all paths from the workspace root):
1. Read this file, then the stage contract.
2. Load exactly the files under its Inputs.
3. For each prompt, send only the text under `## Prompt`. Replace `{{rule:name}}` with the text under `## Rule` in `_shared/client/name.md`, only for names the contract lists; repeat until no `{{rule:` is left (a shape can contain another).
4. Fill the other `{{slots}}` from the client record, as each prompt file's slot list says.
