"""Result 112 (copy of the Result 106 script, Result 52 column, turbmom_r112_* files), configuration R2xy (marched rows only): y and step refined together (R2y grids and R2x steps), caps
as R1, for every marched job with a row where |d(R2y,B)| + |d(R2x,B)| > 1% (turbmom_r112_classify_common).  Vf = R2xy for
those rows only; the other rows of the same job keep Vf = B + (R2y - B) + (R2x - B) (their R2xy values are printed).

    python validation/turbmom_r112_R2xy.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_run_common as RN  # noqa: E402
import turbmom_r112_classify_common as K  # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    D = K.Data()
    rows, sel = {}, set()
    for col in C.COLS:
        for key in C.ROWKEYS:
            if D.v("R0", col, key) is not None and D.r2xy_row(col, key):
                jk, _ = D.job("R0", col, key)
                rows.setdefault(jk, []).append(key); sel.add(jk)
    lines = ["", "4. R2xy rows (|d(R2y,B)| + |d(R2x,B)| > 1%), by job"]
    lines += [f"   {jk}: {', '.join(v)}" for jk, v in sorted(rows.items())] or ["   none"]
    RN.run_config("R2xy", lambda c, k, x: RN.jkey(c, k, x) in sel, "y and step refined together, caps as R1",
                  processes=a.jobs, extra_lines=lines, extra_json=dict(rows=rows))


if __name__ == "__main__":
    main()
