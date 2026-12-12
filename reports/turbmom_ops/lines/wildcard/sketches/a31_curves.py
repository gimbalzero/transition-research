"""Audition 31 baselines, computed BEFORE any DNS cell is read (no data): the stress-strain principal-axis misalignment
tan(2 Delta) as a function of r = |Omega|/|S| in 2-D for (i) F2 = Wallin-Johansson 2000 EARSM, 2-D form, C1 = 1.8,
with the time scale fixed by P = eps (-beta1 II_S = 1); (ii) Spalart's QCR (2000), c_cr1 = 0.3, applied to a
Boussinesq stress. |S|^2 = 2 S:S, |Omega|^2 = 2 Omega:Omega. Sign: Delta is measured from the -S axes in the sense
that simple shear with U_y > 0 gives Delta > 0 for both baselines (checked below)."""
import numpy as np
import scipy, sys
from scipy.optimize import brentq
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
C1 = 1.8; c1p = 9 / 4 * (C1 - 1)
def N_wj(IIS, IIO):
    P1 = (c1p ** 2 / 27 + 9 / 20 * IIS - 2 / 3 * IIO) * c1p
    P2 = P1 ** 2 - (c1p ** 2 / 9 + 9 / 10 * IIS + 2 / 3 * IIO) ** 3
    if P2 >= 0:
        a = P1 + np.sqrt(P2); b = P1 - np.sqrt(P2)
        return c1p / 3 + np.cbrt(a) + np.sign(b) * abs(b) ** (1 / 3)
    return c1p / 3 + 2 * (P1 ** 2 - P2) ** (1 / 6) * np.cos(np.arccos(P1 / np.sqrt(P1 ** 2 - P2)) / 3)
def wj(r):
    """returns (sigma = |S*| normalised, tan2Delta) with P = eps; IIS = tr S*^2 = sigma^2/2, IIO = tr Omega*^2 = -r^2 sigma^2/2"""
    def f(sig):
        IIS, IIO = sig ** 2 / 2, -(r * sig) ** 2 / 2; N = N_wj(IIS, IIO); b1 = -6 / 5 * N / (N ** 2 - 2 * IIO)
        return -b1 * IIS - 1
    try:
        sig = brentq(f, 1e-3, 1e3)
    except ValueError:
        return np.nan, np.nan                           # no P = eps state exists at this r
    IIS, IIO = sig ** 2 / 2, -(r * sig) ** 2 / 2; N = N_wj(IIS, IIO)
    return sig, (r * sig) / N
def angle_from_tensor(a, s, t):
    """2Delta between stress deviator vector (a11, a12) and the -S vector (-s, -t)"""
    d = np.arctan2(a[1], a[0]) - np.arctan2(-t, -s)
    return (d + np.pi) % (2 * np.pi) - np.pi
def qcr(r):
    # build a 2-D field with |S| = 1 (s = 0, t = 1/2 -> |S| = 1), w = r/2 (|Omega| = r): U_y = t + w, V_x = t - w
    s, t, w = 0.0, 0.5, r / 2
    G = np.array([[s, t + w], [t - w, -s]])            # G[i][j] = du_i/dx_j: U_x, U_y ; V_x, V_y
    S = 0.5 * (G + G.T); W = 0.5 * (G - G.T); tauB = -2 * S          # Boussinesq (nu_t = 1), tau = R
    O = 2 * W / np.sqrt(np.sum(G ** 2))
    tau = tauB - 0.3 * (O @ tauB.T + (O @ tauB.T).T)   # O_ik tau_jk + O_jk tau_ik
    dev = tau - np.trace(tau) / 2 * np.eye(2)
    return np.tan(angle_from_tensor((dev[0, 0], dev[0, 1]), s, t))
def wj_check(r):
    s, t, w = 0.0, 0.5, r / 2; sig, _ = wj(r); k = sig / 1.0
    if not np.isfinite(sig): return np.nan, np.nan          # |S| = 1 -> S* = sig * S
    S = np.array([[s, t], [t, -s]]) * k; Om = np.array([[0, w], [-w, 0]]) * k
    IIS, IIO = np.trace(S @ S), np.trace(Om @ Om); N = N_wj(IIS, IIO)
    b1, b4 = -6 / 5 * N / (N ** 2 - 2 * IIO), -6 / 5 / (N ** 2 - 2 * IIO)
    a = b1 * S + b4 * (S @ Om - Om @ S)
    return np.tan(angle_from_tensor((a[0, 0], a[0, 1]), s, t)), -np.trace(a @ S)
print("r = |Omega|/|S|   F2 (WJ, P=eps): |S*|   tan2Delta   check(tensor, P/eps)      QCR c_cr1=0.3: tan2Delta")
for r in (0.0, 0.1, 0.2, 0.5, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0, 5.0):
    sig, t2 = wj(r); tc, pe = wj_check(r)
    print(f"   {r:4.1f}            {sig:7.3f}   {t2:8.4f}    {tc:8.4f}, {pe:.3f}          {qcr(r):8.4f}")
lo, hi = 1.0, 3.0
for _ in range(60):
    m = 0.5 * (lo + hi); lo, hi = (m, hi) if np.isfinite(wj(m)[0]) else (lo, m)
print(f"F2 has a P = eps state only for r < r_max = {lo:.4f}; beyond it F2 is undefined (rotation-dominated cells are not scored by F2, and are counted)")
print("simple shear (r = 1): F2 N/(-R12) = 2 tan2Delta = %.3f; QCR N/(-R12) = %.3f" % (2 * wj(1.0)[1], 2 * qcr(1.0)))
