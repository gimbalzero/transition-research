"""Proving ground, algebraic wall laws: exact checks, then the calibration profiles that are no scored row or twin of one."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from .pg_core import CANT, MET, MISSED, NA, SHOWN, Row

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import NearRow, RowGuard  # noqa: E402

CF_FLOOR = 0.01      # benchmark_1d_design.md section 4.1: floor for C_f from a simulation


# ---------------------------------------------------------------- the law

def nu_t(cand, q):
    out = cand.wall(dict(q), cand.c)
    if "nu_t" in out:
        return float(out["nu_t"])
    return float(out["l"]) ** 2 * abs(q["dUdy"])


def state(y, delta, nu, U, S, tau, tau_wall, geometry, U_wall=0.0):
    return dict(y=float(y), delta=float(delta), nu=float(nu), U=float(U), U_wall=float(U_wall), dUdy=float(S), tau=float(tau),
                tau_wall=float(tau_wall), geometry=geometry)


class NoSolution(RuntimeError):
    pass


def shear_from_stress(cand, q, scan=16):
    """dUdy with (nu + nu_t) dUdy = tau at one point, tau >= 0: the smallest root; second value: more than one found."""
    nu, tau = q["nu"], q["tau"]

    def f(S):
        v = (nu + nu_t(cand, {**q, "dUdy": S})) * S - tau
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
    xs = np.concatenate([[0.0], hi * np.logspace(-9, 0, scan)])
    vs = np.array([f(x) for x in xs])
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


# ---------------------------------------------------------------- exact checks

SAMPLES = [dict(y=0.02, delta=1.0, nu=1e-3, U=0.3, S=18.0, tau=0.98), dict(y=0.3, delta=1.0, nu=1e-3, U=1.1, S=2.2, tau=0.7),
           dict(y=0.9, delta=1.0, nu=1e-4, U=1.3, S=0.4, tau=0.1)]


def _sample(s, geometry, a=1.0, b=1.0, V=0.0, sign=1.0):
    """the sample in units with lengths times a and times times b, shifted by V, mirrored by sign"""
    v = a / b
    return state(s["y"] * a, s["delta"] * a, s["nu"] * a * a / b, sign * s["U"] * v + V, sign * s["S"] / b, sign * s["tau"] * v * v,
                 sign * 1.0 * v * v, geometry, U_wall=V)


def _compare(cand, make, factor):
    worst, where = 0.0, ""
    for geometry in ("channel", "pipe", "bl"):
        for s in SAMPLES:
            base = cand.wall(dict(_sample(s, geometry)), cand.c)
            other = cand.wall(dict(make(s, geometry)), cand.c)
            key = "nu_t" if "nu_t" in base else "l"
            want = float(base[key]) * factor[key]
            got = float(other[key])
            off = abs(got - want) / max(abs(want), 1e-300) if want or got else 0.0
            if not off <= worst:
                worst, where = off, f"{geometry}, y/delta {s['y'] / s['delta']:g}"
    return worst, where


def exact(cand):
    rows = []

    def add(check, ok, detail, proves):
        rows.append(Row("EXACT", check, ok if isinstance(ok, str) else (MET if ok else MISSED), detail, proves))

    a, b = 3.7, 0.23
    off, where = _compare(cand, lambda s, g: _sample(s, g, a, b), {"nu_t": a * a / b, "l": a})
    add("wall: dimensions", off < 1e-9, f"largest change under new units of length and time {off:.1e}" + (f" ({where})" if off >= 1e-9 else ""),
        "proves: homogeneous under one rescaling at the sampled states.  Not: that no declared constant carries a unit")
    off, where = _compare(cand, lambda s, g: _sample(s, g, V=5.0), {"nu_t": 1.0, "l": 1.0})
    add("wall: uniform motion of the whole frame", off < 1e-9, f"largest change when U and U_wall are shifted together {off:.1e}",
        "proves: Galilean invariance at the sampled states (U only enters as U - U_wall).  Not: rotating frames, which a wall law here never sees")
    off, where = _compare(cand, lambda s, g: _sample(s, g, sign=-1.0), {"nu_t": 1.0, "l": 1.0})
    add("wall: flow reversal and mirror", off < 1e-9, f"largest change when the flow is reversed {off:.1e}",
        "proves: no preferred flow direction at the sampled states.  Not: mirror in the span, which no input of the law can see")

    # at the wall: nu_t ~ y^n with n >= 3, from continuity and no slip
    try:
        ys = np.array([1e-4, 2e-4, 4e-4])
        vals = []
        for y in ys:
            q = state(y, 1000.0, 1.0, y, 1.0, 1.0 - y / 1000.0, 1.0, "channel")
            vals.append(nu_t(cand, q))
        vals = np.array(vals)
        if np.all(vals == 0):
            add("wall: order at the wall", MET, "nu_t is exactly zero next to the wall", "proves: the bound -uv = O(y^3)")
        elif np.all(vals > 0):
            n = np.polyfit(np.log(ys), np.log(vals), 1)[0]
            add("wall: order at the wall", n >= 2.9, f"nu_t ~ y^{n:.2f} (needs at least 3)",
                "proves: the order at three points near the wall.  Not: the coefficient, nor the order with other wall stresses")
        else:
            add("wall: order at the wall", CANT, f"nu_t next to the wall: {vals}", "")
    except Exception as e:                                    # a law that breaks at the wall is a finding, not a crash
        add("wall: order at the wall", CANT, f"{type(e).__name__}: {e}", "")

    def finite_at(S, tau):
        v = [nu_t(cand, state(y, 1.0, 1e-3, 1.0, S, tau, 1.0, "channel")) for y in (0.2, 0.6, 1.0)]
        return v, bool(np.all(np.isfinite(v)))

    for check, S, tau, text in (("wall: zero total stress", 0.5, 0.0, "tau = 0"), ("wall: zero mean shear", 0.0, 0.3, "dUdy = 0")):
        try:
            v, ok = finite_at(S, tau)
            add(check, ok, f"at {text} nu_t = {v[0]:.3g}, {v[1]:.3g}, {v[2]:.3g} at y/delta 0.2, 0.6, 1 (nu 0.001, u_tau 1)",
                "proves: stays finite there.  Not: the value; measured flows still mix where the stress is zero, and nu_t = 0 there is a warning")
        except Exception as e:
            add(check, MISSED, f"{type(e).__name__}: {e}", "")

    # vanishing viscosity, constant stress layer: dUdy from the momentum balance
    try:
        got = []
        for nu in (1e-4, 1e-6, 1e-8):
            q = state(0.01, 1.0, nu, 20.0, 1.0, 1.0, 1.0, "channel")
            S, _ = shear_from_stress(cand, q)
            got.append(S * 0.01)
        steady = abs(got[2] - got[1]) <= 0.01 * abs(got[2])
        add("wall: vanishing viscosity", steady and 0 < got[2] < 1e3,
            f"(y/u_tau) dUdy = {got[0]:.3f}, {got[1]:.3f}, {got[2]:.3f} at nu 1e-4, 1e-6, 1e-8 (log law: 1/kappa)",
            "proves: a limit free of viscosity exists at one point of a constant-stress layer.  That is an expectation, not a theorem")
    except Exception as e:
        add("wall: vanishing viscosity", CANT, f"{type(e).__name__}: {e}", "")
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
    second = None          # lambda of Yao et al. (2023), another group and code, where the Reynolds number matches within 2%
    for ln in (DATA / "pipe_dns_yao2023/yao2023_table.csv").read_text().splitlines()[1:]:
        t = ln.split(",")
        if len(t) >= 3 and abs(float(t[1]) / (2 * Ub * Re_tau) - 1) <= 0.02:
            second = ("Yao et al. 2023", abs(float(t[2]) / (8 / Ub**2) - 1))
    return dict(name=f"pipe Re_b {2 * Ub * Re_tau:.0f} (El Khoury)", kind="pipe", Re_tau=Re_tau, y=yp, U=U, S=S, muv=uzur,
                tau=1 - yp / Re_tau, Re_b=2 * Ub * Re_tau, Ub=Ub, second=second)


def _bl(name, y, U, S, muv, Re_tau, cf, second=None):
    return dict(name=name, kind="bl", Re_tau=Re_tau, y=y, U=U, S=S, muv=muv, tau=S + muv, cf=cf, second=second)


def bl_schlatter(label):
    path = DATA / f"bl_dns/vel_{label}_dns.prof"
    text = path.read_text(errors="replace")
    num = lambda key: float(re.search(key + r"\s*=\s*([\d.Ee+-]+)", text).group(1))
    a = np.array([ln.split() for ln in _lines(path)], float)
    Re_tau = a[1, 1] / a[1, 0]
    return _bl(f"boundary layer Re_theta {num(r'Re_\{\\theta\}'):.0f} (Schlatter & Orlu)", a[:, 1], a[:, 2], a[:, 12], -a[:, 6],
               Re_tau, num("c_f"))


def bl_sillero(label=6500):
    a = np.loadtxt(DATA / f"bl_zpg_sillero2013/profile_ReTheta_{label}.csv", delimiter=",", skiprows=1)
    Re_tau = a[10, 1] / a[10, 0]
    cf = 2 / (np.interp(1.0, a[:, 0], a[:, 2]) / 0.99) ** 2
    return _bl(f"boundary layer Re_theta {label} (Sillero)", a[:, 1], a[:, 2], a[:, 3], -a[:, 7], Re_tau, cf)


def flows():
    return [channel_5200(), pipe_el_khoury(180), pipe_el_khoury(360), pipe_el_khoury(550), pipe_el_khoury(1000),
            bl_schlatter("1410"), bl_schlatter("4060"), bl_sillero(6500)]


def a_priori(cand, fl):
    """largest and rms error of -uv/u_tau^2 with the measured velocity gradient put into the law"""
    Re_tau = fl["Re_tau"]
    keep = (fl["y"] >= 1) & (fl["y"] <= Re_tau)
    y = fl["y"][keep]
    at = np.geomspace(y[0], y[-1], 80)
    err = []
    for yy in at:
        U, S, tau, muv = (np.interp(yy, fl["y"], fl[k]) for k in ("U", "S", "tau", "muv"))
        q = state(yy, Re_tau, 1.0, U, S, tau, 1.0, fl["kind"])
        err.append(nu_t(cand, q) * S - muv)
    err = np.array(err)
    return float(np.abs(err).max()), float(np.sqrt(np.mean(err**2))), float(at[np.argmax(np.abs(err))])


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
            y, U, twice = march(cand, Re_tau, tau_of, fl["kind"], nodes)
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
            s.result(**({"Re_b": float(Re_b)} if fl["kind"] == "pipe" else {"Re_tau": float(Re_tau), "Re_b": float(Re_b)}))
            cf, cf_data = 2 / Ub**2, 2 / fl["Ub"] ** 2
    keep = fl["y"] <= Re_tau
    dU = np.interp(fl["y"][keep], y, U) - fl["U"][keep]
    return cf / cf_data - 1, float(dU[np.argmax(np.abs(dU))]), twice


def calibration(cand, log):
    """rows of the table and the number of flows tried"""
    rows, tried = [], 0
    guard = RowGuard("proving ground", log=log)
    for fl in flows():
        tried += 1
        label = fl["name"]
        try:
            worst, rms, where = a_priori(cand, fl)
            rows.append(Row("CALIBRATION", f"{label}: a-priori -uv", SHOWN,
                            f"error over u_tau^2: rms {rms:.3f}, largest {worst:.3f} at y+ {where:.0f}; no source states a spread"))
        except Exception as e:
            rows.append(Row("CALIBRATION", f"{label}: a-priori -uv", CANT, f"{type(e).__name__}: {e}"))
        spread = fl["second"][1] if fl["second"] else None
        line = max(CF_FLOOR, spread or 0.0)
        said = (f"data spread {100 * spread:.1f}% ({fl['second'][0]})" if fl["second"] else "no second source") + f", line {100 * line:.1f}%"
        try:
            coarse = solve(cand, fl, guard, 120)
            cf, dU, twice = solve(cand, fl, guard, 240)
            moved = abs(cf - coarse[0])
            what = "C_f, solved" + (" with the measured total stress" if fl["kind"] == "bl" else "")
            detail = f"C_f {100 * cf:+.2f}%, largest U+ error {dU:+.2f}; {said}"
            if moved > 0.005:
                rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, detail + f"; not converged, moved {100 * moved:.2f}% between grids"))
            elif twice:
                rows.append(Row("CALIBRATION", f"{label}: {what}", CANT, detail + "; more than one dUdy carries the stress (smallest taken)"))
            else:
                ok = abs(cf) <= line
                rows.append(Row("CALIBRATION", f"{label}: {what}", MET if ok else MISSED,
                                detail if ok else detail + f"; beyond the line by {100 * (abs(cf) - line):.2f}%"))
        except NearRow:
            rows.append(Row("CALIBRATION", f"{label}: C_f, solved", CANT, "the solution came within 2% of a scored row: numbers withheld"))
        except Exception as e:
            rows.append(Row("CALIBRATION", f"{label}: C_f, solved", CANT, f"{type(e).__name__}: {e}"))
    guard.close()
    rows.append(Row("CALIBRATION", "round wake", NA, "missing: an algebraic wall-layer law has no form for a free flow here"))
    rows.append(Row("CALIBRATION", "plane channel at low Reynolds number", NA, "missing: every such profile held is a scored row or a twin of one"))
    return rows, tried
