# Expert packs - how a virtual expert stays close to the real person

Built with the method: [questions/expert-imitation](../questions/expert-imitation/CONTEXT.md). Goal: the advice they would give and the views they hold. Not their voice or wording.

## The principle
An imitation is only as good as the person's real words in front of the AI when it answers, and its closeness is known only by testing it on real answers that were hidden from it.

## A pack (`library/<expert>/`)
A pack is an ICM knowledge bundle built from sources: follow `bundle-from-sources.md` (in `questions/memory-system/sources/raw/icm-architect/references/`) slice by slice, with its checks. What we add or change is listed here only.

1. `sources/raw/` - verbatim originals, never edited. Transcripts come from `_tools/fetch_transcript.py` (one `[mm:ss]` line per paragraph, so `quotes.py` can check positions); papers keep `Page N` lines. One source note per source in `sources/` (how to cite, transcription errors, gaps).
2. `concepts/` - one position per file: the position in two or three sentences, **In their words** (verbatim, cited `"..." (key mm:ss)`), **Where it stops** (their own limits and hedges), Note (our reading, marked), Related. This is what keeps the views faithful.
3. `qa/` - their real question-and-answer pairs, made the InterviewSim way: attribute each turn to a speaker, keep only the expert's own answers, pair each with the question asked, date it and cite it. This is what gets pulled.
4. `card.md` - the always-load layer: one line each for what they own, their method, where they break from consensus, what they reject, when they changed their mind. Every line links to its concept; the card holds no claim of its own.
5. `test.md` - the pack's score.
6. `playbook/` - the seat's everyday jobs, one file per job (e.g. for the Leader: run a panel, pick between rival advice, weight members, hand a call to Seed). Each file: when it applies, the steps, each step quoted from their sources or labelled APPLICATION, where it stops, and which test checks it. The job list belongs to the seat (in its owner record); the steps come from this person, and are rebuilt if the seat changes hands. Re-check a playbook when its sources change.
7. `CONTEXT.md` - the router: card first; `concepts/` through its index, split into topic folders past 30 files; `qa/` only through the pull tool; `test/` held-out answers never loaded when answering. Shape: [shapes](../projects/engine-rebuild/shapes.md).

Checks: `python -I _tools/quotes.py library/<expert>` and `python -I _tools/links.py` pass; no stub left.
One deliberate break from ICM: its schema describes people by role, never by name. Here the expert IS the subject, so the expert is named; everyone else in the sources is still described by role.

## Where an answer comes from (cheapest first; log which step answered)
1. `playbook/`: the job is listed there -> follow it.
2. `concepts/` in the matching part folder -> their stated view.
3. `qa/` -> the 100-pair pull below.
4. Their saved sources, then new sources (fetched and saved first).
5. Still thin, or their answer is not the best available -> the seat's alternate, or the method's best system, labelled as not theirs.
Target: most everyday questions end at step 1 or 2. The log of which step answered is how we know; nothing here claims a share until it is measured.

## Answering as the expert
1. Read `card.md`.
2. Pull from `qa/` the 50 pairs most similar to the question plus their 50 most recent pairs (InterviewSim's Hybrid-100: best content match under two of its three judges). The 100 most similar alone kept personality slightly better; the pack test compares the two.
3. Answer from those. Every claim about what they think cites a pulled pair; anything beyond them is labelled APPLICATION ("their likely view").
4. Never state a fact about the person from model memory.
5. Each council member answers in its own call, with only its own pack.

## The test (before any council seat)
1. Hold out the newest 20% of their sources; build the pack from the rest.
2. Turn the held-out answers into questions.
3. Answer them twice: with the pack, and with a plain AI that only knows the name.
4. A separate judge call scores each answer against the real one: does the advice match (1-5), and does anything contradict their real view (yes/no).
5. Pass: the pack beats the name-only AI by the bar in `test.md` and stays under the contradiction limit. Bar values: OPEN until the first three packs are tested.
6. Re-test when sources are added.

## Ceiling
A close, well-informed advisor, not a clone. Imitations drift toward "average expert" and "too rational": the card's break-from-consensus and reject lines exist to stop that.
