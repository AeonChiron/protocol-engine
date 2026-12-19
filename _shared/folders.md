# Folders - how the tree splits so every lookup is exact

From ICM (`icm-architect/SKILL.md`): "Nest them freely; each level keeps its own small catalog that links down and stops." and "Do not create folders for stages that don't exist yet, empty 'misc' buckets, or speculative depth." (`questions/memory-system/sources/raw/icm-architect/`, read 2026-12-19)

## The rule
1. One folder, one kind of thing. When a folder starts holding two kinds (rules and examples, a person's papers and their talks), split it into one subfolder per kind.
2. Split by what a question will ask for, not by file type alone: an expert's positions by topic, an interview by stage, a client by what changes at a different speed (profile, answers, plan, calendar, diary).
3. Every folder that holds more than 7 files, or any subfolder, has a router (`CONTEXT.md`, or a generated `_index.md`) that says how to find things in it, in one of three ways:
   - **open by name**: a table "if you need X, open Y";
   - **index then pick**: read `_index.md` (one line per file), open only the files that match;
   - **search with a tool**: the router names the command (e.g. the 100-pair pull from `qa/`), and nobody reads that folder by eye.
4. No folder above 30 files except a searched shelf (rule 3, third way) or `sources/raw/`. Past 30, split by topic, each part with its own index.
5. No working file above about 8,000 tokens (32 KB); split it. Raw sources are exempt: they are quoted by position, never loaded whole.
6. Depth grows when content arrives, never ahead of it: no empty folders, no "misc". The planned shape of a folder that doesn't exist yet goes in the building project's `shapes.md` (for the engine: [shapes](../projects/engine-rebuild/shapes.md)).

Check: `python -I _tools/check_folders.py` passes (rules 3-5; rules 1-2 and 6 are checked by the person or separate AI who reviews the step).
