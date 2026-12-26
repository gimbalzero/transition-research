"""The fast partner sum as a drop-in part of the test bench (v2_bench.py): waves spaced by ratio, continuous (no box).

    net = RatioNet(kmax=50.0)                  14 waves and 28 points a direction
    ch = ratio_channel(net, Nv, nu)            ch.partners(C, G, age * U(y)) -> F, S as before

Averages are densities in (kx, kz): sums over waves become integrals, with the weights net.wx, net.wz.
Wave (0, 0) isn't solved by the bench. Its cell belongs to the integral, so the even fields there are filled in from the nearest nodes.
"""
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import scipy.linalg as sl

from .pair_sum import SIDE_C, SIDE_G, SYM, Axis, PairSum, _panels, vector_sum

RY = np.array([1.0, -1.0, 1.0])
herm = lambda a: np.conj(np.swapaxes(a, -1, -2))


class RatioNet:
    def __init__(self, kmax=50.0, n=14, r=28, scale=1.0, kmax_z=None, n_z=None, scale_z=None, single=True, **kw):
        x = Axis(n, kmax, r, scale=scale, **kw)
        same = (kmax_z or kmax, n_z or n, scale_z or scale) == (kmax, n, scale)
        z = x if same else Axis(n_z or n, kmax_z or kmax, r, scale=scale_z or scale, **kw)
        self.sum = PairSum(x, z, np.float32 if single else np.float64)
        self.nx, self.nz, self.kx, self.kz = x.n, z.n, x.k, z.k
        self.wx, self.wz = self.weights(x), self.weights(z)

    @staticmethod
    def weights(ax):
        """integral over both signs of k of the basis functions of the averages"""
        k, w = _panels(ax.k, 8)
        return 2 * w @ ax.basis(k, "C", "e")


def at_zero(f, kx, kz):
    """f [n_x, M, n_z]: value at (0, 0) of the part even in both directions, from the two nearest nodes on each axis"""
    line = lambda a, b, k: (a * k[2] ** 2 - b * k[1] ** 2) / (k[2] ** 2 - k[1] ** 2)
    return (line(f[1, :, 0], f[2, :, 0], kx) + line(f[0, :, 1], f[0, :, 2], kz)).real / 2


def partners(self, C, G, drift=None, chunk=16):
    """drift: age x U(y) on the half heights; exact whatever is given, but needed for accuracy in a mean flow"""
    nh, nw, net = self.nh, self.nw, self.net
    nx, nz, ct = net.nx, net.nz, np.complex64 if net.sum.dtype == np.float32 else complex
    pair = lambda a, r: np.stack([a[0] + a[1], r * (a[0] - a[1])], 0)                             # at (y, y') and (y, -y')
    c = pair((self.f_ @ C.astype(self.ct) @ herm(self.f_)).reshape(2, nw, 3, nh, 3, nh), RY[:, None])
    k = pair((self.f_ @ G.astype(self.ct) @ self.g_).reshape(2, nw, 3, nh, 6, nh), np.array([RY[i] * RY[j] for i, j in SYM])[:, None])
    def lay(a, m, side):                                                                            # -> [field, x, (sign, y, y'), z]
        a = a.transpose(2 + 0, 4, 1, 0, 3, 5).reshape(3 * m, nz, nx, 2 * nh * nh).transpose(0, 2, 3, 1).astype(ct)
        for i, s in enumerate(side):
            a[i][0, :, 0] = at_zero(a[i], net.kx, net.kz) if s > 0 else 0
        return a
    c, k = lay(c, 3, SIDE_C), lay(k, 6, SIDE_G)
    F_, S_ = vector_sum(net.sum, c, k, chunk, shift=None if drift is None else np.tile(np.add.outer(drift, drift).ravel() / 2, 2))
    sy = np.array([RY[i] * RY[j] for i, j in SYM])
    back = lambda a, m: a.reshape(6, m, nx, 2, nh, nh, nz).transpose(6, 2, 3, 0, 4, 1, 5).reshape(nw, 2, 6 * nh, m, nh)  # [wave, sign, (a, y), b, y']
    F_, S_ = back(F_, 6).copy(), back(S_, 3).copy()
    F_[:, 1] *= sy[:, None].astype(F_.real.dtype)
    S_[:, 1] *= RY[:, None].astype(S_.real.dtype)
    F, S = np.empty((2, nw, self.n, self.n), complex), np.empty((2, nw, self.n, self.n), complex)
    for s in (0, 1):
        F[s] = 2 * self.gwh_[s] @ (F_[:, 0] + (1 - 2 * s) * F_[:, 1]).reshape(nw, 6 * nh, 6 * nh) @ self.gw_[s]
        S[s] = 2 * self.gwh_[s] @ (S_[:, 0] + (1 - 2 * s) * S_[:, 1]).reshape(nw, 6 * nh, 3 * nh) @ self.fw_[s]
    F[:, 0] = S[:, 0] = 0
    return F, S


# ---- pressure fading of form 1c.  phi = Q d_i d_j (a_j v_i) = Q (d_i a_j)(d_j v_i), Q the inverse Laplacian with zero normal gradient, so
#   h_k = 2 sum_p  (d_j v_i)^* [ d_i d'_l J_jm(p; y, y') ] g_{k-p}(y, y') (d'_m v_l)          one derivative on each swirl: no cancellation
# The mode of g that is constant in y is 1/q^2 / 2 and can't be interpolated near q = 0: 1/q^2 = 1/(q^2 + c) + c / (q^2 (q^2 + c)); the second
# part keeps both derivatives on the kernel, where it is bounded.  Exact for every c > 0.
def fading_setup(self, Nv, c=4.0):
    L, nh, y = np.polynomial.legendre, self.nh, self.y
    d = Nv + 4
    P = [np.stack([L.legval(y, L.legder(np.eye(d)[j], m)) if j >= m else 0 * y for j in range(d)], 1) for m in (0, 1)]
    mu, X = sl.eigh((P[1].T * self.w) @ P[1], (P[0].T * self.w) @ P[0])
    P = P[0] @ X
    t = np.sign((P[:nh] * P[::-1][:nh]).sum(0))
    self.fade_c, self.fade_mu, self.fade_P, self.fade_t = c, mu, P[:nh], t
    D = np.stack([np.asarray(a).reshape(self.nw, 3, len(y), self.M) for a in self.dF], 1)[:, :, :, :nh]            # [wave, j, i, y, a] = d_j F_i
    D = np.stack([D[..., b] for b in self.block])
    self.grad_ = D.reshape(2, self.nw, 9 * nh, self.n).astype(self.ct)
    self.gradw_ = (D * self.w[:nh, None]).reshape(2, self.nw, 9 * nh, self.n).astype(self.ct)
    self.gradwh_ = herm(self.gradw_)
    self.R9 = np.array([RY[j] * RY[i] for j in range(3) for i in range(3)])
    self.S9 = [int((1, 1, -1)[j] * (1, 1, -1)[i]) for j in range(3) for i in range(3)]


def fading_kernels(self, KX, KZ):
    """on nodes KX, KZ: the smooth kernel [.., sign, y, y'] and the bounded part for (i, j, l, m) in x, z (times the constant 1/2)"""
    q2, c, mu = KX**2 + KZ**2, self.fade_c, self.fade_mu
    inv = 1 / (np.where(np.arange(len(mu)) == 0, c, mu) + q2[..., None])
    g = np.stack([np.einsum("...n,yn,un->...yu", inv * s, self.fade_P, self.fade_P, optimize=True) for s in (np.ones(len(mu)), self.fade_t)], -3)
    q = {0: KX, 2: KZ}
    rest = {(i, j, l, m): 0.5 * q[i] * q[j] * q[l] * q[m] * c / np.maximum(q2 * (q2 + c), 1e-30) for i in q for j in q for l in q for m in q}
    return g, rest


def fade_on(self, J, kernels, forward, backward):
    """h of every wave. forward(field [wave, D], side), backward(points, side) work on whichever net; kernels already on its points"""
    nh, nw, g, rest = self.nh, self.nw, *kernels
    J = J.astype(self.ct)
    J[:, 0] = 0
    split = lambda B, m, r: (lambda a: np.stack([a[0] + a[1], r[:, None] * (a[0] - a[1])], 1))((B @ J @ herm(B)).reshape(2, nw, m, nh, m, nh))   # [wave, sign, ..]
    dJ = split(self.grad_, 9, self.R9)                                                      # d_i a_j, d'_l a_m
    H = np.empty((nw, 2, 9, nh, 9, nh), self.ct)

    def field(q):
        i, j, l, m = q
        side = self.S9[3 * i + j] * self.S9[3 * l + m]
        x = forward(dJ[:, :, 3 * i + j, :, 3 * l + m].reshape(nw, -1), side)
        x *= g
        H[:, :, 3 * j + i, :, 3 * m + l] = backward(x, side).reshape(nw, 2, nh, nh)
    with ThreadPoolExecutor(self.threads) as ex:
        list(ex.map(field, np.ndindex(3, 3, 3, 3)))
    H[:, 1] *= self.R9[:, None]
    out = np.stack([self.gradwh_[s] @ (H[:, 0] + (1 - 2 * s) * H[:, 1]).reshape(nw, 9 * nh, 9 * nh) @ self.gradw_[s] for s in (0, 1)])
    a = split(self.f_, 3, RY)
    H = np.zeros((nw, 2, 3, nh, 3, nh), self.ct)
    S = (1, 1, -1)
    x = {(j, m): forward(a[:, :, j, :, m].reshape(nw, -1), S[j] * S[m]) for j in (0, 2) for m in (0, 2)}
    for i in (0, 2):
        for l in (0, 2):
            H[:, :, i, :, l] = backward(sum(x[j, m] * rest[i, j, l, m] for j in (0, 2) for m in (0, 2)), S[i] * S[l]).reshape(nw, 2, nh, nh)
    H[:, 1] *= RY[:, None]
    out = 4 * (out + np.stack([self.fwh_[s] @ (H[:, 0] + (1 - 2 * s) * H[:, 1]).reshape(nw, 3 * nh, 3 * nh) @ self.fw_[s] for s in (0, 1)]))
    out[:, 0] = 0
    return ((out + herm(out)) / 2).astype(complex)


class FadeNet:
    """the ratio net, two nodes longer: k near the end meets pressure waves beyond it"""

    def __init__(self, net, r=None, more=2):
        self.net, self.more = net, more
        far = lambda ax: Axis(ax.n + more, ax.scale * np.sinh(ax.T * (ax.n - 1 + more) / (ax.n - 1)), r or ax.r + 4, scale=ax.scale)
        x = far(net.sum.ax)
        z = x if net.sum.az is net.sum.ax else far(net.sum.az)
        self.sum = PairSum(x, z, net.sum.dtype)

    def kernels(self, ch):
        s = self.sum
        KX, KZ = np.meshgrid(s.ax.k, s.az.k, indexing="ij")
        g, rest = fading_kernels(ch, KX, KZ)
        lay = lambda a: a.reshape(len(s.ax.k), len(s.az.k), -1).transpose(0, 2, 1) + 0j
        S = (1, 1, -1)
        return s.forward(lay(g), "G", 1), {q: s.forward(lay(v), "G", S[q[0]] * S[q[1]] * S[q[2]] * S[q[3]]) for q, v in rest.items()}

    def forward(self, f, side):
        n, m = self.net.nx, self.net.nz
        a = np.zeros((n + self.more, f.shape[1], m + self.more), f.dtype)
        a[:n, :, :m] = f.reshape(m, n, -1).transpose(1, 2, 0)
        a[0, :, 0] = at_zero(a, self.net.kx, self.net.kz) if side > 0 else 0
        return self.sum.forward(a, "C", side)

    def backward(self, P, side):
        n, m = self.net.nx, self.net.nz
        return self.sum.backward(P, "G", side)[:n, :, :m].transpose(2, 0, 1).reshape(n * m, -1)


def ratio_channel(net, Nv, nu, **kw):
    """v2_bench.Channel on a RatioNet, with this partner sum and this fading"""
    from .v2_bench import Channel

    class RatioChannel(Channel):
        def _pressure(self, Nv):
            fading_setup(self, Nv)
            self.fade_net = self.fade_kernels = None

        def fade(self, J):
            if self.fade_net is None:
                self.fade_net = FadeNet(net)
                self.fade_kernels = self.fade_net.kernels(self)
            return fade_on(self, J, self.fade_kernels, self.fade_net.forward, self.fade_net.backward)

    RatioChannel.partners = partners
    return RatioChannel(net, Nv, nu, **kw)


def cap_one(job):
    """in place of v2_bench_cap.one: r, S, border -> M, certified?, number of cut motions"""
    from .cap_newton import cap
    r, S, border = job
    M, ok, _, _ = cap(r, S, 1e-3 * border)
    return M, ok, int((np.linalg.eigvalsh(M) < 1 - 1e-4).sum())


def renew_together(ch, ev, Um, R, Q=0, drift=None, dt=1e12, tol=0.1, most=20, threads=4):
    """one renewal with only the memory G held: gain and loss are solved for together, by GMRES over all waves at once.

    ev: what v2_bench.evaluate returned for (Um, R). The bench's own renewal (F and S held) serves as the guide.
    Each inner step costs one more partner sum over all ages, none of the memory. drift(tau) -> age x U(y) for a RatioNet, or None.
    Returns the new R and the number of inner steps."""
    from .v2_bench import solve_waves
    L, w, ages = ch.linear(Um), ev["w"], ev["ages"]
    sym = lambda A: A + herm(A)
    size = np.sqrt(ch.mult[None, :, None, None])

    def sums(X):
        call = lambda q: ch.partners(q[0] @ X, q[0]) if drift is None else ch.partners(q[0] @ X, q[0], drift(q[1]))
        with ThreadPoolExecutor(threads) as ex:
            return list(ex.map(call, zip(ev["G"], ages)))

    def linear(d):
        """change of L R + Y + h.c. - R/dt when R changes by d (hermitian), G held; F is a square, S and what it acts on a product"""
        e = 1e-3 * np.sqrt(ch.total(R @ R) / max(ch.total(d @ d), 1e-300))
        plus = sums(R + e * d)
        out = L @ d - d / (2 * dt)
        for wj, G, F, S, (F1, S1) in zip(w, ev["G"], ev["F"], ev["S"], plus):
            out = out + wj * ((F1 - F) / e + S1 @ d + (S1 - S) @ R / e) @ herm(G)
        return sym(out)

    from .v2_bench import exchange
    res = sym(L @ R) + exchange(ev, R) + Q
    res[:, 0] = 0
    guide = lambda b: solve_waves(L, dict(ev, F=0 * ev["F"]), np.zeros_like(R), dt, b, tol=1e-3, threads=threads)[0]
    dot = lambda a, b: float((np.conj(a * size) * (b * size)).sum().real)
    beta = np.sqrt(dot(res, res))
    q, z, H = [-res / beta], [], np.zeros((most + 1, most))
    for m in range(most):
        z.append(guide(-q[-1]))
        v = linear(z[-1])
        v[:, 0] = 0
        for i, b in enumerate(q):
            H[i, m] = dot(b, v)
            v = v - H[i, m] * b
        H[m + 1, m] = np.sqrt(dot(v, v))
        q.append(v / (H[m + 1, m] + 1e-300))
        rhs = np.zeros(m + 2)
        rhs[0] = beta
        y = np.linalg.lstsq(H[: m + 2, : m + 1], rhs, rcond=None)[0]
        if np.linalg.norm(H[: m + 2, : m + 1] @ y - rhs) < tol * beta:
            break
    d = sum(a * b for a, b in zip(y, z))
    return inside(R, (d + herm(d)) / 2), m + 1


def inside(R, d, border=1e-6, keep=0.2):
    """R + d, kept possible: measured against R, a motion that would fall below `keep` of its energy in this step is held there; all others
    take the full step.  (Holding back whole waves instead brings the crawl back.)  This bends the way to a steady state, not the state."""
    e, V = np.linalg.eigh(R)
    q = np.sqrt(np.maximum(e, border * np.maximum(e[..., -1:], 1e-300)))
    lam, W = np.linalg.eigh((herm(V) @ (R + d) @ V) / q[..., None] / q[..., None, :])
    A = V @ (q[..., None] * W)
    return (A * np.maximum(lam, keep)[..., None, :]) @ herm(A)
