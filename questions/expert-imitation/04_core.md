# 04 Core - expert imitation

Principle: **an imitation is only as good as the person's real words in front of the AI when it answers, and its closeness is known only by testing it on real answers hidden from it.**

| Requirement | Served by |
|---|---|
| R1 advice matches | pulled similar Q&A (InterviewSim) |
| R2 no contradiction | card positions tied to quotes; long-view card (InterviewSim chronological) |
| R3 current | pulled recent Q&A; dated changes of mind |
| R4 distinctive | card: breaks from consensus, rejects (mega-study) |
| R5 traceable | quotes.py; no facts from model memory (TwinVoice) |
| R6 measured | hold out newest 20%, beat name-only baseline (InterviewSim, Buffalo) |
| R7 cheap | one compact card + ~100 pulled pairs, one call per member; no fine-tuning |

The same principle also fixes client memory (keep their own dated words), engine rules (each points to its evidence) and engine testing (cases with known outcomes).
