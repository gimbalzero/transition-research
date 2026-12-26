"""Second code for the exchange of form 1c (page second_code.md). Galerkin in an orthonormal
(clamped v, Dirichlet eta) Legendre basis; pressure inverse by a Neumann Galerkin solve; all exchange
terms as explicit triple-product tensors. reading: 'derived' = g_{k-p} with Q_p, 'page' = g_{k+p} with Q_p."""
import numpy as np, scipy.linalg as sl
from numpy.polynomial import Legendre as Lg
NU, AMP = 0.05, 2.0
WAVES = [(m, n) for m in (-1, 0, 1) for n in (-1, 0, 1) if (m, n) != (0, 0)]
W8 = {w: i for i, w in enumerate(WAVES)}
def wv(w): return 2.0*w[0], 4.0*w[1]
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def neg(a): return (-a[0], -a[1])
def sub(a, b): return add(a, neg(b))
U = lambda y: 5*(1-y**4)
dU = lambda y: -20*y**3

def fields(w, y, Nv, Ne):
    """velocity val[3,M,n] and d/dy of the raw basis: first 8 columns span the range of R."""
    kx, kz = wv(w); K2 = kx*kx+kz*kz
    def V(j):
        p = Lg.basis(j)*Lg.cast(np.polynomial.Polynomial([1, 0, -2, 0, 1]))
        p0, p1, p2 = p(y), p.deriv()(y), p.deriv(2)(y)
        return (np.array([1j*kx*p1/K2, p0+0j, 1j*kz*p1/K2]),
                np.array([1j*kx*p2/K2, p1+0j, 1j*kz*p2/K2]))
    def E(j):
        p = Lg.basis(j)*Lg.cast(np.polynomial.Polynomial([1, 0, -1]))
        p0, p1 = p(y), p.deriv()(y)
        z = 0*p0
        return (np.array([-1j*kz*p0/K2, z, 1j*kx*p0/K2]), np.array([-1j*kz*p1/K2, z, 1j*kx*p1/K2]))
    cols = [V(j) for j in range(4)]+[E(j) for j in range(4)]+[V(j) for j in range(4, Nv)]+[E(j) for j in range(4, Ne)]
    return np.stack([c[0] for c in cols], -1), np.stack([c[1] for c in cols], -1)

def free_fields(w, y, N):
    """orthonormal-to-be basis of the L2 closure (div u = 0, v=0 at the walls, tangential velocity free)"""
    kx, kz = wv(w); K2 = kx*kx+kz*kz
    cols = []
    for j in range(N):
        p = Lg.basis(j)*Lg.cast(np.polynomial.Polynomial([1, 0, -1]))
        p0, p1 = p(y), p.deriv()(y)
        cols.append(np.array([1j*kx*p1/K2, p0+0j, 1j*kz*p1/K2]))
    for j in range(N+1):
        p0 = Lg.basis(j)(y)
        cols.append(np.array([-1j*kz*p0/K2, 0*p0, 1j*kx*p0/K2]))
    return np.stack(cols, -1)

class Case:
    def __init__(s, N, reading, Ngl=None, Npr=None, with_gamma=True, amp=AMP, Umul=1.0):
        s.N, s.n, s.reading = N, 2*N, reading
        Npr = Npr or 2*N+20
        Ngl = Ngl or Npr+8
        s.Npr = Npr
        s.y, s.w = np.polynomial.legendre.leggauss(Ngl)
        y, w = s.y, s.w
        s.val, s.der, s.T = [], [], []
        for k in WAVES:
            v, d = fields(k, y, N, N)
            T = np.eye(s.n)
            for it in range(2):
                A = v @ T
                G = np.einsum('iya,y,iyb->ab', A.conj(), w, A)
                L = np.linalg.cholesky(G)
                T = T @ np.linalg.inv(L).conj().T
            s.val.append(v@T); s.der.append(d@T); s.T.append(T)
        s.V, s.L, s.W = [], [], []
        for i, k in enumerate(WAVES):
            kx, kz = wv(k); K2 = kx*kx+kz*kz
            v, d = s.val[i], s.der[i]
            V = NU*(np.einsum('iya,y,iyb->ab', d.conj(), w, d)+K2*np.einsum('iya,y,iyb->ab', v.conj(), w, v))
            Lo = -1j*kx*np.einsum('iya,y,iyb->ab', v.conj(), w*U(y), v)*Umul \
                 - np.einsum('ya,y,yb->ab', v[0].conj(), w*dU(y), v[1])*Umul - V
            s.V.append(V); s.L.append(Lo)
            W = 0
            for j in range(4):
                p = y**j*(1-y*y)**2; dp = np.polynomial.Polynomial([0]*j+[1])*np.polynomial.Polynomial([1,0,-2,0,1])
                p1 = dp.deriv()(y)
                e = y**j*(1-y*y)
                f = np.array([1j*kx*p1, K2*p, 1j*kz*p1])/K2
                g = np.array([-1j*kz*e, 0*e, 1j*kx*e])/np.sqrt(K2)
                for h in (f, g):
                    c = np.einsum('iya,y,iy->a', v.conj(), w, h)
                    assert np.abs(v@c-h).max() < 1e-9
                    assert np.abs(c[8:]).max() < 1e-9
                    W = W+amp*3.0**-j*np.outer(c[:8], c[:8].conj())/(1+K2/8)
            s.W.append(W)
        # pressure basis: Legendre degree 0..Npr ; values and 2 derivatives
        P = [Lg.basis(r) for r in range(s.Npr+1)]
        s.ps = [np.array([p(y) for p in P]).T, np.array([p.deriv()(y) for p in P]).T,
                np.array([p.deriv(2)(y) for p in P]).T]
        s.fv, s.fT = [], []
        for k in WAVES:
            v = free_fields(k, y, N)
            T = np.eye(v.shape[-1])
            for it in range(2):
                A = v @ T
                L = np.linalg.cholesky(np.einsum('iya,y,iyb->ab', A.conj(), w, A))
                T = T @ np.linalg.inv(L).conj().T
            s.fv.append(v@T); s.fT.append(T)
        s.Zc = {}
        if with_gamma: s.gammas()

    def Z(s, k, p):
        """Z[m,c,r] = int s_{m c} psi_r, partner x=basis c of wave p, test a=basis m of wave k."""
        if (k, p) not in s.Zc:
            q = add(k, p) if s.reading == 'page' else sub(k, p)
            qx, qz = wv(q); q2 = qx*qx+qz*qz
            a, x = s.val[W8[k]], s.val[W8[p]]
            aq = (qx*a[0]+qz*a[2]).conj()   # q . a*
            ay = a[1].conj()
            xq = qx*x[0]+qz*x[2]; xy = x[1]
            P0, P1, P2 = s.ps
            r0 = 1 if q2 == 0 else 0
            K = np.einsum('yr,y,yt->rt', P1[:, r0:], s.w, P1[:, r0:]) + q2*np.einsum('yr,y,yt->rt', P0[:, r0:], s.w, P0[:, r0:])
            Li = np.linalg.inv(np.linalg.cholesky(K))
            s0, s1, s2 = (P[:, r0:] @ Li.T for P in s.ps)
            w = s.w
            prod = lambda A, B: (A.T[:, None, :]*B.T[None, :, :])   # (m,c,y)
            Z = -prod(aq, xq) @ (w[:, None]*s0) + 1j*(prod(ay, xq)+prod(aq, xy)) @ (w[:, None]*s1) + prod(ay, xy) @ (w[:, None]*s2)
            if r0: Z = np.concatenate([Z, np.zeros(Z.shape[:2]+(1,))], -1)
            s.Zc[(k, p)] = np.ascontiguousarray(Z.transpose(0, 2, 1))  # (m,r,c)
        return s.Zc[(k, p)]

    def h(s, Q, waves=None):
        """h_k in the basis of wave k, from the list of Q_p."""
        fac = []
        for q in Q:
            e, v = np.linalg.eigh(q)
            keep = e > 1e-14*max(e[-1], 1e-300)
            fac.append(v[:, keep]*np.sqrt(e[keep]))
        out = []
        for k in (waves or WAVES):
            H = 0
            for j, p in enumerate(WAVES):
                Z = s.Z(k, p)
                Yk = (Z @ fac[j]).reshape(s.n, -1)
                H = H + 2*(Yk @ Yk.conj().T)
            out.append(H)
        return out

    def B_(s, k, p, q):
        """symmetrised (a.grad)b + (b.grad)a, a in range of wave p, b in range of wave q: (3,y,a,b)"""
        def adv(a, b, db, qb):
            bx, bz = wv(qb)
            return (1j*bx*a[0][None, :, :, None]*b[:, :, None, :] + a[1][None, :, :, None]*db[:, :, None, :]
                    + 1j*bz*a[2][None, :, :, None]*b[:, :, None, :])
        i, j = W8[p], W8[q]
        a, da, b, db = (s.val[i][..., :8], s.der[i][..., :8], s.val[j][..., :8], s.der[j][..., :8])
        return adv(a, b, db, q) + adv(b, a, da, p).swapaxes(2, 3)

    def gammas(s):
        s.Gm = {}
        s.Go = {}
        for p in WAVES:
            for q in WAVES:
                k = add(p, q)
                if k in W8:
                    s.Gm[(k, p, q)] = np.einsum('iyl,y,iyab->lab', s.val[W8[k]].conj(), s.w, s.B_(k, p, q), optimize=True)
                    s.Go[(k, p, q)] = np.einsum('iyl,y,iyab->lab', s.fv[W8[k]].conj(), s.w, s.B_(k, p, q), optimize=True)

    def exchange(s, G, free=False):
        """(F_k + S_k R_k) G_k^H for all k, rows: full basis, columns: range basis."""
        C = [G[i]@s.W[i] for i in range(8)]
        out = []
        for ik, k in enumerate(WAVES):
            F = 0; S = 0
            nr = s.fv[ik].shape[-1] if free else s.n
            for ip, p in enumerate(WAVES):
                q = sub(k, p)
                if q not in W8: continue
                iq = W8[q]
                g0 = s.Gm[(k, p, q)]
                g1 = s.Go[(k, p, q)] if free else g0
                if ip < iq:   # F over unordered pairs
                    t = np.tensordot(g1, C[ip], (1, 0))          # l b a'
                    t = np.tensordot(t, C[iq], (1, 0))           # l a' b'
                    F = F + t.reshape(nr, 64) @ g0[:8].reshape(8, 64).conj().T
                g2 = s.Gm[(p, k, neg(q))]                        # m c b
                M1 = np.tensordot(G[ip], g2[:8], (1, 0))         # n c b
                M2 = np.tensordot(M1, C[iq], (2, 1))             # n c a
                S = S + g1.reshape(nr, 64) @ M2.transpose(0, 2, 1).reshape(64, 8)
            out.append((F + S @ s.W[ik]) @ G[ik].conj().T)
        return out

# ---------------- step M
def hb():
    E = []
    for i in range(8):
        e = np.zeros((8, 8), complex); e[i, i] = 1; E.append(e)
    for i in range(8):
        for j in range(i+1, 8):
            e = np.zeros((8, 8), complex); e[i, j] = e[j, i] = 2**-.5; E.append(e)
            e = np.zeros((8, 8), complex); e[i, j] = 1j*2**-.5; e[j, i] = -1j*2**-.5; E.append(e)
    return np.array(E)
EB = hb()
EBf = EB.reshape(64, 64)          # rows: basis elements
herm = lambda A: (A+A.conj().T)/2

def solveM(S, R):
    """min tr(SM)+tr(R M^-1), 0<M<=1: primal-dual Newton. returns M, Lambda."""
    I = np.eye(8)
    sc = np.linalg.norm(R, 2)
    S, R = S/sc, R/sc
    if np.linalg.eigvalsh(herm(R-S))[0] > -1e-15: return I, 0*I
    M = 0.9*I+0j; Lam = 0.1*I+0j
    for it in range(80):
        Mi = herm(np.linalg.inv(M)); P = herm(Mi@R@Mi); Zm = I-M
        rs = S+Lam-P
        mu = np.trace(Lam@Zm).real/8
        if mu < 2e-15 and np.abs(rs).max() < 1e-10: break
        sig = 0.15
        tau = sig*max(mu, 5e-15)
        # operators on the 64 real coordinates
        def op(fun):
            out = fun(EB)
            return (EBf.conj() @ out.reshape(64, 64).T).real
        Hs = op(lambda E: Mi@E@P + P@E@Mi)
        Cl = op(lambda E: (E@Zm + Zm@E)/2)
        Cm = op(lambda E: (Lam@E + E@Lam)/2)
        co = lambda A: (EBf.conj()@A.reshape(64)).real
        rc = tau*I - herm(Lam@Zm)
        # Hs dM + dLam = -rs ; Cl dLam - Cm dM = rc
        dM = np.linalg.solve(Cl@Hs + Cm, -co(rc) - Cl@co(rs))
        dL = -co(rs) - Hs@dM
        dM = np.tensordot(dM, EB, 1); dL = np.tensordot(dL, EB, 1)
        def amax(X, dX):
            Li = np.linalg.inv(np.linalg.cholesky(X))
            e = np.linalg.eigvalsh(herm(Li@dX@Li.conj().T))[0]
            return 1.0 if e >= 0 else min(1.0, -0.95/e)
        a = min(amax(M, dM), amax(Zm, -dM)); b = amax(Lam, dL)
        a = b = min(a, b)
        M = herm(M+a*dM); Lam = herm(Lam+b*dL)
    else:
        raise RuntimeError('M not converged %g %g' % (mu, np.abs(rs).max()))
    return M, Lam*sc

def certificate(M, S, R):
    I = np.eye(8); sc = np.linalg.norm(R, 2)
    D = herm(R-M@S@M)
    return (np.linalg.eigvalsh(D)[0]/sc, np.trace(D@(np.linalg.inv(M)-I)).real/sc,
            np.linalg.eigvalsh(herm(M))[0], np.linalg.eigvalsh(herm(M))[-1]-1)
