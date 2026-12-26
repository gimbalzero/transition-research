# T3: one basis in x for every wave (rational Jacobi, energy-orthonormal), matrices, made-up state, test fields
import numpy as np
from scipy.special import eval_jacobi
from t2 import YGrid, Green, profiles

LM = 3.0; QC = 0.03; NU = 0.05


class Basis:
    def __init__(s, N, gn=10, gf=1.0):
        s.N, s.nb = N, 2*N
        g = YGrid(gn, gf, u0=-18.0, u1=9.0); s.g = g
        v, dv, ddv, e, de = s.raw(g.y)
        sw = np.sqrt(g.w)
        _, Rv = np.linalg.qr(np.concatenate([dv*sw, v*sw], 1).T)
        _, Re = np.linalg.qr((e*sw).T)
        s.Tv, s.Te = np.linalg.inv(Rv), np.linalg.inv(Re)

    def raw(s, x):
        N = s.N
        xi = x/(x+LM); om = LM/(x+LM); z = 2*xi-1
        xx, xxx = om**2/LM, -2*om**3/LM**2
        n = np.arange(N)[:, None]
        def jac(a, b):
            P = eval_jacobi(n, a, b, z[None, :])
            d1 = np.where(n >= 1, (n+a+b+1)*eval_jacobi(np.maximum(n-1, 0), a+1, b+1, z[None, :]), 0.0)
            d2 = np.where(n >= 2, (n+a+b+1)*(n+a+b+2)*eval_jacobi(np.maximum(n-2, 0), a+2, b+2, z[None, :]), 0.0)
            return P, d1, d2
        P, d1, d2 = jac(2, 2)
        f0, f1, f2 = xi*om**2, om**2-2*xi*om, -4*om+2*xi
        v = f0*P; vx = f1*P+f0*d1; vxx = f2*P+2*f1*d1+f0*d2
        P, d1, _ = jac(2, 0)
        e = om**2*P; ex = -2*om*P+om**2*d1
        return v, vx*xx, vxx*xx**2+vx*xxx, e, ex*xx

    def fields(s, x):
        """v, v', v'' of the v-type functions and eta, eta' of the eta-type ones, [N, len(x)]."""
        v, dv, ddv, e, de = s.raw(x)
        return s.Tv.T@v, s.Tv.T@dv, s.Tv.T@ddv, s.Te.T@e, s.Te.T@de

    def vec(s, x):
        """components (X=along k, Y, Z) [3, nb, len] and their derivatives."""
        v, dv, ddv, e, de = s.fields(x)
        N, Ny = s.N, len(x)
        E = np.zeros((3, 2*N, Ny), complex); D = np.zeros_like(E)
        E[0, :N] = 1j*dv; E[1, :N] = v; E[2, N:] = e
        D[0, :N] = 1j*ddv; D[1, :N] = dv; D[2, N:] = de
        return E, D


def qfun(x):
    q = x*x/(x*x+QC*QC)
    return q, 2*x*QC*QC/(x*x+QC*QC)**2


def test_profiles(x, t):
    """f1, f2, f3 of T2s at angle t and f5: comps [4, 3, len] (index 3 = f5)."""
    V, dV, ddV, W, dW = profiles(x)
    fac = np.array([np.sin(t), np.sin(2*t), 1.0, np.sin(2*t)])[:, None]
    W = W*fac
    f = np.stack([1j*dV, V+0j, W], 1)
    V5, dV5, W5 = x*x*np.exp(-x), (2*x-x*x)*np.exp(-x), x*np.exp(-x)
    f5 = np.stack([1j*dV5, V5+0j, W5+0j])
    return np.concatenate([f[:3], f5[None]], 0), f


class State:
    """matrices in the orthonormal basis."""
    def __init__(s, B):
        s.B = B; g = B.g; x, w = g.y, g.w
        E, D = B.vec(x); s.E = E
        grad = np.zeros((3, 3, B.nb, len(x)), complex)
        grad[:, 0] = 1j*E; grad[:, 1] = D
        S = (grad+grad.transpose(1, 0, 2, 3))/2
        Sf = S.reshape(9, B.nb, len(x))
        s.Nv = 2*NU*sum((Sf[k].conj()*(w*x))@Sf[k].T for k in range(9))
        s.adv = sum((E[k].conj()*(w*np.log(x)))@E[k].T for k in range(3))
        s.lx = (E[0].conj()*(w/x))@E[1].T
        s.lz = (E[2].conj()*(w/x))@E[1].T
        # random part of the state: <V V*>, <W W*> Matern kernels with envelopes
        v, dv, ddv, e, de = B.fields(x)
        gr = Green(g, np.array([1.0]))
        a, b = x*np.exp(-x/3), np.exp(-x/3)
        def conv(H, five):
            L1, R1, _ = gr.LR(H[:, None, :]+0j)
            L2 = gr.LR(L1)[0]; R2 = gr.LR(R1)[1]
            out = L1+L2+R1+R2
            if five:
                out = out + (2/3)*(gr.LR(L2)[0]+gr.LR(R2)[1])
            return out[:, 0, :].real
        def r5(cut):
            q, dq = qfun(x) if cut else (1.0, 0.0)
            al = (q*v - dq*dv - q*ddv)*a
            be = q*e*b
            M = np.zeros((B.nb, B.nb))
            M[:B.N, :B.N] = 0.3*(al*w)@conv(al, True).T
            M[B.N:, B.N:] = 0.3*(be*w)@conv(be, False).T
            return (M+M.T)/2
        s.R5, s.R5c = r5(False), r5(True)

    def L(s, t):
        c, sn = np.cos(t), np.sin(t)
        lift = np.zeros_like(s.lx); lift += c*s.lx - sn*s.lz
        return -1j*c*s.adv - lift - s.Nv

    def R(s, t, cut, strength=1.0):
        g = s.B.g
        _, f = test_profiles(g.y, t)
        q = qfun(g.y)[0] if cut else 1.0
        C = np.stack([sum((s.E[k].conj()*(g.w*q))@f[j, k] for k in range(3)) for j in range(4)], 1)
        gj = np.array([1, 0.5+0.3*np.cos(t)**2, 0.4+0.4*np.sin(t)**2, 0.3])
        M = (C*gj)@C.conj().T + (s.R5c if cut else s.R5)
        return strength*(M+M.conj().T)/2

    def test(s, t):
        g = s.B.g
        f, _ = test_profiles(g.y, t)
        b = np.stack([sum((s.E[k].conj()*g.w)@f[j, k] for k in range(3)) for j in range(4)], 1)
        nrm = np.array([np.sum(g.w*np.sum(abs(f[j])**2, 0)) for j in range(4)])
        miss = 1 - np.sum(abs(b)**2, 0)/nrm
        return b, miss
