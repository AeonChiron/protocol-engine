"""Try to break the engine's memory on a throwaway copy; each test plants one failure and expects a tool to catch it.

    python -I _tools/break_tests.py

Prints PASS/FAIL per test and exits 1 if any test fails. Add a test whenever a new failure is found
(AGENTS.md rule 6), so the same cause can never slip through twice.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
PY = sys.executable

def run(root, *args):
    p = subprocess.run([PY, "-I", *args], cwd=root, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()

def fresh():
    d = Path(tempfile.mkdtemp()) / "e"
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns(".git"))
    subprocess.run(["git", "init", "-q"], cwd=d)
    return d

def steps(root):
    p = root / "projects/engine-rebuild/steps.json"
    return p, json.loads(p.read_text(encoding="utf-8"))

def t_title_edit(r):
    p, d = steps(r); old = r / "old.json"; shutil.copy(p, old)
    d["steps"][10]["title"] += " (edited)"; p.write_text(json.dumps(d))
    return run(r, "_tools/check_steps.py", "projects/engine-rebuild", "--against", str(old))[0] != 0

def t_done_before_dependency(r):
    p, d = steps(r); ids = {s["id"]: s for s in d["steps"]}
    s = next(s for s in d["steps"] if any(not ids[k].get("done") for k in s.get("depends_on", [])))
    s.update(done=True, done_on="2026-12-18", evidence="AGENTS.md"); p.write_text(json.dumps(d))
    return run(r, "_tools/check_steps.py", "projects/engine-rebuild")[0] != 0

def t_done_without_evidence(r):
    p, d = steps(r); ids = {s["id"]: s for s in d["steps"]}
    s = next(s for s in d["steps"] if not s.get("done") and all(ids[k].get("done") for k in s.get("depends_on", [])))
    s.update(done=True, done_on="2026-12-18"); p.write_text(json.dumps(d))
    return run(r, "_tools/check_steps.py", "projects/engine-rebuild")[0] != 0

def t_done_with_failed_check(r):
    p, d = steps(r); ids = {s["id"]: s for s in d["steps"]}
    s = next(s for s in d["steps"] if not s.get("done") and all(ids[k].get("done") for k in s.get("depends_on", [])))
    (r / "projects/engine-rebuild/checks/x.md").write_text("fail: test did not run\n")
    s.update(done=True, done_on="2026-12-18", evidence="projects/engine-rebuild/checks/x.md"); p.write_text(json.dumps(d))
    return run(r, "_tools/check_steps.py", "projects/engine-rebuild")[0] != 0

def t_deferred_hidden(r):
    p, d = steps(r); s = next(s for s in d["steps"] if not s.get("done"))
    s["defer_until"] = "2999-01-01"; s["depends_on"] = []; p.write_text(json.dumps(d))
    return f"{s['id']}" not in run(r, "_tools/next.py", "projects/engine-rebuild")[1].split("Ready now:")[-1]

def t_broken_link(r):
    (r / "_shared/breakdown.md").unlink()
    return run(r, "_tools/links.py")[0] != 0

def t_quote_altered(r):
    f = r / "questions/memory-system/03_study.md"
    f.write_text(f.read_text().replace('"Load only what the step needs."', '"Load everything the step needs."'))
    return run(r, "_tools/check_study.py", "questions/memory-system")[0] != 0

def t_cut_drops_negation(r):
    f = r / "questions/memory-system/03_study.md"
    f.write_text(f.read_text().replace("(karpathy-llm-wiki) for raw sources",
        '(karpathy-llm-wiki) for raw sources; "the LLM reads from them but ... modifies them" (karpathy-llm-wiki)'))
    return run(r, "_tools/check_study.py", "questions/memory-system")[0] != 0

def t_study_from_memory(r):
    f = r / "questions/memory-system/03_study.md"
    f.write_text(f.read_text() + "| NewSys | remembered mechanism | x | y | measured |\n")
    return run(r, "_tools/check_study.py", "questions/memory-system")[0] != 0

def t_clashing_rules(r):
    with open(r / "_shared/breakdown.md", "a") as f: f.write("\n- Diary entries may be used to make decisions.\n")
    return run(r, "_tools/audit.py")[0] != 0

def t_rule_stored_twice(r):
    with open(r / "_shared/breakdown.md", "a") as f: f.write("\n- Read a record's CONTEXT.md first and update it last.\n")
    return run(r, "_tools/audit.py")[0] != 0

def t_unknown_diary_type(r):
    with open(r / "projects/engine-rebuild/log.md", "a") as f: f.write("\n## [2026-12-19] musing | x\n")
    return run(r, "_tools/audit.py")[0] != 0

def t_private_leak(r):
    (r / "personal/seed").mkdir(parents=True); (r / "personal/seed/x.md").write_text("x")
    return run(r, "_tools/privacy.py")[0] != 0

def t_unlisted_source_copy(r):
    d = r / "questions/memory-system/sources/raw"; (d / "someone-book.md").write_text("full text")
    return run(r, "_tools/privacy.py")[0] != 0

def t_private_tag(r):
    (r / "_shared/x.md").write_text("a <private>secret</private> b")
    return run(r, "_tools/privacy.py")[0] != 0

def t_locked_line_removed(r):
    g = ["git", "-c", "safe.directory=*", "-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(g + ["add", "-A"], cwd=r, capture_output=True)
    subprocess.run(g + ["commit", "-qm", "t"], cwd=r, capture_output=True)
    f = r / "projects/engine-rebuild/CONTEXT.md"
    lines = f.read_text().splitlines()
    i = next(i for i, l in enumerate(lines) if "(said, as of" in l)
    lines[i] = lines[i].replace("(said, as of", "(assumed, as of")
    f.write_text("\n".join(lines))
    return run(r, "_tools/locked.py")[0] != 0

def t_folder_without_route(r):
    d = r / "library/someone/concepts"; d.mkdir(parents=True)
    for i in range(8): (d / f"c{i}.md").write_text("x")
    return run(r, "_tools/check_folders.py")[0] != 0

def t_oversized_file(r):
    (r / "_shared/huge.md").write_text("word " * 8000)
    return run(r, "_tools/check_folders.py")[0] != 0

def t_source_key_twice(r):
    for part in ("library/x/works/a/p1", "library/x/works/a/p2"):
        d = r / part / "sources/raw"; d.mkdir(parents=True); (d / "same-2020.md").write_text("text")
    return run(r, "_tools/quotes.py", "library/x")[0] != 0

def t_session_load_small(r):
    n = sum(len((r / f).read_text()) for f in ["AGENTS.md", "projects/engine-rebuild/CONTEXT.md", "_shared/memory.md"])
    return n / 4 < 8000

def t_clean_copy_passes(r):
    return all(run(r, *a)[0] == 0 for a in [("_tools/links.py",), ("_tools/check_steps.py", "projects/engine-rebuild"),
               ("_tools/audit.py",), ("_tools/privacy.py",), ("_tools/locked.py",), ("_tools/check_folders.py",), ("_tools/check_study.py", "questions/memory-system")])

TESTS = [v for k, v in list(globals().items()) if k.startswith("t_")]

def main():
    fails = 0
    for t in TESTS:
        ok = t(fresh())
        fails += not ok
        print(("PASS" if ok else "FAIL"), t.__name__[2:].replace("_", " "))
    print(f"{len(TESTS) - fails}/{len(TESTS)} pass")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
