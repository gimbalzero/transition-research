"""Linear PSE N-factors on the Schuabb et al. (2025) Mach 8 cone vs their Fig. 4.

Digitised Fig. 4 peak N (planar slow acoustic forcing; DNS ~ linear PSE), +-0.1, Rn = 0.05 mm:
    f (kHz):   300        350        400        450        500
    peak N:    7.75       6.45       5.4        4.65       3.95
    at x (m):  ~0.35      ~0.25      ~0.19      ~0.15      ~0.105
Our mean flow is a sharp cone (similarity profile, Mangler; nonparallel terms from
hyptran.cone_meanflow). Pre-set pass criterion: peak N (wall pressure) within +-0.3 at all five
frequencies.

Method: the LST second mode is tracked upstream to its lower neutral point x_I (branch I) and
on to 0.4 x_I, where the PSE march starts from the LST eigenfunction. N is counted from the
minimum of the PSE amplitude (the PSE's own neutral point), which lies upstream of x_I:
nonparallel growth starts before the parallel branch I, and starting at x_I loses ~0.6 in N
(see validation/schuabb_pse_convergence.py). Implicit Euler, dp/dx kept (dx > 1/alpha_r is
checked at every step), curvature on. Implicit Euler is first order in dx and only reaches its
asymptotic range below ~1 mm here, so each case is marched at dx = 1.2 and 0.6 mm (0.6 mm is
the smallest step with dx > 1/alpha_r at 300 kHz) and the peak N is Richardson-extrapolated
(2 N_0.6 - N_1.2). Cross-check: the same with dp/dx dropped (Li & Malik), which has no step
limit, at 0.6 and 0.3 mm; the spread between the two extrapolations is the discretisation
uncertainty quoted. Convergence study: validation/schuabb_pse_convergence.py. The planar case (curvature off)
is run too, to split the change from LST into nonparallel and transverse-curvature parts.
LST reference values are read from validation/schuabb_nfactor.json.

Runtime: about 10 minutes with 5 worker processes (single-threaded BLAS each).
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

REF = {300: (7.75, 0.35), 350: (6.45, 0.25), 400: (5.4, 0.19), 450: (4.65, 0.15), 500: (3.95, 0.105)}
X_SEARCH = {300: 0.3, 350: 0.2, 400: 0.2, 450: 0.12, 500: 0.12}   # unstable stations (as in LST run)
DXS = (1.2e-3, 0.6e-3)
DXS_DROP = (0.6e-3, 0.3e-3)     # dp/dx-dropped cross-check
START = 0.4            # PSE start station / x_I
X_END = 0.6
BAND = 0.3
LST_KW = dict(N=100, ymax_factor=15.0)
MEASURES = ("pw", "umax", "energy")


def setup():
    gas = PerfectGas()
    edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
    return edge, similarity_profile(edge.M, edge.T, 298.0, gas)


def start(fk):
    edge, prof = setup()
    f = fk * 1e3
    a = find_second_mode(prof, edge, f, X_SEARCH[fk], **LST_KW)
    xI, aI = branch_I(prof, edge, f, X_SEARCH[fk], a, **LST_KW)
    a0 = follow(prof, edge, f, xI, aI, START * xI, **LST_KW)
    return fk, xI, aI, a0


def run(fk, xI, aI, a0, dx, curvature, dpdx=True):
    edge, prof = setup()
    mf = ConeMeanFlow(prof, edge, lref=1e-3)
    opts = pse.PSEOptions(curvature=curvature, dpdx=dpdx, N=100, ymax_factor=15.0)
    x0 = START * xI
    al, v, grid = pse.lst_start(mf, fk * 1e3, x0, a0, opts)
    xs = np.arange(x0, X_END, dx)
    t0 = time.time()
    m = pse.march(mf, fk * 1e3, xs, al, v[: 5 * (opts.N + 1)], grid, opts)
    Nraw = m.N("pw", from_min=False)
    x_min = float(m.x[int(np.argmin(Nraw[: int(np.argmax(Nraw)) + 1]))])
    res = dict(f_kHz=fk, dx=dx, curvature=curvature, dpdx=dpdx, seconds=time.time() - t0, warnings=m.warnings,
               n_dx_violations=m.n_dx_violations, x_pse_neutral=x_min,
               peak={k: m.peak(k) for k in MEASURES})
    if dx == min(DXS) and dpdx:
        stride = max(1, int(round(2e-3 / dx)))
        res["curve"] = dict(x=m.x[::stride].tolist(), N_pw=m.N("pw")[::stride].tolist(),
                            N_umax=m.N("umax")[::stride].tolist(), N_energy=m.N("energy")[::stride].tolist(),
                            sigma=(-m.alpha.imag)[::stride].tolist(), alpha_r=m.alpha.real[::stride].tolist())
    return res


def main():
    t0 = time.time()
    lst = json.loads((HERE / "schuabb_nfactor.json").read_text())["results"]
    with ProcessPoolExecutor(max_workers=5) as ex:
        starts = {fk: (xI, aI, a0) for fk, xI, aI, a0 in ex.map(start, REF)}
        for fk, (xI, aI, a0) in starts.items():
            print(f"{fk} kHz: LST branch I at x = {xI:.4f} m (alpha L = {aI.real:.5f}); "
                  f"PSE start x = {START * xI:.4f} m", flush=True)
        jobs = [(fk, *starts[fk], dx, cv, True) for fk in REF for cv in (True, False) for dx in DXS]
        jobs += [(fk, *starts[fk], dx, True, False) for fk in REF for dx in DXS_DROP]
        runs = list(ex.map(run, *zip(*jobs)))
    out, allpass = {}, True
    print("\nPeak N (wall pressure unless noted), Richardson-extrapolated (dx = 1.2, 0.6 mm; dp/dx dropped: 0.6, 0.3 mm)")
    print(" f   | PSE curv     | PSE planar   | LST          | Fig.4 Rn0.05 | PSE-ref | PSE-LST | N_umax N_energy | no dp/dx | pass")
    for fk, (ref, xref) in REF.items():
        rec = dict(branch_I_x=starts[fk][0], branch_I_alphaL=[starts[fk][1].real, starts[fk][1].imag],
                   ref=ref, x_ref=xref, LST=dict(peakN=lst[str(fk)]["peakN"], x_peak=lst[str(fk)]["x_peak"]))
        for cv, dp, dxs, key in ((True, True, DXS, "curved"), (False, True, DXS, "planar"),
                                 (True, False, DXS_DROP, "curved_no_dpdx")):
            rs = {r["dx"]: r for r in runs if r["f_kHz"] == fk and r["curvature"] == cv and r["dpdx"] == dp}
            c, fn = rs[dxs[0]], rs[dxs[1]]
            ext = {k: 2 * fn["peak"][k][0] - c["peak"][k][0] for k in MEASURES}
            rec[key] = dict(extrapolated=ext, x_peak=fn["peak"]["pw"][1],
                            x_pse_neutral=fn["x_pse_neutral"],
                            n_dx_violations=sum(r["n_dx_violations"] for r in rs.values()),
                            by_dx={str(d): r["peak"] for d, r in rs.items()},
                            warnings=sum((r["warnings"] for r in rs.values()), []),
                            curve=fn.get("curve"))
        Npse = rec["curved"]["extrapolated"]["pw"]
        ok = abs(Npse - ref) <= BAND
        allpass &= ok
        rec["pass"] = ok
        out[fk] = rec
        e = rec["curved"]["extrapolated"]
        print(f"{fk} | {Npse:.2f} @ {rec['curved']['x_peak']:.3f} | {rec['planar']['extrapolated']['pw']:.2f} @ "
              f"{rec['planar']['x_peak']:.3f} | {rec['LST']['peakN']:.2f} @ {rec['LST']['x_peak']:.3f} | "
              f"{ref:.2f} @ ~{xref:.3f} | {Npse - ref:+.2f}   | {Npse - rec['LST']['peakN']:+.2f}   | "
              f"{e['umax']:.2f}  {e['energy']:.2f}     | {rec['curved_no_dpdx']['extrapolated']['pw']:.2f}     | "
              f"{'PASS' if ok else 'FAIL'}")
        for w in rec["curved"]["warnings"] + rec["planar"]["warnings"]:
            print("   warning:", w)
    print(f"\nPre-set criterion (|N - ref| <= {BAND} at all five): {'PASS' if allpass else 'FAIL'}"
          f"   [{time.time() - t0:.0f} s]")
    (HERE / "schuabb_pse_nfactor.json").write_text(json.dumps(dict(pass_all=allpass, band=BAND, results=out),
                                                              default=float, indent=1))


if __name__ == "__main__":
    main()
