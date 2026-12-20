"""Orr-Sommerfeld absolute-instability solver with a variable eddy viscosity. SCREEN-GRADE (sketch lane, I27).

Perturbation streamfunction psi = phi(y) exp(i(alpha x - omega t)); turbulent OS with nu_T(y) = nu + nu_t(y)
(Reynolds & Hussain 1972 form):
    i omega (D2 - a2) phi = i a [U (D2 - a2) - U''] phi - [nu_T (D2-a2)^2 + 2 nu_T' D (D2-a2) + nu_T'' (D2+a2)] phi
Boundary conditions phi = phi' = 0 at both ends (wall, or a far lid). Chebyshev collocation on [y0, y1].

The absolute growth rate omega_0i is omega_i at the saddle d omega / d alpha = 0 of the most unstable temporal
branch, found by Newton iteration in the complex alpha plane from the temporal maximum (continuation tracking).
omega_0i <= max over real alpha of omega_i, so a temporally stable profile is absolutely stable; then the temporal
maximum is returned as an upper bound and no saddle search is made. The Briggs-Bers pinch condition is not checked
separately (stated limitation).
"""
from __future__ import annotations
import numpy as np
import scipy.linalg as sl


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.r_[2.0, np.ones(N - 1), 2.0] * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return D, x


class OS:
    def __init__(self, N, y0, y1, prof, beta=0.98):
        """prof(y) -> (U, U'', nuT, nuT', nuT''). Kosloff-Tal-Ezer map xi = arcsin(beta x)/arcsin(beta) (beta=0 linear),
        which spreads the Chebyshev points towards uniform spacing while keeping the end clustering moderate."""
        D, x = cheb(N)
        if beta > 0:
            q = np.arcsin(beta * x) / np.arcsin(beta); dq = beta / np.arcsin(beta) / np.sqrt(1 - (beta * x) ** 2)
        else:
            q, dq = x, np.ones_like(x)
        self.y = y0 + (y1 - y0) * (1 - q) / 2          # x=1 -> y0
        J = -(y1 - y0) / 2 * dq                         # dy/dx
        self.D1 = D / J[:, None]; self.D2 = self.D1 @ self.D1; self.D3 = self.D2 @ self.D1; self.D4 = self.D2 @ self.D2
        U, U2, n0, n1, n2 = prof(self.y)
        self.U, self.U2, self.n0, self.n1, self.n2 = U, U2, n0, n1, n2
        self.N = N; self.I = np.eye(N + 1)
        self.crange = (U.min() - 0.1 * np.ptp(U), U.max() + 0.1 * np.ptp(U))
        self.cmid, self.crad = 0.5 * (U.max() + U.min()), 0.5 * np.ptp(U) * 1.05   # Howard semicircle (inviscid bound)

    def mats(self, a):
        I, D1, D2, D4 = self.I, self.D1, self.D2, self.D4
        L = D2 - a * a * I
        A = 1j * a * (self.U[:, None] * L - np.diag(self.U2))
        V = self.n0[:, None] * (D4 - 2 * a * a * D2 + a ** 4 * I) + 2 * self.n1[:, None] * (self.D3 - a * a * D1) \
            + self.n2[:, None] * (D2 + a * a * I)
        A = A - V
        B = 1j * L
        N = self.N
        for r, row in ((0, I[0]), (N, I[N]), (1, D1[0]), (N - 1, D1[N])):
            A[r] = row; B[r] = 0
        return A, B

    def eigs(self, a):
        A, B = self.mats(a)
        w = sl.eig(A, B, right=False)
        w = w[np.isfinite(w)]
        return w

    def physical(self, a, w):
        ar = a.real if abs(a.real) > 1e-12 else 1e-12
        c = w.real / ar
        lo, hi = self.crange
        cc = w / a
        semi = np.abs(cc - self.cmid) <= self.crad
        return w[(c > lo) & (c < hi) & semi & (np.abs(w) < 1e3 * (abs(a) * (abs(self.U).max() + 1)))]

    def verified(self, a, other):
        """Eigenvalues of this grid that reappear on the other grid (spurious-mode rejection)."""
        w = self.physical(a, self.eigs(a))
        if other is None or len(w) == 0: return w
        w2 = other.eigs(a)
        tol = 0.01 * abs(a) * np.ptp(self.U) + 1e-3 * np.abs(w)
        return w[np.array([np.min(np.abs(w2 - x)) for x in w]) < tol]

    def temporal_max(self, alphas, other=None):
        best = (-np.inf, None, None)
        for a in alphas:
            w = self.verified(a, other)
            if len(w) == 0: continue
            k = int(np.argmax(w.imag))
            if w[k].imag > best[0]: best = (float(w[k].imag), a, w[k])
        return best

    def track(self, a, guess):
        w = self.eigs(a)
        return w[int(np.argmin(np.abs(w - guess)))]

    def saddle(self, a0, w0, it=40, tol=1e-8, maxstep=0.15):
        """Newton on d omega/d alpha = 0 with continuation. Returns (alpha0, omega0, converged)."""
        a, w = complex(a0), complex(w0)
        for _ in range(it):
            h = 1e-4 * max(abs(a), 1e-2)
            wp = self.track(a + h, w); wm = self.track(a - h, w); w = self.track(a, w)
            g = (wp - wm) / (2 * h); gg = (wp - 2 * w + wm) / h ** 2
            if gg == 0: return a, w, False
            da = -g / gg
            lim = maxstep * max(abs(a), 0.05)
            if abs(da) > lim: da *= lim / abs(da)
            wn = w + g * da + 0.5 * gg * da * da
            a = a + da
            w = self.track(a, wn)
            if abs(da) < tol * max(abs(a), 1): break
        h = 1e-4 * max(abs(a), 1e-2)
        g = (self.track(a + h, w) - self.track(a - h, w)) / (2 * h)
        return a, w, bool(abs(g) < 1e-4 * max(abs(self.U).max(), 1))

    def omega0(self, alphas, starts=(-0.3, -0.7), other=None):
        """Return dict: temporal max, and saddle omega_0 (or the temporal bound if temporally stable).
        other: an OS object on a second grid; temporal modes and the saddle must reappear on it."""
        wi_max, a_star, w_star = self.temporal_max(alphas, other)
        out = dict(wi_temporal=wi_max, a_temporal=a_star)
        if a_star is None:
            out.update(w0i=-np.inf, kind="no physical mode"); return out
        if wi_max <= 0:
            out.update(w0i=wi_max, kind="temporal bound", a0=None); return out
        best = None; allsad = []
        for s in starts:
            try:
                a, w, ok = self.saddle(a_star * (1 + 1j * s), self.track(a_star * (1 + 1j * s), w_star))
            except Exception:
                continue
            if not ok or a.real <= 0.05 * a_star: continue
            if other is not None:
                w2 = other.track(a, w)
                if abs(w2 - w) > 0.01 * abs(a) * np.ptp(self.U) + 1e-3 * abs(w): continue
            allsad.append((complex(a), complex(w)))
            if best is None or w.imag > best[1].imag: best = (a, w)
        if best is None:
            out.update(w0i=np.nan, kind="saddle not found"); return out
        out.update(w0i=float(best[1].imag), w0r=float(best[1].real), a0=best[0], kind="saddle", saddles=allsad)
        return out
