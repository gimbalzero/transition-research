"""ASBM first code (src/turbmom/b1d_asbm.py): exact laminar solutions and manufactured solutions of the model.

SPEC section 8, items 1 and 2.  No frozen row is solved.  Laminar: turbulence set to zero, the mean equation alone.
Manufactured: smooth u, k, w2 with k = dk/dn = 0 and w2 = k'' at walls, the blocking function given exactly, sources
computed from the continuous operator (closure of the code, fluxes differentiated by fourth-order differences).
"""
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.special import i0, k0

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_asbm as B  # noqa: E402

N = (50, 100, 200, 400)


# ------------------------------------------------------------------ laminar
def laminar(flow, n, **kw):
    """velocity (and G) of the mean equation with k = 0: linear, solved by one exact Newton step."""
    P = B.Problem(B.case(flow, **kw), n, stretch=2.0)
    x = B.initial(P, 1.0)
    x[1:3 * (n + 1):3] = -200.0
    free = list(range(0, 3 * (n + 1), 3)) + ([3 * (n + 1)] if P.gG else [])
    for _ in range(2):
        R = P.residual(x)
        rows = list(range(0, 3 * (n + 1), 3)) + ([3 * (n + 1)] if P.gG else [])
        J = np.zeros((len(rows), len(free)))
        for j, ix in enumerate(free):
            dx = np.zeros_like(x)
            dx[ix] = 1.0  # the momentum equation is linear in u and G
            J[:, j] = P.residual(x + dx)[rows] - R[rows]
        x[free] += np.linalg.solve(J, -R[rows])
    u, _, _, G, _ = P.unpack(x)
    return P, u, G


def laminar_exact(flow, c, r, G):
    nu, (y0, y1) = c["nu"], c["y"]
    if flow in ("channel", "open_channel"):
        return G / (2 * nu) * r * (2 - r)
    if flow == "pipe":
        return G / (4 * nu) * (1 - r ** 2)
    if flow == "annulus_axial":
        b = (y1 ** 2 - y0 ** 2) / np.log(y1 / y0)
        return G / (4 * nu) * (y1 ** 2 - r ** 2 - b * np.log(y1 / r))
    if flow == "couette":
        return r
    if flow in ("cp_kkh", "cp_cpqs"):
        return r / 2 + G / (2 * nu) * r * (2 - r)
    if flow == "cp_corenflos":
        return c["u"][0] * (1 - r) + G / (2 * nu) * r * (1 - r)
    if flow == "cp_cheng":
        return G / (2 * nu) * r * (4 - r)
    if flow == "rotating_channel":
        return G / (2 * nu) * r * (2 - r)
    if flow == "curved_channel":  # (1/r^2) d/dr (r^2 nu (w' - w/r)) + G/r = 0, w = 0 at both walls
        part = lambda s: -G / (2 * nu) * s * np.log(s)
        A = np.array([[y0, 1 / y0], [y1, 1 / y1]])
        c1, c2 = np.linalg.solve(A, [-part(y0), -part(y1)])
        return part(r) + c1 * r + c2 / r
    if flow == "injection":
        V = c["V"]
        e = (np.exp(V * r / nu) - 1) / (np.exp(2 * V / nu) - 1)
        return G / V * (r - 2 * e)
    raise ValueError(flow)


LAM = [("channel", dict(Re_tau=40.0)), ("open_channel", dict(Re_b=200.0)), ("pipe", dict(Re_b=200.0)),
       ("annulus_axial", dict(alpha=0.3, R_b=300.0)), ("couette", dict(Re_c=300.0)),
       ("cp_kkh", dict(Uw_delta_over_nu=200.0, minus_dP_dx_delta_over_rhoUw2=0.01)),
       ("cp_cpqs", dict(Re_Uw_h_over_nu=300.0, P=0.012)), ("cp_corenflos", dict(Re_q=200.0, Re_w=150.0)),
       ("cp_cheng", dict(Re=200.0)), ("rotating_channel", dict(Re_b=200.0, Ro=0.4)),
       ("curved_channel", dict(Re_b=300.0, r_c_over_H=4.0)), ("injection", dict(Re_m=200.0, v0_over_Um=0.02))]


def run_laminar():
    print("1. laminar: largest |u - exact| / max|exact| (limit 1e-4)")
    for flow, kw in LAM:
        out = []
        for n in N[:3]:
            P, u, G = laminar(flow, n, **kw)
            ex = laminar_exact(flow, P.c, P.y, G)
            out.append(np.max(np.abs(u - ex)) / np.max(np.abs(ex)))
        print(f"   {flow:18s}" + "".join(f"  n {n}: {e:.2e}" for n, e in zip(N, out)) + f"  G {G:.6g}")


# ------------------------------------------------------------------ manufactured
def manufactured(kind, wf):
    """(case, exact fields u, k, w2, Phi as functions of the coordinate)."""
    nu, L, A = 0.01, 0.2, 0.3
    if kind == "planar":
        y0, m = 0.0, 0
    elif kind in ("annulus", "curved", "curved_hi"):
        y0, m = 1.0, 1
    elif kind == "curved_lo":
        y0, m = 5.0, 1
    else:
        y0, m = 0.0, 1  # pipe
    if kind == "pipe":
        y1 = 1.0
        u = lambda y: 2.0 - y ** 2 - 0.2 * y ** 4
        k = lambda y: A * (1 - y ** 2) ** 2 * (1 + 0.3 * y ** 2)
        w2 = lambda y: 8 * A * 1.3 * (0.6 + 0.4 * y ** 2)  # k''(1) = 8 A 1.3
        phi = lambda y: i0(y / L) / i0(y1 / L)
    else:
        y1 = y0 + 2.0
        s = lambda y: y - y0
        if kind == "curved":  # shear of one sign; r of eq. 3.23 crosses 1 inside
            u = lambda y: y * (s(y) - 0.1 * s(y) ** 2)
        elif kind == "curved_hi":  # eta_m > 1 and r > 1 everywhere
            u = lambda y: y * (1.0 + 0.5 * s(y))
        elif kind == "curved_lo":  # eta_m < 1 and r < 1 everywhere
            u = lambda y: y * (1.0 - 0.4 * s(y))
        else:
            u = lambda y: 2.0 * s(y) - 0.2 * s(y) ** 2
        k = lambda y: A * (s(y) * (2 - s(y))) ** 2 * (1 + 0.2 * s(y))
        w2 = lambda y: 8 * A * (1 + 0.2 * s(y)) * (1 + 0.5 * s(y) * (2 - s(y)))
        if m == 0:
            phi = lambda y: np.cosh((y - 1) / L) / np.cosh(1 / L)
        else:
            M = np.array([[i0(y0 / L), k0(y0 / L)], [i0(y1 / L), k0(y1 / L)]])
            a, b = np.linalg.solve(M, [1.0, 1.0])
            phi = lambda y: a * i0(y / L) + b * k0(y / L)
    c = dict(flow="mms", m=m, y=(y0, y1), ends=("wall", "wall"), u=(float(u(y0)), float(u(y1))), G=0.0, bulk=None,
             wf=wf, V=0.0, mode="azimuthal" if kind.startswith("curved") else "axial", bulk_weight="area", nu=nu, utau0=0.5)
    if kind == "pipe":
        c.update(ends=("sym", "wall"), u=(None, float(u(y1))))
    return c, u, k, w2, phi


def sources(c, u, k, w2, phi):
    """the continuous operator's residual, with the sign the code adds: returns (su, sk, sw) callables."""
    helper = B.Problem.__new__(B.Problem)
    helper.c, helper.o = c, dict(B.DEFAULTS)
    nu, m, h = c["nu"], c["m"], 2e-4

    def d(f, y):
        return (-f(y + 2 * h) + 8 * f(y + h) - 8 * f(y - h) + f(y - 2 * h)) / (12 * h)

    lh = lambda y: np.sqrt(np.maximum(k(y), 0) / w2(y))

    def state(y):
        s, o = helper.rates(d(u, y), u(y), y if c["y"][0] > 0 or m == 0 else y)
        psi = 1 - phi(y)
        S = helper.parts(s, o, k(y), w2(y), psi, lh(y), d(lh, y))
        return s, o, S

    def fluxes(y):
        s, o, S = state(y)
        tau = nu * s - 2 * k(y) * S["r12"]
        Dt = B.DIFF * B.ALPHA * S["r22"] * np.sqrt(k(y)) * S["l"] / S["F"]
        rw = y ** 2 if c["mode"] == "azimuthal" else y ** m
        Am = y ** m if m else np.ones_like(y)
        return rw * tau, Am * (nu + Dt / B.SIGK) * d(k, y), Am * (nu + Dt / B.SIGW) * d(lambda z: 0.5 * w2(z), y)

    def all_sources(y):
        s, o, S = state(y)
        Fu, Fk, Fw = (d(lambda z, i=i: fluxes(z)[i], y) for i in range(3))
        Am = y ** m if m else 1.0
        ru = Fu / (y ** 2 if c["mode"] == "azimuthal" else Am)
        kk, ww = k(y), w2(y)
        rk = -2 * kk * S["r12"] * s - S["eps"] + Fk / Am
        rw = (ww * S["f12"] * s - (B.CT - 9 * S["rdf"] * B.CP) * ww * np.sqrt(kk) / S["l"]
              - B.CNU * nu * ww / S["l"] ** 2 + Fw / Am)
        return -ru, -rk, -rw

    return all_sources


def mms(kind, wf, label):
    c, u, k, w2, phi = manufactured(kind, wf)
    src = sources(c, u, k, w2, phi)
    errs = []
    for n in N:
        y = B.grid(c, n, 2.0)
        lo, hi = c["y"]
        inner = np.clip(y, lo + 1e-3 * (hi - lo) / n, hi - 1e-3 * (hi - lo) / n)
        # sources at the nodes; wall nodes are not used by the equations
        cache = src(inner)
        source = (lambda z, v=cache[0]: v,
                  lambda z, v=cache[1], y=y: v[np.searchsorted(y, z)],
                  lambda z, v=cache[2], y=y: v[np.searchsorted(y, z)])
        P = B.Problem(c, n, stretch=2.0, source=source, phi_exact=phi)
        for i in P.wallidx:  # the wall condition is w2 = k''(0): no source there
            cache[2][i] = 0.0
        if c["ends"][0] == "sym":
            cache[0][0] = src(np.array([2e-3 / n]))[0][0]
            cache[1][0] = src(np.array([2e-3 / n]))[1][0]
            cache[2][0] = src(np.array([2e-3 / n]))[2][0]
        x = np.zeros(3 * (n + 1) + P.nglob)
        v = x[:3 * (n + 1)].reshape(n + 1, 3)
        v[:, 0] = u(y)
        v[:, 1] = np.where(P.kset, np.log(np.where(P.kset, k(y), 1.0)), 0.0)
        v[:, 2] = np.log(w2(y))
        x[-1] = 0.5
        x, ok, its = B.iterate(P, x, tol=1e-10, dt0=10.0)
        uu, kk, ww, _, _ = P.unpack(x)
        e = (np.max(np.abs(uu - u(y))) / np.max(np.abs(u(y))), np.max(np.abs(kk - k(y))) / np.max(k(y)),
             np.max(np.abs(ww - w2(y)) / w2(y)))
        errs.append(e)
        print(f"   {label:22s} n {n:4d} converged {ok}  err u {e[0]:.3e}  k {e[1]:.3e}  w2 {e[2]:.3e}", flush=True)
    order = [np.log2(errs[-2][i] / errs[-1][i]) for i in range(3)]
    print(f"   {label:22s} observed order (last pair): u {order[0]:.2f}  k {order[1]:.2f}  w2 {order[2]:.2f}")


def regimes(kind):
    """eta_m and r - 1 of the manufactured field (tau at the exact fields is not needed for the signs printed)."""
    c, u, k, w2, phi = manufactured(kind, 0.0)
    y = np.linspace(c["y"][0] + 0.05, c["y"][1] - 0.05, 39)
    du = (u(y + 1e-5) - u(y - 1e-5)) / 2e-5
    em = np.abs(du + u(y) / y) / np.abs(du - u(y) / y)
    print(f"   {kind:10s} eta_m from {em.min():.3f} to {em.max():.3f}")


def run_mms():
    for kind in ("curved_lo", "curved_hi", "curved"):
        regimes(kind)
    print("2. manufactured solutions of the whole system (errors relative to the field's largest value, w2 local)")
    for kind, wf, label in (("planar", 0.0, "planar, no rotation"), ("planar", 0.3, "planar, 0<eta_f<1"),
                            ("planar", -0.4, "planar, eta_f<0"), ("planar", 4.0, "planar, eta_f>1"),
                            ("annulus", 0.0, "annulus (r)"), ("curved_lo", 0.0, "curved, eta_m<1"),
                            ("curved_hi", 0.0, "curved, eta_m>1, r>1"), ("curved", 0.0, "curved, r crosses 1"),
                            ("pipe", 0.0, "pipe (r)")):
        mms(kind, wf, label)


if __name__ == "__main__":
    np.seterr(all="ignore")
    run_laminar()
    run_mms()
