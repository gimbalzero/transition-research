"""Formulas examined in derivation D39 (closed as a scoped negative; reports/turbmom_derivations.md, entry D39). New
module, option only, every default elsewhere unchanged. nu = kinematic viscosity; lengths and stresses dimensional.

EXTEND AT FORMULA LEVEL (checked against R61 in the channel and Couette with omega = 1, and on the ZPG march):
  wall-owned point (foot f = nearest wall point, d = Euclidean wall distance):
      tau_F/tau_w = 1 + d (dp/dt - g_t)(f) / tau_w(f)              forcing-set ratio (orientation-free)
      th          = clip(tau_F/tau_w, 0, 1)  ('clip', R61's code)  or  min(|.|, 1) ('abs', R52's text)
      D           = 1 - exp(-d sqrt(|tau_w(f)| th) / (nu A))       R61's damping in local forcing-set units
      l           = kappa D d min(th^p, omega)
  omega = d_opp / (d_o + d_opp) (harmonic length, R52's 1-D statement); omega = 1 with no front;
  in the march omega = 1 - y/(c_eff delta99).
  nu_t = l^2 |S|, |S| = sqrt(2 S_ij S_ij) (= |dU/dy| in every thin or parallel layer)

WITHDRAWN (D39 found no unique 2-D definition; kept only so the logged checks reproduce):
  front-owned length kappa D d_v min(tau_hat^p, omega) (algebra equals unify._lam_sym inside the front),
  ownership by nearest front point, the U_I = sqrt(2 (P0 - p)) front (inviscid_velocity, inside_front) and lambda_E.

R61Wall2D: the wall-owned branch with omega = 1 on the S and N walls of a rans2d periodic channel; the consistency
check of D39 (check D), not a law-test closure.
"""
from __future__ import annotations

import numpy as np

from .principle import CONST

KAPPA, A, P = CONST["kappa"], CONST["A"], CONST["p"]
BETA_R61 = 0.3906038890506286          # scorecard model 'r61' (Result 52's designated case)
FRONT = 0.99                           # the 99% front (Result 52's delta99 analogue; not a new constant)


def forcing_ratio(d, tau_w, dpt_minus_gt, mode="clip"):
    """th = capped forcing-set ratio (tau_w + d (dp/dt - g_t)) / tau_w. Invariant under t -> -t (both tau_w and
    the tangential gradient change sign). tau_w = 0 returns 1 (the cap; the damping is 0 there anyway)."""
    tau_w = np.asarray(tau_w, float)
    safe = np.where(tau_w == 0.0, 1.0, tau_w)
    r = np.where(tau_w == 0.0, np.inf, 1.0 + np.asarray(d, float) * dpt_minus_gt / safe)
    if mode == "clip":
        return np.clip(r, 0.0, 1.0)
    if mode == "abs":
        return np.minimum(np.abs(r), 1.0)
    raise ValueError(mode)


def damping(d, tau_w, th, nu, A=A):
    return 1.0 - np.exp(-np.maximum(d, 0.0) * np.sqrt(np.abs(tau_w) * np.maximum(th, 1e-300)) / (nu * A))


def omega_chord(d_o, d_opp):
    """omega with d_o omega = harmonic length d_o d_opp / (d_o + d_opp); d_opp = inf -> 1."""
    d_o, d_opp = np.asarray(d_o, float), np.asarray(d_opp, float)
    return np.where(np.isinf(d_opp), 1.0, d_opp / np.maximum(d_o + d_opp, 1e-300))


def wall_owned_length(d, tau_w, dpt_minus_gt, omega, nu, mode="clip", kappa=KAPPA, p=P, A=A):
    th = forcing_ratio(d, tau_w, dpt_minus_gt, mode)
    D = damping(d, tau_w, th, nu, A)
    return kappa * D * np.maximum(d, 0.0) * np.minimum(th ** p, np.clip(omega, 0.0, 1.0))


def front_owned_length(d_v, tau_hat, omega, D=1.0, kappa=KAPPA, p=P):
    return kappa * D * np.maximum(d_v, 0.0) * np.minimum(np.clip(tau_hat, 0.0, None) ** p, np.clip(omega, 0.0, 1.0))


def inviscid_velocity(p, P0):
    return np.sqrt(np.maximum(2.0 * (P0 - np.asarray(p, float)), 0.0))


def inside_front(speed, p, P0):
    """True inside the eddy-bearing region: |u| < 0.99 U_I."""
    return np.asarray(speed, float) < FRONT * inviscid_velocity(p, P0)


def lambda_E(vE, W, um, beta=BETA_R61):
    return beta * vE * W / um


class R61Wall2D:
    """rans2d closure: the wall-owned branch with omega = 1, walls on the S and N sides only, foot =
    the wall point at the same x (exact Euclidean foot for flat S/N walls), owner = the nearer wall (the segment
    from the foot carries no sign change of S_xy before the zero-stress plane in a parallel flow; checked by the
    caller). tau_w from the wall-adjacent cell, dp/dt - g_t from the pressure field and the body force."""
    names = ()

    def __init__(self, mode="clip"):
        self.mode = mode

    def init(self, sol):
        return {}

    def step(self, sol, st, g):
        return 0.0

    def nut(self, sol, st, g):
        nx, ny = sol.nx, sol.ny
        yc = 0.5 * (sol.yf[1:] + sol.yf[:-1])
        dS, dN = yc - sol.yf[0], sol.yf[-1] - yc
        P = sol.mp.values(sol.p)[1:-1, 1:-1]
        dpdx = np.gradient(P, 0.5 * (sol.xf[1:] + sol.xf[:-1]), axis=0) if nx > 2 else np.zeros_like(P)
        if sol.periodic_x:
            xc = 0.5 * (sol.xf[1:] + sol.xf[:-1])
            dxc = np.roll(xc, -1) - np.roll(xc, 1)
            dxc[0] += sol.xf[-1] - sol.xf[0]; dxc[-1] += sol.xf[-1] - sol.xf[0]
            dpdx = (np.roll(P, -1, 0) - np.roll(P, 1, 0)) / dxc[:, None]
        twS, twN = sol.wall_shear("S"), sol.wall_shear("N")        # nu du_t/dn, n inward; t = +x on both
        lower = dS[None, :] <= dN[None, :]
        d = np.where(lower, dS[None, :], dN[None, :]) * np.ones((nx, 1))
        tw = np.where(lower, twS[:, None], twN[:, None])
        dpt = np.where(lower, dpdx[:, :1], dpdx[:, -1:]) - sol.fx           # (dp/dt - g_t) at the foot, t = +x
        l = wall_owned_length(d, tw, dpt, 1.0, sol.nu, self.mode)
        return l**2 * np.sqrt(g["S2"])

