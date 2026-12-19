"""Validation scripts and the turbmom package import only the standard library, the pinned packages
(requirements-turbmom.txt) and the repository's own modules. An unpinned import replays here but fails on a clean CI
runner (turbmom_r96/r97_mixing imported pandas: nightly FAIL, reports/turbmom_ops/nightly_drift.md)."""
import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# import name -> pinned distribution; mpmath is installed by the sympy pin (its declared dependency)
IMPORT_NAME = {"numpy": "numpy", "scipy": "scipy", "sympy": "sympy", "matplotlib": "matplotlib", "pytest": "pytest",
               "mpmath": "sympy"}
SKIP_DIRS = {".venv", ".git", "sources", "node_modules"}


def _pinned():
    out = set()
    for ln in (ROOT / "requirements-turbmom.txt").read_text().splitlines():
        spec = ln.partition("#")[0].strip()
        if spec:
            out.add(spec.split("==")[0].strip().lower())
    return out


def _local_modules():
    names = set()
    for p in ROOT.rglob("*.py"):
        if SKIP_DIRS & set(p.relative_to(ROOT).parts):
            continue
        names.add(p.stem)
        names.add(p.parent.name)          # packages (turbmom, hyptran, ...)
    return names


def _imports(path):
    mods = set()
    for n in ast.walk(ast.parse(path.read_text(), str(path))):
        if isinstance(n, ast.Import):
            mods |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module:
            mods.add(n.module.split(".")[0])
    return mods


def test_validation_and_package_imports_are_pinned():
    pinned, local = _pinned(), _local_modules()
    files = sorted((ROOT / "validation").glob("turbmom*.py")) + sorted((ROOT / "src" / "turbmom").rglob("*.py"))
    bad = []
    for f in files:
        for m in sorted(_imports(f)):
            if m in sys.stdlib_module_names or m in local:
                continue
            if IMPORT_NAME.get(m) in pinned:
                continue
            bad.append(f"{f.relative_to(ROOT)}: import {m} (not pinned in requirements-turbmom.txt)")
    assert bad == [], "\n".join(bad)
