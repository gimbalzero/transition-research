"""Linear PSE N-factors on the Schuabb et al. (2025) Mach 8 cone vs their Fig. 4.

Same mean flow as validation/schuabb_nfactor.py (Taylor-Maccoll edge state, similarity
boundary layer, Tw = 298 K, sharp cone), now with linear PSE (hyptran.pse). Four models:

  lst       local parallel LST on the PSE grid (repeats schuabb_nfactor.py)
  np_plane  PSE, nonparallel mean flow (V from planar continuity), no curvature terms
  np_curv_v PSE, nonparallel + curvature terms, V from planar continuity
  full      PSE, nonparallel + curvature terms, V from axisymmetric continuity

N is the growth of the wall-pressure amplitude from the local (LST) branch-I point,
N(x) = ln(|p_w|(x) / |p_w|(x_I)). The march starts at 0.75 x_I from the LST eigenmode.
For the full model a second march from 0.6 x_I measures the start transient, and the
N from the running amplitude minimum is reported too (it includes PSE growth upstream
of x_I and so depends on the start).

Digitised Fig. 4 peak N (+-0.1): see data/schuabb2025_hwt8_dns.json. Pass band +-0.5
(Rn = 0.05 mm curve; the model is a sharp cone).
"""
import os

for _k in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hyptran import pse  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.nfactor import find_second_mode, station  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

REF = {300: (7.75, 7.65), 350: (6.45, 6.05), 400: (5.4, 4.8), 450: (4.65, 3.75), 500: (3.95, 2.9)}
LST_STEP1 = {300: 7.20, 350: 5.89, 400: 4.92, 450: 4.18, 500: 3.59}   # schuabb_nfactor.log
SEED_X = {300: 0.2, 350: 0.2, 400: 0.15, 450: 0.12, 500: 0.10}
KW = dict(N=100, ymax_factor=5.0)
L0 = 1e-3
DX = 0.002            # m
X_END = 0.56          # m
MODELS = {
    "np_plane": pse.Config(nonparallel=True, curvature=False),
    "np_curv_v": pse.Config(nonparallel=True, curvature=True, v_axisym=False),
    "full": pse.Config(nonparallel=True, curvature=True, v_axisym=True),
}

gas = PerfectGas()
edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
prof = similarity_profile(edge.M, edge.T, 298.0, gas)
mf = pse.ConeMeanFlow(prof, edge, 7.0, L0)


def peak(x, N):
    i = int(np.nanargmax(N))
    return float(N[i]), float(x[i])


def run(f_khz):
    t0 = time.time()
    f = f_khz * 1e3
    xs0 = SEED_X[f_khz]
    a_L = find_second_mode(prof, edge, f, xs0, N=100, ymax_factor=15.0)
    L, _ = station(edge, xs0)
    lst_cfg = pse.Config(nonparallel=False, curvature=False)
    xI, _, _ = pse.branch_one(mf, f, xs0 / L0, a_L * L0 / L, lst_cfg, **KW)
    res = dict(x_I=xI * L0, ref_Rn005=REF[f_khz][0], ref_Rn05=REF[f_khz][1])
    log = [f"{f_khz} kHz: LST branch I at x = {xI * L0:.3f} m"]

    def start(frac, cfg):
        x0 = frac * xI
        loc = pse.Config(nonparallel=False, curvature=cfg.curvature, truncate=cfg.truncate)
        _, xd, ad = pse.branch_one(mf, f, xs0 / L0, a_L * L0 / L, loc, **KW)
        a0 = pse.local_track(mf, f, np.geomspace(xd, x0, 8)[1:], ad, loc, **KW)[-1]
        return np.arange(x0 * L0, X_END, DX) / L0, a0

    # local LST along the same stations
    xs, a0 = start(0.75, lst_cfg)
    al = pse.local_track(mf, f, xs, a0, lst_cfg, **KW)
    sig = np.maximum(-al.imag, 0) / L0
    N = np.concatenate([[0], np.cumsum(0.5 * (sig[1:] + sig[:-1]) * np.diff(xs * L0))])
    Np, xp = peak(xs * L0, N)
    res["lst"] = dict(peakN=Np, x_peak=xp)
    log.append(f"  lst        peak N = {Np:.2f} at {xp:.3f} m   (step 1 LST: {LST_STEP1[f_khz]})")
    for name, cfg in MODELS.items():
        fracs = (0.75, 0.6) if name == "full" else (0.75,)
        for frac in fracs:
            xs, a0 = start(frac, cfg)
            r = pse.march(mf, f, xs, a0, cfg, **KW)
            x = xs * L0
            Np, xp = peak(x, r.nfactor("p", x_from=xI))
            NE, xE = peak(x, r.nfactor("E", x_from=xI))
            Nmin, _ = peak(x, r.nfactor("p"))
            key = name if frac == 0.75 else f"{name}_start{frac}"
            res[key] = dict(peakN=Np, x_peak=xp, peakN_energy=NE, x_peak_energy=xE,
                            peakN_from_min=Nmin, start=frac, x=x.tolist(),
                            N=[None if np.isnan(v) else float(v) for v in r.nfactor("p", x_from=xI)],
                            sigma_p=(r.sigma_p / L0).tolist())
            log.append(f"  {key:<16} peak N(p_w) = {Np:.2f} at {xp:.3f} m; N(energy) = {NE:.2f} at "
                       f"{xE:.3f} m; N from amplitude min = {Nmin:.2f}")
    d = res["full"]["peakN"] - REF[f_khz][0]
    log.append(f"  Fig. 4: Rn=0.05 {REF[f_khz][0]}, Rn=0.5 {REF[f_khz][1]};  full - Rn0.05 = {d:+.2f}")
    print(f"{f_khz} kHz took {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    return f_khz, res, "\n".join(log)


if __name__ == "__main__":
    print(f"edge: M={edge.M:.4f} T={edge.T:.3f} p={edge.p:.1f} U={edge.U:.1f}  grid {KW}, dx={DX} m",
          flush=True)
    out = {}
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        for f_khz, res, log in pool.imap(run, list(REF)):
            print(log, flush=True)
            out[f_khz] = res
    print("\nsummary  f   LST   np_plane  np_curv_v  full  (start 0.6)  Fig4 Rn0.05  full-ref")
    for f_khz, r in out.items():
        print(f"       {f_khz}  {r['lst']['peakN']:.2f}   {r['np_plane']['peakN']:.2f}     "
              f"{r['np_curv_v']['peakN']:.2f}      {r['full']['peakN']:.2f}  ({r['full_start0.6']['peakN']:.2f})"
              f"       {r['ref_Rn005']:.2f}      {r['full']['peakN'] - r['ref_Rn005']:+.2f}")
    Path(__file__).with_suffix(".json").write_text(json.dumps(dict(settings=dict(KW, dx=DX, l0=L0),
                                                                   results=out), indent=1))
