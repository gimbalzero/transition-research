"""Nonparallel mean flow on a sharp cone, built from the self-similar (Mangler) profile.

Coordinates: x is the distance from the apex along a cone generator, y the distance normal to
the surface, and the azimuthal angle is phi. The local radius from the axis is
    r(x, y) = x sin(theta_c) + y cos(theta_c),
which is what the transverse-curvature (axisymmetric metric) terms of the PSE need.

Assumptions (all standard for PSE on similarity mean flows, e.g. Chang et al. 1991,
Malik 1999; Mangler transform as in White, Viscous Fluid Flow, Sec. 7-2):

1. U(x, y) and T(x, y) are the self-similar compressible profiles in eta = y / L(x), with
   L = sqrt(nu_e x / (3 U_e)) on the cone (Mangler) and sqrt(nu_e x / U_e) on a plate.
   Edge state constant (conical inviscid flow); mean pressure constant across the layer.
2. V(x, y) follows from boundary-layer continuity with the axisymmetric factor taken at the
   wall radius, d(r_w rho U)/dx + r_w d(rho V)/dy = 0, r_w = x sin(theta_c), the same
   thin-layer approximation the Mangler transform makes. With G = rho U = U/T (rho = 1/T)
   and I(eta) = int_0^eta G:
       V = T * (L / (2 x)) * (eta G - n I),   n = 3 (cone) or 1 (plate).
   Outside the layer this tends to V -> -y/x (cone), which is the normal velocity of the
   inviscid conical (Taylor-Maccoll) flow next to the surface, d v_theta/d theta = -2 v_r.
   The mean flow therefore satisfies continuity with r = r_w, not with the exact r(x, y):
   the residual is O(y/x), i.e. O(delta/x) in the layer.
3. All x-derivatives are taken analytically from the similarity form at fixed y, so the
   second-order ones (U_xx etc.) are consistent with assumption 1. They are O(1/Re^2)
   corrections and kept only because they cost nothing.
4. V is tapered to zero far above the layer, V -> V * W(eta), W = (1 - tanh((eta - a y99)
   / (0.5 y99))) / 2 with a = v_cutoff (default 4). Without it, the inflow V ~ -y/x through
   the Dirichlet top boundary supports a spurious, strongly growing PSE mode trapped at y_max
   (found in development; the march then locks onto it). The
   second-mode pressure at 4 y99 is a few per cent of its wall value, and the sensitivity of
   the N-factors to v_cutoff is reported in validation/schuabb_pse_convergence.py.
   v_cutoff=None keeps the full V (usable only with a short domain, y_max <~ 6 y99).
5. Nondimensionalisation: lengths by a fixed reference length lref (so the marching
   coordinate does not change units), velocities by U_e, temperature by T_e.

frozen_x reproduces a parallel flow: the profile of station frozen_x at every x, V = 0, no
x-derivatives. It is used for the parallel-limit check of the PSE against LST.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import make_interp_spline


@dataclass
class ConeMeanFlow:
    profile: object
    edge: object                  # needs .U and .nu (edge velocity, kinematic viscosity)
    half_angle_deg: float = 7.0
    lref: float = 1e-3            # m
    cone: bool = True
    frozen_x: float | None = None
    v_cutoff: float | None = 4.0  # V taper centre in units of y99 (None: no taper)
    _sp: dict = field(default=None, init=False, repr=False)

    def __post_init__(self):
        pr = self.profile
        eta = pr.y
        U, T = pr.U(eta), pr.T(eta)
        G = U / T
        I = cumulative_trapezoid(G, eta, initial=0.0)
        n = 3.0 if self.cone else 1.0
        Vh = 0.5 * T * (eta * G - n * I)       # V = (L/x) Vh
        self._sp = dict(V=make_interp_spline(eta, Vh, k=5))
        self._eta_end = float(eta[-1])
        self._Vend = float(Vh[-1])
        self._Vslope = 0.5 * (1.0 - n)          # dVh/deta outside the layer (G = T = 1)

    # --- scales -----------------------------------------------------------------------
    def L(self, x: float) -> float:
        """Similarity length (m) at station x (m)."""
        xs = self.frozen_x if self.frozen_x is not None else x
        return float(np.sqrt(self.edge.nu * xs / self.edge.U) / (np.sqrt(3.0) if self.cone else 1.0))

    @property
    def Re(self) -> float:
        """Reynolds number based on lref."""
        return self.edge.U * self.lref / self.edge.nu

    def dlnL_dx(self, x: float) -> float:
        """d ln L / d(x / lref): grid stretching rate, zero for the frozen (parallel) flow."""
        return 0.0 if self.frozen_x is not None else 0.5 * self.lref / x

    @property
    def sin_cos(self):
        th = np.radians(self.half_angle_deg)
        return (np.sin(th), np.cos(th)) if self.cone else (0.0, 1.0)

    # --- profiles in eta ----------------------------------------------------------------
    def _g(self, name, eta):
        """g, g', g'' of a similarity function (U, T or Vh) at eta; free stream beyond the grid."""
        pr = self.profile
        inside = eta <= self._eta_end
        e = np.clip(eta, 0.0, self._eta_end)
        if name == "U":
            g = [pr.U(e), pr.dU(e), pr.dU(e, 1)]
            fill = [np.ones_like(eta), 0 * eta, 0 * eta]
        elif name == "T":
            g = [pr.T(e), pr.dT(e), pr.dT(e, 1)]
            fill = [np.ones_like(eta), 0 * eta, 0 * eta]
        else:
            s = self._sp["V"]
            g = [s(e), s(e, 1), s(e, 2)]
            fill = [self._Vend + self._Vslope * (eta - self._eta_end), self._Vslope + 0 * eta, 0 * eta]
        g = [np.where(inside, a, b) for a, b in zip(g, fill)]
        if name == "V" and self.v_cutoff is not None:
            w = 0.5 * pr.y99
            th = np.tanh((eta - self.v_cutoff * pr.y99) / w)
            W0 = 0.5 * (1 - th)
            W1 = -0.5 * (1 - th**2) / w
            W2 = th * (1 - th**2) / w**2
            g = [W0 * g[0], W1 * g[0] + W0 * g[1], W2 * g[0] + 2 * W1 * g[1] + W0 * g[2]]
        return g

    def fields(self, x: float, eta: np.ndarray) -> dict:
        """Mean quantities at station x (m) and y = eta L(x), all in lref units.

        Returns U, V, T with derivatives (suffix x, y, yy, xy, xx), y (lref units) and r.
        A field f = xt**a g(eta) with L ~ xt**(1/2) has
            f_y = xt^a g'/L,  f_yy = xt^a g''/L^2,  f_x = xt^(a-1) h,  h = a g - eta g'/2,
            f_xy = xt^(a-1) h'/L,  f_xx = xt^(a-2) ((a-1) h - eta h'/2).
        """
        eta = np.asarray(eta, float)
        xt = x / self.lref
        Lt = self.L(x) / self.lref
        out = {}
        frozen = self.frozen_x is not None
        for name, a, pref in (("U", 0.0, 1.0), ("T", 0.0, 1.0), ("V", -0.5, Lt / np.sqrt(xt))):
            g, g1, g2 = (pref * v for v in self._g(name, eta))
            f = xt**a * g
            fy = xt**a * g1 / Lt
            fyy = xt**a * g2 / Lt**2
            h = a * g - 0.5 * eta * g1
            h1 = a * g1 - 0.5 * g1 - 0.5 * eta * g2
            fx = xt ** (a - 1) * h
            fxy = xt ** (a - 1) * h1 / Lt
            fxx = xt ** (a - 2) * ((a - 1) * h - 0.5 * eta * h1)
            vals = dict(zip(("", "x", "y", "yy", "xy", "xx"), (f, fx, fy, fyy, fxy, fxx)))
            if frozen:
                vals = {k: (0 * v if (k.startswith("x") or "x" in k or name == "V") else v) for k, v in vals.items()}
            for k, v in vals.items():
                out[name + k] = v
        s, c = self.sin_cos
        out["y"] = eta * Lt
        out["r"] = xt * s + out["y"] * c
        return out
