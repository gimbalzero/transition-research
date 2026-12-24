"""B1D free shear: the error in S itself on the manufactured k-omega sets (judge's condition E).

The jets, the plane wake and the mixing layer at r = 0, fields "partial" and "high" (stress limiter switching or
dominating), and SST "high" on the plane wake; source over 4096 points per control volume, n = 400 * 2^(k/6),
k = 0..18.  S_exact: jets f = cos^2(pi eta / 2) has f = 1/2 at eta = 1/2; mixing layer, the width between U* = 0.1 and
0.9 of (1 + sin(pi eta / 2)) / 2, times (1 + r) / (2 (1 - r)); wake, the manufactured eigenvalue.
"""
import os
import sys
from functools import partial as bind
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
sys.path.insert(0, str(ROOT / "tools"))
import turbmom_b1d_solver_free_mms_limiters as B  # noqa: E402
import turbmom_b1d_solver_free_mms2 as C  # noqa: E402
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_free as free  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402
b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)

B.volume_average = bind(B.volume_average, sub=4096)
NS = [2 * int(round(200 * 2 ** (k / 6))) for k in range(19)]
CASES = [(f, "kw", s) for f in ("plane_jet", "round_jet", "plane_wake", "mixing_r0") for s in ("partial", "high")]
CASES += [("plane_wake", "sst", "high")]
EXACT = dict(plane_jet=0.5, round_jet=0.5, plane_wake=B.S_WAKE, mixing_r0=0.5 * (4 / np.pi) * np.arcsin(0.8))


def error(form, model, fieldset, n, ev):
    """|S / S_exact - 1| of the manufactured solve on n intervals; None if Newton did not converge."""
    kind, L = B.FORMS[form][0], B.FORMS[form][3]
    layer = B.Manufactured(form, model, n, ev)
    exact = {name: ev("n" if name == "nt" else name, 0, layer.x).copy() for name in layer.names}
    end = np.array([L])
    edge = free.Edge(omega=ev("w", 0, end)[0], k=ev("k", 0, end)[0], nt=ev("n", 0, end)[0])
    U, g = exact, ({"S": B.S_WAKE} if kind == "wake" else {})
    ok, _ = layer.newton(U, g, edge, tol=1e-10, cfl=1e8, maxit=200)
    if not ok:
        return None
    S = g["S"] if kind == "wake" else layer.measure(U)[0]
    return abs(S / EXACT[form] - 1)


def one(case):
    form, model, fieldset = case
    np.seterr(all="ignore")
    ev = B.evaluator(C.partial(form) if fieldset == "partial" else B.fields(form, fieldset))
    errors = [error(form, model, fieldset, n, ev) for n in NS]
    good = [(n, e) for n, e in zip(NS, errors) if e is not None]
    octaves = []
    for lo in (400, 800, 1600):
        inside = [e for n, e in good if lo <= n <= 2 * lo]
        octaves.append(f"{lo}-{2 * lo}: {max(inside):.1e}" if inside else f"{lo}-{2 * lo}: none")
    order = -np.polyfit(np.log([n for n, _ in good]), np.log([e for _, e in good]), 1)[0]
    lost = len(NS) - len(good)
    return (f"{form:10s} {model:3s} {fieldset:7s} worst |dS/S| by octave  " + "  ".join(octaves)
            + f"  order {order:4.2f}" + (f"  ({lost} grids not converged)" if lost else ""))


def main():
    print("error in S, manufactured sets" + tag())
    with Pool(int(os.environ.get("B1D_WORKERS", "1"))) as pool:
        for line in pool.imap(one, CASES):
            print(line, flush=True)


if __name__ == "__main__":
    main()
