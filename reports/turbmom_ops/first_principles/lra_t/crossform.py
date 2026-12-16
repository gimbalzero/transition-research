"""Cross-form one-time equation of rival a8 (DERIV_LRA_T 9.22.2-9.22.3).  Reduced variables X (R = S X S^+):
    L(X) = B0 X + X B0^+ + sum_t (Gh_t X Hh_t^+ + Hh_t X Gh_t^+),   solve L(X) = -F,
with B0 = Sl (Aadv + G7) S, Gh_t = Sl Gam_t S (the per-lag damping) and Hh_t = Sl G_k(tau_t) S (k's response leg).
With Hh_t = m_t I this is the a5 Lyapunov operator with B = B0 + sum_t m_t Gh_t (check D2/D3)."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from scipy.sparse.linalg import LinearOperator, gmres, eigs, ArpackNoConvergence


def apply_L(X, B0, Gh, Hh):
    Y = B0 @ X + X @ B0.conj().T
    A = Gh @ X[None] @ Hh.conj().transpose(0, 2, 1)
    Y = Y + A.sum(0); Y = Y + A.sum(0).conj().T     # (Hh X Gh^+) = (Gh X^+ Hh^+)^+; X Hermitian on the iterate
    return Y


def apply_L_general(X, B0, Gh, Hh):
    """Without assuming X Hermitian (for GMRES, dense reference and ARPACK)."""
    Y = B0 @ X + X @ B0.conj().T
    Y = Y + np.einsum("tab,bc,tdc->ad", Gh, X, Hh.conj()) + np.einsum("tab,bc,tdc->ad", Hh, X, Gh.conj())
    return Y


def dense_L(B0, Gh, Hh):
    """Dense superoperator on vec(X) (row-major ravel), for small n only (check D2)."""
    d = B0.shape[0]; I = np.eye(d)
    M = np.kron(B0, I) + np.kron(I, B0.conj())
    for G, H in zip(Gh, Hh):
        M = M + np.kron(G, H.conj()) + np.kron(H, G.conj())
    return M


def collapse_B(B0, Gh, Hh, Xw):
    """a5-type scalar collapse: m_t = Re tr(Xw Hh_t) / tr(Xw) (energy projection with weight Xw), B = B0 + sum m_t Gh_t."""
    m = np.array([np.real(np.trace(Xw @ H)) for H in Hh]) / np.real(np.trace(Xw))
    return B0 + np.tensordot(m, Gh, 1), m


def solve_cross(B0, Gh, Hh, F, Bpre, rtol=1e-10, restart=80, maxiter=40, refine=4):
    """GMRES on vec X with the Lyapunov preconditioner of Bpre; true relative residual returned (rule R3)."""
    d = B0.shape[0]; sh = (d, d)
    Lop = LinearOperator((d * d, d * d), matvec=lambda v: apply_L_general(v.reshape(sh), B0, Gh, Hh).ravel(), dtype=complex)
    Mop = LinearOperator((d * d, d * d), matvec=lambda v: solve_continuous_lyapunov(Bpre, v.reshape(sh)).ravel(), dtype=complex)
    b = -F.ravel(); X = Mop.matvec(b); nb = np.linalg.norm(b); its = 0
    for _ in range(refine):
        r = b - Lop.matvec(X); res = np.linalg.norm(r) / nb
        if res <= rtol:
            break
        dx, info = gmres(Lop, r, M=Mop, rtol=rtol * nb / max(np.linalg.norm(r), 1e-300) * 0.5, atol=0.0,
                         restart=restart, maxiter=maxiter, callback=lambda *_: None, callback_type="pr_norm")
        X = X + dx; its += 1
    res = np.linalg.norm(b - Lop.matvec(X)) / nb
    X = X.reshape(sh); X = 0.5 * (X + X.conj().T)
    return X, res, its


def maxre_L(B0, Gh, Hh, k=6, tol=1e-8):
    """max Re eigenvalue of L by ARPACK (rule R1); one repeat with ncv doubled; None if undetermined."""
    d = B0.shape[0]; sh = (d, d)
    Lop = LinearOperator((d * d, d * d), matvec=lambda v: apply_L_general(v.reshape(sh), B0, Gh, Hh).ravel(), dtype=complex)
    ncv = 2 * k + 1
    for _ in range(2):
        try:
            w = eigs(Lop, k=k, which="LR", tol=tol, maxiter=20 * d * d, ncv=ncv, return_eigenvectors=False)
            return float(np.max(w.real))
        except ArpackNoConvergence:
            ncv *= 2
    return None


def kernel_gram_min(Gk_lags, Rk, S, Sl, Wd):
    """Rule R5: mu = lambda_min / lambda_max of the block-Toeplitz Gram [K(tau_a - tau_b)], K(tau) = What^1/2 Sl Q Sl^+
    What^1/2, Q = G_k(tau) R_k, What = S^+ W S, K(-tau) = K(tau)^+.  Gk_lags: G_k at tau_a = a * Delta, a = 0..M-1."""
    Wh = S.conj().T @ (Wd[:, None] * S); ev, V = np.linalg.eigh(0.5 * (Wh + Wh.conj().T))
    Wr = (V * np.sqrt(np.maximum(ev, 0))) @ V.conj().T
    Ks = [Wr @ Sl @ (G @ Rk) @ Sl.conj().T @ Wr for G in Gk_lags]
    M = len(Ks); d = Ks[0].shape[0]; Gm = np.zeros((M * d, M * d), complex)
    for a in range(M):
        for b in range(M):
            Gm[a * d:(a + 1) * d, b * d:(b + 1) * d] = Ks[a - b] if a >= b else Ks[b - a].conj().T
    e = np.linalg.eigvalsh(0.5 * (Gm + Gm.conj().T))
    return float(e.min() / e.max())
