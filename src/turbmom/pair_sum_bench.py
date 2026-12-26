"""The fast partner sum as a drop-in part of the test bench (v2_bench.py): waves spaced by ratio, continuous (no box).

    net = RatioNet(kmax=50.0)                  14 waves and 28 points a direction
    ch = ratio_channel(net, Nv, nu)            ch.partners(C, G, age * U(y)) -> F, S as before

Averages are densities in (kx, kz): sums over waves become integrals, with the weights net.wx, net.wz.
Wave (0, 0) isn't solved by the bench. Its cell belongs to the integral, so the even fields there are filled in from the nearest nodes.
"""
import numpy as np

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


def ratio_channel(net, Nv, nu, **kw):
    """v2_bench.Channel on a RatioNet, with this partner sum"""
    from .v2_bench import Channel

    class RatioChannel(Channel):
        def _pressure(self, Nv):
            pass

    RatioChannel.partners = partners
    return RatioChannel(net, Nv, nu, **kw)
