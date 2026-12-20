---
type: rule
status: draft
description: Rules and output shapes every client step shares
updated: 2026-12-20
---
# Client rules - shared by every client step

Each stage contract in [stages/](../../stages/CONTEXT.md) names which of these it loads. A prompt writes `{{rule:name}}` where the text under `## Rule` in `name.md` goes. Keep that heading, and keep each rule self-contained: it is pasted on its own.

| If you need | Open |
|---|---|
| how the person is spoken to | [voice.md](voice.md) |
| schedule design rules (executive function, planning) | [executive-function.md](executive-function.md) |
| the master method for plans | [kit.md](kit.md) |
| how each decision is vetted | [vetting.md](vetting.md) |
| how council members are picked | [hiring-rubric.md](hiring-rubric.md), [bottleneck-gate.md](bottleneck-gate.md) |
| who works on which job | [jobs.md](jobs.md) |
| the JSON shapes the AI answers in | [decision-shape.md](decision-shape.md), [candidate-shape.md](candidate-shape.md), [plan-shape.md](plan-shape.md) |
