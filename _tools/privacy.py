"""Check what git would push for private material. Run before every push.

    python -I _tools/privacy.py [--private-repo]

Fails on: files under personal/ or clients/, and any file under a sources/raw/ folder that is not
listed with an open license in _meta/public-sources.txt, while the remote is public (pass --private-repo only once the repo is really private); text inside <private> tags; any email address
except noreply@anthropic.com; any phrase in _meta/keep-out.txt (that file stays local: it is in
.gitignore, because listing the phrases would publish them). Exit 1 on any hit.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIVATE_DIRS = re.compile(r"^(personal|clients)/")
RAW = re.compile(r"(^|/)sources/raw/")
TAG = re.compile(r"(?<!`)<private>")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[A-Za-z]{2,})+\b")
OK_EMAIL = {"noreply@anthropic.com"}

def main():
    private_repo = "--private-repo" in sys.argv
    files = subprocess.run(["git", "-c", "safe.directory=*", "ls-files", "-co", "--exclude-standard"],
                           cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    ko_path = ROOT / "_meta" / "keep-out.txt"
    keep_out = [l.strip() for l in ko_path.read_text(encoding="utf-8").splitlines()
                if l.strip() and not l.startswith("#")] if ko_path.exists() else []
    ko = [re.compile(r"(?<!\w)" + re.escape(p) + r"(?!\w)", re.I) for p in keep_out]
    allow_path = ROOT / "_meta" / "public-sources.txt"
    allowed = {l.split("=")[0].strip() for l in allow_path.read_text(encoding="utf-8").splitlines()
               if "=" in l and not l.startswith("#")} if allow_path.exists() else set()
    problems = []
    for f in filter(None, files):
        if RAW.search(f) and f not in allowed and not private_repo:
            problems.append(f"{f}: full source copy not listed in _meta/public-sources.txt with an open license")
            continue
        if f == "_meta/keep-out.txt":
            problems.append("_meta/keep-out.txt would be pushed: add it to .gitignore")
            continue
        if PRIVATE_DIRS.search(f) and not private_repo:
            problems.append(f"{f}: private folder, and the repo is not marked private")
            continue
        p = ROOT / f
        if not p.is_file() or p.suffix in {".png", ".jpg", ".zip", ".pdf"}:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if TAG.search(text) and not f.startswith("_tools/"):
            problems.append(f"{f}: contains a <private> block")
        for e in set(EMAIL.findall(text)) - OK_EMAIL:
            if not e.endswith(("example.com", "example.org")):
                problems.append(f"{f}: email address {e}")
        for rx in ko:
            if rx.search(text):
                problems.append(f"{f}: a keep-out phrase")
                break
    for pr in problems:
        print("fail:", pr)
    print("pass" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()
