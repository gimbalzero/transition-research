"""Audition 12b (screen-grade; declared in STATE.md before this run): F(d_pk/b_uv, lambda) fixed as the Delaunay surface of
l_m/b_uv through step + hump PIV; predicted on the unseen periodic hill at Re_H 5600; leave-one-out error of F reported."""
import io, contextlib, importlib.util
import numpy as np
from scipy.interpolate import LinearNDInterpolator
spec = importlib.util.spec_from_file_location("a12", "a12_lm_buv.py"); A = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(A)
ref = [p for p in A.pts["step"] + A.pts["humpA"] if np.isfinite(p["b"])]
G = np.array([[p["d"] / p["b"], p["lam"]] for p in ref]); v = np.array([p["lm"] / p["b"] for p in ref]); sc = G.std(0)
F = LinearNDInterpolator(G / sc, v)
e = []
for j in range(len(ref)):
    m = np.arange(len(ref)) != j; q = float(LinearNDInterpolator(G[m] / sc, v[m])(*(G[j] / sc)))
    if np.isfinite(q): e.append(abs(q / v[j] - 1))
print(f"F: {len(ref)} points (step + hump PIV); leave-one-out |pred/meas - 1|: n {len(e)} median {np.median(e):.2f} max {np.max(e):.2f}")
def predict(P, lab):
    r = []
    for p in P:
        if not np.isfinite(p["b"]): continue
        q = float(F(*(np.array([p["d"] / p["b"], p["lam"]]) / sc)))
        print(f"   {lab} x {p['x']:.3f}: d/b {p['d'] / p['b']:.2f} lam {p['lam']:.2f} measured {p['lm'] / p['b']:.3f} predicted {q:.3f}"
              + (f" ratio {p['lm'] / p['b'] / q:.2f}" if np.isfinite(q) else " (outside the hull)"))
        if np.isfinite(q): r.append(p["lm"] / p["b"] / q)
    return np.array(r)
hill56 = []
for n in (2, 3, 4, 5, 6):
    d = A.RK.station(5600, n); km = int(np.argmax(d["U"])); y = d["y_H"][: km + 1]
    c = A.column(y, d["U"][: km + 1], d["uv"][: km + 1], y - y[0])
    if c: c.update(x=d["x_H"]); hill56.append(c)
print("PREDICTION, hill Re_H 5600 (unseen):"); r = predict(hill56, "hill5600")
if len(r) < 3: verdict = "INCONCLUSIVE (< 3 inside the hull)"
else:
    med = float(np.median(r)); verdict = ("SURVIVES" if 1 / 1.66 <= med <= 1.66 else "DIES") + f" (median {med:.2f}, n {len(r)})"
print("reported only (seen): hump WRLES and hill Re_H 10595:")
for P, lab in ((A.pts["humpB"], "WRLES"), (A.pts["hill"], "hill10595")):
    rr = predict(P, lab); print(f"   {lab}: n {len(rr)} median {np.median(rr) if len(rr) else np.nan:.2f}")
print(f"VERDICT (declared rule): {verdict} (screen-grade)")
