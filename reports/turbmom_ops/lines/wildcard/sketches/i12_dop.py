"""I12 audition (SKETCH LANE, screen-grade): operator-defined wall distance d_op = 2 pi/(4.7 beta*) on the D&S step.
Full wall-to-wall alpha = 0 molecular operator about the measured mean (meanop's equations, no symmetry), floor-region
output norm (declared in STATE.md). Units H, U_ref, Re_H = 36000."""
import csv, sys, time
from collections import defaultdict
import numpy as np
import scipy.linalg as sla
from turbmom.meanop import cheb, clenshaw_curtis

RE = 36000.0
D_ = "../../../../../data/backstep_driver1985_profiles/"


def spalding_yplus(up):
    k, B = 0.41, 5.0
    return up + np.exp(-k * B) * (np.exp(k * up) - 1 - k * up - (k * up) ** 2 / 2 - (k * up) ** 3 / 6)


def wall_law(dist, utau):
    """U(dist) from Spalding's law (dist in H, utau in U_ref), by inversion."""
    yp_target = dist * utau * RE
    up = np.linspace(0, 40, 4001); yp = spalding_yplus(up)
    return np.interp(yp_target, yp, up) * utau


def load_station(x):
    rows = [r for r in csv.DictReader(l for l in open(D_ + "profiles_alpha0.csv") if not l.startswith("#"))
            if abs(float(r["x_H"]) - x) < 1e-9]
    y = np.array([float(r["y_H"]) for r in rows]); U = np.array([float(r["U"]) for r in rows])
    uv = np.array([float(r["uv"]) for r in rows])
    cf = [(float(r["x_H"]), float(r["Cf"])) for r in csv.DictReader(l for l in open(D_ + "cf_table3.csv") if not l.startswith("#")) if r["roof_angle_deg"] == "0"]
    cx, cv = np.array(cf).T
    Cf_floor = float(np.interp(x, cx, cv)); Cf_up = float(cv[0])
    floor = 1.0 if x < 0 else 0.0
    return y, U, uv, floor, 9.0, Cf_floor, Cf_up


def full_profile(x, completion="spalding"):
    y, U, uv, floor, roof, Cf_f, Cf_r = load_station(x)
    def U_of(yy):
        yy = np.asarray(yy, float); out = np.interp(yy, y, U)
        for wall, Cf, y1, U1 in ((floor, Cf_f, y[0], U[0]), (roof, Cf_r, y[-1], U[-1])):
            d = np.abs(yy - wall); d1 = abs(y1 - wall); near = d < d1
            lin = U1 * d / d1
            if completion == "spalding" and abs(Cf) > 0:
                ut = np.sqrt(abs(Cf) / 2)
                Uw = wall_law(d, ut); Uw1 = float(wall_law(np.array([d1]), ut)[0])
                Uw = np.sign(U1) * Uw * abs(U1) / Uw1                    # scaled to meet the first measured point
                s_ = np.clip((d - 0.05) / max(d1 - 0.05, 1e-9), 0, 1)     # linear blend over 0.05 H .. d1
                Ub = (1 - s_) * Uw + s_ * U1
            else:
                Ub = lin
            out = np.where(near, Ub, out)
        return out
    return y, U, uv, floor, roof, U_of


def modes(N, beta, y0, y1, Ufun):
    D, xc = cheb(N); h = (y1 - y0) / 2; yy = y0 + h * (1 - xc)          # yy[0] = y1 (top), yy[N] = y0 (floor)
    D = -D / h
    U = Ufun(yy); U1 = D @ U
    M = N + 1; I = np.eye(M); Z = np.zeros((M, M)); nu = 1.0 / RE
    L = nu * (D @ D - beta**2 * I)
    A = np.block([[-L, np.diag(U1), Z, Z], [Z, -L, Z, D], [Z, Z, -L, 1j * beta * I], [Z, D, 1j * beta * I, Z]]).astype(complex)
    B = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        B[k * M:(k + 1) * M, k * M:(k + 1) * M] = 1j * I
    for k in range(3):
        for i in (0, N):
            A[k * M + i] = 0; A[k * M + i, k * M + i] = 1; B[k * M + i] = 0
    lam, V = sla.eig(A, B)
    ok = np.isfinite(lam) & (lam.imag < 5) & (lam.imag > -1e4) & (np.abs(lam.real) < 1e3)
    return yy, lam[ok], V[:, ok], clenshaw_curtis(N) * h


def gram(Vu, w, M):
    W = sum((np.conj(Vu[k * M:(k + 1) * M]).T * w) @ Vu[k * M:(k + 1) * M] for k in range(3))
    W = 0.5 * (W + W.conj().T); ev, Q = np.linalg.eigh(W); g = ev > 1e-11 * ev.max()
    return (Q[:, g] * np.sqrt(ev[g])).conj().T


def floor_optimal(yy, om, V, w, T, floor, keep):
    M = len(yy); o = np.argsort(-om.imag)[:keep]; om, V = om[o], V[:, o]; Vu = V[:3 * M]
    mask = (yy - floor >= 0) & (yy - floor <= 1.0)
    Fin = gram(Vu, w, M); Fout = gram(Vu, w * mask, M)
    Fp = np.linalg.pinv(Fin)
    Uu, s, Vh = np.linalg.svd(Fout @ (np.exp(-1j * om * T)[:, None] * Fp))
    a = Fp @ Vh.conj().T[:, 0]
    resp = Vu @ (np.exp(-1j * om * T) * a)
    E = sum(np.abs(resp[k * M:(k + 1) * M]) ** 2 for k in range(3))
    return s[0] ** 2, E, mask


def peak(yy, E, mask, floor):
    e = yy[mask] - floor; Eh = E[mask]; o = np.argsort(e); e, Eh = e[o], Eh[o]
    i = int(np.argmax(Eh))
    if 0 < i < len(e) - 1:
        c = np.polyfit(e[i - 1:i + 2], Eh[i - 1:i + 2], 2)
        if c[0] < 0:
            return float(np.clip(-c[1] / (2 * c[0]), e[i - 1], e[i + 1]))
    return float(e[i])


def dop_map(x, N=120, keep=200, bratio=1.25, nT=31, completion="spalding"):
    y, U, uv, floor, roof, Uf = full_profile(x, completion)
    betas = np.exp(np.arange(np.log(0.5), np.log(80) + 1e-9, np.log(bratio)))
    Ts = np.geomspace(0.3, 300, nT)
    G = np.zeros((len(betas), nT)); YC = np.zeros((len(betas), nT))
    for ib, b in enumerate(betas):
        yy, om, V, w = modes(N, b, floor, roof, Uf)
        for it, T in enumerate(Ts):
            g, E, mask = floor_optimal(yy, om, V, w, T, floor, keep)
            G[ib, it] = g; YC[ib, it] = peak(yy, E, mask, floor)
    lb = np.log(betas); out = []
    for it, T in enumerate(Ts):
        lg = np.log(G[:, it]); k = int(np.argmax(lg))
        nmax = int(np.sum((lg[1:-1] > lg[:-2]) & (lg[1:-1] > lg[2:])))
        bs = betas[k]
        if 0 < k < len(betas) - 1:
            c = np.polyfit(lb[k - 1:k + 2], lg[k - 1:k + 2], 2)
            if c[0] < 0:
                bs = float(np.exp(np.clip(-c[1] / (2 * c[0]), lb[k - 1], lb[k + 1])))
        out.append((T, bs, YC[k, it], nmax))
    return np.array(out)


def dop_at(m, yq):
    T, bs, yc, nm = m.T
    idx = np.where((yc[:-1] - yq) * (yc[1:] - yq) <= 0)[0]
    if len(idx) == 0:
        return np.nan, np.nan, False
    i = idx[0]; f = (yq - yc[i]) / (yc[i + 1] - yc[i]) if yc[i + 1] != yc[i] else 0.0
    lbs = np.log(bs[i]) + f * (np.log(bs[i + 1]) - np.log(bs[i]))
    mono = bool(np.all(np.diff(yc[: i + 2]) >= 0))
    return 2 * np.pi / (4.7 * np.exp(lbs)), max(nm[i], nm[i + 1]), mono


def l_measured(x, yq=0.15):
    y, U, uv, floor, *_ = load_station(x)
    yh = floor + yq; dU = np.gradient(U, y)
    i = np.searchsorted(y, yh)
    lc = np.sqrt(max(-np.interp(yh, y, uv), 0)) / abs(np.interp(yh, y, dU))
    sl = [(U[j + 1] - U[j]) / (y[j + 1] - y[j]) for j in (i - 1, i) if 0 <= j < len(y) - 1]
    lo = [np.sqrt(max(-np.interp(yh, y, uv), 0)) / abs(s) for s in sl if s != 0]
    return lc, (min(lo), max(lo)) if lo else (np.nan, np.nan)


if __name__ == "__main__":
    xs = [float(a) for a in sys.argv[1].split(",")]
    kw = dict(N=int(sys.argv[2]), keep=int(sys.argv[3]), bratio=float(sys.argv[4]), nT=int(sys.argv[5]), completion=sys.argv[6])
    print("settings", kw, flush=True)
    res = {}
    for x in xs:
        t0 = time.time(); m = dop_map(x, **kw); d, nm, mono = dop_at(m, 0.15); l, (la, lb_) = l_measured(x)
        res[x] = (d, l)
        print(f"x/H {x:5}: d_op(0.15H) {d:.4f} H (d_op/y {d / 0.15:.3f}); local maxima in beta {nm}; y_c monotone {mono}; "
              f"l {l:.4f} (one-sided {la:.4f}-{lb_:.4f}); l/(kappa y) {l / (0.41 * 0.15):.2f}; l/(kappa d_op) {l / (0.41 * d):.2f} ({time.time() - t0:.0f} s)", flush=True)
    if -4.0 in res:
        ref = res[-4.0][1] / (0.41 * res[-4.0][0])
        for x in xs:
            if x != -4.0:
                print(f"  A_op(x/H {x}) = {res[x][1] / (0.41 * res[x][0]) / ref:.3f}   (plain distance: {res[x][1] / res[-4.0][1]:.3f})", flush=True)
