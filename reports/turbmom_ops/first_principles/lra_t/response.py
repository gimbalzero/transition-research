"""Module 4: response terms on the wall grid (DERIV_LRA_T 8.6).
S1, slow pressure at displaced labels.  For a disturbance du at horizontal mode p and a background mode q:
  dp = - Lap^-1 [2 d_i d_j (u_i du_j)]  at p + q,  homogeneous Neumann at the wall (d_y dp = -d_j(u_j dv + du_j v) = 0
  there since v = dv = 0);  the term is (X . grad)(-grad dp), with X = X(-q) = X(q)^*.  Its Gaussian mean:
  S1_aj(y, y'') = 2 sum_q sum_{b,i} Pi^(p+q)_{ab,ij}(y, y'') * C_bi(q; y, y'')          (elementwise in y, y'')
  Pi^(m) = D_a D_b Lap_N^-1 D_i D_j (nodal operators, D^(m) = [i m_x, d_y, i m_z]),
  C_bi(q; y, y'') = < X_b(q, y)^* u_i(q, y'') >.
Homogeneous limit: Pi -> -K'_a K'_b K'_i K'_j / K'^2, K' = p + q, giving -2 (K'.C.K') K' (K'.du) / K'^2, which is the
8.5 form after projection, since C is solenoidal in both indices (K'.C.K' = p.C.p, K'.du = q.du)."""
import numpy as np
from .transfer import dmats, _b4, _u4


def pi_tensor(D, m):
    """Pi[a, b, i, j] (3, 3, 3, 3, n, n) at horizontal wavevector m."""
    n = D.shape[0]; I = np.eye(n)
    H = D @ D - (m[0]**2 + m[1]**2) * I
    H[0] = D[0]
    Z = I.copy(); Z[0, 0] = 0.0                       # homogeneous Neumann: row 0 of the source replaced by 0
    Sol = np.linalg.solve(H, Z)
    Dm = np.array(dmats(D, m))
    left = Dm[:, None] @ Dm[None] @ Sol               # [a, b] = D_a D_b Lap_N^-1
    right = Dm[:, None] @ Dm[None]                     # [i, j] = D_i D_j
    return left[:, :, None, None] @ right[None, None]


def s1_operator(D, p, qs, wq, Cs):
    """S1 (3n x 3n, not yet projected) at mode p: background modes qs with weights wq and covariances Cs
    (3n x 3n, rows (b, y), columns (i, y''))."""
    n = D.shape[0]
    S = np.zeros((3, 3, n, n), complex)
    for q, w, C in zip(qs, wq, Cs):
        Pi = pi_tensor(D, (p[0] + q[0], p[1] + q[1]))
        S += 2 * w * np.einsum("abijxy,bixy->ajxy", Pi, _b4(C, n), optimize=True)
    return _u4(S)


def s1_all_lags(D, p, q, w, C_all):
    """2 w sum_{b,i} Pi^(p+q)_{ab,ij} * C_bi(q; tau_l) for every lag l at once: (nl, 3n, 3n), not projected."""
    n = D.shape[0]
    Pi = pi_tensor(D, (p[0] + q[0], p[1] + q[1]))
    C4 = C_all.reshape(-1, 3, n, 3, n).transpose(0, 1, 3, 2, 4)        # [l, b, i, y, y'']
    S = 2 * w * np.einsum("abijxy,lbixy->lajxy", Pi, C4, optimize=True)
    return S.transpose(0, 1, 3, 2, 4).reshape(-1, 3 * n, 3 * n)
