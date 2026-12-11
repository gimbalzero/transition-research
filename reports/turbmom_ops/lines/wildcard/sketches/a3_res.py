"""Audition 3 resolution check (screen-grade): a = 5, C0 = 0.0470, uniform N0, F = 1/(1 + a e), at n = 1001 and 2001."""
import numpy as np
src = open("a3_extra_strain.py").read().split("C0 = 1.0   #")[0]
for n_ in (1001, 2001):
    g = {}
    exec(src.replace("L, n = 2.5, 1001", f"L, n = 2.5, {n_}"), g)
    g["C0"] = 0.0470
    N0 = lambda x, f: np.ones_like(x); Ff = lambda z: 1 / (1 + z)
    Sj = g["solve"]("jet", N0, Ff, 5.0, tol=2e-5)[0]; Sr = g["solve"]("round", N0, Ff, 5.0, tol=2e-5)[0]
    Sw = g["solve"]("wake", N0, Ff, 5.0)[0]
    print(f"n {n_}: S_plane {Sj:.4f} S_round {Sr:.4f} S_wake {Sw:.4f} wake/plane {Sw/Sj:.3f} round/plane {Sr/Sj:.3f}", flush=True)
