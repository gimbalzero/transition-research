"""Exact checks of src/turbmom/v2_plane.py, second part (step 1 of reports/turbmom_ops/ideas/v2_first_channel_plan.md).  Made-up states, no flow solved, no data.
Demands written before the run:
 (a) weight of the exchange against the true nonlinear term: for random Gaussian fields, d2<u u^H>/dt2 = 2 <b b^H> + <b'(u) b(u) u^H> + h.c. (exact, b the Navier-Stokes term);
     the code with memory switched off (one s = 0, weight 1) must give the same within 4 standard errors of the sampling, and the energy column must not fit with the weight 1/2 or 2;
 (b) carrying: in a frame moving along the wall (mean flow plus a constant) R and U evolve the same up to phases: energies per wave after 10 steps agree to 1e-10;
 (c) turning: stirred only by round-in-the-wall-plane motion on a square box, exchange and h turned by 90 degrees are the exchange and h of the turned state (1e-10);
 (d) energy budget: d(mean + fluctuation energy)/dt = driving - dissipation, exact in the equation, to first order in dt: error halves with dt (ratio 1.7 to 2.3);
 (e) time step: difference to the finest falls by a factor 1.7 or more per halving.
First run: (d) missed with dt = 0.004, 0.002, 0.001 (1.3, 1.8, 1.2%).  The exchange is 88 times the net rate in this state, so those steps were too coarse; same demand, finer steps."""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from turbmom.v2_plane import MULT, SYM, Plane, herm  # noqa: E402

rng = np.random.default_rng(11)
at = lambda p: {(a, b): m for m, (a, b) in enumerate(zip(p.ix, p.iz))}


def factor(p, n=4, fall=0.6):
    """x with R = x x^H, R(-k) = conj R(k)"""
    f = np.r_[np.exp(-fall * np.arange(p.M - p.Nd)), np.exp(-fall * np.arange(p.Nd))]
    x, w = np.zeros((p.nw, p.M, n), complex), at(p)
    for m in range(p.nw):
        if p.iz[m] == 0 and p.ix[m] < 0:
            continue
        x[m] = (rng.normal(size=(p.M, n)) + 1j * rng.normal(size=(p.M, n))) * f[:, None] / (1 + p.k2[m])
        if p.iz[m] == 0:
            x[w[-p.ix[m], 0]] = x[m].conj()
    return x


p = Plane(6, 6, 5.0, 3.0, 4, 0.02, ns=2)
x = factor(p)
R = x @ herm(x)
p.nodes = lambda lam: (np.array([0.0]), np.array([1.0]))
D, Q, _ = p.exchange(R)
want = np.einsum("waa->w", 2 * 0 * Q + Q + D @ R + herm(D @ R)).real
Gt = (p.Gs * (MULT[:, None] * p.w)[None, :, :, None])
F = p.F.reshape(p.nw, 3, len(p.y), p.M)
w0 = np.nonzero((p.iz == 0) & (p.ix < 0))[0]
twin = np.array([at(p)[-p.ix[m], 0] for m in w0])


def b(c1, c2):
    """symmetric bilinear Navier-Stokes term in the flow basis for a batch of fields (wave, a, sample)"""
    u, v = (p.phys(np.einsum("wcya,wan->wcyn", F, c)) for c in (c1, c2))
    t = np.stack([0.5 * (u[:, :, i] * v[:, :, j] + u[:, :, j] * v[:, :, i]) for i, j in SYM], 2)
    return np.einsum("wsya,wsyn->wan", Gt.conj(), p.wave(t), optimize=True)


T = []
for _ in range(100):
    n = 200
    z = (rng.normal(size=(p.nw, 4, n)) + 1j * rng.normal(size=(p.nw, 4, n))) / np.sqrt(2)
    c = x @ z
    c[w0] = c[twin].conj()
    f = b(c, c)
    T.append(((2 * np.abs(f) ** 2).sum((1, 2)) + 2 * (2 * b(c, f) * c.conj()).real.sum((1, 2))) / n)
T = np.array(T)
mean, se = T.mean(0), T.std(0) / np.sqrt(len(T))
z = np.abs(mean - want) / se
print("(a) weight against the Navier-Stokes term, %d waves: largest deviation %.1f standard errors:" % (p.nw, z.max()), "holds" if z.max() < 4 else "FAILS")
for q in (0.5, 2):
    zz = (np.abs(mean - q * want) / se).max()
    print("    control, weight times %.1f: %.0f standard errors" % (q, zz), "rejected" if zz > 10 else "NOT REJECTED")

p1, p2 = (Plane(6, 6, 5.0, 3.0, 7, 0.02, ns=6) for _ in range(2))
x = factor(p1)
R1 = R2 = x @ herm(x)
um = (p1.phi.T * p1.w) @ (5 * (1 - p1.y ** 2))
U1 = U2 = um
lin = p2.linear
p2.linear = lambda u: lin(u) - 1j * 7.0 * p2.kx[:, None, None] * np.eye(p2.M)
for _ in range(10):
    R1, U1 = p1.step(R1, U1, 0.02)
    R2, U2 = p2.step(R2, U2, 0.02)
e = lambda R: np.einsum("waa->w", R).real
print("(b) same in a moving frame:", "holds" if max(np.abs(e(R1) / e(R2) - 1).max(), np.abs(U1 - U2).max() / np.abs(U1).max()) < 1e-10 else "FAILS")

p = Plane(6, 6, 4.0, 4.0, 6, 0.02, ns=6)
x = factor(p)
R, w = x @ herm(x), at(p)
nv = p.M - p.Nd


def turn(p, R):
    """(kx, kz) -> (-kz, kx): v and wall-normal vorticity are scalars under it, so the coefficients just move to the turned wave"""
    o = np.zeros_like(R)
    for (a, b_), m in w.items():
        for q, c in (((-b_, a), lambda t: t), ((b_, -a), np.conj)):
            if q in w:
                o[w[q]] = c(R[m])
    return o


s = np.r_[np.ones(nv), np.ones(p.Nd)]
d1, q1, h1 = p.exchange(R)
d2, q2, h2 = p.exchange(turn(p, R))
er = max(np.abs(turn(p, a) - c).max() / np.abs(c).max() for a, c in ((d1, d2), (q1, q2), (h1, h2)))
print("(c) turning by 90 degrees about the wall-normal axis:", "holds" if er < 1e-10 else "FAILS %.1e" % er)


def march(dt, n, budget=False):
    p = Plane(6, 6, 5.0, 3.0, 7, 0.02, ns=6)
    r = np.random.default_rng(1)
    R, U = R0.copy(), um.copy()
    tot = lambda R, U: p.energy(R) + (U ** 2).sum() / 2
    err = 0
    for i in range(n):
        e0 = tot(R, U)
        rate = (p.phi.T @ p.w) @ U - p.nu * (p.mu * U ** 2).sum() - p.energy(p.stokes @ R + R @ p.stokes)
        R, U = p.step(R, U, dt)
        err = max(err, abs((tot(R, U) - e0) / dt - rate) / abs(rate)) if budget else 0
        if budget:
            break
    return err if budget else np.r_[R.ravel(), U]


p = Plane(6, 6, 5.0, 3.0, 7, 0.02, ns=6)
x = factor(p)
R0 = x @ herm(x)
v = [march(dt, 1, True) for dt in (2.5e-4, 1.25e-4, 6.25e-5)]
print("(d) energy budget, error for dt = 2.5e-4, 1.25e-4, 6.25e-5: %.1e %.1e %.1e:" % tuple(v), "holds" if all(1.7 < a / c < 2.3 for a, c in zip(v, v[1:])) else "FAILS")
T = [march(0.16 / n, n) for n in (4, 8, 16, 64)]
d = [np.linalg.norm(t - T[-1]) / np.linalg.norm(T[-1]) for t in T[:-1]]
print("(e) time step, difference to the finest: %.1e %.1e %.1e:" % tuple(d), "holds" if d[0] / d[1] > 1.7 and d[1] / d[2] > 1.7 else "FAILS")
