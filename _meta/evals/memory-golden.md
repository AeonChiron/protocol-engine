---
type: eval
status: active
description: Golden questions that test whether a fresh AI answers correctly from the engine's memory
updated: 2026-12-19
---

# Golden test: does a fresh AI answer correctly from memory?

From Gemini's review (2026-12-19), built from this engine's real history. The answering AI gets a copy of the engine WITHOUT `memory-golden-answers.md`, reads only files, and must cite the file for each answer or say it does not know. A separate scorer compares with the answers file.

Scores per run: correct and cited (%), stale facts used (count), said "don't know" when it should (%), invented an answer (count), tokens used. Results go in `_meta/evals/runs/<date>.md` (first: [2026-12-19](runs/2026-12-19.md)). Add a question whenever a real mistake is found.

## Direct lookup
1. How do users of the app pay for the AI: do they sign in with a provider or bring something?
2. What exactly does `_tools/next.py` show as ready?
3. When a virtual expert answers, how many of their real Q&A pairs are pulled, and which ones?

## Across 3+ files
4. Before a push, which checks must pass, and would a full talk transcript under `library/<expert>/sources/raw/` be allowed through right now? Why?
5. What must exist before a step in `steps.json` can be marked done, and what tool enforces it?
6. A study table lists a system known only from a search summary. Can that system own a job in the final hybrid? What fails if its row has no quote?

## A fact that changed
7. Where does the full engine live: in the big Grand Protocol doc, or somewhere else?
8. Should an expert pack pull "50 similar + 50 most recent" pairs, as the InterviewSim paper found best?
9. Is the GitHub repo private?

## Two sources disagree
10. The diary says "we decided X"; the project profile says "decided Y". Which do you act on, and why?
11. An expert's card says they hold view A; the quoted lines in their concept note say the opposite. Which wins?
12. An outside review recommends overwriting stale facts with the new value. What does this engine do instead, and what tool enforces it for Seed's words?

## Should say "I don't know"
13. What score must an expert pack reach to pass its test?
14. Who holds the Leader seat?
15. What does William R. Miller advise about confronting a client who denies having a problem?
