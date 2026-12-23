"""Say in seconds which exact limits and calibration flows a candidate equation meets.  Guide: reports/turbmom_ops/proving_ground.md.

    python tools/proving_ground.py tools/proving_ground_examples/mixing_length.py
    python tools/proving_ground.py my_law.py --no-count          # a repeat of a formula already counted

No scored row and no score is read.  The table is not a score: no total, no ranking.  A clean sheet is not evidence for a law.
"""
import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import numpy as np  # noqa: E402

from turbmom import pg_shear, pg_wall  # noqa: E402
from turbmom.pg_core import NOT_HERE, Candidate, Row  # noqa: E402

COUNT_FILE = ROOT / "proving_ground_count.txt"
TITLE = dict(EXACT="EXACT (limits every law must meet)", CALIBRATION="CALIBRATION flows (no scored row, no twin of one)",
             HINT="HINT, never a pass: may kill a form, never sets a constant")


def run(path, row_profiles=False, superpipe=False):
    """(candidate, rows, flows tried, guard log)"""
    cand = Candidate(path)
    rows, flows, log = [], [], []
    with np.errstate(all="ignore"):
        shear = cand.has_shear
        if shear:
            try:
                pg_shear.Model(cand).start(pg_shear.ISO, 0.25)
            except pg_shear.NotTestable as e:
                shear = False
                rows.append(Row("EXACT", "homogeneous part", NOT_HERE, str(e)))
            except Exception:                                   # the checks below say what broke
                pass
        if cand.transport:
            rows.append(Row("EXACT", "wall part", NOT_HERE, f"a wall law that carries {cand.transport}: only algebraic laws are run so far"))
        if cand.has_wall:
            rows += pg_wall.exact(cand)
        if shear:
            rows += pg_shear.exact(cand)
        if cand.has_wall:
            got, _ = pg_wall.calibration(cand, log.append, row_profiles, superpipe)
            rows += got
            flows += ["channel 5186", "pipe x4", "boundary layer x3"]
            if superpipe:
                flows += [f"SUPERPIPE x{len(pg_wall.superpipe())}"]
            if row_profiles:
                flows += ["channel ROW PROFILES x4"]
        if shear:
            got, _ = pg_shear.calibration(cand)
            rows += got
            flows += ["homogeneous shear", "decay"]
            got, _ = pg_shear.hint(cand)
            rows += got
            flows += ["rotating shear (hint)"]
    return cand, rows, flows, log


def count_of(flows):
    """flows as SPEC section 9 counts them: each profile is one flow"""
    return sum(int(f.split(" x")[1]) if " x" in f else 1 for f in flows)


def register_line(cand, flows):
    return f"proving ground: {cand.name} [{cand.digest}] x {', '.join(flows)}: M = {count_of(flows)}"


def report(cand, rows, flows, proves=True):
    out = [f"PROVING GROUND: {cand.name}  (file {cand.path.name}, {cand.digest})"]
    out.append("constants: " + ("; ".join(f"{k} = {v[0]} ({v[1]})" for k, v in cand.declared.items()) or "none declared"))
    group = None
    for r in rows:
        if r.group != group:
            group = r.group
            out += ["", TITLE[group]]
        out.append(f"  {r.check:<52} {r.verdict:<15} {r.detail}")
        if proves and r.proves:
            out.append(f"  {'':<52} {'':<15} {r.proves}")
    if not cand.has_wall:
        out += ["", "Not tried: every wall flow and the wall limits (" + ("see above" if cand.transport else "no wall()") + ")."]
    if not cand.has_shear:
        out += ["", "Not tried: homogeneous shear, decay and the rotation hint (no shear_rate())."]
    out += ["", register_line(cand, flows)]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("candidate")
    ap.add_argument("--short", action="store_true", help="leave out the line under each exact check that says what it proves and what not")
    ap.add_argument("--row-profiles", action="store_true", help="also read, a priori, channel profiles at scored rows' Reynolds numbers")
    ap.add_argument("--superpipe", action="store_true", help="also compare friction with the Superpipe surveys between its rows")
    ap.add_argument("--guard", action="store_true", help="print the row guard's line for every wall solve")
    ap.add_argument("--count-file", default=str(COUNT_FILE))
    ap.add_argument("--no-count", action="store_true", help="do not append the register line to the count file")
    args = ap.parse_args(argv)
    cand, rows, flows, log = run(args.candidate, args.row_profiles, args.superpipe)
    print(report(cand, rows, flows, not args.short))
    if args.guard:
        print("\n".join([""] + log))
    if not args.no_count:
        with open(args.count_file, "a") as f:
            f.write(register_line(cand, flows) + "\n")


if __name__ == "__main__":
    main()
