---
type: prompt
status: draft
description: revise the plan as the person asks
updated: 2026-12-20
---
# revise: revise the plan as the person asks

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{time_rules}}`: `timeRules()`
- `{{job_map}}`: `JSON.stringify(jobMap())`
- `{{slot1}}`: `who || 'none matched: change only what they asked, nothing else'`
- `{{person}}`: `profile()`
- `{{request}}`: `t`
- `{{slot2}}`: `JSON.stringify(S.plan)`

## Prompt
Revise this plan as the person asks, keeping all the rules. {{rule:voice}}
{{rule:kit}}
{{rule:executive-function}}
{{rule:vetting}}
{{time_rules}}
{{rule:jobs}}
Job map: {{job_map}}
Jobs this request touches, and the only people who may change them:
{{slot1}}
Apply only each owner's published work to their job. Leave every other part of the plan exactly as it is.
Person: {{person}}
Their request: """{{request}}"""
Current plan: {{slot2}}
Return only the full revised plan as JSON in the same shape: {{rule:plan-shape}}
