"""SKETCH, SCREEN-GRADE (sketch lane; never evidence): the pi-only closure with the exact near-wall limit imposed.

    python validation/turbmom_sketch_baumert_wall.py     # -> turbmom_sketch_baumert_wall.log

Note, derivation of sigma_nu = 1/3 and written prediction, committed before this script ran:
reports/turbmom_ops/sketches/baumert_wall_limit.md.  Decisive test: the log-law intercept B at channel Re_tau 5200 on
the ladder's two wall-normal grids; inside 4.5 to 5.7 on both = run the ladder next, outside = closed.
The constants dictionary komega.W06 is overridden inside this process only; komega.solve's new key 'sn' is absent by
default (default path shown bit-identical below).
"""
import hashlib
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import komega, rans1d  # noqa: E402

PI = np.pi
KAPPA = 1.0 / np.sqrt(2.0 * PI)
BEFORE_BY_CLASS = ("d4b788274564a273",     # SHA-256 prefix of U, channel Re_tau 550, model 2006, n 600, at 5d25071 (before the edit):
                   "24eddb109393d66b")     # AVX-512 (numpy X86_V4, OpenBLAS SkylakeX) / AVX2 (X86_V3, Haswell); the bits depend on the class


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("SKETCH, SCREEN-GRADE. Sketch lane only: never evidence, never on the scoreboard, the README or a result.")
    r = komega.solve("channel", 550.0, model="2006", yp=rans1d.grid(550.0, n=600, yp_first=0.05))
    h = hashlib.sha256(np.ascontiguousarray(r["U"]).tobytes()).hexdigest()[:16]
    BEFORE = h if h in BEFORE_BY_CLASS else BEFORE_BY_CLASS[0]
    P(f"default bit-identity (Wilcox 2006, channel Re_tau 550, n 600): before the edit {BEFORE}, now {h}: "
      f"{'IDENTICAL' if h == BEFORE else 'DIFFERENT'}")
    if h != BEFORE:
        raise SystemExit("default path changed")
    b = 1.0 / PI**2
    P("")
    P("| sigma_nu | grid | B | spread in window | k exponent at the wall | eps y^2/(2 nu k), node 5 | k+ at y+ 260 | "
      "Ub+ | iterations |")
    P("|---|---|---|---|---|---|---|---|---|")
    out = {}
    for sn, tag in ((1.0, "1 (earlier sketch, control: B 2.606/2.605)"), (1.0 / 3.0, "1/3 (exact wall limit)")):
        komega.W06.clear()
        komega.W06.update(a=0.5, b=b, bs=b, s=1.0, ss=1.0, sd=0.0, sn=sn)
        for n, y1 in ((600, 0.05), (1200, 0.025)):
            yp = rans1d.grid(5200.0, n=n, yp_first=y1)
            r = komega.solve("channel", 5200.0, model="2006", yp=yp)
            y, U, k, w = r["yp"], r["U"], r["k"], r["w"]
            m = (y >= 100) & (y <= 520)
            d = U[m] - np.log(y[m]) / KAPPA
            B = float(np.mean(d))
            mexp = float(np.log(k[8] / k[4]) / np.log(y[8] / y[4]))
            ratio = float(b * k[5] * w[5] * y[5] ** 2 / (2.0 * k[5]))
            out[(sn, n)] = B
            P(f"| {tag} | n {n}, y1+ {y1} | {B:.3f} | {float(np.ptp(d)):.3f} | {mexp:.3f} | {ratio:.3f} | "
              f"{float(np.interp(260.0, y, k)):.3f} | {float(r['Ub']):.3f} | {r['iters']} |")
    P("")
    B1, B2 = out[(1.0 / 3.0, 600)], out[(1.0 / 3.0, 1200)]
    conv = abs(B1 - B2) <= 0.02 * abs(B2)
    ok = conv and all(4.5 <= x <= 5.7 for x in (B1, B2))
    P(f"sigma_nu = 1/3: B = {B1:.3f} (n 600), {B2:.3f} (n 1200); two grids within 2%: {conv}; pass window 4.5 to 5.7.")
    P("OUTCOME: " + ("INSIDE the window: the ladder step 2 is run next." if ok else
                     "OUTSIDE the window: closed, negative."))
    P("SKETCH, SCREEN-GRADE: none of these numbers is evidence.")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
