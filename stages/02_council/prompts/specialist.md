---
type: prompt
status: draft
description: hire on-call specialists for jobs nobody owns
updated: 2026-12-20
---
# specialist: hire on-call specialists for jobs nobody owns

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{person}}`: `profile()`
- `{{bottleneck}}`: `BN()`
- `{{slot1}}`: `r.seats.concat(r.specialists).map(s => hiredOf(s).name).join(', ')`
- `{{slot2}}`: `JSON.stringify(open.map(j => ({ id: j.id, job: j.job })))`

## Prompt
{{rule:hiring-rubric}}
{{rule:bottleneck-gate}}
{{rule:jobs}}
Person: {{person}}
{{bottleneck}}
The council (do not reuse these people): {{slot1}}
These jobs are not clearly anyone's role on the council. For each, hire one on-call specialist whose core work IS this job, with 3 real candidates. Specialists don't vote; they own only this job.
Jobs: {{slot2}}
Return only JSON: {"specialists":[{"job_id":"","title":"plain name for this job","decision":"the job, as a decision","why_needed":"how this job attacks their bottleneck, one sentence","system":"best existing method for this job","candidates":[{{rule:candidate-shape}}],"hired":0,"reason":"why this person is the world's best for this job and this bottleneck","runner_up_note":""}]}
