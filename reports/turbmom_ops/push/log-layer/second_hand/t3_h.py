# T3: h_1(t, sigma) by partner sum and fixed point in sigma.   usage: t3_h.py level strength [nsweeps]
import os, sys, time, numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from t3_base import *

LEVELS = {   # N, y-grid (points per panel, width factor), partner (n_theta per half, n_r), sigma nodes
    'a': dict(N=16, yn=6, yf=1.5, nth=10, nr=4, nl=3, sig=[0, .003, .007, .012, .02, .032, .05, .075, .11, .17, .26, .4, .65, 1.1, 2.0, 4.5, 12]),
    'b': dict(N=20, yn=6, yf=1.2, nth=10, nr=4, nl=3, sig=[0, .0015, .0035, .006, .009, .013, .018, .025, .034, .045, .06, .08, .105, .14, .19, .26, .36, .52, .75, 1.1, 1.7, 2.8, 5, 12]),
}
BASE_T = np.arange(5)*np.pi/8
u_of = lambda s: np.log1p(np.asarray(s)/0.01)


def full_circle(vals, N):
    """values at t=0..pi/2 (5) -> 16 equally spaced t on the circle by mirror and conjugate symmetry."""
    D = np.r_[np.ones(N), -np.ones(N)]
    DD = D[:, None]*D[None, :]
    out = []
    for m in range(16):
        if m <= 4:
            out.append(vals[m])
        elif m < 8:
            out.append(vals[8-m].conj())
        elif m <= 12:
            out.append(vals[m-8].conj()*DD)
        else:
            out.append(vals[16-m]*DD)
    return np.stack(out)


def trig_weights(t):
    """interpolation weights [len(t), 16]."""
    t = np.atleast_1d(t)
    d = t[:, None]-np.arange(16)*np.pi/8
    w = 1 + 2*sum(np.cos(k*d) for k in range(1, 8)) + np.cos(8*d)
    return w/16


def sigma_fine():
    s = [0.0]; d = 1e-4
    while s[-1] < 12:
        s.append(s[-1]+d); d = min(d*1.06, 0.15)
    s[-1] = 12.0
    return np.array(s)


def march_A(S, t, Rc, hsig, h):
    """M(sigma) = int_0^sigma A Rc A^H with dA = -(h+N)A/2; h given at nodes hsig [n,nb,nb] or None."""
    sf = sigma_fine()
    spl = None if h is None else CubicSpline(u_of(hsig), h, axis=0, bc_type='natural')
    nb = S.B.nb
    Phi = Rc.copy(); M = np.zeros((nb, nb), complex)
    out = [M.copy()]
    for a, b in zip(sf[:-1], sf[1:]):
        K = S.Nv.astype(complex)
        if spl is not None:
            K = K + spl(u_of((a+b)/2))
        k, V = np.linalg.eigh((K+K.conj().T)/2)
        k = np.maximum(k, 0)
        d = b-a
        F = V.conj().T @ Phi @ V
        rate = (k[:, None]+k[None, :])/2
        with np.errstate(invalid='ignore', divide='ignore'):
            gain = np.where(rate*d > 1e-10, -np.expm1(-rate*d)/rate, d)
        M = M + V @ (F*gain) @ V.conj().T
        Phi = V @ (F*np.exp(-rate*d)) @ V.conj().T
        out.append(M.copy())
    return sf, np.stack(out)


def partner_nodes(nth, nr, nl=None, width=1.3, rlo=3e-4, nout=None):
    """p in the frame of k: polar about p=0 and about p=k, each on its nearer half plane.
    About p=0 the radius is taken in ln p (the partner cut puts structure at every scale of p, small p included),
    about p=k linearly; beyond r=3 both go in v=1/r."""
    nl = nl or nr
    nout = nout or nr
    xg, wg = np.polynomial.legendre.leggauss(nth)
    th = np.r_[xg*np.pi/2, np.pi+xg*np.pi/2]; wth = np.r_[wg, wg]*np.pi/2
    P, W_ = [], []
    for patch in (0, 1):
        for t, wt in zip(th, wth):
            c = np.cos(t)
            rmax = 0.5/c if c > 1e-12 else np.inf
            r, rw = [], []

            def add(a, b, n, how):
                x, w = np.polynomial.legendre.leggauss(n)
                z, zw = (a+b)/2+(b-a)/2*x, (b-a)/2*w
                if how == 'lin':
                    r.extend(z); rw.extend(zw)
                elif how == 'log':
                    r.extend(np.exp(z)); rw.extend(zw*np.exp(z))
                else:
                    r.extend(1/z); rw.extend(zw/z**2)
            top = min(rmax, 3.0)
            if patch == 0:
                add(0, rlo, 2, 'lin')
                m = int(np.ceil(np.log(top/rlo)/width))
                e = np.linspace(np.log(rlo), np.log(top), m+1)
                for a, b in zip(e[:-1], e[1:]):
                    add(a, b, nl, 'log')
            else:
                br = [v for v in (0, 0.25, 0.8, 1.6) if v < top-0.02] + [top]
                for a, b in zip(br[:-1], br[1:]):
                    add(a, b, nr, 'lin')
            if rmax > 3.0:
                va, vb = (0.0 if np.isinf(rmax) else 1/rmax), 1/3.0
                mid = va+(vb-va)*0.3
                add(va, mid, nout, 'inv'); add(mid, vb, nout, 'inv')
            for ri, rwi in zip(r, rw):
                s = np.array([ri*np.cos(t), ri*np.sin(t)])
                P.append(s if patch == 0 else np.array([1.0, 0.0])-s); W_.append(wt*rwi*ri)
    return np.array(P), np.array(W_)


W = {}   # worker globals


def init(level):
    L = LEVELS[level]
    B = Basis(L['N'])
    hg = YGrid(L['yn'], L['yf'], u0=L.get('u0', -11.0), u1=7.0)
    E, D = B.vec(hg.y)
    W.update(B=B, hg=hg, E=E.conj(), D=D.conj(), L=L)


def chunk(args):
    """contribution of some partners to h(t_k, sigma) for all sigma nodes.  Mfile holds M(16 angles, sigma_fine)."""
    tk, P, weights, Mfile = args
    B, hg, L = W['B'], W['hg'], W['L']
    Ebar, Dbar = W['E'], W['D']
    Mfull = np.load(Mfile, mmap_mode='r')                 # [16, nsf, nb, nb]
    sf = sigma_fine()
    sig = np.array(L['sig'])
    nb, Ny = B.nb, len(hg.y)
    acc = np.zeros((len(sig), nb, nb), complex)
    for (px, pz), wp in zip(P, weights):
        p = np.hypot(px, pz)
        if p < 1e-4 or p > 600:
            continue
        q = np.hypot(1-px, pz)
        c, sn = px/p, pz/p
        v, dv, ddv, e, de = B.fields(p*hg.y)
        N = B.N
        z = np.zeros_like(v)
        rX = np.concatenate([c*1j*dv, -sn*e]); drX = p*np.concatenate([c*1j*ddv, -sn*de])
        rv = np.concatenate([v, z]); drv = p*np.concatenate([dv, z])
        base = [x.T.astype(np.complex64) for x in (rX, drX, rv, drv)]          # [Ny, nb]
        al = [px*Ebar[0]+pz*Ebar[2], -1j*Ebar[1], 1j*(px*Dbar[0]+pz*Dbar[2]), Dbar[1]]   # [nb_k, Ny]
        al = [a.T.astype(np.complex64)[:, :, None] for a in al]                 # [Ny, nb_k, 1]
        tw = trig_weights(tk+np.arctan2(pz, px))[0]
        js = np.nonzero(abs(tw) > 1e-12)[0]
        green = Green(hg, np.array([q]))
        ey = green.ey[0]
        wfac = (2*wp/p**3)
        for i, s in enumerate(sig):
            if s == 0:
                continue
            sp = min(p*s, 12.0)
            k = min(np.searchsorted(sf, sp, side='right')-1, len(sf)-2)
            f = (sp-sf[k])/(sf[k+1]-sf[k])
            M = sum(tw[j]*((1-f)*Mfull[j, k]+f*Mfull[j, k+1]) for j in js)
            lam, V = np.linalg.eigh(M)
            keep = lam > 3e-7*lam[-1]
            m = (V[:, keep]*np.sqrt(lam[keep])).astype(np.complex64)
            nj = m.shape[1]
            sg = al[0]*(base[0] @ m)[:, None, :]
            for kk in (1, 2, 3):
                sg += al[kk]*(base[kk] @ m)[:, None, :]           # [Ny, nb_k, nj]
            cs = np.ascontiguousarray(sg.reshape(Ny, nb*nj).T.conj())[:, None, :]
            Lc, Rc, C = green.LR(cs)
            u = (Lc[:, 0]+Rc[:, 0]+C[:, 0:1]*ey[None, :])/(2*q)     # [nb*nj, Ny]
            u = u.astype(np.complex64).reshape(nb, nj, Ny)
            left = (sg*hg.w[:, None, None].astype(np.float32)).transpose(1, 2, 0).reshape(nb, nj*Ny)
            acc[i] += wfac*(left @ u.reshape(nb, nj*Ny).T)
    return acc


def h_sweep(pool, level, tks, Mfile, ncore):
    L = LEVELS[level]
    P, w = partner_nodes(L['nth'], L['nr'], L.get('nl'))
    out = []
    for tk in tks:
        jobs = [(tk, P[i::4*ncore], w[i::4*ncore], Mfile) for i in range(4*ncore)]
        h = sum(pool.map(chunk, jobs, chunksize=1))
        out.append((h+h.conj().transpose(0, 2, 1))/2)
    return np.stack(out), len(w)


BETA = {'a': 1.0, 'b': 1.0}       # H depends weakly on h near the fixed point, so the fine level takes the full step


def anderson(X, F, beta=0.5):
    """Anderson mixing of the fixed point h = H[h]."""
    x, f = X[-1], F[-1]
    if len(X) == 1:
        return x+beta*f
    dX = [X[i+1]-X[i] for i in range(len(X)-1)]
    dF = [F[i+1]-F[i] for i in range(len(F)-1)]
    A = np.array([[np.vdot(a, b).real for b in dF] for a in dF])
    g = np.linalg.lstsq(A+1e-10*np.trace(A)*np.eye(len(dF)), np.array([np.vdot(a, f).real for a in dF]), rcond=None)[0]
    return x+beta*f - sum(gi*(a+beta*b) for gi, a, b in zip(g, dX, dF))


if __name__ == '__main__':
    level, strength = sys.argv[1], float(sys.argv[2])
    nsw = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    L = LEVELS[level]
    init(level)
    S = State(W['B'])
    sig = np.array(L['sig'])
    tag = f'h_{level}_{strength}'
    Rc = [S.R(t, True, strength) for t in BASE_T]
    h = None; start = 0
    if os.path.exists(tag+'.npz'):
        z = np.load(tag+'.npz'); h, start = z['h'], int(z['sweep'])+1
    X, Fh = [], []
    with Pool(2, initializer=init, initargs=(level,)) as pool:
        for sw in range(start, nsw):
            t0 = time.time()
            Ms = [march_A(S, t, Rc[m], sig, None if h is None else h[m])[1] for m, t in enumerate(BASE_T)]
            Mfile = tag+'_M.npy'
            np.save(Mfile, full_circle(Ms, L['N']).astype(np.complex64))
            new, npart = h_sweep(pool, level, BASE_T, Mfile, 2)
            if h is None:
                h = new; change = 1.0
            else:
                change = np.abs(new-h).max()/np.abs(new).max()
                per = [float(np.abs(new[:, i]-h[:, i]).max()/max(np.abs(new[:, i]).max(), 1e-30)) for i in range(1, len(sig))]
                X.append(h.copy()); Fh.append(new-h)
                h = anderson(X[-4:], Fh[-4:], BETA.get(level, 0.5))
            np.savez(tag+'.npz', h=h, sweep=sw, sig=sig, change=change)
            tr = [float(np.trace(h[2, i]).real) for i in range(len(sig))]
            print(tag, 'sweep', sw, 'partners', npart, 'residual |H[h]-h|/|h|', '%.2e' % change, 'sec %.0f' % (time.time()-t0), flush=True)
            print('  tr h(t=pi/4) by sigma', ' '.join('%.4g' % v for v in tr), flush=True)
            if change < 1e-3:
                break
