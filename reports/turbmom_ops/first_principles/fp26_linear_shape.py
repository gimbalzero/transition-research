"""fp26: shape of the stress-carrying eddies from the linearised Navier-Stokes equations (LINSHAPE_FREEZE.md).

For each wall-parallel wavenumber, the Orr-Sommerfeld/Squire operator about the measured mean U(y), with total
viscosity nu + nu_t from the same simulation's mean balance (H1), forced by a body force white in time and in y with
equal strength in three directions (H2); the stationary covariance solves a Lyapunov equation (H3). Outputs the
shape factor a and the size m (as in SHAPE_FREEZE.md) at the requested planes. No constant is tuned.
Usage: python fp26_linear_shape.py RE N NGEO PLANES_JSON OUT_JSON   (or: python fp26_linear_shape.py check)
"""
import json
import os
import sys
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import solve_continuous_lyapunov, eigvals

HERE = os.path.dirname(os.path.abspath(__file__))
PROF = os.path.join(HERE, "..", "..", "..", "data", "channel_dns")


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.r_[2.0, np.ones(N - 1), 2.0] * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return x, D


def ccweights(N):
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k**2 - 1)
        v -= np.cos(N * th[1:-1]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k**2 - 1)
    w[1:-1] = 2 * v / N
    return w


class Grid:
    def __init__(self, N):
        x, D = cheb(N)
        self.N, self.x, self.D = N, x, D
        I = slice(1, N)
        self.xi = x[I]
        s = 1 - x**2
        Dk = [np.eye(N + 1)] + [np.linalg.matrix_power(D, k) for k in range(1, 5)]
        # exact product rule: D^k[(1-x^2) g] = (1-x^2) g^(k) - 2k x g^(k-1) - k(k-1) g^(k-2)
        Ds = []
        for k in range(5):
            M = np.diag(s) @ Dk[k]
            if k >= 1:
                M = M - 2 * k * np.diag(x) @ Dk[k - 1]
            if k >= 2:
                M = M - k * (k - 1) * Dk[k - 2]
            Ds.append(M)
        inv = np.diag(1 / s[I])
        # clamped (v = Dv = 0) derivatives acting on interior v; rows at all nodes for k = 1 (for interpolation)
        self.Dc = [Ds[k][:, I][I, :] @ inv for k in range(5)]
        self.Dv_full = Ds[1][:, I] @ inv
        # Dirichlet derivatives for eta
        self.D1d, self.D2d = D[I, I], (D @ D)[I, I]
        self.w = ccweights(N)[I]
        self.D2full = D @ D

    def interp_row(self, y):
        """Lagrange row at y over all N+1 nodes (barycentric)."""
        N, x = self.N, self.x
        c = np.r_[0.5, np.ones(N - 1), 0.5] * (-1.0) ** np.arange(N + 1)
        d = y - x
        if np.any(np.abs(d) < 1e-14):
            r = np.zeros(N + 1); r[np.argmin(np.abs(d))] = 1.0
            return r
        t = c / d
        return t / t.sum()


def mean_flow(re, g):
    """U+, dU+/dy+ and total viscosity (outer units) on the grid, from the committed profile."""
    p = np.loadtxt(os.path.join(PROF, f"hoyas_jimenez_Re{re}.prof"), comments="%")
    d, U, dU = p[:, 0], p[:, 2], p[:, 6]
    ret = p[-1, 1] / p[-1, 0]
    Uf, dUf = PchipInterpolator(d, U), PchipInterpolator(d, dU)
    # total viscosity in wall units: (1 - d) / (dU+/dy+); near the centre both vanish: held at d = 0.9 value above it
    # (numerical regularisation, disclosed; the scored planes are at d <= 0.6)
    dd = np.minimum(d, 0.9)
    nuT_wall = (1 - dd) / dUf(dd)
    nuTf = PchipInterpolator(d, np.maximum(nuT_wall, 1.0))
    yd = 1 - np.abs(g.x)
    Uy = Uf(yd)
    dUy = dUf(yd) * ret * np.where(g.x < 0, 1.0, -1.0)
    nuT = nuTf(yd) / ret
    # smooth nu_T and U'' by a truncated Chebyshev series (numerical, disclosed)
    def smooth(f, keep):
        coef = np.polynomial.chebyshev.chebfit(g.x, f, keep)
        return coef
    cn = smooth(nuT, min(40, g.N))
    nuTs = np.polynomial.chebyshev.chebval(g.x, cn)
    dnu = np.polynomial.chebyshev.chebval(g.x, np.polynomial.chebyshev.chebder(cn))
    d2nu = np.polynomial.chebyshev.chebval(g.x, np.polynomial.chebyshev.chebder(cn, 2))
    cu = np.polynomial.chebyshev.chebfit(g.x, dUy, min(80, g.N))
    d2U = np.polynomial.chebyshev.chebval(g.x, np.polynomial.chebyshev.chebder(cu))
    I = slice(1, g.N)
    return dict(ret=ret, U=Uy[I], dU=dUy[I], d2U=d2U[I], nu=nuTs[I], dnu=dnu[I], d2nu=d2nu[I])


def operator(g, mf, kx, kz):
    n = g.N - 1
    k2 = kx**2 + kz**2
    Id = np.eye(n)
    D1, D2, D3, D4 = g.Dc[1], g.Dc[2], g.Dc[3], g.Dc[4]
    Lap = D2 - k2 * Id
    Lap2 = D4 - 2 * k2 * D2 + k2**2 * Id
    U, dU, d2U = np.diag(mf["U"]), np.diag(mf["dU"]), np.diag(mf["d2U"])
    nu, dnu, d2nu = np.diag(mf["nu"]), np.diag(mf["dnu"]), np.diag(mf["d2nu"])
    Los = -1j * kx * U @ Lap + 1j * kx * d2U + nu @ Lap2 + 2 * dnu @ (D3 - k2 * D1) + d2nu @ (D2 + k2 * Id)
    E1, E2 = g.D1d, g.D2d
    Lsq = -1j * kx * U + nu @ (E2 - k2 * Id) + dnu @ E1
    Minv = np.linalg.inv(Lap)
    A = np.zeros((2 * n, 2 * n), complex)
    A[:n, :n] = Minv @ Los
    A[n:, :n] = -1j * kz * dU
    A[n:, n:] = Lsq
    # body force (fx, fy, fz) at interior nodes, derivative with f = 0 at the walls
    B = np.zeros((2 * n, 3 * n), complex)
    B[:n, :n] = Minv @ (-1j * kx * E1)
    B[:n, n:2 * n] = Minv @ (-k2 * Id)
    B[:n, 2 * n:] = Minv @ (-1j * kz * E1)
    B[n:, :n] = 1j * kz * Id
    B[n:, 2 * n:] = -1j * kx * Id
    Sig = np.tile(1 / g.w, 3)
    Q = (B * Sig) @ B.conj().T
    return A, Q


def outputs(g, kx, kz, ys):
    n = g.N - 1
    k2 = kx**2 + kz**2
    rows = []
    for y in ys:
        r = g.interp_row(y)
        rv = r[1:-1]
        rdv = r @ g.Dv_full
        cu = np.r_[1j * kx * rdv, -1j * kz * rv] / k2
        cv = np.r_[rv, np.zeros(n)]
        cw = np.r_[1j * kz * rdv, 1j * kx * rv] / k2
        rows.append((cu, cv, cw))
    return rows


def spectrum_at(g, mf, kx, kz, ys, check=False):
    A, Q = operator(g, mf, kx, kz)
    P = solve_continuous_lyapunov(A, -Q)
    res = None
    if check:
        res = np.linalg.norm(A @ P + P @ A.conj().T + Q) / np.linalg.norm(Q)
    out = []
    for cu, cv, cw in outputs(g, kx, kz, ys):
        uu = np.real(cu @ P @ cu.conj()); vv = np.real(cv @ P @ cv.conj()); ww = np.real(cw @ P @ cw.conj())
        uv = np.real(cu @ P @ cv.conj())
        out.append((uu, vv, ww, uv))
    return np.array(out), res


def index_set(nmax, nexact, ngeo):
    """indices 0..nexact-1 exactly, then ngeo geometric nodes up to nmax-1, with integer-count weights."""
    ex = np.arange(min(nexact, nmax))
    if nmax <= nexact:
        return ex, np.ones(len(ex))
    geo = np.unique(np.round(np.geomspace(nexact, nmax - 1, ngeo)).astype(int))
    idx = np.r_[ex, geo]
    edges = np.r_[ex - 0.5, nexact - 0.5, 0.5 * (geo[:-1] + geo[1:]), nmax - 0.5]
    wts = np.diff(edges)
    return idx, wts


_CACHE = {}


def _column(job):
    re, N, a, i, alp, bet, iz, wz, wxa, ys = job
    if (re, N) not in _CACHE:
        g = Grid(N)
        _CACHE[(re, N)] = (g, mean_flow(re, g))
    g, mf = _CACHE[(re, N)]
    col = np.zeros((len(iz), len(ys), 4))
    resmax = 0.0
    for b, j in enumerate(iz):
        if i == 0 and j == 0:
            continue
        spec, res = spectrum_at(g, mf, alp * i, bet * j, ys, check=(a % 9 == 0 and b % 9 == 0))
        if res is not None:
            resmax = max(resmax, res)
        fold = (2.0 if i > 0 else 1.0) * (2.0 if j > 0 else 1.0)
        col[b] = spec * fold * wxa * wz[b]
    return col, resmax


def run(re, N, ngeo, planes, alp, bet, nx1, nz1):
    g = Grid(N)
    mf = mean_flow(re, g)
    ys = [-1 + p for p in planes]          # lower half, distance p from the wall
    ix, wx = index_set(nx1, 24, ngeo)
    iz, wz = index_set(nz1, 24, ngeo)
    S = np.zeros((len(ix), len(iz), len(planes), 4))
    jobs = [(re, N, a, int(i), alp, bet, [int(j) for j in iz], list(wz), float(wx[a]), ys) for a, i in enumerate(ix)]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(int(os.environ.get("FP26_PROCS", "4"))) as pool:
        out = pool.map(_column, jobs)
    resmax = 0.0
    for a, (col, r) in enumerate(out):
        S[a] = col
        resmax = max(resmax, r)
    KX, KZ = np.meshgrid(alp * ix, bet * iz, indexing="ij")
    K2 = KX**2 + KZ**2; K2[0, 0] = 1.0
    K = np.sqrt(K2).ravel()
    o = np.argsort(K)
    res = []
    for p_i, yp in enumerate(planes):
        row = {}
        for q_i, q in enumerate(["uu", "vv", "ww", "uv"]):
            W = S[:, :, p_i, q_i]
            tot = W.sum()
            row["a_" + q] = float((W * KX**2 / K2).sum() / tot)
            c = np.cumsum(W.ravel()[o]) / tot
            row["m_" + q] = float(yp * K[o][np.searchsorted(c, 0.5)])
            row["sum_" + q] = float(tot)
        row["uv_over_vv"] = row["sum_uv"] / row["sum_vv"]
        res.append(row)
    return dict(re=re, N=N, ngeo=ngeo, ret=mf["ret"], lyap_residual=resmax, planes=planes, rows=res)


def orszag_check():
    g = Grid(80)
    n = g.N - 1
    mf = dict(U=1 - g.xi**2, dU=-2 * g.xi, d2U=-2 * np.ones(n), nu=np.ones(n) / 1e4, dnu=np.zeros(n), d2nu=np.zeros(n))
    A, _ = operator(g, mf, 1.0, 0.0)
    lam = eigvals(A[:n, :n])
    c = 1j * lam[np.argmax(lam.real)] / 1.0
    return c


if __name__ == "__main__":
    if sys.argv[1] == "check":
        c = orszag_check()
        err = abs(c - (0.23752649 + 0.00373967j))
        print(f"Orr-Sommerfeld Re 10000, kx 1: c = {c.real:.8f} {c.imag:+.8f} i; error {err:.1e}: {'PASS' if err < 1e-6 else 'FAIL'}")
        sys.exit(0)
    re, N, ngeo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    spec = json.load(open(sys.argv[4]))
    out = run(re, N, ngeo, spec["planes"], spec["alp"], spec["bet"], spec["nx1"], spec["nz1"])
    json.dump(out, open(sys.argv[5], "w"), indent=1)
    print(f"Re {re} N {N} ngeo {ngeo}: Re_tau {out['ret']:.1f}, Lyapunov residual {out['lyap_residual']:.1e}")
    for yp, r in zip(out["planes"], out["rows"]):
        print(f"  y/h {yp:.4f}: a_uv {r['a_uv']:.3f} m_uv {r['m_uv']:.2f} a_vv {r['a_vv']:.3f} m_vv {r['m_vv']:.2f} -uv/vv {-r['uv_over_vv']:.3f}")
