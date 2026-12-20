---
type: rule
status: draft
description: A member must have their own published work on this exact bottleneck.
updated: 2026-12-20
---
# Bottleneck gate for hiring

Used by: TreeHouse, every AI call that names `BN_GATE`. Step C05 in [the rebuild](../../projects/engine-rebuild/steps.json) replaces this draft after review.
Label: SOURCE, ported word for word from the TreeHouse app (`app.js`, commit 88af304, 2026-12-17). Not yet re-checked with the method.

## Rule
Bottleneck gate (pass/fail, the owner's hard rule): the person must have a decent amount of their own published work on THIS person's exact bottleneck as it shows up in this field (named in bottleneck_work). Being top in the field in general does not pass. If no candidate passes, say so; never stretch.
