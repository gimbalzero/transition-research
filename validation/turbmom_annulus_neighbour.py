"""Result 34 (negative): neighbour-share stress exponent p_eff = p*min(1, 2W_own/(W_own+W_nb)) on the
held-out Orlandi 2025 annuli (own-wall circumference factor). Run from repo root."""
import sys, numpy as np
from pathlib import Path
src=open('/home/user/transition-research/validation/turbmom_annulus.py').read()
src=src.split('lines = ["eps')[0]
src=src.replace("def solve(eps, Re_b=3000.0, q=Q, n=4000, own_wall=False):","def solve(eps, Re_b=3000.0, q=Q, n=4000, own_wall=False, nb=False):")
src=src.replace("        l = K * d * (1 - np.exp(-d * np.sqrt(tw) / nu * np.sqrt(t) / A)) * t**P * ww**q",
"""        Wi, Wo = y[j0], 2 - y[j0]
        pe = np.where(near_i, P * min(1, 2 * Wi / (Wi + Wo) * 2) if False else P * min(1.0, 2 * Wi / (Wi + Wo)), P * min(1.0, 2 * Wo / (Wi + Wo))) if nb else P
        l = K * d * (1 - np.exp(-d * np.sqrt(tw) / nu * np.sqrt(t) / A)) * t**pe * ww**q""")
__file__='/home/user/transition-research/validation/turbmom_annulus.py'
exec(src)
from turbmom.data import _numeric_rows
T=_numeric_rows(Path(__file__).resolve().parents[1]/"data"/"annulus_dns"/"orlandi2025_axial.dat")
for ri, al, Rb, Ci, Co in T:
    m=solve(2*ri, Re_b=Rb/2, q=Q, own_wall=True, nb=True)
    ci=2*(m["Ri"]/(Rb/2))**2; co=2*(m["Ro"]/(Rb/2))**2
    print(f"{ri:7.3f} | Cf_i {100*(ci/Ci-1):+6.1f}% | Cf_o {100*(co/Co-1):+6.1f}% | ratio {100*((ci/co)/(Ci/Co)-1):+6.1f}% | y_tau0 {m['y_tau0']:.3f}" + ("" if m["ok"] else " nc"))
