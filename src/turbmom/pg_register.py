"""Proving ground: the committed register of everything tried.  One line per file state and command, appended by the tool.

full    digest of the candidate and every module of this repository it imports
form    the same with every number and string taken out and NAME and CONSTANTS dropped: new constants are not a new form
M       flows whose data the run read (0 for the exact checks alone)
"""
from __future__ import annotations

import ast
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTER = ROOT / "reports/turbmom_ops/proving_ground_register.csv"
CONTROLS = ROOT / "tools/proving_ground_examples"      # published models and deliberate failures: not held to one evaluation a form
FIELDS = ("full", "form", "name", "mode", "switches", "M", "flows")


class Refused(RuntimeError):
    """the tool will not run this"""


def _modules(path):
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            names, level = [a.name for a in node.names], 0
        elif isinstance(node, ast.ImportFrom):
            base, level = node.module or "", node.level
            names = [base] + [f"{base}.{a.name}".strip(".") for a in node.names]
        else:
            continue
        for name in filter(None, names):
            rel = Path(*name.split(".")).with_suffix(".py")
            for root in ([path.parents[level - 1]] if level else [path.parent, ROOT / "src", ROOT / "tools"]):
                if (root / rel).is_file():
                    yield (root / rel).resolve()
                    break


def files(candidate):
    """the candidate and the repository's modules it imports, directly or through them"""
    seen, todo = [], [Path(candidate).resolve()]
    while todo:
        path = todo.pop()
        if path not in seen:
            seen.append(path)
            todo += list(_modules(path))
    return [seen[0]] + sorted(seen[1:])


class _Form(ast.NodeTransformer):
    def visit_Constant(self, node):
        if isinstance(node.value, bool) or node.value is None:
            return node
        return ast.copy_location(ast.Constant(value="" if isinstance(node.value, (str, bytes)) else 0), node)


def _form(source):
    tree = ast.parse(source)
    body = []
    for node in tree.body:
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if all(isinstance(t, ast.Name) and t.id in ("NAME", "CONSTANTS") for t in targets):
                continue
        if isinstance(node, ast.ImportFrom):
            node.names = [a for a in node.names if (a.asname or a.name) != "CONSTANTS"]
            if not node.names:
                continue
        body.append(node)
    tree.body = body
    return ast.dump(_Form().visit(tree), annotate_fields=False)


def digests(candidate):
    full, form = hashlib.sha256(), hashlib.sha256()
    for path in files(candidate):
        full.update(path.read_bytes() + b"\0")
        form.update(_form(path.read_text()).encode() + b"\0")
    return full.hexdigest()[:12], form.hexdigest()[:12]


def committed(candidate):
    """True when the candidate and what it imports are tracked by git and unchanged"""
    paths = files(candidate)
    if not all(p.is_relative_to(ROOT) for p in paths):
        return False
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a, "--", *map(str, paths)], capture_output=True).returncode == 0
    return git("ls-files", "--error-unmatch") and git("diff", "--quiet", "HEAD")


def read(register):
    path = Path(register)
    if not path.exists():
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def total(register):
    return sum(int(r["M"]) for r in read(register))


def check_evaluate(candidate, register):
    """raises Refused unless the calibration errors of this file may be shown"""
    if not committed(candidate):
        raise Refused("evaluate: commit the candidate (with its constants) and every module it imports first")
    if Path(candidate).resolve().is_relative_to(CONTROLS):
        return
    full, form = digests(candidate)
    other = [r for r in read(register) if r["mode"] == "evaluate" and r["form"] == form and r["full"] != full]
    if other:
        raise Refused(f"evaluate: the calibration errors of this form were already shown (register: {other[0]['name']}, {other[0]['full']}); "
                      "new constants are not a new form")


def record(register, full, form, name, mode, switches, m, flows):
    """append one line unless this very file state was already recorded for this command; returns True when new"""
    rows = read(register)
    if any(r["full"] == full and r["mode"] == mode and r["switches"] == switches for r in rows):
        return False
    path = Path(register)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        if not rows and (not path.exists() or path.stat().st_size == 0):
            w.writeheader()
        w.writerow(dict(full=full, form=form, name=name, mode=mode, switches=switches, M=m, flows=flows))
    return True
