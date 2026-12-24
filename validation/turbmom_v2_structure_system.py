"""Counting behind reports/turbmom_ops/ideas/v2_structure_system.md: how many independent numbers the rapid pressure needs, and how many of them the
stress R, the dimensionality D and the stropholysis Q* carry. Linear algebra on random single modes (n unit, u.n = 0); nothing is modelled."""
import itertools

import numpy as np

rng = np.random.default_rng(2)
EPS = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    EPS[p] = np.linalg.det(np.eye(3)[list(p)])


def sample(count, mirror=False):
    """Rows: M_ijkl = n_i n_j u_k u_l, and the second- and third-rank tensors, for random modes. mirror: each mode averaged with its reflection z -> -z."""
    M, low, Z = [], [], []
    for _ in range(count):
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        u = rng.normal(size=3)
        u -= n * (n @ u)
        rows = []
        for f in ((1, -1) if mirror else (1,)):
            a, b = n * [1, 1, f], u * [1, 1, f]
            q = np.einsum("i,j,k->ijk", np.cross(a, b), b, a)
            Q = sum(np.transpose(q, p) for p in itertools.permutations(range(3))) / 6
            rows.append((np.einsum("i,j,k,l->ijkl", a, a, b, b).ravel(), np.r_[np.outer(b, b).ravel(), (np.outer(a, a) * (b @ b)).ravel(), Q.ravel()],
                         (np.einsum("i,j,k,l->ijkl", a, a, a, a) * (b @ b)).ravel()))
        M.append(np.mean([r[0] for r in rows], 0)), low.append(np.mean([r[1] for r in rows], 0)), Z.append(np.mean([r[2] for r in rows], 0))
    return np.array(M), np.array(low), np.array(Z)


rank = lambda X: int(np.linalg.matrix_rank(X, tol=1e-8 * np.linalg.norm(X)))
for name, mirror in (("no symmetry (rotating pipe)", False), ("mirror symmetry in the span (plane flows, spanwise rotation, curved channel)", True)):
    M, low, Z = sample(400, mirror)
    R, D, Q = low[:, :9], low[:, 9:18], low[:, 18:]
    r = [rank(X) for X in (M, R, np.hstack([R, D]), low, np.hstack([low, M]), np.hstack([low, M, Z]))]
    print(name)
    print(f"  numbers in the M tensor: {r[0]}; in R: {r[1]}; R and D: {r[2]}; R, D and Q*: {r[3]}")
    print(f"  R, D, Q* and M together: {r[4]}, so M needs {r[4] - r[3]} numbers that R, D, Q* do not carry (the fourth-rank part)")
    print(f"  the D equation also needs the fourth moment of n: {r[5] - r[4]} more")
