"""Kaneda's memory and the answer of his theory to our nudges, on the waves of the box itself (no endless range).
   dG_k/dt = -(nu k^2 + mu_k) G_k,  mu_k(t) = sum_p k^2 p^2 (1-m^2)^2 / |k+p|^2  U_p int_0^t G_p,   U_p = energy of wave p
   F_k = int dt' sum_(k+p+q=0) 2 [ A_kk U_p U_q + 2 A_kp U_k U_q ] G_k G_p G_q (t-t')"""
import ctypes, subprocess, hashlib, os
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SHELLS = [(0.5, 2.5), (2.5, 5.0), (5.0, 8.0), (8.0, 12.7), (12.7, 16.0), (16.0, 32.0), (32.0, 1e9)]     # Q1 Q2 A B gap S rest


def lib():
    src = HERE / "tri.cpp"; so = Path(os.environ.get("TMPDIR", "/tmp")) / ("tri_%s.so" % hashlib.md5(src.read_bytes()).hexdigest()[:10])
    if not so.exists():
        subprocess.check_call(["g++", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", str(src), "-o", str(so)])
    return ctypes.CDLL(str(so))


P = lambda a: a.ctypes.data_as(ctypes.c_void_p)


class Theory:
    def __init__(self, N, nu):
        self.N, self.nu, self.K2, self.lib = N, nu, int((N / 3) ** 2 + 1e-9), lib()
        self.M = np.zeros((self.K2 + 1,) * 2); self.lib.damping(self.K2, P(self.M))
        k = np.sqrt(np.arange(self.K2 + 1)); self.k = k
        self.sh = np.full(self.K2 + 1, -1, np.int32)
        for i, (a, b) in enumerate(SHELLS):
            self.sh[(k >= a) & (k < b)] = i
        self.sh[0] = -1

    def memory(self, U, t, eddy=False):
        """G[k2, t] on the uniform grid t; trapezoid with one corrector pass, second order"""
        h, n = t[1] - t[0], len(t); G = np.zeros((self.K2 + 1, n)); G[:, 0] = 1; Y = np.zeros_like(G)
        I, X = np.zeros(self.K2 + 1), np.zeros(self.K2 + 1); mu0 = np.zeros(self.K2 + 1); v = self.nu * np.arange(self.K2 + 1)
        for j in range(1, n):
            g = G[:, j - 1] * np.exp(-(v + mu0) * h)
            for _ in range(2):
                mu = self.M @ (U * (I + h / 2 * (G[:, j - 1] + g)))
                g = np.exp(-(v * t[j] + X + h / 2 * (mu0 + mu)))
            I += h / 2 * (G[:, j - 1] + g); X += h / 2 * (mu0 + mu); mu0 = mu; G[:, j] = g; Y[:, j] = X
        return (G, Y) if eddy else G                                                # Y = eddy part of -ln G

    def tables(self, U, G, R=None):
        ns, nt = len(SHELLS), G.shape[1]; g = np.zeros((ns,) * 3 + (nt,)); l = np.zeros_like(g); Gf = np.ascontiguousarray(G, dtype=np.float32); Rf = Gf if R is None else np.ascontiguousarray(R, dtype=np.float32)
        self.lib.tables(self.K2, ns, nt, P(self.sh), P(np.ascontiguousarray(U)), P(Gf), P(Rf), P(g), P(l))
        return g, l


Q1, Q2, A, Bs, GAP, S, REST = range(7)


def members(c):
    """ordered shell triples (K,P,Q) of a class"""
    H = (A, Bs); out = set()
    from itertools import permutations, product
    base = {"L": product(H, H, (Q1,)), "M": product(H, H, (Q2,)), "E": product(H, H, H), "S": product((A,), (S,), (S,))}[c]
    for x in base:
        out |= set(permutations(x))
    return sorted(out)


def direct(c, g, l):
    """answer of every shell to a signed nudge of class c: the integrand of F_K over the age: [shell, lag]"""
    F = np.zeros((g.shape[0], g.shape[-1]))
    for K, Pp, Q in members(c):
        F[K] += g[K, Pp, Q] + 2 * l[K, Pp, Q]
    return F


OUT = {"L": Bs, "M": Bs, "E": Bs, "S": S}
