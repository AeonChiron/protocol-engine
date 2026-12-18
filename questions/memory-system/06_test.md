# 06 Test - memory system

1. Cold walk: a fresh AI with no memory opens `AGENTS.md` and, within 3 reads, states where the rebuild project stands and its next ready step. Pass: correct on both.
2. Tools: `links.py`, `check_steps.py` pass on every record.
3. Two-week use: run the rebuild project on this memory; count facts that had to be re-asked of Seed. Pass: zero.
4. Premortem (failed by March, why?): the diary grew and got loaded (rule: never by default); profiles got overwritten (supersede rule + git diff); old copies kept being edited (AGENTS.md: do not edit old copies).
Status: 1-2 run 2026-12-18 (cold walk by a fresh AI: found 10 problems, fixed); 3 is project step s16.
