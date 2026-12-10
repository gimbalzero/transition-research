"""Shared unified scorecard: every unification rule scored on the same rows, data and targets.

    from turbmom import scorecard as SC
    res = SC.score("principle", mode="fast")           # a named model
    res = SC.score(dict(path="sigma", closure="carried", C=0.1, alpha=0.3, my_new_option=1), mode="fast")
    print(SC.markdown({"mine": res}))

ROWS is the single list of rows (flow, case, quantity, target, data source).  score() runs the existing
solvers and returns one value per row plus pass/fail.  A model is

* a name in MODELS (principle, r50, r52, r53, r54, r56, komega, r60, r61, r63);
* a dict of options.  path="sigma" (default) passes every other key except "sim" straight to
  sigma.parallel / sigma.march / sigma.similarity, so a new rule written as an option of sigma.py is scored
  with no change here; "sim" holds extra keywords for sigma.similarity only (a value may be a dict keyed by
  flow, e.g. L={"plane_jet": 8.0, ...}); "inflow" (default: on for closures 'sigma' and 'carried') starts the
  boundary layers from the DNS/LES sigma (and l) as well as u.  path="r52" (beta) and
  path="komega" select those code paths;
* a callable fn(kind, case, cfg) -> dict | None, for code outside sigma.py.  It is called once per job, with
  the job kinds and return fields of _job() below (return None to leave the job's rows unscored).  It must
  be picklable (a module-level function) unless processes=1.

mode="full" reproduces the published results (Results 50, 52, 53, 54; same grids, steps, iterations,
initial conditions).  mode="fast" runs coarse grids and a subset of cases (a few minutes on 4 cores) for
screening ideas; its numbers are not the published ones.  Solver defaults are never changed here.

Pass criteria.  Free-shear rows: inside the measured range.  Rows scored as an error against DNS or LES
use a harness tolerance (TOL_DNS, TOL_LES below); these tolerances belong to the harness only, they are
not the declared criteria of any result.
"""
import os
import time
from dataclasses import dataclass
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from . import sigma as SG, rans1d, komega, bl, unify, walljet
from .data import load_all, bulk_velocity

ROOT = Path(__file__).resolve().parents[2]
TOL_DNS = 3.0          # % : drag, C_f and Re_tau errors against DNS
TOL_LES = 5.0          # % : C_f errors against the APG LES

# ------------------------------------------------------------------------------------------------
# rows
# ------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    key: str           # unique id, e.g. "par:channel550", "apg:b1n:1500", "S:plane_jet"
    group: str         # summary group
    flow: str
    case: str
    quantity: str
    lo: float          # pass if lo <= value <= hi (units of the quantity)
    hi: float
    target: str        # measured target, as printed
    source: str


PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
       "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
       "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
       "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
KKH = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813),
       "CP3": (3000, 1.33e-3, 154, 17.7, 1.974)}       # Re, a, Re_tau fixed, Re_tau moving, y0/delta
ZPG_RT = [1007, 1421, 2001, 2537, 3032, 3274, 3626, 3969, 4061]
APG = ("b1n", "b2n", "m13n", "m16n", "m18n")
APG_X = (600, 1500, 1800, 2100, 2300)
MIX_R = (0.0, 0.6, 0.9)
_SRC_PAR = {"channel": "DNS: Hoyas & Jimenez; Lozano-Duran & Jimenez (Re_tau 186 read on its own grid)",
            "pipe": "DNS: Pirozzoli et al.", "open_channel": "DNS: Pirozzoli", "couette": "DNS: Pirozzoli et al.; Hoyas & Oberlack"}
_FLOW = {"channel": "channel", "pipe": "pipe", "open_channel": "open channel", "couette": "plane Couette"}


def _rows():
    R = []
    for n in PAR:
        g = n.rstrip("0123456789")
        R.append(Row(f"par:{n}", _FLOW[g], _FLOW[g], f"Re_tau {n[len(g):]}", "drag error %", -TOL_DNS, TOL_DNS,
                     "DNS", _SRC_PAR[g]))
    for c, (_, _, rf, rm, _) in KKH.items():
        R.append(Row(f"kkh:{c}:fixed", "Couette-Poiseuille, fixed wall", "Couette-Poiseuille (KKH)", c,
                     "Re_tau error % (fixed wall)", -TOL_DNS, TOL_DNS, f"Re_tau {rf}", "DNS: Kuroda, Kasagi & Hirata"))
        R.append(Row(f"kkh:{c}:moving", "Couette-Poiseuille, moving wall", "Couette-Poiseuille (KKH)", c,
                     "Re_tau error % (moving wall)", -TOL_DNS, TOL_DNS, f"Re_tau {rm}", "DNS: Kuroda, Kasagi & Hirata"))
    for t in ZPG_RT:
        R.append(Row(f"zpg:{t}", "ZPG boundary layer", "ZPG boundary layer (marched from Re_theta 677)", f"Re_theta {t}",
                     "C_f error %", -TOL_DNS, TOL_DNS, "DNS", "DNS: Schlatter & Orlu"))
    for c in APG:
        for x in APG_X:
            R.append(Row(f"apg:{c}:{x}", "APG boundary layers, x = 600" if x == 600 else "APG boundary layers, x 1500-2300",
                         "APG boundary layer (marched from x = 347)", f"{c} x = {x}", "C_f error %", -TOL_LES, TOL_LES,
                         "LES", "LES: Bobke et al. (2017)"))
    fs = "measured; Results 18, 36, 41"
    R += [Row("S:plane_jet", "plane jet", "plane jet", "self-similar", "spreading rate S", 0.100, 0.110, "0.100-0.110", fs),
          Row("S:round_jet", "round jet", "round jet", "self-similar", "spreading rate S", 0.086, 0.102, "0.086-0.102", fs),
          Row("S:plane_wake", "plane wake", "plane wake", "self-similar", "spreading rate S", 0.060, 0.105, "0.060-0.105",
              "DNS: Moser, Rogers & Ewing; experiments (Result 55)"),
          Row("S:wake_march", "plane wake, marched", "plane wake", "marched in physical coordinates, y_1/2 15-30",
              "spreading rate S", 0.060, 0.105, "0.060-0.105", "DNS: Moser, Rogers & Ewing; experiments (Result 55)")]
    for r in MIX_R:
        R.append(Row(f"S:mix{r:g}", f"mixing layer r = {r:g}", "mixing layer", f"r = {r:g} (marched)",
                     "spreading rate S", 0.060, 0.110, "0.06-0.11", fs))
    R += [Row("S:wall_jet", "wall jet S", "wall jet", "marched", "spreading rate S", 0.073, 0.081, "0.073-0.081", fs),
          Row("ym:wall_jet", "wall jet y_m/y_1/2", "wall jet", "marched", "y_m/y_1/2", 0.13, 0.17, "0.13-0.17", fs),
          Row("ratio:wake_jet", "wake / plane jet", "ratio", "self-similar", "S_wake / S_plane jet", 0.55, 1.05, "0.55-1.05",
              "Result 55"),
          Row("ratio:round_plane", "round / plane jet", "ratio", "self-similar", "S_round / S_plane", 0.82, 1.0, "0.82-1.0",
              "measured; Result 18")]
    return R


ROWS = _rows()
ROW = {r.key: r for r in ROWS}

# ------------------------------------------------------------------------------------------------
# models and modes
# ------------------------------------------------------------------------------------------------
_SIM_CARRIED = dict(inner=2, relax=0.2, iters=4000)            # Result 53, amendment 1
MODELS = {
    "principle": dict(path="sigma", closure="principle"),
    "r50": dict(path="sigma", closure="sigma", C=0.1),
    "r52": dict(path="r52", beta=0.3906038890506286),            # (c - 1) / <v_E/u_m> on the principle's ZPG march
    "r53": dict(path="sigma", closure="carried", C=0.1, alpha=0.296337, sim=_SIM_CARRIED),
    "r54": dict(path="sigma", closure="carried", C=0.1, alpha=0.286551, engulf=True, sim=_SIM_CARRIED),
    "r56": dict(path="sigma", closure="region", lam=0.106186,
                sim=dict(iters=400, L={"plane_jet": 8.0, "round_jet": 20.0, "plane_wake": 8.0})),
    "komega": dict(path="komega"),
    "r60": dict(path="r52", beta=0.6034782999934706, r60=True),   # Result 60: R52 + stress-weighted r dr W, forcing-set min(tau,1)^p
    # Result 61: R52 + axis factor at the production site (R60 D2) + geometric W (R60 D3) + forcing-set min(tau,1)^p
    "r61": dict(path="r52", beta=0.3906038890506286, r60=True, geometric=True, axis="production"),
    # Result 63: Result 61 with a uniform eddy viscosity (region mean of the local l sqrt|tau|) in front-owned regions
    "r63": dict(path="r52", beta=0.3906038890506286, r60=True, geometric=True, axis="production", nut="region"),
}
LABEL = {"principle": "Principle", "r50": "Result 50", "r52": "Result 52", "r53": "Result 53", "r54": "Result 54", "r56": "Result 56",
         "komega": "k-w 2006", "r60": "Result 60", "r61": "Result 61", "r63": "Result 63"}

FULL = dict(par=PAR, kkh=tuple(KKH), kkh_n=1201, zpg_dx=0.02, zpg_end=4100, apg=APG, apg_dx=0.02, apg_x=APG_X,
            sim=("plane_jet", "round_jet", "plane_wake"), sim_n=1001, wake_march=True, mix=MIX_R, mix_n=801,
            mix_dx=0.01, wj_dx=0.005, wj_x=6e5, r52_ml_n=1201)
FAST = dict(par=("channel550", "pipe1132", "open_channel994", "couette509"), kkh=("CP1",), kkh_n=401, zpg_dx=0.04,
            zpg_end=2100, apg=("b1n",), apg_dx=0.04, apg_x=(600, 1500), sim=("plane_jet", "round_jet", "plane_wake"), sim_n=401,
            sim_iters=600, wake_march=False, mix=(0.6,), mix_n=401, mix_dx=0.02, wj_dx=0.01, wj_x=3e5, r52_ml_n=1201, r52_sim_iters=120)
# Grid-converged mixing layers (opt-in; the published table keeps FULL): each mixing-layer row is solved at the two
# grids of mix_conv and Richardson-extrapolated with order mix_conv_p (1: the pseudo-time layer's first-order upwind
# convection; Result 60/61's n 1201 ... 19201 sequence halves its differences per doubling).  Path 'r52' refines
# unify.mixing_layer's n; the marched paths refine mix_n at the same dx_frac.
MIX_CONV = dict(mix_conv=(2401, 4801), mix_conv_p=1)
MODES = {"full": FULL, "fast": FAST, "full_mlconv": dict(FULL, **MIX_CONV)}


def resolve(model):
    if callable(model):
        return model
    if isinstance(model, str):
        return dict(MODELS[model])
    m = dict(model)
    m.setdefault("path", "sigma")
    return m


# ------------------------------------------------------------------------------------------------
# inflow conditions (shared by every model of a path)
# ------------------------------------------------------------------------------------------------
def _mixing_length(U, uv, yy):
    S = np.gradient(U, yy)
    up = np.maximum(-uv, 0.0)
    return np.where((up > 0) & (S > 1e-12), np.sqrt(up) / np.maximum(S, 1e-12), 0.0), up


def _zpg_inflow():
    """Schlatter-Orlu Re_theta 677: u, sigma = -uv, l = DNS mixing length, nu_t (cut beyond 1.3 delta99)."""
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    lm, up = _mixing_length(p0.U, p0.uv, p0.yp)
    s0 = np.interp(yp, p0.yp, up, right=0) * ut**2
    l0 = np.interp(yp, p0.yp, lm, right=0) / ut
    cut = y > 1.3 * p0.Re_tau / ut
    s0[cut] = 0.0; l0[cut] = 0.0
    nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
    nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
    return B, y, u0, s0, l0, nut0


def _apg_inflow(case):
    d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - 347.0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    Ue = d["Ue"]
    ue = lambda xs, x=x, x0=x0, nu=nu, Ue=Ue: float(np.interp(x0 + xs * nu, x, Ue))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    lm, up = _mixing_length(Ud, uvd, yd)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    sa = np.interp(ya, yd, up, right=0.0); la = np.interp(ya, yd, lm, right=0.0)
    cut = ya > 1.3 * d["delta99"][i0] / nu
    sa[cut] = 0.0; la[cut] = 0.0
    S = np.gradient(Ud, yd); nutd = np.where(S > 1e-9, -uvd / np.maximum(S, 1e-9), 0.0)
    nutd[yd > 1.3 * d["delta99"][i0] / nu] = 0.0
    nut0 = np.interp(ya, yd, np.maximum(nutd, 0.0), right=0.0)
    return d, nu, x, x0, ue, ya, ua, sa, la, nut0


def _parallel_profile(name):
    if name == "channel186":
        return [q for q in load_all(channel_re_from_grid=True) if q.geometry == "channel" and q.Re_tau < 200][0]
    return {q.name: q for q in load_all()}[name]


# ------------------------------------------------------------------------------------------------
# jobs.  Each returns a JSON-able dict:
#   parallel -> {err}            kkh  -> {Rf, Rm, y0}          zpg -> {err: [per ZPG_RT station]}
#   apg      -> {err: [per x]}   sim  -> {S, conv}             wakemarch -> {S}
#   mix      -> {S}              walljet -> {S, ym}
# ------------------------------------------------------------------------------------------------
def _sig_kw(m):
    return {k: v for k, v in m.items() if k not in ("path", "sim", "beta", "inflow")}


def _inflow_kw(m, s0, l0):
    """Boundary-layer inflow of the transported fields: sigma = -uv (and l = DNS mixing length for 'carried').
    Default: on for closures that transport sigma ('sigma', 'carried'); a model may set inflow=True/False."""
    cl = m.get("closure", "sigma")
    if not m.get("inflow", cl in ("sigma", "carried")):
        return {}
    return dict(sig0=s0, l0=l0 if cl == "carried" else None)


def _ent_kw(m):
    """path 'r52': Result 52's entrainment edge (r52_beta), or Result 60's (r60_beta) when m['r60']."""
    if m.get("r60"):
        return dict(r60_beta=m["beta"], r60_geometric=bool(m.get("geometric")))
    return dict(r52_beta=m["beta"])


def _sim_out(r):
    """S, stop-test flag and, when the stop test was not met, the min/max of the last iterates of S."""
    out = dict(S=float(r["S"]), conv=bool(r["converged"]))
    last = np.asarray(r.get("S_last", []), dtype=float)
    if not out["conv"] and last.size:
        out.update(S_min=float(last.min()), S_max=float(last.max()), n_last=int(last.size))
    return out


def _job(m, kind, case, cfg):
    if callable(m):
        return m(kind, case, cfg)
    path = m["path"]
    if kind == "parallel":
        p = _parallel_profile(case)
        g = "channel" if p.geometry == "open_channel" else p.geometry
        if path == "komega":
            return dict(err=rans1d.compare(p, komega.solve(p.geometry, p.Re_tau, model="2006"))["Cf_err"])
        if path == "r52":
            cp = unify.closure_parallel_r60 if m.get("r60") else unify.closure_parallel
            return dict(err=rans1d.compare(p, rans1d.solve(cp({"q": 0.3524}), g, p.Re_tau))["Cf_err"])
        yp = rans1d.grid(p.Re_tau); eta = yp / p.Re_tau
        tau = np.ones_like(eta) if g == "couette" else 1 - eta
        r = (p.Re_tau - yp) if g == "pipe" else None
        s = SG.parallel(yp, tau, 1.0, "symmetry", r, **_sig_kw(m))
        sol = dict(yp=yp, U=s["U"], Ub=bulk_velocity(g, yp, s["U"], p.Re_tau), Uc=s["U"][-1])
        return dict(err=rans1d.compare(p, sol)["Cf_err"])
    if kind == "kkh":
        Re, a, _, _, _ = KKH[case]
        s = np.linspace(0, 1, cfg["kkh_n"]); y = 1 - np.cos(np.pi * s)

        def top(tf):
            tau = tf - a * y
            if path == "komega":
                return SG.parallel_komega(y, tau, 1.0 / Re, "wall", iters=40000, tol=1e-9)["U"][-1] - 1.0
            kw = dict(closure="principle") if path == "r52" else _sig_kw(m)   # R52 = principle without a TNTI
            return SG.parallel(y, tau, 1.0 / Re, "wall", None, **kw)["U"][-1] - 1.0
        tf = brentq(top, a * 1.001, 0.05, xtol=1e-9)
        return dict(Rf=float(np.sqrt(tf) * Re), Rm=float(np.sqrt(abs(tf - 2 * a)) * Re), y0=float(tf / a))
    if kind == "zpg":
        B, y, u0, s0, l0, nut0 = _zpg_inflow()
        st = [q for q in B[1:] if q.meta["Re_theta"] < cfg["zpg_end"]]
        if path == "r52":
            C = SG.CONST
            kw = dict(cap=C["c"], kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5)
            r = bl.march(u0, nut0, y, cfg["zpg_end"], closure="stress_length", closure_kw=kw, dx_frac=cfg["zpg_dx"],
                         **_ent_kw(m))
            Rt, cf = r["Re_theta"], r["cf"]
        else:
            cl = "komega" if path == "komega" else None
            kw = dict(closure="komega") if cl else dict(_sig_kw(m), **_inflow_kw(m, s0, l0))
            h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=cfg["zpg_dx"],
                            stop=lambda r: r is not None and r["theta"] > cfg["zpg_end"], **kw)
            Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
        return dict(Re_theta=[q.meta["Re_theta"] for q in st],
                    err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in st])
    if kind == "apg":
        d, nu, x, x0, ue, ya, ua, sa, la, nut0 = _apg_inflow(case)
        X1 = max(cfg["apg_x"])
        if path == "r52":
            C = SG.CONST
            kw = dict(cap=C["c"], kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5)
            r = bl.march(ua, nut0, ya, None, closure="stress_length", closure_kw=kw, ue=ue, x_end=(X1 - x0) / nu,
                         dx_frac=cfg["apg_dx"], track_entrainment=True, **_ent_kw(m))
            xm = x0 + r["x"] * nu; cf = r["cf"]
        else:
            kw = dict(closure="komega") if path == "komega" else dict(_sig_kw(m), **_inflow_kw(m, sa, la))
            h, _ = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, dx_frac=cfg["apg_dx"], **kw)
            xm = x0 + np.array([r["x"] for r in h]) * nu
            cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
        return dict(x=list(cfg["apg_x"]),
                    err=[float(np.interp(xx, xm, cf) / np.interp(xx, x, d["Cf"]) - 1) for xx in cfg["apg_x"]])
    if kind == "sim":
        if path == "r52":
            r = unify.symmetric(case, m["beta"], tau_ref="work", relax=(0.5 if case == "plane_jet" else 0.2),
                                iters=cfg.get("r52_sim_iters", 900), r60=bool(m.get("r60")),
                                W_measure=("geometric" if m.get("geometric") else "stress"), axis=m.get("axis", "owner"),
                                nut=m.get("nut", "local"))
            return _sim_out(r)
        if path == "komega":
            kw = dict(closure="komega", iters=cfg.get("sim_iters", 3000))
        else:
            kw = dict(_sig_kw(m), iters=cfg.get("sim_iters", 1500))
            kw.update({k: (v[case] if isinstance(v, dict) else v) for k, v in m.get("sim", {}).items()})
            if "sim_iters" in cfg:
                kw["iters"] = cfg["sim_iters"]
        r = SG.similarity(case, n=cfg["sim_n"], **kw)
        return _sim_out(r)
    if kind == "wakemarch":
        if path == "r52":
            return None                                          # no physical-coordinate march on this path
        yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
        y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
        kw = dict(closure="komega") if path == "komega" else _sig_kw(m)
        h, _ = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, dx_frac=0.01, umin_rel=1e-2,
                        stop=lambda r: r is not None and r["yh"] > 30, **kw)
        x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
        Sloc = np.gradient(yh, x) / U0; k = (yh >= 15) & (yh <= 30)
        return dict(S=float(np.mean(Sloc[k])))
    if kind in ("mix", "mixn"):
        r, n = (case, None) if kind == "mix" else case          # 'mixn': one grid of the mix_conv pair
        if path == "r52":
            q = unify.mixing_layer(m["beta"], r, tau_ref="work", n=n or cfg["r52_ml_n"],
                                   r60=bool(m.get("r60")) and not m.get("geometric"),   # geometric W: Result 52's layer
                                   nut=m.get("nut", "local"))
            out = _sim_out(q)
            return out if kind == "mix" else dict(out, n=n, p=cfg.get("mix_conv_p", 1))
        y = np.linspace(-1, 1, n or cfg["mix_n"]) * 0.6; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
        kw = dict(closure="komega") if path == "komega" else _sig_kw(m)
        h, _ = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, dx_frac=cfg["mix_dx"], remesh=True, umin_rel=1e-2,
                        stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659, **kw)
        x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
        k = (dd >= 0.5 * dd[-1]) & (dd <= dd[-1])
        out = dict(S=float(0.5 * (1 + r) / (1 - r) * np.polyfit(x[k], dd[k], 1)[0]))
        return out if kind == "mix" else dict(out, n=n, p=cfg.get("mix_conv_p", 1))
    if kind == "walljet":
        if path == "r52":
            y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
            u0 = np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.exp(-np.log(2) * ((y - 800.0) / (5e3 - 800.0)) ** 2))
            h, _ = walljet.march(y, u0, cfg["wj_x"], dx_frac=cfg["wj_dx"], nrec=80, r52_beta=m["beta"], ufloor=1e-2,
                                 r60=bool(m.get("r60")), r60_geometric=bool(m.get("geometric")),
                                 nut_region=m.get("nut") == "region")
            x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
            M = np.array([b["M"] for b in h]); ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))
            if not ok:
                return dict(S=float("nan"), ym=float("nan"))
            return dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]))
        y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
        xi = (y - 800.0) / (5e3 - 800.0)
        u0 = np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
        kw = dict(closure="komega") if path == "komega" else _sig_kw(m)
        h, _ = SG.march(y, u0, cfg["wj_x"], "wall", 0.0, dx_frac=cfg["wj_dx"], umin_rel=1e-2, **kw)
        x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); k = x > x[-1] / 2
        return dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]))
    raise ValueError(kind)


def jobs(cfg):
    J = [("parallel", n) for n in cfg["par"]] + [("kkh", c) for c in cfg["kkh"]]
    J += [("zpg", None)] if cfg.get("zpg", True) else []
    J += [("apg", c) for c in cfg["apg"]] + [("sim", k) for k in cfg["sim"]]
    J += [("wakemarch", None)] if cfg["wake_march"] else []
    if cfg.get("mix_conv"):
        J += [("mixn", (r, n)) for n in sorted(cfg["mix_conv"], reverse=True) for r in cfg["mix"]]
    else:
        J += [("mix", r) for r in cfg["mix"]]
    J += [("walljet", None)] if cfg.get("walljet", True) else []
    # longest first, so a pool keeps busy
    order = {"mixn": -1, "kkh": 0, "sim": 1, "apg": 2, "wakemarch": 3, "mix": 4, "zpg": 5, "walljet": 6, "parallel": 7}
    return sorted(J, key=lambda j: order[j[0]])


def _call(m, kind, case, cfg):
    t = time.time()
    try:
        r = _job(m, kind, case, cfg)
    except Exception as e:                                       # report, do not hide
        r = dict(error=repr(e)[:200])
    if r is not None:
        r["_sec"] = round(time.time() - t, 1)
    return (kind, case), r


def _key(m, kind, case, cfg):
    import json
    spec = getattr(m, "__name__", "callable") if callable(m) else m
    return json.dumps([spec, kind, case, cfg], sort_keys=True, default=str)


# ------------------------------------------------------------------------------------------------
# row cache (opt-in): reuse a job's result when the code it runs and the options acting on it are unchanged
# ------------------------------------------------------------------------------------------------
ROW_CACHE = ROOT / "validation" / "scorecard_rows.cache.json"          # gitignored (*.cache.json)
_PKG = Path(__file__).resolve().parent
# solver modules each job calls, per code path (their turbmom imports are followed transitively)
_ROOTS = {
    "r52": dict(parallel=("rans1d", "unify", "data"), kkh=("sigma",), zpg=("bl", "sigma", "data"), apg=("bl", "sigma"),
                sim=("unify",), mix=("unify",), mixn=("unify",), walljet=("walljet",), wakemarch=()),
    "sigma": dict(parallel=("sigma", "rans1d", "data"), kkh=("sigma",), zpg=("sigma", "bl", "data"), apg=("sigma", "bl"),
                  sim=("sigma",), mix=("sigma",), mixn=("sigma",), walljet=("sigma",), wakemarch=("sigma",)),
    "komega": dict(parallel=("komega", "rans1d", "data"), kkh=("sigma",), zpg=("sigma", "bl", "data"), apg=("sigma", "bl"),
                   sim=("sigma",), mix=("sigma",), mixn=("sigma",), walljet=("sigma",), wakemarch=("sigma",)),
}
# data each job reads (files hashed)
_DATA = dict(parallel=("channel_dns", "pipe_dns", "open_channel_dns", "couette_dns"), zpg=("bl_dns",), apg=("apg_bl_dns",))
# harness functions whose source is part of every job's code
_HARNESS = ("_mixing_length", "_zpg_inflow", "_apg_inflow", "_parallel_profile", "_sig_kw", "_inflow_kw", "_ent_kw",
            "_sim_out", "_job")
# cfg entries each job reads (other cfg entries, e.g. the case lists, do not change its result)
_CFG_KEYS = dict(parallel=(), kkh=("kkh_n",), zpg=("zpg_dx", "zpg_end"), apg=("apg_dx", "apg_x"),
                 sim=("sim_n", "sim_iters", "r52_sim_iters"), wakemarch=(), mix=("mix_n", "mix_dx", "r52_ml_n"),
                 mixn=("mix_dx", "mix_conv_p"), walljet=("wj_dx", "wj_x"))
_HASHES = {}


def _hash_file(p):
    import hashlib
    st = p.stat()
    k = (str(p), st.st_mtime_ns, st.st_size)
    if k not in _HASHES:
        _HASHES[k] = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    return _HASHES[k]


def _module_closure(roots):
    """turbmom modules imported by roots, transitively (from . import x / from .x import y / turbmom.x)."""
    import ast
    seen, todo = set(), list(roots)
    while todo:
        name = todo.pop()
        if name in seen or not (_PKG / f"{name}.py").exists():
            continue
        seen.add(name)
        for node in ast.walk(ast.parse((_PKG / f"{name}.py").read_text())):
            if isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                if node.level == 1 and mod:
                    todo.append(mod.split(".")[0])
                elif node.level == 1:
                    todo += [a.name for a in node.names]
                elif mod.startswith("turbmom."):
                    todo.append(mod.split(".")[1])
            elif isinstance(node, ast.Import):
                todo += [a.name.split(".")[1] for a in node.names if a.name.startswith("turbmom.")]
    return sorted(seen)


def relevant_options(m, kind, case):
    """The model options that act on one job (None: not cacheable, e.g. a callable model).  Path 'r52': parallel
    rows see only r60 (which closure), KKH none (the principle, by the stated identity), the axis option only the
    axisymmetric similarity flows (it acts through q, which is 0 in planar flows), the mixing layer r60 only
    without geometric W, nut (Result 63) only the similarity, mixing-layer and wall-jet rows.  Unknown options on
    path 'r52' do not enter the key: add them here when adding them to _job.  Path 'sigma': every option (the 'sim' dict only on similarity rows, the entry of its
    flow).  Path 'komega': none."""
    if callable(m):
        return None
    path = m["path"]
    if path == "komega":
        return dict(path=path)
    if path == "r52":
        if kind == "parallel":
            return dict(path=path, r60=bool(m.get("r60")))
        if kind == "kkh":
            return dict(path=path)
        if kind == "wakemarch":
            return dict(path=path)
        nut = {"nut": m["nut"]} if m.get("nut", "local") != "local" and kind in ("sim", "mix", "mixn", "walljet") else {}
        if kind in ("mix", "mixn"):
            return dict(path=path, beta=m["beta"], r60=bool(m.get("r60")) and not m.get("geometric"), **nut)
        o = dict(path=path, beta=m["beta"], r60=bool(m.get("r60")), geometric=bool(m.get("geometric")), **nut)
        if kind == "sim" and case in unify.AXI:
            o["axis"] = m.get("axis", "owner")
        return o
    o = {k: v for k, v in m.items() if k != "sim"}
    if kind == "sim":
        o["sim"] = {k: (v[case] if isinstance(v, dict) else v) for k, v in m.get("sim", {}).items()}
    return o


def code_fingerprint(path, kind, case=None):
    """Hash of everything a job's result depends on besides the options and cfg: the solver modules (transitive),
    the harness's job functions, the data it reads, and the numpy/scipy/python versions."""
    import hashlib, inspect, sys, scipy
    h = hashlib.sha256()
    for name in _module_closure(_ROOTS.get(path, _ROOTS["sigma"]).get(kind, ("sigma",))):
        h.update(f"{name}:{_hash_file(_PKG / f'{name}.py')};".encode())
    g = globals()
    for f in _HARNESS:
        h.update(inspect.getsource(g[f]).encode())
    if kind == "kkh":
        h.update(repr(KKH.get(case)).encode())
    for d in _DATA.get(kind, ()):
        for p in sorted((ROOT / "data" / d).rglob("*")):
            if p.is_file() and (kind != "apg" or case in p.name):
                h.update(f"{p.relative_to(ROOT)}:{_hash_file(p)};".encode())
    h.update(f"{np.__version__} {scipy.__version__} {sys.version_info[:2]}".encode())
    return h.hexdigest()[:20]


def row_key(m, kind, case, cfg):
    """Cache key of one job: (kind, case, the cfg entries it reads, the options acting on it, the code fingerprint)."""
    import json
    o = relevant_options(m, kind, case)
    if o is None:
        return None
    cf = {k: cfg.get(k) for k in _CFG_KEYS[kind]}
    return json.dumps([kind, case, cf, o, code_fingerprint(m["path"], kind, case)], sort_keys=True, default=str)


def _row_cache_path(row_cache):
    if os.environ.get("UNIFY_FRESH") == "1":                     # verify_logs and fresh runs bypass every cache
        return None
    if row_cache is None:
        row_cache = os.environ.get("TURBMOM_ROW_CACHE") == "1"
    if row_cache is True:
        return ROW_CACHE
    return Path(row_cache) if row_cache else None


def _load_rows(p):
    import json
    try:
        return json.loads(p.read_text()) if p and p.exists() else {}
    except (OSError, ValueError):
        return {}


def _save_rows(p, new):
    import json
    d = _load_rows(p); d.update(new)                             # merge: another run may have written meanwhile
    tmp = p.with_suffix(f".tmp{os.getpid()}")
    tmp.write_text(json.dumps(d)); tmp.replace(p)


LAST_RUN = {}                                                    # timing of the last run_many: jobs run/reused, seconds


def run_many(models, mode="fast", processes=None, cfg=None, cache=None, row_cache=None):
    """Raw job results {label: {(kind, case): dict}} for several models, all jobs in one pool.
    models: {label: model}.  cfg overrides entries of the mode's configuration.  cache: optional dict,
    read and updated in place (keyed by model spec, job and configuration).
    row_cache (opt-in; also TURBMOM_ROW_CACHE=1): True (validation/scorecard_rows.cache.json) or a path.  A job is
    reused when its kind, case, cfg, the options acting on it (relevant_options) and the code it runs
    (code_fingerprint: solver modules, harness job functions, data, library versions) are unchanged; so a new
    option that acts only on some rows re-runs only those.  UNIFY_FRESH=1 bypasses it (verify_logs sets it).
    Reused results carry '_cached': True and their original '_sec'."""
    t0 = time.time()
    c = dict(MODES[mode], **(cfg or {}))
    ms = {lab: resolve(mod) for lab, mod in models.items()}
    J = jobs(c)
    todo = [(lab, k, a) for k, a in J for lab in ms]          # job-major: long jobs of every model first
    cache = {} if cache is None else cache
    rp = _row_cache_path(row_cache)
    rows = _load_rows(rp) if rp else {}
    rk = {(lab, k, str(a)): row_key(ms[lab], k, a, c) for lab, k, a in todo} if rp else {}
    reused = 0; saved = 0.0
    for lab, k, a in todo:
        key = _key(ms[lab], k, a, c)
        q = rk.get((lab, k, str(a)))
        if key not in cache and q is not None and q in rows:
            r = rows[q]
            cache[key] = None if r is None else dict(r, _cached=True)
            reused += 1; saved += (r or {}).get("_sec", 0.0)
    run = [(lab, k, a) for lab, k, a in todo if _key(ms[lab], k, a, c) not in cache]
    processes = processes or min(4, os.cpu_count() or 1)
    if run:
        if processes == 1:
            out = [_call(ms[lab], k, a, c) for lab, k, a in run]
        else:
            with Pool(processes) as pl:
                out = pl.starmap(_call, [(ms[lab], k, a, c) for lab, k, a in run])
        new = {}
        for (lab, k, a), (_, r) in zip(run, out):
            cache[_key(ms[lab], k, a, c)] = r
            q = rk.get((lab, k, str(a)))
            if q is not None and not (r and "error" in r):           # errors are not cached
                new[q] = r
        if rp and new:
            _save_rows(rp, new)
    R = {lab: {} for lab in ms}
    for lab, k, a in todo:
        R[lab][(k, a)] = cache[_key(ms[lab], k, a, c)]
    LAST_RUN.clear()
    LAST_RUN.update(jobs=len(todo), run=len(run), reused=reused, saved_sec=round(saved, 1), wall_sec=round(time.time() - t0, 1),
                    row_cache=str(rp) if rp else None)
    return R, c


def run_jobs(model, mode="fast", processes=None, cfg=None, row_cache=None):
    """Raw job results {(kind, case): dict} for one model."""
    R, c = run_many({"m": model}, mode, processes, cfg, row_cache=row_cache)
    return R["m"], c


# ------------------------------------------------------------------------------------------------
# scoring
# ------------------------------------------------------------------------------------------------
def values(raw):
    """Map raw job results onto ROWS: {row key: (value, note)}; rows not run are absent."""
    V = {}; mixn = {}
    def put(key, v, note=""):
        if v is not None and np.isfinite(v):
            V[key] = (float(v), note)
        else:
            V[key] = (float("nan"), note or "no value")
    for (kind, case), r in raw.items():
        if r is None:
            continue
        if "error" in r:
            for row in ROWS:
                if _row_of(row.key, kind, case):
                    V[row.key] = (float("nan"), "ERROR " + r["error"][:60])
            continue
        if kind == "parallel":
            put(f"par:{case}", 100 * r["err"])
        elif kind == "kkh":
            _, _, rf, rm, _ = KKH[case]
            put(f"kkh:{case}:fixed", 100 * (r["Rf"] / rf - 1)); put(f"kkh:{case}:moving", 100 * (r["Rm"] / rm - 1))
        elif kind == "zpg":
            for t, e in zip(r["Re_theta"], r["err"]):
                put(f"zpg:{int(round(t))}", 100 * e)
        elif kind == "apg":
            for x, e in zip(r["x"], r["err"]):
                put(f"apg:{case}:{x}", 100 * e)
        elif kind == "sim":
            put(f"S:{case}", r["S"], "" if r.get("conv", True) else "stop test not met")
        elif kind == "wakemarch":
            put("S:wake_march", r["S"])
        elif kind == "mix":
            put(f"S:mix{case:g}", r["S"], "" if r.get("conv", True) else "stop test not met")
        elif kind == "mixn":
            mixn.setdefault(case[0], []).append(r)
        elif kind == "walljet":
            put("S:wall_jet", r["S"]); put("ym:wall_jet", r["ym"])
    for rr, qs in mixn.items():                                 # mix_conv: Richardson on the two finest grids
        x = richardson(qs)
        put(f"S:mix{rr:g}", x["S"], "" if x["conv"] else "stop test not met")
    for key, a, b in (("ratio:wake_jet", "S:plane_wake", "S:plane_jet"), ("ratio:round_plane", "S:round_jet", "S:plane_jet")):
        if a in V and b in V:
            V[key] = (V[a][0] / V[b][0], "; ".join(n for n in (V[a][1], V[b][1]) if n))
    return V


def richardson(qs):
    """Combine 'mixn' results (one per grid) of one mixing layer: S_inf = S_f + (S_f - S_c)/(2^p - 1) on the two
    finest grids (n doubling).  Returns dict(S, S_grids {n: S}, spread S_f/S_c - 1, conv: every grid met its test)."""
    qs = sorted((q for q in qs if q and "S" in q), key=lambda q: q["n"])
    G = {q["n"]: q["S"] for q in qs}
    conv = all(q.get("conv", True) for q in qs)
    if len(qs) < 2:
        return dict(S=qs[-1]["S"] if qs else float("nan"), S_grids=G, spread=float("nan"), conv=conv)
    c, f = qs[-2], qs[-1]
    ratio = (f["n"] - 1) / (c["n"] - 1)                       # grid-spacing ratio (eta in [-L, L], n points)
    S = f["S"] + (f["S"] - c["S"]) / (ratio ** f.get("p", 1) - 1)
    return dict(S=float(S), S_grids=G, spread=float(f["S"] / c["S"] - 1), conv=conv)


def unconverged(res):
    """Lines naming every similarity / pseudo-time solve whose stop test was not met, with the min/max of its last
    iterates of S.  res: a score() output (or {label: score() output})."""
    if "raw" in res:
        res = {"": res}
    L = []
    for lab, r in res.items():
        for k, q in r["raw"].items():
            if q and q.get("conv") is False:
                b = (f"last {q['n_last']} iterates S {q['S_min']:.5f} to {q['S_max']:.5f} "
                     f"(spread {100 * (q['S_max'] / q['S_min'] - 1):.2f}%)") if "S_min" in q else "no iterate history"
                L.append(f"{lab + ' ' if lab else ''}{k}: stop test not met; S {q['S']:.5f}; {b}")
    return L


def _row_of(key, kind, case):
    pre = {"parallel": f"par:{case}", "kkh": f"kkh:{case}:", "zpg": "zpg:", "apg": f"apg:{case}:", "sim": f"S:{case}",
           "wakemarch": "S:wake_march", "mix": f"S:mix{case:g}" if isinstance(case, float) else "S:mix",
           "mixn": f"S:mix{case[0]:g}" if isinstance(case, (tuple, list)) else "S:mix",
           "walljet": "S:wall_jet"}[kind]
    return key.startswith(pre) or (kind == "walljet" and key == "ym:wall_jet")


def table(V):
    """List of dicts, one per row in ROWS order (rows not run have value None, passed None)."""
    T = []
    for row in ROWS:
        if row.key not in V:
            T.append(dict(row=row, value=None, passed=None, note="not run"))
            continue
        v, note = V[row.key]
        T.append(dict(row=row, value=v, passed=bool(np.isfinite(v) and row.lo <= v <= row.hi), note=note))
    return T


def summary(T):
    """Per group: (min, max, n passed, n scored)."""
    S = {}
    for t in T:
        if t["value"] is None:
            continue
        g = S.setdefault(t["row"].group, dict(vals=[], passed=0, n=0, notes=set()))
        g["vals"].append(t["value"]); g["n"] += 1; g["passed"] += bool(t["passed"])
        if t["note"]:
            g["notes"].add(t["note"])
    return S


def _result(model, mode, c, raw):
    V = values(raw)
    T = table(V)
    return dict(model=model if isinstance(model, (str, dict)) else getattr(model, "__name__", "callable"), mode=mode,
                cfg={k: list(v) if isinstance(v, tuple) else v for k, v in c.items()},
                raw={f"{k}|{a}": r for (k, a), r in raw.items()}, values=V, table=T, summary=summary(T),
                passed=sum(bool(t["passed"]) for t in T), scored=sum(t["value"] is not None for t in T))


def score(model, mode="fast", processes=None, cfg=None, row_cache=None):
    """Run every job of the mode for one model.  Returns dict(model, mode, cfg, raw, values, table, summary,
    passed, scored); values is {row key: (value, note)}, table one dict per row of ROWS (value None if the row
    was not run), 'raw' is keyed 'kind|case'."""
    raw, c = run_jobs(model, mode, processes, cfg, row_cache)
    return _result(model, mode, c, raw)


def score_many(models, mode="fast", processes=None, cfg=None, cache=None, row_cache=None):
    """score() for {label: model}, all jobs in one pool.  Returns {label: score() output}.
    row_cache: see run_many (opt-in reuse of unchanged rows)."""
    R, c = run_many(models, mode, processes, cfg, cache, row_cache)
    return {lab: _result(models[lab], mode, c, R[lab]) for lab in models}


# ------------------------------------------------------------------------------------------------
# output
# ------------------------------------------------------------------------------------------------
def _fmt(row, v):
    if v is None or not np.isfinite(v):
        return "n/a"
    if row.quantity.endswith("%") or "error %" in row.quantity:
        return f"{v:+.1f}%"
    if row.key.startswith("ratio"):
        return f"{v:.2f}"
    if row.key.startswith("ym"):
        return f"{v:.3f}"
    return f"{v:.4f}"


GROUPS = []
for _r in ROWS:
    if _r.group not in GROUPS:
        GROUPS.append(_r.group)


def markdown(results, detail=False):
    """Markdown table: one line per group (or per row with detail=True), one column per model.
    results: {label: score() output}.  Cell: value or min to max, then passed/scored rows; * = a solver stop
    test was not met in the cell (see the notes)."""
    labs = list(results)
    first = {g: next(r for r in ROWS if r.group == g) for g in GROUPS}
    L = ["| Row | Quantity | Target | " + " | ".join(labs) + " |", "|---|---|---|" + "---|" * len(labs)]
    if detail:
        for row in ROWS:
            cells = []
            for lab in labs:
                t = next(t for t in results[lab]["table"] if t["row"].key == row.key)
                if t["value"] is None:
                    cells.append("–"); continue
                star = "*" if t["note"] else ""
                cells.append(f"{_fmt(row, t['value'])}{star} {'✓' if t['passed'] else '✗'}")
            tgt = row.target if row.target not in ("DNS", "LES") else f"{row.target} (±{row.hi:g}%)"
            L.append(f"| {row.flow}, {row.case} | {row.quantity} | {tgt} | " + " | ".join(cells) + " |")
    else:
        for g in GROUPS:
            row = first[g]
            cells = []
            for lab in labs:
                s = results[lab]["summary"].get(g)
                if not s:
                    cells.append("–"); continue
                v = [x for x in s["vals"] if np.isfinite(x)]
                star = "*" if any(n and not n.startswith("ERROR") for n in s["notes"]) else ""
                if not v:
                    val = "n/a"
                elif len(s["vals"]) == 1:
                    val = _fmt(row, v[0])
                else:
                    val = f"{_fmt(row, min(v))} to {_fmt(row, max(v))}"
                cells.append(f"{val}{star} ({s['passed']}/{s['n']})")
            tgt = row.target if row.target not in ("DNS", "LES") else f"{row.target} (±{row.hi:g}%)"
            L.append(f"| {g} | {row.quantity} | {tgt} | " + " | ".join(cells) + " |")
        L.append("| **rows passed** | | | " + " | ".join(f"**{results[l]['passed']}/{results[l]['scored']}**" for l in labs) + " |")
    return "\n".join(L)
