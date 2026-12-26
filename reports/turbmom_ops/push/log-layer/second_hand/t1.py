# T1: v - eta form, finite differences (order 8) on y = ln(1+e^z), Bartels-Stewart
import sys, numpy as np, scipy.linalg as sl
from scipy.linalg import lapack

C1 = np.array([1/280,-4/105,1/5,-4/5,0,4/5,-1/5,4/105,-1/280])
C2 = np.array([-1/560,8/315,-1/5,8/5,-205/72,8/5,-1/5,8/315,-1/560])

class Grid:
    def __init__(s, h, z0=-11.0, z1=36.0):
        N = int(round((z1-z0)/h))+1; z = z0+h*np.arange(N)
        ze = z0+h*np.arange(-4, N+4)
        yf = lambda z: np.logaddexp(0, z)
        sig = 1/(1+np.exp(-z)); y = yf(z); ye = yf(ze)
        D1 = np.zeros((N, N+8)); D2 = np.zeros((N, N+8))
        for i in range(N):
            D1[i, i:i+9] = C1/h; D2[i, i:i+9] = C2/h**2
        d1 = D1/sig[:, None]
        d2 = D2/sig[:, None]**2 - D1*((1-sig)/sig**2)[:, None]
        def ext(kind):
            E = np.zeros((N+8, N)); E[4:N+4] = np.eye(N)
            for m in range(1, 5):
                r = 4-m
                if kind == 'v': E[r, 0] = ye[r]/y[0]
                elif kind == 'lin': E[r, 0] = 1+m; E[r, 1] = -m
                else: E[r, 0] = 1
            return E
        I0 = np.zeros((N, N+8)); I0[:, 4:N+4] = np.eye(N)
        Ev, El, Ec = ext('v'), ext('lin'), ext('c')
        s.N, s.h, s.y, s.sig = N, h, y, sig
        s.Lap = (d2-I0) @ Ev
        s.Mq = (d2-I0) @ (ye[:, None]*El)
        s.Dv = d1 @ Ev
        s.Aeta = y[:, None]*(d2 @ Ec) + d1 @ Ec - np.diag(y)
        s.Lu, s.piv = sl.lu_factor(s.Lap)
        # noise
        w = y*np.exp(-y); dw = (1-y)*np.exp(-y)
        d = y[:, None]-y[None, :]; E = np.exp(-d*d/2)
        K = np.outer(w, w)*E
        Gg = E*(np.outer(dw, dw) + d*(np.outer(dw, w) - np.outer(w, dw)) + (1-d*d)*np.outer(w, w)) + K
        X = sl.lu_solve((s.Lu, s.piv), Gg)
        s.Qv = sl.lu_solve((s.Lu, s.piv), X.T).T
        s.K = K

def solve_t(g, e, t, check=False):
    c, sn = np.cos(t), np.sin(t)
    y = g.y; a = c*np.log(y)
    rhs = -1j*a[:, None]*g.Lap - 1j*c*np.diag(1/y**2) + e*(g.Mq @ g.Lap)
    Av = sl.lu_solve((g.Lu, g.piv), rhs)
    Ae = e*g.Aeta - 1j*np.diag(a)
    T, U = sl.schur(Av, output='complex')
    S, V = sl.schur(Ae.astype(complex), output='complex')
    UH = U.conj().T
    Y, sc, info = lapack.ztrsyl(T, T, np.asfortranarray(-(UH @ g.Qv @ U)), trana='N', tranb='C'); assert info == 0
    Rvv = U @ (Y/sc) @ UH
    M = sn/y
    Z, sc2, info = lapack.ztrsyl(S, T, np.asfortranarray(-(V.conj().T @ (M[:, None]*Rvv) @ U)), trana='N', tranb='C'); assert info == 0
    X = V @ (Z/sc2) @ UH
    Ruv = 1j*c*np.einsum('ij,ji->i', g.Dv, Rvv) - sn*np.diag(X)
    val = g.h*np.sum(g.sig/y*Ruv.real)
    if check:
        r1 = Av @ Rvv + Rvv @ Av.conj().T + g.Qv
        r2 = Ae @ X + X @ Av.conj().T + M[:, None]*Rvv
        res = (abs(r1).max()/abs(g.Qv).max(), abs(r2).max()/max(abs(M[:, None]*Rvv).max(), 1e-300))
        lam = max(np.diag(T).real.max(), np.diag(S).real.max())
        return val, res, lam, Ruv
    return val

def J(g, e, nt, out=None):
    x, w = np.polynomial.legendre.leggauss(nt)
    t = (x+1)*np.pi/4; w = w*np.pi/4
    res = np.zeros(2); lam = -1e99; tot = 0; mins = []
    for ti, wi in zip(t, w):
        v, r, l, Ruv = solve_t(g, e, ti, check=True)
        res = np.maximum(res, r); lam = max(lam, l); tot += wi*v; mins.append(v)
    if out is not None:
        out.update(res=res, lam=lam, integrand_sign=(min(mins), max(mins)))
    return -4*tot
