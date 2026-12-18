#!/usr/bin/env python3
"""Check a steps.json. Exit 1 on any problem.

    python -I _tools/check_steps.py projects/<slug> [--against OLD.json] [--review]

Always checks: unique ids, every dependency exists, no cycles, a done step has done_on and all
its dependencies done, dates are YYYY-MM-DD.
--against OLD.json (e.g. the last committed version): in a normal session only `done` and
`done_on` may change; adding, removing or editing steps fails unless --review is given.
Standard library only.
"""
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from steps_lib import load  # noqa: E402

FLIP = {"done", "done_on"}


def is_date(v):
    try:
        datetime.date.fromisoformat(v)
        return True
    except (TypeError, ValueError):
        return False


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    path, data = load(argv[0])
    steps = data.get("steps", [])
    errors = []
    ids = [s.get("id") for s in steps]
    if len(ids) != len(set(ids)):
        errors.append("duplicate ids")
    by_id = {s.get("id"): s for s in steps}
    for s in steps:
        sid = s.get("id")
        if not s.get("title"):
            errors.append(f"{sid}: no title")
        for d in s.get("depends_on", []):
            if d not in by_id:
                errors.append(f"{sid}: depends on missing {d}")
        if s.get("done"):
            if not is_date(s.get("done_on")):
                errors.append(f"{sid}: done but done_on is not a date")
            for d in s.get("depends_on", []):
                if d in by_id and not by_id[d].get("done"):
                    errors.append(f"{sid}: done before its dependency {d}")
        if s.get("defer_until") and not is_date(s["defer_until"]):
            errors.append(f"{sid}: defer_until is not a date")
    # cycles
    state = {}

    def visit(n, trail):
        if state.get(n) == 1:
            errors.append("cycle: " + " -> ".join(trail + [n]))
            return
        if state.get(n) == 2 or n not in by_id:
            return
        state[n] = 1
        for d in by_id[n].get("depends_on", []):
            visit(d, trail + [n])
        state[n] = 2

    for n in by_id:
        visit(n, [])
    if "--against" in argv:
        old_path = argv[argv.index("--against") + 1]
        with open(old_path, encoding="utf-8") as f:
            old = {s["id"]: s for s in json.load(f).get("steps", [])}
        if "--review" not in argv:
            if set(old) != set(by_id):
                errors.append("steps added or removed outside a review")
            for sid, s in by_id.items():
                o = old.get(sid)
                if o is None:
                    continue
                for k in set(o) | set(s):
                    if k not in FLIP and o.get(k) != s.get(k):
                        errors.append(f"{sid}: '{k}' changed outside a review")
    for e in errors:
        print("fail:", e)
    print("pass" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
