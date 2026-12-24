"""Screen S-V2-3 (screen-grade): the linear dynamics of S-V2-1 in the real pipe. Plan, lines and meaning: ../screen_v2_3_plan.md.

Linearised Navier-Stokes about the simulated mean (U_z, V), every (m, kz), loss of energy at the local rate 1/T, T = 0.38 k/eps,
isotropic solenoidal white forcing. Steady covariance by one Lyapunov equation per mode. Units: R = 1, u_tau = 1.
Staggered grid: u_r on faces, u_theta and u_z at centres; the state is kept on the exact null space of the discrete divergence.

    python screen_v2_3.py --test      made-up mean flows against homogeneous theory; no pipe data
    python screen_v2_3.py --time      cost of one small case, no result printed
    python screen_v2_3.py --control   N = 0 only
    python screen_v2_3.py --run base radial waves small > FILE    the screen (only after the judge's yes)
    python screen_v2_3.py --verdict FILE    the plan's lines applied to that output
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.linalg import get_lapack_funcs, schur

HERE = Path(__file__).resolve().parent
C = 0.38
NS = (0.25, 0.5, 1, 2, 4)
DATA_F = (0.86, 0.71, 0.51, 0.26, 0.21)
DP = 0.15                                              # tolerance on the swirl exponent, as in S-V2-1
BAND = (0.3, 0.7)
#            radial cells, GL points in |kz|, largest K R, step in m
SETTINGS = {"base": (48, 14, 32, 1), "radial": (96, 14, 32, 1), "waves": (48, 28, 32, 2), "small": (64, 18, 64, 1)}
SHAPES = ("uniform", "local k-eps", "wall distance")


class Grid:
    def __init__(self, n, stretch=1.5):
        s = np.linspace(0, 1, n + 1)
        self.n = n
        self.f = np.tanh(stretch * s) / np.tanh(stretch)
        self.c = 0.5 * (self.f[1:] + self.f[:-1])
        self.dc = np.diff(self.f)
        self.fi = self.f[1:-1]                         # interior faces, where u_r lives
        self.df = np.diff(self.c)
        self.w = np.concatenate([self.fi * self.df, self.c * self.dc, self.c * self.dc])
        self.pos = np.concatenate([self.fi, self.c, self.c])
        # face -> centre average (u_r = 0 at the wall; the value on the axis is handled per m), and its adjoint
        self.up = np.zeros((n, n - 1))
        for i in range(n):
            if i > 0:
                self.up[i, i - 1] = 0.5
            if i < n - 1:
                self.up[i, i] = 0.5
        self.down = (self.up.T * (self.c * self.dc)) / (self.fi * self.df)[:, None]


def blocks(g, m, kz):
    """Null space of the divergence and the symmetric vector Laplacian, in variables sqrt(w) u."""
    n, nf = g.n, g.n - 1
    N = nf + 2 * n
    sw = np.sqrt(g.w)
    r, t, z = slice(0, nf), slice(nf, nf + n), slice(nf + n, N)
    D = np.zeros((n, N), complex)
    for i in range(n):
        if i < n - 1:
            D[i, i] = g.fi[i] / (g.c[i] * g.dc[i])
        if i > 0:
            D[i, i - 1] = -g.fi[i - 1] / (g.c[i] * g.dc[i])
    D[:, t] = np.diag(1j * m / g.c)
    D[:, z] = 1j * kz * np.eye(n)
    D = np.sqrt(g.c * g.dc)[:, None] * D / sw
    Q = np.linalg.qr(D.conj().T, mode="complete")[0][:, n:]
    # gradient pieces: rows weighted by sqrt(volume)
    up = g.up.copy()
    if m == 1:
        up[0, 0] = 1.0                                 # u_r finite on the axis
    vc, vf = np.sqrt(g.c * g.dc), np.sqrt(g.fi * g.df)
    rows = []
    a = np.zeros((n, N), complex)                      # d u_r/dr at centres
    for i in range(n):
        if i < n - 1:
            a[i, i] = 1 / g.dc[i]
        if i > 0:
            a[i, i - 1] = -1 / g.dc[i]
    if m == 1:
        a[0] = 0
    rows.append(vc[:, None] * a)
    a = np.zeros((n, N), complex)                      # (i m u_theta + u_r)/r at centres
    a[:, t] = np.diag(1j * m / g.c)
    a[:, r] = up / g.c[:, None]
    rows.append(vc[:, None] * a)
    a = np.zeros((nf, N), complex)                     # (i m u_r - u_theta)/r at faces
    a[:, r] = np.diag(1j * m / g.fi)
    for i in range(nf):
        a[i, nf + i] = a[i, nf + i + 1] = -0.5 / g.fi[i]
    rows.append(vf[:, None] * a)
    for s in (nf, nf + n):                             # d/dr of u_theta and u_z at faces and at the wall
        a = np.zeros((n, N), complex)
        for i in range(nf):
            a[i, s + i], a[i, s + i + 1] = -1 / g.df[i], 1 / g.df[i]
        a[nf, s + nf] = -2 / g.dc[-1]
        rows.append(np.concatenate([vf, [np.sqrt(g.dc[-1] / 2)]])[:, None] * a)
    a = np.zeros((n, N), complex)
    a[:, z] = np.diag(1j * m / g.c)
    rows.append(vc[:, None] * a)
    B = np.concatenate(rows) / sw
    L = -(B.conj().T @ B) - kz**2 * np.eye(N)
    return Q, L


def octaves(kmax):
    """Hats in log2 K centred on 1, 2, 4, ... kmax/2, so that nothing is forced beyond kmax: a mode with K above kmax could have
    its |kz| or m outside the sums, which would bias the directions (found by --test)."""
    return np.arange(0, int(round(np.log2(kmax))))


def hat(K, j):
    return np.clip(1 - np.abs(np.log2(np.maximum(K, 1e-9)) - j), 0, None)


def spectrum(K, Ke):
    """von Karman energy spectrum with unit energy, any scale factor dropped: size cancels in every ratio."""
    x = K / Ke
    return x**4 / (1 + x**2)**(17 / 6) / Ke


def band_weights(amp, Ke, pos, kmax):
    """sqrt of the local forcing strength in each octave, at every point of the state vector."""
    K = np.geomspace(0.25, 2 * kmax, 800)
    dK = np.gradient(K)
    out = []
    for j in octaves(kmax):
        h = hat(K, j)
        share = (spectrum(K[:, None], Ke(pos)[None]) * (h * dK)[:, None]).sum(0)
        out.append(np.sqrt(amp(pos) * share / (4 * np.pi * (K**2 * h * dK).sum())))
    return out


def operator(g, mean, m, kz, L, Q):
    """Q^H (mean-flow terms + nu L - 1/(2T)) Q."""
    n, nf = g.n, g.n - 1
    r, t, z = slice(0, nf), slice(nf, nf + n), slice(nf + n, None)
    sw = np.sqrt(g.w)
    U, Up, V, Vp, T, nu = mean
    p = g.pos
    A = np.diag(-1j * (m * V(p) / p + kz * U(p)) - 0.5 / T(p)).astype(complex)
    A[r, t] += g.down * (2 * V(g.c) / g.c)[None]
    A[t, r] += -(Vp(g.c) + V(g.c) / g.c)[:, None] * g.up
    A[z, r] += -Up(g.c)[:, None] * g.up
    A = sw[:, None] * A / sw + nu * L
    return Q.conj().T @ A @ Q


def one_mode(a):
    """Contribution of (m, +-kz) to the six stresses at the centres, for each mean flow and forcing."""
    m, kz, weight, ncell, kmax, means, forc = a
    g = Grid(ncell)
    n, nf = g.n, g.n - 1
    sw = np.sqrt(g.w)
    out = np.zeros((len(means), len(forc), 6, n))
    grow = np.full(len(means), -np.inf)
    trsyl = get_lapack_funcs("trsyl", dtype=complex)
    for k in (kz, -kz):
        Q, L = blocks(g, m, k)
        lam, E = np.linalg.eigh(-(L + L.conj().T) / 2)
        K = np.sqrt(np.maximum(lam, 0))
        G = [np.zeros((len(sw), len(sw)), complex) for _ in forc]
        for b, j in enumerate(octaves(kmax)):
            h = hat(K, j)
            use = h > 0
            if not use.any():
                continue
            S = (E[:, use] * h[use]) @ E[:, use].conj().T
            S = Q @ (Q.conj().T @ S @ Q) @ Q.conj().T
            for f, wts in enumerate(forc):
                G[f] += wts[b][:, None] * S * wts[b][None]
        G = [Q.conj().T @ x @ Q for x in G]
        up = g.up.copy()
        if m == 1:
            up[0, 0] = 1.0
        q = Q / sw[:, None]
        P = [up @ q[:nf], q[nf:nf + n], q[nf + n:]]    # u_r, u_theta, u_z at centres
        for i, mean in enumerate(means):
            Tm, Z = schur(operator(g, mean, m, k, L, Q), output="complex")
            grow[i] = max(grow[i], np.diag(Tm).real.max())
            if grow[i] >= 0:
                continue
            PZ = [x @ Z for x in P]
            for f, Gf in enumerate(G):
                X, sc, _ = trsyl(Tm, Tm, -Z.conj().T @ Gf @ Z, tranb="C")
                Y = [x @ X / sc for x in PZ]
                for c, (u, v) in enumerate(((0, 0), (1, 1), (2, 2), (0, 2), (0, 1), (1, 2))):
                    out[i, f, c] += weight * np.einsum("ij,ij->i", Y[u], PZ[v].conj()).real
    return out, grow


def modes(nk, kmax, dense):
    """Nodes and weights in m (hat weights for the sum over all integers) and |kz| (clustered at zero)."""
    ms = [0]
    while ms[-1] < kmax:
        ms.append(min(kmax, ms[-1] + max(1, int(round(ms[-1] * 0.25 / dense)))))
    ms = np.array(ms)
    ints = np.arange(0, kmax + 1)
    wm = np.array([np.interp(ints, ms, np.eye(len(ms))[i]).sum() for i in range(len(ms))])
    x, w = np.polynomial.legendre.leggauss(nk)
    x, w = 0.5 * (x + 1), 0.5 * w
    kz, wk = kmax * x**3, kmax * 3 * x**2 * w
    return [(int(m), k, (1.0 if m == 0 else 2.0) * a * b) for m, a in zip(ms, wm) for k, b in zip(kz, wk)
            if k <= kmax]


def solve(means, shapes, setting, pool):
    n, nk, kmax, dense = SETTINGS[setting] if isinstance(setting, str) else setting
    g = Grid(n)
    forc = [band_weights(amp, Ke, g.pos, kmax) for amp, Ke in shapes]
    small = [(k[0], k[1], k[2], n, kmax) for k in modes(nk, kmax, dense)]
    tot, grow = 0, np.full(len(means), -np.inf)
    with_globals = pool(means, forc)
    with with_globals as p:
        for o, gr in p.imap_unordered(call, small, 4):
            tot, grow = tot + o, np.maximum(grow, gr)
    return g.c, tot, grow


_M = _F = None


def init(means, forc):
    """Workers are forked, so the profile functions need no pickling."""
    global _M, _F
    _M, _F = means, forc


def call(a):
    return one_mode(a + (_M, _F))


def make_pool(means, forc):
    init(means, forc)
    return Pool(4)


# ----- the pipe -----------------------------------------------------------------------------------------------------
def pipe(N):
    """Mean flow, lifetime and simulated profiles of the Re_tau0 1140 series, in units of R and that run's u_tau."""
    ns = {}
    exec((HERE / "../../ideas/inventor/2026-12-22_stabilised_scripts/dpipe.py").resolve().read_text(), ns)
    d = ns["case"](1140, N)
    o = np.argsort(d["r"])
    Re = d["ReT"]
    x = d["r"][o] / Re

    def fun(v, odd=False):
        v = v[o]
        xs = np.concatenate([[0.0], x, [1.0]])
        ends = (0.0 if odd else v[0]), v[-1]
        vs = np.concatenate([[ends[0]], v, [ends[1]]])
        return lambda p: np.interp(p, xs, vs)
    tau = C * d["k"] / d["eps"] / Re                   # k/eps in R/u_tau
    mean = (fun(d["Uz"]) if "Uz" in d else None, fun(d["dU"] * Re, True), fun(d["Va"], True), fun(d["dV"] * Re), fun(tau), 1 / Re)
    if mean[0] is None:                                # U from its gradient; only differences matter
        s = np.linspace(0, 1, 4001)
        up = mean[1](s)
        U = np.concatenate([[0], np.cumsum(0.5 * (up[1:] + up[:-1]) * np.diff(s))])
        mean = (lambda p: np.interp(p, s, U),) + mean[1:]
    return mean, dict(x=x, rz=d["rz"][o], rr=d["rr"][o], k=d["k"][o], eps=d["eps"][o] * Re, dU=d["dU"][o] * Re)


def swirl(mean, dp):
    """The same mean with V multiplied by r^dp."""
    U, Up, V, Vp, T, nu = mean
    return (U, Up, lambda p: V(p) * p**dp, lambda p: Vp(p) * p**dp + dp * V(p) * p**(dp - 1), T, nu)


def forcing_shapes(d0):
    """Fixed from the N = 0 simulation or from geometry only; K_e = 1.74/L with L = k^1.5/eps (see the plan)."""
    x, L = d0["x"], np.maximum(d0["k"], 1e-6)**1.5 / d0["eps"]
    one = np.ones_like
    return [(one, lambda p: 1.74 / 0.5 * one(p)),
            (lambda p: np.interp(p, x, d0["eps"]), lambda p: 1.74 / np.maximum(np.interp(p, x, L), 0.02)),
            (lambda p: 1 / np.maximum(1 - p, 0.02), lambda p: 1.74 / (2.86 * np.maximum(1 - p, 0.02)))]


def mid(c, v):
    return float(np.median(v[(c >= BAND[0]) & (c <= BAND[1])]))


def coefficient(c, R, mean):
    """|u_r u_z| over u_r u_r U' k/eps, k/eps from the simulation of the same N: the data's own definition."""
    return np.abs(R[3]) / (R[0] * np.abs(mean[1](c)) * mean[4](c) / C)


# ----- modes of use ----------------------------------------------------------------------------------------------------
def test(_):
    """Forcing at small sizes only, uniform lifetime, made-up smooth mean flow: the local stress ratios must approach the
    homogeneous theory of screen_v2_1 at the local gradients."""
    import screen_v2_1 as h
    T = 0.05
    cst = lambda v: (lambda p: v * np.ones_like(p))
    cases = {"axial shear": (-40.0, 0.0, 0.0), "shear and rotation": (-40.0, 15.0, 0.0), "shear, rotation, swirl shear": (-40.0, 15.0, 1.0)}
    means = [((lambda p, a=a: a * p**2), (lambda p, a=a: 2 * a * p), (lambda p, w=w, e=e: w * p**(1 + e)),
              (lambda p, w=w, e=e: w * (1 + e) * p**e), cst(T), 1e-6) for a, w, e in cases.values()]
    ok = True
    res = {}
    for kc, sett in ((8, (48, 16, 32, 2)), (16, (72, 20, 64, 1))):
        c, R, grow = solve(means, [(cst(1.0), lambda p, kc=kc: kc * np.ones_like(p))], sett, make_pool)
        i = np.argmin(abs(c - 0.5))
        for j, (name, (a, w, e)) in enumerate(cases.items()):
            r = c[i]
            S, Om, A = 2 * a * r * T, w * r**e * T, w * e * r**e * T
            H = h.stress(S, Om, A, "base")[0]          # 11 = z, 22 = r, 33 = theta, 12 = zr, 13 = z theta, 23 = r theta
            H = np.array([H[1], H[2], H[0], H[3], H[5], H[4]]) / H[:3].sum()
            mine = R[j, 0, :, i] / R[j, 0, :3, i].sum()
            res[kc, name] = abs(mine - H).max()
            print(f"  K_e R {kc} {name}: grow {grow[j]:.2f}  pipe " + " ".join(f"{v:+.3f}" for v in mine) + "  homogeneous "
                  + " ".join(f"{v:+.3f}" for v in H) + f"  largest difference {res[kc, name]:.3f}")
    for name in cases:
        ok &= res[16, name] < 0.02
    print("test, largest difference below 0.02 of the energy at K_e R 16:", "PASS" if ok else "FAIL")


def timing(_):
    mean, d0 = pipe(0)
    g = Grid(48)
    init([mean] * 4, [band_weights(a, k, g.pos, 32) for a, k in forcing_shapes(d0)])
    t = time.time()
    for x in ((3, 1.0, 1.0), (12, 0.1, 1.0)):
        call(x + (48, 32))
    print(f"seconds per mode pair, 4 mean flows, 3 forcings, base grid: {(time.time() - t) / 2:.2f}")
    print("mode pairs:", {k: len(modes(v[1], v[2], v[3])) for k, v in SETTINGS.items()})


def control(settings):
    mean, d0 = pipe(0)
    sim = lambda c: np.abs(np.interp(c, d0["x"], d0["rz"] / d0["rr"] / d0["dU"] / (d0["k"] / d0["eps"])))
    vals = {}
    for s in settings:
        c, R, grow = solve([mean], forcing_shapes(d0), s, make_pool)
        b = (c >= BAND[0]) & (c <= BAND[1])
        for f, name in enumerate(SHAPES):
            q = coefficient(c, R[0, f], mean)[b] / sim(c)[b]
            lin = np.abs(R[0, f, 3])[b] / c[b]
            v = (np.median(q), q.max() / q.min(), lin.max() / lin.min())
            vals[s, f] = v
            holds = grow[0] < 0 and 0.67 <= v[0] <= 1.5 and v[1] <= 1.35 and v[2] <= 1.5
            print(f"{s:<7} {name:<14} growth {grow[0]:.3f}  coefficient over simulated {v[0]:.3f} (0.67 to 1.5)  its spread over the band "
                  f"{v[1]:.2f} (max 1.35)  spread of u_r u_z / r {v[2]:.2f} (max 1.5)  {'holds' if holds else 'FAILS'}", flush=True)
    return vals


def run(settings):
    base0, d0 = pipe(0)
    means = [base0]
    for N in NS:
        mean, _ = pipe(N)
        means += [mean, swirl(mean, -DP), swirl(mean, DP)]
    for s in settings:
        c, R, grow = solve(means, forcing_shapes(d0), s, make_pool)
        for f, name in enumerate(SHAPES):
            c0 = coefficient(c, R[0, f], base0)
            for i, N in enumerate(NS):
                j = 1 + 3 * i
                F = mid(c, coefficient(c, R[j, f], means[j]) / c0)
                # net torque: <u_r u_theta> - nu r (V/r)', over |u_r u_z|, at the simulated swirl and at exponents -+0.15
                tq = [mid(c, (R[q, f, 4] - means[q][5] * (means[q][3](c) - means[q][2](c) / c)) / np.abs(R[q, f, 3])) for q in (j, j + 1, j + 2)]
                tz = mid(c, np.abs(R[j, f, 5] / R[j, f, 3]))
                print(f"{s:<7} {name:<14} N {N:<4} growth {max(grow[j:j + 3]):.3f}  F {F:.3f} (data {DATA_F[i]}, ratio {F / DATA_F[i]:.2f})  "
                      f"torque {tq[0]:+.3f}, at p-0.15 {tq[1]:+.3f}, at p+0.15 {tq[2]:+.3f}  |tz/rz| {tz:.3f}", flush=True)


def verdict(files):
    """G1 and G2 from the printed rows: per N and shape over the four settings, then over the shapes."""
    import re
    pat = re.compile(r"^(\w+)\s+(.+?)\s+N (\S+)\s+growth (\S+)\s+F (\S+) .*torque \S+, at p-0.15 (\S+), at p\+0.15 (\S+)  ")
    rows = {}
    for line in Path(files[0]).read_text().splitlines():
        m = pat.match(line)
        if m:
            rows[m[1], m[2], float(m[3])] = [float(x) for x in m.groups()[3:]]
    total = {"G1": [], "G2": []}
    for name in SHAPES:
        for i, N in enumerate(NS):
            v = [rows[s, name, float(N)] for s in SETTINGS]
            if any(x[0] >= 0 or not np.isfinite(x[1]) for x in v):
                g1 = g2 = "fails"
            else:
                F = [x[1] for x in v]
                good = [0.74 <= f / DATA_F[i] <= 1.35 for f in F]
                close = max(abs(f - F[0]) for f in F) < 0.02 * F[0]
                g1 = "undecided" if not close or len(set(good)) > 1 else "holds" if good[0] else "fails"
                t = [x[2] > 0 > x[3] for x in v]
                g2 = "undecided" if len(set(t)) > 1 else "holds" if t[0] else "fails"
            total["G1"].append((name, g1))
            total["G2"].append((name, g2))
            print(f"{name:<14} N {N:<4} G1 {g1:<10} G2 {g2}")
    for g, v in total.items():
        per = ["fails" if "fails" in x else "undecided" if "undecided" in x else "holds"
               for x in ([w for n, w in v if n == name] for name in SHAPES)]
        print(g, dict(zip(SHAPES, per)), "->", per[0] if len(set(per)) == 1 else "undecided, set by the forcing")


if __name__ == "__main__":
    arg = sys.argv[1:]
    {"--test": test, "--time": timing, "--control": control, "--run": run, "--verdict": verdict}[arg[0]](arg[1:] or ["base"])
