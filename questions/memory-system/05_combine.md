# 05 Combine - memory system

The hybrid is written as the rule file [_shared/memory.md](../../_shared/memory.md). Ideas borrowed, no software installed.

| Kind | Owner | Borrowed pieces |
|---|---|---|
| Rules | ICM | approve/reject proposals (claude-mem); contradiction scan before release (Beads rules audit); end-to-end tests (Anthropic), re-run at every session start |
| Expert knowledge | ICM bundle-from-sources | Karpathy wiki (immutable raw, index, log, lint, file back); ICM always-load layer = card (Letta dropped: its design is not in any saved source) |
| Now | Anthropic harness | Beads ready/defer; ICM always-load layer = the profile; Basic Memory labelled lines; Graphiti dates + supersede |
| History | Karpathy log | claude-mem session summary; Beads compaction (originals archived) |
| Learning | Karpathy file-back | claude-mem suggested rules, Seed approves |

Clashes and their rules:
1. Karpathy lets the AI rewrite freely; ICM wants a check per step -> the AI writes, `quotes.py` checks every quote, a person spot-checks 3 notes per batch.
2. ICM plain markdown vs Anthropic JSON -> JSON only for `steps.json`; reason: the AI is less likely to rewrite it, and `check_steps.py` enforces flip-only.
3. Beads database -> idea only: `depends_on`, `defer_until`, `next.py`.
4. claude-mem summaries pile up -> diary never read for decisions; compacted entries archived, not deleted.
5. Karpathy files lessons straight in -> lessons go to `_meta/proposals.md`; Seed approves.
6. Anthropic writes the whole list up front -> steps change only at a review.
7. Git per session needs a repo -> private GitHub repo (Seed, Q6, 2026-12-18).
