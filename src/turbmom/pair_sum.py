"""Fast sum over partner waves for pair-average closures: products of fields in p + q = k, on waves spaced by ratio.

Numerics only: nothing here knows a closure. A field is given by its values at the nodes (kx_i >= 0, kz_j >= 0) with a parity
(even or odd) in each direction and a kind: "C" (falls steeply, like an average) or "G" (flat at birth, like a memory).

One direction at a time. Between the nodes a field is the fifth-degree spline in asinh(k/scale), with a stated envelope taken out for kind C.
The convolution of any two such basis functions is computed exactly (Gauss points between all knots). Then points x and weights are
found so that   sum over x of  W[l, x] F[x, i] F[x, j]   reproduces those convolutions: start from many points, drop the one whose loss
costs least, repeat, with least-squares weights. Points and weights depend on the nodes and the envelope, never on a field.
"""
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import minimize

_GL = {m: np.polynomial.legendre.leggauss(m) for m in (6, 8)}


def _panels(edges, m):
    x, w = _GL[m]
    a, h = edges[..., :-1], np.diff(edges, axis=-1) / 2
    return (a[..., None] + h[..., None] * (1 + x)).reshape(*edges.shape[:-1], -1), (h[..., None] * w).reshape(*edges.shape[:-1], -1)


class Axis:
    """One wave direction: nodes, basis, points and weights."""

    def __init__(self, n, kmax, r, scale=1.0, power=2.0, degree=5, slope=4 / 3, powers=(0, 1, 2), partner_powers=(0,), xmax=None, ncand=None,
                 ridge=1e-11, outputs=None, slide=200, smooth=0.7, rough=0.02):
        self.smooth, self.rough = smooth, rough
        self.n, self.kmax, self.r, self.scale, self.degree = n, kmax, r, scale, degree
        self.T = np.arcsinh(kmax / scale)
        self.k = scale * np.sinh(np.linspace(0, self.T, n))
        self.env = {"C": lambda k: (1 + (k / scale) ** 2) ** (-power / 2), "G": np.ones_like}
        t = np.linspace(0, self.T, n)
        full, eye = np.r_[-t[:0:-1], t], np.eye(n)
        self._sp = {}
        for par, sg in (("e", 1), ("o", -1)):
            Y = np.vstack([sg * eye[:0:-1], eye])
            if par == "o":
                Y[n - 1] = 0
            self._sp[par] = make_interp_spline(full, Y, k=degree)
        out = self.k if outputs is None else np.r_[self.k, outputs]
        self._build(out, slope, ridge, powers, partner_powers, xmax or 12 / scale, ncand or max(140, 3 * r), slide)

    def basis(self, k, kind, par):
        """basis functions at k of either sign, zero outside the range"""
        a = np.minimum(np.abs(k), self.kmax)
        B = self._sp[par](np.arcsinh(k.clip(-self.kmax, self.kmax) / self.scale)) * self.env[kind](a)[..., None] / self.env[kind](self.k)
        B[np.abs(k) > self.kmax * (1 + 1e-12)] = 0
        return B

    def _quad(self, xmax):
        k, w = _panels(np.unique(np.r_[self.k, np.arange(0, self.kmax, 4 / xmax)]), 8)
        self._q = k, {(kd, p): 2 * w[:, None] * self.basis(k, kd, p) for kd in "CG" for p in "eo"}

    def _forward(self, x, slope=False):
        """transforms of the basis functions at x, and their derivatives in x"""
        k, B = self._q
        c, s = np.cos(np.outer(x, k)), np.sin(np.outer(x, k))
        F = {key: (c if key[1] == "e" else s) @ b for key, b in B.items()}
        return (F, {key: ((-s if key[1] == "e" else c) * k) @ b for key, b in B.items()}) if slope else F

    def _exact(self, out):
        """exact convolutions B[kind of partner, parity a, parity b][l, i, j], first factor always of kind C"""
        kn = np.r_[-self.k[:0:-1], self.k]
        ed = np.sort(np.concatenate([np.broadcast_to(kn, (len(out), len(kn))), out[:, None] - kn], 1), 1).clip(-self.kmax, self.kmax)
        p, w = _panels(ed, 6)
        q = out[:, None] - p
        P = {a: self.basis(p, "C", a) for a in "eo"}
        Q = {(kd, a): self.basis(q, kd, a) for kd in "CG" for a in "eo"}
        return {(kd, a, b): np.einsum("lpi,lpj->lij", P[a] * w[..., None], Q[kd, b], optimize=True) for kd in "CG" for a in "eo" for b in "eo"}

    PAIRS = {"e": (("e", "e", 1), ("o", "o", -1)), "o": (("e", "o", 1), ("o", "e", 1))}

    def _targets(self, B, slope, powers, partner_powers):
        """expected sizes: lines through a two-dimensional field at several distances from the axis, times powers of the wave"""
        far = self.scale * np.array([0.0, 3.0, 0.2 * self.kmax / self.scale])
        steep = lambda pw: [(q**2 + self.scale**2 + self.k**2) ** (-slope) * (self.k + 0.3 * self.scale) ** m for q in far for m in pw]
        flat = [(self.k + 0.3 * self.scale) ** m for m in partner_powers]
        t = np.linspace(0, self.T, self.n)
        near = np.exp(-(((t[:, None] - t) / self.smooth) ** 2) / 2) + self.rough**2 * np.eye(self.n)  # neighbours vary together
        quad = [(a, b) for a in "eo" for b in "eo"]
        fam = {}
        for kd in "CG":
            ca, cb = np.array(steep(powers)), np.array(steep(partner_powers) if kd == "C" else flat)
            inv = 1 / (np.einsum("lij,ai,bj->lab", B[kd, "e", "e"], ca, cb, optimize=True) ** 2 + 1e-300)
            Ka, Kb = (np.einsum("ai,aj,ij->aij", c, c, near) for c in (ca, cb))
            VB = {q: sum(Ka[a] @ sum(inv[:, a, b, None, None] * (B[(kd,) + q] @ Kb[b]) for b in range(len(cb))) for a in range(len(ca))) for q in quad}
            fam[kd] = Ka, Kb, inv, VB, {q: (VB[q] * B[(kd,) + q]).sum((1, 2)) for q in quad}
        return fam

    def _normal(self, F, fam, kd, po, D=None):
        """normal equations of the weights; with D also the pieces of the gradient in x"""
        ca, cb, inv, VB, S = fam[kd]
        G, H, T, dG, dH = 0, 0, 0, 0, 0
        for a, b, sg in self.PAIRS[po]:
            A, C = F["C", a], F[kd, b]
            P, Q = np.einsum("xi,aij,yj->axy", A, ca, A, optimize=True), np.einsum("xi,bij,yj->bxy", C, cb, C, optimize=True)
            mix = lambda p, q: np.einsum("lab,bxy,axy->lxy", inv, q, p, optimize=True)
            G = G + mix(P, Q)
            AV = np.einsum("xi,lij->lxj", A, VB[a, b], optimize=True)
            H = H + sg * np.einsum("lxj,xj->lx", AV, C)
            T = T + S[a, b]
            if D is not None:
                dA, dC = D["C", a], D[kd, b]
                dP, dQ = np.einsum("xi,aij,yj->axy", dA, ca, A, optimize=True), np.einsum("xi,bij,yj->bxy", dC, cb, C, optimize=True)
                dG = dG + mix(dP, Q) + mix(P, dQ)
                dH = dH + sg * (np.einsum("lxj,xj->lx", AV, dC) + np.einsum("xi,lij,xj->lx", dA, VB[a, b], C, optimize=True))
        return G, H, T, dG, dH

    def _solve(self, G, H, ridge):
        d = np.sqrt(np.einsum("lxx->lx", G)) + 1e-300
        A = G / d[:, :, None] / d[:, None] + ridge * np.eye(G.shape[1])
        return A, H / d, d

    def _build(self, out, slope, ridge, powers, partner_powers, xmax, ncand, slide):
        n = self.n
        self._quad(2 * xmax)
        fam = self._targets(self._exact(out), slope, powers, partner_powers)
        node = {k: {kd: (f[0], f[1], f[2][s], {q: v[s] for q, v in f[3].items()}, {q: v[s] for q, v in f[4].items()}) for kd, f in fam.items()}
                for k, s in (("e", slice(0, n)), ("o", slice(1, n)))}
        keys = [(kd, po) for kd in "CG" for po in "eo"]
        X = 3 / self.kmax * np.sinh((np.arange(ncand) + 0.5) / ncand * np.arcsinh(xmax * self.kmax / 3))
        F = self._forward(X)
        full = {key: self._normal(F, node[key[1]], *key)[:2] for key in keys}
        keep = np.arange(ncand)
        while len(keep) > self.r:
            cost = 0
            for G, H in full.values():
                A, h, _ = self._solve(G[:, keep][:, :, keep], H[:, keep], ridge)
                iv = np.linalg.inv(A)
                cost = cost + (np.einsum("lxy,ly->lx", iv, h) ** 2 / np.einsum("lxx->lx", iv)).sum(0)
            keep = np.delete(keep, np.argsort(cost)[: max(1, (len(keep) - self.r) // 12) if len(keep) > 1.5 * self.r else 1])

        def loss(u):
            x = np.exp(u)
            F, D = self._forward(x, True)
            val, grad = 0, 0
            for key in keys:
                G, H, T, dG, dH = self._normal(F, node[key[1]], *key, D)
                A, h, d = self._solve(G, H, ridge)
                w = np.linalg.solve(A, h[..., None])[..., 0] / d
                res = np.maximum(T - (w * H).sum(1), 1e-300)
                val = val + res.sum()
                grad = grad + 2 * (w * np.einsum("lxy,ly->lx", dG, w) - w * dH).sum(0)
            return np.log(val), grad * x / val

        u = np.log(X[keep])
        self.before = np.exp(loss(u)[0] / 2)
        if slide:
            u = minimize(loss, u, jac=True, method="L-BFGS-B", bounds=[(np.log(1e-3 / self.kmax), np.log(2 * xmax))] * self.r, options=dict(maxiter=slide, maxcor=30)).x
        self.after = np.exp(loss(u)[0] / 2)
        self.x = np.sort(np.exp(u))
        self.F = self._forward(self.x)
        self.W, self.Wextra = {}, {}
        for key in keys:
            G, H, T, _, _ = self._normal(self.F, fam, *key)
            A, h, d = self._solve(G, H, ridge)
            w = np.linalg.solve(A, h[..., None])[..., 0] / d
            self.W[key], self.Wextra[key] = w[:n], w[n:]
            if key[1] == "o":
                self.W[key][0] = 0


class PairSum:
    """Products of real fields in physical space, all pairs of heights at once.

    A field f(kx, kz) is a complex array (n_x, M, n_z) at the nodes kx >= 0, kz >= 0; M is any batch (pairs of heights, components).
    Outside the quarter plane f(-kx, -kz) = conj f(kx, kz) and f(kx, -kz) = side * f(kx, kz), side = +1 or -1 (mirror across the span).
        P = forward(f, kind, side)          real array (2 r_x, M, r_z)
        backward(P1 * P2, partner, side)    = integral d2p f1(p) f2(k - p) at the nodes
    kind and partner: "C" for averages, "G" for memories; the first factor of a product is always an average.
    side of a product = product of the sides.
    """

    def __init__(self, x, z=None, dtype=np.float64):
        self.ax, self.az = x, z or x
        c = lambda d: {k: np.ascontiguousarray(v, dtype=dtype) for k, v in d.items()}
        self.Fx, self.Fz, self.Wx, self.Wz = c(self.ax.F), c({k: v.T for k, v in self.az.F.items()}), c(self.ax.W), c({k: v.T for k, v in self.az.W.items()})
        self.dtype = dtype

    def forward(self, f, kind, side=1):
        n, M, m = f.shape
        re, im = (np.ascontiguousarray(p, dtype=self.dtype).reshape(n, -1) for p in (f.real, f.imag))
        r = self.ax.r
        if side > 0:
            even, odd, back = self.Fx[kind, "e"] @ re, self.Fx[kind, "o"] @ im, self.Fz[kind, "e"]
        else:
            even, odd, back = -(self.Fx[kind, "e"] @ im), self.Fx[kind, "o"] @ re, self.Fz[kind, "o"]
        P = np.empty((2 * r, M * m), self.dtype)
        np.subtract(even, odd, out=P[:r])
        np.add(even, odd, out=P[r:])
        return (P.reshape(-1, m) @ back).reshape(2 * r, M, -1)

    def backward(self, P, partner="C", side=1):
        r, M = self.ax.r, P.shape[1]
        Q = (P.reshape(-1, P.shape[2]) @ self.Wz[partner, "e" if side > 0 else "o"]).reshape(2 * r, -1)
        even = self.Wx[partner, "e"] @ (Q[:r] + Q[r:])
        odd = self.Wx[partner, "o"] @ (Q[:r] - Q[r:])
        out = np.empty(even.shape, np.result_type(self.dtype, np.complex64))
        out.real, out.imag = (0.5 * even, -0.5 * odd) if side > 0 else (-0.5 * odd, -0.5 * even)
        return out.reshape(self.ax.n, M, -1)
