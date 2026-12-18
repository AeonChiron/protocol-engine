# 03 Study - memory system

| System | Core mechanism | Best job | Fails / own limits | Evidence |
|---|---|---|---|---|
| ICM | numbered folders + one contract per step + load only what the step names | rules and step routing | real-time multi-agent, high concurrency (skill Guardrails) | practitioner report; paper has no controlled test, mostly Claude |
| Karpathy wiki | raw sources immutable; AI compiles and maintains a linked wiki; index + append-only log; lint pass; file answers back | knowledge that compounds | AI rewrites 10-15 pages per ingest without a check; "intentionally abstract" | practitioner report |
| Beads | dependency graph; `ready` = unblocked work; defer until date; compaction of closed work; prime injects memory at start | what to do next | needs a Dolt database; built for many agents at once | widely used, no study |
| Basic Memory | plain markdown entities: categorised observations + relations | readable facts a person can edit | single user; person curates | product, no study |
| claude-mem | observer notes each session; next session opens a compact layered index; rules suggested from behaviour, approved by the user; private tags stripped | session recall without bloat | Claude-centric plugin; summaries depend on a model | product, no study |
| Anthropic harness | start routine; progress file; JSON task list the AI may only flip; git commit per session; test as a user would | safe long work | written for coding | Anthropic engineering report |
| Letta | small always-loaded core memory block + searched archive | the compact profile | framework-heavy | research + product |
| Graphiti | facts carry valid-from/valid-to; contradicted facts are invalidated, not deleted | what is true now | needs a graph database | product |
| Baseline STATE.md | one file per goal | simple | mixes now, history and decisions; no checks | used in 1 real case |
