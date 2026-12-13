"""fp3: the exact statements checked against committed DNS (Lee & Moser channel 1000, 5200; Lee & Moser Couette 500).

Owner sandbox, 2026-12-13. Screen-grade data readings; no model. Each line reports a residual of an exact relation,
so the size of the residual measures the statistical and numerical quality of the DNS, not a law.

T  Mean momentum, integrated once: -<u'v'>+ + dU+/dy+ = 1 - y/delta (channel), = 1 (Couette).
K  Energy budget: the transport terms only move energy, so each integrates to zero across the layer, and the
   production integrates to the dissipation.
   (the files hold the k budget only; component budgets of uu, vv, ww are not committed, so the statement
   "pressure alone feeds vv and ww" is checked symbolically in fp1 and in the linear model in fp2, not here.)
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, "..", "..", "..", "data"))
CH = os.path.join(DATA, "wall_budget_dns", "channel_lee_moser", "LM_Channel_%s_%s_prof.dat")
CO = os.path.join(DATA, "couette_dns_lee_moser2018", "LM_Couette_R0500_%s_%s_prof.txt")


def load(path):
    rows = [[float(t) for t in ln.split()] for ln in open(path) if ln.strip() and not ln.lstrip().startswith("%")]
    return np.array(rows)


def trapz(f, s):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(s)))


CASES = [("channel 1000", CH, "1000", "channel"), ("channel 5200", CH, "5200", "channel"),
         ("Couette 500, box 20pi", CO, "020PI", "couette"), ("Couette 500, box 100pi", CO, "100PI", "couette")]
ok = True
for name, pat, key, kind in CASES:
    m, f, b = load(pat % (key, "mean")), load(pat % (key, "vel_fluc")), load(pat % (key, "RSTE_k"))
    yd, yp, dU, uv = m[:, 0], m[:, 1], m[:, 3], f[:, 5]
    target = 1.0 - yd if kind == "channel" else np.ones_like(yd)
    res = -uv + dU - target
    P, TT, VT, PS, PT, EPS = (b[:, i] for i in range(2, 8))
    IP = trapz(P, yp)
    line_t = f"T total stress: max |residual| {np.max(np.abs(res)):.2e}, rms {np.sqrt(np.mean(res**2)):.2e} (wall units)"
    bal = P + TT + VT + PS + PT - EPS
    line_k = (f"K integrals over the half layer, as a fraction of the integrated production: turbulent transport "
              f"{trapz(TT, yp)/IP:+.2e}, pressure transport {trapz(PT, yp)/IP:+.2e}, viscous transport "
              f"{trapz(VT, yp)/IP:+.2e}, dissipation/production {trapz(EPS, yp)/IP:.4f}; "
              f"pointwise balance max {np.max(np.abs(bal)):.1e}")
    print(f"{name} (points {len(yd)}, Re_tau {yp[-1]/yd[-1]:.0f})\n  {line_t}\n  {line_k}")
    good = (np.max(np.abs(res)) < 2e-2 and abs(trapz(TT, yp) / IP) < 2e-2 and abs(trapz(PT, yp) / IP) < 2e-2
            and abs(trapz(VT, yp) / IP) < 2e-2 and abs(trapz(EPS, yp) / IP - 1) < 2e-2)
    print(f"  {'PASS' if good else 'FAIL'} (tolerance 2% of the wall stress or of the integrated production)")
    ok = ok and good
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
