# Schema - file types, labels and the trust order

## Record types
| type | Lives at | Holds |
|---|---|---|
| question | `questions/<slug>/` | one "best way" question: CONTEXT.md + 01_frame.md ... 06_test.md + sources/raw/ |
| project | `projects/<slug>/` | ongoing work: CONTEXT.md (status + profile) + steps.json + log.md |
| expert | `library/<slug>/` | a pack: card.md, qa/, sources/raw/, test.md |

Every record's `CONTEXT.md` frontmatter: `type`, `status`, `description` (one line), `updated`. `_tools/index.py` builds each folder's `_index.md` from it; never edit an `_index.md` by hand.

Status words. question: framing · finding · studying · reducing · combining · testing · used. project: active · paused · done. expert: stub · building · tested · seated.

## Labels on claims
SOURCE (a saved original) · SAID (the person's own words) · OBSERVED · ASSUMED (inferred, not yet confirmed) · EXTERNAL (independent evidence) · APPLICATION (our reasoning or a simulated expert beyond their sources) · OPEN (unsupported). Effectiveness claims add a GRADE level.

## Now-file
A record's `CONTEXT.md`: its status line and its profile of dated, labelled facts (rules in [memory](../_shared/memory.md)).

## Trust order
Raw source > quote > card. Now-file and steps > diary. Approved rules > proposals. Newer dated fact > older, unless the newer one is ASSUMED.

## Naming
Slugs kebab-case. Numbered files `NN_name.md` inside a record. Dates `YYYY-MM-DD`.
