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
| `_meta/` | schema (file types, trust order) and proposed rule changes |
| `_templates/` | blank starters: new work is a copy, never a blank page |
| `_tools/` | scripts: links, indexes, quotes, ready steps, step checks |

Not migrated yet: the client-facing engine steps (interview to calendar). Until they are, the working copy is `grand-protocol-runtime/protocol-engine/SKILL.md` in the project files (outside this repo). Do not edit the old copies; new rules go here.

## Route by what just happened

| If | Go to | Stop at |
|---|---|---|
| asked "what's the best way to X" (method, tool, design) | [method/CONTEXT.md](method/CONTEXT.md), then copy `_templates/question/` into `questions/<slug>/` | the step's check |
| which work is open | [projects/_index.md](projects/_index.md) | |
| continuing ongoing work | that record's `CONTEXT.md` in `projects/`, then `python -I _tools/next.py projects/<slug>` | the next ready step |
| asked for status | each record's status line; `python -I _tools/index.py questions projects` | report what exists |
| writing or reading any memory | [_shared/memory.md](_shared/memory.md) | its session-end list |
| building or testing an expert | [_shared/expert-packs.md](_shared/expert-packs.md) | the pack's test |
| two files disagree | the trust order in [_meta/schema.md](_meta/schema.md) | |
| a lesson or a rule change | append to [_meta/proposals.md](_meta/proposals.md) | Seed approves |

## The rules that never bend

1. Read a record's `CONTEXT.md` first and update it last.
2. Load only what the current step names.
3. Nothing moves on until its check passes.
4. Every claim traces to a source (said by a person, observed, or a saved source), or is labelled APPLICATION or OPEN.
5. One home per fact; link, never copy.
