"""Linear interaction of a plane free-stream acoustic wave with a plane oblique shock.

Inviscid, calorically perfect gas, two dimensional (the wavevector lies in the plane
containing the free-stream velocity and the shock normal). Upstream of the shock: uniform
flow along the axis plus one acoustic wave. Downstream: uniform post-shock flow plus the
three waves the shock can emit (an acoustic wave carrying energy away from the shock, an
entropy wave and a vorticity wave) and a shock displacement. The four amplitudes follow
from the linearised Rankine-Hugoniot conditions (mass, normal and tangential momentum,
energy) at the mean shock position. This is the classical McKenzie & Westphal (1968)
problem for an oblique shock; the code solves it numerically rather than in closed form.

Frame (all dimensional, SI): axis unit vector a = (1, 0), radial r = (0, 1). The shock line
makes angle beta with the axis and lies above a body aligned with the axis; its tangent is
t = (cos beta, sin beta) and its normal, pointing into the post-shock region, is
n = (sin beta, -cos beta). The incident wavevector is K (cos psi, sin psi): psi = 0 is a
wave travelling along the axis (the planar forcing of Schuabb et al. 2025, Sec. 2.3);
psi > 0 tilts it away from the body.

Disturbances are q' = Re{q exp(i(k . r - omega t))}. A slow acoustic wave has intrinsic
frequency Omega = omega - U . k = -c |k|, so u' = -k_hat p' / (rho c); a fast wave has
Omega = +c |k|.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .gas import PerfectGas


@dataclass
class State:
    rho: float
    p: float
    T: float
    u: np.ndarray        # velocity vector in (a, r) components
    c: float


def oblique_shock(M1: float, p1: float, T1: float, beta: float, gas: PerfectGas = PerfectGas()):
    """Upstream and downstream uniform states for a shock at angle beta (rad) to the flow."""
    g = gas.gamma
    c1 = float(gas.sound_speed(T1))
    U1 = M1 * c1
    rho1 = p1 / (gas.R * T1)
    M1n = M1 * np.sin(beta)
    if M1n <= 1:
        raise ValueError("shock angle below the Mach angle")
    rr = (g + 1) * M1n**2 / ((g - 1) * M1n**2 + 2)
    p2 = p1 * (1 + 2 * g / (g + 1) * (M1n**2 - 1))
    rho2 = rho1 * rr
    T2 = p2 / (gas.R * rho2)
    t = np.array([np.cos(beta), np.sin(beta)])
    n = np.array([np.sin(beta), -np.cos(beta)])
    U1v = np.array([U1, 0.0])
    U2v = (U1v @ t) * t + (U1v @ n) / rr * n
    up = State(rho1, p1, T1, U1v, c1)
    dn = State(rho2, p2, T2, U2v, float(gas.sound_speed(T2)))
    return up, dn, t, n


@dataclass
class Transmission:
    omega: float
    k_t: float               # trace wavenumber along the shock (shared by all waves)
    p_inc: complex           # incident pressure amplitude at the shock (= 1)
    p_ac: complex            # transmitted acoustic pressure amplitude
    k_ac: np.ndarray         # its wavevector (a, r), possibly complex
    s_rho: complex           # entropy-wave density amplitude
    k_ent: np.ndarray        # entropy/vorticity wavevector (a, r)
    vort: complex            # vorticity-wave velocity amplitude (along k_perp)
    Z: complex               # shock displacement amplitude (along n)
    down: State
    up: State
    t: np.ndarray
    n: np.ndarray
    fields_up: dict = None
    fields_dn: dict = None


def _acoustic(st: State, k, p, Omega):
    k = np.asarray(k, complex)
    u = k * p / (st.rho * Omega)
    rho = p / st.c**2
    T = st.T * (p / st.p - rho / st.rho)
    return dict(p=p, rho=rho, u=u, T=T)


def transmit(M1: float, p1: float, T1: float, beta: float, psi: float, f_hz: float,
             gas: PerfectGas = PerfectGas(), slow: bool = True) -> Transmission:
    """Transmit a unit-pressure plane acoustic wave (frequency f_hz, wavevector angle psi
    to the axis, rad) through the oblique shock at angle beta (rad)."""
    up, dn, t, n = oblique_shock(M1, p1, T1, beta, gas)
    cp = gas.cp
    omega = 2 * np.pi * f_hz
    e = np.array([np.cos(psi), np.sin(psi)])
    sgn = -1.0 if slow else 1.0
    denom = up.u @ e + sgn * up.c                 # omega = K (U.e + sgn c)
    if denom <= 0:
        raise ValueError("wave does not propagate downstream with this angle")
    K = omega / denom
    k1 = K * e
    inc = _acoustic(up, k1, 1.0 + 0j, sgn * up.c * K)
    k_t = k1 @ t

    # Downstream acoustic wave: (omega - U2t k_t - U2n k_n)^2 = c2^2 (k_t^2 + k_n^2).
    U2t, U2n = dn.u @ t, dn.u @ n
    w0 = omega - U2t * k_t
    roots = np.roots([U2n**2 - dn.c**2, -2 * U2n * w0, w0**2 - dn.c**2 * k_t**2]).astype(complex)
    best = None
    for kn in roots:
        kv = k_t * t + kn * n
        Om = w0 - U2n * kn
        if abs(kn.imag) > 1e-9 * abs(kn):
            ok = kn.imag > 0                     # evanescent: decays away from the shock
        else:
            kmag = np.sqrt((kv @ kv).real)
            vg_n = U2n + np.sign(Om.real) * dn.c * (kv.real @ n) / kmag
            ok = vg_n > 0                        # carries energy away from the shock
        if ok:
            best = (kn, kv, Om)
    if best is None:
        raise RuntimeError("no outgoing acoustic root")
    kn_ac, k_ac, Om_ac = best

    kn_e = w0 / U2n
    k_e = k_t * t + kn_e * n
    kperp = (k_t * n - kn_e * t)             # perpendicular to k_e in the (a, r) plane
    kperp = kperp / np.sqrt(kperp @ kperp)

    # Unknowns X = [p_ac, S, V, Z]; downstream fields at the shock are linear in X.
    def down_fields(X):
        pa, S, V, Z = X
        ac = _acoustic(dn, k_ac, pa, Om_ac)
        rho = ac["rho"] + S
        T = ac["T"] - dn.T * S / dn.rho
        u = ac["u"] + V * kperp
        return dict(p=ac["p"], rho=rho, u=u, T=T)

    def residuals(X, upf, dnf):
        Z = X[3]
        xi_s = 1j * k_t * Z
        xi_t = -1j * omega * Z
        res = []
        W1, W2 = up.u @ n, dn.u @ n
        Ut1, Ut2 = up.u @ t, dn.u @ t
        w1 = upf["u"] @ n - xi_s * Ut1 - xi_t
        w2 = dnf["u"] @ n - xi_s * Ut2 - xi_t
        res.append(upf["rho"] * W1 + up.rho * w1 - dnf["rho"] * W2 - dn.rho * w2)
        res.append(upf["p"] + upf["rho"] * W1**2 + 2 * up.rho * W1 * w1
                   - dnf["p"] - dnf["rho"] * W2**2 - 2 * dn.rho * W2 * w2)
        res.append(upf["u"] @ t + xi_s * W1 - dnf["u"] @ t - xi_s * W2)
        res.append(cp * upf["T"] + W1 * w1 - cp * dnf["T"] - W2 * w2)
        return np.array(res)

    zero_up = dict(p=0j, rho=0j, u=np.zeros(2, complex), T=0j)
    b = -residuals(np.zeros(4, complex), inc, down_fields(np.zeros(4, complex)))
    A = np.zeros((4, 4), complex)
    for j in range(4):
        X = np.zeros(4, complex)
        X[j] = 1
        A[:, j] = residuals(X, zero_up, down_fields(X))
    X = np.linalg.solve(A, b)
    return Transmission(omega, k_t, 1.0 + 0j, X[0], k_ac, X[1], k_e, X[2], X[3], dn, up, t, n,
                        inc, down_fields(X))


def nonlinear_rh_residual(tr: Transmission, eps: float, phase: float, gas: PerfectGas = PerfectGas()):
    """Exact Rankine-Hugoniot jumps for the perturbed states at one phase of the wave.

    Evaluates mass, normal-momentum, tangential-velocity and total-enthalpy jumps across
    the displaced, moving shock with amplitude eps; a correct linearisation leaves O(eps^2).
    Returned relative to the mean fluxes.
    """
    ph = np.exp(1j * phase)
    re = lambda z: float(np.real(z * ph))
    up, dn = tr.up, tr.down
    fu, fd = tr.fields_up, tr.fields_dn
    st = lambda s, f: (s.rho + eps * re(f["rho"]), s.p + eps * re(f["p"]),
                       s.u + eps * np.array([re(f["u"][0]), re(f["u"][1])]), s.T + eps * re(f["T"]))
    r1, p1, u1, T1 = st(up, fu)
    r2, p2, u2, T2 = st(dn, fd)
    xi_s = eps * re(1j * tr.k_t * tr.Z)
    xi_t = eps * re(-1j * tr.omega * tr.Z)
    nn = tr.n - xi_s * tr.t
    tt = tr.t + xi_s * tr.n
    nn, tt = nn / np.linalg.norm(nn), tt / np.linalg.norm(tt)
    Vs = xi_t / np.sqrt(1 + xi_s**2)
    w1, w2 = u1 @ nn - Vs, u2 @ nn - Vs
    cp = gas.cp
    m = up.rho * (up.u @ tr.n)
    return np.array([(r1 * w1 - r2 * w2) / m,
                     (p1 + r1 * w1**2 - p2 - r2 * w2**2) / (m * (up.u @ tr.n)),
                     (u1 @ tt - u2 @ tt) / np.linalg.norm(up.u),
                     (cp * T1 + 0.5 * w1**2 - cp * T2 - 0.5 * w2**2) / (cp * up.T)])


def downstream_field(tr: Transmission, a, r):
    """Post-shock disturbance (acoustic + entropy + vorticity waves) at points (a, r), SI.

    Returns dict(p, rho, ua, ur, T) of complex amplitudes per unit incident pressure, with
    the phase referenced to the incident wave at the origin (the cone tip on the shock).
    """
    a, r = np.asarray(a, float), np.asarray(r, float)
    dn = tr.down
    Om = tr.omega - dn.u @ tr.k_ac
    ac = _acoustic(dn, tr.k_ac, tr.p_ac, Om)
    e_ac = np.exp(1j * (tr.k_ac[0] * a + tr.k_ac[1] * r))
    e_en = np.exp(1j * (tr.k_ent[0] * a + tr.k_ent[1] * r))
    kn_e = tr.k_ent @ tr.n
    kperp = tr.k_t * tr.n - kn_e * tr.t
    kperp = kperp / np.sqrt(kperp @ kperp)
    return dict(p=ac["p"] * e_ac,
                rho=ac["rho"] * e_ac + tr.s_rho * e_en,
                ua=ac["u"][0] * e_ac + tr.vort * kperp[0] * e_en,
                ur=ac["u"][1] * e_ac + tr.vort * kperp[1] * e_en,
                T=ac["T"] * e_ac - dn.T * tr.s_rho / dn.rho * e_en)


# ---------------------------------------------------------------------- three dimensional

@dataclass
class Transmission3D:
    omega: float
    k_inc: np.ndarray        # incident wavevector (a, r, z)
    k_ac: np.ndarray         # transmitted acoustic wavevector (a, r, z), possibly complex
    k_ent: np.ndarray        # entropy / vorticity wavevector (a, r, z)
    p_ac: complex
    s_rho: complex
    vort: np.ndarray         # amplitudes of the two vorticity polarisations
    Z: complex
    fields_up: dict
    fields_dn: dict          # p, rho, u (a, r, z), T at the shock point (origin)
    down: State
    up: State


def transmit3d(M1: float, p1: float, T1: float, beta: float, e_inc, f_hz: float,
               gas: PerfectGas = PerfectGas(), slow: bool = True) -> Transmission3D:
    """As transmit, for an incident wavevector direction e_inc = (a, r, z) out of the
    plane of the flow and shock normal; z is the spanwise direction along the shock
    (the azimuth on a cone, treated locally as plane). The spanwise wavenumber is
    conserved; the vorticity wave has two polarisations."""
    up, dn, t2, n2 = oblique_shock(M1, p1, T1, beta, gas)
    t = np.array([t2[0], t2[1], 0.0])
    n = np.array([n2[0], n2[1], 0.0])
    zh = np.array([0.0, 0.0, 1.0])
    U1 = np.array([up.u[0], up.u[1], 0.0])
    U2 = np.array([dn.u[0], dn.u[1], 0.0])
    up3 = State(up.rho, up.p, up.T, U1, up.c)
    dn3 = State(dn.rho, dn.p, dn.T, U2, dn.c)
    cp = gas.cp
    omega = 2 * np.pi * f_hz
    e = np.asarray(e_inc, float) / np.linalg.norm(e_inc)
    sgn = -1.0 if slow else 1.0
    denom = U1 @ e + sgn * up.c
    if denom <= 0:
        raise ValueError("wave does not propagate downstream with this angle")
    K = omega / denom
    k1 = K * e
    inc = _acoustic(up3, k1, 1.0 + 0j, sgn * up.c * K)
    k_t, k_z = k1 @ t, k1 @ zh

    U2t, U2n = U2 @ t, U2 @ n
    w0 = omega - U2t * k_t
    roots = np.roots([U2n**2 - dn.c**2, -2 * U2n * w0,
                      w0**2 - dn.c**2 * (k_t**2 + k_z**2)]).astype(complex)
    best = None
    for kn in roots:
        kv = k_t * t + kn * n + k_z * zh
        Om = w0 - U2n * kn
        if abs(kn.imag) > 1e-9 * abs(kn):
            ok = kn.imag > 0
        else:
            kmag = np.sqrt((kv @ kv).real)
            ok = U2n + np.sign(Om.real) * dn.c * (kv.real @ n) / kmag > 0
        if ok:
            best = (kn, kv, Om)
    if best is None:
        raise RuntimeError("no outgoing acoustic root")
    _, k_ac, Om_ac = best

    k_e = k_t * t + (w0 / U2n) * n + k_z * zh
    v1 = np.cross(k_e, zh)
    if np.linalg.norm(v1) < 1e-12 * np.linalg.norm(k_e):
        v1 = np.cross(k_e, t)
    v1 = v1 / np.linalg.norm(v1)
    v2 = np.cross(k_e, v1)
    v2 = v2 / np.linalg.norm(v2)

    def down_fields(X):
        pa, S, V1, V2, Z = X
        ac = _acoustic(dn3, k_ac, pa, Om_ac)
        return dict(p=ac["p"], rho=ac["rho"] + S, u=ac["u"] + V1 * v1 + V2 * v2,
                    T=ac["T"] - dn.T * S / dn.rho)

    def residuals(X, upf, dnf):
        Z = X[4]
        xi_s, xi_z, xi_t = 1j * k_t * Z, 1j * k_z * Z, -1j * omega * Z
        W1, W2 = U1 @ n, U2 @ n
        Ut1, Ut2 = U1 @ t, U2 @ t
        w1 = upf["u"] @ n - xi_s * Ut1 - xi_t
        w2 = dnf["u"] @ n - xi_s * Ut2 - xi_t
        return np.array([
            upf["rho"] * W1 + up.rho * w1 - dnf["rho"] * W2 - dn.rho * w2,
            upf["p"] + upf["rho"] * W1**2 + 2 * up.rho * W1 * w1
            - dnf["p"] - dnf["rho"] * W2**2 - 2 * dn.rho * W2 * w2,
            upf["u"] @ t + xi_s * W1 - dnf["u"] @ t - xi_s * W2,
            upf["u"] @ zh + xi_z * W1 - dnf["u"] @ zh - xi_z * W2,
            cp * upf["T"] + W1 * w1 - cp * dnf["T"] - W2 * w2])

    zero_up = dict(p=0j, rho=0j, u=np.zeros(3, complex), T=0j)
    b = -residuals(np.zeros(5, complex), inc, down_fields(np.zeros(5, complex)))
    A = np.zeros((5, 5), complex)
    for j in range(5):
        X = np.zeros(5, complex)
        X[j] = 1
        A[:, j] = residuals(X, zero_up, down_fields(X))
    X = np.linalg.solve(A, b)
    return Transmission3D(omega, k1, k_ac, k_e, X[0], X[1], X[2:4], X[4], inc, down_fields(X),
                          dn3, up3)
