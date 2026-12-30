"""Which validation scripts use a changed module or data file, though neither they nor their logs changed?  CI's push run doesn't replay those
(reports/turbmom_ops/ci.md); whoever merges does.

  python tools/affected_scripts.py [BASE]        # changes since BASE (default origin/main), one line per changed file
  python tools/affected_scripts.py [BASE] --names    # the scripts only, for: python tools/verify_logs.py $(...)

A script uses a module of src/turbmom, tools or validation if it imports it, directly or through others, and a data file if a string in it or in one of
those modules names the file or its directory under data/.  A module loaded by its name as a string counts if the name has an underscore ("b1d_rows_map").
Not seen: a path or name put together from pieces.  It can name a script that a change doesn't reach: it knows files, not functions.
"""
import ast
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("validation", "src", "tools")


def _reads(path, root):
    """(modules of the repository it imports, strings in it)"""
    try:
        tree = ast.parse(path.read_text(errors="replace"))
    except SyntaxError:
        return set(), set()
    names, strings = set(), set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            names |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            base = "turbmom" + (f".{n.module}" if n.module else "") if n.level else n.module or ""
            names |= {base} | {f"{base}.{a.name}" for a in n.names}
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and len(n.value) < 300:
            strings.add(n.value)
    found = {p for s in strings if "_" in s and s.isidentifier() for p in [root / "src/turbmom" / f"{s}.py", root / "tools" / f"{s}.py",
             root / "validation" / f"{s}.py"] if p.is_file()}
    for name in names:
        rel = name.replace(".", "/") + ".py"
        found |= {p for folder in FOLDERS for p in [root / folder / rel] if p.is_file()}
    return found, strings


def users(changed, root=ROOT):
    """{changed file: scripts with a log that use it}"""
    seen = {}

    def read(path):
        if path not in seen:
            seen[path] = _reads(path, root)
        return seen[path]

    out = {f: [] for f in changed}
    for script in sorted((root / "validation").glob("turbmom*.py")):
        if not script.with_suffix(".log").is_file():
            continue
        closure, todo = set(), [script]
        while todo:
            p = todo.pop()
            if p not in closure:
                closure.add(p)
                todo += read(p)[0]
        strings = set().union(*(read(p)[1] for p in closure))
        for f in changed:
            if f.endswith(".py") and root / f in closure - {script}:
                out[f].append(script.name)
            elif f.startswith("data/") and f.count("/") >= 2:
                folder, name = f.split("/")[1], Path(f).name
                if any(folder in s for s in strings) and (not f.endswith((".csv", ".dat", ".txt", ".json")) or any(name in s or "{" in s or "*" in s or s.rstrip("/").endswith(folder) for s in strings)):
                    out[f].append(script.name)
    return out


def changed_since(base):
    diff = lambda *a: subprocess.run(["git", "diff", "--name-only", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    files = set(diff(f"{base}...HEAD")) | set(diff("HEAD"))
    touched = {Path(f).name.split(".")[0] + ".py" for f in files if f.startswith("validation/")}
    return sorted(f for f in files if f.startswith(("src/turbmom/", "tools/", "data/", "validation/")) and not f.endswith((".md", ".log")) and (f.startswith("data/") or f.endswith(".py"))), touched


def main(argv):
    base = next((a for a in argv if not a.startswith("--")), "origin/main")
    files, touched = changed_since(base)
    found = {f: [s for s in names if s not in touched] for f, names in users(files).items()}
    every = sorted({s for names in found.values() for s in names})
    if "--names" in argv:
        print("\n".join(f"validation/{s}" for s in every))
        return 0
    for f, names in found.items():
        if names:
            print(f"{f}: {len(names)} scripts: " + ", ".join(n[8:-3] for n in names[:6]) + (" ..." if len(names) > 6 else ""))
    print(f"{len(every)} scripts use what changed since {base} and are not replayed by CI's push run: python tools/verify_logs.py --jobs 3 "
          f"$(python tools/affected_scripts.py {base} --names)" if every else f"no script outside CI's push run uses what changed since {base}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
