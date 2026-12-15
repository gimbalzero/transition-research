"""Operator legs from the reduced LRA propagators (DERIV_LRA_T 9.22.6 item 1).  The same code as fp89_a6pp_gate.OpTables
(copied, not moved, so that fp89's committed log stays valid without an hours-long replay; check D8 shows the two give
identical rates on a real state).  rho[j] holds the reduced propagators at the table angle pi j / Nt on TAU5 (an array
or a memory-mapped .npy/.npz member)."""
import numpy as np
from .ops import Ops
from .solve import sol_basis_smooth


class OpTables:
    def __init__(self, g, rho, TAU5):
        self.g, self.rho, self.TAU5 = g, rho, TAU5; self.Nt = len(rho); self.n = g.n
        self.U3 = np.tile(Ops(g, 0.0).lnxi, 3)
        self.SS = []
        for j in range(self.Nt):
            ops = Ops(g, np.pi * j / self.Nt); S, Sl = sol_basis_smooth(ops, None, weighted=True)
            self.SS.append((S, Sl, ops.c))
        self.h = TAU5[1] - TAU5[0]; self._sc = {}

    def gl(self, j, cj, s):
        """G_L at table angle j (conjugated if cj) and lag s >= 0 (zero beyond TMAX5)."""
        n = self.n
        if s >= self.TAU5[-1]:
            return np.zeros((3 * n, 3 * n), complex)
        x = s / self.h; l = int(np.floor(x)); f = x - l
        rh = (1 - f) * self.rho[j][l] + f * self.rho[j][l + 1]
        S, Sl, c = self.SS[j]; G = np.exp(1j * c * self.U3 * s)[:, None] * (S @ rh @ Sl)
        return G.conj() if cj else G

    def scale(self, c):
        key = round(float(c), 13)
        if key not in self._sc:
            self._sc[key] = np.kron(np.eye(3), self.g.scale_matrix(c))
        return self._sc[key]

    def G(self, m, P, taus):
        """Eulerian operator legs of mode m (P its projector) at the lags taus, frame |k| = 1."""
        Nt = self.Nt
        a = np.hypot(*m); phi = np.arctan2(m[1], m[0]) % (2 * np.pi)
        x = phi / (np.pi / Nt); i0 = int(np.floor(x)) % (2 * Nt); fr = x - np.floor(x); i1 = (i0 + 1) % (2 * Nt)
        Sa, Si = self.scale(a), self.scale(1.0 / a); out = []
        for t in taus:
            GL = (1 - fr) * self.gl(i0 % Nt, i0 >= Nt, a * t) + fr * self.gl(i1 % Nt, i1 >= Nt, a * t)
            Ge = np.exp(-1j * m[0] * self.U3 * t)[:, None] * (Sa @ GL @ Si)
            out.append(P @ Ge @ P)
        return np.array(out)
