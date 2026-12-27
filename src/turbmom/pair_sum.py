"""Fast sum over partner waves for pair-average closures: products of fields in p + q = k, on waves spaced by ratio.

Numerics only: nothing here knows a closure. A field is given by its values at the nodes (kx_i >= 0, kz_j >= 0) with a parity
(even or odd) in each direction and a kind: "C" (falls steeply, like an average) or "G" (flat at birth, like a memory).

One direction at a time. Between the nodes a field is the fifth-degree spline in asinh(k/scale), with a stated envelope taken out for kind C.
The convolution of any two such basis functions is computed exactly (Gauss points between all knots). Then points x and weights are
found so that   sum over x of  W[l, x] F[x, i] F[x, j]   reproduces those convolutions: start from many points, drop the one whose loss
costs least, repeat, with least-squares weights. Points and weights depend on the nodes and the envelope, never on a field.
"""
import ctypes
import hashlib
import os
import subprocess
import warnings
from pathlib import Path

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
                 ridge=1e-11, outputs=None, slide=200, smooth=0.7, rough=0.02, sweep=0.0, grow=1e4):
        self.smooth, self.rough, self.sweep, self.grow = smooth, rough, sweep, grow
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
        B = self._exact(out)
        fam = self._targets(B, slope, powers, partner_powers)
        B["k"] = np.abs(out)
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
        self.W, self.Wextra, self.strain = {}, {}, 0.0                       # strain: how much the weights amplify rounding
        for key in keys:
            w = self._weights(B, *key, slope, powers, partner_powers)
            self.W[key], self.Wextra[key] = w[:n], w[n:]
            if key[1] == "o":
                self.W[key][0] = 0

    def _weights(self, B, kd, po, slope, powers, partner_powers):
        """the final weights, by orthogonal factorisation: the normal equations above are good enough to place the points, but they lose
        half the digits, and gain and loss cancel by more than that leaves"""
        t = np.linspace(0, self.T, self.n)
        e, V = np.linalg.eigh(np.exp(-(((t[:, None] - t) / self.smooth) ** 2) / 2) + self.rough**2 * np.eye(self.n))
        root = V * np.sqrt(e)
        far = self.scale * np.array([0.0, 3.0, 0.2 * self.kmax / self.scale])
        up = lambda m: (self.k + 0.3 * self.scale) ** m
        steep = lambda pw: [(q**2 + self.scale**2 + self.k**2) ** (-slope) * up(m) for q in far for m in pw]
        big = lambda pw: [(1 + (self.k / self.scale) ** 2) ** -3.0 * up(m) for m in pw]
        A = [(c, 0) for c in steep(powers)] + [(c, 1) for c in big(powers) if self.sweep]
        P = [(c, 0) for c in (steep(partner_powers) if kd == "C" else [up(m) for m in partner_powers])] + [(c, 1) for c in big(partner_powers) if self.sweep and kd == "C"]
        lift = np.minimum(1 + (B["k"] / self.scale) ** 2, max(self.sweep, 1.0))                 # sweeping: gain and loss up to (k/scale)^2 times the net
        rows, rhs = [], []
        for ca, wa in A:
            for cb, wb in P:
                D, T = [], []
                for a, b, sg in self.PAIRS[po]:
                    La, Lb = ca[:, None] * root, cb[:, None] * root
                    D.append(np.einsum("xi,xj->ijx", self.F["C", a] @ La, self.F[kd, b] @ Lb).reshape(-1, self.r))
                    T.append(sg * (La.T @ B[kd, a, b] @ Lb).reshape(len(B["k"]), -1).T)
                q, R = np.linalg.qr(np.vstack(D))
                s = (lift if wa + wb == 1 else 1.0) / (np.einsum("lij,i,j->l", B[kd, "e", "e"], ca, cb) + 1e-300)
                rows.append(R)
                rhs.append((q.T @ np.vstack(T)).T * s[:, None])
                rows[-1] = R[None] * s[:, None, None]
        rows, rhs = np.concatenate(rows, 1), np.concatenate(rhs, 1)
        d = np.sqrt((rows**2).sum(1)) + 1e-300
        out = []
        for M, v, c in zip(rows, rhs, d):
            u, e, vt = np.linalg.svd(M / c, full_matrices=False)
            part, size = (v @ u) / np.maximum(e, 1e-300 + 1e-14 * e[0]), np.linalg.norm(v)
            # with points to spare, near-equal directions get huge weights of both signs, and rounding ruins the sum
            keep = np.sqrt(np.cumsum(part**2)) <= self.grow * size
            self.strain = max(self.strain, np.linalg.norm(part * keep) / size)
            out.append((part * keep) @ vt / c)
        return np.array(out)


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
        if dtype == np.float32 and max(self.ax.strain, self.az.strain) > 5000:
            warnings.warn("large weights: use fewer points (about twice the waves) or double precision")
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


# ---- the full vector sum: 27 fields forward, 54 back
SYM = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
_ID = ((0, 3, 4), (3, 1, 5), (4, 5, 2))
_S = (1, 1, -1)                                                          # mirror across the span: u, v even, w odd
SIDE_C = [_S[i] * _S[j] for i in range(3) for j in range(3)]
SIDE_G = [_S[a] * _S[l] * _S[c] for a in range(3) for l, c in SYM]
SIDE_GAIN = [_S[m] * _S[a] * _S[n] * _S[b] for m, a in SYM for n, b in SYM]
SIDE_LOSS = [_S[m] * _S[a] * _S[e] for m, a in SYM for e in range(3)]
_LIB = None


def _library():
    """the C++ products, compiled on first use into the same cache as flow3d_fast; None where there is no compiler"""
    global _LIB
    if _LIB is None:
        src = Path(__file__).with_name("_pair_products.cpp")
        flags = ["-O3", "-march=native", "-fPIC", "-shared", "-std=c++17"]
        folder = Path(os.environ.get("TURBMOM_BUILD_DIR", Path.home() / ".cache" / "turbmom"))
        so = folder / f"pair_products_{hashlib.sha256(src.read_bytes() + ' '.join(flags).encode()).hexdigest()[:16]}.so"
        try:
            if not so.exists():
                folder.mkdir(parents=True, exist_ok=True)
                tmp = so.with_suffix(f".{os.getpid()}.tmp")
                subprocess.run([os.environ.get("CXX", "g++"), *flags, str(src), "-o", str(tmp)], check=True, capture_output=True)
                os.replace(tmp, so)
            _LIB = ctypes.CDLL(str(so))
        except (OSError, subprocess.CalledProcessError):
            _LIB = False
    return _LIB or None


def products(c, g, plain=False):
    """c: 9 arrays C_ij, g: 18 arrays g_a,(lc) on the points -> 36 gains C_mn C_ab + C_mb C_an, 18 losses 2 sum_l (C_ml g_a,le + C_al g_m,le)"""
    lib = None if plain else _library()
    if lib and all(a.flags.c_contiguous for a in (*c, *g)):
        out = np.empty((54,) + c[0].shape, c[0].dtype)
        ptr = lambda L: (ctypes.c_void_p * len(L))(*[a.ctypes.data for a in L])
        (lib.products_f if out.dtype == np.float32 else lib.products_d)(ptr(c), ptr(g), ptr(out), ctypes.c_long(c[0].size))
        return out[:36], out[36:]
    C, G = (lambda i, j: c[3 * i + j]), (lambda a, l, m: g[6 * a + _ID[l][m]])
    gain = np.array([C(m, n) * C(a, b) + C(m, b) * C(a, n) for m, a in SYM for n, b in SYM])
    return gain, np.array([2 * sum(C(m, l) * G(a, l, e) + C(a, l) * G(m, l, e) for l in range(3)) for m, a in SYM for e in range(3)])


def vector_sum(ps, C, g, chunk=16, plain=False, shift=None):
    """C (9, n_x, M, n_z) and g (18, n_x, M, n_z) at the nodes for M pairs of heights -> gain (36, n_x, M, n_z), loss (18, n_x, M, n_z)

    g_a,(lc) = the memory's answer in component a to a symmetric unit flux (lc), its derivative included; derivatives of the
    results stay outside. shift: one distance X per pair; the three waves are taken with their phases exp(-i k_x X) removed, which
    cancels exactly in p + q = k whatever X is, and leaves smoother fields to interpolate. Give X = age x mean speed of the
    two heights: without it the losses in a channel were off by 6 to 16 percent. Work goes in chunks of pairs that fit the cache; chunks are independent, so threads may share them out."""
    M = C.shape[2]
    if shift is not None:
        turn = np.exp(1j * np.outer(ps.ax.k, shift))[:, :, None].astype(np.result_type(ps.dtype, np.complex64))
        C, g = C * turn, g * turn
    out = np.empty((36,) + C.shape[1:], np.result_type(ps.dtype, np.complex64)), np.empty((18,) + C.shape[1:], np.result_type(ps.dtype, np.complex64))
    for s in range(0, M, chunk):
        q = slice(s, min(M, s + chunk))
        a, b = products([ps.forward(C[i][:, q], "C", SIDE_C[i]) for i in range(9)], [ps.forward(g[i][:, q], "G", SIDE_G[i]) for i in range(18)], plain)
        for o, P, kind, side in ((out[0], a, "C", SIDE_GAIN), (out[1], b, "G", SIDE_LOSS)):
            for i, v in enumerate(side):
                o[i][:, q] = ps.backward(P[i], kind, v)
    if shift is not None:
        for o in out:
            o *= turn.conj()
    return out

