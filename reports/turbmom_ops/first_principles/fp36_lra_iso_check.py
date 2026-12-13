"""fp36 (quadrature check, about a minute): TASK 0 of the outside derivation, reply 3.
Solve its stationary inertial-range two-time LRA response equation (71),
   dg/ds = -[ int_0^s du int_0^inf dv v^(1/3) f(v) g(v^(2/3) u) ] g(s),   g(0) = 1,
form the triad time theta_hat(v, w) = int g(s) g(v^(2/3) s) g(w^(2/3) s) ds (72)-(73), and put it into the same
isotropic flux integral as fp28 (Lesieur's transfer, exact k^-5/3 range): K_o = Pi_1^(-2/3).
Validation of the plumbing: the EDQNM triad time 1/(lam sqrt(3/4) (1 + v^(2/3) + w^(2/3))) with lam = 0.4918 must
give K_o = 1.72 (fp28)."""
import numpy as np
from fp28_edqnm_iso import transfer as _unused  # noqa: F401  (same transfer form, re-implemented with a general theta)


def f_of(v):
    v = np.asarray(v, float)
    out = np.empty_like(v)
    lo = v < 1
    def fl(x):
        a = (1 + x * x) / (2 * x)
        return 1 / (2 * x) * ((a * a - 1) ** 2 * np.log((1 + x) / (1 - x)) - a * (a * a - 5 / 3))
    small = v < 1e-3
    out[small] = 8 / 15
    m = lo & ~small
    out[m] = fl(v[m])
    hi = ~lo
    inv = 1 / v[hi]
    tmp = np.where(inv < 1e-3, 8 / 15, fl(np.minimum(inv, 1 - 1e-12)))
    out[hi] = tmp * inv**2
    return out


# response function g on s in [0, S]
S, NS = 12.0, 1201
s = np.linspace(0, S, NS)
lv = np.linspace(np.log(1e-9), np.log(1e9), 3001)
v = np.exp(lv)
wv = v ** (4 / 3) * f_of(v) * (lv[1] - lv[0])          # v^(1/3) f(v) dv = v^(4/3) f(v) d ln v
J0 = wv.sum()
g = np.exp(-0.5 * J0 * s**2)
for it in range(60):
    G = lambda x: np.interp(x, s, g, right=0.0)
    J = np.array([(wv * G(v ** (2 / 3) * u)).sum() for u in s])
    A = np.concatenate([[0.0], np.cumsum(0.5 * (J[1:] + J[:-1]) * np.diff(s))])
    gn = np.exp(-np.concatenate([[0.0], np.cumsum(0.5 * (A[1:] + A[:-1]) * np.diff(s))]))
    d = np.max(np.abs(gn - g))
    g = 0.5 * g + 0.5 * gn
    if d < 1e-10:
        break
print(f"fp36: J0 = int v^(1/3) f dv = {J0:.4f};  response solved in {it+1} iterations (last change {d:.1e})")
print("      g(s) at s = 0.5, 1, 2, 3:", [round(float(np.interp(x, s, g)), 4) for x in (0.5, 1, 2, 3)],
      " Gaussian exp(-J0 s^2/2):", [round(float(np.exp(-0.5 * J0 * x * x)), 4) for x in (0.5, 1, 2, 3)])

# theta_hat table on ln a, ln b, a = v^(2/3)
xg, wgt = np.polynomial.legendre.leggauss(160)
tt = 0.5 * (xg + 1) * 14.0; wt = 0.5 * wgt * 14.0
La = np.linspace(-15, 15, 241)
Gs = lambda x: np.interp(x, s, g, right=0.0)
TH = np.zeros((La.size, La.size))
for i, la in enumerate(La):
    a = np.exp(la)
    b = np.exp(La)[:, None]
    m = np.maximum(1.0, np.maximum(a, b))
    x = tt[None, :] / m
    TH[i] = (wt[None, :] * Gs(x) * Gs(a * x) * Gs(b * x)).sum(1) / m[:, 0]


def theta_lra(kk, p, q):
    la = np.clip(np.log((p / kk) ** (2 / 3)), La[0], La[-1]); lb = np.clip(np.log((q / kk) ** (2 / 3)), La[0], La[-1])
    fi = (la - La[0]) / (La[1] - La[0]); fj = (lb - La[0]) / (La[1] - La[0])
    i0 = np.clip(fi.astype(int), 0, La.size - 2); j0 = np.clip(fj.astype(int), 0, La.size - 2)
    di, dj = fi - i0, fj - j0
    t = (TH[i0, j0] * (1 - di) * (1 - dj) + TH[i0 + 1, j0] * di * (1 - dj) + TH[i0, j0 + 1] * (1 - di) * dj
         + TH[i0 + 1, j0 + 1] * di * dj)
    return kk ** (-2 / 3) * t


def theta_edqnm(kk, p, q, lam=0.4918):
    return 1.0 / (lam * np.sqrt(0.75) * (kk ** (2 / 3) + p ** (2 / 3) + q ** (2 / 3)))


def flux_Ko(theta, decades=(-3.0, 6.0), ppo=16, nq=20):
    n = int((decades[1] - decades[0]) * np.log2(10) * ppo) + 1
    k = np.logspace(decades[0], decades[1], n)
    E = k**(-5 / 3) * np.exp(-(k / 10**(decades[1] - 1.5))**2) * (1 - np.exp(-(k / 10**(decades[0] + 1.5))**2))
    lk = np.log(k); dl = np.gradient(lk); logE = np.log(np.maximum(E, 1e-300))
    xq, wq0 = np.polynomial.legendre.leggauss(nq)
    fE = lambda x: np.exp(np.interp(np.log(x), lk, logE, left=-np.inf, right=-np.inf))
    T = np.zeros_like(k)
    for i, kk in enumerate(k):
        p = k[:, None]
        lo = np.maximum(np.abs(kk - p), k[0]); hi = np.minimum(kk + p, k[-1]); ok = hi > lo
        a, b = np.log(lo), np.log(np.where(ok, hi, lo * 1.0000001))
        q = np.exp(0.5 * (a + b) + 0.5 * (b - a) * xq[None, :]); wq = 0.5 * (b - a) * wq0[None, :] * q
        x = (p**2 + q**2 - kk**2) / (2 * p * q); y = (kk**2 + q**2 - p**2) / (2 * kk * q); z = (kk**2 + p**2 - q**2) / (2 * kk * p)
        bb = (p / kk) * (x * y + z**3)
        integ = theta(kk, p, q) * (kk / (p * q)) * bb * fE(q) * (kk**2 * E[:, None] - p**2 * E[i])
        T[i] = np.sum(np.where(ok, integ, 0.0) * wq * (k[:, None] * dl[:, None]))
    Pi = -np.concatenate([[0.0], np.cumsum(0.5 * (T[1:] + T[:-1]) * np.diff(k))])
    mid = (k > 10**(decades[0] + 3.5)) & (k < 10**(decades[1] - 3.5))
    return Pi[mid].mean() ** (-2 / 3), Pi[mid].std() / Pi[mid].mean()


Ke, se = flux_Ko(theta_edqnm)
print(f"      validation, EDQNM lam = 0.4918: K_o = {Ke:.4f} (fp28: 1.7200), flux spread {100*se:.2f}%")
Kl, sl = flux_Ko(theta_lra)
print(f"      reply's two-time LRA (71)-(73): K_o = {Kl:.4f}, flux spread {100*sl:.2f}%  (reply claims 1.72; Kaneda's LRA 1.72)")

# convergence: finer flux quadrature
Ke2, _ = flux_Ko(theta_edqnm, ppo=24, nq=24)
Kl2, _ = flux_Ko(theta_lra, ppo=24, nq=24)
print(f"      finer quadrature (24 per octave, 24 Gauss): EDQNM {Ke2:.4f}, LRA {Kl2:.4f}; "
      f"LRA change {100*(Kl2/Kl-1):+.2f}%")
