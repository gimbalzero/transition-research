import numpy as np, time
from core import *
rng = np.random.default_rng(1)
N = 10
for reading in ('derived', 'page'):
    c = Case(N, reading)
    # conj symmetry of bases and operators
    print('conj basis', max(np.abs(c.val[W8[neg(k)]]-c.val[W8[k]].conj()).max() for k in WAVES),
          'conj L', max(np.abs(c.L[W8[neg(k)]]-c.L[W8[k]].conj()).max() for k in WAVES))
    print('cond R', [float('%.2g' % np.linalg.cond(w)) for w in c.W][:4])
    Xs = {}
    for k in WAVES:
        if neg(k) in Xs: Xs[k] = Xs[neg(k)].conj()
        else: Xs[k] = rng.standard_normal((c.n, 5))+1j*rng.standard_normal((c.n, 5))
    Q = [Xs[k]@Xs[k].conj().T*0.01 for k in WAVES]
    H = c.h(Q)
    print(reading, 'h herm/min eig', max(np.abs(h-h.conj().T).max() for h in H), min(np.linalg.eigvalsh(h)[0] for h in H),
          'h conj sym', max(np.abs(H[W8[neg(k)]]-H[W8[k]].conj()).max()/np.abs(H[W8[k]]).max() for k in WAVES))
    # h against closed-form Neumann Green function, brute quadrature split at the kink
    xg, wg = np.polynomial.legendre.leggauss(48)
    ys, ws = xg, wg
    yp = np.concatenate([((lo+hi)/2+(hi-lo)/2*xg for lo, hi in [(-1, y), (y, 1)]).__next__() for y in []]) if False else None
    yp = np.array([np.concatenate([(y-1)/2+(y+1)/2*xg, (1+y)/2+(1-y)/2*xg]) for y in ys])
    wp = np.array([np.concatenate([(y+1)/2*wg, (1-y)/2*wg]) for y in ys])
    allpts = np.concatenate([ys, yp.ravel()])
    cache = {}
    def F(w):
        if w not in cache:
            cache[w] = [fields(w, allpts+d, N, N) for d in (0, 1e-4, -1e-4)]
        return cache[w]
    for k, a_i, b_i in (((1, 1), 0, 3), ((1, 0), 2, 2), ((0, 1), 1, 6)):
        tot = 0
        for p in WAVES:
            q = add(k, p) if reading == 'page' else sub(k, p)
            qx, qz = wv(q); qq = np.hypot(qx, qz)
            e, v = np.linalg.eigh(Q[W8[p]]); v = v[:, -5:]*np.sqrt(e[-5:])
            def s_of(m):
                parts = []
                for (va, _), (vx, _) in zip(F(k), F(p)):
                    a = va@c.T[W8[k]][:, m]; x = np.moveaxis(vx@(c.T[W8[p]]@v), -1, 0)  # (r,3,y)
                    aq = (qx*a[0]+qz*a[2]).conj(); xq = qx*x[:, 0]+qz*x[:, 2]
                    parts.append((-aq*xq, a[1].conj()*xq+aq*x[:, 1], a[1].conj()*x[:, 1]))
                p0, pp, pm = parts; h = 1e-4
                return p0[0]-1j*(pp[1]-pm[1])/(2*h)+(pp[2]-2*p0[2]+pm[2])/h**2
            sa = s_of(a_i)[:, :len(ys)]
            sb = s_of(b_i)[:, len(ys):].reshape(-1, len(ys), 96).conj()
            Y = ys[:, None]
            if qq == 0:
                g = (yp**2+Y**2)/4-np.abs(Y-yp)/2+1/6
            else:
                g = np.cosh(qq*(np.minimum(Y, yp)+1))*np.cosh(qq*(1-np.maximum(Y, yp)))/(qq*np.sinh(2*qq))
            tot += 2*np.einsum('ry,y,ryz,yz->', sa, ws, sb, wp*g)
        print('  h brute', k, a_i, b_i, tot, H[W8[k]][a_i, b_i])
    # triple products against physical space
    co = {}
    for k in WAVES:
        if neg(k) in co: co[k] = co[neg(k)].conj()
        else: co[k] = rng.standard_normal(8)+1j*rng.standard_normal(8)
    xs = np.arange(16)*np.pi/16; zs = np.arange(16)*(np.pi/2)/16
    u = np.zeros((3, len(c.y), 16, 16), complex); du = np.zeros((3, 3, len(c.y), 16, 16), complex)
    for k in WAVES:
        kx, kz = wv(k); ph = np.exp(1j*(kx*xs[:, None]+kz*zs[None, :]))
        f = c.val[W8[k]][..., :8]@co[k]; fd = c.der[W8[k]][..., :8]@co[k]
        u += f[:, :, None, None]*ph
        du[0] += 1j*kx*f[:, :, None, None]*ph; du[1] += fd[:, :, None, None]*ph; du[2] += 1j*kz*f[:, :, None, None]*ph
    adv = np.einsum('jyxz,jiyxz->iyxz', u, du)
    for k in [(1, 0), (0, 1), (1, 1), (1, -1)]:
        kx, kz = wv(k); ph = np.exp(-1j*(kx*xs[:, None]+kz*zs[None, :]))
        nk = (adv*ph).mean((2, 3))
        direct = -np.einsum('iyl,y,iy->l', c.val[W8[k]].conj(), c.w, nk)
        tens = 0
        for p in WAVES:
            q = sub(k, p)
            if q in W8: tens = tens - 0.5*np.einsum('lab,a,b->l', c.Gm[(k, p, q)], co[p], co[q])
        print('  triple', k, np.abs(direct-tens).max()/np.abs(direct).max())
    # energy identity with arbitrary G (reality respected)
    G = {}
    for k in WAVES:
        if neg(k) in G: G[k] = G[neg(k)].conj()
        else: G[k] = (rng.standard_normal((8, 8))+1j*rng.standard_normal((8, 8)))*0.3
    Ex = c.exchange([G[k] for k in WAVES])
    T = [2*np.trace(e[:8]).real for e in Ex]
    print('  energy sum', sum(T), 'scale', max(map(abs, T)))
