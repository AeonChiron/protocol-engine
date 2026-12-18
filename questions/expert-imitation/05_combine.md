# 05 Combine - expert imitation

Written as the rule file [_shared/expert-packs.md](../../_shared/expert-packs.md): raw sources, dated Q&A pairs, a one-page card, a test.

Clashes and their rules:
1. Long chronological context (fewest contradictions) vs ICM's ~8k-token step limit -> the card is the compressed long view, each line tied to a quote; each member runs in its own call, so its pulled pairs do not crowd other members.
2. Fine-tuning (best style) vs fewer contradictions -> no fine-tuning; style is out of scope.
3. Summary personas work as well as full ones vs "never paraphrase an expert" -> the card may summarise, but every line cites a pulled quote that `quotes.py` verifies.
