"""Sketch S7 (screen-grade; declared in STATE.md): optimal-streak wavelength in Couette vs channel."""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[5] / "src"))
import channel_optimal as C
from turbmom import data


def operator_couette(N, beta, nu, dU):
    # alpha = 0: only U' enters. Reuse channel_optimal.operator with a fake profile whose derivative is handled here.
    D, y = C.cheb(N)
    eta = 1 - np.abs(y)
    U1 = dU(np.clip(eta, 0, 1))
    M = N + 1
    I = np.eye(M); Z = np.zeros((M, M))
    L = nu * (D @ D - beta**2 * I)
    A = np.block([[-L, np.diag(U1), Z, Z], [Z, -L, Z, D], [Z, Z, -L, 1j * beta * I], [Z, D, 1j * beta * I, Z]]).astype(complex)
    B = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        B[k * M:(k + 1) * M, k * M:(k + 1) * M] = 1j * I
    for k in range(3):
        for i in (0, N):
            A[k * M + i] = 0; A[k * M + i, k * M + i] = 1; B[k * M + i] = 0
    import scipy.linalg as sla
    lam, V = sla.eig(A, B)
    ok = np.isfinite(lam) & (lam.imag < 5) & (lam.imag > -1e4) & (np.abs(lam.real) < 200)
    return y, lam[ok], V[:, ok], C.ccw(N)


def sweep(name, N, Tmax):
    p = data.by_name()[name]
    Re = p.Re_tau
    eta = np.asarray(p.yp) / Re
    sp = CubicSpline(eta, np.asarray(p.U))
    dU = lambda e: sp(e, 1)                     # u_tau / h units
    uv = np.asarray(p.uv) if hasattr(p, "uv") else None
    betas = np.geomspace(0.8, 2 * np.pi * Re / 30, 28)
    Tp = np.geomspace(20, Tmax, 26)
    res = {}
    for b in betas:
        y, om, V, w = operator_couette(N, b, 1 / Re, dU)
        res[b] = [C.optimal(y, om, V, w, T / Re) for T in Tp]
    out = []
    for j, T in enumerate(Tp):
        bb = max(betas, key=lambda b: res[b][j][0])
        G, E = res[bb][j]
        yc, wd = C.envelope(y, E)
        out.append((T, bb, yc))
    return p, out


if __name__ == "__main__":
    name, N, Tmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    p, out = sweep(name, N, Tmax)
    print(f"{name} Re_tau {p.Re_tau:.0f} N {N} (alpha = 0, molecular viscosity only)")
    for T, b, yc in out:
        print(f"  T+ {T:9.1f}  beta h {b:7.2f}  y_c/h {yc:.3f}  lambda_z/y_c {2*np.pi/b/yc:6.2f}")
