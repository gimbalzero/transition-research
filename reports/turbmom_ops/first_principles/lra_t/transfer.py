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
