"""Step 1 check: local LST N-factors on the Schuabb et al. (2025) Mach 8 cone vs their Fig. 4.

Digitised Fig. 4 peak N (planar slow acoustic forcing; DNS ~ linear PSE), +-0.1:
    f (kHz):          300   350   400   450   500
    Rn = 0.05 mm:     7.75  6.45  5.4   4.65  3.95
    Rn = 0.5  mm:     7.65  6.05  4.8   3.75  2.9
Our model is a sharp cone, similarity mean flow, parallel LST: compare with Rn = 0.05 mm.
Pass band: +-0.5 in peak N.
"""
import os

# Multithreaded BLAS oversubscribes on small dense problems (~30x slower here).
for _k in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path

import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.nfactor import find_second_mode, track  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

REF = {300: (7.75, 7.65), 350: (6.45, 6.05), 400: (5.4, 4.8), 450: (4.65, 3.75), 500: (3.95, 2.9)}
KW = dict(N=100, ymax_factor=15.0)

gas = PerfectGas()
edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
prof = similarity_profile(edge.M, edge.T, 298.0, gas)
print(f"edge: M={edge.M:.4f} T={edge.T:.3f} p={edge.p:.1f} U={edge.U:.1f} nu={edge.nu:.4e}  y99/L={prof.y99:.2f}")
xs = np.linspace(0.005, 0.56, 112)
out = {}
for f_khz, (ref005, ref05) in REF.items():
    t0 = time.time()
    f = f_khz * 1e3
    a0 = None
    for xs0 in (0.3, 0.2, 0.12, 0.08, 0.4, 0.5):
        a0 = find_second_mode(prof, edge, f, xs0, **KW)
        if a0 is not None:
            break
    if a0 is None:
        print(f"{f_khz} kHz: no unstable second mode found")
        continue
    tr = track(prof, edge, f, xs, xs0, a0, **KW)
    Np, xp = tr.peak
    print(f"{f_khz} kHz: start alpha {a0:.5f} at x={xs0}", flush=True)
    print(f"{f_khz} kHz: peak N = {Np:.2f} at x = {xp:.3f} m   (Fig.4 Rn=0.05: {ref005}, Rn=0.5: {ref05})"
          f"  diff = {Np - ref005:+.2f}", flush=True)
    print(f"{f_khz} kHz took {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
    out[f_khz] = dict(peakN=Np, x_peak=xp, ref_Rn005=ref005, ref_Rn05=ref05,
                      x=tr.x.tolist(), N=[None if np.isnan(v) else v for v in tr.N],
                      sigma=[None if np.isnan(v) else v for v in tr.sigma])
Path(__file__).with_suffix(".json").write_text(json.dumps(dict(edge=edge.__dict__, results=out), default=float, indent=1))
