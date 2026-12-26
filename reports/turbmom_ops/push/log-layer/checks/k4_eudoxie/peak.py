"""Where the loss of the made-up round field of ../k4.py peaks, from the field alone (no net).  Height y = 1, horizontal wave number k, so ky = k.
Viscous: 2 nu int dkv/2pi K^2 tr(Q proj), per ln k in the horizontal plane (k^2 times).  Turbulent: the reference's loss (round_program) times the spectrum, same premultiplying."""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit("/", 2)[0]); sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
from k4 import spectrum, round_program
Kd = 6.0
x, w = np.polynomial.legendre.leggauss(4000)
kv, wk = 100 * x, 100 * w
def visc(k):
    K = np.hypot(k, kv); return k**2 * (wk * 2 * K**2 * spectrum(K, Kd)).sum() / (2 * np.pi)
def energy(k):
    K = np.hypot(k, kv); return k**2 * (wk * 2 * spectrum(K, Kd)).sum() / (2 * np.pi)
def turb(k):
    # traced loss at (k, kv = r k) times Q: integral over kv, Gauss in asinh
    z, wz = np.polynomial.legendre.leggauss(24); z = 4 * (z + 1) / 2; wz = 2 * wz
    v = 2.0 * np.sinh(z * 0.9); dv = wz * 1.8 * np.cosh(z * 0.9)
    s = sum(d * round_program(k, q, Kd, 30, 12)[1] * spectrum(np.hypot(k, q), Kd) for q, d in zip(v, dv))
    return -2 * k**2 * s / (2 * np.pi)
ks = np.geomspace(0.5, 40, 4001)
for name, f in (("energy", energy), ("viscous loss", visc)):
    a = np.array([f(k) for k in ks]); i = a.argmax()
    half = ks[a > a[i] / 2]
    print(f"{name}: peak at ky = {ks[i]:.3f}; above half the peak from {half[0]:.2f} to {half[-1]:.2f}", flush=True)
if "turb" in sys.argv:
    ks = np.geomspace(1.5, 24, 17)
    a = np.array([turb(k) for k in ks]); i = a.argmax()
    for k, v in zip(ks, a): print(f"turbulent loss: ky {k:6.2f}  {v:.4e}")
    l = np.log(ks[i-1:i+2]); p = np.polyfit(l, a[i-1:i+2], 2)
    print(f"turbulent loss: peak at ky = {np.exp(-p[1]/2/p[0]):.2f}")
