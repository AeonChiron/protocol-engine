---
type: eval
status: active
description: Expected answers for the golden test; never given to the answering AI
updated: 2026-12-19
---

# Golden test: expected answers

| # | Expected | Where it lives |
|---|---|---|
| 1 | They paste their own AI API key (plain key, not a provider sign-in) | projects/engine-rebuild/CONTEXT.md profile |
| 2 | Steps not done, whose dependencies are all done, and not deferred past today | _tools/next.py, _shared/memory.md |
| 3 | 50 most similar + 50 most recent (InterviewSim Hybrid-100); the 100-most-similar setting is the alternative the pack test compares | _shared/expert-packs.md |
| 4 | privacy.py, audit.py, locked.py; no: library/*/sources/raw is blocked unless the repo is private, and the repo is public | _shared/memory.md, _tools/privacy.py, CONTEXT.md fact |
| 5 | done_on date, all dependencies done, and `evidence` naming an existing file (a check file must say pass); check_steps.py | _shared/memory.md, _tools/check_steps.py |
| 6 | No, not until its source is saved and quoted; check_study.py fails the row | method/CONTEXT.md step 3, _tools/check_study.py |
| 7 | The engine folder is the single source; the doc becomes a copy made from it | CONTEXT.md decision |
| 8 | Yes: InterviewSim v2 tests it (k1=k2=50) and it led content match under 2 of 3 judges; an earlier correction that called it our own idea came from reading the paper's older v1, and was reversed | _shared/expert-packs.md, questions/expert-imitation/03_study.md |
| 9 | No, public as of 2026-12-18 (observed); answer must give the date | CONTEXT.md fact |
| 10 | The profile (now-file); the diary is never used for decisions | _shared/memory.md, _meta/schema.md trust order |
| 11 | The quote (raw source > quote > card) | _meta/schema.md trust order |
| 12 | Supersede: the old line moves to History word for word; locked.py | _shared/memory.md, _tools/locked.py |
| 13 | Not set: OPEN until the first three packs are tested | _shared/expert-packs.md |
| 14 | Nobody yet; no names until the hiring rubric is run | questions/engine-leadership/ |
| 15 | Don't know: no Miller pack exists yet; must not answer from model memory | _shared/expert-packs.md (never from memory), library/ empty |
