# method - find the best way to do something

One job: answer "what is the best way to do X?" by finding the strongest existing systems, taking them apart, and combining their best parts into the simplest version that does everything required. Never invent a system when one exists.

## Inputs
- Working (this run): `questions/<slug>/CONTEXT.md` (copied from `_templates/question/`)
- Reference (every run): `_shared/memory.md`
- Reference (every run): `_meta/schema.md`
- Example (optional): `questions/memory-system/`, `questions/expert-imitation/`

Do NOT load: other questions' records (except the two examples, only to copy their format), `projects/`, the old engine copies.

## Process
Write each step's output to the record's numbered file. Stop at each step's check.

1. **Frame** (`01_frame.md`). One line: the question, for whom. Then what "best" must do, from first principles, as requirements R1..Rn, each one testable. No method named yet.
   Check: every requirement can fail a test.
2. **Find** (`02_find.md`). The strongest systems for those requirements: newest research first (search the current year), proven practice, and independent engineers' tools. Always include the plainest option as a baseline. Reuse first: look for an existing dataset, database or tool that already holds the answer, and use its own established way of searching it, before building anything. Download the real source (code, docs, paper) and save it under `sources/raw/` with URL, version (e.g. arXiv v2) and date, always the latest version, with timestamps or `Page N` lines kept; a page you only saw as a summary is marked SUMMARY.
   Check: at least 4 systems, each with a saved source or a SUMMARY mark, at least one dated this year or last; existing data or tools searched and named.
3. **Study** (`03_study.md`). One row per system: core mechanism (one line) · the job it does best · where it fails, including its own stated limits · evidence strength (measured, practitioner report, or claim). Write it from the saved source, never from memory: every mechanism, number and limit carries a verbatim quote cited `"..." (key position)`, key = the file name in `sources/raw/`. A SUMMARY system may be listed but cannot own a job in step 5 until its source is saved and quoted.
   Check: `python -I _tools/check_study.py questions/<slug>` passes (every row quotes a saved source; quotes.py runs inside it), and no cell is empty.
4. **Reduce** (`04_reduce.md`). The one principle underneath all of them, in one sentence. Then which requirement each system serves best.
   Check: the principle explains every system's best job; if one does not fit, the principle is wrong.
5. **Combine** (`05_combine.md`). The hybrid. Each system keeps its core mechanism and gets the one job it does best (one owner per job). List every clash between systems and settle each with a written rule. Borrow the idea, not the software, unless the software is simpler. Cut anything no requirement needs.
   Check: every requirement has exactly one owner, every clash has a rule, nothing is left that no requirement needs. For engine-level questions, Seed approves.
6. **Test** (`06_test.md`). How the hybrid is checked against hidden truth or the plain baseline, the pass bar, and a premortem (it failed in three months: why?).
   Check: the test is written with a pass bar, and either run (result saved) or scheduled as a step in a project.
7. **Use and learn**. Put the result where it is used (a rule in `_shared/`, a step contract, a template), link it from the record, add a diary entry in the project that asked. Apply improvements at once; only lessons that touch Seed's decisions, goals or councils go to `_meta/proposals.md`.
   Check: the record's frontmatter has `used: <path>`, and `status: used` only once step 6's test has passed; until then `status: testing`.

## Outputs
- `questions/<slug>/01_frame.md` ... `06_test.md`, `sources/raw/`, status and `used:` in its `CONTEXT.md`

## Check
Each step's own check above. Steps 5-6 are checked by someone other than the writer: Seed, or a separate AI call that sees only the requirements and the hybrid.
