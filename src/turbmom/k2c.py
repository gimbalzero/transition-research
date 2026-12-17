"""Fixed pieces of the D81 K2c runs (reports/turbmom_derivations.md, D81 §10.2), committed before the run script so
that the frozen text can point at code rather than at words (judge report rev9, fixes 4 and 5).

seed_modes(S, seed, A, M=15)  the random divergence-free start, exactly:
    rng = numpy.random.default_rng(seed)
    cr = rng.standard_normal((M, 11)); ci = rng.standard_normal((M, 11))
    dr = rng.standard_normal((M, 11)); di = rng.standard_normal((M, 11))
    c = cr + 1j ci, d = dr + 1j di (in this call order)
    for m = 1..M (k_x = 0, k_z = 2 pi m / L_z), row m - 1 of c and d:
        v_hat_m(y)   = (1 - y^2)^2 sum_{i=0..10} c[m-1, i] T_i(y)
        eta_hat_m(y) = (1 - y^2)   sum_{i=0..10} d[m-1, i] T_i(y)
    the mode -m is the complex conjugate; the mean (0, 0) and every other mode are zero; then v_hat and eta_hat are
    scaled by one factor so that max |v| on the dealiased grid equals A. The same draw on every grid with M_z >= M.
NuImpController(fac=1.5, hi=1.1, lo=0.5, every=1.0)  the adaptive Douglas-Dupont viscosity: at every time t that is a
    whole multiple of `every` (in h/u_tau, so the same instants at every dt), with r = max nu_t / nu_imp:
    r > 1.2 -> VOID (reported by check()); else if r > hi or r < lo, nu_imp <- fac * max nu_t (Solver.set_nu_imp).
"""
from __future__ import annotations

import numpy as np
from numpy.polynomial import chebyshev as cheb

NCHEB = 11


def draw(seed, M=15):
    rng = np.random.default_rng(seed)
    cr = rng.standard_normal((M, NCHEB))
    ci = rng.standard_normal((M, NCHEB))
    dr = rng.standard_normal((M, NCHEB))
    di = rng.standard_normal((M, NCHEB))
    return cr + 1j * ci, dr + 1j * di


def seed_modes(S, seed, A, M=15):
    """v_hat, eta_hat (solver layout) of the K2c seed on solver S (nx = 1 or more; only k_x = 0 is seeded)."""
    if S.Mz < M:
        raise ValueError(f"grid keeps M_z = {S.Mz} < {M} z-modes")
    c, d = draw(seed, M)
    y = S.y
    Tm = np.array([cheb.chebval(y, np.eye(NCHEB)[i]) for i in range(NCHEB)])     # (11, ny)
    shp = (S.p.ny, S.nkz, S.nkx)
    vh = np.zeros(shp, complex)
    eh = np.zeros(shp, complex)
    for m in range(1, M + 1):
        jp = m                      # solver z-index of +m (mz = 0..Mz, then -Mz..-1)
        jm = S.nkz - m              # index of -m
        vm = (1 - y**2) ** 2 * (c[m - 1] @ Tm)
        em = (1 - y**2) * (d[m - 1] @ Tm)
        vh[:, jp, 0], vh[:, jm, 0] = vm, np.conj(vm)
        eh[:, jp, 0], eh[:, jm, 0] = em, np.conj(em)
    vmax = float(np.max(np.abs(S.to_physical(vh))))
    f = A / vmax
    return f * vh, f * eh


class NuImpController:
    def __init__(self, fac=1.5, hi=1.1, lo=0.5, every=1.0, void_at=1.2):
        self.fac, self.hi, self.lo, self.every, self.void_at = fac, hi, lo, every, void_at
        self.resets = 0
        self.max_ratio = 0.0

    def due(self, s, dt):
        """True when s.t is (to round-off) a whole multiple of `every`."""
        q = s.t / self.every
        return abs(q - round(q)) < 0.25 * dt / self.every

    def check(self, S, s):
        """Returns 'void', 'reset' or 'ok'; on 'reset' the solver's nu_imp has been changed."""
        nut = S.max_nut(s)
        r = nut / S.p.nu_imp
        self.max_ratio = max(self.max_ratio, r)
        if not np.isfinite(r) or r > self.void_at:
            return "void"
        if r > self.hi or r < self.lo:
            S.set_nu_imp(self.fac * nut)
            self.resets += 1
            return "reset"
        return "ok"

    def state(self):
        return dict(resets=self.resets, max_ratio=self.max_ratio)

    def load(self, d):
        self.resets = int(d["resets"]); self.max_ratio = float(d["max_ratio"])
