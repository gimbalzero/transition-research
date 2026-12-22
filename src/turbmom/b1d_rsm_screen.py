"""Screen S-RSM (reports/turbmom_ops/b1d/screen_rsm_plan.md): the points, the simulation values and the status rules.

Solves the published elliptic-blending model (b1d_rsm.py, constants unchanged) at the points the plan lists and nowhere
else. Definitions are written in reports/turbmom_ops/b1d/screen_rsm.md, committed before any of these points was solved.
"""
from pathlib import Path

import numpy as np

from . import b1d_rsm as m

DATA = Path(__file__).resolve().parents[2] / "data"
LIMIT = 0.005                    # grid pair and two starts: relative change of each wall's friction
MAXN = 3200


def numeric(path):
    rows = []
    for line in open(path):
        t = line.split()
        try:
            rows.append([float(v) for v in t])
        except ValueError:
            continue
    width = max(map(len, rows))
    return np.array([r for r in rows if len(r) == width])


# ----- simulation values and cases --------------------------------------------------------------------------------
def rotating_channel_points():
    tab = numeric(DATA / "rotating_channel_dns" / "brethouwer2017_table1.dat")
    tab = tab[tab[:, 0] == 20000]
    out = []
    for target in (0.15, 0.45, 0.9, 1.5):
        reb, ro, _, ru, rs = tab[np.argmin(np.abs(tab[:, 1] - target))]
        out.append(dict(name="Ro %g" % ro, Re_b=reb, Ro=ro, dns=dict(unstable=(ru / reb)**2, stable=(rs / reb)**2),
                        Retau=(ru, rs)))
    return out


def rotating_channel_case(p, weight=None):
    """U_b = 1, half gap 1: y in (0, 2); Omega > 0 makes the wall y = 0 the unstable one."""
    reb = p["Re_b"]
    ut = np.sqrt(0.5 * (p["dns"]["unstable"] + p["dns"]["stable"]))
    return m.Case("plane", 0.0, 2.0, "wall", "wall", nu=1.0 / reb, f=ut**2, omega=0.5 * p["Ro"], utau=ut, lref=1.0,
                  stretch=m.stretch_for(p["Retau"][0], 100), constraint=("area", 0, 1.0), drive="f")


def curved_points():
    out = []
    for tag, rc in (("40", 40.5), ("20", 20.0), ("10", 10.0), ("6", 6.0), ("3", 3.0)):
        a = np.loadtxt(DATA / "curved_channel_dns" / ("R%s_Re40000_stats_out.dat" % tag), comments=("#", "*"))
        out.append(dict(name="r_c/H %g" % rc, rc=rc, Re_b=40000.0,
                        dns=dict(convex=2 * abs(a[0, 9]) / 40000.0, concave=2 * abs(a[-1, 9]) / 40000.0), file=a))
    return out


def curved_case(p, weight="gap"):
    """H = 1 (the gap), U_b = 1: r in (r_c - 1/2, r_c + 1/2); the lower wall is the convex one."""
    reb, rc = p["Re_b"], p["rc"]
    lo, hi = rc - 0.5, rc + 0.5
    ut2 = 0.25 * (p["dns"]["convex"] + p["dns"]["concave"])            # mean of the two u_tau^2
    return m.Case("cyl", lo, hi, "wall", "wall", nu=1.0 / reb, K=(lo**2 + hi**2) * ut2 / (0.5 * (hi**2 - lo**2)),
                  utau=np.sqrt(ut2), lref=0.5, stretch=m.stretch_for(np.sqrt(ut2) * 0.5 * reb, 100),
                  constraint=(weight, 0, 1.0), drive="K")


def pipe_summary():
    rows = []
    for line in open(DATA / "rotating_pipe_dns" / "summary_all_cases.dat"):
        t = line.split()
        if t and t[0].isdigit() and abs(float(t[1]) - 1136.59) < 0.1:
            rows.append(t)
    return rows


def rotating_pipe_points():
    """The Re_tau0 1140 series, the run of each N that Table 1 of the paper uses (15R; N = 4 is the first such run)."""
    out, seen = [], set()
    for t in pipe_summary():
        n = float(t[2])
        if n in seen:
            continue
        seen.add(n)
        reb, retau, lam = float(t[8]), float(t[9]), float(t[11]) / 1000
        out.append(dict(name="N %g" % n, N=n, Re_b=reb, Re_tau=retau, lam_dns=lam,
                        lam0_table=float(t[16]) / 1000, dns=dict(wall=lam)))
    return out


def rotating_pipe_case(p, weight=None, frame="wall"):
    """R = 1, U_b = 1 (axial, area mean), Omega = N; frame rotating with the pipe."""
    n, reb = p["N"], p["Re_b"]
    ut = np.sqrt(p["lam_dns"] / 8)
    return m.Case("cyl", 0.0, 1.0, "axis", "wall", nu=2.0 / reb, f=2 * ut**2, omega=n, utau=ut, lref=1.0,
                  stretch=m.stretch_for(1136.59, 100), constraint=("area", 1, 1.0), drive="f")


def pipe_exponent_dns(n_rot):
    tag = {0.25: "0.25", 0.5: "0.5", 1.0: "1", 2.0: "2", 4.0: "4"}[n_rot]
    a = numeric(DATA / "rotating_pipe_dns" / ("stats_inn_Retau1140_N%s.dat" % tag))
    p = [q for q in rotating_pipe_points() if q["N"] == n_rot][0]
    r = 1 - a[:, 1] / p["Re_tau"]
    v = a[:, 2] + n_rot * p["Re_b"] / (2 * p["Re_tau"]) * r              # absolute azimuthal velocity, wall units
    return fit_exponent(r, v)


def fit_exponent(r, v):
    use = (r >= 0.3) & (r <= 0.7)
    if np.any(v[use] <= 0):
        return float("nan")
    return float(np.polyfit(np.log(r[use]), np.log(v[use]), 1)[0])


def couette_points():
    cf, ret = [], []
    for name in ("coue507.dat", "coue986.dat"):
        v = numeric(DATA / "couette_dns" / name)
        eta, up = v[:, 0], v[:, 2]
        uc = np.polyval(np.polyfit(eta[-4:], up[-4:], 1), 1.0)          # last four rows, extrapolated to y/h = 1
        cf.append(2 / uc**2)
        ret.append(v[-1, 1] / v[-1, 0])
    value = float(np.exp(np.interp(np.log(700.0), np.log(ret), np.log(cf))))
    return [dict(name="Re_tau 700", Re_tau=700.0, dns=dict(lower=value, upper=value), ends=list(zip(ret, cf)))]


def couette_case(p, weight=None):
    """Half gap 1, u_tau = 1: y in (0, 2), lower wall at rest, upper wall speed 2 u_c solved for."""
    ret = p["Re_tau"]
    return m.Case("plane", 0.0, 2.0, "wall", "wall", nu=1.0 / ret, Uhi=(40.0, 0.0), utau=1.0, lref=1.0,
                  stretch=m.stretch_for(ret, 100), constraint=("wall_lo", 0, 1.0), drive="Uhi")


# ----- solving ------------------------------------------------------------------------------------------------------
def friction(kind, s, q):
    """Friction by wall, in the simulation's definition."""
    tau = s.wall_stress(q)
    if kind == "couette":
        uc = 0.5 * s.case.Uhi[0]                                                     # half the wall-speed difference
        return dict(lower=2 * abs(tau[0][0]) / uc**2, upper=2 * abs(tau[1][0]) / uc**2)
    if kind == "rotch":
        return dict(unstable=abs(tau[0][0]), stable=abs(tau[1][0]))                  # u_tau^2 / U_b^2
    if kind == "curved":
        return dict(convex=2 * abs(tau[0][0]), concave=2 * abs(tau[1][0]))           # C_f
    return dict(wall=8 * abs(tau[1][1]))                                             # lambda


def one_solve(kind, case_of, p, n, factor, tol, weight):
    case = case_of(p, weight) if weight else case_of(p)
    s = m.Solver(case, n)
    q, info = s.solve(s.start(factor), tol=tol, max_iter=400)
    return dict(n=n, factor=factor, ok=info["converged"], iters=info["iters"], fr=friction(kind, s, q),
                nut=s.max_nut_ratio(q), s=s, q=q)


def same(a, b, limit=LIMIT):
    return all(abs(a["fr"][w] / b["fr"][w] - 1) < limit for w in a["fr"])


def run_point(kind, case_of, p, weight=None, log=print):
    """Grids 200, 400, ... until the friction of every wall changes by < 0.5% (first start), two starts, tight
    tolerance. Returns (status, finest solve of the first start, solves)."""
    solves = []

    def do(n, factor, tol=1e-9):
        r = one_solve(kind, case_of, p, n, factor, tol, weight)
        solves.append(r)
        log("    n %5d  start %4.0f  tol %.0e  %s  max nu_t/nu %8.2f  %s iters %d"
            % (n, factor, tol, "  ".join("%s %.6e" % (w, v) for w, v in r["fr"].items()), r["nut"],
               "converged" if r["ok"] else "NOT CONVERGED", r["iters"]))
        return r

    n = 200
    coarse, fine = do(n, 1.0), do(2 * n, 1.0)
    n = 2 * n
    while not (coarse["ok"] and fine["ok"] and same(fine, coarse)) and 2 * n <= MAXN:
        coarse, fine = fine, do(2 * n, 1.0)
        n = 2 * n
    two = do(n, 10.0)
    tight = do(n, 1.0, 1e-10)
    if not (fine["ok"] and two["ok"] and tight["ok"] and coarse["ok"]):
        status = "unconverged"
    elif not same(fine, coarse) or not same(tight, fine, LIMIT / 10):
        status = "unconverged"
    else:
        lam1, lam2 = fine["nut"] < 1, two["nut"] < 1
        if lam1 and lam2:
            status = "laminar"
        elif lam1 != lam2 or not same(two, fine):
            status = "not unique"
        else:
            status = "ok"
    return status, fine, two, solves
