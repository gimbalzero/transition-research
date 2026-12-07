"""Linear acoustic scattering by an inviscid, locally straight oblique shock.

Use exp(i(kt*t + kn*n - omega*time)), with n pointing into the postshock
flow. Amplitudes are complex Fourier coefficients (the real signal also
includes their complex conjugates). The planar shock is a local model of
the shock, separate from the downstream shock layer and boundary layer.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .gas import PerfectGas


@dataclass(frozen=True)
class ShockMode:
    kind: str
    kt: float
    kn: complex
    pressure: complex
    density: complex
    ut: complex
    un: complex
    temperature: complex


@dataclass(frozen=True)
class ShockState:
    pressure: float
    density: float
    temperature: float
    ut: float
    un: float

    def jump(self, q, cp, kt, omega, displacement=0.0):
        return _jump(q, self.density, self.ut, self.un, cp, kt, omega, displacement)


@dataclass(frozen=True)
class ShockResponse:
    modes: tuple[ShockMode, ...]
    displacement: complex
    residual: float
    upstream: ShockState
    downstream: ShockState
    incident: np.ndarray
    frequency: float
    shock_angle_deg: float


def _jump(q, rho, ut, un, cp, kt, omega, displacement=0.0):
    """Linearized mass, normal momentum, tangential velocity and enthalpy."""
    p, drho, dut, dun, temp = q
    relative_un = dun + 1j * (omega - kt * ut) * displacement
    along_shock = dut + 1j * kt * un * displacement
    return np.array([
        rho * relative_un + un * drho,
        p + un**2 * drho + 2 * rho * un * relative_un,
        along_shock,
        cp * temp + un * relative_un + ut * along_shock,
    ])


def planar_slow_wave(mach, pressure, temperature, shock_angle_deg, frequency, incident_pressure,
                     gas=PerfectGas()):
    """Scatter a streamwise slow wave into outgoing acoustic, entropy and vorticity modes."""
    if (not np.all(np.isfinite([mach, pressure, temperature, shock_angle_deg, frequency]))
            or min(pressure, temperature, frequency) <= 0
            or not 0 < shock_angle_deg <= 90
            or not np.isfinite(incident_pressure)):
        raise ValueError("invalid incident wave or mean state")
    beta = np.radians(shock_angle_deg)
    sn, cs = np.sin(beta), np.cos(beta)
    mn = mach * sn
    if mn <= 1:
        raise ValueError("normal Mach number must exceed unity")
    gamma = gas.gamma
    c1 = gas.sound_speed(temperature)
    rho1 = pressure / (gas.R * temperature)
    ut, un1 = mach * c1 * np.array([cs, sn])
    compression = (gamma + 1) * mn**2 / (2 + (gamma - 1) * mn**2)
    pressure2 = pressure * (1 + 2 * gamma / (gamma + 1) * (mn**2 - 1))
    rho2, un2 = rho1 * compression, un1 / compression
    temp2 = pressure2 / (gas.R * rho2)
    c2 = gas.sound_speed(temp2)
    omega = 2 * np.pi * frequency
    kt = omega / ((mach - 1) * c1) * cs
    shifted = omega - ut * kt
    # The plus sign on the square root gives outgoing normal group velocity
    # for either sign of shifted frequency and decay for evanescent waves.
    discriminant = shifted**2 - (c2**2 - un2**2) * kt**2
    if discriminant >= 0:
        root = np.copysign(np.sqrt(discriminant), shifted)
    else:
        root = 1j * np.sqrt(-discriminant)
    kn_ac = (c2 * root - shifted * un2) / (c2**2 - un2**2)
    kn_adv = shifted / un2
    intrinsic = shifted - un2 * kn_ac

    incident = np.array([1, 1 / c1**2, -cs / (rho1 * c1), -sn / (rho1 * c1),
                         (gamma - 1) * temperature / (gamma * pressure)])
    acoustic = np.array([1, 1 / c2**2, kt / (rho2 * intrinsic),
                         kn_ac / (rho2 * intrinsic), (gamma - 1) * temp2 / (gamma * pressure2)])
    entropy = np.array([0, 1 / c2**2, 0, 0, -temp2 / (rho2 * c2**2)])
    direction = np.hypot(kt, kn_adv)
    vorticity = np.array([0, 0, kn_adv / direction, -kt / direction, 0]) / (rho2 * c2)
    jump1 = lambda q, xi=0: _jump(q, rho1, ut, un1, gas.cp, kt, omega, xi)
    jump2 = lambda q, xi=0: _jump(q, rho2, ut, un2, gas.cp, kt, omega, xi)
    zero = np.zeros(5)
    # Use a displacement scaled by frequency to keep the unknowns comparable.
    length_per_pascal = 1 / (rho1 * c1 * omega)
    A = np.column_stack([jump2(acoustic), jump2(entropy), jump2(vorticity),
                         jump2(zero, length_per_pascal) - jump1(zero, length_per_pascal)])
    b = jump1(incident)
    scale = np.max(np.abs(A), axis=1)
    normalized = A / scale[:, None]
    coeff = np.linalg.solve(normalized, b / scale)
    residual = np.linalg.norm(normalized @ coeff - b / scale) / np.linalg.norm(b / scale)
    modes = tuple(ShockMode(kind, kt, kn, *(incident_pressure * amplitude * field))
                  for kind, kn, amplitude, field in zip(
                      ("acoustic", "entropy", "vorticity"), (kn_ac, kn_adv, kn_adv), coeff[:3],
                      (acoustic, entropy, vorticity)))
    upstream = ShockState(pressure, rho1, temperature, ut, un1)
    downstream = ShockState(pressure2, rho2, temp2, ut, un2)
    return ShockResponse(modes, incident_pressure * coeff[3] * length_per_pascal, float(residual),
                         upstream, downstream, incident_pressure * incident, frequency, shock_angle_deg)
