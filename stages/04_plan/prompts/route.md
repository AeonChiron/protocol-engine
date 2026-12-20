---
type: prompt
status: draft
description: send a change request to the job owner
updated: 2026-12-20
---
# route: send a change request to the job owner

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{job_map}}`: `JSON.stringify(jobMap())`
- `{{request}}`: `t`

## Prompt
{{rule:jobs}}
Job map: {{job_map}}
The person asks: """{{request}}"""
Which jobs does this request touch? Use existing job ids when the request is clearly inside them. If it needs a job that is not on the map, describe it as a new job.
Return only JSON: {"jobs":["job ids"],"new_jobs":["plain words, max 10 words"]}
