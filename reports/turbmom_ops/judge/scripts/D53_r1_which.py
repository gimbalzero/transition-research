import sys, io, contextlib, importlib.util, numpy as np
from scipy.interpolate import LinearNDInterpolator
p = sys.argv[1] + "/validation/turbmom_d53_separated_local.py"
spec = importlib.util.spec_from_file_location("d53", p); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
for w in ("dw", "buv", "th"):
  for gs_ in (("g1","g2"), ("g1","g2","g4")):
    G = np.array([[m.grp(q, w, g) for g in gs_] for q in m.Sx]); sc = G.std(0)
    for which in ("s1","s2"):
        f = LinearNDInterpolator(G/sc, np.array([m.meas(q, w, which) for q in m.Sx]))
        out = [(round(h["x"],3), round(m.meas(h,w,which)/float(f(*(np.array([m.grp(h,w,g) for g in gs_])/sc))),2)) for h in m.H]
        out = [o for o in out if np.isfinite(o[1])]
        r = np.array([o[1] for o in out])
        print(w, gs_, which, len(r), (np.median(r).round(2) if len(r) else None), out)
