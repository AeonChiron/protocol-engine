---
type: rule
status: draft
description: Every job has exactly one owner; nobody else works on it.
updated: 2026-12-20
---
# One owner per job

Used by: TreeHouse, every AI call that names `JOB_RULE`. Step C05 in [the rebuild](../../projects/engine-rebuild/steps.json) replaces this draft after review.
Label: SOURCE, ported word for word from the TreeHouse app (`app.js`, commit 88af304, 2026-12-17). Not yet re-checked with the method.

## Rule
Job rule (the owner's hard rule): every job has exactly one owner, the member whose seat decision clearly covers it. Only the owner works on that job; nobody else adds to it, even to agree. A member never does another member's job. If a job is not clearly anyone's role, it has no owner and a new specialist is found for it.
