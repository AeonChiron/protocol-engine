# 04 Core - memory system

Principle: **each kind of memory needs exactly one home, one moment it is written, one way it is read, and one check.** Every system above is strong where it enforces that for one kind of memory, and weak where it tries to cover all kinds.

| Requirement | Best served by |
|---|---|
| R1 persist | plain files + git (ICM, Anthropic) |
| R2 load little | ICM contracts; claude-mem layered recall; Letta core block |
| R3 traceable | Karpathy immutable sources; ICM quote check; source tag on each fact |
| R4 now vs before | Graphiti dated facts; Beads supersedes |
| R5 one home | ICM |
| R6 safe change | Anthropic flip-only list + git; claude-mem approve/reject |
| R7 learn | Karpathy lint + file back; claude-mem suggested rules |
| R8 readable | Basic Memory format |
| R9 private | claude-mem private tags; separate private repo |
