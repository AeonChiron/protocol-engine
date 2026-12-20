---
type: project
status: active
description: Rebuild the whole protocol engine on ICM files and folders, using the method on itself
updated: 2026-12-20
---

# Engine rebuild

Owner: Seed · Big picture: [roadmap.md](roadmap.md) · Questions asked: [questions.md](questions.md) · Thread: "Rebuild the engine on files and folders" · Ready steps: `python -I _tools/next.py projects/engine-rebuild` · Rules: [memory](../../_shared/memory.md)

## Profile
- [goal] One engine that answers "what's the best way to do X?", equally good for anyone; Seed's use is one variation (said, as of 2026-12-18)
- [goal] Simpler and better: "the lack of complexity is the most intelligent part"; never fails, never overlooks (said, as of 2026-12-18)
- [decision] The folder is the engine's single source; the Grand Protocol doc, skill zips and app become copies made from it (said, as of 2026-12-18)
- [decision] Old files stay; start using the new system now for what matters (said, as of 2026-12-18)
- [decision] Folders are backend; the client sees only the animated guide figure and their schedule (said, as of 2026-12-18)
- [decision] Engine folder hosted as free static files; the app is the harness with a read-file tool; client data stays on their device with a download button; accounts later (said, as of 2026-12-18)
- [decision] Users bring their own AI API key (said, as of 2026-12-18)
- [decision] Master copy in a private GitHub repo with full history; public site gets only safe parts (said, as of 2026-12-18)
- [decision] Expert packs mainly from real public sources; books private, short quotes; deep scraping matters (said, as of 2026-12-18)
- [decision] Expert closeness = advice and views only, not voice (said, as of 2026-12-18)
- [decision] Every expert passes the hidden-newest-20% test (beat the name-only AI) before any council seat (said, as of 2026-12-18)
- [fact] Repo github.com/AeonChiron/protocol-engine is still PUBLIC; Seed to switch it to private (observed via GitHub API, as of 2026-12-19)
- [decision] Build packs for all essential councils, Interview first; foundational councils that build and oversee the engine get backtested first (said, as of 2026-12-18)
- [decision] Any improvement found by a test or review is applied to the system at once, logged, undoable; iteration is key (said, as of 2026-12-18)
- [goal] Hire one leader: works alongside Seed, coordinates all councils, the most important seat; must pass the hiring rubric and a backtest (said, as of 2026-12-18)
- [preference] Questions to Seed: yes/no, one at a time, adaptive, each with Claude's one-line recommendation (said, as of 2026-12-18)
- [preference] First principles; borrow the best existing systems, keep each one's core, combine into the simplest version (said, as of 2026-12-18)
- [fact] Expert libraries: only one small pack exists (Naval, ~4 KB); app has 27 paraphrased members, no saved sources, no tests (observed, as of 2026-12-18)
- [fact] Source material to migrate (project files, outside this repo): the old skill (path in AGENTS.md, client route) and the doc export `engine-icm-rebuild/grand-protocol-v1.1-export.md`, ~30k tokens (observed, as of 2026-12-18)
- [fact] Only existing expert pack: `expert-library/naval-ravikant/` in the project files; Naval failed the hiring rating (observed, as of 2026-12-18)
- [decision] Tests that need independence (cold walk, judging packs) use a separate fresh AI (said, as of 2026-12-18)
- [preference] Really use borrowed systems from their real source text, never vague memory; reuse existing data and tools and their established way of searching before building (said, as of 2026-12-18)
- [preference] When something fails, fix the underlying cause, not the single case; include clever tests that try to break the memory (said, as of 2026-12-18)
- [decision] Order of work: check ICM use, then backtest memory, then start hiring and see how the process goes (said, as of 2026-12-18)
- [preference] Outside reviews (e.g. Gemini's): take what helps, leave what doesn't, no pressure to add (said, as of 2026-12-19)
- [decision] Leader seat: Tetlock stays Auditor; Burgman and Cooke are the Leader finalists, to be decided by their pack tests (said, as of 2026-12-19)
- [decision] Leader seat: Mark Burgman is the Leader; no head-to-head with Cooke (said, as of 2026-12-19). His pack still gets the hidden-answer test, which checks our copy of him, not the choice.
- [preference] Each seat gets a playbook: the official way to do its everyday jobs, built from the member's work, aiming to answer most questions locally; narrow questions go back to the person's sources, and if their answer isn't the best, to the next best option. Ecology is mostly skipped for Burgman: take what's relevant (said, as of 2026-12-19)

## Open
- Merge /resolve into the method? ([proposal](../../_meta/proposals.md))

## History
- [fact] Repo github.com/AeonChiron/protocol-engine exists and was pushed, but is PUBLIC; Seed to switch it to private (observed, as of 2026-12-18; superseded 2026-12-19)
- [decision] TreeHouse switches to this engine now: the app's client rules are ported into `_shared/client/` as drafts and the app loads them live from `main`; the step instructions follow with C06-C12 (said, as of 2026-12-20)
