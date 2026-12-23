"""Paper checks for ideas/v2_ten_ideas_b.md (ideas 11 to 20). Reads calibration data only: simulated channel 1000 and 5186, pipe 360, 550, 1000 (not wall rows; the
channel at 1000 is a twin of the open-channel row at Re_b 20000, so it is printed and not used to set s). No row target, no friction value, no flow solve."""
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import iv, jv, j0

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "../../../../data/wall_budget_dns")
K, A, P, Q = .401, 25.2, .639, .352
T = lambda f: np.loadtxt(os.path.join(DATA, f), comments=("%", "#"))
H = np.array([.5, .6, .7, .8, .9])


def nut(kind, tag):
    if kind == "channel":
        m, v = (T(f"channel_lee_moser/LM_Channel_{tag}_{n}_prof.dat") for n in ("mean", "vel_fluc"))
        y, S, uv = m[:, 0], np.gradient(m[:, 2], m[:, 1]), -v[:, 5]
        yp = m[:, 1]
    else:
        a = T(f"pipe_el_khoury/pipe_{tag}.dat")
        a = a[np.argsort(a[:, 1])]
        y, yp, S, uv = a[:, 0], a[:, 1], abs(a[:, 6]), abs(a[:, 5])
    h = np.interp(.5, y, yp) / .5
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.interp(H, y, uv / S) / h


print("== 11. local law at each instant, slow stress s*xi added everywhere (xi normal, units of the mean wall stress)")
X, WX = np.polynomial.hermite_e.hermegauss(201)
WX = WX / WX.sum()


def cuts(eta, s):
    return sorted({-9., 9., *(c for c in (-(1 - eta) / s, -1 / s) if -9 < c < 9)})


GX, GW = np.polynomial.legendre.leggauss(60)


def nu_mean(eta, s, extra=0., geo=0.):               # viscosity = mean stress / mean of the shears; extra: exponent on stress, geo: on r/R
    t = 1 - eta
    c, tot, nrm = cuts(eta, s), 0., 0.
    for lo, hi in zip(c, c[1:]):                      # graded towards both ends, where the shear is singular but integrable
        q = (GX + 1) / 2
        for x, j in ((lo + (hi - lo) / 2 * q**4, 4 * q**3), (hi - (hi - lo) / 2 * q**4, 4 * q**3)):
            w = GW / 2 * j * (hi - lo) / 2 * np.exp(-x * x / 2) / np.sqrt(2 * np.pi)
            tot += np.sum(w * inst(t, eta, s, extra, geo, x))
            nrm += np.sum(w)
    return t / (tot / nrm)


def inst(t, eta, s, extra, geo, x):
    ti = t + s * x
    ti = np.where(np.abs(ti) < 1e-14, 1e-14, ti)
    th = np.minimum(np.abs(ti) / np.maximum(np.abs(1 + s * x), 1e-14), 1)
    return np.sign(ti) * np.sqrt(np.abs(ti)) / (K * eta * th**(P + extra) * t**geo)


meas = {("channel", "1000"): nut("channel", "1000"), ("channel", "5200"): nut("channel", "5200")} | {("pipe", t): nut("pipe", t) for t in ("360", "550", "1000")}
show = lambda n, v, f="7.4f": print(f"   {n:52s}" + " ".join(f"{q:{f}}" for q in v))
show("y/h", H, "7.1f")
for (k, t), v in meas.items():
    show(f"measured nu_t/(u_tau h), {k} {t}", v)
show("version 1, channel", [K * e * (1 - e)**(P + .5) for e in H])
show("version 1, pipe", [K * e * (1 - e)**(P + Q + .5) for e in H])
s = brentq(lambda q: nu_mean(.9, q) - meas[("channel", "5200")][-1], .02, .8)
print(f"   s set at y/h 0.9 on channel 5186: {s:.4f}")
lin = [nu_mean(e, s) for e in H]
show("idea 11, channel", lin)
show("   over measured 5186, less 1", np.array(lin) / meas[("channel", "5200")] - 1, "+7.2f")
pa = np.array([nu_mean(e, s, geo=Q) for e in H])
pb = np.array([nu_mean(e, s, extra=Q) for e in H])
show("idea 11, pipe, r/R factor kept", pa)
show("   over measured pipe 1000, less 1", pa / meas[("pipe", "1000")] - 1, "+7.2f")
show("repair: r/R read as the instant stress, pipe", pb)
for t in ("360", "550", "1000"):
    show(f"   over measured pipe {t}, less 1", pb / meas[("pipe", t)] - 1, "+7.2f")
rng = np.random.default_rng(1)
z = rng.standard_normal(4_000_000)
for nm, kw in (("channel", {}), ("pipe, repair", {"extra": Q})):
    g = (kw.get("extra", 0.), 0.)
    mc = .1 / np.mean(inst(.1, .9, s, *g, z))
    print(f"   second way (4 million random draws), {nm} at 0.9: {mc:.4f} against {nu_mean(.9, s, **kw):.4f}")
sp = [brentq(lambda q: nu_mean(.9, q, extra=Q) - meas[("pipe", t)][-1], .02, .9) for t in ("360", "550", "1000")]
print("   s that the pipe itself would ask for (repair), 360, 550, 1000: " + ", ".join(f"{v:.3f}" for v in sp))


def shear(tau, yp, thp=1.):                          # viscous law at given stress, version 1's damping
    a = np.abs(tau)
    l = K * yp * (1 - np.exp(-yp * np.sqrt(a) / A)) * thp
    return np.sign(tau) * 2 * a / (1 + np.sqrt(1 + 4 * l * l * a))


yp = np.concatenate([[0], np.geomspace(1e-3, 3e4, 6000)])
for q in (s,):
    ti = 1 + q * X
    Sm = np.sum(WX[:, None] * shear(ti[:, None], yp[None, :]), 0)
    S0 = shear(1., yp)
    U = lambda v: np.concatenate([[0], np.cumsum(.5 * (v[1:] + v[:-1]) * np.diff(yp))])
    d = U(Sm) - U(S0)
    le, l0 = (np.sqrt(np.maximum(1 - v, 0)) / v for v in (Sm, S0))
    print("   constant-stress layer: velocity shift at y+ 100, 1000, 10000: " + ", ".join(f"{np.interp(a, yp, d):+.3f}" for a in (100, 1000, 1e4)))
    print("   mixing length over version 1's at y+ 5, 15, 60, 80, 100: " + ", ".join(f"{np.interp(a, yp[1:], le[1:] / l0[1:]):.3f}" for a in (5, 15, 60, 80, 100)))
e = np.linspace(.02, .9999, 2000)
dS = np.array([(1 - a) / nu_mean(a, s) for a in e]) - (1 - e)**(.5 - P) / (K * e)
dU = np.concatenate([[0], np.cumsum(.5 * (dS[1:] + dS[:-1]) * np.diff(e))])
print(f"   channel, outer part: centre velocity {dU[-1]:+.3f}, bulk velocity {np.sum(.5 * (dU[1:] + dU[:-1]) * np.diff(e)):+.3f} (units u_tau)")

print("== 12. stretched coordinate: pipe over channel, needed length (supply-law log, Re_tau 1000 and 550/547)")
n = np.array([.2, .3, .4, .5])
need = np.array([.061, .075, .086, .092]) / np.array([.067, .088, .102, .111])
need5 = np.array([.065, .082, .091, .094]) / np.array([.069, .090, .104, .113])
for nm, v in (("exact map, physical stress factor", -np.log(1 - n) * (1 - n) / n), ("exact map, stress mapped too", -np.log(1 - n) * (1 - n)**(1 + P) / n),
              ("repair: mean circumference below the eddy", 1 - n / 2), ("version 1 (q fitted)", (1 - n)**Q)):
    print(f"   {nm:44s}", np.round(v, 3), "off by", np.round(v / need - 1, 3), "| 550:", np.round(v / need5 - 1, 3))

print("== 14. second invariant I = R u2 + (1+R)(v2+w2)")
for al in (.406, .455, .504):
    for ph in (2 / 3, 1.):
        g = 1 - al / ph
        X14 = lambda R: al + R * (2 * al - g - 1) - 2 * g * R * R
        Rc = brentq(X14, 0, 5)
        sl = -(2 * al - g - 1) / al
        print(f"   cross-plane share {al:.3f}, returned share {ph:.2f}: stress factor at -1, -1/2: {X14(-1) / al:.2f}, {X14(-.5) / al:.2f}; ends at R {Rc:+.2f}; beta {.75 * sl:.2f}")

for q in (.176 - .035, .176, .176 + .035):           # if pressure did nothing (which the equations forbid): v2 share q, returned isotropically
    print(f"   pressure switched off, v2 share {q:.3f}: beta {.75 * 2 * (1 - 3 * q) / q:.2f}")

print("== 15. territory: plane gap, walls 1 (strong) and 2, r = tau1/tau2")
d = (np.arange(400000) + .4567) / 400000
for sg in (-1, 1):
    for r in (1.5, 3., 10., 100.):
        t2 = sg / r
        tau = 1 - (1 - t2) * d
        l1, l2 = K * d * np.minimum(np.abs(tau), 1)**P, K * (1 - d) * np.minimum(np.abs(tau) * r, 1)**P
        bnew = np.sqrt(r) / (1 + np.sqrt(r))
        bold = r / (1 + r) if sg < 0 else .5
        f = lambda b: np.sign(tau) * np.sqrt(np.abs(tau)) / np.where(d < b, l1, l2)
        dv = np.sum((f(bnew) - f(bold)))* (d[1] - d[0])
        i = np.searchsorted(d, bnew)
        print(f"   {'opposite' if sg < 0 else 'same'} sign, r {r:5.1f}: border {bold:.3f} -> {bnew:.3f}, viscosity jump {l2[i] / l1[i] - 1:+.2f}, velocity difference changes by {dv:+.4f} u_tau1")

print("== 16. compression energy over wall-normal energy = p'^2/(rho a v')^2, with p'+ 3, v'+ 0.5 to 1")
for m in (.05, .1):
    print(f"   M_tau {m}: {9 * m * m / 1:.3f} to {9 * m * m / .25:.3f}; published shift 19.3 M_tau / 17 = {19.3 * m / 17:.3f}")

print("== 18. two populations of long eddies, isotropic births, uniform ages up to X1 and X2 (units 1/S)")


def pop(X, B):                                       # mean -uv, mean k over one life; births u0^2 = a0^2 = 1
    t = np.linspace(0, X, 801)
    z = 2 * np.sqrt(abs(B)) * t
    e = t * t / 4 if abs(B) < 1e-9 else ((1 - j0(z)) if B > 0 else (1 - iv(0, z))) / (4 * B)
    return e[-1] / X, 1 + np.trapezoid(e, t) / X


def state(w, X1, X2, B, x=1.):
    a, b = pop(X1 * x, B), pop(X2 * x, B)
    return (1 - w) * a[0] + w * b[0], (1 - w) * a[1] + w * b[1]


def b_of(w, X1, X2):
    uv, k = state(w, X1, X2, 0)
    return (2 * k - 1) / (2 * k) - 1 / 3, .5 / (2 * k) - 1 / 3, uv / (2 * k)


def fac(w, X1, X2, R):                               # production = loss fixes the turnover; stress factor 1/x^3 at given shear and size
    B = R * (1 + R)
    c = np.divide(*state(w, X1, X2, 0))
    f = lambda x: x * np.divide(*state(w, X1, X2, B, x)) - c
    xs = np.geomspace(.2, 6, 60)
    v = [f(q) for q in xs]
    for q0, q1, v0, v1 in zip(xs, xs[1:], v, v[1:]):
        if v0 < 0 <= v1:
            return brentq(f, q0, q1)**-3.
    return 0.


from scipy.optimize import differential_evolution


def beta(w, X1, X2):                                 # exact first order in B: production = loss, and with lives held fixed instead
    m = lambda n: (1 - w) * X1**n + w * X2**n
    return .75 * ((1 + m(2) / 12) * m(3) / (4 * m(1)) - m(4) / 80), m(3) / (8 * m(1))


def cost(q, which):
    b = b_of(*q)
    pen = max(abs(b[0] - .212) - .049, 0) + max(abs(b[1] + .157) - .035, 0) + max(abs(b[2] - .156) - .010, 0)
    return 10 + 100 * pen if pen > 0 else -beta(*q)[which]


for which, nm in ((0, "search over two populations, lives follow the turnover"),):
    for hi in (8.,):
        r = min((differential_evolution(cost, [(0, .5), (.02, 1.8), (1.5, hi)], args=(which,), seed=sd, maxiter=60, popsize=12, tol=1e-9) for sd in (2, 3)), key=lambda v: v.fun)
        q = r.x
        num = (1 - fac(*q, 1e-3)**.5) / 1e-3
        print(f"   {nm}, X2 up to {hi:3.0f}: largest beta {-r.fun:.2f} at share {q[0]:.4f}, X1 {q[1]:.2f}, X2 {q[2]:.2f}; b {np.round(b_of(*q), 3)}"
              + (f"; from the full equations {num:.2f}; stress factor at R -1, -1/2, +1/2: " + ", ".join(f"{fac(*q, R):.2f}" for R in (-1, -.5, .5)) if which == 0 else ""))

from scipy.optimize import linprog  # noqa: E402

kmax = .5 / (1 - (.261 + 1 / 3))                      # energy at which b_11 reaches its upper limit


def best(which, cap):                                # any mixture of lives up to cap: linear programme at given k and shear stress
    X = np.unique(np.concatenate([np.linspace(.02, min(cap, 12), 1500), np.geomspace(min(cap, 12), cap, 300)]))
    top = (-9, None, None)
    for kk in np.linspace(1.05, kmax, 40):
        for bb in np.linspace(.146, .166, 11):
            if abs((2 * kk - 1) / (2 * kk) - 1 / 3 - .212) > .049 + 1e-9 or abs(.5 / (2 * kk) - 1 / 3 + .157) > .035 + 1e-9:
                continue
            m1 = 8 * bb * kk
            gain = .75 * (kk * X**3 / (4 * m1) - X**4 / 80) if which == 0 else X**3 / (8 * m1)
            r = linprog(-gain, A_eq=[np.ones_like(X), X**2, X], b_eq=[1, 12 * (kk - 1), m1], bounds=(0, None), method="highs")
            if r.status == 0 and -r.fun > top[0]:
                top = (-r.fun, X[r.x > 1e-7], r.x[r.x > 1e-7])
    return top


for which, nm, caps in ((0, "lives follow the turnover", (8, 30, 60)), (1, "repair: lives held fixed", (8, 16, 30, 60))):
    for cap in caps:
        v, X, w = best(which, cap)
        line = f"   {nm}, any distribution of lives up to {cap}: largest beta {v:.3f}, (life, share) " + ", ".join(f"({a:.2f}, {b:.4f})" for a, b in zip(X, w))
        if which:                                     # stress at R = -1/2 over plain shear for the same births
            line += f"; stress at R -1/2 over plain: {sum(b * pop(a, -.25)[0] for a, b in zip(X, w)) / sum(b * pop(a, 0)[0] for a, b in zip(X, w)):.3g}"
        print(line)

print("== 19. whole streaks around a pipe, spacing 100 wall units")
for re in (181, 250, 300, 361, 550):
    m = 2 * np.pi * re / 100
    print(f"   Re_tau {re}: {m:.2f} -> {round(m)}, spacing changes by {m / round(m) - 1:+.3f}")

print("== 20. width carried across the layer: channel against Couette at the same Re_tau (prescribed stress; calibration channel and pipe, through the row guard)")
sys.path.insert(0, os.path.join(HERE, "../../../../tools"))
from b1d_row_guard import RowGuard  # noqa: E402
from scipy.linalg import solve_banded  # noqa: E402


def width(h, kind, C, A0, n=6000):                   # y+ from 0 to h; L2 = (width/c)^2 relaxes to A0^2/tau + y^2 and diffuses, reach sqrt(C) kappa y
    f = np.geomspace(.02, h, n + 1)
    f[0] = 0
    y = .5 * (f[1:] + f[:-1])
    tau = 1 - y / h if kind != "couette" else np.ones(n)
    r = 1 - f / h if kind == "pipe" else np.ones(n + 1)
    rc = .5 * (r[1:] + r[:-1])
    loc = A0**2 / tau + y**2
    if C == 0:
        return y, tau, loc
    D = r[1:-1] * C * (K * f[1:-1])**2 / np.diff(y)   # rate and diffusivity share the viscosity, so only the reach is left
    a = np.zeros((3, n))
    v = rc * np.diff(f)
    a[1] = v
    a[1, :-1] += D
    a[1, 1:] += D
    a[0, 1:] = a[2, :-1] = -D
    return y, tau, solve_banded((1, 1), a, v * loc)


def speed(y, tau, l):
    S = 2 * tau / (1 + np.sqrt(1 + 4 * l * l * tau))
    dy = np.diff(np.concatenate([[0], .5 * (y[1:] + y[:-1]), [y[-1]]]))
    return S, np.cumsum(S * dy)


yy = np.geomspace(1e-2, 1e4, 20001)
ref = speed(yy, np.ones(yy.size), K * yy * (1 - np.exp(-yy / A)))[1][-1]
A0 = brentq(lambda q: speed(yy, np.ones(yy.size), K * yy * yy / np.sqrt(q * q + yy * yy))[1][-1] - ref, 2, 60)
print(f"   A0 from the channel's additive constant: {A0:.2f}, so width = {100 / A0:.1f} y far out if streaks are 100 wide")
g = RowGuard("ideas-b 20")
probe = np.array([5., 10., 15., 25., 40.])
for C in (0, 1, 4.2):
    for h in (109, 150):                             # a channel at 181 was stopped by the guard (1.9% from an open-channel row) and dropped
        out = {}
        for kind in ("plane", "couette", "pipe"):
            pre = {"plane": {"Re_tau": h}, "pipe": {"Re_b": 2 * h * 14.7}, "couette": {"Re_c": h * (np.log(h) / K + 5)}}[kind]
            with g.solve(kind, **pre) as q:
                y, tau, L2 = width(h, kind, C, A0)
                fac20 = tau**P * (tau**Q if kind == "pipe" else 1)
                l = K * y * y / np.sqrt(L2) * fac20
                lv = K * y * (1 - np.exp(-y * np.sqrt(tau) / A)) * fac20
                U = speed(y, tau, l)[1]
                ub = np.sum(U * tau * np.gradient(y)) * 2 / h if kind == "pipe" else np.sum(U * np.gradient(y)) / h
                q.result(**{"plane": {"Re_tau": h, "Re_b": ub * h}, "pipe": {"Re_b": 2 * ub * h}, "couette": {"Re_c": U[-1] * h}}[kind])
            out[kind] = [np.log(np.interp(probe, y, v)) for v in (l, lv, l / fac20)]
        for a, b in (("plane", "couette"), ("pipe", "plane")):
            print(f"   C {C}, Re_tau {h}, ln(length) {a} less {b} at y+ 5, 10, 15, 25, 40: idea 20 {np.round(out[a][0] - out[b][0], 3)}, version 1 {np.round(out[a][1] - out[b][1], 3)}, width alone {np.round(out[a][2] - out[b][2], 3)}")
g.close()
