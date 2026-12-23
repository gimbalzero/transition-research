"""Say in seconds which exact limits a candidate equation meets, and once per form how it does on the calibration flows.
Guide: reports/turbmom_ops/proving_ground.md.

    python tools/proving_ground.py my_law.py                  # development: exact checks only, no data read; repeat at will
    python tools/proving_ground.py evaluate my_law.py         # calibration errors: the file must be committed; once per form

Every run is written to the committed register reports/turbmom_ops/proving_ground_register.csv, and every output quotes its
total M.  No scored row and no score is read.  The table is not a score.  A clean sheet is not evidence for a law.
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

from turbmom import pg_register, pg_shear, pg_wall  # noqa: E402
from turbmom.pg_core import NOT_HERE, Candidate, Row  # noqa: E402

TITLE = dict(EXACT="EXACT  (MISSED = a theorem broken; \"differs\" = an expectation, not a theorem)",
             CALIBRATION="CALIBRATION flows",
             WARNING="ROTATION WARNING  (kills nothing, sets nothing)")


def run(path, evaluate=False, row_profiles=False, superpipe=False, register=pg_register.REGISTER):
    """(candidate, rows, record, guard log); record says what went into the register"""
    cand = Candidate(path)
    if (row_profiles or superpipe) and not evaluate:
        raise pg_register.Refused("--row-profiles and --superpipe belong to evaluate")
    rows, log, flows, m = [], [], [], 0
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
        if evaluate:
            pg_register.check_evaluate(path, register)
            if cand.has_wall:
                n = len(pg_wall.flows()) + (len(pg_wall.superpipe()) if superpipe else 0) + (4 if row_profiles else 0)
                flows.append("wall profiles" + (" + Superpipe" if superpipe else "") + (" + ROW PROFILES" if row_profiles else ""))
                m += n
            if shear:
                flows.append("plain shear, 3 histories, decay, rotating shear")
                m += 6
        full, form = pg_register.digests(path)
        switches = " ".join(s for s, on in (("row-profiles", row_profiles), ("superpipe", superpipe)) if on)
        mode = "evaluate" if evaluate else "exact"
        new = pg_register.record(register, full, form, cand.name, mode, switches, m, "; ".join(flows))     # before any data is read
        record = dict(full=full, form=form, M=m, new=new, total=pg_register.total(register),
                      superpipe=superpipe or any("superpipe" in r["switches"] and r["form"] == form for r in pg_register.read(register)))
        if cand.transport:
            rows.append(Row("EXACT", "wall part", NOT_HERE, f"a wall law that carries {cand.transport}: only algebraic laws are run so far"))
        if cand.has_wall:
            rows += pg_wall.exact(cand)
        if shear:
            rows += pg_shear.exact(cand)
        if evaluate:
            if cand.has_wall:
                rows += pg_wall.calibration(cand, log.append, row_profiles, superpipe)[0]
            if shear:
                rows += pg_shear.calibration(cand)[0]
                rows += pg_shear.hint(cand)[0]
    return cand, rows, record, log


def report(cand, rows, record, evaluate, proves=True):
    out = [f"PROVING GROUND: {cand.name}  (file {cand.path.name}, {record['full']}, form {record['form']})"]
    out.append("constants: " + ("; ".join(f"{k} = {v[0]} ({v[1]})" for k, v in cand.declared.items()) or "none declared"))
    group = None
    for r in rows:
        if r.group != group:
            group = r.group
            out += ["", TITLE[group]]
        out.append(f"  {r.check:<52} {r.verdict:<17} {r.detail}")
        if proves and r.proves:
            out.append(f"  {'':<52} {'':<17} {r.proves}")
    if not evaluate:
        out += ["", "Development run: exact checks only.  Calibration errors: `evaluate`, once per form, with the file committed."]
    if not cand.has_wall:
        out += ["", "Not tried: every wall flow and the wall limits (" + ("see above" if cand.transport else "no wall()") + ")."]
    if not cand.has_shear:
        out += ["", "Not tried: homogeneous shear, decay and the rotation warning (no shear_rate())."]
    out += ["", f"A law developed here has these as calibration rows: {pg_wall.declared_rows(record['superpipe'])}.",
            f"register: this run M = {record['M']} ({'new' if record['new'] else 'already counted'}); total M in the register = {record['total']}",
            "MISSED under EXACT rejects nothing by itself: confirm it by hand first (guide, Verdicts)"]
    if any(r.group == "WARNING" for r in rows):
        out.append("seen: rotating homogeneous shear")
    return "\n".join(out)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    evaluate = argv[:1] == ["evaluate"]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("candidate")
    ap.add_argument("--short", action="store_true", help="leave out the line under each exact check that says what it proves and what not")
    ap.add_argument("--register", default=str(pg_register.REGISTER), help="for tests; work that counts uses the committed one")
    if evaluate:
        ap.add_argument("--row-profiles", action="store_true", help="also read, a priori, channel profiles at scored rows' Reynolds numbers")
        ap.add_argument("--superpipe", action="store_true", help="also compare friction with the Superpipe surveys between its rows")
        ap.add_argument("--guard", action="store_true", help="print the row guard's line for every wall solve")
    args = ap.parse_args(argv[1:] if evaluate else argv)
    try:
        cand, rows, record, log = run(args.candidate, evaluate, getattr(args, "row_profiles", False), getattr(args, "superpipe", False),
                                      args.register)
    except (pg_register.Refused, PermissionError, ValueError) as e:
        sys.exit(f"refused: {e}")
    print(report(cand, rows, record, evaluate, not args.short))
    if getattr(args, "guard", False):
        print("\n".join([""] + log))


if __name__ == "__main__":
    main()
