"""Convergence and sensitivity of the PSE peak N on the Schuabb et al. (2025) cone, 400 kHz.

Varied one at a time about the production settings of schuabb_pse_nfactor.py
(curvature on, dp/dx kept, N = 100, y_max = 15 y99, V taper at 4 y99, start at 0.4 x_I):
  - marching step dx (dp/dx kept: 4, 2, 1, 0.5 mm; dp/dx dropped: 1, 0.5, 0.25 mm),
  - Chebyshev points N (80, 100, 140) and domain height (10, 15, 20 y99), at dx = 1 mm,
  - V taper centre (3, 4, 6 y99) and PSE start station (0.6, 0.4, 0.3 x_I, plus x_I itself).
Reported: peak N of wall pressure, and its location. JSON output alongside.
"""
import os

for _k in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from hyptran import pse  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.cone_meanflow import ConeMeanFlow  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.nfactor import branch_I, find_second_mode, follow  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

F = 400e3
LST_KW = dict(N=100, ymax_factor=15.0)
BASE = dict(dx=1e-3, dpdx=True, N=100, ymax=15.0, vcut=4.0, start=0.4)
CASES = (
    [("dx", dict(dx=d)) for d in (4e-3, 2e-3, 1e-3, 0.5e-3)]
    + [("dx, dp/dx dropped", dict(dx=d, dpdx=False)) for d in (1e-3, 0.5e-3, 0.25e-3)]
    + [("N", dict(N=n)) for n in (80, 140)]
    + [("y_max / y99", dict(ymax=y)) for y in (10.0, 20.0)]
    + [("V taper / y99", dict(vcut=v)) for v in (3.0, 6.0)]
    + [("start / x_I", dict(start=s)) for s in (1.0, 0.6, 0.3)]
)


def setup():
    gas = PerfectGas()
    edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
    return edge, similarity_profile(edge.M, edge.T, 298.0, gas)


def start_alpha(frac):
    edge, prof = setup()
    a = find_second_mode(prof, edge, F, 0.2, **LST_KW)
    xI, aI = branch_I(prof, edge, F, 0.2, a, **LST_KW)
    return frac, xI, follow(prof, edge, F, xI, aI, frac * xI, **LST_KW)


def run(label, over, starts):
    p = {**BASE, **over}
    edge, prof = setup()
    xI, a0 = starts[p["start"]]
    mf = ConeMeanFlow(prof, edge, lref=1e-3, v_cutoff=p["vcut"])
    opts = pse.PSEOptions(curvature=True, dpdx=p["dpdx"], N=p["N"], ymax_factor=p["ymax"])
    x0 = p["start"] * xI
    al, v, grid = pse.lst_start(mf, F, x0, a0, opts)
    t0 = time.time()
    m = pse.march(mf, F, np.arange(x0, 0.3, p["dx"]), al, v[: 5 * (opts.N + 1)], grid, opts)
    N, xp = m.peak("pw")
    return dict(label=label, params=p, peakN=N, x_peak=xp, n_dx_violations=m.n_dx_violations,
                warnings=m.warnings, seconds=time.time() - t0)


def main():
    t0 = time.time()
    fracs = sorted({c[1].get("start", BASE["start"]) for c in CASES} | {BASE["start"]})
    with ProcessPoolExecutor(max_workers=6) as ex:
        starts = {fr: (xI, a) for fr, xI, a in ex.map(start_alpha, fracs)}
        cases = [("baseline", {})] + CASES
        res = list(ex.map(run, *zip(*[(lab, ov, starts) for lab, ov in cases])))
    base = res[0]["peakN"]
    print(f"400 kHz, curved PSE, baseline {BASE}: peak N_pw = {base:.3f} at {res[0]['x_peak']:.3f} m")
    for r in res[1:]:
        key = {k: v for k, v in r["params"].items() if v != BASE[k]}
        print(f"  {r['label']:<20} {key}: N = {r['peakN']:.3f} at {r['x_peak']:.3f} m  "
              f"(change {r['peakN'] - base:+.3f}; dx violations {r['n_dx_violations']})")
    dxk = {r["params"]["dx"]: r["peakN"] for r in res if r["label"] in ("baseline", "dx")}
    dxd = {r["params"]["dx"]: r["peakN"] for r in res if r["label"] == "dx, dp/dx dropped"}
    rich_k = 2 * dxk[0.5e-3] - dxk[1e-3]
    rich_d = 2 * dxd[0.25e-3] - dxd[0.5e-3]
    print(f"Richardson (first order): dp/dx kept (1, 0.5 mm) {rich_k:.3f}; dp/dx dropped (0.5, 0.25 mm) {rich_d:.3f}")
    print(f"[{time.time() - t0:.0f} s]")
    (HERE / "schuabb_pse_convergence.json").write_text(json.dumps(
        dict(f=F, baseline=BASE, results=res, richardson=dict(dpdx_kept=rich_k, dpdx_dropped=rich_d)),
        default=float, indent=1))


if __name__ == "__main__":
    main()
