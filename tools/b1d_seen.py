#!/usr/bin/env python3
"""B1D seen marking (design section 5.2): which B1D flows have been referenced by our own work.

A flow is "seen" when any committed file in the searched scope references any of its data directories, by path or
by directory name.  Conservative: a mention counts.  Covers every line and every rule of ours.

Searched: validation/, src/, tests/, reports/turbmom_results/, reports/turbmom_derivations.md,
reports/turbmom_ops/lines/ (sketches included), reports/turbmom_ops/ideas/, reports/turbmom_ops/judge/.
Excluded because they name every directory by construction: the design, inventory_*, survey_*, rubric_1d.md,
reports/turbmom_ops/b1d/, and the B1D tools themselves (tools/b1d_*.py and validation/turbmom_b1d_*).
One reading beyond the text (for the GATE): the judge's own B1D reports (reports/turbmom_ops/judge/b1d_*) are also
excluded, because they list every directory for the same reason.

    python -I tools/b1d_seen.py            # writes reports/turbmom_ops/b1d/seen.json, prints the files per flow
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rows  # noqa: E402  (flow -> data directories)

SCOPE = ["validation/", "src/", "tests/", "reports/turbmom_results/", "reports/turbmom_derivations.md",
         "reports/turbmom_ops/lines/", "reports/turbmom_ops/ideas/", "reports/turbmom_ops/judge/"]
EXCLUDE_PREFIX = ["reports/turbmom_ops/b1d/", "tools/b1d_", "validation/turbmom_b1d_", "reports/turbmom_ops/judge/b1d_",
                  "reports/turbmom_ops/benchmark_1d_design.md", "reports/turbmom_ops/rubric_1d.md"]
EXCLUDE_NAME = re.compile(r"(^|/)(inventory_|survey_)")
TEXT_SUFFIX = {".py", ".md", ".log", ".json", ".txt", ".csv", ".sh", ".yml", ".yaml", ".toml", ".mmd", ".dat", ""}
OUT = ROOT / "reports" / "turbmom_ops" / "b1d" / "seen.json"


def committed_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    files = []
    for f in out:
        if not any(f == s or f.startswith(s) for s in SCOPE):
            continue
        if any(f.startswith(p) for p in EXCLUDE_PREFIX) or EXCLUDE_NAME.search(f):
            continue
        if Path(f).suffix.lower() not in TEXT_SUFFIX or not (ROOT / f).is_file():
            continue
        files.append(f)
    return sorted(files)


def dir_patterns(d):
    """path form and bare-name form, with identifier boundaries so 'rough_wall' does not match 'rough_wall_transitional'."""
    forms = {d, d.split("/")[-1]}
    return [re.compile(r"(?<![A-Za-z0-9_])" + re.escape(x) + r"(?![A-Za-z0-9_])") for x in sorted(forms)]


def main():
    files = committed_files()
    texts = {f: (ROOT / f).read_text(errors="replace") for f in files}
    result = {}
    for flow, spec in b1d_rows.FLOWS.items():
        dirs = spec["dirs"] + spec.get("band_only", [])
        hits = {}
        for d in dirs:
            pats = dir_patterns(d)
            for f, t in texts.items():
                if any(p.search(t) for p in pats):
                    hits.setdefault(f, []).append(d)
        result[flow] = dict(seen=bool(hits), directories=dirs, n_files=len(hits),
                            files={f: sorted(set(ds)) for f, ds in sorted(hits.items())})
    bydir = {}
    dirs = {d for spec in b1d_rows.FLOWS.values() for d in spec["dirs"] + spec.get("band_only", [])}
    for d in sorted(dirs):
        pats = dir_patterns(d)
        n = [f for f, t in texts.items() if any(p.search(t) for p in pats)]
        bydir[d] = dict(seen=bool(n), n_files=len(n))
    doc = dict(by_directory=bydir, scope=SCOPE, excluded_prefixes=EXCLUDE_PREFIX, files_searched=len(files), flows=result)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(doc, indent=1))
    print(f"files searched: {len(files)}")
    for flow, r in result.items():
        print(f"{flow:22s} {'SEEN' if r['seen'] else 'not seen':8s} {r['n_files']:4d} files")
        for f in list(r["files"])[:12]:
            print(f"      {f}  [{', '.join(r['files'][f])}]")
        if r["n_files"] > 12:
            print(f"      (+{r['n_files'] - 12} more; full list in seen.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
