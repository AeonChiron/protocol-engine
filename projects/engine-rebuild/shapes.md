# Planned folder shapes (built only when their step runs; rules: _shared/folders.md)

Each folder below gets a `CONTEXT.md` router saying how to find things in it. Subfolders listed with "split by topic" start as one folder and split when they pass 30 files.

## Interview stage (step C06)
```
01_interview/
  CONTEXT.md            contract: depth chosen, which sub-step is next
  01_who/               who is asking; time, energy and commitment
  02_goal/              what exactly; direction; preferences
  03_bottleneck/        why they are stuck: the one main resistance
  04_playback/          play it back; the client corrects it
  references/
    depths.md           Low 5-7, Medium 9-13, High 15-20 questions
    question-bank/      one file per question, indexed; split by topic
    rules/              the Interview council's rules, one per file, each citing its pack
  output/               the interview record template
```
Each sub-step loads only its own contract, its slice of the question bank, and the answers so far.

## A client record (step C15)
Split by how fast each part changes, so a daily check-in never loads the whole plan.
```
clients/<slug>/
  CONTEXT.md            status + profile (dated facts; slow)
  interview/            answers, one file per sub-step
  bottleneck.md
  council.md            who was picked for this client, and why (a folder once it grows)
  options.md            the big-picture options and the one chosen
  plan.md               the plan (one file per phase once it grows)
  calendar/             steps.json + the calendar view (changes daily)
  log.md                diary, append-only
```

## An expert pack (layout rules: _shared/expert-packs.md; first built: library/mark-burgman/)
Split by aspect of their work, then by part, so a question opens one small folder.
```
library/<expert>/
  CONTEXT.md            router: card first; then aspect, part; qa by tool only
  card.md               always-load layer, links only
  playbook/             one file per everyday job of the seat, each step quoted from their work
  works/
    _index.md           aspects, with counts (generated from OpenAlex)
    aspects.json        the sort rules (title keywords, then OpenAlex topic)
    <aspect>/<part>/
      _index.md         every work on this part (generated)
      sources/          saved texts of the ones we read (raw text private)
      concepts/         one view per file, quoted, built from those sources
  qa/                   searched shelf: pulled by the 100-pair tool, never read whole
  test/                 held-out answers (never loaded when answering) and results
```
