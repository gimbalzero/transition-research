"""fp28: stage 1 of EDQNM_SHEAR_FREEZE.md. Isotropic EDQNM transfer (Lesieur's form), flux through an exact
k^(-5/3) range, and the Kolmogorov constant as a function of the eddy-damping constant lam:
K_o(lam) = Pi_1(lam)^(-2/3), where Pi_1 is the flux of the spectrum E = k^(-5/3).
Then lam is set so that K_o = 1.72 (Kaneda's LRA value). Self-check 1 of the freeze."""
import numpy as np

KO_LRA = 1.72


def transfer(k, E, lam, nu=0.0, nq=24):
    """T(k) = int int_D theta (k/(p q)) b(k,p,q) E(q) [k^2 E(p) - p^2 E(k)] dp dq, b = (p/k)(x y + z^3)."""
    lk = np.log(k)
    dl = np.gradient(lk)
    Z = np.concatenate([[0.0], np.cumsum(0.5 * (k[1:]**2 * E[1:] + k[:-1]**2 * E[:-1]) * np.diff(k))])
    Z += k[0]**3 * E[0] / 3
    eta = nu * k**2 + lam * np.sqrt(Z)
    logE = np.log(np.maximum(E, 1e-300))
    xg, wg = np.polynomial.legendre.leggauss(nq)
    T = np.zeros_like(k)
    kmin, kmax = k[0], k[-1]
    fE = lambda x: np.exp(np.interp(np.log(x), lk, logE, left=-np.inf, right=-np.inf))
    fEta = lambda x: np.interp(np.log(x), lk, eta)
    for i, kk in enumerate(k):
        p = k[:, None]                                 # p on the grid, q by Gauss points on [|k-p|, k+p]
        lo = np.maximum(np.abs(kk - p), kmin); hi = np.minimum(kk + p, kmax)
        ok = hi > lo
        # change of variable on log q for accuracy
        a, b = np.log(lo), np.log(np.where(ok, hi, lo * 1.0000001))
        lq = 0.5 * (a + b) + 0.5 * (b - a) * xg[None, :]
        q = np.exp(lq)
        wq = 0.5 * (b - a) * wg[None, :] * q
        Ep, Eq = E[:, None], fE(q)
        x = (p**2 + q**2 - kk**2) / (2 * p * q)        # cosine opposite k
        y = (kk**2 + q**2 - p**2) / (2 * kk * q)       # opposite p
        z = (kk**2 + p**2 - q**2) / (2 * kk * p)       # opposite q
        bb = (p / kk) * (x * y + z**3)
        th = 1.0 / (eta[i] + eta[:, None] + fEta(q))
        integ = th * (kk / (p * q)) * bb * Eq * (kk**2 * Ep - p**2 * E[i])
        T[i] = np.sum(np.where(ok, integ, 0.0) * wq * (k[:, None] * dl[:, None]))
    return T


def flux_constant(lam, decades=(-3.0, 6.0), ppo=24):
    n = int((decades[1] - decades[0]) * np.log2(10) * ppo) + 1
    k = np.logspace(decades[0], decades[1], n)
    E = k**(-5 / 3) * np.exp(-(k / 10**(decades[1] - 1.5))**2) * (1 - np.exp(-(k / 10**(decades[0] + 1.5))**2))
    T = transfer(k, E, lam)
    Pi = -np.concatenate([[0.0], np.cumsum(0.5 * (T[1:] + T[:-1]) * np.diff(k))])
    mid = (k > 10**(decades[0] + 3.5)) & (k < 10**(decades[1] - 3.5))
    ratio = Pi[mid] / 1.0
    return ratio.mean(), ratio.std() / ratio.mean(), np.trapezoid(T, k) / np.trapezoid(np.abs(T), k)


if __name__ == "__main__":
    print("fp28: isotropic EDQNM, Kolmogorov constant against the eddy-damping constant lam")
    res = {}
    for lam in (0.2, 0.36, 0.5):
        Pi1, spread, cons = flux_constant(lam)
        res[lam] = Pi1**(-2 / 3)
        print(f"  lam {lam:.2f}: flux of k^-5/3 {Pi1:.5f} (spread over the middle {100*spread:.2f}%), "
              f"K_o = {res[lam]:.4f}; energy conservation of T {cons:.1e}")
    sc = np.log(res[0.5] / res[0.2]) / np.log(0.5 / 0.2)
    print(f"  scaling exponent of K_o in lam: {sc:.4f} (expected 2/3)")
    ok1 = abs(res[0.36] / 1.4 - 1) <= 0.10 and abs(sc - 2 / 3) < 0.01
    print(f"Self-check 1: K_o(0.36) = {res[0.36]:.3f} against 1.4 (within 10%) and exponent: {'PASS' if ok1 else 'FAIL'}")
    lam_lra = 0.36 * (KO_LRA / res[0.36])**1.5
    Pi1, spread, _ = flux_constant(lam_lra)
    print(f"lam for K_o = {KO_LRA}: {lam_lra:.4f} (check: K_o = {Pi1**(-2/3):.4f})")
