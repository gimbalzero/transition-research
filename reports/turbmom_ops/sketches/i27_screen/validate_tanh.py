"""Solver validation on the tanh mixing layer U = 1 + R tanh(y) (Huerre & Monkewitz 1985: absolute for R > 1.315,
inviscid). SCREEN-GRADE. Usage: python -I validate_tanh.py"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from scipy.optimize import brentq
from osabs import OS
def prof(R, Re):
    def f(y):
        t = np.tanh(y); s2 = 1 - t ** 2
        return 1 + R * t, -2 * R * t * s2, np.full_like(y, 1 / Re), 0 * y, 0 * y
    return f
al = np.linspace(0.1, 1.0, 19)
print("tanh mixing layer, phi=phi'=0 at y=+-L. omega_0 at the saddle reached from the temporal maximum.")
for Re in (1000, 4000):
    for N, L in ((80, 12), (120, 12), (120, 16)):
        f = lambda R: OS(N, -L, L, prof(R, Re)).omega0(al)["w0i"]
        for R in (1.0,):
            o = OS(N, -L, L, prof(R, Re)).omega0(al)
            print(f"Re {Re} N {N} L {L}: R=1.0 omega_0 = {o['w0r']:.4f}{o['w0i']:+.4f}i alpha_0 = {o['a0']:.4f} saddles {[(round(a.real,3)+1j*round(a.imag,3), round(w.imag,4)) for a,w in o['saddles']]}")
        Rt = brentq(f, 1.2, 1.45, xtol=1e-4)
        print(f"Re {Re} N {N} L {L}: threshold R_t = {Rt:.4f}  (H&M 1985 inviscid 1.315; rel. diff {Rt/1.315-1:+.2%})")
