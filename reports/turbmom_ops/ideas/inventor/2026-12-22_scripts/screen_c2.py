"""Screen of candidate C2 (screen-grade): transported ratio r = k/k_principle on simulated mean fields, curved channel,
Re_b 40000 (not a row). Prediction and kill line were written in ../2026-12-22_rotation_curvature_wall_motion.md before
this script existed: (model nu_t / simulated nu_t), divided by the same ratio in the straight channel, median over 0.2-0.6
of each wall's region; predicted 0.85-1.15 at r_c/H 10 and 20; killed if any median is outside 0.75-1.25.
Form a: diffusion with nu_t = nu_p sigma r^0.5 (as written). Form b: diffusion with nu_p r^0.5."""
import contextlib, io, sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve_banded
H = Path(__file__).resolve().parent; ROOT = H.parents[4]; sys.path.insert(0, str(ROOT / "src"))
from turbmom.principle import CONST
src = (H / "ssg.py").read_text().split("D='/home")[0]
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
ks, sv, s0 = ns["ks"], ns["sv"], ns["out"][0.0][0]
sigma = lambda W: np.where((W >= ks.min()) & (W <= ks.max()), np.interp(W, ks, sv), 0) / s0
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]; F = np.linspace(.2, .6, 9)
def lp(d, tw, t, nu):
    return K * d * (1 - np.exp(-d * np.sqrt(tw * t) / nu / A)) * t**P
h = np.loadtxt(ROOT / "data/channel_dns/hoyas_jimenez_Re2000.prof", comments="%"); ye, yp, U = h[1:, 0], h[1:, 1], h[1:, 2]
Ret = yp[-1] / ye[-1]; g = np.gradient(h[:, 2], h[:, 1])[1:]; t = np.maximum(1 - ye, 1e-9)
ref = np.median(np.interp(F, ye, lp(yp, 1, t, 1)**2 * g / (np.abs(h[1:, 10]) / np.maximum(g, 1e-9))))
print("straight channel, principle / simulated nu_t: %.3f" % ref)
def ratio(r, y, nu, nup, sg, ag, form):
    n = len(y); q = np.ones(n); dy = np.diff(y); rf = .5 * (r[1:] + r[:-1])
    for it in range(20000):
        D = nu + nup * (sg if form == "a" else 1) * np.sqrt(q); Df = .5 * (D[1:] + D[:-1]) * rf / dy
        vol = r * np.gradient(y) if n else 0; S = s0 * ag * np.sqrt(np.maximum(q, 1e-12)); dt = 2.0
        lo = np.r_[0, Df]; up = np.r_[Df, 0]
        M = np.zeros((3, n)); M[0, 1:] = -Df; M[2, :-1] = -Df; M[1] = lo + up + vol * S + vol / dt
        qn = solve_banded((1, 1), M, vol * S * sg + vol / dt * q); e = np.max(abs(qn - q)); q = qn
        if e < 1e-9: return q, it
    return q, -1
for name, R in [("R6", 6), ("R10", 10), ("R20", 20)]:
    a = np.loadtxt(ROOT / f"data/curved_channel_dns/{name}_Re40000_stats_out.dat", comments="#")
    y, U, uv, g = a[:, 1], a[:, 2], a[:, 8], a[:, 9]; nu = 1 / 40000; r = R - .5 + y; tau = nu * g + uv; j = np.where(uv[:-1] * uv[1:] < 0)[0]
    j = j[(y[j] > .1) & (y[j] < .9)][0]; y0 = y[j]; inn = np.arange(len(y)) <= j
    d = np.maximum(np.where(inn, y, 1 - y), 1e-12); tw = np.where(inn, nu * abs(g[0]), nu * abs(g[-1])); t = np.clip(abs(tau) / tw, 1e-9, None)
    nup = lp(d, tw, t, nu)**2 * abs(g); W = -U / r / np.where(abs(g) < 1e-9, 1e-9, g); sg = sigma(W); nd = uv / np.where(abs(g) < 1e-9, 1e-9, g)
    for form in "ab":
        q, it = ratio(r, y, nu, nup, sg, abs(g), form); m = nup * sg * np.sqrt(q)
        c = []
        for yy in (F * y0, 1 - F * (1 - y0)):
            f = lambda z: np.interp(yy, y, z)
            c += [np.median(f(m) / f(nd)) / ref, np.median(f(nup) / f(nd)) / ref, np.median(f(q)), np.median(f(sg))]
        print(f"{name} form {form} its {it}: " + "; ".join("%s C2 %.2f (principle %.2f) r %.2f sigma %.2f" % (s, *c[i:i+4]) for s, i in (("convex", 0), ("concave", 4))))
