#!/usr/bin/env python3
"""Print the steps that are ready now: not done, every dependency done, not deferred past today.

    python -I _tools/next.py projects/<slug> [--all]

--all also lists blocked and deferred steps with the reason. Standard library only.
"""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from steps_lib import load  # noqa: E402


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    path, data = load(argv[0])
    show_all = "--all" in argv
    today = datetime.date.today().isoformat()
    steps = {s["id"]: s for s in data.get("steps", [])}
    ready, waiting = [], []
    for s in data.get("steps", []):
        if s.get("done"):
            continue
        blockers = [d for d in s.get("depends_on", []) if not steps.get(d, {}).get("done")]
        defer = s.get("defer_until")
        if blockers:
            waiting.append((s, "waits on " + ", ".join(blockers)))
        elif defer and defer > today:
            waiting.append((s, "deferred to " + defer))
        else:
            ready.append(s)
    done = sum(1 for s in steps.values() if s.get("done"))
    print(f"{path.parent.name}: {done}/{len(steps)} done")
    print("Ready now:" if ready else "Nothing ready.")
    for s in ready:
        print(f"  {s['id']}  {s['title']}")
    if show_all and waiting:
        print("Waiting:")
        for s, why in waiting:
            print(f"  {s['id']}  {s['title']}  ({why})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
