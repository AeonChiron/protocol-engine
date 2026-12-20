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

## [2026-12-18] failure | Study tables were written from memory and summaries, not the saved sources
What went wrong: `questions/*/03_study.md` had 0 quotes from saved sources; the "50 similar + 50 recent" retrieval rule was credited to InterviewSim but is not in the paper; Letta was given a job with no saved source.
Cause: method step 3 asked for evidence, but no check could fail on a claim written from memory (quotes.py passed with 0 quotes).
Fixed: step 3 quotes every cell from `sources/raw/`; `_tools/check_study.py` fails any row without a checked quote; a SUMMARY system cannot own a job. AGENTS.md rule 6: fix the cause, add the check.

## [2026-12-18] change | ICM audit against the real skill files; memory study redone from sources
27 quotes checked, pass. From the sources: session start re-runs central done checks (Anthropic coding prompt); Letta dropped, ICM always-load layer owns the profile; Basic Memory line format and claude-mem rule approval confirmed. Expert packs are now ICM bundles-from-sources (`_shared/expert-packs.md`). Method step 2: reuse existing data and tools first.

## [2026-12-18] failure | Memory backtest: 3 of 15 break-tests failed; causes fixed
What went wrong: a step could be marked done with no proof; two clashing rules in different files went unnoticed; a personal file nearly went to the public repo (auto mode stopped it, none of our tools did).
Cause: "done" needed only a date; no rule scan existed; privacy was a rule in memory.md with no check.
Fixed: done needs `evidence` (a file; a check file must say pass), enforced by `check_steps.py`; `_tools/audit.py` (Beads rules-audit method, saved as `questions/memory-system/sources/raw/beads-rules.go`); `_tools/privacy.py` runs before every push. `_tools/break_tests.py` keeps all 15 tests; 15/15 pass.

## [2026-12-19] review | Steps gain an `evidence` field; A01-A06, B01 backfilled; A09 done
Evidence files in `checks/`. Session end now runs privacy.py and audit.py before the push.

## [2026-12-19] change | Took 4 ideas from Gemini's review, left 4
Taken: blocker calls an early review (`_shared/breakdown.md` rule 6); Seed's said-lines locked by `_tools/locked.py`; no new machinery until golden scores demand it (`_shared/memory.md`); golden test of a fresh AI's answers (`_meta/evals/memory-golden.md`, 15 questions, answers kept apart). Left: its 4 stages (Seed's 6 steps stay), approval for every rule change (Seed: improvements apply at once), overwriting stale facts (Graphiti source: invalidate, keep history), its build steps 1-4 (done). break_tests 16/16.

## [2026-12-19] failure | Blind golden run: 15/15 answers right, but rules had drifted between files
Cause: a rule copied into a tool's docstring and the method kept the old wording after the rule changed; diary types were never checked. Fix: docstrings point to the rule's one home; audit.py checks diary types; results in `_meta/evals/runs/2026-12-19.md`. break_tests 17/17.

## [2026-12-19] failure | A "correction" was itself wrong: the 50+50 hybrid IS in InterviewSim
What went wrong: on 2026-12-18 I removed "50 similar + 50 recent" as not in the paper, checking it through a fetched summary that served the older v1. The saved v2 (2026-10-01) tests it: "We use k_{1}=k_{2}=50" and it led content match under 2 of 3 judges.
Cause: a correction made from a summary instead of the saved latest source; versions were not recorded. Fix: rule restored in `_shared/expert-packs.md`; study row now quotes the saved v2; method step 2 records the version and takes the latest; golden answers 3 and 8 updated.

## [2026-12-19] change | Full copies of papers stay private; public sources listed with licences
`_meta/public-sources.txt` lists raw files allowed in the public repo (open licence checked); `privacy.py` fails any other sources/raw file. Karpathy's gist (no licence) taken out of the public tree. SUMMARY rows allowed in study tables but cannot own a job. break_tests 18/18.

## [2026-12-19] session | Leader seat: H0 to shortlist, two blind raters
13 papers saved (private), study quotes checked; Leader procedure in `questions/engine-leadership/05_combine.md`; shortlist Burgman, Cooke (alternate Budescu) in `hiring-leader.md`. Rater 2 found a too-narrow longlist (failure: authors of saved papers only); fixed by `_shared/hiring.md` rule 1. Waiting on Seed: design, finalists, Tetlock conflict.

## [2026-12-19] decision | Seed: Tetlock stays Auditor; Burgman and Cooke are Leader finalists
D00a, D00b done (evidence `questions/engine-leadership/hiring-leader.md`). Next: D00c packs + hidden-answer test; sources gathered on Seed's PC once the repo is private (A07).

## [2026-12-19] decision | Seed: Burgman is the Leader
No head-to-head with Cooke. Next: Burgman pack (H4) + hidden-answer test (H5) of the pack; Cooke, Budescu alternates.

## [2026-12-19] failure | Folders could grow without a stated way to find things in them
What went wrong: Seed asked for finer folders so every lookup is exact. `_tools/` (12 scripts), `_meta/`, `_meta/evals/` and `_templates/` had no router; the golden-test answers sat beside the questions with no "do not load" line.
Cause: ICM's "each level keeps its own small catalog" was followed by hand, with no check. Fix: `_shared/folders.md` (split rules, three ways to find things), `_tools/check_folders.py` (run at session end), routers added, planned shapes in `projects/engine-rebuild/shapes.md`. break_tests 20/20.

## [2026-12-19] failure | Splitting Burgman's works by a generic taxonomy made junk folders
What went wrong: sorting his 369 works by OpenAlex subfield put 1-work folders like "paleontology" inside expert judgement.
Cause: a split by someone else's labels, not by what a question asks. Fix: `catalog_works.py` splits each aspect into parts by meaning (title rules in `works/aspects.json`), warns when an aspect over 30 works has no parts, and removes stale generated parts. Pack shape updated in `projects/engine-rebuild/shapes.md`.

## [2026-12-19] change | Transcripts now come the Lasso way
Seed: use Lasso's interface for interviews. `_tools/fetch_transcript.py` copies Lasso's track choice and cleanup (Lasso.cs) and keeps [mm:ss] per paragraph for quote checks; audio with no captions falls back to speech-to-text.

## [2026-12-19] change | Seat playbooks and a fixed lookup order (Seed's idea)
`_shared/expert-packs.md`: `playbook/` per seat (one file per everyday job, every step quoted), then concepts, Q&A pull, sources, then the next best option; log which step answered. Burgman's ecology works catalogued but not read for the Leader seat.

## [2026-12-19] failure | Quotes inside a pack's part folders could not be checked
What went wrong: `quotes.py` read only `<root>/sources/raw/`, but packs now keep sources inside `<aspect>/<part>/sources/raw/`.
Cause: the tool assumed one flat source folder. Fix: it reads every `sources/raw/` under the root and fails if one key names two files; break test added (21/21).

## [2026-12-19] win | Burgman's Leader playbook, first draft
6 jobs (choose who answers, word the question, run the rounds, combine or choose, weigh members, hand to Seed), 34 quotes from 5 sources, all checked word for word. Gaps marked OPEN: advice in words (not numbers), and his book. Free full texts so far: 5 papers + the interview; archives block programs (CORE key asked of Seed).

## [2026-12-19] failure | The corpus gate passed material we could not fetch
What went wrong: Burgman passed gate 2 on his public corpus, but this cloud session could fetch only 5 of 43 free papers (archives block programs; the book is paywalled). Seed: "he clearly passed all the requirements to get all the files".
Cause: the gate checked that material exists, not that our tools can get it. Fix: `_shared/hiring.md` rule 5 (count only fetched full texts; record N of M). Missing papers: 12 PDFs listed for Seed's PC.

## [2026-12-20] change | TreeHouse now loads its shared client rules from the engine (Seed chose this)
The app's seven rule blocks (voice, executive function, kit, vetting, hiring rubric, bottleneck gate, one owner per job) moved word for word into `_shared/client/`, marked draft. TreeHouse fetches them from `main` at start and falls back to its built-in copy. Each step's own instructions are still in the app's `app.js` until C06-C12. C02, C04, C05 stay open: the drafts still need the review those steps name.

## [2026-12-20] change | TreeHouse runs every step from stages/ (Seed: "make sure the ICM architecture is used")
All 16 prompts moved from the app into `stages/01_interview` ... `06_run` (one contract per stage, prompts/ per AI call), output shapes into `_shared/client/`. TreeHouse reads the pipeline, the contracts, and only what each names; checked: the prompt it sends is byte-identical to the old app's, live and from its saved copy. Client record kept on the device as `clients/<goal>/` files with a diary; the guide gets the profile and last 5 diary entries. Fresh-AI review fixed: route from AGENTS.md, root-relative paths, harness rule, library input. Open: one check per stage as a script (review items 6-8), slots described as record fields.
