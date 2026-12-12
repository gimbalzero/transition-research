"""Audition 10 post-hoc (after the verdict; not part of the rule): sensitivity of the age match to the hump theta0
(0.002-0.004 c) and of the joint ratio to a +-20% PIV uv error."""
import io, contextlib, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("a10", "a10_i20_separated.py"); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
for th in (0.002, 0.003, 0.004):
    for p in m.H: p["age"] = (p["x"] - 0.665) / th
    r = m.matched("dw", "age", "s1")
    print(f"hump theta0 {th} c: age-matched s1 ratio n {len(r)} median {np.median(r):.2f} range {r.min():.2f}-{r.max():.2f}" if len(r) else f"theta0 {th}: no overlap")
for w in ("dw", "buv", "th"):
    r = [m.meas(h, w, "s2") / m.meas(s, w, "s2") for h in m.H for s in m.Sx
         if abs(np.log((h["dpk"] / h[w]) / (s["dpk"] / s[w]))) <= 0.25 and abs(h["lam"] - s["lam"]) <= 0.2]
    print(f"joint s2 ratio, width {w}: median {np.median(r):.2f}; if hump uv is 20% high: {np.median(r) / 1.2:.2f}")
