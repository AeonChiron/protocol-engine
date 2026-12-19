"""Check a question's 03_study.md: every system row quotes its saved source, and every quote matches.

    python -I _tools/check_study.py questions/<slug>

A row is a table line in 03_study.md (header and divider skipped). A row passes when it holds at
least one quote cited, or is marked SUMMARY (listed, but it cannot own a job), "..." (key position) whose key is a file in that record's sources/raw/.
Then quotes.py checks the quotes themselves. Prints pass or fail lines; exit 1 on fail.
"""
import re, subprocess, sys
from pathlib import Path

QUOTE = re.compile(r'"([^"\n]+?)"\s*\(([A-Za-z0-9_.-]+)(?:\s+[^)]*)?\)')

def main():
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    rec = Path(sys.argv[1])
    study = rec / "03_study.md"
    raw = rec / "sources" / "raw"
    keys = {p.stem for p in raw.glob("*") if p.is_file()} if raw.exists() else set()
    alias = rec / "_meta" / "sources.txt"
    if alias.exists():
        keys |= {l.split("=")[0].strip() for l in alias.read_text(encoding="utf-8").splitlines() if "=" in l and not l.lstrip().startswith("#")}
    problems = []
    if not study.exists():
        problems.append("no 03_study.md")
    else:
        rows = [l for l in study.read_text(encoding="utf-8").splitlines()
                if l.startswith("|") and not re.match(r"^\|[\s|:-]+\|$", l)]
        rows = rows[1:]  # header
        if not rows:
            problems.append("03_study.md has no system rows")
        for r in rows:
            name = r.strip("|").split("|")[0].strip()[:40]
            cited = [m.group(2) for m in QUOTE.finditer(r.replace("\u201c", '"').replace("\u201d", '"'))]
            if not cited and "SUMMARY" in r:
                print(f"note: row '{name}' is SUMMARY only: it may not own a job until its source is saved")
            elif not cited:
                problems.append(f"row '{name}': no quote from a saved source (or mark it SUMMARY)")
            for k in cited:
                if k not in keys:
                    problems.append(f"row '{name}': source key '{k}' is not in sources/raw/")
    q = subprocess.run([sys.executable, "-I", str(Path(__file__).parent / "quotes.py"), str(rec)],
                       capture_output=True, text=True)
    if q.returncode != 0:
        problems.append("quotes.py failed:\n" + q.stdout.strip())
    if problems:
        for p in problems: print("fail:", p)
        sys.exit(1)
    print("pass")

if __name__ == "__main__":
    main()
