"""fp57 (seconds): homogeneous limit of the wall-grid triad (noise and damping operator), the check C6 of the
re-review asked for (module 3). One ordered triad of windowed 3D plane waves far from the wall (y0 = 40):
  Q_p = a (x) f_p f_p^+,  Q_q = b (x) f_q f_q^+,  Q_k = c (x) f_k f_k^+,  f_m = e^{i m_y y} w(y), w Gaussian (sigma),
  G_q = gq (x) I,  G_k = gk (x) I (local responses), walled projectors.
At y = y' = y0 the wall-grid noise and damping (triad_ops) divided by the spatial factor must approach the 3D formulas
  noise = 2 P_k V^k[a b] V^k* gk^+ P..., damp = 4 V^k_iab a_ax gq_bj V^q_jxy conj(c)_i'y   (fp40 form, plane waves),
V^k[a, b] = -(1/2) P_k [(a . i q) b + (b . i p) a] (a at p, b at q), V^q[x, y] with x at -p, y at k."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import HalfLine
from lra_t.transfer import triad_ops, dmats
from lra_t.assemble import projector

rng = np.random.default_rng(57)
def proj3(m):
    m = np.asarray(m, float); return np.eye(3) - np.outer(m, m) / (m @ m)
def V3(out, m1, m2):
    """V[i, a, b] for the output mode out from (a at m1, b at m2): -(1/2) P_out [(a . i m2) b + (b . i m1) a]."""
    P = proj3(out); V = np.zeros((3, 3, 3), complex)
    for a in range(3):
        for b in range(3):
            v = np.zeros(3, complex); v[b] += 1j * m2[a]; v[a] += 1j * m1[b]
            V[:, a, b] = -0.5 * P @ v
    return V
def psd_trans(m):
    X = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); P = proj3(m)
    return P @ X @ X.conj().T @ P
k3 = np.array([1.0, 0.3, 0.2]); p3 = np.array([0.4, -0.5, -0.6]); q3 = k3 - p3
A, B, Cc = psd_trans(p3), psd_trans(q3), psd_trans(k3)
gq = proj3(q3) @ (0.7 * np.eye(3) + 0.2j * rng.normal(size=(3, 3))) @ proj3(q3)
gk = proj3(k3) @ (0.6 * np.eye(3) + 0.1j * rng.normal(size=(3, 3))) @ proj3(k3)
Vk = V3(k3, p3, q3); Vq = V3(q3, -p3, k3)
noise3 = 2 * np.einsum("iab,ac,bd,jcd->ij", Vk, A, B, Vk.conj()) @ gk.conj().T
damp3 = 4 * np.einsum("iab,ax,bj,jxy,uy->iu", Vk, A, gq, Vq, Cc.conj())
print("fp57: homogeneous limit of the wall-grid triad (one ordered triad)")
y0 = 40.0
for sig in (4.0, 6.0, 9.0):
    g = HalfLine(320, L=y0); y = g.xi; n = g.n
    w = np.exp(-((y - y0) / sig)**2 / 2)
    f = lambda m: np.exp(1j * m[1] * y) * w
    cov = lambda M, m: np.kron(M, np.outer(f(m), f(m).conj()))
    kh, ph, qh = (k3[0], k3[2]), (p3[0], p3[2]), (q3[0], q3[2])
    Pk, Pq = projector(g, kh), projector(g, qh)
    Gq = (Pq @ np.kron(gq, np.eye(n)) @ Pq)[None]; Gk = (Pk @ np.kron(gk, np.eye(n)) @ Pk)[None]
    Qp, Qq, Qk = cov(A, p3)[None], cov(B, q3)[None], cov(Cc, k3)[None]
    nz, Gam = triad_ops(n, dmats(g.D, kh), Pk, Gk, dmats(g.D, ph), Qp, dmats(g.D, qh), Pq, Gq, Qq, np.array([1.0]))
    dp = Gam[0] @ Qk[0].conj().T
    j = np.argmin(np.abs(y - y0)); idx = [j, n + j, 2 * n + j]
    fac_n = (f(p3)[j] * f(q3)[j]) * np.conj(f(p3)[j] * f(q3)[j])
    fac_d = abs(f(p3)[j])**2 * f(k3)[j] * np.conj(f(k3)[j])
    en = np.abs(nz[np.ix_(idx, idx)] / fac_n - noise3).max() / np.abs(noise3).max()
    ed = np.abs(dp[np.ix_(idx, idx)] / fac_d - damp3).max() / np.abs(damp3).max()
    print(f"  sigma = {sig:3.0f}: rel error noise {en:.1e}   damping {ed:.1e}")
