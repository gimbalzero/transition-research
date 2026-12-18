"""D81 K2c clip diagnosis, part 2 (screen-grade): the size of the hz_imp smoothing at the near-wall rows.

The hz_imp correction divides each x-z Fourier mode of the k increment by 1 + a kz^2 with one a = dt max Gamma over
the whole box. This prints, from the t = 300 checkpoint (no stepping), Gamma at the first rows, the global a, the
z-smoothing length sqrt(a) against the z grid step, and a kz_max^2 for the global and the row-wise a.

    OMP_NUM_THREADS=1 python3 data/d81_k2c_diag/hz_width.py channel_D81_R2_a
"""
import ast
import dataclasses
import sys

import numpy as np

sys.path.insert(0, "src")
from turbmom import flow3d_rans as FR  # noqa: E402

name = sys.argv[1]
d = np.load(f"data/d81_k2c_diag/{name}.npz", allow_pickle=False)
meta = dict(ast.literal_eval(str(d["meta"])))
fields = {f.name for f in dataclasses.fields(FR.RansParams)}
p = FR.RansParams(**{k: v for k, v in meta.items() if k in fields})
S = FR.Solver(p)
S.set_nu_imp(float(d["nu_imp"]))
st = {k[2:]: d[k].copy() for k in d.files if k.startswith("s_")}
s = FR.RState(st["v"], st["phi"], st["eta"], st["U"], st["W"], float(d["t"]), int(d["step"]), meta, st["k"], st["om"])
_, vel, A = S.gradients(s)
T = S.kw_terms(s, vel, A)
G = T["k_G"]
dt, dz, kz2 = S.dt, p.Lz / S.nzp, S.kzp2.max()
a = dt * G.max()
print(f"{name}: dt {dt}, nzp {S.nzp}, dz {dz:.4e}, kz_max^2 {kz2:.3e}, Gamma_max {G.max():.4e} at |y| "
      f"{abs(S.y[np.unravel_index(np.argmax(G), G.shape)[0]]):.3f}; global a = dt Gamma_max = {a:.3e}, "
      f"sqrt(a) = {np.sqrt(a):.3e} = {np.sqrt(a) / dz:.2f} dz, a kz_max^2 = {a * kz2:.1f}")
for j in range(1, 6):
    gj = G[j].max()
    print(f"  row j={j} d={1 - abs(S.y[j]):.3e} (d+ {(1 - abs(S.y[j])) * p.Re:.2f}): max_z Gamma {gj:.3e} "
          f"(= {gj / G.max():.2e} Gamma_max), row a kz_max^2 {dt * gj * kz2:.3f}, k mean {s.k[j].mean():.3e} "
          f"min {s.k[j].min():.3e}")
