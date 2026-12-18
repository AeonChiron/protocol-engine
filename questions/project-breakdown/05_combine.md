# Frame to Combine - project breakdown (short run)

Requirements: R1 nothing missing, nothing extra · R2 each step small enough to do right in one go · R3 each step checked · R4 order clear, only ready steps shown · R5 the plan improves itself safely.

| System (all SUMMARY, 2026-12-18) | Core | Best job | Limit |
|---|---|---|---|
| Work Breakdown Structure (PMI) | deliverable tree; "100% rule": children cover all of the parent, nothing more | R1 | says nothing about checking |
| GTD next action (Allen) | every item ends in a concrete next physical action | R2 for people | no dependencies |
| MAKER, Cognizant https://arxiv.org/abs/2511.09030 (2025-11) | split until each step is one reliable move; vote per step; throw away confused outputs instead of fixing them; zero errors over 1M steps | R2, R3 | tested on one puzzle with a known strategy, not open-ended work |
| AlphaEvolve, Google DeepMind (2025-05; FT interview 2026-11-30) | generate variants, score them with an automatic checker, keep the best, repeat; 23% faster kernel, ~1% less Gemini training time | R5 | only works where an automatic score exists; DeepMind says it is "far from a full loop" and keeps human oversight |
| Beads | dependencies; only ready work shown | R4 | database |

Principle: **a step is small enough when one session can finish it and one check can prove it; a part can improve itself only once it has a score it cannot fool.**

Hybrid (written as `_shared/breakdown.md`): WBS tree for completeness -> leaves sized like MAKER/GTD (one session, one output, one check) -> Beads ready list -> AlphaEvolve loop only on parts with an automatic score, with Seed approving rule changes.
