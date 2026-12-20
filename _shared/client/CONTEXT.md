---
type: rule
status: draft
description: Client-facing rules the TreeHouse app loads live from this folder
updated: 2026-12-20
---
# Client rules - what TreeHouse loads from the engine

TreeHouse (github.com/AeonChiron/treehouse) reads these files from this repo's `main` branch each time it starts, and puts the text under each file's `## Rule` heading into its AI calls. Change a file here, push to `main`, and the app uses the new text on its next start (GitHub may take a few minutes to serve it). If a file can't be fetched, the app uses its own built-in copy and says so in its AI settings.

| If you need | Open | App name |
|---|---|---|
| how the person is spoken to | [voice.md](voice.md) | `VOICE` |
| schedule design rules (executive function, planning) | [executive-function.md](executive-function.md) | `EF` |
| the master method for plans | [kit.md](kit.md) | `KIT` |
| how each decision is vetted | [vetting.md](vetting.md) | `VET` |
| how council members are picked | [hiring-rubric.md](hiring-rubric.md), [bottleneck-gate.md](bottleneck-gate.md) | `RUBRIC`, `BN_GATE` |
| who works on which job | [jobs.md](jobs.md) | `JOB_RULE` |

Format the app relies on: keep the `## Rule` heading; everything after it up to the next `## ` heading is the rule. Keep each rule self-contained, because the app pastes it into prompts on its own.

## Still inside the app (not yet moved here)
Each step's own instructions (the interview questions, frame, hiring, raters, job map, options, premortem, plan, calendar, chat) are still written in the app's `app.js`. They move into stage folders 01-07 with steps C06-C12; until then this folder holds only the rules the steps share.
