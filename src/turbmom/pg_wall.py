"""Proving ground, algebraic wall laws: exact checks, then calibration profiles.  By default none of them is a scored row or a
twin of one.  On request only: channel profiles at rows' Reynolds numbers (a-priori), and Superpipe friction between its rows."""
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
from b1d_row_guard import NearRow, RowGuard, read_rows  # noqa: E402

CF_FLOOR = 0.01      # benchmark_1d_design.md section 4.1: floor for C_f from a simulation
SUPERPIPE = 0.022    # SPEC section 5: the Superpipe's 1.1% on lambda, doubled
NEAR_PIPE = 0.03     # no C_f comparison for a pipe this close to a pipe row's Reynolds number unless --superpipe is on
PROFILE_KEYS = ("y", "U", "dUdy", "tau", "swirl_shear")


# ---------------------------------------------------------------- the law

def nu_t(cand, q):
    out = cand.wall(dict(q), cand.c)
    if "nu_t" in out:
        return float(out["nu_t"])
    return float(out["l"]) ** 2 * abs(q["dUdy"])


def state(y, delta, nu, U, S, tau, tau_wall, geometry, U_wall=0.0, Omega=0.0, swirl=0.0):
    return dict(y=float(y), delta=float(delta), nu=float(nu), U=float(U), U_wall=float(U_wall), dUdy=float(S), tau=float(tau),
                tau_wall=float(tau_wall), geometry=geometry, Omega=float(Omega), swirl_shear=float(swirl),
                R_outer=float(delta) if geometry == "pipe" else np.inf, R_inner=0.0 if geometry == "pipe" else np.inf)


def profile(y, delta, nu, U, S, tau, tau_wall, geometry, U_wall=0.0, Omega=0.0, swirl=0.0):
    """the same inputs with y, U, dUdy, tau and swirl_shear as arrays"""
    q = state(0.0, delta, nu, 0.0, 0.0, 0.0, tau_wall, geometry, U_wall, Omega, 0.0)
    y = np.asarray(y, float)
    q["y"] = y
    for key, v in (("U", U), ("dUdy", S), ("tau", tau), ("swirl_shear", swirl)):
        q[key] = np.broadcast_to(np.asarray(v, float), y.shape).copy()
    return q


def law(cand, prof, at=None):
    """nu_t on a profile (at the indices 'at'); a local law is asked point by point"""
    idx = np.arange(len(prof["y"])) if at is None else np.asarray(at)
    if not cand.profile:
        return np.array([nu_t(cand, {**prof, **{k: float(prof[k][i]) for k in PROFILE_KEYS}}) for i in idx])
    out = cand.wall({k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in prof.items()}, cand.c)
    v = np.asarray(out["nu_t"], float) if "nu_t" in out else np.asarray(out["l"], float) ** 2 * np.abs(prof["dUdy"])
    return np.broadcast_to(v, prof["y"].shape)[idx].copy()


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


def iterate(cand, Re_tau, tau_of, geometry, nodes, sweeps=600):
    """the same solve for a non-local law: the whole profile is repeated until dUdy settles"""
    y = np.concatenate([[0.0], np.geomspace(0.05, Re_tau, nodes)])
    tau = np.array([tau_of(v) for v in y])
    S, U = tau.copy(), np.zeros_like(y)
    for _ in range(sweeps):
        U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        visc = 1.0 + law(cand, profile(y, Re_tau, 1.0, U, S, tau, tau[0], geometry))
        if not (np.all(np.isfinite(visc)) and np.all(visc > 0)):
            raise NoSolution("nu + nu_t is not positive everywhere")
        new = tau / visc
        if np.max(np.abs(new - S)) < 1e-9 * np.max(np.abs(tau)):
            return y, np.concatenate([[0.0], np.cumsum(0.5 * (new[1:] + new[:-1]) * np.diff(y))]), False
        S = 0.5 * (S + new)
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
    for geometry in ("channel", "pipe", "bl"):
        want = law(cand, _sample(geometry), at) * factor
        got = law(cand, make(geometry), at)
        for w, g, i in zip(want, got, at):
            off = abs(g - w) / max(abs(w), 1e-300) if w or g else 0.0
            if not off <= worst:
                worst, where = off, f"{geometry}, point {i}"
    return worst, where


def exact(cand):
    rows = []

    def add(check, ok, detail, proves):
        rows.append(Row("EXACT", check, ok if isinstance(ok, str) else (MET if ok else MISSED), detail, proves))

    a, b = 3.7, 0.23

    def same(check, make, factor, what, proves):
        try:
            off, where = _compare(cand, make, factor)
            add(check, off < 1e-9, f"{what} {off:.1e}" + (f" ({where})" if off >= 1e-9 else ""), proves)
        except Exception as e:
            add(check, CANT, f"{type(e).__name__}: {e}", proves)

    same("wall: dimensions", lambda g: _sample(g, a, b), a * a / b, "largest change under new units of length and time",
         "proves: homogeneous under one rescaling of made-up profiles.  Not: that no declared constant carries a unit")
    same("wall: uniform motion of the whole frame", lambda g: _sample(g, V=5.0), 1.0, "largest change when U and U_wall are shifted together",
         "proves: Galilean invariance there (U only enters as U - U_wall).  Not: how a rotating frame must enter")
    same("wall: flow reversal and mirror", lambda g: _sample(g, sign=-1.0), 1.0, "largest change when flow and frame rotation are reversed",
         "proves: no preferred flow direction there.  Not: mirror in the span or azimuth")

    # at the wall: nu_t ~ y^n with n >= 3, from continuity and no slip (exact for the shear stress)
    grid = np.concatenate([[0.0], np.geomspace(1e-4, 1000.0, 141)])
    ys_at = np.array([1, 2, 3, 4, 5])
    try:
        vals = law(cand, profile(grid, 1000.0, 1.0, grid, 1.0, 1.0 - grid / 1000.0, 1.0, "channel"), ys_at)
        ys = grid[ys_at]
        proof = "proves: the order next to the wall in one state.  Not: the coefficient.  Another order is shown as MISSED; nothing is thrown out"
        if np.all(vals == 0):
            add("wall: order at the wall", MET, "nu_t is exactly zero next to the wall", proof)
        elif np.all(vals > 0):
            n = np.polyfit(np.log(ys), np.log(vals), 1)[0]
            add("wall: order at the wall", n >= 2.9, f"nu_t ~ y^{n:.2f} (needs at least 3)", proof)
        else:
            add("wall: order at the wall", CANT, f"nu_t next to the wall: {vals}", proof)
    except Exception as e:                                    # a law that breaks at the wall is a finding, not a crash
        add("wall: order at the wall", CANT, f"{type(e).__name__}: {e}", "")

    y_at = np.concatenate([[0.0], np.geomspace(1e-3, 1.0, 121)])
    at = [int(np.argmin(np.abs(y_at - v))) for v in (0.2, 0.6, 1.0)]
    for check, S, tau, text in (("wall: zero total stress", 0.5, 0.0, "tau = 0"), ("wall: zero mean shear", 0.0, 0.3, "dUdy = 0")):
        try:
            v = law(cand, profile(y_at, 1.0, 1e-3, 1.0, S, tau, 1.0, "channel"), at)
            add(check, bool(np.all(np.isfinite(v))),
                f"at {text} nu_t = {v[0]:.3g}, {v[1]:.3g}, {v[2]:.3g} at y/delta 0.2, 0.6, 1 (nu 0.001, u_tau 1)",
                "proves: stays finite there.  Not: the value; measured flows still mix where the stress is zero, and nu_t = 0 there is a warning")
        except Exception as e:
            add(check, MISSED, f"{type(e).__name__}: {e}", "")

    # vanishing viscosity: dUdy from the momentum balance near the wall of a layer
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
        add("wall: vanishing viscosity", steady and 0 < got[2] < 1e3,
            f"(y/u_tau) dUdy = {got[0]:.3f}, {got[1]:.3f}, {got[2]:.3f} at nu 1e-4, 1e-6, 1e-8 (log law: 1/kappa)",
            "proves: a limit free of viscosity exists at y/delta 0.01.  That is an expectation, not a theorem")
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
    grid = np.unique(np.concatenate([[0.0], np.geomspace(0.05, y[-1], 240), at]))
    U, S, tau, muv = (np.interp(grid, fl["y"], fl[k]) for k in ("U", "S", "tau", "muv"))
    idx = np.searchsorted(grid, at)
    err = law(cand, profile(grid, Re_tau, 1.0, U, S, tau, 1.0, fl["kind"]), idx) * S[idx] - muv[idx]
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
            s.result(**({"Re_b": float(Re_b)} if fl["kind"] == "pipe" else {"Re_tau": float(Re_tau), "Re_b": float(Re_b)}))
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
    errs, lost, other = [], [], []
    surveys = superpipe()
    for s in surveys:
        Re_tau = s["Re_tau"]
        try:
            got = []
            for nodes in (120, 240):
                with guard.solve("pipe", Re_b=float(s["Re_b"])) as g:
                    y, U, twice = velocity(cand, Re_tau, lambda v: 1 - v / Re_tau, "pipe", nodes)
                    eta = y / Re_tau
                    Ub = 2 * np.trapezoid(U * (1 - eta), eta)
                    g.result(Re_b=float(2 * Ub * Re_tau))
                got.append(8 / Ub**2 / s["lam"] - 1)
            if abs(got[1] - got[0]) > 0.005 or twice:
                lost.append(f"Re_D {s['Re_b']:.3g} (not converged or two roots)")
            else:
                errs.append((got[1], s["Re_b"]))
        except NearRow:
            lost.append(f"Re_D {s['Re_b']:.3g} (landed near a row, withheld)")
        except Exception as e:
            lost.append(f"Re_D {s['Re_b']:.3g} ({type(e).__name__})")
        f = furuichi(s["Re_b"])
        if f:
            other.append(abs(f / s["lam"] - 1))
    check = f"Superpipe, {len(surveys)} surveys clear of rows: C_f, solved"
    said = f"line {100 * SUPERPIPE:.1f}% (the source's, doubled); " + (f"a second facility's fit differs from them by up to {100 * max(other):.1f}%" if other else "no second source")
    if not errs:
        return Row("CALIBRATION", check, CANT, "no solve: " + "; ".join(lost[:3])), len(surveys)
    beyond = [e for e in errs if abs(e[0]) > SUPERPIPE]
    worst = max(errs, key=lambda e: abs(e[0]))
    detail = (f"C_f {100 * min(errs)[0]:+.2f}% to {100 * max(errs)[0]:+.2f}% (Re_D {surveys[0]['Re_b']:.3g} to {surveys[-1]['Re_b']:.3g}); "
              f"worst at Re_D {worst[1]:.3g}; {len(beyond)} of {len(errs)} beyond; {said}")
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


def pipe_rows(re_b=None, within=NEAR_PIPE):
    """pipe rows' numbers: those within 'within' of re_b, or, with re_b None, those at a Superpipe survey's Reynolds number"""
    rows = [(i, sides[0][1]["Re_b"]) for i, flow, sides in read_rows() if flow == "pipe"]
    if re_b is not None:
        return [i for i, r in rows if abs(re_b / r - 1) <= within]
    ln = (DATA / "superpipe_mckeon2004/friction.csv").read_text().splitlines()[1:]
    surveys = [float(x.split(",")[2]) for x in ln]
    return [i for i, r in rows if any(abs(s / r - 1) <= 0.002 for s in surveys)]


def calibration(cand, log, with_rows=False, with_superpipe=False):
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
        near = pipe_rows(fl["Re_b"]) if fl["kind"] == "pipe" else []
        if near and not with_superpipe:
            rows.append(Row("CALIBRATION", f"{label}: C_f, solved", NA,
                            f"not compared: within {100 * NEAR_PIPE:.0f}% of pipe row {', '.join(map(str, near))} (--superpipe lifts this)"))
            continue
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
    if with_superpipe:
        row, n = superpipe_row(cand, guard)
        rows.append(row)
        tried += n
        rows.append(Row("CALIBRATION", "SUPERPIPE was read", SHOWN,
                        "a law developed with this run has these as calibration rows: " + ", ".join(f"pipe row {i}" for i in pipe_rows())))
    else:
        rows.append(Row("CALIBRATION", "Superpipe surveys", NA,
                        "not read: they lie on the friction curve of the Superpipe rows (--superpipe reads them, and says what that costs)"))
    guard.close()
    if with_rows:
        named = []
        for fl in row_profiles():
            tried += 1
            named += twins(fl)
            try:
                worst, rms, where = a_priori(cand, fl)
                rows.append(Row("CALIBRATION", f"{fl['name']}: a-priori -uv", SHOWN,
                                f"error over u_tau^2: rms {rms:.3f}, largest {worst:.3f} at y+ {where:.0f}; no solve check"))
            except Exception as e:
                rows.append(Row("CALIBRATION", f"{fl['name']}: a-priori -uv", CANT, f"{type(e).__name__}: {e}"))
        rows.append(Row("CALIBRATION", "ROW PROFILES were read", SHOWN,
                        "a law developed with this run has these as calibration rows: " + ", ".join(named)))
    rows.append(Row("CALIBRATION", "round wake", NA, "missing: an algebraic wall-layer law has no form for a free flow here"))
    if not with_rows:
        rows.append(Row("CALIBRATION", "plane channel at low Reynolds number", NA,
                        "not read: every such profile is at a row's Reynolds number (--row-profiles reads them, and says what that costs)"))
    return rows, tried
