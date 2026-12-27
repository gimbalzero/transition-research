# T3h: the fading alone.  usage: t3h.py name N yn yfac u0 nth nr nl nout   -> t3h_<name>.npz
# Test fields exact on the height grid; the partner state q r q compressed into N basis functions per component.
import sys, os, time, numpy as np, scipy.linalg as sl
from multiprocessing import Pool
from t3_base import Basis, State, qfun, NU
from t2 import YGrid, Green, profiles
from t3_h import partner_nodes

TS = [0.1, 0.8, 1.5]
W = {}


def test_exact(y, t):
    """f1, f2, f3 (T2s at angle t), f5 and their y-derivatives: [4, 3, len]."""
    V, dV, ddV, Wf, dW = profiles(y)
    fac = np.array([np.sin(t), np.sin(2*t), 1.0, np.sin(2*t)])[:, None]
    Wf, dW = Wf*fac, dW*fac
    e = np.exp(-y)
    f = [[1j*dV[j], V[j]+0j, Wf[j]+0j] for j in range(3)] + [[1j*(2*y-y*y)*e, y*y*e+0j, y*e+0j]]
    d = [[1j*ddV[j], dV[j]+0j, dW[j]+0j] for j in range(3)] + [[1j*(2-4*y+y*y)*e, (2*y-y*y)*e+0j, (1-y)*e+0j]]
    return np.array(f), np.array(d)


def init(N, yn, yf, u0):
    B = Basis(N, 16 if N <= 64 else 20, 0.5 if N <= 64 else 0.35); S = State(B)   # fine x grid: the default loses orthonormality above N=32
    g = YGrid(yn, yf, u0=u0, u1=8.0)
    lam, V = np.linalg.eigh(S.R5c)
    keep = lam > 1e-11*lam[-1]
    L5 = V[:, keep]*np.sqrt(lam[keep])
    # q f_j(theta) compressed: V-part and W-part kept apart so that any theta is a combination
    x = B.g.y; q = qfun(x)[0]
    Vp, dV, _, Wp, _ = profiles(x)
    cv = np.stack([(S.E[0].conj()*(B.g.w*q))@(1j*dV[j]) + (S.E[1].conj()*(B.g.w*q))@Vp[j] for j in range(4)], 1)
    cw = np.stack([(S.E[2].conj()*(B.g.w*q))@Wp[j] for j in range(4)], 1)
    W.update(B=B, g=g, L5=L5, cv=cv, cw=cw)


def modes(theta):
    s, s2 = np.sin(theta), np.sin(2*theta)
    fac = np.array([s, s2, 1.0, s2])
    g = np.array([1, 0.5+0.3*np.cos(theta)**2, 0.4+0.4*s**2, 0.3])
    C = (W['cv'] + W['cw']*fac)*np.sqrt(g)
    return np.concatenate([C, W['L5']], 1)


def chunk(args):
    t, P, wts = args
    B, g = W['B'], W['g']
    y, N = g.y, B.N
    a, da = test_exact(y, t)
    ab, dab = a.conj(), da.conj()                        # [4, 3(X,Y,Z), Ny]
    acc = np.zeros((3, 4))                               # (i) H, (ii) tau=0.5, (ii) tau=2
    for (px, pz), wp in zip(P, wts):
        p = np.hypot(px, pz)
        q = np.hypot(1-px, pz)
        c, sn = px/p, pz/p
        v, dv, ddv, e, de = B.fields(p*y)
        z = np.zeros_like(v)
        rX = np.concatenate([c*1j*dv, -sn*e]); drX = p*np.concatenate([c*1j*ddv, -sn*de])
        rv = np.concatenate([v, z]); drv = p*np.concatenate([dv, z])
        m = modes(t+np.arctan2(pz, px))
        al = [px*ab[:, 0]+pz*ab[:, 2], -1j*ab[:, 1], 1j*(px*dab[:, 0]+pz*dab[:, 2]), dab[:, 1]]    # [4, Ny]
        sig = 0
        for k, base in enumerate((rX, drX, rv, drv)):
            sig = sig + al[k].T[:, :, None]*(base.T @ m)[:, None, :]          # [Ny, 4, nj]
        nj = m.shape[1]
        green = Green(g, np.array([q]))
        L, R, C = green.LR(sig.reshape(len(y), 4*nj).T.conj()[:, None, :])
        u = (L[:, 0]+R[:, 0]+C[:, 0:1]*green.ey[0][None, :])/(2*q)            # [4*nj, Ny]
        val = np.einsum('yaj,ajy,y->a', sig, u.reshape(4, nj, len(y)), g.w, optimize=True)
        w = np.array([1.0, (1-np.exp(-0.3*p))/(0.6*p), (1-np.exp(-1.2*p))/(0.6*p)])
        acc += (2*wp/p**2)*w[:, None]*val.real[None, :]
    return acc


def J_part(N):
    """<f_a, J f_a> with A = exp(-N_visc r/2), exact in the eigenbasis of the compressed viscous operator."""
    B = W['B']; S = State(B)
    lam, V = np.linalg.eigh((S.Nv+S.Nv.conj().T)/2)
    out = np.zeros((3, 2, 4))
    x = B.g.y
    for i, t in enumerate(TS):
        f, _ = test_exact(x, t)
        b = np.stack([sum((S.E[k].conj()*B.g.w)@f[j, k] for k in range(3)) for j in range(4)], 1)
        m = modes(t); M = V.conj().T @ (m @ m.conj().T) @ V
        bb = V.conj().T @ b
        rate = (lam[:, None]+lam[None, :])/2
        for j, tau in enumerate((0.5, 2.0)):
            J = M*(-np.expm1(-rate*tau)/rate)
            out[i, j] = np.einsum('ia,ij,ja->a', bb.conj(), J, bb).real
    return out


if __name__ == '__main__':
    name = sys.argv[1]
    N, yn = int(sys.argv[2]), int(sys.argv[3]); yf, u0 = float(sys.argv[4]), float(sys.argv[5])
    nth, nr, nl, nout = map(int, sys.argv[6:10])
    init(N, yn, yf, u0)
    out = dict(J=J_part(N))
    print('J done', flush=True)
    P, wts = partner_nodes(nth, nr, nl, nout=nout)
    with Pool(2, initializer=init, initargs=(N, yn, yf, u0)) as pool:
        for i, t in enumerate(TS):
            t0 = time.time()
            out[f'h{i}'] = sum(pool.map(chunk, [(t, P[k::16], wts[k::16]) for k in range(16)], chunksize=1))
            np.savez(f't3h_{name}.npz', **out)
            print(name, t, 'partners', len(wts), 'Ny', W['g'].y.size, 'modes', modes(t).shape[1], 'pmax %.0f' % np.hypot(*P.T).max(), 'sec', time.time()-t0, flush=True)
