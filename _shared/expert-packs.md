# Expert packs - how a virtual expert stays close to the real person

Built with the method: [questions/expert-imitation](../questions/expert-imitation/CONTEXT.md). Goal: the advice they would give and the views they hold. Not their voice or wording.

## The principle
An imitation is only as good as the person's real words in front of the AI when it answers, and its closeness is known only by testing it on real answers that were hidden from it.

## A pack (`library/<expert>/`)
1. `sources/raw/` - originals, never edited: transcripts of talks, interviews, podcasts, Q&As; open papers; their own writing. Mostly free public sources; copyrighted books only privately, quoted in short lines.
2. `qa/` - their real question-and-answer pairs, one file per source, each pair dated and cited `(key position)`. This is what gets pulled.
3. `card.md` - one page, always loaded first: what they own (the seat's decisions), their method as steps, their positions (each tied to a quote), where they break from consensus, what they reject, when they changed their mind (dated).
4. `test.md` - the pack's score.

## Answering as the expert
1. Read `card.md`.
2. Pull from `qa/` the ~50 pairs most similar to the question and the ~50 most recent.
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
