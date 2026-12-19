# Breakdown - turning big work into small checked steps

Built with the method: [questions/project-breakdown](../questions/project-breakdown/CONTEXT.md).

1. **Tree first.** Split the goal into phases, each phase into the deliverables it must produce. A parent's children cover all of its work and nothing more.
2. **Leaf size.** A leaf step is one session's work with one output and one check that can fail. If it needs two outputs or "and then", split it.
3. **Order.** Each step names what must come first (`depends_on`), and can wait for a date (`defer_until`). Only ready steps are shown (`_tools/next.py`).
4. **Confused output.** If an output is far too long, off-format or contradicts its inputs, discard it and redo the step; do not patch it.
5. **Self-improvement.** A part may improve itself (try variants, score, keep the best) only once it has an automatic score it cannot game (a test set, a checker, a held-out answer set). The person approves any rule change that comes out of it.
6. **Re-plan only at a review.** New, removed or reordered steps happen at a review, logged in the diary. A real blocker (a step cannot be done as written, or the person's situation changed) calls a review at once; if the bottleneck itself changed, go back to diagnosis instead of forcing the plan.
