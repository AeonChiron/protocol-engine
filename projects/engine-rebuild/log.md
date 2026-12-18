# Diary

## [2026-12-18] decision | Rebuild the engine on ICM folders
Seed shared Jake Van Clief's transcript and the ICM architect skill (copy: `questions/memory-system/sources/raw/icm-architect/`). Folder chosen as the single source.

## [2026-12-18] decision | Memory and expert designs
Made with the method: `../../questions/memory-system/`, `../../questions/expert-imitation/`. Q1-Q7 answers in the profile.

## [2026-12-18] session | Engine folder started
Steps s1-s4 done. Next: s5 checks.

## [2026-12-18] session | Checks run, first snapshot
links.py 0 broken; check_steps.py pass, and it rejects a changed title and a step done before its dependency (tested). A session loads about 2k tokens (map + record + memory rules) vs ~30k for the old doc. Walk done by the builder, not yet by a fresh AI (s5 stays open). Local git snapshot made; GitHub repo creation refused for this session (403): Seed creates an empty private repo `protocol-engine`, then it gets pushed (s6).

## [2026-12-18] decision | Q8 yes; repo pushed
Every expert passes the pack test before a seat. Pushed to github.com/AeonChiron/protocol-engine; it was created public, settings changes are refused from here, Seed switches it to private.

## [2026-12-18] change | Review: s6 no longer waits on s5
check_steps.py caught s6 marked done before s5. The push never needed the cold walk; dependency corrected in a review.

## [2026-12-18] change | Cold walk by a fresh AI, fixes, review
A fresh AI opened 18 files and found 10 problems: the status route ran a script that writes files, the "used" statuses overclaimed, there was no route for a person's own goal, facts were stored twice (trust order, labels, method table), some folders were missing from the map, the questions list was missing, and git on the mount needed safe.directory. All fixed in structure. Review: added s15 (repo private) and s16 (two-week memory test); s5 done. Q9 yes.

## [2026-12-18] change | Review: full breakdown, 75 steps A01-H04
Seed asked for every step A to Z. Made with the method: `questions/project-breakdown/` (WBS + GTD + MAKER + AlphaEvolve + Beads), rule `_shared/breakdown.md`. Old ids s1-s16 renumbered (s1-s6 -> A01-A06 done; s15 -> A07; s16 -> A11).

## [2026-12-18] decision | Q10; auto-apply improvements; leader seat
Q10 yes, plus all essential councils. Improvements found by tests or reviews now apply at once (rule in `_shared/memory.md`); only Seed's decisions, goals and councils wait for Seed. New question `questions/engine-leadership/` (framed). Review: B01 done; D01 (scraping kit) no longer waits for the plan; added D00a-c for the leader and engine seats.
