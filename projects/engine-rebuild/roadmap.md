# Roadmap - from here to the finished product

## The finished product
TreeHouse: a person talks to an animated guide. It finds their #1 bottleneck, real-expert councils (tested packs) work out the best way through it, and the person gets a plan and a calendar that adjusts as they go. Underneath is this folder: rules, the method, the expert library and each client's memory, which any AI can run. Free hosting, the user's own AI key, client data on their own device.

## Phases (percent = rough share of that phase's work done, as of 2026-12-18)

| # | Phase | Done when | % |
|---|---|---|---|
| A | Foundation: folder, method, memory, checks | built, cold-walked, repo private, two-week use passes | 70 |
| B | Agree the design: questions, plan, Seed's approval | plan approved (s9) | 20 |
| C | Move the client steps in: interview, roles, experts, options, plan, calendar, run | every old rule has one new home or a written cut (coverage ledger) | 0 |
| D | Expert library: scraping on Seed's PC, packs, the 20% test | first council's packs pass | 5 |
| E | Prove it: old vs new on the same cases, cold tests, another AI brand | new beats old, no lost rule | 5 |
| F | Pilot: business-direction case, then about 5 real people | protocols followed for 2 weeks | 0 |
| G | App: TreeHouse reads the folder, guide figure, calendar, own key, device storage, free hosting | a tester uses it end to end | 25 (prototype exists, built on the old design) |
| H | Learn: outcome scoreboard, proposals loop | first rule improved from real results | 0 |

Overall: about 15%. All 75 steps (A01-H04, broken down by [breakdown rules](../../_shared/breakdown.md)) are in [steps.json](steps.json); run `python -I _tools/next.py projects/engine-rebuild` for what is ready now.

Planned folder shapes for the stages, client records and expert packs: [shapes.md](shapes.md).
