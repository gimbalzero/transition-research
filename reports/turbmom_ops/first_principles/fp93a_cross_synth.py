"""fp93a (DERIV_LRA_T 9.22.7, checks D2 and D9-synthetic): the cross-form solver and the R5 kernel test on synthetic
operators.  No state, no kappa.  Rules (committed before the run):
  D2  n = 8 (reduced dimension d = 16), NTAU 6, random stable B0, random Gh_t, Hh_t, F PSD:
      (a) GMRES X against the dense Kronecker solve: relative Frobenius difference <= 1e-10;
      (b) ARPACK max Re eig of L against dense eig: |difference| <= 1e-8 * max(1, |lambda|);
      (c) Hh_t = m_t I: solve_cross equals the Lyapunov solve with B0 + sum m_t Gh_t, relative <= 1e-10.
  D9s (a) scalar exponential correlation leg G = e^{-tau} I: mu >= -1e-12;
      (b) planted growing leg G = e^{+0.5 tau} I: mu < -1e-4 (flagged INVALID by R5)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from lra_t.crossform import apply_L_general, dense_L, solve_cross, maxre_L, kernel_gram_min

rng = np.random.default_rng(93)
d, nt = 16, 6
cr = lambda *s: rng.standard_normal(s) + 1j * rng.standard_normal(s)
B0 = 0.3 * cr(d, d) - 3.0 * np.eye(d)
Gh = 0.1 * cr(nt, d, d); Hh = np.array([np.exp(-0.5 * t) * (np.eye(d) + 0.2 * cr(d, d)) for t in range(nt)])
A = cr(d, d); F = A @ A.conj().T / d
ok = []
X, res, its = solve_cross(B0, Gh, Hh, F, B0)
Xd = np.linalg.solve(dense_L(B0, Gh, Hh), -F.ravel()).reshape(d, d)
e = np.linalg.norm(X - Xd) / np.linalg.norm(Xd); ok.append(e <= 1e-10)
print(f"D2a GMRES vs dense: rel diff {e:.1e}, true residual {res:.1e} -> {'PASS' if ok[-1] else 'FAIL'}")
lam = maxre_L(B0, Gh, Hh); ld = np.linalg.eigvals(dense_L(B0, Gh, Hh)).real.max()
ok.append(lam is not None and abs(lam - ld) <= 1e-8 * max(1, abs(ld)))
print(f"D2b ARPACK max Re {lam:+.10f} vs dense {ld:+.10f} -> {'PASS' if ok[-1] else 'FAIL'}")
m = np.exp(-0.5 * np.arange(nt)); Hs = m[:, None, None] * np.eye(d)[None]
Xs, _, _ = solve_cross(B0, Gh, Hs, F, B0)
Xl = solve_continuous_lyapunov(B0 + np.tensordot(m, Gh, 1), -F)
e = np.linalg.norm(Xs - Xl) / np.linalg.norm(Xl); ok.append(e <= 1e-10)
print(f"D2c scalar collapse vs Lyapunov: rel diff {e:.1e} -> {'PASS' if ok[-1] else 'FAIL'}")
d6 = 6; Ar = cr(d6, d6); R = Ar @ Ar.conj().T; I = np.eye(d6); taus = 0.25 * np.arange(64)
mu = kernel_gram_min([np.exp(-t) * I for t in taus], R, I, I, np.ones(d6)); ok.append(mu >= -1e-12)
print(f"D9s-a exponential leg: mu {mu:+.2e} -> {'PASS' if ok[-1] else 'FAIL'}")
mu = kernel_gram_min([np.exp(0.5 * t) * I for t in taus], R, I, I, np.ones(d6)); ok.append(mu < -1e-4)
print(f"D9s-b planted growing leg: mu {mu:+.2e} -> {'PASS (flagged)' if ok[-1] else 'FAIL (not flagged)'}")
print(f"fp93a: {'ALL PASS' if all(ok) else 'SOME FAIL'}")
