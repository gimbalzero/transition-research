# T2: partner sums by refined quadrature. All y integrals on log panels; projector by its Green function.
# Frame of the wave k (|k|=1): X along k, Y wall-normal, Z = k x n.  Vectors are stored as (X,Y,Z).
import numpy as np

PC = 0.03
SMOOTH = bool(int(__import__('os').environ.get('T2S', '0')))     # T2s: smooth version of the made-up averages
A_LIST = [0, 2, 1]          # fields f1, f3, f2 (rows / columns in this order: 1, 3, 2)


def profiles(x):
    """V, V', V'', W, W' of the four fields; arrays [4, ...]."""
    e1, eh = np.exp(-x), np.exp(-x/2)
    e7, e14 = np.exp(-0.7*x), np.exp(-1.4*x)
    o = 1/(1+x)
    z = np.zeros_like(x)
    V = np.stack([x*e1, x*x*eh/2, z, 0.6*x*e7])
    dV = np.stack([(1-x)*e1, (x-x*x/4)*eh, z, 0.6*(1-0.7*x)*e7])
    ddV = np.stack([(x-2)*e1, (1-x+x*x/8)*eh, z, 0.6*(-1.4+0.49*x)*e7])
    W = np.stack([e1*(1+x/2)+0j, -0.7j*x*eh, o*o+0j, 0.5j*e14])
    dW = np.stack([e1*(-0.5-x/2)+0j, -0.7j*(1-x/2)*eh, -2*o**3+0j, -0.7j*e14])
    return V, dV, ddV, W, dW


def gfac(t):
    c, s = np.cos(t), np.sin(t)
    g4 = np.full_like(t, 0.3) if SMOOTH else 0.3+0.2*s*c
    return np.stack([np.ones_like(t), 0.5+0.3*c*c, 0.4+0.4*s*s, g4])


def waves(wx, wz, y):
    """fields of R_w for waves w=(wx,wz) in the k frame at angle tk (given through w_lab).
    wx,wz: lab components [B]. returns lower-half flag handled; r, dr [4,3,B,Ny] in LAB horizontal (x,y,z)."""
    w = np.hypot(wx, wz)
    low = (wz < 0) | ((wz == 0) & (wx < 0))
    V, dV, ddV, W, dW = profiles(w[:, None]*y[None, :])
    if SMOOTH:                             # one formula for all angles
        st, s2t = wz/w, 2*wx*wz/w**2
        fac = np.stack([st, s2t, np.ones_like(st), s2t])[:, :, None]
        W, dW = W*fac, dW*fac
    else:
        W = np.where(low[None, :, None], -W.conj(), W)
        dW = np.where(low[None, :, None], -dW.conj(), dW)
    cx, cz = (wx/w)[:, None], (wz/w)[:, None]
    wk = w[:, None]
    s = 1j*dV
    ds = 1j*ddV*wk
    r = np.stack([s*cx - W*cz, V+0j, s*cz + W*cx], axis=1)
    dr = np.stack([ds*cx - dW*wk*cz, dV*wk+0j, ds*cz + dW*wk*cx], axis=1)
    ang = np.arctan2(wz, wx)
    lam = gfac(ang)/w**2                   # g is pi-periodic
    cut = w**4/(w**4+PC**4)
    return r, dr, lam, cut


class YGrid:
    def __init__(s, n=10, fac=1.0, u0=-21.0, u1=10.4):
        xg, wg = np.polynomial.legendre.leggauss(n)
        edges = [u0]
        for a, b, h in [(u0, -5, 1.6), (-5, 3.5, 0.5), (3.5, u1, 0.9)]:
            m = int(np.ceil((b-a)/(h*fac)))
            edges += list(np.linspace(a, b, m+1)[1:])
        edges = np.array(edges)
        s.n, s.P = n, len(edges)-1
        ul, ur = edges[:-1], edges[1:]
        um, ud = (ul+ur)/2, (ur-ul)/2
        u = um[:, None] + ud[:, None]*xg[None, :]
        s.y = np.exp(u).ravel()
        s.w = (ud[:, None]*wg[None, :]*np.exp(u)).ravel()
        s.yl, s.yr = np.exp(ul), np.exp(ur)
        s.ul, s.um, s.ud = ul, um, ud
        s.u = u
        # barycentric data for Lagrange basis on the Gauss nodes
        s.xg = xg
        s.bw = np.array([1/np.prod(xg[j]-np.delete(xg, j)) for j in range(n)])

    def basis(s, x):
        d = x[..., None] - s.xg
        d = np.where(np.abs(d) < 1e-14, 1e-14, d)
        t = s.bw/d
        return t/t.sum(-1, keepdims=True)


class Green:
    """L(y)=int_0^y e^{-p(y-s)}H, R(y)=int_y^inf e^{-p(s-y)}H by product integration (exact exponential)."""
    M = 20
    ms, mw = np.polynomial.legendre.leggauss(20)

    def __init__(s, g, p):
        s.g, s.p = g, p
        B, P, n = len(p), g.P, g.n
        y = g.y.reshape(P, n)
        tl = np.concatenate([y, g.yr[:, None]], 1)          # targets for L
        tr = np.concatenate([y, g.yl[:, None]], 1)          # targets for R
        pp = p[:, None, None]
        # L: s in [max(yl, t-40/p), t]
        lo = np.maximum(g.yl[None, :, None], tl[None]-40/pp)
        hl = (tl[None]-lo)/2
        sL = lo[..., None] + hl[..., None]*(s.ms+1)
        kL = np.exp(-pp[..., None]*(tl[None, ..., None]-sL))*(hl[..., None]*s.mw)
        xL = (np.log(sL)-g.um[None, :, None, None])/g.ud[None, :, None, None]
        s.WL = np.matmul(kL[..., None, :], g.basis(xL))[..., 0, :]
        hi = np.minimum(g.yr[None, :, None], tr[None]+40/pp)
        hr = (hi-tr[None])/2
        sR = tr[None, ..., None] + hr[..., None]*(s.ms+1)
        kR = np.exp(-pp[..., None]*(sR-tr[None, ..., None]))*(hr[..., None]*s.mw)
        xR = (np.log(sR)-g.um[None, :, None, None])/g.ud[None, :, None, None]
        s.WR = np.matmul(kR[..., None, :], g.basis(xR))[..., 0, :]
        s.dec = np.exp(-pp*(g.yr-g.yl)[None, :, None])      # across a panel
        s.decL = np.exp(-pp*(tl[None]-g.yl[None, :, None]))
        s.decR = np.exp(-pp*(g.yr[None, :, None]-tr[None]))
        s.ey = np.exp(-p[:, None]*g.y[None, :])

    def LR(s, H):
        """H [..., B, Ny] complex; returns L, R [..., B, Ny], C [..., B]."""
        g = s.g
        B, P, n = len(s.p), g.P, g.n
        lead = H.shape[:-2]
        K = int(np.prod(lead)) if lead else 1
        h = H.reshape(K, B, P, n).transpose(1, 2, 3, 0)     # B,P,n,K
        cl = np.matmul(s.WL, h)                             # B,P,n+1,K
        cr = np.matmul(s.WR, h)
        L = np.empty((B, P, n, K), complex)
        R = np.empty((B, P, n, K), complex)
        acc = np.zeros((B, K), complex)
        for k in range(P):
            L[:, k] = cl[:, k, :n] + s.decL[:, k, :n, None]*acc[:, None, :]
            acc = cl[:, k, n] + s.dec[:, k, 0, None]*acc
        acc = np.zeros((B, K), complex)
        for k in range(P-1, -1, -1):
            R[:, k] = cr[:, k, :n] + s.decR[:, k, :n, None]*acc[:, None, :]
            acc = cr[:, k, n] + s.dec[:, k, 0, None]*acc
        C = acc*np.exp(-s.p*g.yl[0])[:, None]
        sh = lead + (B, P*n)
        L = L.reshape(B, P*n, K).transpose(2, 0, 1).reshape(sh)
        R = R.reshape(B, P*n, K).transpose(2, 0, 1).reshape(sh)
        C = C.T.reshape(lead + (B,))
        return L, R, C


def project_dual(green, H, px, pz):
    """alpha = P_p^T H for H [..., 3, B, Ny] (lab x,y,z), wave p=(px,pz)[B]."""
    p = green.p
    cx, cz = (px/p)[:, None], (pz/p)[:, None]
    Hs = cx*H[..., 0, :, :] + cz*H[..., 2, :, :]
    Hv = H[..., 1, :, :]
    Hr = -cz*H[..., 0, :, :] + cx*H[..., 2, :, :]
    L, R, C = green.LR(np.stack([Hs, Hv]))
    pk = p[:, None]
    ec = green.ey*C[..., None]
    nu_s = -(L[0]+R[0]+ec[0])/(2*pk)        # Neumann solution of (D2-p2) nu = Hs
    dnu_s = -(R[0]-L[0]-ec[0])/2
    dmu_v = -(R[1]-L[1]+ec[1])/2            # derivative of Dirichlet solution of (D2-p2) mu = Hv
    mu_v = -(L[1]+R[1]-ec[1])/(2*pk)
    As = Hs + pk**2*nu_s + 1j*pk*dmu_v
    Av = 1j*pk*dnu_s - pk**2*mu_v
    return np.stack([cx*As - cz*Hr, Av, cz*As + cx*Hr], axis=-3)


class Target:
    """everything that depends only on k (angle tk), tau, and the test fields."""

    def __init__(s, g, tk, taus):
        s.g, s.tk, s.taus = g, tk, np.array(taus, float)
        kx, kz = np.cos(tk), np.sin(tk)
        s.kx, s.kz = kx, kz
        y = g.y
        r, dr, lam, cut = waves(np.array([kx]), np.array([kz]), y)
        f, df = r[:, :, 0], dr[:, :, 0]                  # [4,3,Ny]
        s.f, s.df = f, df
        s.gk = gfac(np.array(tk))
        a, da = f[A_LIST], df[A_LIST]                    # [3,3,Ny]
        s.a, s.da = a, da
        ik = np.array([1j*kx, None, 1j*kz], dtype=object)
        grad = np.empty((3, 3, 3, len(y)), complex)      # [a, i(component), j(derivative)]
        for i in range(3):
            grad[:, i, 0] = 1j*kx*a[:, i]
            grad[:, i, 1] = da[:, i]
            grad[:, i, 2] = 1j*kz*a[:, i]
        S = (grad + grad.transpose(0, 2, 1, 3))/2
        s.Sc = S.conj()                                  # [a,i,j,Ny]
        s.gradc = grad.conj()                            # d_j conj(a_i)
        s.phase = np.exp(-1j*kx*s.taus[:, None]*np.log(y))    # y^{-i kx tau}
        s.dk = np.exp(-0.4*s.taus-0.1*s.taus**2)
        # x_b = R_k G_k^H b
        nt = len(s.taus)
        beta = np.einsum('jiy,biy,ty,y->tbj', f.conj(), a, s.phase.conj(), g.w)*s.dk[:, None, None]
        s.x = np.einsum('tbj,j,jiy->tbiy', beta, s.gk, f)
        s.dx = np.einsum('tbj,j,jiy->tbiy', beta, s.gk, df)
        # alpha_b for the gain: P_k^T [ d_k y^{-i kx tau} conj b ]
        H = s.dk[:, None, None, None]*s.phase[:, None, None, :]*a.conj()[None]   # [t,b,3,Ny]
        gr = Green(g, np.array([1.0]))
        al = project_dual(gr, H[..., None, :], np.array([kx]), np.array([kz]))
        s.alpha = al[..., 0, :]                          # [t,b,3,Ny]


def dmem(p, taus):
    return np.exp(-0.4*p[None, :]*taus[:, None] - 0.1*(p[None, :]*taus[:, None])**2)


def node_terms(T, px, pz):
    """integrands (without d2p) of G1, G2 (reading A), G2 (reading B) for partners p=(px,pz), q=k-p.
    returns arrays [ntau, 3(a), 3(b), B]."""
    g = T.g
    y, w = g.y, g.w
    B = len(px)
    taus = T.taus
    nt = len(taus)
    qx, qz = T.kx-px, T.kz-pz
    p, q = np.hypot(px, pz), np.hypot(qx, qz)
    rp, drp, lamp, cutp = waves(px, pz, y)               # [4,3,B,Ny]
    rq, drq, lamq, cutq = waves(qx, qz, y)
    dp, dq = dmem(p, taus), dmem(q, taus)                # [t,B]
    kv = np.array([T.kx, 0.0, T.kz])
    # ---- gain
    # u[a,n,i] = sum_j conj S_a,ij rq_n,j
    u = np.einsum('aijy,njby->aniby', T.Sc, rq, optimize=True)
    A = np.empty((nt, 3, 4, 4, B), complex)
    for it in range(nt):
        wp = T.phase[it]*w
        for a in range(3):
            A[it, a] = np.einsum('miby,niby->mnb', rp, u[a]*wp, optimize=True)
    del u
    # N_i = -(i k_h T_ih + D T_iY), T = sym(rp_m rq_n)
    krp = T.kx*rp[:, 0] + T.kz*rp[:, 2]
    krq = T.kx*rq[:, 0] + T.kz*rq[:, 2]
    Bm = np.empty((nt, 3, 4, 4, B), complex)
    aw = T.alpha*w                                       # [t,b,3,Ny]
    for m in range(4):
        N = np.empty((3, 4, B, len(y)), complex)
        for i in range(3):
            conv = 1j*(rp[m, i][None]*krq + rq[:, i]*krp[m][None])
            dY = drp[m, i][None]*rq[:, 1] + rp[m, i][None]*drq[:, 1] + drp[m, 1][None]*rq[:, i] + rp[m, 1][None]*drq[:, i]
            N[i] = -0.5*(conv+dY)
        M = N.transpose(1, 2, 0, 3).reshape(4*B, 3*len(y))           # (n,B),(i,y)
        V = aw.reshape(nt*3, 3*len(y))
        out = (M @ V.T).reshape(4, B, nt, 3)
        Bm[:, :, m] = out.transpose(2, 3, 0, 1).conj()
    G1 = np.zeros((nt, 3, 3, B), complex)
    for it in range(nt):
        fac = dp[it]*dq[it]*cutp*cutq*2
        G1[it] = np.einsum('amnb,cmnb,mb,nb->acb', A[it], Bm[it], lamp, lamq, optimize=True)*fac
    # ---- loss
    H = np.empty((nt, 3, 4, 3, B, len(y)), complex)
    for a in range(3):
        h = np.einsum('ijy,mjby->miby', T.Sc[a], rq, optimize=True)
        for it in range(nt):
            H[it, a] = h*T.phase[it]
    gp = Green(g, p)
    al = project_dual(gp, H, px, pz)                     # [t,a,m,3,B,Ny]
    rc, drc = rq.conj(), drq.conj()
    pv = (px, pz)
    prc = px[None, :, None]*rc[:, 0] + pz[None, :, None]*rc[:, 2]         # [m,B,y]
    G2 = np.zeros((nt, 3, 3, B), complex)
    for it in range(nt):
        for b in range(3):
            x, dx = T.x[it, b], T.dx[it, b]
            px_x = px[:, None]*x[0] + pz[:, None]*x[2]   # [B,y]
            for m in range(4):
                N = np.empty((3, B, len(y)), complex)
                for i in range(3):
                    conv = 1j*(x[i]*prc[m] + rc[m, i]*px_x)
                    dY = dx[i]*rc[m, 1] + x[i]*drc[m, 1] + dx[1]*rc[m, i] + x[1]*drc[m, i]
                    N[i] = -0.5*(conv+dY)
                v = np.einsum('aiby,iby,y->ab', al[it, :, m], N, w, optimize=True)
                G2[it, :, b] += v*(4*lamq[m]*cutq*dp[it]*dq[it])[None, :]
    return G1, G2, G2*cutp[None, None, None, :]


def h_terms(T, px, pz):
    """integrand of <a, h b> (without the cut; returned also with it): [ntau,3,3,B]."""
    g = T.g
    y, w = g.y, g.w
    B = len(px)
    qx, qz = T.kx-px, T.kz-pz
    p, q = np.hypot(px, pz), np.hypot(qx, qz)
    rp, drp, lamp, cutp = waves(px, pz, y)
    sig = np.zeros((3, 4, B, len(y)), complex)           # sum_ij d_j conj(a_i) d_i r_j
    for m in range(4):
        for i, di in enumerate([1j*px[:, None], None, 1j*pz[:, None]]):
            for j in range(3):
                d = drp[m, j] if i == 1 else di*rp[m, j]
                sig[:, m] += T.gradc[:, i, j][:, None, :]*d[None]
    gr = Green(g, q)
    L, R, C = gr.LR(sig.conj())
    u = (L+R+gr.ey*C[..., None])/(2*q[:, None])          # (-Laplacian_q)^-1 conj(sigma), Neumann
    val = np.einsum('amby,cmby,y,mb->acb', sig, u, w, lamp, optimize=True)*2
    mem = (1-np.exp(-0.6*p[None, :]*T.taus[:, None]))/(0.6*p[None, :])
    out = mem[:, None, None, :]*val[None]
    return out, out*cutp[None, None, None, :]


def partner_nodes(tk, nr, nth, rfac=1.0):
    """nodes s with s.k < 1/2 (polar about the origin) with breaks on every line where the integrand jumps."""
    kx, kz = np.cos(tk), np.sin(tk)
    two = 2*np.pi
    br = {0.0, np.pi, two}
    for t in (tk+np.pi/2, tk-np.pi/2, 2*tk, tk):
        br.add(t % two)
    br = sorted(br)
    th, wth = [], []
    xg, wg = np.polynomial.legendre.leggauss(nth)
    for a, b in zip(br[:-1], br[1:]):
        if b-a < 1e-9:
            continue
        m = int(np.ceil((b-a)/(np.pi/(4*rfac))))
        e = np.linspace(a, b, m+1)
        for c, d in zip(e[:-1], e[1:]):
            th += list((c+d)/2 + (d-c)/2*xg)
            wth += list((d-c)/2*wg)
    xr, wr = np.polynomial.legendre.leggauss(nr)
    pts, wts = [], []
    base = [0, .012, .03, .075, .18, .45, 1.0, 1.8, 3.0, 5.0]
    for t, wt in zip(th, wth):
        c = np.cos(t-tk)
        rmax = 0.5/c if c > 1e-12 else np.inf
        rb = [v for v in base if v < rmax]
        st = np.sin(t)
        if st > 1e-12 and kz/st < rmax:
            rb.append(kz/st)
        rb = sorted(rb) + [rmax]
        r_nodes, r_w = [], []
        for a, b in zip(rb[:-1], rb[1:]):
            if b-a < 1e-10:
                continue
            if a >= 5.0-1e-12:          # outer part in v = 1/r
                va, vb = (0.0 if np.isinf(b) else 1/b), 1/a
                v = (va+vb)/2 + (vb-va)/2*xr
                r_nodes += list(1/v)
                r_w += list((vb-va)/2*wr/v**2)
            else:
                r_nodes += list((a+b)/2 + (b-a)/2*xr)
                r_w += list((b-a)/2*wr)
        for r, rw in zip(r_nodes, r_w):
            pts.append((r*np.cos(t), r*np.sin(t)))
            wts.append(rw*r*wt)
    return np.array(pts), np.array(wts)


def partner_sum(T, nr, nth, rfac=1.0, batch=24, what='gl', prune=True, log=None):
    pts, wts = partner_nodes(T.tk, nr, nth, rfac)
    k = np.array([T.kx, T.kz])
    nt = len(T.taus)
    acc = None
    for centre in (0, 1):
        P = pts if centre == 0 else k[None, :]-pts
        W = wts
        if prune and what == 'gl':
            p = np.hypot(P[:, 0], P[:, 1])
            q = np.hypot(*(k[None, :]-P).T)
            tm = T.taus.min()
            d = np.exp(-0.4*tm*(p+q)-0.1*tm*tm*(p*p+q*q))
            keep = d > 1e-11
            P, W = P[keep], W[keep]
        elif what == 'h':
            keep = np.hypot(P[:, 0], P[:, 1]) < 2e3
            P, W = P[keep], W[keep]
        order = np.argsort(np.hypot(P[:, 0], P[:, 1]))
        P, W = P[order], W[order]
        for i in range(0, len(W), batch):
            px, pz = P[i:i+batch, 0].copy(), P[i:i+batch, 1].copy()
            ww = W[i:i+batch]
            res = node_terms(T, px, pz) if what == 'gl' else h_terms(T, px, pz)
            v = [r @ ww for r in res]
            acc = v if acc is None else [x+z for x, z in zip(acc, v)]
    return acc, 2*len(wts)
