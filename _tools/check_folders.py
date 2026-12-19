"""Check folder shape: every lookup has a stated route (rules in _shared/folders.md).

    python -I _tools/check_folders.py [ROOT]

Fails when: a folder with >7 files or any subfolder has no router (CONTEXT.md, _index.md or
AGENTS.md); a router states no route (no table row, no Inputs, no named command); a folder holds
>30 files and is not a searched shelf; a working .md file is over 32 KB. Exempt: .git, sources/ (looked up by citation key),
__pycache__, and folders whose router says "search with" (a searched shelf). Exit 1 on any failure.
"""
import os, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
ROUTERS = ("CONTEXT.md", "_index.md", "AGENTS.md")
SKIP = {".git", "__pycache__"}
ROUTE = re.compile(r"^\s*\|.*\|\s*$|^#+\s*Inputs|search with|`python[^`]*`|\]\([^)]+\)", re.M | re.I)
MAX_FILES, MAX_BYTES, NEED_ROUTER = 30, 32_000, 7

def exempt(rel):
    parts = rel.parts
    # sources/ is looked up by citation key (method step 2), never browsed
    return any(p in SKIP for p in parts) or "sources" in parts

def main():
    bad = []
    for d, subs, files in os.walk(ROOT):
        subs[:] = [s for s in subs if s not in SKIP and not s.startswith(".")]
        p = Path(d)
        rel = p.relative_to(ROOT)
        if exempt(rel):
            subs[:] = []
            continue
        files = [f for f in files if not f.startswith(".")]
        routers = [f for f in files if f in ROUTERS]
        text = "".join((p / r).read_text(encoding="utf-8", errors="ignore") for r in routers)
        searched = "search with" in text.lower()
        visible_subs = [s for s in subs if not (s == "sources" and not any((p / s).glob("*.md")))]
        if (len(files) > NEED_ROUTER or visible_subs) and not routers:
            bad.append(f"{rel or '.'}: {len(files)} files, {len(visible_subs)} subfolders, no router")
        elif routers and not ROUTE.search(text):
            bad.append(f"{rel or '.'}: router states no route (table, Inputs, link or command)")
        if len(files) > MAX_FILES and not searched:
            bad.append(f"{rel or '.'}: {len(files)} files; split by topic or make it a searched shelf")
        for f in files:
            if f.endswith(".md") and (p / f).stat().st_size > MAX_BYTES:
                bad.append(f"{rel / f}: {(p / f).stat().st_size // 1000} KB; split it")
    for b in bad:
        print("fail:", b)
    print("pass" if not bad else f"{len(bad)} folder problems (rules: _shared/folders.md)")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
