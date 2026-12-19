# Hiring - engine additions to the rubric

The rubric itself (H0-H8) is `grand-protocol-runtime/protocol-engine/references/hiring.md` in the project files, outside this repo, until it is migrated. These rules add to it, each learned from a real run:

1. **Longlist breadth.** The longlist spans at least three independent groups (no shared lab, co-authors or family), found by searching the method names and the seat's decisions, not only the authors of papers already saved. (Leader run 2026-12-19: first list covered three labs only.)
2. **Second rater.** Tier 2 seats get a second rater: a fresh AI that sees the evidence but not rater 1's scores. Raters more than 1 point apart on more than 2 criteria: rewrite the anchors.
3. **Conflicts include ties to seated members**: family, close co-authors, and anyone whose work the member would audit. A conflicted person cannot chair.
4. **Every score cites a dated source**; facts not checked are marked ASSUMED or UNVERIFIED, and counter-evidence is recorded beside the evidence.
5. **Reachable corpus.** The corpus gate counts only material our tools can actually get in full text, tried before the gate is passed: `_tools/fetch_paper.py` (Europe PMC, PLOS, CORE), `_tools/fetch_transcript.py` (talks), or PDFs Seed saves. Record "N works fetched of M listed". Existing but blocked material (archives that block programs, paywalls) does not count until fetched. (Leader run 2026-12-19: Burgman passed on what exists; 5 of 43 free papers could be fetched.)
