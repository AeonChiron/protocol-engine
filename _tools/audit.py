"""Scan the engine's rules for the same rule stored twice and for rules that clash; list orphan pages.

    python -I _tools/audit.py [--threshold 0.6]

Method borrowed from Beads `bd rules audit` (questions/memory-system/sources/raw/beads-rules.go, MIT):
keywords = words minus stop words; two rules share scope when keyword overlap (Jaccard) >= 0.3;
they clash when an action word sits in one rule's "do" and the other's "don't"; they are
merge candidates (stored twice) at overlap >= 0.6. Our change: rules here are sentences, not
**Do:**/**Don't:** blocks, so a sentence with a negation counts as a "don't"; plural -s is dropped.
Diary headings must use a type listed in _shared/memory.md.\nOrphans (Karpathy wiki lint): a page no other page links to. Warning only.
A script finds candidates; a person or a separate AI call decides each one. A pair judged fine
goes in _meta/audit-reviewed.txt as "<first 60 chars of A> || <first 60 chars of B>".
Exit 1 when a clash or a merge candidate is found.
"""
import re, sys, itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULE_FILES = ["AGENTS.md", "CONTEXT.md", "method/CONTEXT.md", "_meta/schema.md"] + \
    sorted(str(p.relative_to(ROOT)) for p in (ROOT / "_shared").glob("*.md"))
STOP = set("the a is to for and or in of it that this with be not do don't use when before after should "
           "must always never an are as at by from has have if on was were will you your".split())
NEG = re.compile(r"\b(never|not|no|don't|cannot|can't|nothing|none|without)\b", re.I)
WORD = re.compile(r"[a-z][a-z'-]+")

def words(s):
    out = []
    for w in WORD.findall(s.lower()):
        if w in STOP or len(w) < 2: continue
        if w.endswith("s") and not w.endswith("ss") and len(w) > 3: w = w[:-1]
        out.append(w)
    return out

def sentences(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for line in text.splitlines():
        t = line.strip()
        if not t or t.startswith("#"): continue
        t = re.sub(r"`[^`]*`", " ", t)
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
        for s in re.split(r"(?<=[.;:])\s+|\s*\|\s*", t):
            if len(words(s)) >= 3:
                yield s.strip(" -*|")

def jac(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else 0.0

def main():
    th = float(sys.argv[sys.argv.index("--threshold") + 1]) if "--threshold" in sys.argv else 0.6
    rules = [(f, s, words(s), bool(NEG.search(s))) for f in RULE_FILES if (ROOT / f).exists() for s in sentences(f)]
    reviewed = set()
    rv = ROOT / "_meta" / "audit-reviewed.txt"
    if rv.exists():
        reviewed = {l.strip() for l in rv.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
    clashes, dups = [], []
    for (fa, sa, ka, na), (fb, sb, kb, nb) in itertools.combinations(rules, 2):
        if fa == fb: continue
        if f"{sa[:60]} || {sb[:60]}" in reviewed: continue
        score = jac(ka, kb)
        if score >= th:
            dups.append((score, fa, sa, fb, sb))
        elif score >= 0.3 and na != nb and set(ka) & set(kb):
            clashes.append((score, fa, sa, fb, sb))
    pages = [p for p in ROOT.rglob("*.md") if not {"sources", ".git", "_templates", "_archive"} & set(p.relative_to(ROOT).parts)]
    linked = set()
    for p in pages:
        for m in re.finditer(r"\]\(([^)#\s]+)", p.read_text(encoding="utf-8", errors="replace")):
            linked.add((p.parent / m.group(1)).resolve())
    orphans = [str(p.relative_to(ROOT)) for p in pages if p.resolve() not in linked
               and p.name not in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "_index.md")]
    mem = (ROOT / "_shared/memory.md").read_text(encoding="utf-8")
    m = re.search(r"Types: ([a-z, ]+)\.", mem)
    allowed = {t.strip() for t in m.group(1).split(",")} if m else set()
    badtypes = []
    for log in ROOT.glob("projects/*/log.md"):
        for h in re.findall(r"^## \[\d{4}-\d\d-\d\d\] (\w+) \|", log.read_text(encoding="utf-8"), re.M):
            if h not in allowed:
                badtypes.append(f"{log.relative_to(ROOT)}: diary type '{h}' is not in _shared/memory.md")
    for b in sorted(set(badtypes)):
        print("type?", b)
    for s, fa, sa, fb, sb in sorted(clashes, reverse=True):
        print(f"clash? ({s:.2f}) {fa}: {sa[:80]}\n            {fb}: {sb[:80]}")
    for s, fa, sa, fb, sb in sorted(dups, reverse=True):
        print(f"twice? ({s:.2f}) {fa}: {sa[:80]}\n            {fb}: {sb[:80]}")
    for o in orphans:
        print(f"orphan (warning): {o}")
    print(f"{len(rules)} rule sentences in {len(RULE_FILES)} files: {len(clashes)} possible clashes, {len(dups)} stored twice, {len(orphans)} orphans")
    sys.exit(1 if clashes or dups or badtypes else 0)

if __name__ == "__main__":
    main()
