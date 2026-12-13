"""Result 111, configuration I2xy: I2y grids and I2x steps together, caps as R1, interpolated edge read, for every
Result 61 ZPG/APG job with a cell where |d(I2y, B')| + |d(I2x, B')| > 1% (R106's rule, B' = I1).  Vf' = I2xy for
those cells only; the other cells of the same job keep Vf' = B' + (I2y - B') + (I2x - B') (their I2xy values are
printed).

    python validation/turbmom_r111_I2xy.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_classify_common as K  # noqa: E402
import turbmom_r111_common as Q  # noqa: E402


def selected():
    J = {n: Q.load(n)["values"][Q.R61] for n in ("I1", "I2y", "I2x")}
    rows = {}
    for k in Q.R61_KEYS:
        b = J["I1"][k][0]
        if abs(K.d(k, J["I2y"][k][0], b)) + abs(K.d(k, J["I2x"][k][0], b)) > 0.01:
            kind, case = C.job_of(k)
            rows.setdefault(f"{Q.R61}|{kind}|{case}", []).append(k)
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    rows = selected()
    lines = ["", "4. I2xy cells (|d(I2y,B')| + |d(I2x,B')| > 1%), by job"]
    lines += [f"   {jk}: {', '.join(v)}" for jk, v in sorted(rows.items())] or ["   none"]
    cfg, mult, out = Q.run_cfg("I2xy", lambda c, k, x: f"{c}|{k}|{x}" in rows, processes=a.jobs)
    Q.write("I2xy", cfg, mult, out, "Result 61 ZPG/APG, interpolated edge read, I2y grids and I2x steps together, caps as R1",
            extra_lines=lines, extra_json=dict(rows=rows))
