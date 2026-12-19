"""Fail if a line recording what Seed said was edited or deleted since the last commit.

    python -I _tools/locked.py [REF]      (REF defaults to HEAD)

A locked line is any line containing "(said, as of". It may move (e.g. to ## History) but its words
must survive somewhere in the same file. Supersede, never overwrite. Exit 1 on any loss.
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = "(said, as of"

def git(*a):
    return subprocess.run(["git", "-c", "safe.directory=*", *a], cwd=ROOT, capture_output=True, text=True)

def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    files = git("ls-tree", "-r", "--name-only", ref).stdout.split()
    lost = []
    for f in files:
        if not f.endswith(".md"):
            continue
        old = git("show", f"{ref}:{f}").stdout
        locked = [l.strip() for l in old.splitlines() if MARK in l]
        if not locked:
            continue
        p = ROOT / f
        now = {l.strip() for l in p.read_text(encoding="utf-8").splitlines()} if p.exists() else set()
        lost += [f"{f}: {l[:90]}" for l in locked if l not in now]
    for l in lost:
        print("fail: locked line changed or removed:", l)
    print("pass" if not lost else f"{len(lost)} problem(s)")
    sys.exit(1 if lost else 0)

if __name__ == "__main__":
    main()
