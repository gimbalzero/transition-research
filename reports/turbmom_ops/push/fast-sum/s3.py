"""S3: eight made-up averages the points were never aimed at, one setting for all; and S1's functions at the nodes. No flow."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../src"))
from turbmom.pair_sum import Axis, PairSum
TAUS = np.array([.003, .01, .03, .1, .3, 1.]); LW = np.gradient(TAUS)

def averages(KM):
    k2 = lambda x, z: x**2 + z**2
    cut = lambda x, z, d: np.exp(-np.sqrt(k2(x, z)) / (KM / d))
    g = np.random.default_rng(11); a, b, c = g.normal(size=(3, 4)); 
    wob = lambda x, z: np.exp(.35 * sum(a[i] * np.cos((i + 1) * .5 * np.log(1 + k2(x, z)) + 6 * b[i]) * (1 + .5 * np.tanh(c[i]) * (x**2 - z**2) / (1 + k2(x, z))) for i in range(4)))
    return {
        "S1's own": lambda x, z: 1 / (1 + x**2 + (z / 3)**2)**(4 / 3) * (1 + 3 * np.exp(-(x / .8)**2 / 2 - (np.log((z**2 + .05) / 9) / 1.5)**2)) * cut(x, z, 8),
        "slope 5/3": lambda x, z: (1 + k2(x, z))**(-5 / 6) * cut(x, z, 8),
        "slope 4": lambda x, z: (1 + k2(x, z))**(-2.) * cut(x, z, 8),
        "streaks only": lambda x, z: np.exp(-(x / .8)**2 / 2 - (np.log((z**2 + .05) / 36) / .8)**2) + .02 * (1 + k2(x, z))**(-4 / 3) * cut(x, z, 8),
        "early cut": lambda x, z: (1 + k2(x, z))**(-4 / 3) * cut(x, z, 20),
        "late cut": lambda x, z: (1 + k2(x, z))**(-4 / 3) * cut(x, z, 4),
        "peak at 3": lambda x, z: k2(x, z) / (9 + k2(x, z))**(7 / 3) * cut(x, z, 8),
        "with phases": lambda x, z: (1 + k2(x, z))**(-4 / 3) * cut(x, z, 8) * np.exp(1.2j * x / (1 + .3 * np.sqrt(k2(x, z)))),
        "wobbly": lambda x, z: (1 + k2(x, z))**(-4 / 3) * cut(x, z, 8) * wob(x, z)}

def fade(x, z, t): p2 = x**2 + z**2; return np.exp(-t * ((1 + p2)**(1 / 3) + .045 * (50 / KMAX)**(4 / 3) * p2))
def end(x, z): return np.exp(-((x**2 + z**2) / (.75 * KMAX)**2)**4)
KMAX = 50.

def direct(R, ks, nr, na):
    x, w = np.polynomial.legendre.leggauss(nr); T = np.arcsinh(1.5 * KMAX / .3); s = (x + 1) / 2 * T; rho = .3 * np.sinh(s); wr = w / 2 * T * .3 * np.cosh(s) * rho
    ph = (np.arange(na) + .5) * 2 * np.pi / na; cx, cz = (rho[:, None] * np.cos(ph)).ravel(), (rho[:, None] * np.sin(ph)).ravel(); wt = np.repeat(wr * 2 * np.pi / na, na); out = []
    R0 = R(cx, cz); F0 = np.array([fade(cx, cz, t) for t in TAUS]); W0 = end(cx, cz)
    for kx, kz in ks:
        qx, qz = kx - cx, kz - cz; p4, q4 = (cx**2 + cz**2)**2, (qx**2 + qz**2)**2; c = wt * q4 / (p4 + q4 + 1e-300) * (kx * cz - kz * cx)**2 / (kx**2 + kz**2); Rq, Wq = R(qx, qz), end(qx, qz); Rk, Wk = R(kx, kz), end(kx, kz)
        out.append([np.sum(c * f0 * fq * fade(kx, kz, t) * (2 * R0 * Rq * np.conj(Wk) - Rk * np.conj(0 * Rk + 1) * (np.conj(R0) * Wq + np.conj(Rq) * W0))) for t, f0, fq in zip(TAUS, F0, (fade(qx, qz, t) for t in TAUS))])
    return np.array(out).T

def fast(ps, R, at):
    KX, KZ = np.meshgrid(ps.ax.k, ps.az.k, indexing="ij"); i, j = at.T; k2 = KX**2 + KZ**2 + 1e-300; out = []
    add = lambda f: f[:, None]
    for t in TAUS:
        e = fade(KX, KZ, t); C = (R(KX, KZ) + 0j) * e; G = e * end(KX, KZ) + 0j; net = 0
        for X, kind, leg, B in ((C, "C", e * end(KX, KZ), C), (G, "G", -R(KX, KZ) * e, np.conj(C))):
            x = ps.forward(add(X), kind)
            net = net + leg * (KX**2 * ps.backward(ps.forward(add(KZ**2 * B), "C") * x, kind)[:, 0] + KZ**2 * ps.backward(ps.forward(add(KX**2 * B), "C") * x, kind)[:, 0]
                               - 2 * KX * KZ * ps.backward(ps.forward(add(KX * KZ * B), "C", -1) * x, kind, -1)[:, 0])
        out.append((net / k2)[i, j])
    return np.array(out)

def thirds(k, lo, hi): return np.clip((3 * np.log(k / lo) / np.log(hi / lo)).astype(int), 0, 2)
def misses(a, b, band): return 100 * np.array([np.sqrt(np.mean(abs(a - b)[..., band == q]**2, -1) / np.mean(abs(b[..., band == q])**2, -1)) for q in range(3)])

if __name__ == "__main__":
    n = int(sys.argv[1]); rs = [int(r) for r in sys.argv[2].split(",")]
    axes = [Axis(n, KMAX, r) for r in rs]; k = axes[0].k; I, J = np.meshgrid(range(n), range(n), indexing="ij"); m = np.hypot(k[I], k[J]); ok = (m > 0) & (m < KMAX / 2); at = np.c_[I[ok], J[ok]]
    at = at[np.random.default_rng(3).permutation(len(at))[:60]]; ks = k[at]; band = thirds(np.hypot(*ks.T), .3, KMAX / 2); worst = np.zeros(2 * len(rs))
    for name, R in averages(KMAX).items():
        ref, half = direct(R, ks, 100, 120), direct(R, ks, 76, 90); S = lambda j: (LW[:, None] * j).sum(0); txt = []
        for a, ax in enumerate(axes):
            for d, dt in enumerate((np.float64, np.float32)):
                f = fast(PairSum(ax, dtype=dt), R, at); e = misses(S(f), S(ref), band).max(); txt.append(f"r {ax.r} {'single' if d else 'double'} {e:.2f}" + ("" if d else f" (by age {np.round(misses(f, ref, band).max(0), 1)})"))
                if name != "S1's own": worst[2 * a + d] = max(worst[2 * a + d], e)
        print(f"{name:13s} reference itself {misses(S(half), S(ref), band).max():.3f} | " + " | ".join(txt), flush=True)
    print(f"n {n}: worst of the eight, %:", dict(zip([(r, d) for r in rs for d in ("double", "single")], np.round(worst, 2))))
