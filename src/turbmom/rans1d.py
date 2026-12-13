"""Mean-momentum solver for fully developed wall-bounded flows with an eddy-viscosity or
mixing-length closure, in wall units.

The mean momentum balance integrated from the wall gives, exactly,

    (1 + nu_t+) dU+/dy+ = tau(eta),     tau = 1 - eta (channel, pipe), 1 (Couette),

so a closure for the eddy viscosity (or the Reynolds shear stress) is all that is
needed to predict U+(y+) and, through the bulk or wall velocity, the wall drag:

    channel   C_f = 2 / U_b+^2,   Re_b = 2 U_b+ Re_tau (on 2h)
    pipe      lambda = 8 / U_b+^2, Re_b = 2 U_b+ Re_tau (on D)
    Couette   C_f = 2 / U_c+^2   (U_c = half the wall-speed difference)

A closure is a callable closure(yp, eta, S, ctx) -> nu_t+ where S = dU+/dy+ and ctx
holds geometry, Re_tau and tau. Closures that depend on S (mixing length) are solved
by fixed-point iteration on S; closures that do not are explicit.
"""
from __future__ import annotations

import numpy as np

from . import numerics as _num
from .data import bulk_velocity


def grid(Re_tau, n=600, yp_first=0.05):
    """Points from the wall to the centre, geometric near the wall."""
    yp = np.unique(np.concatenate([[0.0], np.geomspace(yp_first, Re_tau, n)]))
    return yp


def solve(closure, geometry, Re_tau, yp=None, iters=200, tol=1e-10, init=None):
    """init (R106 warm start; None = the laminar start): dict(yp, S) interpolated onto this grid."""
    yp = grid(Re_tau) if yp is None else np.asarray(yp, float)
    eta = yp / Re_tau
    tau = np.ones_like(eta) if geometry == "couette" else 1.0 - eta
    ctx = dict(geometry=geometry, Re_tau=Re_tau, tau=tau)
    S = tau.copy()                                   # laminar start
    init = _num.take_init("rans1d.solve") if init is None else init
    if init is not None:
        S = _num.interp(yp, init["yp"], init["S"])
    iters = _num.cap("rans1d.solve", iters)
    lr = _num.loop("rans1d.solve", iters, tol, n_y=len(yp), y1=float(yp[1] - yp[0]), warm=init is not None)
    hit, it = True, -1
    for it in range(iters):
        nut = np.maximum(closure(yp, eta, S, ctx), 0.0)
        S_new = tau / (1.0 + nut)
        if lr is not None:
            lr.value(np.sum(0.5 * (S_new[1:] + S_new[:-1]) * np.diff(yp)))
        if np.max(np.abs(S_new - S)) < tol:
            S = S_new
            hit = False
            break
        S = 0.5 * S + 0.5 * S_new
    if lr is not None:
        lr.end(it + 1, hit); lr.done()
    _num.save("rans1d.solve", yp=yp, S=S)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
    nut = np.maximum(closure(yp, eta, S, ctx), 0.0)
    return dict(yp=yp, eta=eta, U=U, S=S, nut=nut, uv=-nut * S, tau=tau,
                Ub=bulk_velocity(geometry, yp, U, Re_tau), Uc=U[-1])


def drag(geometry, sol):
    if geometry == "couette":
        return 2.0 / sol["Uc"] ** 2
    if geometry == "pipe":
        return 8.0 / sol["Ub"] ** 2
    return 2.0 / sol["Ub"] ** 2


def compare(profile, sol):
    """Errors of a solution against a DNS profile: RMS of U+ over the profile (on the DNS
    points, wall to centre), the error of the drag coefficient, and of the centre velocity."""
    U = np.interp(profile.yp, sol["yp"], sol["U"])
    m = profile.yp > 0
    rms = float(np.sqrt(np.mean((U[m] - profile.U[m]) ** 2)))
    ub_dns = profile.bulk()
    uc_dns = profile.U[-1]
    if profile.geometry == "couette":
        cf_dns, cf = 2 / uc_dns**2, 2 / sol["Uc"] ** 2
    else:
        k = 8.0 if profile.geometry == "pipe" else 2.0
        cf_dns, cf = k / ub_dns**2, k / sol["Ub"] ** 2
    return dict(U_rms=rms, U_max=float(np.max(np.abs(U[m] - profile.U[m]))),
                Cf_err=float(cf / cf_dns - 1.0), Uc_err=float(sol["Uc"] - uc_dns))
