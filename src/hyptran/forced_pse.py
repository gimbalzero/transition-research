"""Experimental receptivity march with a moving-shock perturbation boundary.

The interior uses the similarity mean flow and a fixed carrier. The top
boundary follows the straight Taylor–Maccoll shock and uses the local
inviscid jump conditions. The mean flow inside the layer is an approximation
and does not include the conical pressure variation up to the shock.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import linalg

from .acoustic_shock import ShockResponse
from .lst import malik_grid
from .pse import PSEOptions, Station


@dataclass(frozen=True)
class ForcedResponse:
    wall_pressure: complex
    seed_pressure: complex
    local_forced_pressure: complex
    mode_alpha: complex
    projection_condition: float


def _couple_shock(L, B, scattered: ShockResponse, x, delta, carrier, mean, n):
    """Replace three top boundary rows and append the moving-shock closure."""
    size = L.shape[0]
    L = np.pad(L, ((0, 1), (0, 1)))
    B = np.pad(B, ((0, 1), (0, 1)))
    rows = [n, 2 * n, 4 * n, size]
    cols = [0, n, 2 * n, 4 * n]
    L[rows] = 0
    B[rows] = 0
    upstream, downstream = scattered.upstream, scattered.downstream
    U, lref = mean.edge.U, mean.lref
    s, c = np.sin(delta), np.cos(delta)
    cp = mean.profile.gas.cp
    omega = 2 * np.pi * scattered.frequency
    kt = c * carrier / lref
    normalization = np.array([downstream.density * U, downstream.density * U**2, U, U**2])
    pscale = mean.edge.rho * U**2
    temp = mean.edge.T
    primitive = np.array([
        [pscale, downstream.density * pscale / downstream.pressure, 0, 0, 0],
        [0, 0, U * c, U * s, 0],
        [0, 0, U * s, -U * c, 0],
        [0, -downstream.density * temp / downstream.temperature, 0, 0, temp],
    ])
    L[np.ix_(rows, cols)] = np.column_stack(
        [downstream.jump(field, cp, kt, omega) for field in primitive]
    ) / normalization[:, None]
    zero = np.zeros(5)
    L[rows, size] = (downstream.jump(zero, cp, kt, omega, lref)
                     - upstream.jump(zero, cp, kt, omega, lref)) / normalization
    # A unit derivative of the displacement envelope contributes cos(delta)
    # to tangent slope. In the jump, i*kt is the slope operator.
    B[rows, size] = (downstream.jump(zero, cp, -1j * c, 0, 1)
                     - upstream.jump(zero, cp, -1j * c, 0, 1)) / normalization
    incident_kt = scattered.modes[0].kt
    phase = np.exp(1j * (incident_kt / c - carrier / lref) * x)
    rhs = np.zeros(size + 1, complex)
    rhs[rows] = upstream.jump(scattered.incident, cp, incident_kt, omega) * phase / normalization
    return L, B, rhs



def _remap(q, old_grid, old_scale, station):
    # interp_matrix assumes the old Malik grid at both ends. Evaluate the
    # old mapped polynomial at the current physical nodes instead.
    old_y = old_grid.y
    n = old_y.size
    old_top = old_y[0]
    location = np.minimum(station.y / old_scale, old_top)
    xi = np.cos(np.pi * np.arange(n) / (n - 1))
    ratio = old_y[1] / old_top
    a = (1 - xi[1]) * old_y[1] / (1 + xi[1] - 2 * ratio)
    b = 1 + 2 * a / old_top
    xi_new = (location * b - a) / (location + a)
    d = xi_new[:, None] - xi[None, :]
    near = np.abs(d) < 1e-12
    d[near] = 1
    weights = (-1.0)**np.arange(n)
    weights[[0, -1]] *= 0.5
    P = weights[None, :] / d
    P /= P.sum(axis=1)[:, None]
    P[near.any(axis=1)] = near[near.any(axis=1)]
    return (q.reshape(5, n) @ P.T).ravel()


def _project(L, B, shape, particular, target, carrier, n):
    # The homogeneous local equation is L v = -lambda B v. Its adjoint
    # removes the arbitrary eigenvector scaling from the modal coefficient.
    values, left, right = linalg.eig(L, -B, left=True, right=True)
    valid = np.flatnonzero(np.isfinite(values))
    alpha = carrier - 1j * values[valid]
    i = valid[np.argmin(abs(alpha - target))]
    dual, mode = left[:, i], right[:, i]
    overlap = np.vdot(dual, B @ mode)
    residual = shape - particular
    pressure = mode[n - 1] * np.vdot(dual, B @ residual) / overlap
    return pressure, carrier - 1j * values[i], float(
        np.linalg.norm(B.conj().T @ dual) * np.linalg.norm(mode) / abs(overlap)
    )


def march(mean, scattered, xs, target_alpha, order=70, carrier_scale=1.0, dpdx=True):
    """Estimate the homogeneous wall-pressure component at the last station.

    xs is dimensional and target_alpha is the dimensional wavenumber of the
    unforced second mode at xs[-1]. Start from the local particular solution.
    """
    xs = np.asarray(xs, float)
    if (xs.ndim != 1 or xs.size < 2 or not np.all(np.isfinite(xs))
            or xs[0] <= 0 or np.any(np.diff(xs) <= 0)):
        raise ValueError("xs must contain increasing positive finite stations")
    if order < 8 or not np.isfinite(carrier_scale) or carrier_scale <= 0:
        raise ValueError("order must be at least eight and carrier_scale must be positive")
    if not np.isclose(scattered.shock_angle_deg, mean.edge.shock_angle_deg):
        raise ValueError("the scattered wave and mean flow must use the same shock angle")
    delta = np.radians(mean.edge.shock_angle_deg - mean.half_angle_deg)
    if delta <= 0:
        raise ValueError("shock must lie outside the cone")
    n = order + 1
    carrier = carrier_scale * scattered.modes[0].kt / np.cos(delta) * mean.lref
    omega = 2 * np.pi * scattered.frequency * mean.lref / mean.edge.U
    options = PSEOptions(N=order, dpdx=dpdx)
    for i, x in enumerate(xs):
        ymax = x * np.tan(delta) / mean.L(x)
        grid = malik_grid(order, ymax, min(0.7 * mean.profile.y99, 0.4 * ymax))
        station = Station(mean, x, omega, options, grid)
        L, B = station.matrices(carrier)
        L, B, rhs = _couple_shock(L, B, scattered, x, delta, carrier, mean, n)
        if i == 0:
            shape = linalg.solve(L, rhs)
        else:
            dx = (x - xs[i - 1]) / mean.lref
            if dpdx and dx * abs(carrier) < 1:
                raise ValueError("marching step is below the retained-pressure-gradient limit")
            prior = _remap(shape[:5 * n], old_grid, old_scale, station)
            prior = np.append(prior, shape[-1])
            shape = linalg.solve(L + B / dx, rhs + B @ prior / dx)
        old_grid, old_scale = grid, station.Lt
    particular = linalg.solve(L, rhs)
    seed, alpha, condition = _project(
        L, B, shape, particular, target_alpha * mean.lref, carrier, n,
    )
    pressure_scale = mean.edge.rho * mean.edge.U**2
    return ForcedResponse(shape[n - 1] * pressure_scale, seed * pressure_scale,
                          particular[n - 1] * pressure_scale, alpha / mean.lref, condition)
