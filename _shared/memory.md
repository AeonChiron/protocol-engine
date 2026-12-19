# Memory - where everything is remembered, and how

Built with the method: [questions/memory-system](../questions/memory-system/CONTEXT.md). Every kind of memory has one home, one moment it is written, one way it is read, and one check.

| Kind | Home | Written | Read | Check |
|---|---|---|---|---|
| Rules (how the engine works) | `method/`, `_shared/`, step contracts | at once, when a test or review finds an improvement (logged as `change`, undoable in git); Seed's own decisions, goals, council membership and locked councils change only with Seed | the contract names it | `_tools/links.py`; tests |
| Expert knowledge | `library/<expert>/` | on ingest of a new source | card first; pulled Q&A only when needed | `_tools/quotes.py`; pack test ([expert-packs](expert-packs.md)) |
| Now (a client or project) | `<record>/CONTEXT.md` + `steps.json` | at the end of each session | first, every session | `_tools/check_steps.py` |
| History | `<record>/log.md` | appended at session end | only when asked what happened | append-only |
| Learning | `_meta/proposals.md` | when a lesson touches Seed's decisions, goals or councils | at review | Seed approves or rejects |

## The "now" file
A record's `CONTEXT.md` holds a status line in frontmatter and a profile of at most about 40 lines. Each profile line is one labelled fact:
`- [type] fact (source, as of YYYY-MM-DD)`
- type: goal, time, bottleneck, preference, decision, constraint, fact
- source: a label from [schema](../_meta/schema.md), written lowercase: said, observed, assumed
- A fact that changes is never edited in place: mark the old line `superseded YYYY-MM-DD` and move it to `## History` at the bottom; write the new line.

## Steps
`steps.json` lists the work. Each step: `id`, `title`, `depends_on`, `defer_until`, `done`, `done_on`, and once done `evidence`: the path of the file that proves it (an output, or a check file in `<record>/checks/<id>.md` whose first line is `pass` or `fail: <why>`, as in ICM). In a session, only `done`, `done_on` and `evidence` may change. Steps are added, removed or reordered only at a review. `python -I _tools/next.py <record>` shows what is ready: not done, every dependency done, not deferred past today. The person sees only the ready steps.

## The diary
`log.md`, append-only. One entry per event: `## [YYYY-MM-DD] type | title`, then at most 3 lines that point to files instead of repeating them. Types: session, decision, setback, win, change, failure, review. A `failure` entry has three lines: what went wrong; the cause that let it happen (keep asking why until the answer is a rule, template, tool or missing check); what changed so it cannot happen again, and the check that now catches it. Never used to make a decision; decisions come from the now-file and steps. Past a month, old entries may be summarised into one line each; the originals go to `_archive/`, never deleted.

## Session start
1. The harness loads `AGENTS.md` (the map).
2. Read the record's `CONTEXT.md`.
3. Run `python -I _tools/next.py <record>`.
4. Re-run the check of the one or two most central done steps (from the Anthropic harness). If one fails, flip it back to not done and fix it before anything new.
5. Open only the contract for the ready step.
6. Need the past? Diary headings first (`grep "^## \[" log.md`), then one entry, then the file it points to.

## Session end
1. Write the step's output file.
2. Update the profile (supersede, never overwrite).
3. Flip `done` on finished steps; run `python -I _tools/check_steps.py <record>`.
4. Append one diary entry.
5. Regenerate indexes: `python -I _tools/index.py questions projects`.
6. Snapshot: run `python -I _tools/privacy.py`, `python -I _tools/audit.py`, `python -I _tools/locked.py` and `python -I _tools/check_folders.py`; all must pass. Then commit and push (git), message = the diary title. On the shared project mount add `-c safe.directory=*`.

## Locked lines
A profile line that records what Seed said (`(said, as of ...)`) is never edited or deleted: it is superseded by a newer line and moved to History word for word. `python -I _tools/locked.py` fails if any such line from the last commit is missing; run it before every commit.

## When to add machinery
No database, vector search, graph or memory service until the [golden test set](../_meta/evals/memory-golden.md) shows plain files failing: a score drops or stale facts slip through. The fix is chosen with the method, and kept only if the scores improve.

## When files disagree
Use the trust order in [schema](../_meta/schema.md).

## Private
`personal/` and `clients/` never leave the private repo. Text between `<private>` and `</private>` is never copied into a diary or an export.
