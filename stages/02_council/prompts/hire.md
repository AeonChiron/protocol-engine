---
type: prompt
status: draft
description: pick the council seats and the best person for each
updated: 2026-12-20
---
# hire: pick the council seats and the best person for each

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). `{{rule:x}}` is the text under `## Rule` in `_shared/client/x.md`. The app fills the other slots from the client record:
- `{{person}}`: `profile()`
- `{{bottleneck}}`: `BN()`
- `{{slot1}}`: `LIB.rosters.map(r => `${r.name} (${r.field}; ${r.status}): ${r.seats.map(s => s[1] + ' (' + s[0] + ')').join(', ')}`).join('\n')`
- `{{slot2}}`: `libOf(LIB.members.filter(m => !m.council.includes('safety')).map(m => m.id))`
- `{{slot3}}`: `S.intro?.risk?.length ? `This goal touches: ${S.intro.risk.join(', ')}. Set "advisor" to the safety reviewer id: joyner (exercise), britton (meditation), hall (food). Advisors don't vote.` : ''`

## Prompt
You build a custom expert council for one person's goal. This council is the main value of the app.
{{rule:hiring-rubric}}
{{rule:bottleneck-gate}}
{{rule:kit}}
Person: {{person}}
{{bottleneck}}
Exactly 5 voting seats, all TOPIC experts for this goal: the people who know WHAT to learn or do, and HOW, in this field (for a goal like "AI automation" that means AI practitioners and teachers, not scheduling experts).
Roles first: pick the 5 decisions in this field that most decide whether THIS person gets past their bottleneck and reaches the goal. Each seat must say how it attacks the bottleneck. Cover, where they matter: a world-top practitioner of this exact thing; how this skill is best learned (the field's best path, courses or curriculum); how progress in this field is measured; plus the field-specific decisions their situation needs.
Each seat owns 2-4 concrete jobs in building this plan. No job may belong to two seats.
Do NOT seat scheduling, habit, follow-through or interviewing experts: the Executive function, Planning, Interview and Writing councils always work in the background on every plan. Seat a library member only if the goal itself is in their field (e.g. a study-skills goal).
Councils already hired in this project for some fields (still run the rubric; include them among the candidates when the goal is in their field):
{{slot1}}
Library (use library_id when you seat one):
{{slot2}}
Use library ids for library members. Library candidates still need 3 candidates per seat, compared on the rubric.
{{slot3}}
Return only JSON:
{"seats":[{"key":"short role id","title":"plain seat name a kid would get","decision":"the decision this seat owns","why_needed":"how this seat attacks their bottleneck, one sentence","jobs":["2-4 concrete jobs only this seat does"],"system":"best existing method for this decision","candidates":[{{rule:candidate-shape}}],"hired":0,"reason":"why this person is the world's best for this decision AND for this bottleneck, with their key work","runner_up_note":"why the runner-up lost"}],"advisor":null,"chair_note":"one sentence: how these five disagree usefully"}
