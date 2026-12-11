"""I11 audition, test 1 (screen-grade; declared in ../AUDITION.md).

Optimal transient energy growth of streamwise-uniform (alpha = 0) and oblique disturbances on the measured channel
mean profile (Hoyas & Jimenez 2008, Re_tau 550), units h and u_tau. Viscosity on the disturbance: molecular
(1/Re_tau), then molecular plus a uniform eddy viscosity (no wall distance anywhere). For each horizon T the best
spanwise wavenumber is found; the optimal response's energy envelope gives a centre height y_c and a half-power
width w. Decisive: does w grow linearly with y_c (slope 0.30-0.50) across 30 < y+ < 0.2 Re_tau?
"""
import sys
from pathlib import Path
import numpy as np
import scipy.linalg as sla
from scipy.interpolate import CubicSpline

ROOT = Path(__file__).resolve().parents[5]
RE = 550.0


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.hstack([2.0, np.ones(N - 1), 2.0]) * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    D = np.outer(c, 1.0 / c) / (X - X.T + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return D, x


def ccw(N):
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    w[0] = w[N] = 1.0 / (N**2 - 1)
    for k in range(1, N // 2):
        v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
    v -= np.cos(N * th[1:-1]) / (N**2 - 1)
    w[1:-1] = 2 * v / N
    return w


def profile():
    rows = [l.split() for l in (ROOT / "data/channel_dns/hoyas_jimenez_Re550.prof").read_text().splitlines()
            if l.strip() and not l.lstrip().startswith("%")]
    a = np.array(rows, float)
    eta, U = a[:, 0], a[:, 2]
    return CubicSpline(eta, U)


def operator(N, beta, alpha, nu, Usp):
    D, y = cheb(N)                     # y in [-1, 1], walls at both ends
    eta = 1 - np.abs(y)
    U = Usp(eta)
    U1 = Usp(eta, 1) * np.sign(y) * -1.0
    U1[np.abs(y) == 1] = Usp(0.0, 1) * np.array([-1.0, 1.0])[(y[np.abs(y) == 1] < 0).astype(int)]
    M = N + 1
    I = np.eye(M)
    Z = np.zeros((M, M))
    k2 = alpha**2 + beta**2
    L = nu * (D @ D - k2 * I)
    dU = np.diag(1j * alpha * U) - L
    A = np.block([[dU, np.diag(U1), Z, 1j * alpha * I],
                  [Z, dU, Z, D],
                  [Z, Z, dU, 1j * beta * I],
                  [1j * alpha * I, D, 1j * beta * I, Z]]).astype(complex)
    B = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        B[k * M:(k + 1) * M, k * M:(k + 1) * M] = 1j * I
    for k in range(3):
        for i in (0, N):
            A[k * M + i] = 0
            A[k * M + i, k * M + i] = 1
            B[k * M + i] = 0
    lam, V = sla.eig(A, B)
    ok = np.isfinite(lam) & (lam.imag < 5) & (lam.imag > -1e4) & (np.abs(lam.real) < 200)
    return y, lam[ok], V[:, ok], ccw(N)


def optimal(y, om, V, w, T, keep=200):
    M = len(y)
    o = np.argsort(-om.imag)[:keep]
    om, V = om[o], V[:, o]
    Vu = V[:3 * M]
    W = sum((np.conj(Vu[k * M:(k + 1) * M]).T * w) @ Vu[k * M:(k + 1) * M] for k in range(3))
    W = 0.5 * (W + W.conj().T)
    ev, Q = np.linalg.eigh(W)
    g = ev > 1e-11 * ev.max()
    F = (Q[:, g] * np.sqrt(ev[g])).conj().T
    Fp = np.linalg.pinv(F)
    Mt = F @ (np.exp(-1j * om * T)[:, None] * Fp)
    Uu, s, Vh = np.linalg.svd(Mt)
    coef = Fp @ Uu[:, 0] * s[0]                 # response coefficients
    resp = Vu @ coef
    E = sum(np.abs(resp[k * M:(k + 1) * M]) ** 2 for k in range(3))
    return s[0] ** 2, E


def envelope(y, E):
    """Use the lower half-channel (y < 0); centre = peak height, width = extent above half the peak."""
    eta = 1 + y
    m = y <= 0
    e, Eh = eta[m], E[m]
    i = np.argmax(Eh)
    above = e[Eh >= 0.5 * Eh[i]]
    return e[i], above.max() - above.min()


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    nut = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    Usp = profile()
    nu = 1 / RE + nut
    betas = np.geomspace(1.0, 120.0, 22)
    Tp = np.array([5, 10, 20, 40, 80, 160, 240, 320, 480, 640, 960, 1280])   # viscous time units
    Ts = Tp / RE
    res = {}
    for b in betas:
        y, om, V, w = operator(N, b, 0.0, nu, Usp)
        res[b] = [optimal(y, om, V, w, T) for T in Ts]
    print(f"N = {N}, nu_T (h u_tau units) = {nut}")
    print("   T+     beta h   lambda_z+    G       y_c+     w+     w/y_c   t_s+ = 1/U'+(y_c)   T/t_s")
    for j, T in enumerate(Tp):
        bb = max(betas, key=lambda b: res[b][j][0])
        G, E = res[bb][j]
        yc, wd = envelope(y, E)
        ycp, wp = yc * RE, wd * RE
        s = RE / Usp(min(yc, 1.0), 1)    # 1/U'+ in viscous time (U' in u_tau/h)
        print(f"{T:6.0f}  {bb:8.2f}  {2*np.pi/bb*RE:9.1f}  {G:8.2f}  {ycp:7.1f}  {wp:7.1f}  {wp/max(ycp,1e-9):6.2f}  {s:8.2f}  {T/s:7.1f}", flush=True)
