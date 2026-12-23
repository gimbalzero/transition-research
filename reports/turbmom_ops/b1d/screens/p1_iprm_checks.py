"""Checks of p1_iprm.py on exact limits only (../p1_carrier.md, section 2, X1 to X5, and identities). No turbulence data, no published model result.
Exits non-zero if one fails."""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p1_iprm as m

rng = np.random.default_rng(5)
I, bad = np.eye(3), 0
TEST = dict(rho=1.7, kap=6.0, C0=11 / 3, Cs=3.0, Cw=0.0)                              # arbitrary constants
Z = np.zeros((3, 3))


def check(name, value, limit):
    global bad
    bad += not value <= limit
    print(f"{'ok  ' if value <= limit else 'FAIL'} {name}: {value:.1e} (limit {limit:.0e})")


def rapid_shear(t, nx=400, nf=400):
    """Plain shear of isotropic turbulence without viscosity or nonlinearity, closed form per wave vector (Townsend's integrals). Not the code under test."""
    g, w = np.polynomial.legendre.leggauss(nx)
    a = np.arcsinh(200.0)
    k1, w1 = np.sinh(a * g) / 200, w * a * np.cosh(a * g) / 200                      # points crowd at k1 = 0
    f = 2 * np.pi * (np.arange(nf) + 0.5) / nf
    k1, f = (x.ravel() for x in np.meshgrid(k1, f, indexing="ij"))
    w = np.repeat(w1, nf) / nf / 2
    s = np.sqrt(np.maximum(1 - k1**2, 0))
    k2, k3 = s * np.cos(f), s * np.sin(f)
    h, k2t = np.hypot(k1, k3), k2 - k1 * t
    kt = k1**2 + k2t**2 + k3**2
    d = np.arctan2(k2, h) - np.arctan2(k2t, h)
    j1, j2 = d / (k1 * h), ((k2 - k2t / kt) + d / h) / (2 * h**2 * k1)
    k = np.array([k1, k2, k3])
    M = np.zeros((3, 3, len(k1)))
    M[0, 0] = M[2, 2] = 1
    M[1, 1], M[0, 1], M[2, 1] = 1 / kt, -j1 + 2 * k1**2 * j2, 2 * k1 * k3 * j2
    P = I[:, :, None] - k[:, None] * k[None]
    R = np.einsum("iaq,abq,jbq,q->ij", M, P, M, w)
    return R / np.trace(R) - I / 3


def random_state(nt=10):
    n, R = m.isotropic(nt)
    A = rng.normal(size=(3, 3))
    P = I - n[:, :, None] * n[:, None, :]
    Q = I + 0.4 * (A + A.T)
    Q = Q @ Q.T
    return n, np.einsum("pik,kl,plj->pij", P, Q, P) * rng.uniform(0.5, 1.5, len(n))[:, None, None] * np.trace(R, axis1=1, axis2=2)[:, None, None]


def traceless():
    G = rng.normal(size=(3, 3))
    return G - np.trace(G) / 3 * I


n, R = m.isotropic(16)
G = traceless()
dn, dR = m.rhs(n, R, G, m.coriolis(rng.normal(size=3)), 0.0, TEST)
S = (G + G.T) / 2
check("X2 first response of isotropic turbulence, any gradient and rotation: db/dt + 4/15 S", abs(dR.sum(0) - np.trace(dR.sum(0)) * I / 3 + 4 / 15 * S).max(), 1e-12)
check("X2 rapid pressure of isotropic turbulence is 2/5 q^2 S", abs(m.rapid_pressure(n, R, 2 * G) - 0.4 * S).max(), 1e-12)

shear = Z.copy()
shear[0, 1] = 1.0
check("the closed form itself, points halved, S t 20 (a fifteenth of the limit it is used for)", abs(rapid_shear(20) - rapid_shear(20, 200, 200)).max(), 2e-4)
ref = [rapid_shear(t) for t in (1, 2, 4, 6, 8)]
for nt in (24, 48):
    got = m.march(*m.isotropic(nt), [0, 1, 2, 4, 6, 8], shear, Z, TEST, epsk=lambda t: 0.0, dt=0.02)
    check(f"X1 rapid shear to S t 8 against the closed form, {nt} x {2 * nt} directions: b", max(abs(g["b"] - r).max() for g, r in zip(got[1:], ref)), 2e-2 if nt == 24 else 3e-3)

# rotation: axes G_12 = S, Omega_3 = -R S/2, so that R = -1 is zero absolute vorticity
frame = lambda R: m.coriolis([0, 0, -R / 2])
check("R = -1 has zero absolute vorticity: skew part of G + W/2", abs((shear + frame(-1) / 2) - (shear + frame(-1) / 2).T).max(), 1e-15)
nz, e = np.array([[0, 0, 1.0]]), []
for R in (-1.5, -1.0, -0.5, 0.5):                                                      # n along the span: no pressure; u' = -(1 + R) v, v' = R u, by hand
    L = np.array([[0, -(1 + R)], [R, 0]])
    U = np.eye(2) + sum(np.linalg.matrix_power(L * 3, j) / math.factorial(j) for j in range(1, 40))
    o = m.march(nz, np.diag([0.5, 0.5, 0])[None], [0, 3], shear, frame(R), TEST, epsk=lambda t: 0.0, dt=0.01)[-1]
    X = U @ U.T / 2
    e.append(max(abs(np.exp(o["lnk"]) - np.trace(X)), abs(o["b"][:2, :2] + np.eye(2) / 3 - X / np.trace(X)).max()))
check("eddies with n along the span at R = -3/2, -1, -1/2, +1/2 against the hand solution", max(e), 1e-7)
for R, k in ((-1.0, 7.1), (0.5, 0.82), (-1.5, 0.56)):                                  # the judge's separate computation, two digits
    o = m.solve(26, [0, 14], shear, frame(R), TEST, epsk=lambda t: 0.0, dt=0.05)[-1]
    check(f"linear theory, isotropic start, R {R:+.1f}: k(14)/k(0) = {np.exp(o['lnk']):.3f} against the judge's {k}", abs(np.exp(o["lnk"]) / k - 1), 0.012)

n, R = random_state()
W = m.coriolis([0.3, -0.8, 0.5])
g = m.march(n, R, [0, 3], Z, W, TEST, epsk=lambda t: 0.0, dt=0.01)
check("X3 rotation alone keeps the energy: change of ln k over 3 time units", abs(g[-1]["lnk"]), 1e-9)

G = traceless()
dn, dR = m.rhs(n, R, G, W, 1.3, TEST)
check("X4 rate of R|n . n, full model", abs(np.einsum("pij,pj->pi", dR, n) + np.einsum("pij,pj->pi", R, dn)).max() / abs(dR).max(), 1e-12)
check("X4 rate of |n|", abs((dn * n).sum(1)).max(), 1e-12)
q2 = np.trace(R.sum(0))
check("identity dk/dt = P - eps, full model", abs(np.trace(dR.sum(0)) / 2 - m.production(R, G) + 1.3 * q2 / 2), 1e-12)
a, b = m.rhs(n, R, G, W, 1.3, TEST)[1], m.rhs(n, R, G, W, 1.3, {**TEST, "kap": 0.0})[1]
check("the scrambling term leaves each direction's energy alone", abs(np.trace(a - b, axis1=1, axis2=2)).max(), 1e-14)
check("and is not zero (size)", 1.0 if abs(a - b).max() < 1e-6 else 0.0, 0.5)

# X5: eddies at right angles to the rotation axis don't feel Omega, but feel a shear in that plane
ph = np.linspace(0, np.pi, 40, endpoint=False)
n5 = np.array([np.cos(ph), np.sin(ph), 0 * ph]).T
R5 = (I - n5[:, :, None] * n5[:, None, :]) / 80
Gp = Z.copy()
Gp[2, 0], Gp[1, 0] = 1.0, 0.4
r0, r1 = (m.rhs(n5, R5, Gp, m.coriolis([0, 0, w]), 0.0, TEST) for w in (0.0, 2.0))
check("X5 effect of Omega on eddies with n at right angles to it", max(abs(r0[0] - r1[0]).max(), abs(r0[1] - r1[1]).max()), 1e-15)
r2 = m.rhs(n5, R5, Gp - np.array([[0, 0, 0], [0.4, 0, 0], [0, 0, 0]]), Z, 0.0, TEST)
check("X5 and A does act on them (size)", 0.0 if abs(r2[1] - r0[1]).max() > 1e-4 else 1.0, 0.5)

# the same flow in two frames: shear in a frame turning at om, and seen from outside, where the gradient turns
om = 0.35
rot = lambda t: np.array([[np.cos(om * t), -np.sin(om * t), 0], [np.sin(om * t), np.cos(om * t), 0], [0, 0, 1.0]])
spin = np.array([[0, -om, 0], [om, 0, 0], [0, 0, 0]])
st = random_state()
inside = m.march(*st, [0, 4], shear, m.coriolis([0, 0, om]), TEST, epsk0=0.4, dt=0.01)[-1]
outside = m.march(*st, [0, 4], lambda t: rot(t) @ shear @ rot(t).T + spin, Z, TEST, epsk0=0.4, dt=0.01)[-1]
check("full model, eps equation on, is the same in two frames: b", abs(rot(4).T @ outside["b"] @ rot(4) - inside["b"]).max(), 1e-7)
check("and ln k", abs(outside["lnk"] - inside["lnk"]), 1e-7)

g = m.march(*m.isotropic(8), [0, 10], Z, Z, TEST, epsk0=1.0, dt=0.01)[-1]
check("isotropic decay as t^-1.2 for C0 = 11/3", abs(g["lnk"] + 1.2 * np.log(1 + 10 / 1.2)), 1e-8)
check("and stays isotropic", abs(g["b"]).max(), 1e-9)

G = traceless()
x = [m.march(*random_state(), [0, 1], 0 * G, Z, TEST, epsk0=1.0, dt=0.01)[-1]["lnk"] for _ in range(2)]
check("energy loss without gradient does not depend on the state's shape (follows eps only)", abs(x[0] - x[1]), 1e-7)
e = []
for dt in (0.04, 0.02, 0.01):
    e.append(m.march(*m.isotropic(12), [0, 4], shear, m.coriolis([0, 0, 0.2]), TEST, epsk0=0.4, dt=dt)[-1]["b"])
check("time step: order of convergence below 3.5", 0.0 if np.log2(abs(e[0] - e[1]).max() / abs(e[1] - e[2]).max()) > 3.5 else 1.0, 0.5)
# direction sets placed by maps
A = [np.diag([1, 30, 1.0]) @ np.linalg.qr(rng.normal(size=(3, 3)))[0], I + 5 * rng.normal(size=(3, 3))]
for nt, lim in ((12, 1e-2), (24, 1e-3)):
    nn, ww = m.adapted(nt, A)
    t4 = np.einsum("p,pi,pj,pk,pl->ijkl", ww, nn, nn, nn, nn)
    ex = (np.einsum("ij,kl->ijkl", I, I) + np.einsum("ik,jl->ijkl", I, I) + np.einsum("il,jk->ijkl", I, I)) / 15
    check(f"joined direction sets, arbitrary maps, {nt}: fourth moment of an even distribution", abs(t4 - ex).max(), lim)
got = m.solve(18, [0, 4, 8, 20], shear, Z, TEST, epsk=lambda t: 0.0, dt=0.04)
check("rapid shear to S t 20 with joined sets against the closed form: b", max(abs(g["b"] - rapid_shear(t)).max() for g, t in zip(got[1:], (4, 8, 20))), 3e-3)
print("ALL CHECKS PASS" if not bad else f"{bad} CHECKS FAIL")
sys.exit(bad > 0)
