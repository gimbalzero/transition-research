"""fp40 (building-block test, seconds): the assembled triad transfer T of the channel closure, energy conservation on
random two-time fields.  Built independently here in the standard renormalised (DIA/LRA-type) form for a quadratic
system d psi_k/dt = sum over ordered (p, q), p + q = k, of M_k[psi_p, psi_q]:
   noise_k[i,i'] = 2 sum_(p,q) sum_tau w_tau V^k_iab Q_p(tau)_aa' Q_q(tau)_bb' conj(V^k_i''a'b') conj(G_k(tau))_i'i''
   damp_k[i,i']  = 4 sum_(p,q) sum_tau w_tau V^k_iab Q_p(tau)_ax G_q(tau)_bj V^q_jxy conj(Q_k(tau))_i'y
(psi_p(t) paired with psi_-p(s) inside the response of mode q; psi_k(s) paired with psi_k(t)*).  V is the bounded-
domain vertex M_k[a,b] = -(1/2) P_k[(a.D^(q)) b + (b.D^(p)) a] on a Chebyshev grid between two impermeable walls,
with the discrete Leray projector P_k.  Energy rate sum_k sum_i w_i (T_k + T_k^dagger)_ii must vanish for ANY Q, G
with the Hermitian symmetries (Q_-k = conj Q_k).  Fields are built from smooth functions (v = 0 at the walls).
Second test: the reply's damping (14)/(115), which carries Q_p(t,s) AND Q_-p(s,t) (i.e. Q_p W Q_p in place of Q_p),
checked for amplitude scaling and conservation."""
import itertools
import numpy as np

rng = np.random.default_rng(7)
Y = 6.0
NB = 4                      # smooth basis functions per field component


def cheb(n):
    xg = np.cos(np.pi * np.arange(n + 1) / n)
    cc = np.r_[2, np.ones(n - 1), 2] * (-1) ** np.arange(n + 1)
    X = np.tile(xg, (n + 1, 1)).T
    D = np.outer(cc, 1 / cc) / (X - X.T + np.eye(n + 1))
    return D - np.diag(D.sum(1)), xg


def ccweights(n):
    th = np.pi * np.arange(n + 1) / n
    w = np.zeros(n + 1)
    for j in range(n + 1):
        s = 0.0
        for m in range(1, n // 2 + 1):
            b = 1.0 if m == n // 2 and n % 2 == 0 else 2.0
            s += b * np.cos(2 * m * th[j]) / (4 * m * m - 1)
        w[j] = (1 - s) * (1 if j in (0, n) else 2) / n
    return w


def setup(n):
    D, xg = cheb(n)
    y = Y * (1 - xg) / 2
    D = -D * 2 / Y
    w = ccweights(n) * Y / 2
    return D, y, w


modes = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
kv = {m: (0.7 * m[0], 0.9 * m[1]) for m in modes}


def basis_fields(D, y, kx, kz):
    """3n x 2NB matrix: velocity fields of smooth v (sin) and eta (cos) basis functions."""
    n1 = y.size
    cols = []
    k2 = kx * kx + kz * kz
    for j in range(1, NB + 1):
        v = np.sin(j * np.pi * y / Y) * np.exp(-0.2 * y)
        dv = D @ v
        cols.append(np.r_[(1j * kx * dv) / k2, v, (1j * kz * dv) / k2])
    for j in range(NB):
        e = np.cos(j * np.pi * y / Y) * np.exp(-0.3 * y)
        cols.append(np.r_[(-1j * kz * e) / k2, np.zeros(n1), (1j * kx * e) / k2])
    return np.array(cols).T


def projector(D, kx, kz):
    n1 = D.shape[0]
    I = np.eye(n1)
    H = D @ D - (kx * kx + kz * kz) * I
    H[0], H[-1] = D[0], D[-1]
    Hi = np.linalg.inv(H)
    Z = np.zeros((n1, n1))
    div = np.hstack([1j * kx * I, D, 1j * kz * I])           # div f
    rhs = div.copy(); rhs[0] = 0; rhs[-1] = 0
    rhs[0, n1:2 * n1] = I[0]; rhs[-1, n1:2 * n1] = I[-1]        # D phi = f_v at the walls
    phi = Hi @ rhs                                             # phi = Hi * (div f with wall rows f_v)
    grad = np.vstack([1j * kx * phi, D @ phi, 1j * kz * phi])
    return np.eye(3 * n1) - grad


def vertex(D, Pk, wp, wq):
    """V[i, a, b] = M_k[e_a (mode p), e_b (mode q)]_i, symmetrised."""
    n1 = D.shape[0]
    N3 = 3 * n1
    # (a . D^(q)) b : a at p (component c, node y), b at q
    T = np.zeros((N3, N3, N3), complex)
    for comp in range(3):
        for c in range(3):
            if c == 0:
                op = 1j * wq[0] * np.eye(n1)
            elif c == 1:
                op = D
            else:
                op = 1j * wq[1] * np.eye(n1)
            # out (comp, y) = a_c(y) * (op @ b_comp)(y)
            for yy in range(n1):
                T[comp * n1 + yy, c * n1 + yy, comp * n1:(comp + 1) * n1] += op[yy]
    T2 = np.zeros_like(T)
    for comp in range(3):
        for c in range(3):
            op = 1j * wp[0] * np.eye(n1) if c == 0 else (D if c == 1 else 1j * wp[1] * np.eye(n1))
            for yy in range(n1):
                T2[comp * n1 + yy, comp * n1:(comp + 1) * n1, c * n1 + yy] += op[yy]
    V = -0.5 * (T + T2)
    return np.einsum("ij,jab->iab", Pk, V)


def run(n, scale=1.0, reply_damp=False, ntau=5):
    D, y, w = setup(n)
    W3 = np.tile(w, 3)
    F = {m: basis_fields(D, y, *kv[m]) for m in modes}
    P = {m: projector(D, *kv[m]) for m in modes}
    taus_w = rng.uniform(0.2, 1.0, ntau)
    Q, G = {}, {}
    for m in modes:
        if m in Q:
            continue
        mm = (-m[0], -m[1])
        Qs = [scale * F[m] @ (rng.normal(size=(2 * NB, 2 * NB)) + 1j * rng.normal(size=(2 * NB, 2 * NB))) @ F[m].conj().T
              for _ in range(ntau)]
        Gs = [F[m] @ (rng.normal(size=(2 * NB, 2 * NB)) + 1j * rng.normal(size=(2 * NB, 2 * NB))) @ F[m].conj().T * W3[None, :]
              for _ in range(ntau)]
        Q[m], G[m] = Qs, Gs
        Q[mm] = [q.conj() for q in Qs]; G[mm] = [g.conj() for g in Gs]
    Vc = {}
    def V(k, p, q):
        key = (k, p, q)
        if key not in Vc:
            Vc[key] = vertex(D, P[k], kv[p], kv[q])
        return Vc[key]
    total, mag = 0.0, 0.0
    noise_amp, damp_amp = 0.0, 0.0
    for k in modes:
        Tk = np.zeros((3 * (n + 1),) * 2, complex)
        for p in modes:
            q = (k[0] - p[0], k[1] - p[1])
            if q not in modes:
                continue
            mp = (-p[0], -p[1])
            Vk = V(k, p, q); Vq = V(q, mp, k)
            for t in range(ntau):
                wt = taus_w[t]
                Qp = Q[p][t]
                if reply_damp:
                    Qp_d = Qp @ np.diag(W3) @ Qp
                else:
                    Qp_d = Qp
                noise = 2 * wt * np.einsum("iab,ac,bd,jcd,lj->il", Vk, Qp, Q[q][t], Vk.conj(), G[k][t].conj(), optimize=True)
                damp = 4 * wt * np.einsum("iab,ax,bj,jxy,ly->il", Vk, Qp_d, G[q][t], Vq, Q[k][t].conj(), optimize=True)
                Tk += noise + damp
                noise_amp += np.abs(noise).sum(); damp_amp += np.abs(damp).sum()
        rate = np.real(np.sum(W3 * np.diag(Tk + Tk.conj().T)))
        total += rate
        mag += np.sum(W3 * np.abs(np.diag(Tk)))
    return total, mag, noise_amp, damp_amp


print("fp40: energy conservation of the assembled transfer, 8 wall-parallel modes, two impermeable walls")
for n in (16, 24, 32):
    tot, mag, _, _ = run(n)
    print(f"   n = {n:2d}: sum_k energy rate / scale = {tot / mag:.2e}")
print("   reply's damping (Q_p(t,s) and Q_-p(s,t) both present):")
for n in (24,):
    tot, mag, na, da = run(n, reply_damp=True)
    tot2, mag2, na2, da2 = run(n, scale=2.0, reply_damp=True)
    print(f"   n = {n}: energy rate / scale = {tot / mag:.2e};  doubling Q multiplies noise by {na2 / na:.2f} and damping by {da2 / da:.2f}")
tot, mag, na, da = run(24)
tot2, mag2, na2, da2 = run(24, scale=2.0)
print(f"   standard form, doubling Q multiplies noise by {na2 / na:.2f} and damping by {da2 / da:.2f}")
