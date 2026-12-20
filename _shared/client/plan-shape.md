---
type: rule
status: draft
description: The JSON shape of a plan: stages, weekly targets, checks, resources.
updated: 2026-12-20
---
# Shape of a plan

Label: SOURCE, ported word for word from TreeHouse `app.js` (commit 88af304). Prompts that ask the AI for this output paste it in. It contains the decision shape, written `{{rule:decision-shape}}`.

## Rule
{"title":"short plan name","end_goal":"where this ends, their words","stages":[{"name":"plain name","days":14,"aim":"what changes in this stage","check":"one observable thing they can do to pass this stage (set in advance)","per_week":3,"per_day":1,"weekly":["one short target per week of this stage, max 5 words, showing the step up, e.g. 'Run 1 min × 6'"],"normal":{"minutes":15,"steps":["2-4 steps of one normal session"]},"minimum":{"minutes":5,"step":"the 5-minute version for bad days"},"actions":["one entry per session, in order: the exact action, first physical step written out"]}],"spare_days":1,"after_miss":"one warm sentence: what to do after a miss (no catch-up)","weekly_question":"one short weekly check question","resources":[{"title":"","type":"course | book | tool | community | practice","why":"one line","by":"member name"}],"review_trigger":"when we stop and rethink, e.g. 'two weeks in a row below the minimum'","assumptions":["what the plan assumes"],"unknowns":["what we'll learn as we go"],"decisions":[{{rule:decision-shape}}]}
