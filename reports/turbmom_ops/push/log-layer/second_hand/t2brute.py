# one partner pair, fields built explicitly and projected by a finite-difference pressure solve on a uniform grid
import numpy as np
from scipy.linalg import solve_banded
from t2 import *
tk, tau = 0.9, 0.5
k = np.array([np.cos(tk), np.sin(tk)]); p = np.array([0.9, 0.5]); q = k-p
def run(h, Y=70.0):
    y = h*np.arange(1, int(Y/h)+1)
    def fields(w):
        r, dr, lam, cut = waves(np.array([w[0]]), np.array([w[1]]), y)
        return r[:, :, 0], dr[:, :, 0], lam[:, 0], cut[0]
    rp, drp, lp, cp = fields(p); rq, drq, lq, cq = fields(q); rk, drk, _, _ = fields(k)
    D = lambda f: np.gradient(f, h, edge_order=2)
    integ = lambda f: h*(f.sum()-0.5*f[-1]) + 0.0
    def phase(w): n = np.hypot(*w); return np.exp(-1j*w[0]*tau*np.log(y)-0.4*n*tau-0.1*(n*tau)**2)
    def bfield(u, du, w_u, v, dv, w_v):          # -div sym(u v), analytic derivatives
        w = w_u+w_v
        N = []
        for i in range(3):
            conv = 1j*(u[i]*(w[0]*v[0]+w[1]*v[2]) + v[i]*(w[0]*u[0]+w[1]*u[2]))
            dY = du[i]*v[1]+u[i]*dv[1]+du[1]*v[i]+u[1]*dv[i]
            N.append(-0.5*(conv+dY))
        return np.array(N)
    def proj(N, w):
        n = np.hypot(*w); c, s = w/n
        Ns, Nv, Nr = c*N[0]+s*N[2], N[1], -s*N[0]+c*N[2]
        rhs = -1j*n*D(Ns) - n*n*Nv
        ab = np.zeros((3, len(y))); ab[0, 1:] = 1/h**2; ab[2, :-1] = 1/h**2; ab[1] = -2/h**2-n*n
        v = solve_banded((1, 1), ab, rhs)
        us = 1j*np.gradient(np.concatenate([[0], v]), h, edge_order=2)[1:]/n
        return np.array([c*us - s*Nr, v, s*us + c*Nr])
    def strain(a, da):
        g = np.array([1j*k[0]*a, da, 1j*k[1]*a]).transpose(1, 0, 2)
        return (g+g.transpose(1, 0, 2))/2
    def form(S, u, v): return integ(np.einsum('iy,ijy,jy->y', u, S.conj(), v))
    out = []
    gk = gfac(np.array(tk))
    for a, b in ((0, 0), (2, 1)):              # (f1,f1), (f3,f2)
        S = strain(rk[a], drk[a])
        beta = [integ(np.sum(rk[j].conj()*rk[b]*phase(k).conj(), axis=0)) for j in range(4)]
        x = sum(gk[j]*beta[j]*rk[j] for j in range(4)); dx = sum(gk[j]*beta[j]*drk[j] for j in range(4))
        c = phase(k).conj()*rk[b]
        G1 = G2 = 0
        for m in range(4):
            for n in range(4):
                A = form(S, phase(p)*rp[m], phase(q)*rq[n])
                Nmn = bfield(rp[m], drp[m], p, rq[n], drq[n], q)
                psiN = integ(np.sum(c.conj()*proj(Nmn, k), axis=0))      # <G^H b, b_k[r_m, r_n]>
                G1 += 2*lp[m]*lq[n]*cp*cq*A*np.conj(psiN)
            z = proj(bfield(x, dx, k, rq[m].conj(), drq[m].conj(), -q), p)
            G2 += 4*lq[m]*cq*form(S, phase(p)*z, phase(q)*rq[m])
        out.append((G1, G2))
    return out
for h in (2e-3, 5e-4):
    print(h, run(h))
g = YGrid(8, 1.3); T = Target(g, tk, [tau])
G1, G2, _ = node_terms(T, p[:1], p[1:])
print('node_terms', [(G1[0, i, j, 0], G2[0, i, j, 0]) for i, j in ((0, 0), (1, 2))])
