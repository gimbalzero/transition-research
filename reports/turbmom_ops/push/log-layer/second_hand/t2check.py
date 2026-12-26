import numpy as np, time
from t2 import *
g = YGrid(10, 1.0); print('Ny', g.y.size)
# 1) Green operators against closed form: H=exp(-2y)
for p in (1e-3, 0.3, 1.0, 7.0, 200.0):
    gr = Green(g, np.array([p])); H = np.exp(-2*g.y)[None, :]
    L, R, C = gr.LR(H+0j)
    ex_R = np.exp(-2*g.y)/(p+2); ex_C = 1/(p+2)
    ex_L = (np.exp(-2*g.y)-np.exp(-p*g.y))/(p-2) if p != 2 else 0
    print('green p', p, abs(L[0]-ex_L).max()/abs(ex_L).max(), abs(R[0]-ex_R).max(), abs(C[0]-ex_C))
# 2) projector identity: int H.(P N) with P N found from the pressure equation in closed form
p, th = 1.7, 0.9; px, pz = np.array([p*np.cos(th)]), np.array([p*np.sin(th)])
y = g.y
# N = grad(phi) + known solenoidal field: P N must return the solenoidal part
phi, dphi = np.exp(-1.3*y)*(1+y), np.exp(-1.3*y)*(1-1.3*(1+y))
V = y*np.exp(-y); dV = (1-y)*np.exp(-y); Wm = np.exp(-0.5*y)
cx, cz = np.cos(th), np.sin(th)
sol = np.stack([1j*dV/p*cx - Wm*cz, V+0j, 1j*dV/p*cz + Wm*cx])
N = sol + np.stack([1j*px[0]*phi, dphi, 1j*pz[0]*phi])
H = np.stack([np.exp(-y)*(1+2j), np.exp(-2*y)*y, np.exp(-y)*y*1j+np.exp(-3*y)])
al = project_dual(Green(g, np.array([p])), H[:, None, :]+0j, px, pz)[:, 0]
print('projector', np.sum(al*N*g.w), np.sum(H*sol*g.w))
# 3) detailed energy balance of the b used, one trio, fields of the three waves
T = Target(g, 0.9, [0.5])
def fld(wx, wz, m):
    r, dr, _, _ = waves(np.array([wx]), np.array([wz]), y); return r[m, :, 0], dr[m, :, 0]
def form(a, da, ka, u, v):   # <a, b[u,v]> = int u^T conj(S_a) v
    gr = np.stack([1j*ka[0]*a, da, 1j*ka[1]*a], axis=1)
    S = (gr+gr.transpose(1, 0, 2))/2
    return np.sum(np.einsum('iy,ijy,jy->y', u, S.conj(), v)*g.w)
k = (np.cos(.9), np.sin(.9)); pp = (0.7, -0.4); q = (k[0]-pp[0], k[1]-pp[1])
uk, duk = fld(*k, 0); up, dup = fld(*pp, 1); uq, duq = fld(*q, 3)
t = [form(uk, duk, k, up, uq), form(up, dup, pp, uk, uq.conj()), form(uq, duq, q, uk, up.conj())]
print('trio', t, sum(t).real)
# 4) timing and y convergence at single partners
g2 = YGrid(14, 0.6)
P = np.array([[0.3, 0.4], [-0.02, 0.01], [2.5, -1.0], [0.9, 0.25]])
for gg in (g, g2):
    T = Target(gg, 0.3, [0.5, 2.0])
    t0 = time.time(); G1, G2, G2B = node_terms(T, P[:, 0], P[:, 1]); t1 = time.time()
    h, hc = h_terms(T, P[:, 0], P[:, 1]); t2 = time.time()
    print('Ny', gg.y.size, 'time', t1-t0, t2-t1)
    if gg is g: ref = (G1, G2, h)
    else:
        for a, b in zip(ref, (G1, G2, h)):
            print(' diff per node', [float(abs(a[..., j]-b[..., j]).max()/abs(b[..., j]).max()) for j in range(4)])
P = np.tile(P, (6, 1)); t0 = time.time(); node_terms(T, P[:, 0], P[:, 1]); print('24 nodes', time.time()-t0)
for nr, nth in ((6, 6), (8, 8)):
    pts, w = partner_nodes(0.9, nr, nth); p = np.hypot(*pts.T); d = np.exp(-0.4*.5*(p+np.hypot(*(np.array(k)-pts).T))-.025*(p**2+np.hypot(*(np.array(k)-pts).T)**2))
    print(nr, nth, len(w), (d > 1e-11).sum())
