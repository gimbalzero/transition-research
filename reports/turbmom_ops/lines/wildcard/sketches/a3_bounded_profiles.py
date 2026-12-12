"""Audition 3, bounded F at a = 6, C0 = 0.0495 (screen-grade): profile monotonicity and nu_t on the axis, two resolutions."""
import numpy as np
src = open("a3_extra_strain.py").read().split("C0 = 1.0   #")[0]
old = "            e = 2 * S * np.abs(b * f - xi * p) / p\n"
for n_ in (1001, 2001):
    g = {}
    exec(src.replace(old, old + "            e = e / np.sqrt(1 + e * e)\n").replace("L, n = 2.5, 1001", f"L, n = 2.5, {n_}"), g)
    g["C0"] = 0.0495
    N0 = lambda x, f: np.ones_like(x); Ff = lambda z: 1 / (1 + z)
    for kind in ("jet", "round"):
        S, f, it, conv = g["solve"](kind, N0, Ff, 6.0, tol=2e-5)
        x = g["xi"]; i1 = g["i1"]
        mono = bool(np.all(np.diff(f[: int(1.8 / (x[1] - x[0]))]) <= 1e-12))
        print(f"n {n_} {kind:5s}: S {S:.4f} conv {conv} monotone to 1.8 y_half {mono} f(1.8) {np.interp(1.8, x, f):.3f} "
              f"nu_t(axis)/nu_t(base) {1/7:.3f} (= 1/(1+a))", flush=True)
