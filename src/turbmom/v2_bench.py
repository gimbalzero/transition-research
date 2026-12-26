"""Test bench: the steady state of a plane channel, mean flow included, under any pair-average closure given as a memory (reports/turbmom_ops/push/bench/bench.md).  Research code, screen-grade.

Units: half gap 1, friction velocity 1, nu = 1/Re_tau.  Waves: a product net kx >= 0 times kz >= 0; the rest follows from R(-k) = conj R(k) and from left-right symmetry.
Matrices of a wave split into two blocks by the mirror symmetry about the middle: arrays [block, wave, n, n].  Block 0: u, w even, v odd in y; block 1 the other way.  Wave 0 is (0, 0): always empty.
    0 = L R + R L^H + Y + Y^H,   Y = sum over ages [F(tau) + S(tau) R] G(tau)^H,   C = G R
Net: nodes and transforms.  Channel: bases, operators, partner sum, pressure fading.  memory(): a closure's G.  evaluate(), renew(): one round of the search for the steady state."""
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from .v2_plane import MULT, SYM, Plane

herm = lambda a: np.conj(np.swapaxes(a, -1, -2))
RY, RZ = np.array([1., -1., 1.]), np.array([1., 1., -1.])                # signs of (u, v, w) under y -> -y and z -> -z
IDX = np.array([[0, 3, 4], [3, 1, 5], [4, 5, 2]])                        # (i, j) -> place in SYM
SI, SJ = np.array(SYM).T
SIGN = np.array([1., -1.])                                               # of the two blocks


class Even:
    """evenly spaced waves, a flow periodic in x and z: products are exact on the points"""
    def __init__(self, Kx, Kz, Lx, Lz):
        self.nx, self.nz = Kx + 1, Kz + 1
        self.kx, self.kz = 2 * np.pi / Lx * np.arange(Kx + 1), 2 * np.pi / Lz * np.arange(Kz + 1)
        self.wx, self.wz = np.where(self.kx > 0, 2.0, 1.0), np.where(self.kz > 0, 2.0, 1.0)      # waves each node stands for
        self.product = self._maps(3 * Kx + 1, 3 * Kz + 1)                # partner sum: both factors and the result reach K
        self.points = (4 * Kx + 1, 4 * Kz + 1)                           # fading: one factor reaches 2K
        self.fading = self._maps(*self.points)

    @staticmethod
    def trig(n, M, half):
        x = 2 * np.pi * np.arange(M // 2 + 1 if half else M) / M
        w = np.ones(len(x))
        if half:
            w[1:] = 2
            if M % 2 == 0:
                w[-1] = 1
        a = np.outer(x, np.arange(n))
        return np.cos(a), np.sin(a), w / M

    def _maps(self, Mx, Mz):
        cx, sx, wx = self.trig(self.nx, Mx, False)
        cz, sz, wz = self.trig(self.nz, Mz, True)
        out = {}
        for p in (1, -1):
            fx = np.hstack([cx, -sx] if p > 0 else [-sx, -cx])           # acts on (Re, Im)
            fz = cz if p > 0 else sz
            out[p] = fx * np.r_[self.wx, self.wx], fz * self.wz, (fx * wx[:, None]).T, (fz * wz[:, None]).T
        return out


def to_points(maps, p, f):
    """f complex [nz, nx, D] on the nodes, parity p in z -> real [z, x, D] on the points"""
    X, Z = maps[p][:2]
    nz, nx, D = f.shape
    g = np.empty((nz, 2 * nx, D), f.real.dtype)
    g[:, :nx], g[:, nx:] = f.real, f.imag
    g = (Z.astype(g.dtype) @ g.reshape(nz, -1)).reshape(len(Z), 2 * nx, D)
    return X.astype(g.dtype) @ g


def to_nodes(maps, p, f):
    X, Z = maps[p][2:]
    g = X.astype(f.dtype) @ f
    g = (Z.astype(f.dtype) @ g.reshape(len(f), -1)).reshape(len(Z), len(X), -1)
    nx = len(X) // 2
    return g[:, :nx] + 1j * g[:, nx:]


def expm(M):
    """exponential of many matrices: scaling, Taylor, squaring"""
    s = max(0, int(np.ceil(np.log2(max(np.abs(M).sum(-1).max(), 1e-30) / 0.25))))
    M = M / 2 ** s
    I = np.eye(M.shape[-1])
    E = I + M / 9
    for j in range(8, 0, -1):
        E = I + M / j @ E
    for _ in range(s):
        E = E @ E
    return E


def spread(f, threads, *a):
    """f on arrays [block, wave, n, n], cut along the waves, one piece per thread"""
    if threads == 1:
        return f(*a)
    cut = np.array_split(np.arange(a[0].shape[1]), 2 * threads)
    with ThreadPoolExecutor(threads) as ex:
        return np.concatenate(list(ex.map(lambda i: f(*(x[:, i[0]:i[-1] + 1] for x in a)), [i for i in cut if len(i)])), 1)


class Channel(Plane):
    def __init__(self, net, Nv, nu, threads=4, single=False):
        assert Nv % 2 == 0
        self.net, self.nu, self.threads = net, nu, threads
        self.ct, self.rt = (np.complex64, np.float32) if single else (complex, float)
        kz, kx = np.meshgrid(net.kz, net.kx, indexing="ij")              # wave index = iz * nx + ix
        self.kx, self.kz = kx.ravel(), kz.ravel()
        self.k2 = self.kx ** 2 + self.kz ** 2
        self.k2[0] = 1.0                                                 # the empty wave
        self.nw, self.mirror = len(self.kx), False
        self.mult = np.outer(net.wz, net.wx).ravel()
        self.mult[0] = 0
        self.Nd = Nv + 2
        ny = (3 * (Nv + 3)) // 2 + 2
        ny += ny % 2
        self.y, self.w = np.polynomial.legendre.leggauss(ny)
        self._bases(Nv)
        nh = self.nh = ny // 2
        sg = np.r_[-((-1.0) ** np.arange(Nv)), (-1.0) ** np.arange(self.Nd)]
        self.block = np.array([np.where(sg > 0)[0], np.where(sg < 0)[0]])
        self.n = self.block.shape[1]
        self.flip = np.r_[np.ones(Nv), -np.ones(self.Nd)][self.block]    # D of (kx, -kz), by block
        F = self.F.reshape(self.nw, 3, ny, self.M)
        cut = lambda a: np.stack([a[:, :, :nh][..., b] for b in self.block])                     # [block, wave, comp, y half, n]
        wh = self.w[:nh, None]
        self.f, g = cut(F), cut(self.Gs)
        self.fw, self.gw = self.f * wh, g * wh * MULT[:, None, None]
        flat = lambda a, t=None: a.reshape(2, self.nw, -1, self.n).astype(t or self.ct)
        self.f_, self.g_ = flat(self.f), herm(flat(g))
        self.fw_, self.gw_, self.gwh_, self.fwh_ = flat(self.fw), flat(self.gw), herm(flat(self.gw)), herm(flat(self.fw))
        self.visc = self.split(self.stokes)
        self._pressure(Nv)
        for a in ("F", "Gs", "dF", "h", "V", "lnL", "dphi3"):            # not needed any more
            self.__dict__.pop(a, None)
        del self.U

    def split(self, A):
        return np.stack([A[:, b[:, None], b] for b in self.block])

    # ---- linear operator, mean flow
    def linear(self, Um):
        u, du = (self.phi @ Um)[:self.nh], (self.dphi @ Um)[:self.nh]
        f, fw = self.f, self.fw
        adv = -2j * self.kx[:, None, None] * np.einsum("swcya,y,swcyb->swab", f.conj(), u, fw, optimize=True)
        return adv - 2 * np.einsum("swya,y,swyb->swab", f[:, :, 0].conj(), du, fw[:, :, 1], optimize=True) - self.visc

    def stress(self, R):
        """<u v> on the half heights"""
        return np.einsum("w,swya,swab,swyb->y", self.mult, self.f[:, :, 0], R, self.f[:, :, 1].conj(), optimize=True).real

    def energies(self, R):
        """<uu>, <vv>, <ww> on the half heights"""
        return np.einsum("w,swcya,swab,swcyb->cy", self.mult, self.f, R, self.f.conj(), optimize=True).real

    def push(self, R):
        """force on the scalar coefficients of the mean flow: driving 1 and the stress"""
        uv = self.stress(R)
        return self.phi.T @ self.w + self.dphi.T @ (self.w * np.r_[uv, -uv[::-1]])

    def total(self, X):
        """sum over all waves of tr X / 2"""
        return (self.mult * np.einsum("swaa->w", X).real).sum() / 2

    # ---- partner sum of one age
    def partners(self, C, G):
        """C = G R and G at one age, [block, wave, n, n] -> F, S (bench.md, section 1)"""
        nh, nw, nx, nz, ct = self.nh, self.nw, self.net.nx, self.net.nz, self.ct
        maps, C, G = self.net.product, C.astype(ct), G.astype(ct)
        C[:, 0] = G[:, 0] = 0
        pair = lambda a, r: np.stack([a[0] + a[1], r * (a[0] - a[1])], 0)                         # at (y, y') and (y, -y')
        c = (self.f_ @ C @ herm(self.f_)).reshape(2, nw, 3, nh, 3, nh)
        c = pair(c, RY[:, None])
        k = (self.f_ @ G @ self.g_).reshape(2, nw, 3, nh, 6, nh)
        k = pair(k, (RY[SI] * RY[SJ])[:, None])
        lay = lambda a: np.ascontiguousarray(np.moveaxis(a, 0, 1)).reshape(nz, nx, 2 * nh * nh)   # [wave, sign, y, y']
        c = {(i, j): to_points(maps, int(RZ[i] * RZ[j]), lay(c[:, :, i, :, j])) for i in range(3) for j in range(3)}
        k = {(j, a): to_points(maps, int(RZ[j] * RZ[SI[a]] * RZ[SJ[a]]), lay(k[:, :, j, :, a])) for j in range(3) for a in range(6)}
        F, S = np.zeros((2, nw, self.n, self.n), ct), np.zeros((2, nw, self.n, self.n), ct)
        for a in range(6):
            i, j = SI[a], SJ[a]
            left = [self.gwh_[s][:, :, a * nh:(a + 1) * nh] for s in (0, 1)]
            q = np.empty((nw, 2, nh, 6, nh), ct)
            for b in range(6):
                m, n = SI[b], SJ[b]
                x = c[i, m] * c[j, n]
                x += c[i, n] * c[j, m]
                q[:, :, :, b] = to_nodes(maps, int(RZ[i] * RZ[j] * RZ[m] * RZ[n]), x).reshape(nw, 2, nh, nh)
            q[:, 1] *= (RY[SI] * RY[SJ])[:, None].astype(self.rt)
            for s in (0, 1):
                z = (q[:, 0] + (1 - 2 * s) * q[:, 1]).reshape(nw, nh, 6 * nh)
                F[s] += 2 * left[s] @ (z @ self.gw_[s])
            q = np.empty((nw, 2, nh, 3, nh), ct)
            for l in range(3):
                x = sum(c[i, n] * k[j, IDX[n, l]] for n in range(3))
                if i != j:
                    x += sum(c[j, n] * k[i, IDX[n, l]] for n in range(3))
                    x *= 0.5
                q[:, :, :, l] = to_nodes(maps, int(RZ[i] * RZ[j] * RZ[l]), x).reshape(nw, 2, nh, nh)
            q[:, 1] *= RY[:, None].astype(self.rt)
            for s in (0, 1):
                z = (q[:, 0] + (1 - 2 * s) * q[:, 1]).reshape(nw, nh, 3 * nh)
                S[s] += 8 * left[s] @ (z @ self.fw_[s])
        F[:, 0] = S[:, 0] = 0
        return F, S

    # ---- pressure fading of form 1c
    def _pressure(self, Nv):
        """the kernel D_ij D*_i'j' g_q(y, y') on the points, for every q the pairs can reach"""
        G = np.polynomial.legendre
        nh, y = self.nh, self.y
        d = Nv + 4
        P = [np.stack([G.legval(y, G.legder(np.eye(d)[j], m)) if j >= m else 0 * y for j in range(d)], 1) for m in range(3)]
        import scipy.linalg as sl
        mu, X = sl.eigh((P[1].T * self.w) @ P[1], (P[0].T * self.w) @ P[0])          # natural condition: zero normal gradient
        P = [p @ X for p in P]
        t = np.sign((P[0][:nh] * P[0][::-1][:nh]).sum(0))                            # parity of each function
        P = [p[:nh] for p in P]
        kx, kz = self.net.kx, self.net.kz
        Mx, Mz = self.net.points
        qx, qz = kx[1] * np.arange(2 * self.net.nx - 1), kz[1] * np.arange(2 * self.net.nz - 1)
        big = Even(len(qx) - 1, len(qz) - 1, 2 * np.pi / kx[1], 2 * np.pi / kz[1])._maps(Mx, Mz)
        Z, Xq = np.meshgrid(qz, qx, indexing="ij")
        dd = lambda i, j: {(0, 0): (-Xq**2, 0), (2, 2): (-Z**2, 0), (0, 2): (-Xq * Z, 0), (1, 1): (1 + 0 * Xq, 2), (0, 1): (1j * Xq, 1), (1, 2): (1j * Z, 1)}[i, j]
        self.kern = {}
        inv = mu + (Xq**2 + Z**2)[..., None]
        inv = np.where(inv > 1e-8 * mu[-1], 1 / np.maximum(inv, 1e-30), 0)           # the constant of q = 0 makes no force
        for a in range(6):
            fa, ma = dd(SI[a], SJ[a])
            for b in range(6):
                fb, mb = dd(SI[b], SJ[b])
                r = RY[SI[b]] * RY[SJ[b]]
                val = [np.einsum("zxn,yn,un->zxyu", inv * tt, P[ma], P[mb], optimize=True) for tt in (1, r * t)]
                val = np.stack(val, 2) * (fa * np.conj(fb))[:, :, None, None, None]
                p = int(RZ[SI[a]] * RZ[SJ[a]] * RZ[SI[b]] * RZ[SJ[b]])
                self.kern[a, b] = to_points(big, p, (val + 0j).reshape(len(qz), len(qx), -1)).astype(self.rt)

    def fade(self, J):
        """h of every wave from J = lag integral of the stirrers' averages"""
        nh, nw, nx, nz, ct = self.nh, self.nw, self.net.nx, self.net.nz, self.ct
        J = J.astype(ct)
        J[:, 0] = 0
        c = (self.f_ @ J @ herm(self.f_)).reshape(2, nw, 3, nh, 3, nh)
        c = np.stack([c[0] + c[1], RY[:, None] * (c[0] - c[1])], 1).astype(ct)
        maps = self.net.fading
        nine = [(i, j) for i in range(3) for j in range(3)]
        H = np.empty((nw, 2, 3, nh, 3, nh), ct)

        def back(o):
            i, l = o
            x = sum(c[j, m] * self.kern[IDX[i, j], IDX[l, m]] for j, m in nine)
            H[:, :, i, :, l] = to_nodes(maps, int(RZ[i] * RZ[l]), x).reshape(nw, 2, nh, nh)
        with ThreadPoolExecutor(self.threads) as ex:
            c = dict(zip(nine, ex.map(lambda o: to_points(maps, int(RZ[o[0]] * RZ[o[1]]), c[:, :, o[0], :, o[1]].reshape(nz, nx, -1)), nine)))
            list(ex.map(back, nine))
        H[:, 1] *= RY[:, None]
        out = np.stack([4 * self.fwh_[s] @ (H[:, 0] + (1 - 2 * s) * H[:, 1]).reshape(nw, 3 * nh, 3 * nh) @ self.fw_[s] for s in (0, 1)])
        out[:, 0] = 0
        return ((out + herm(out)) / 2).astype(complex)


# ---- memories: (channel, U, R, ages) -> G [age, block, wave, n, n]
def ages(first, ratio, last):
    """0, then steps that grow by `ratio` from `first`"""
    s, d = [0.0, first], first
    while s[-1] < last:
        d *= ratio
        s.append(s[-1] + d)
    return np.array(s)


def weights(s):
    d = np.diff(s)
    return np.r_[d / 2, 0] + np.r_[0, d / 2]


def empty(ch):
    I = np.broadcast_to(np.eye(ch.n) + 0j, (2, ch.nw, ch.n, ch.n)).copy()
    I[:, 0] = 0
    return I


def memory_rate(rate):
    """test closure: exact linear motion and one loss rate per wave, a number put in by hand"""
    def G(ch, Um, R, s, info):
        g, L = [empty(ch)], ch.linear(Um) - np.reshape(rate, (1, -1, 1, 1)) * np.eye(ch.n)
        for d in np.diff(s):
            g.append(expm(d * L) @ g[-1])
        return np.array(g)
    return G


class Form1c:
    """exact linear motion, fading through pressure, cap.  cap=False: the eighth form"""
    def __init__(self, cap=True, border=1e-6, pool=None):
        self.cap, self.border, self.pool, self.whole = cap, border, pool, False      # whole: a birth enters the exchange as 1, not as the projector on motions above the border

    def make(self, R):
        from .v2_bench_cap import Cap
        return Cap(R, self.border, self.pool)

    def __call__(self, ch, Um, R, s, info):
        L, A, G = ch.linear(Um), empty(ch), empty(ch)
        J = np.zeros_like(A)
        cap = self.make(R) if self.cap else None
        g = [G]
        if cap:
            G = cap.start(G.copy())
            if not self.whole:
                g = [G]
        for d in np.diff(s):
            now = A @ R @ herm(A)
            h = ch.fade(J + d / 2 * now)
            K = -(h + ch.visc) / 2

            def move(K, A, M, G):
                e = expm(d / 2 * K)
                mid = e @ A
                return np.stack([mid, e @ mid, expm(d * M) @ G], 2)
            both = spread(move, ch.threads, K, A, L - h, G)
            mid, A, G = both[:, :, 0], both[:, :, 1], both[:, :, 2]
            J = J + d * mid @ R @ herm(mid)
            if cap:
                G = cap(G)
            g.append(G)
        if cap:
            info.update(cap.info())
        return np.array(g)


# ---- one round
def evaluate(ch, memory, Um, R, s):
    """memory, then F and S at every age"""
    info = {}
    G = memory(ch, Um, R, s, info)
    with ThreadPoolExecutor(ch.threads) as ex:
        FS = list(ex.map(lambda g: ch.partners(g @ R, g), G))
    return dict(G=G, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS]), w=weights(s), ages=s, info=info)


def exchange(ev, R):
    """Y + Y^H with F, S, G held"""
    Y = sum(w * (F + S @ R) @ herm(G) for w, F, S, G in zip(ev["w"], ev["F"], ev["S"], ev["G"]))
    return Y + herm(Y)


def solve_waves(L, ev, R, dt, Q=0, tol=1e-9, most=60, threads=4):
    """(X - R)/dt = L X + X L^H + Y(X) + h.c. + Q: one linear system per block and wave, GMRES in the matrix unknowns, Lyapunov solve as a guide"""
    nw, n = L.shape[1], L.shape[-1]
    parts = [i for i in np.array_split(np.arange(nw), 2 * threads) if len(i)]
    Q = np.broadcast_to(Q, R.shape)

    def part(i):
        c = slice(i[0], i[-1] + 1)
        return _solve_part(L[:, c], ev["w"], ev["F"][:, :, c], ev["S"][:, :, c], ev["G"][:, :, c], R[:, c], dt, Q[:, c], tol, most, i[0] == 0)
    with ThreadPoolExecutor(threads) as ex:
        out = list(ex.map(part, parts))
    return np.concatenate([a for a, _ in out], 1), max(b for _, b in out)


def _solve_part(L, w, F, S, G, R, dt, Q, tol, most, first):
    I, n, ns = np.eye(L.shape[-1]), L.shape[-1], len(w)
    side = lambda A: np.moveaxis(A, 0, 2).reshape(2, -1, ns * n, n)                           # ages stacked
    wide = lambda A: np.moveaxis(A, 0, 3).reshape(2, -1, n, ns * n)
    GH, Sw = side(herm(G)).copy(), w[:, None, None, None, None] * S
    src = np.einsum("j,j...->...", w, F @ herm(G))
    rhs = -(src + herm(src) + Q + R / dt)
    B = L - I / (2 * dt)

    def op(X):
        Z = B @ X + wide(Sw @ X) @ GH                                                          # X isn't hermitian inside GMRES
        XH = herm(X)
        return Z + herm(B @ XH + wide(Sw @ XH) @ GH)
    D = B + wide(Sw) @ GH
    if first:
        D[:, 0] = -I
        rhs[:, 0] = 0
    lam, V = np.linalg.eig(D)
    Vi = np.linalg.inv(V)
    den = lam[..., :, None] + lam[..., None, :].conj()
    guide = lambda Z: V @ ((Vi @ Z @ herm(Vi)) / den) @ herm(V)
    dot = lambda a, b: np.einsum("swab,swab->sw", a.conj(), b)
    X = R.copy()
    if first:
        X[:, 0] = 0
    b0 = np.sqrt(dot(rhs, rhs).real) + 1e-300
    r = rhs - op(X)
    for _ in range(4):
        beta = np.sqrt(dot(r, r).real)
        if (beta / b0).max() < tol:
            break
        q, z = [r / (beta + 1e-300)[..., None, None]], []
        H = np.zeros(beta.shape + (most + 1, most), complex)
        for m in range(most):
            z.append(guide(q[-1]))
            v = op(z[-1])
            for _ in range(2):
                for i, qi in enumerate(q):
                    c = dot(qi, v)
                    H[..., i, m] += c
                    v = v - c[..., None, None] * qi
            nv = np.sqrt(dot(v, v).real)
            H[..., m + 1, m] = nv
            q.append(v / (nv + 1e-300)[..., None, None])
            if m % 3 == 2 or m == most - 1:
                h = H[..., :m + 2, :m + 1]
                e = np.zeros(beta.shape + (m + 2,), complex)
                e[..., 0] = beta
                c = np.linalg.pinv(h, rcond=1e-14) @ e[..., None]
                if (np.linalg.norm((h @ c)[..., 0] - e, axis=-1) / b0).max() < tol / 2:
                    break
        X = X + sum(c[..., i, 0][..., None, None] * z[i] for i in range(len(z)))
        r = rhs - op(X)
    return (X + herm(X)) / 2, float((np.sqrt(dot(r, r).real) / b0).max())


def residual(ch, ev, Um, R, Q=0):
    """how far (U, R) is from steady: rates of change dR/dt, dU/dt"""
    L = ch.linear(Um)
    X = L @ R
    return X + herm(X) + exchange(ev, R) + Q, ch.push(R) - ch.nu * ch.mu * Um


# ---- the search
class Search:
    """rounds of evaluate and renew towards the steady state.  dt: pseudo time, None for no renewal in time"""
    def __init__(self, ch, memory, s, Q=0, force=1.0):
        self.ch, self.memory, self.s, self.Q, self.force = ch, memory, s, Q, force
        self.n, self.t = 0, 0.0

    def drive(self, R):
        ch = self.ch
        return ch.push(R) + (self.force - 1) * (ch.phi.T @ ch.w)

    def round(self, Um, R, dt, faster=1.0):
        """one evaluation; returns the state after it and what the state before it was worth.  faster: the mean flow's pseudo step over the swirls'"""
        ch = self.ch
        ev = evaluate(ch, self.memory, Um, R, self.s)
        L = ch.linear(Um)
        look = self.look(ev, L, Um, R)
        R1, miss = solve_waves(L, ev, R, dt, self.Q, threads=ch.threads)
        U1 = self.renew_mean(Um, R1, dt * faster)
        self.n, self.t = self.n + 1, self.t + dt
        look.update(solver=miss, n=self.n)
        return U1, R1, look

    def renew_mean(self, Um, R, d):
        """implicit step of the mean flow.  The swirls answer a change of shear at once with about -<uv>/U' times it: that part is put on the implicit side and taken off again, so the steady state isn't touched"""
        ch = self.ch
        du, uv = ch.dphi @ Um, ch.stress(R)
        uv = np.r_[uv, -uv[::-1]]
        nt = np.clip(-uv * du / (du ** 2 + 1e-3 * (du ** 2).max() + 1e-300), 0, None)[:ch.nh]
        nt = np.maximum.accumulate(nt)                                   # towards the middle, where U' vanishes, it isn't allowed to fall
        nt = np.r_[nt, nt[::-1]]
        N = (ch.dphi.T * (ch.w * nt)) @ ch.dphi
        A = np.eye(len(Um)) * (1 + d * ch.nu * ch.mu) + d * N
        return np.linalg.solve(A, Um + d * (self.drive(R) + N @ Um))

    def mix(self, Um, R, dt, most=60, depth=8, still=1e-2, tell=None, keep=None, faster=1.0):
        """Anderson mixing of whole rounds at a fixed pseudo step: for the last stretch.  The unknown is (U, R of every wave in units of its own size)"""
        ch = self.ch
        size = np.sqrt(ch.mult[None, :, None, None] / 2) / np.sqrt(max(ch.total(R), 1e-300)) / np.maximum(np.sqrt(np.abs(np.einsum("swaa->sw", R).real)), 1e-30)[..., None, None]
        size = np.where(np.isfinite(size), size, 0)
        size[:, 0] = 0
        us = 1 / max(np.linalg.norm(Um), 1e-300)
        pack = lambda U, R: np.r_[U * us, (R * size).real.ravel(), (R * size).imag.ravel()]
        xs, fs = [], []
        best = None
        for _ in range(most):
            U1, R1, look = self.round(Um, R, dt, faster)
            x, y = pack(Um, R), pack(U1, R1)
            look.update(dt=dt, change=float(np.linalg.norm(y - x) / np.linalg.norm(x)))
            if tell:
                tell(look)
            if best is None or look["still"] < best[2]["still"]:
                best = Um, R, look
            if look["still"] < still and abs(look["bulk_rate"]) < still / 10:
                return Um, R, look, True
            xs.append((Um, R, U1, R1))
            fs.append(y - x)
            if len(fs) > depth:
                xs.pop(0), fs.pop(0)
            A = np.array(fs)
            M = A @ A.T
            M = M + 1e-12 * np.trace(M) * np.eye(len(M))
            c = np.linalg.solve(M, np.ones(len(M)))
            c = c / c.sum()
            if np.abs(c).sum() > 1e3:
                xs, fs = xs[-1:], fs[-1:]
                c = np.ones(1)
            Um, R = sum(a * q[2] for a, q in zip(c, xs)), sum(a * q[3] for a, q in zip(c, xs))
            if keep:
                keep(Um, R, dt, look)
        return (*best, False)

    def settle(self, Um, R, dt, most=400, faster=1.0, change=0.1, top=1e3, still=1e-2, tell=None, keep=None):
        """rounds with a pseudo step chosen so that the state moves by about `change` a round; stops when both rates of change are small.  keep(U, R, dt, look): called after each round"""
        for _ in range(most):
            U1, R1, look = self.round(Um, R, dt, faster)
            size = max(self.far(R1, R), np.abs(self.ch.phi @ (U1 - Um)).max() / max(np.abs(self.ch.phi @ Um).max(), 1e-300))
            look.update(dt=dt, change=float(size))
            if tell:
                tell(look)
            done = look["still"] < still and abs(look["bulk_rate"]) < still / 10
            if done:
                return Um, R, look, True
            Um, R = U1, R1
            dt = min(dt * float(np.clip(change / max(size, 1e-12), 0.5, 1.3)), top)
            if keep:
                keep(Um, R, dt, look)
            if not np.isfinite(size) or look["energy"] > 1e6:
                break
        return Um, R, look, False

    def far(self, A, B):
        """distance of two states: energy norm of each wave's difference, summed, over the energy"""
        d = np.sqrt((np.abs(A - B) ** 2).sum((-1, -2))).sum(0)
        return float((self.ch.mult * d).sum() / max((self.ch.mult * np.sqrt((np.abs(B) ** 2).sum((-1, -2))).sum(0)).sum(), 1e-300))

    def look(self, ev, L, Um, R):
        """how far this state is from steady, with the memory that belongs to it"""
        ch = self.ch
        X = exchange(ev, R)
        LR = L @ R
        dR = LR + herm(LR) + X + self.Q
        dU = self.drive(R) - ch.nu * ch.mu * Um
        uv, w = ch.stress(R), ch.w[:ch.nh]
        shear = (ch.dphi @ Um)[:ch.nh]
        make, loss = -2 * (w * uv * shear).sum(), 2 * ch.total(ch.visc @ R)
        rate = lambda A: (ch.mult * np.abs(np.einsum("swaa->sw", A).real)).sum() / 2
        ew, mean = np.linalg.eigvalsh(R), ch.phi.T @ ch.w
        stir = ch.total(np.broadcast_to(self.Q, R.shape))
        work = self.force * mean @ Um
        gone = ch.nu * (ch.mu * Um ** 2).sum() + loss
        return dict(energy=float(ch.total(R)), bulk=float(mean @ Um / 2), uv=float(np.abs(uv).max()), make=float(make), loss=float(loss), exchange=float(ch.total(X) / max(rate(X), 1e-300)),
                    still=float(rate(dR) / max(make + stir, 1e-300)), bulk_rate=float(mean @ dU / 2 / max(mean @ Um / 2, 1e-300)),
                    balance=float((work + stir - gone) / max(abs(work), stir, 1e-300)), lowest=float(ew.min() / max(ew.max(), 1e-300)), moved=float(rate(X) / max(make + stir, 1e-300)), **ev["info"])


def mean_profile(ch, f):
    """scalar coefficients of a profile"""
    return (ch.phi.T * ch.w) @ f(ch.y)


def answer(ch, Um, Q, loss):
    """linear response to stirring Q under a uniform loss: a made-up start"""
    ns = len(ch.kx)
    zero = np.zeros((1, 2, ns, ch.n, ch.n), complex)
    ev = dict(w=np.zeros(1), F=zero, S=zero, G=zero)
    return solve_waves(ch.linear(Um) - loss * np.eye(ch.n), ev, np.zeros_like(ch.visc), 1e12, Q)[0]


def smooth(ch, power=2.0):
    """made-up smooth stirring in every wave: Stokes motions weighted down as they get finer; no direction, no height preferred by hand"""
    e, V = np.linalg.eigh(ch.visc)
    q = (V * ((1 + e / e[:, 1:, :1].min() / 10) ** -power)[..., None, :]) @ herm(V)
    q[:, 0] = 0
    return q


def forced(L, X, dt):
    """exact over a step: returns M = exp(dt L) and the integral of exp(s L) X exp(s L)^H over 0 < s < dt, by a short series and doubling.  Steady states don't depend on dt"""
    n = max(0, int(np.ceil(np.log2(max(np.abs(L).sum(-1).max() * dt, 1e-30) / 0.125))))
    h = dt / 2 ** n
    T, G = h * X, h * X
    for j in range(2, 10):                                               # T_j: h^j / j! times the j-1 fold L . + . L^H
        T = h / j * (L @ T + T @ herm(L))
        G = G + T
    E = expm(h * L)
    for _ in range(n):
        G, E = G + E @ G @ herm(E), E @ E
    return E, G


class March:
    """the same closure in real time, nothing taken as steady: G(t, t') and R(t') are kept for every birth time t' at an even step.
    fading(R, s) -> h at the middle of every age step, from the present R; cap(R) -> map of (G, R at the birth of G); both None for a closure with one rate.
    off: no exchange at all, for a control"""
    def __init__(self, ch, Um, R, dt, J, rate=0.0, fading=None, cap=None, Q=0, G=None, old=None, off=False):
        self.off = off
        self.ch, self.U, self.R, self.dt, self.J, self.rate, self.fading, self.cap, self.Q = ch, Um, R, dt, J, rate, fading, cap, Q
        self.G = [] if G is None else list(G)                            # ages dt, 2 dt, ...
        self.old = [] if old is None else list(old)
        self.t = 0.0

    def exchange(self, R, G, old):
        ch = self.ch
        if self.off:
            return np.zeros_like(R)
        G, old = [empty(ch) if self.cap is None else self.cap(R).start(empty(ch))] + G, [R] + old
        w = np.full(len(G), self.dt)
        w[0] /= 2
        w[-1] /= 2                                                       # the oldest age: the end of the window, or the first birth of all

        def one(j):
            F, S = ch.partners(G[j] @ old[j], G[j])
            return w[j] * (F + S @ old[j]) @ herm(G[j])
        if len(G) == 1:
            return np.zeros_like(R)
        with ThreadPoolExecutor(ch.threads) as ex:
            Y = sum(ex.map(one, range(len(G))))
        return Y + herm(Y)

    def step(self):
        """second order: exact linear motion over the step, exchange by the trapezoid"""
        ch, dt, R = self.ch, self.dt, self.R
        X = self.exchange(R, self.G, self.old) + self.Q
        f = ch.push(R) - ch.nu * ch.mu * self.U
        Uh = self.U + dt / 2 * f
        L = ch.linear(Uh)
        h = [] if self.off else self.fading(R, min(self.J, len(self.G) + 1)) if self.fading else [self.rate * empty(ch)] * self.J
        G, old = ([], []) if self.off else (([empty(ch)] + self.G)[:self.J], ([R] + self.old)[:self.J])
        G = [expm(dt * (L - h[j])) @ g for j, g in enumerate(G)]

        def go(X):
            M, I = forced(L, X, dt)
            A = M @ R @ herm(M) + I
            return (A + herm(A)) / 2
        R1 = go(X)
        Gc = G
        if self.cap:
            c = self.cap(R1)
            Gc = [c(g, r) for g, r in zip(G, old)]
        self.R = go((X + self.exchange(R1, Gc, old) + self.Q) / 2)
        v = dt / 2 * ch.nu * ch.mu
        self.U = ((1 - v) * self.U + dt / 2 * (ch.push(R) + ch.push(self.R))) / (1 + v)
        if self.cap:
            c = self.cap(self.R)
            G = [c(g, r) for g, r in zip(G, old)]
        self.G, self.old, self.t = G, old, self.t + dt
