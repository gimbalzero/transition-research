"""Proving ground, algebraic wall laws: exact checks, then calibration profiles.  By default none of them is a scored row or a
twin of one.  On request only: channel profiles at rows' Reynolds numbers (a-priori), and Superpipe friction between its rows."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from .pg_core import AS_EXPECTED, CANT, DIFFERS, FINITE, MET, MISSED, NA, SHOWN, Row

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import Incomplete, NearRow, RowGuard, read_rows  # noqa: E402

CF_FLOOR = 0.01      # benchmark_1d_design.md section 4.1: floor for C_f from a simulation, only where no source gives a band
NARROW = 0.002       # SPEC section 5 warns below this: about the solver's own accuracy, so never counted as a miss here
UNCONVERGED = "unconverged: no C_f or error is printed"
SUPERPIPE = 0.022    # SPEC section 5: the Superpipe's 1.1% on lambda, doubled
NODES = (240, 480)   # grid and its doubling
PROFILE_KEYS = ("y", "U", "dUdy", "tau", "swirl_shear")


# ---------------------------------------------------------------- the law

GEOMETRIES = ("channel", "pipe", "bl")      # this file's names; a law sees only wall positions and radii


def given(q):
    """what a law is handed: no flow name"""
    return {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in q.items() if k != "geometry"}


def answer(cand, q):
    """(what the law returned, under which key, the turbulent shear stress it amounts to)"""
    out = cand.wall(given(q), dict(cand.c))
    S = np.asarray(q["dUdy"], float)
    for key in ("stress", "nu_t", "l"):
        if key in out:
            v = np.asarray(out[key], float)
            T = v if key == "stress" else v * S if key == "nu_t" else v**2 * np.abs(S) * S
            return v, key, T
    raise KeyError('wall() must return {"nu_t": ...}, {"l": ...} or {"stress": ...}')


def state(y, delta, nu, U, S, tau, tau_wall, geometry, U_wall=0.0, Omega=0.0, swirl=0.0):
    return dict(y=float(y), delta=float(delta), nu=float(nu), U=float(U), U_wall=float(U_wall), dUdy=float(S), tau=float(tau),
                tau_wall=float(tau_wall), geometry=geometry, Omega=float(Omega), swirl_shear=float(swirl),
                R_outer=float(delta) if geometry == "pipe" else np.inf, R_inner=0.0 if geometry == "pipe" else np.inf,
                gap=2.0 * float(delta) if geometry == "channel" else np.inf)


def profile(y, delta, nu, U, S, tau, tau_wall, geometry, U_wall=0.0, Omega=0.0, swirl=0.0):
    """the same inputs with y, U, dUdy, tau and swirl_shear as arrays"""
    q = state(0.0, delta, nu, 0.0, 0.0, 0.0, tau_wall, geometry, U_wall, Omega, 0.0)
    y = np.asarray(y, float)
    q["y"] = y
    for key, v in (("U", U), ("dUdy", S), ("tau", tau), ("swirl_shear", swirl)):
        q[key] = np.broadcast_to(np.asarray(v, float), y.shape).copy()
    return q


def law(cand, prof, at=None):
    """turbulent shear stress on a profile (at the indices 'at'); a local law is asked point by point"""
    idx = np.arange(len(prof["y"])) if at is None else np.asarray(at)
    if not cand.profile:
        return np.array([float(answer(cand, {**prof, **{k: float(prof[k][i]) for k in PROFILE_KEYS}})[2]) for i in idx])
    return np.broadcast_to(answer(cand, prof)[2], prof["y"].shape)[idx].copy()


class NoSolution(RuntimeError):
    pass


def shear_from_stress(cand, q, scan=16):
    """dUdy with nu dUdy + turbulent stress = tau at one point, tau >= 0: the smallest root; second value: more than one found."""
    nu, tau = q["nu"], q["tau"]

    def f(S):
        v = nu * S + float(answer(cand, {**q, "dUdy": S})[2]) - tau
        if not np.isfinite(v):
            raise NoSolution("the law returned a value that is not finite")
        return v

    if tau <= 0:
        return 0.0, False
    hi = tau / nu
    for _ in range(40):
        if f(hi) >= 0:
            break
        hi *= 4
    else:
        raise NoSolution("no dUdy carries the total stress")
    xs = hi * np.logspace(-12, 0, scan + 4)                # not dUdy = 0 itself, where an eddy viscosity may be infinite
    vs = np.array([f(x) for x in xs])
    if vs[0] >= 0:
        return float(xs[0]), False
    change = np.nonzero((vs[:-1] < 0) & (vs[1:] >= 0))[0]
    if not len(change):
        raise NoSolution("no sign change: the total stress is not carried")
    i = change[0]
    root = brentq(f, xs[i], xs[i + 1], xtol=1e-14 * hi, rtol=1e-12)
    return root, int(np.sum(np.sign(vs[1:]) != np.sign(vs[:-1]))) > 1


def march(cand, Re_tau, tau_of, geometry, nodes):
    """Velocity from the total stress, wall units (nu = u_tau = 1); trapezoidal steps, U taken into the law as it grows."""
    y = np.concatenate([[0.0], np.geomspace(0.05, Re_tau, nodes)])
    U, S = np.zeros_like(y), np.zeros_like(y)
    S[0], twice = tau_of(0.0), False
    for i in range(1, len(y)):
        h = y[i] - y[i - 1]
        U_guess = U[i - 1] + h * S[i - 1]
        for _ in range(2):
            q = state(y[i], Re_tau, 1.0, U_guess, S[i - 1], tau_of(y[i]), tau_of(0.0), geometry)
            S[i], two = shear_from_stress(cand, q)
            U_guess = U[i - 1] + 0.5 * h * (S[i] + S[i - 1])
        twice |= two
        U[i] = U_guess
    return y, U, twice


def iterate(cand, Re_tau, tau_of, geometry, nodes, sweeps=300):
    """the same solve for a non-local law: Newton steps on the whole profile, the slope taken from a rescaled dUdy"""
    y = np.concatenate([[0.0], np.geomspace(0.05, Re_tau, nodes)])
    tau = np.array([tau_of(v) for v in y])
    S = np.maximum(tau, 0.0).copy()

    def balance(S):
        U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        return S + law(cand, profile(y, Re_tau, 1.0, U, S, tau, tau[0], geometry)) - tau

    for _ in range(sweeps):
        F = balance(S)
        if not np.all(np.isfinite(F)):
            raise NoSolution("the law returned a value that is not finite")
        if np.max(np.abs(F)) < 1e-9 * np.max(np.abs(tau)):
            return y, np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))]), False
        h = 1e-6 * S + 1e-12
        slope = np.maximum((balance(S + h) - F) / h, 1.0)
        S = np.maximum(S - 0.8 * F / slope, 0.0)
    raise NoSolution("the iteration on the profile did not settle")


def velocity(cand, Re_tau, tau_of, geometry, nodes):
    return (iterate if cand.profile else march)(cand, Re_tau, tau_of, geometry, nodes)


# ---------------------------------------------------------------- exact checks

def _sample(geometry, a=1.0, b=1.0, V=0.0, sign=1.0):
    """a made-up profile with rotation and swirl, in units with lengths times a and times times b, shifted by V, mirrored by sign"""
    y = np.concatenate([[0.0], np.geomspace(1e-4, 1.0, 160)])
    nu = 1e-3
    S = (1 - 0.5 * y) / (nu + 0.4 * y)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))]) / 6
    tau = 1 - y**2 if geometry == "bl" else 1 - y
    v = a / b
    return profile(y * a, a, nu * a * a / b, sign * U * v + V, sign * S / b, sign * tau * v * v, sign * v * v, geometry,
                   U_wall=V, Omega=sign * 0.7 / b, swirl=0.3 * (1 + y) / b)


def _compare(cand, make, factor):
    worst, where = 0.0, ""
    at = np.array([20, 60, 100, 140, 150, 158])
    for geometry in GEOMETRIES:
        want = law(cand, _sample(geometry), at) * factor
        got = law(cand, make(geometry), at)
        for w, g, i in zip(want, got, at):
            if not (np.isfinite(w) and np.isfinite(g)):
                return np.nan, f"point {i}"
            off = abs(g - w) / max(abs(w), 1e-300) if w or g else 0.0
            if off > worst:
                worst, where = off, f"sample {geometry}, point {i}"
    return worst, where


def exact(cand):
    rows = []

    def add(check, ok, detail, proves):
        rows.append(Row("EXACT", check, ok if isinstance(ok, str) else (MET if ok else MISSED), detail, proves))

    a, b = 3.7, 0.23
    v = a / b

    def same(check, make, factor, what, proves):
        try:
            off, where = _compare(cand, make, factor)
            if not np.isfinite(off):
                add(check, MISSED, f"the law returned a value that is not a number ({where})", proves)
            else:
                add(check, off < 1e-9, f"{what} {off:.1e}" + (f" ({where})" if off >= 1e-9 else ""), proves)
        except Exception as e:
            add(check, CANT, f"{type(e).__name__}: {e}", proves)

    same("wall: dimensions", lambda g: _sample(g, a, b), v * v, "largest change under new units of length and time",
         "proves: homogeneous under one rescaling of made-up profiles.  Not: that no declared constant carries a unit")
    same("wall: uniform motion of the whole frame", lambda g: _sample(g, V=5.0), 1.0, "largest change when U and U_wall are shifted together",
         "proves: Galilean invariance there (U only enters as U - U_wall).  Not: how a rotating frame must enter")
    same("wall: flow reversal and mirror", lambda g: _sample(g, sign=-1.0), -1.0, "largest change when flow and frame rotation are reversed",
         "proves: no preferred flow direction there.  Not: mirror in the span or azimuth")

    # at the wall: the turbulent shear stress is O(y^3), from continuity and no slip
    grid = np.concatenate([[0.0], np.geomspace(1e-4, 1000.0, 141)])
    ys_at = np.array([1, 2, 3, 4, 5])
    proof = "proves: the order of -uv next to the wall in one state.  Not: the coefficient.  Another order is MISSED; nothing is thrown out"
    try:
        vals = law(cand, profile(grid, 1000.0, 1.0, grid, 1.0, 1.0 - grid / 1000.0, 1.0, "channel"), ys_at)
        ys = grid[ys_at]
        if not np.all(np.isfinite(vals)):
            add("wall: order at the wall", MISSED, "the law returned a value that is not a number", proof)
        elif np.all(vals == 0):
            add("wall: order at the wall", MET, "the turbulent stress is exactly zero next to the wall", proof)
        elif np.all(vals > 0):
            n = np.polyfit(np.log(ys), np.log(vals), 1)[0]
            add("wall: order at the wall", n >= 2.9, f"-uv ~ y^{n:.2f} (needs at least 3)", proof)
        else:
            add("wall: order at the wall", CANT, f"turbulent stress next to the wall: {vals}", proof)
    except Exception as e:                                    # a law that breaks at the wall is a finding, not a crash
        add("wall: order at the wall", CANT, f"{type(e).__name__}: {e}", "")

    expectation = "an expectation, not a theorem"
    for check, S, tau, text in (("wall: zero total stress", 0.5, 0.0, "tau = 0"), ("wall: zero mean shear", 0.0, 0.3, "dUdy = 0")):
        try:
            got = [answer(cand, state(y, 1.0, 1e-3, 1.0, S, tau, 1.0, "channel")) if not cand.profile else None for y in (0.2, 0.6, 1.0)]
            if cand.profile:
                y_at = np.concatenate([[0.0], np.geomspace(1e-3, 1.0, 121)])
                out, key, _ = answer(cand, profile(y_at, 1.0, 1e-3, 1.0, S, tau, 1.0, "channel"))
                values = [float(np.broadcast_to(out, y_at.shape)[int(np.argmin(np.abs(y_at - y)))]) for y in (0.2, 0.6, 1.0)]
            else:
                key, values = got[0][1], [float(g[0]) for g in got]
            said = f"at {text} the law's {key} = {values[0]:.3g}, {values[1]:.3g}, {values[2]:.3g} at y/delta 0.2, 0.6, 1 (nu 0.001, u_tau 1)"
            if np.any(np.isnan(values)):
                add(check, MISSED, said + ": not a number", expectation)
            else:
                add(check, FINITE if np.all(np.isfinite(values)) else DIFFERS, said,
                    expectation + ": finite there.  An eddy viscosity must diverge where the shear vanishes and the stress does not")
        except Exception as e:
            add(check, CANT, f"{type(e).__name__}: {e}", expectation)

    # vanishing viscosity: dUdy from the momentum balance near the wall of a layer
    proof = "an expectation, not a theorem: a limit free of viscosity at y/delta 0.01 (a slow, logarithmic approach reads as differs)"
    try:
        got = []
        for nu in (1e-4, 1e-6, 1e-8):
            if cand.profile:
                Re = 1 / nu
                y, U, _ = iterate(cand, Re, lambda v, Re=Re: 1 - v / Re, "channel", 300)
                S = np.gradient(U, y)
                got.append(float(np.interp(0.01 * Re, y, S) * 0.01 * Re))
            else:
                S, _ = shear_from_stress(cand, state(0.01, 1.0, nu, 20.0, 1.0, 1.0, 1.0, "channel"))
                got.append(S * 0.01)
        steady = abs(got[2] - got[1]) <= 0.01 * abs(got[2])
        add("wall: vanishing viscosity", AS_EXPECTED if steady and 0 < got[2] < 1e3 else DIFFERS,
            f"(y/u_tau) dUdy = {got[0]:.3f}, {got[1]:.3f}, {got[2]:.3f} at nu 1e-4, 1e-6, 1e-8 (log law: 1/kappa)", proof)
    except Exception as e:
        add("wall: vanishing viscosity", CANT, f"{type(e).__name__}: {e}", proof)
    add("wall: realisability", NA, "the law gives an eddy viscosity or a length, no normal stresses", "")
    return rows


# ---------------------------------------------------------------- calibration profiles

def _lines(path):
    return [ln for ln in Path(path).read_text(errors="replace").splitlines() if ln.strip() and ln.lstrip()[0] not in "%#*"]


def channel_5200():
    base = DATA / "wall_budget_dns/channel_lee_moser"
    m = np.array([ln.split() for ln in _lines(base / "LM_Channel_5200_mean_prof.dat")], float)
    f = np.array([ln.split() for ln in _lines(base / "LM_Channel_5200_vel_fluc_prof.dat")], float)
    Re_tau = m[-1, 1] / m[-1, 0]
    return dict(name="channel Re_tau 5186 (Lee & Moser)", kind="channel", Re_tau=Re_tau, y=m[:, 1], U=m[:, 2], S=m[:, 3],
                muv=-f[:, 5], tau=1 - m[:, 1] / Re_tau, Re_b=np.trapezoid(m[:, 2], m[:, 0]) * Re_tau,
                Ub=np.trapezoid(m[:, 2], m[:, 0]), second=None)


def pipe_el_khoury(label):
    a = np.loadtxt(DATA / f"wall_budget_dns/pipe_el_khoury/pipe_{label}.dat")
    r, yp, uzur, dU = a[:, 0], a[:, 1], a[:, 5], a[:, 6]
    Re_tau = yp[-1] / r[-1]
    S = -dU
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
    Ub = 2 * np.trapezoid(U * (1 - r), r)
    Re_b = 2 * Ub * Re_tau
    others = []          # other groups and codes at the same Reynolds number within 2%: (name, difference in C_f)
    for ln in (DATA / "pipe_dns_yao2023/yao2023_table.csv").read_text().splitlines()[1:]:
        t = ln.split(",")
        if len(t) >= 3 and abs(float(t[1]) / Re_b - 1) <= 0.02:
            others.append(("Yao et al. 2023", abs(float(t[2]) / (8 / Ub**2) - 1)))
    if label == 180:     # Pirozzoli et al. 2021, the one legacy run at an El Khoury condition that is no row
        head = (DATA / "wall_budget_dns/pipe_pirozzoli2021/Pipe_profiles_Retau180.dat").read_text()
        lam = float(re.search(r"Friction coefficient\s*=\s*([\d.]+)", head).group(1))
        others.append(("Pirozzoli et al. 2021", abs(lam / (8 / Ub**2) - 1)))
    return dict(name=f"pipe Re_b {Re_b:.0f} (El Khoury)", kind="pipe", Re_tau=Re_tau, y=yp, U=U, S=S, muv=uzur,
                tau=1 - yp / Re_tau, Re_b=Re_b, Ub=Ub, others=others)


def _bl(name, y, U, S, muv, Re_tau, cf, Re_theta, others):
    return dict(name=name, kind="bl", Re_tau=Re_tau, y=y, U=U, S=S, muv=muv, tau=S + muv, cf=cf, Re_theta=Re_theta, others=others)


def _sillero(label):
    a = np.loadtxt(DATA / f"bl_zpg_sillero2013/profile_ReTheta_{label}.csv", delimiter=",", skiprows=1)
    return a, 2 / (np.interp(1.0, a[:, 0], a[:, 2]) / 0.99) ** 2


def bl_schlatter(label):
    path = DATA / f"bl_dns/vel_{label}_dns.prof"
    text = path.read_text(errors="replace")
    num = lambda key: float(re.search(key + r"\s*=\s*([\d.Ee+-]+)", text).group(1))
    a = np.array([ln.split() for ln in _lines(path)], float)
    Re_tau, Re_theta, cf = a[1, 1] / a[1, 0], num(r"Re_\{\\theta\}"), num("c_f")
    others = []
    if abs(Re_theta / 4000 - 1) <= 0.02:          # another group; the Re_theta difference removed with C_f ~ Re_theta^-1/4
        others.append(("Sillero et al. 2013", abs(_sillero(4000)[1] * (Re_theta / 4000) ** -0.25 / cf - 1)))
    return _bl(f"boundary layer Re_theta {Re_theta:.0f} (Schlatter & Orlu)", a[:, 1], a[:, 2], a[:, 12], -a[:, 6], Re_tau, cf, Re_theta, others)


def bl_sillero(label=6500):
    a, cf = _sillero(label)
    Re_tau = a[10, 1] / a[10, 0]
    ea = np.loadtxt(DATA / "bl_zpg_les_eitelamor2014/cases.csv", delimiter=",", skiprows=1, usecols=(1, 5))
    others = [("Eitel-Amor et al. 2014, LES", abs(np.interp(label, ea[:, 0], ea[:, 1]) / cf - 1))]
    return _bl(f"boundary layer Re_theta {label} (Sillero)", a[:, 1], a[:, 2], a[:, 3], -a[:, 7], Re_tau, cf, label, others)


def line_of(fl):
    """SPEC section 5: the largest of the source's own uncertainty (none stated for these), the difference from independent
    sources and the source against itself; the floor only without the first two.  Returns (line, what set it)"""
    if fl.get("others"):
        name, diff = max(fl["others"], key=lambda o: o[1])
        text = f"line {100 * diff:.2f}% (difference from {name})"
        return diff, text
    return CF_FLOOR, f"line {100 * CF_FLOOR:.1f}% (floor: no independent source at this condition)"


def flows():
    return [channel_5200(), pipe_el_khoury(180), pipe_el_khoury(360), pipe_el_khoury(550), pipe_el_khoury(1000),
            bl_schlatter("1410"), bl_schlatter("4060"), bl_sillero(6500)]


def a_priori(cand, fl):
    """-uv/u_tau^2 with the measured velocity gradient put into the law: largest error, rms error, where the largest is; the rms
    error that reading the total stress alone would give (nu_t = tau/dUdy - nu); and whether the law's answer depends on tau"""
    Re_tau = fl["Re_tau"]
    keep = (fl["y"] >= 1) & (fl["y"] <= Re_tau)
    y = fl["y"][keep]
    at = np.geomspace(y[0], y[-1], 80)
    grid = np.unique(np.concatenate([[0.0], np.geomspace(0.05, y[-1], 240), at]))
    U, S, tau, muv = (np.interp(grid, fl["y"], fl[k]) for k in ("U", "S", "tau", "muv"))
    idx = np.searchsorted(grid, at)
    given_out = law(cand, profile(grid, Re_tau, 1.0, U, S, tau, 1.0, fl["kind"]), idx)
    other = law(cand, profile(grid, Re_tau, 1.0, U, S, 1.1 * tau, 1.0, fl["kind"]), idx)
    reads_tau = bool(np.any(np.abs(other - given_out) > 1e-9 * np.abs(given_out) + 1e-15))
    echo = float(np.sqrt(np.mean((tau[idx] - S[idx] - muv[idx]) ** 2)))
    err = given_out - muv[idx]
    if not np.all(np.isfinite(err)):
        raise NoSolution("the law returned a value that is not finite")
    return float(np.abs(err).max()), float(np.sqrt(np.mean(err**2))), float(at[np.argmax(np.abs(err))]), echo, reads_tau


class NoFlow(NoSolution):
    """the solve ended on a bulk velocity that no flow has: read as unconverged"""


def _result(entry, **numbers):
    """a bulk velocity that no flow has is a failed solve, not a result"""
    try:
        entry.result(**numbers)
    except Incomplete as e:
        entry.failed(str(e))
        raise NoFlow("the bulk velocity it came to is no flow's") from None


def solve(cand, fl, guard, nodes):
    """C_f error (fraction), U+ largest error, flag 'two roots'; through the row guard."""
    Re_tau = fl["Re_tau"]
    if fl["kind"] == "channel":
        problem, inputs = "plane", dict(Re_tau=float(Re_tau))
    elif fl["kind"] == "pipe":
        problem, inputs = "pipe", dict(Re_b=float(fl["Re_b"]))
    else:
        problem, inputs = "sink", dict(K=0.0)            # a boundary layer in a uniform stream is the sink flow with K = 0
    if fl["kind"] == "bl":
        tau_of = lambda y: float(np.interp(y, fl["y"], fl["tau"]))
    else:
        tau_of = lambda y: 1.0 - y / Re_tau
    with guard.solve(problem, **inputs) as s:
        try:
            y, U, twice = velocity(cand, Re_tau, tau_of, fl["kind"], nodes)
        except Exception as e:
            s.failed(f"{type(e).__name__}: {e}")
            raise
        eta = y / Re_tau
        if fl["kind"] == "bl":
            cf = 2 / (U[-1] / 0.99) ** 2
            s.result()
            cf_data = fl["cf"]
        else:
            Ub = 2 * np.trapezoid(U * (1 - eta), eta) if fl["kind"] == "pipe" else np.trapezoid(U, eta)
            Re_b = (2 if fl["kind"] == "pipe" else 1) * Ub * Re_tau
            _result(s, **({"Re_b": float(Re_b)} if fl["kind"] == "pipe" else {"Re_tau": float(Re_tau), "Re_b": float(Re_b)}))
            cf, cf_data = 2 / Ub**2, 2 / fl["Ub"] ** 2
    keep = fl["y"] <= Re_tau
    dU = np.interp(fl["y"][keep], y, U) - fl["U"][keep]
    return cf / cf_data - 1, float(dU[np.argmax(np.abs(dU))]), twice


def superpipe():
    """the surveys of McKeon et al. (2004) that the row guard lets a solve reach: one per Reynolds number not within 2% of a row"""
    rows_re = [sides[0][1]["Re_b"] for _, flow, sides in read_rows() if flow == "pipe"]
    out = {}
    for ln in (DATA / "superpipe_mckeon2004/friction.csv").read_text().splitlines()[1:]:
        t = ln.split(",")
        re_d, re_tau, lam = float(t[2]), float(t[3]), float(t[4])
        if all(abs(re_d / r - 1) > 0.02 for r in rows_re):
            out.setdefault(re_d, dict(Re_b=re_d, Re_tau=re_tau, lam=lam))
    return [out[k] for k in sorted(out)]


def furuichi(re_d):
    """lambda of the fit of Furuichi et al. (2015), another facility (data/pipe_exp_furuichi2015)"""
    head, val = (DATA / "pipe_exp_furuichi2015/furuichi2015_fit.csv").read_text().splitlines()[:2]
    c = dict(zip(head.split(","), map(float, val.split(","))))
    lam = 0.02
    for _ in range(60):
        x = re_d * lam**0.5
        u = c["a_plus"] / x
        rhs = (np.log10(x) - 8 * 2**0.5 * u * (np.log10(u) + np.log10(4 * 2**0.5))) / (2 * 2**0.5 * c["kappa"] * np.log10(np.e)) + c["C"]
        lam = 1 / rhs**2
    return lam if c["Re_D_min"] <= re_d <= c["Re_D_max"] else None


def superpipe_row(cand, guard):
    errs, lost = [], []
    surveys = superpipe()
    for s in surveys:
        Re_tau = s["Re_tau"]
        f = furuichi(s["Re_b"])
        line = max(SUPERPIPE, abs(f / s["lam"] - 1) if f else 0.0)         # the source's own, or the other facility
        try:
            got = []
            for nodes in NODES:
                with guard.solve("pipe", Re_b=float(s["Re_b"])) as g:
                    y, U, twice = velocity(cand, Re_tau, lambda v: 1 - v / Re_tau, "pipe", nodes)
                    eta = y / Re_tau
                    Ub = 2 * np.trapezoid(U * (1 - eta), eta)
                    _result(g, Re_b=float(2 * Ub * Re_tau))
                got.append(8 / Ub**2 / s["lam"] - 1)
            if abs(got[1] - got[0]) > min(0.002, line / 4) or twice:
                lost.append(f"Re_D {s['Re_b']:.3g} (not converged or two roots)")
            else:
                errs.append((got[1], s["Re_b"], line))
        except NearRow:
            lost.append(f"Re_D {s['Re_b']:.3g} (landed near a row, withheld)")
        except Exception as e:
            lost.append(f"Re_D {s['Re_b']:.3g} ({type(e).__name__})")
    check = f"Superpipe, {len(surveys)} surveys clear of rows: C_f, solved"
    if not errs:
        return Row("CALIBRATION", check, CANT, "no solve: " + "; ".join(lost[:3])), len(surveys)
    beyond = [e for e in errs if abs(e[0]) > e[2]]
    worst = max(errs, key=lambda e: abs(e[0]))
    detail = (f"C_f {100 * min(errs)[0]:+.2f}% to {100 * max(errs)[0]:+.2f}%; worst at Re_D {worst[1]:.3g}; {len(beyond)} of {len(errs)} beyond their line "
              f"({100 * min(e[2] for e in errs):.1f}% to {100 * max(e[2] for e in errs):.1f}%: the source's 2.2%, or Furuichi's fit where it differs more)")
    if lost:
        detail += f"; {len(lost)} without a value: " + "; ".join(lost[:3])
    verdict = MISSED if beyond else (CANT if lost else MET)
    return Row("CALIBRATION", check, verdict, detail), len(surveys)


def row_profiles():
    """Lee & Moser channels at Reynolds numbers of scored rows: velocity gradient and shear stress, never a friction target"""
    out = []
    for label in ("0180", "0550", "1000", "2000"):
        folder = DATA / ("wall_budget_dns/channel_lee_moser" if label == "1000" else "channel_dns_lm2015")
        name = f"LM_Channel_{label}_mean_prof." + ("dat" if label == "1000" else "txt")
        m = np.array([ln.split() for ln in _lines(folder / name)], float)
        Re_tau = m[-1, 1] / m[-1, 0]
        tau = 1 - m[:, 1] / Re_tau
        out.append(dict(name=f"channel Re_tau {Re_tau:.0f} (Lee & Moser, ROW PROFILE)", kind="channel", Re_tau=Re_tau, y=m[:, 1],
                        U=m[:, 2], S=m[:, 3], muv=tau - m[:, 3], tau=tau, Re_b=np.trapezoid(m[:, 2], m[:, 0]) * Re_tau))
    return out


def twins(fl):
    """plane-channel and open-channel rows within 3% of a profile: wider than the row guard's 2%, so that the same nominal case
    (Re_tau 182 here, 186 in row 0) is declared too"""
    out = []
    for i, flow, sides in read_rows():
        for name, numbers in sides:
            if flow in ("channel", "open_channel") and name == "plane":
                key = "Re_tau" if "Re_tau" in numbers else "Re_b"
                if abs(fl[key] / numbers[key] - 1) <= 0.03:
                    out.append(f"{flow} row {i}")
    return out


def superpipe_rows():
    """the pipe rows that sit at a Superpipe survey's Reynolds number"""
    rows = [(i, sides[0][1]["Re_b"]) for i, flow, sides in read_rows() if flow == "pipe"]
    ln = (DATA / "superpipe_mckeon2004/friction.csv").read_text().splitlines()[1:]
    surveys = [float(x.split(",")[2]) for x in ln]
    return [i for i, r in rows if any(abs(s / r - 1) <= 0.002 for s in surveys)]


def a_priori_row(cand, fl, name, tail):
    try:
        worst, rms, where, echo, reads_tau = a_priori(cand, fl)
        said = (f"error over u_tau^2: rms {rms:.3f}, largest {worst:.3f} at y+ {where:.0f}; reading tau alone gives rms {echo:.3f}"
                + ("; THIS LAW READS tau" if reads_tau else "") + tail)
        return Row("CALIBRATION", name, SHOWN, said)
    except Exception as e:
        return Row("CALIBRATION", name, CANT, f"{type(e).__name__}: {e}")


def declared_rows(superpipe_used):
    """what a law developed here has to count as calibration rows: every channel, open-channel and smooth-pipe row; the rows of
    the Superpipe only if its surveys were read"""
    spare = [] if superpipe_used else superpipe_rows()
    out = {}
    for i, flow, _ in read_rows():
        if flow in ("channel", "open_channel", "pipe") and i not in spare:
            out.setdefault(flow, []).append(i)
    return "; ".join(f"{flow} rows {', '.join(map(str, rows))}" for flow, rows in out.items())


def calibration(cand, log, with_rows=False, with_superpipe=False):
    """rows of the table and the number of flows tried"""
    rows, tried = [], 0
    guard = RowGuard("proving ground", log=log)
    for fl in flows():
        tried += 1
        label = fl["name"]
        rows.append(a_priori_row(cand, fl, f"{label}: a-priori -uv", ""))
        line, said = line_of(fl)
        what = "C_f, solved" + (" with the measured total stress" if fl["kind"] == "bl" else "")
        try:
            coarse = solve(cand, fl, guard, NODES[0])
            cf, dU, twice = solve(cand, fl, guard, NODES[1])
            moved = abs(cf - coarse[0])
            detail = f"C_f {100 * cf:+.2f}%, largest U+ error {dU:+.2f}; {said}"
            if moved > min(0.002, max(line, NARROW) / 4):
                rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, UNCONVERGED))
            elif twice:
                rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, "more than one dUdy carries the stress: no C_f or error is printed"))
            elif line < NARROW:
                rows.append(Row("CALIBRATION", f"{label}: {what}", SHOWN, detail + ": reported, never counted; read the signed error by eye"))
            else:
                ok = abs(cf) <= line
                rows.append(Row("CALIBRATION", f"{label}: {what}", MET if ok else MISSED,
                                detail if ok else detail + f"; beyond the line by {100 * (abs(cf) - line):.2f}%"))
        except NoFlow:
            rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, UNCONVERGED))
        except NearRow:
            rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, "the solution came within 2% of a scored row: numbers withheld"))
        except Exception as e:
            rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, f"{type(e).__name__}: {e}"))
    if with_superpipe:
        row, n = superpipe_row(cand, guard)
        rows.append(row)
        tried += n
        rows.append(Row("CALIBRATION", "SUPERPIPE was read", SHOWN,
                        "a law developed with this run has these as calibration rows: " + ", ".join(f"pipe row {i}" for i in superpipe_rows())))
    else:
        rows.append(Row("CALIBRATION", "Superpipe surveys", NA,
                        "not read: they lie on the friction curve of the Superpipe rows (--superpipe reads them, and says what that costs)"))
    guard.close(dropped="withheld: the table says 'cannot tell'")
    if with_rows:
        named = []
        for fl in row_profiles():
            tried += 1
            named += twins(fl)
            rows.append(a_priori_row(cand, fl, f"{fl['name']}: a-priori -uv", "; no solve check"))
        rows.append(Row("CALIBRATION", "ROW PROFILES were read", SHOWN,
                        "a law developed with this run has these as calibration rows: " + ", ".join(named)))
    rows.append(Row("CALIBRATION", "round wake", NA, "missing: an algebraic wall-layer law has no form for a free flow here"))
    if not with_rows:
        rows.append(Row("CALIBRATION", "plane channel at low Reynolds number", NA,
                        "not read: every such profile is at a row's Reynolds number (--row-profiles reads them, and says what that costs)"))
    return rows, tried
