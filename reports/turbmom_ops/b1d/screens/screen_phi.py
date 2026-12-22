"""Screen S-PHI (screen-grade, data only). Plan and lines: ../screen_phi_plan.md, committed before this script existed.
Components (r, theta, z) = (wall-normal, streamwise, spanwise). Length and velocity in each file's own units."""
from pathlib import Path
import numpy as np
from scipy.linalg import solve_banded
D = Path(__file__).resolve().parents[4] / "data"
g1, g1s, g3, g3s, g4, g5, CL, CETA = 3.4, 1.8, 0.8, 1.3, 1.25, 0.4, 0.133, 80.0
F = np.linspace(0.2, 0.6, 21)
I = np.eye(3)


def alpha(y, k, eps, nu, two):
    """a - L^2 a'' = 1 with a = 0 at the wall(s), zero slope at a symmetry end."""
    L2 = (CL * np.maximum(k**1.5 / eps, CETA * nu**.75 / eps**.25))**2
    n = len(y); M = np.zeros((3, n)); b = np.ones(n); M[1] = 1
    h = np.diff(y); hc = .5 * (h[1:] + h[:-1])
    lo, up = L2[1:-1] / h[:-1] / hc, L2[1:-1] / h[1:] / hc
    M[2, :-2], M[0, 2:], M[1, 1:-1] = -lo, -up, 1 + lo + up
    b[0] = 0
    if two:
        b[-1] = 0
    else:
        M[2, -2] = -1; b[-1] = 0
    return solve_banded((1, 1), M, b)


def terms(vv, uu, ww, uv, dU, om, eps, a):
    """N and M (3x3) at one point. dU = dV/dr; om = V/r (0 in plane flow)."""
    R = np.array([[vv, uv, 0], [uv, uu, 0], [0, 0, ww]]); k = np.trace(R) / 2
    G = np.zeros((3, 3)); G[0, 1] = dU; G[1, 0] = -om              # G_ij = dU_j/dx_i
    P = -(R @ G + (R @ G).T)
    Lam = np.zeros((3, 3)); Lam[1, 0], Lam[0, 1] = 1, -1
    C = om * (Lam @ R + R @ Lam.T)
    pk = np.trace(P) / 2
    S = .5 * (G + G.T); W = .5 * (G.T - G)
    b = R / (2 * k) - I / 3
    phih = (-(g1 * eps + g1s * pk) * b + (g3 - g3s * np.sqrt(np.sum(b * b))) * k * S
            + g4 * k * (b @ S + S @ b - 2 / 3 * np.trace(b @ S) * I) + g5 * k * (b @ W.T + W @ b.T))
    n = np.array([1., 0, 0]); nn = np.outer(n, n); Rn = R @ nn
    phiw = -5 * eps / k * (Rn + Rn.T - .5 * (n @ R @ n) * (nn + I))
    a3 = a**3
    M = (1 - a3) * phiw + a3 * phih - (1 - a3) * R / k * eps - a3 * 2 / 3 * eps * I
    return -(P - C), M, a


def profile(y, U, uu, vv, ww, uv, nu, r=None, two=False, dU=None, eps=None):
    k = .5 * (uu + vv + ww); dU = np.gradient(U, y) if dU is None else dU
    om = np.zeros_like(y) if r is None else U / r
    pk = -uv * (dU - om); d = np.minimum(y, y[-1] + y[0] - y) if two else y
    ut3d = np.max(np.abs(uv))**1.5 / (y[-1] / (2 if two else 1))
    e = pk if eps is None else eps
    ea = np.maximum(np.maximum(e, 2 * nu * k / np.maximum(d, 1e-12)**2 * (d * np.max(np.abs(uv))**.5 / nu < 10)), .3 * ut3d)
    a = alpha(y, np.maximum(k, 1e-30), ea, nu, two)
    q, dd = np.full(len(y), np.nan), np.full(len(y), np.nan)
    for i in range(1, len(y) - 1):
        if e[i] > 0 and k[i] > 0:
            N, M, _ = terms(vv[i], uu[i], ww[i], uv[i], dU[i], om[i], e[i], a[i])
            q[i], dd[i] = M[0, 1] / N[0, 1], (M[0, 0] - N[0, 0]) / e[i]
    return q, dd, a


# checks of the tensor algebra against the component forms of rsm_equations.md section 3
N, _, _ = terms(1.1, 4.2, 2.0, -.8, 3.0, .4, 1.0, .9)
assert abs(-N[0, 0] - 4 * .4 * -.8) < 1e-12 and abs(-N[0, 1] - (2 * .4 * 4.2 - (3 + .4) * 1.1)) < 1e-12
assert abs(-N[1, 1] + 2 * (3 + .4) * -.8) < 1e-12

at = lambda x, f, xx: np.interp(xx, x, f)
print("Screen S-PHI. Q = modelled / exact shear balance; D = wall-normal residual / eps. d/delta = 0.2-0.6\n")
ref = {}
for name in ("950", "2000"):
    h = np.loadtxt(D / f"channel_dns/hoyas_jimenez_Re{name}.prof", comments="%")
    kb = np.loadtxt(D / f"channel_dns/hoyas_jimenez_Re{name}.bal.kbal", comments="%")
    Ret = h[-1, 1] / h[-1, 0]; y = h[:, 1]
    et = np.abs(np.interp(y, kb[:, 1], kb[:, 2]))
    for lab, eps in (("eps=P", None), ("true eps", et)):
        q, dd, a = profile(y, h[:, 2], h[:, 3]**2, h[:, 4]**2, h[:, 5]**2, h[:, 10], 1.0, eps=eps)
        ref[name, lab] = at(y[1:-1] / Ret, q[1:-1], F), at(y[1:-1] / Ret, dd[1:-1], F)
        Q, DD = ref[name, lab]
        print("plane channel %4s %-8s Q %.3f (%.3f-%.3f)  D %+.3f (%+.3f..%+.3f)  alpha(0.2) %.3f"
              % (name, lab, np.median(Q), Q.min(), Q.max(), np.median(DD), DD.min(), DD.max(), at(y / Ret, a, .2)))
Q0, D0 = ref["950", "eps=P"]
Qc, Dc = ref["2000", "eps=P"]
print("control 2000 against 950: Q ratio %.3f, D difference %+.3f" % (np.median(Qc / Q0), np.median(Dc - D0)))
print("\n%-22s %8s %8s   verdicts" % ("place", "Q ratio", "D diff"))


def verdict(q, d):
    s = "holds" if .9 <= q <= 1.1 else "fails" if q < .8 or q > 1.2 else "open"
    w = "holds" if abs(d) <= .07 else "fails" if abs(d) > .14 else "open"
    return f"shear {s}, wall-normal {w}"


for nm, Rc in (("R40", 40.5), ("R20", 20), ("R10", 10), ("R6", 6), ("R3", 3)):
    a = np.loadtxt(D / f"curved_channel_dns/{nm}_Re40000_stats_out.dat", comments="#")
    y, U, nu = a[:, 1], a[:, 2], 1 / 40000; r = Rc - .5 + y
    q, dd, _ = profile(y, U, a[:, 5]**2, a[:, 6]**2, a[:, 7]**2, -a[:, 8], nu, r=r, two=True, dU=a[:, 10])
    tau = nu * a[:, 9] + a[:, 8]; j = np.where((tau[:-1] > 0) & (tau[1:] <= 0) & (y[:-1] > .1) & (y[:-1] < .9))[0][0]
    y0 = np.interp(0, [-tau[j], -tau[j + 1]], [y[j], y[j + 1]])
    for side, yy in (("convex", F * y0), ("concave", 1 - F * (1 - y0))):
        qq, dq = at(y[1:-1], q[1:-1], yy), at(y[1:-1], dd[1:-1], yy)
        x, z = np.median(qq / Q0), np.median(dq - D0)
        print("curved %-5g %-8s %8.3f %+8.3f   %s%s" % (Rc, side, x, z, verdict(x, z), "" if Rc >= 20 else " (not judged)"))
c = np.array([[float(x) for x in l.split()] for l in open(D / "couette_dns/coue986.dat")
              if l.strip() and l.strip()[0].isdigit() and len(l.split()) >= 7])
q, dd, _ = profile(c[:, 1], c[:, 2], c[:, 3]**2, c[:, 4]**2, c[:, 5]**2, -np.abs(c[:, 6]), 1.0)
qq, dq = at(c[1:-1, 0], q[1:-1], F), at(c[1:-1, 0], dd[1:-1], F)
x, z = np.median(qq / Q0), np.median(dq - D0)
print("Couette 986 %18.3f %+8.3f   %s" % (x, z, verdict(x, z)))
