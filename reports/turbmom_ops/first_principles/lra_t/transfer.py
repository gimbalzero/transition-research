"""Module 3: triad transfer T_k = noise + damping for one ordered triad (p, q), p + q = k, in the fast local form.
Conventions (as fp40): fields on a common nodal grid; covariance tables C (3n x 3n, block [i][j] = <c_i(y) c_j(y')*>);
operators (P, G) act on nodal vectors (quadrature weights inside); a derivative on the left of a table is D @ C, on
the right C @ D^dagger.  Vertex V^k[a, b] = -1/2 P_k [(a.D^(q)) b + (b.D^(p)) a] with a at p, b at q.
  noise_k = 2 sum_tau w P_k <n n^dagger> P_k^dagger G_k^dagger
  damp_k  = 4 sum_tau w P_k K[Q_p, G_q P_q] (D^(k) acting) Q_k^dagger      (pairing a-x, c-u_k*: see fp47 docstring)
D^(m) = [i m_x I, D, i m_z I]."""
import numpy as np


def blocks(M, n):
    return [[M[i * n:(i + 1) * n, j * n:(j + 1) * n] for j in range(3)] for i in range(3)]


def unblocks(B):
    return np.block(B)


def dmats(D, m):
    n = D.shape[0]
    I = np.eye(n)
    return [1j * m[0] * I, D, 1j * m[1] * I]


def triad(n, Dk, Pk, Gk, Qk, Dp, Qp, Dq, Pq, Gq, Qq, wt):
    """One ordered triad, summed over tau nodes. Dk, Dp, Dq: derivative lists; Gk, Qk etc: arrays over tau."""
    noise = np.zeros((3 * n, 3 * n), complex)
    damp = np.zeros((3 * n, 3 * n), complex)
    Dpd = [d.conj().T for d in Dp]; Dqd = [d.conj().T for d in Dq]
    for t, w in enumerate(wt):
        A = blocks(Qp[t], n); B = blocks(Qq[t], n)
        # <n n^dagger>, the four pairings
        NN = [[np.zeros((n, n), complex) for _ in range(3)] for _ in range(3)]
        DqB = [[[Dq[m] @ B[i][j] for j in range(3)] for i in range(3)] for m in range(3)]
        DpA = [[[Dp[m] @ A[i][j] for j in range(3)] for i in range(3)] for m in range(3)]
        for i in range(3):
            for j in range(3):
                acc = np.zeros((n, n), complex)
                for m in range(3):
                    for nn in range(3):
                        acc += A[m][nn] * (DqB[m][i][j] @ Dqd[nn])               # t1
                        acc += (A[m][j] @ Dpd[nn]) * DqB[m][i][nn]                # t2
                        acc += DpA[m][i][nn] * (B[m][j] @ Dqd[nn])                # t3
                        acc += (DpA[m][i][j] @ Dpd[nn]) * B[m][nn]                # t4
                NN[i][j] = 0.25 * acc
        noise += 2 * w * Pk @ unblocks(NN) @ Pk.conj().T @ Gk[t].conj().T
        # damping
        O = blocks(Gq[t] @ Pq, n)
        DqO = [[[Dq[m] @ O[i][j] for j in range(3)] for i in range(3)] for m in range(3)]
        Ck = blocks(Qk[t].conj().T, n)
        DkC = [[[Dk[mu] @ Ck[j][ip] for ip in range(3)] for j in range(3)] for mu in range(3)]
        Kc = [[np.zeros((n, 3 * n), complex) for _ in range(1)] for _ in range(3)]
        out = [[np.zeros((n, n), complex) for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for ip in range(3):
                acc = np.zeros((n, n), complex)
                for m in range(3):
                    for j in range(3):
                        for mu in range(3):
                            # A1, A2: a_m (D^q_m b_i)
                            acc += (DqO[m][i][j] * A[m][mu]) @ DkC[mu][j][ip]
                            acc += (DqO[m][i][j] * (A[m][j] @ Dpd[mu])) @ Ck[mu][ip]
                            # B1, B2: b_m (D^p_m a_i)
                            acc += (O[m][j] * DpA[m][i][mu]) @ DkC[mu][j][ip]
                            acc += (O[m][j] * (DpA[m][i][j] @ Dpd[mu])) @ Ck[mu][ip]
                out[i][ip] = 0.25 * acc
        damp += 4 * w * Pk @ unblocks(out)
    return noise, damp


def _b4(M, n):
    """(3n, 3n) -> (3, 3, n, n) block array."""
    return M.reshape(3, n, 3, n).transpose(0, 2, 1, 3)


def _u4(B):
    n = B.shape[-1]
    return B.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n)


def triad_fast(n, Dk, Pk, Gk, Qk, Dp, Qp, Dq, Pq, Gq, Qq, wt):
    """The same sums as triad(), with the component loops written as tensor contractions (tested in fp50)."""
    Dp, Dq, Dk = np.array(Dp), np.array(Dq), np.array(Dk)          # (3, n, n)
    Dpd = Dp.conj().transpose(0, 2, 1); Dqd = Dq.conj().transpose(0, 2, 1)
    ein = lambda s, *a: np.einsum(s, *a, optimize=True)
    noise = np.zeros((3 * n, 3 * n), complex)
    damp = np.zeros((3 * n, 3 * n), complex)
    for t, w in enumerate(wt):
        A, B = _b4(Qp[t], n), _b4(Qq[t], n)
        DqB = Dq[:, None, None] @ B[None]                           # [m,i,j] = Dq_m B_ij
        DpA = Dp[:, None, None] @ A[None]                           # [m,i,j] = Dp_m A_ij
        Y = A[:, :, None] @ Dpd[None, None]                         # [m,j,u] = A_mj Dp_u^+
        Z = B[:, :, None] @ Dqd[None, None]                         # [m,j,u] = B_mj Dq_u^+
        W = DpA[:, :, :, None] @ Dpd[None, None, None]              # [m,i,j,u] = Dp_m A_ij Dp_u^+
        X1 = DqB[:, None] @ Dqd[None, :, None, None]                # [m,u,i,j] = Dq_m B_ij Dq_u^+
        NN = (ein("muab,muijab->ijab", A, X1) + ein("mjuab,miuab->ijab", Y, DqB)
              + ein("miuab,mjuab->ijab", DpA, Z) + ein("mijuab,muab->ijab", W, B))
        noise += 2 * w * Pk @ _u4(0.25 * NN) @ Pk.conj().T @ Gk[t].conj().T
        O = _b4(Gq[t] @ Pq, n)
        DqO = Dq[:, None, None] @ O[None]
        Ck = _b4(Qk[t].conj().T, n)
        DkC = Dk[:, None, None] @ Ck[None]                          # [u,j,p] = Dk_u C_jp
        E1 = ein("mijab,muab->ijuab", DqO, A) + ein("mjab,miuab->ijuab", O, DpA)
        E2 = ein("mijab,mjuab->ijuab", DqO, Y) + ein("mjab,mijuab->ijuab", O, W)
        out = ein("ijuab,ujpbc->ipac", E1, DkC) + ein("ijuab,upbc->ipac", E2, Ck)
        damp += 4 * w * Pk @ _u4(0.25 * out)
    return noise, damp


def triad_ops(n, Dk, Pk, Gk, Dp, Qp, Dq, Pq, Gq, Qq, wt):
    """As triad_fast, but the damping is returned as operators: damp = sum_t Gam[t] R_k G_k(t)^dagger, so that the
    one-time equation is linear in R_k (Q_k = G_k R_k).  out = M Q_k^dagger with
    M[i, j] = sum_u E1[i, j, u] D^k_u + sum_j' E2[i, j', j], hence Gam[t] = w_t P_k M_t (fp50 checks it)."""
    Dp, Dq, Dk = np.array(Dp), np.array(Dq), np.array(Dk)
    Dpd = Dp.conj().transpose(0, 2, 1); Dqd = Dq.conj().transpose(0, 2, 1)
    ein = lambda s, *a: np.einsum(s, *a, optimize=True)
    noise = np.zeros((3 * n, 3 * n), complex)
    Gam = np.zeros((len(wt), 3 * n, 3 * n), complex)
    for t, w in enumerate(wt):
        A, B = _b4(Qp[t], n), _b4(Qq[t], n)
        DqB = Dq[:, None, None] @ B[None]
        DpA = Dp[:, None, None] @ A[None]
        Y = A[:, :, None] @ Dpd[None, None]
        Z = B[:, :, None] @ Dqd[None, None]
        W = DpA[:, :, :, None] @ Dpd[None, None, None]
        X1 = DqB[:, None] @ Dqd[None, :, None, None]
        NN = (ein("muab,muijab->ijab", A, X1) + ein("mjuab,miuab->ijab", Y, DqB)
              + ein("miuab,mjuab->ijab", DpA, Z) + ein("mijuab,muab->ijab", W, B))
        noise += 2 * w * Pk @ _u4(0.25 * NN) @ Pk.conj().T @ Gk[t].conj().T
        O = _b4(Gq[t] @ Pq, n)
        DqO = Dq[:, None, None] @ O[None]
        E1 = ein("mijab,muab->ijuab", DqO, A) + ein("mjab,miuab->ijuab", O, DpA)
        E2 = ein("mijab,mjuab->ijuab", DqO, Y) + ein("mjab,mijuab->ijuab", O, W)
        M = ein("ijuab,ubc->ijac", E1, Dk) + E2.sum(1)
        Gam[t] = w * Pk @ _u4(M)
    return noise, Gam
