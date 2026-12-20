# Protocol Engine

One question drives everything here: **what is the best way to do this?** The engine answers it for a person's goal (a protocol: plan + calendar) and for its own design (the same method, turned on itself).

## Where things live

| Folder | What it holds |
|---|---|
| [CONTEXT.md](CONTEXT.md) | the method on one screen, and how the engine's steps mirror it |
| `method/` | the "best way" method: how to answer one question well |
| `questions/` | one record per question answered with the method (status line in each) |
| `projects/` | one record per piece of ongoing work: status, ready steps, diary |
| `_shared/` | rules every run follows: memory, expert packs |
| `_meta/` | schema (file types, labels, trust order) and proposed rule changes |
| `library/`, `clients/`, `personal/` | expert packs, client records, Seed's private councils (created on first use) |
| `_templates/` | blank starters: new work is a copy, never a blank page |
| `_tools/` | scripts; [_tools/CONTEXT.md](_tools/CONTEXT.md) says which to run when |

## Route by what just happened

| If | Go to | Stop at |
|---|---|---|
| a person brings their own goal (a plan, habit, skill, exam) | the shared client rules are in [_shared/client/](_shared/client/CONTEXT.md) (drafts, loaded live by TreeHouse); the step instructions are not built here yet (steps C06-C12), so for those use `grand-protocol-runtime/protocol-engine/SKILL.md` in the project files, outside this repo, and do not edit it | |
| asked "what's the best way to X" about a method, tool or design | [method/CONTEXT.md](method/CONTEXT.md), then copy `_templates/question/` into `questions/<slug>/` | the step's check |
| which work is open | [projects/_index.md](projects/_index.md) | |
| continuing ongoing work | that record's `CONTEXT.md` in `projects/`, then `python -I _tools/next.py projects/<slug>` | the next ready step |
| asked for status | [projects/_index.md](projects/_index.md), [questions/_index.md](questions/_index.md), then each record's status line | report what exists |
| breaking work into steps | [_shared/breakdown.md](_shared/breakdown.md) | |
| making a folder or one grows past 7 files | [_shared/folders.md](_shared/folders.md) | `python -I _tools/check_folders.py` |
| writing or reading any memory | [_shared/memory.md](_shared/memory.md) | its session-end list |
| building or testing an expert | [_shared/expert-packs.md](_shared/expert-packs.md) | the pack's test |
| two files disagree | the trust order in [_meta/schema.md](_meta/schema.md) | |
| a lesson or a rule change | append to [_meta/proposals.md](_meta/proposals.md) | Seed approves |

## The rules that never bend

1. Read a record's `CONTEXT.md` first and update it last.
2. Load only what the current step names.
3. Nothing moves on until its check passes.
4. Every claim carries a label from [_meta/schema.md](_meta/schema.md).
5. One home per fact; link, never copy.
6. When something fails, fix the cause that let it happen, not just this case, and add a check that would have caught it. Log it as a `failure` in the diary.
