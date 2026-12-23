"""Algebra behind D91 (a fully rough wall for a stress law on the omega frame).  No profile solved, no data read, no row value used.
1 the wall values far into the fully rough regime; 2 what B_s = 8.5 costs when kappa isn't 0.40; 3 the distance between zero stress and the velocity maximum."""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_inner_length_log as log_layer  # noqa: E402

CMU, BS = 0.09, 8.5
uu, vv, ww, om, s0 = log_layer.base(log_layer.LRR)
k0, kappa = (uu + vv + ww) / 2, 1 / s0
print("1. Fully rough limit, published near-wall set (kappa %.4f)" % kappa)
print(f"  delta/k_s = exp(-kappa B_s) = {np.exp(-kappa * BS):.4f} = 1/{np.exp(kappa * BS):.1f}   (kappa 0.40: 1/{np.exp(0.4 * BS):.1f})")
print(f"  at y = delta: uu {uu:.3f}, vv {vv:.3f}, ww {ww:.3f}, uv -1 (times u_tau^2); omega delta/u_tau = {om:.3f} = 1/(C_mu k0 kappa) {1 / (CMU * k0 * kappa):.3f}; no viscosity left")
print(f"  k_s+ where the shift is zero: exp(kappa (B_s - B0)) = {np.exp(kappa * (BS - 5.0)):.1f} for B0 = 5.0, {np.exp(kappa * (BS - 5.5)):.1f} for 5.5")

print("\n2. k_s is found from drag with kappa = 0.40 (5.75 log10: kappa %.4f) and 8.5.  A law with another kappa and the same 8.5 misses that velocity by (1/kappa - 1/0.40) ln(y/k_s):" % (np.log(10) / 5.75))
print("  kappa " + "".join(f"  y/k_s = {r:<5g}" for r in (1, 5, 20, 100)))
for kap in (0.38, 0.39, 0.40, 0.41, 0.42):
    print(f"  {kap:.2f}  " + "".join(f"  {round((1 / kap - 1 / 0.40) * np.log(r), 2) + 0.0:+11.2f}" for r in (1, 5, 20, 100)))

print("\n3. Shear-stress equation where the mean gradient is zero")
y, G, nu, D, C1 = sp.symbols("y G nu D C_1", positive=True)
R12, R22, k, w = (sp.Function(n)(y) for n in ("R12", "R22", "k", "w"))
S = sp.Symbol("S")
K = D / sp.Float(CMU) * R22 / w
# everything in production and in the rapid pressure term carries S; P = 0 with it, so C1* drops out as well (version 2 has no quadratic term)
balance = sp.diff((nu + K) * sp.diff(R12, y), y) - C1 * sp.Float(CMU) * w * R12
at_top = sp.simplify(balance.subs(sp.diff(R12, y), G).doit().subs(sp.diff(R12, (y, 2)), 0))
print("  with uv' = G (momentum; nu U''' left out):  G K' - C1 C_mu omega uv = 0  ->", sp.simplify(at_top - (G * sp.diff(K, y) - C1 * sp.Float(CMU) * w * R12)) == 0)
print("  total stress there = -uv = G (y0 - y_max), so  y0 - y_max = -K'/(C1 C_mu omega),  K = (D/C_mu) vv/omega")
print("  Size with core numbers chosen only for the order: vv 0.8, omega h/u 15, C1 1.8, and K falling by half to twice itself over h")
for name, d in (("0.0675", 0.0675), ("0.22", 0.22)):
    K0 = d / CMU * 0.8 / 15
    print(f"    D {name}: (y0 - y_max)/h = {0.5 * K0 / (1.8 * CMU * 15):.3f} to {2 * K0 / (1.8 * CMU * 15):.3f}")
