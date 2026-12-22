"""Screen S-RSM (reports/turbmom_ops/b1d/screen_rsm_plan.md): the points, the simulation values and the status rules.

Solves the published elliptic-blending model (b1d_rsm.py, constants unchanged) at the points the plan lists and nowhere
else. Definitions are written in reports/turbmom_ops/b1d/screen_rsm.md, committed before any of these points was solved.
"""
from pathlib import Path

import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu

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
                  stretch=m.stretch_for(ret, 100), constraint=("wall_hi", 0, 1.0), drive="Uhi")


def published_rotating_case(p, weight=None):
    """Spanwise-rotating channel of Manceau (2015), figure 8: U_b = 1, half gap 1."""
    reb = p["Re_b"]
    ut = p["utau0"]
    return m.Case("plane", 0.0, 2.0, "wall", "wall", nu=1.0 / reb, f=ut**2, omega=0.5 * p["Ro"], utau=ut, lref=1.0,
                  stretch=m.stretch_for(ut * reb, 100), constraint=("area", 0, 1.0), drive="f")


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


CAPS = (3.0, 0.3)                # time-step caps of the march, tried in this order


def converge(s, q, tol=1e-9):
    """(q, converged): the damped march with each cap in turn, from the same field and driving value."""
    drive = s.get_drive() if s.case.constraint else None
    for cap in CAPS:
        if drive is not None:
            s.set_drive(drive)
        out, info = s.solve_march(q.copy(), cap=cap, tol=tol)
        if info["converged"]:
            return out, True
    return out, False


def ladder(kind, case_of, p, factor, weight=None):
    """Solves of one start: n = 200 from the starting field, each finer grid from the one before. Yields dicts."""
    n, prev = 200, None
    while True:
        case = case_of(p, weight) if weight else case_of(p)
        if prev is not None and case.constraint:
            setattr_drive = prev["s"].get_drive()
        s = m.Solver(case, n)
        if prev is None:
            q0 = s.start(factor)
        else:
            if case.constraint:
                s.set_drive(setattr_drive)
            q0 = np.stack([np.interp(s.yc, prev["s"].yc, prev["q"][:, j]) for j in range(m.NV)], axis=1)
        q, ok = converge(s, q0)
        prev = dict(n=n, factor=factor, ok=ok, s=s, q=q, case_of=case_of)
        if ok:
            prev.update(fr=friction(kind, s, q), nut=s.max_nut_ratio(q))
        yield prev
        n *= 2


def one_solve(kind, case_of, p, n, factor, tol, weight):
    """The first-start solve on n intervals (ladder up to n)."""
    for r in ladder(kind, case_of, p, factor, weight):
        if r["n"] >= n or not r["ok"]:
            return r


def same(a, b, limit=LIMIT):
    return all(abs(a["fr"][w] / b["fr"][w] - 1) < limit for w in a["fr"])


def show(r, tol="1e-09"):
    """One log line of a converged solve."""
    head = "    n %5d  start %4.0f  tol %s  " % (r["n"], r["factor"], tol)
    return head + "%s  max nu_t/nu %8.2f  converged" % ("  ".join("%s %.6e" % kv for kv in r["fr"].items()), r["nut"])


def run_point(kind, case_of, p, weight=None, log=print):
    """Grids 200, 400, ... until the friction of every wall changes by < 0.5% (first start); the second start taken
    through the same grids; tolerance ten times tighter on the finest. Returns (status, first, second).

    A start that fails on any grid of its ladder prints one line with no grid and no number: on which grid a solve that
    does not settle gives up depends on the machine (seen on the laminar-like pipe at N = 2)."""
    first = ladder(kind, case_of, p, 1.0, weight)
    def report(factor, seq):
        if seq and seq[-1]["ok"]:
            for r in seq:
                log(show(r))
        else:
            log("    start %4.0f  tol 1e-09  NOT CONVERGED (on the 200 or a finer grid)" % factor)

    coarse, fine = None, next(first)
    seq = [fine]
    while fine["ok"] and fine["n"] < MAXN and (coarse is None or not same(fine, coarse)):
        coarse, fine = fine, next(first)
        seq.append(fine)
    report(1.0, seq)
    target = fine["n"] if fine["ok"] else 400
    seq = []
    for two in ladder(kind, case_of, p, 10.0, weight):
        seq.append(two)
        if not two["ok"] or two["n"] >= target:
            break
    report(10.0, seq)
    if not (fine["ok"] and two["ok"]):
        return "unconverged", fine, two
    q, ok = converge(fine["s"], fine["q"], tol=1e-10)
    tight = dict(fine, q=q, ok=ok)
    if ok:
        tight.update(fr=friction(kind, fine["s"], q), nut=fine["s"].max_nut_ratio(q))
        log(show(tight, "1e-10"))
    else:
        log("    tol 1e-10  NOT CONVERGED")
    if not ok or coarse is None or not same(fine, coarse) or not same(tight, fine, LIMIT / 10):
        status = "unconverged"
    else:
        lam1, lam2 = fine["nut"] < 1, two["nut"] < 1
        if lam1 and lam2:
            status = "laminar"
        elif lam1 != lam2 or not same(two, fine):
            status = "not unique"
        else:
            status = "ok"
    return status, fine, two


def cell(r, wall, fmt="%12.6e"):
    """A friction value for a table; '-' when the solve did not converge."""
    return fmt % r["fr"][wall] if r["ok"] else "%12s" % "-"


# ----- branches: continuation and time marching ----------------------------------------------------------------------
ROT = [0.12, 0.14, 0.15, 0.151, 0.153, 0.156, 0.165, 0.18, 0.21, 0.25, 0.3, 0.45, 0.6, 0.75, 0.9, 1.05, 1.2, 1.35, 1.5]
PIPE = [1.0, 1.25, 1.5, 2.0, 4.0]
N_CELLS = 200


def unsteady(s, q, dt, steps):
    """Implicit Euler, one linearisation per step; returns the friction history and the last field."""
    c, n = s.case, s.n
    mass = np.ones((n, m.NV))
    mass[:, 9] = 0.0
    scale = s.scales(q)
    hist = []
    for _ in range(steps):
        r = s.residual(q)
        lu = splu((diags((mass / dt).ravel()) - s.jacobian(q, r, scale)).tocsc())
        dq = lu.solve(r.ravel()).reshape(n, m.NV)
        value, grad, direct = s.measure(q)
        x2 = lu.solve(s.drive_column(q, r).ravel()).reshape(n, m.NV)
        dc = (c.constraint[2] - value - np.sum(grad * dq)) / (np.sum(grad * x2) + direct)
        new = q + dq + x2 * dc
        s.set_drive(s.get_drive() + dc)
        for j in (2, 3, 4, 8):
            new[:, j] = np.maximum(new[:, j], 0.5 * q[:, j])
        new[:, 9] = np.clip(new[:, 9], 0.0, 1.0)
        q = new
        hist.append(s.wall_stress(q))
    return hist, q


def branches(kind, values, case_at, walls, steps=600, down=True, log=print):
    """walls(wall_stress) -> dict of friction by wall."""
    state = {}
    q = drive = None
    for direction, seq in (("up", values), ("down", values[::-1]))[:2 if down else 1]:
        log("\n%s, %s" % (kind, direction))
        for v in seq:
            s = m.Solver(case_at(v), N_CELLS)
            if q is None:
                for r in ladder(*first(kind, v), 1.0):
                    break
                assert r["ok"]
                s, q_new, ok = r["s"], r["q"], True
            else:
                s.set_drive(drive)
                q_new, ok = converge(s, q)
            dies = "  %7.3f  turbulence dies (largest nu_t/nu below 1): the laminar solution" % v
            if ok and s.max_nut_ratio(q_new) < 1:
                log(dies)                              # the next value starts from the last turbulent solution
                continue
            if ok:
                q, drive = q_new, s.get_drive()
                fr = walls(s.wall_stress(q))
                log("  %7.3f  steady     %s  max nu_t/nu %7.2f"
                      % (v, "  ".join("%s %.5e" % kv for kv in fr.items()), s.max_nut_ratio(q)))
                state[(direction, v)] = fr
                continue
            s.set_drive(drive)
            T = s.case.lref / s.case.utau
            try:
                hist, last = unsteady(s, q.copy(), 0.05 * T, steps)
            except RuntimeError:                                    # singular matrix: the march broke down
                log("  %7.3f  no steady solution reached; the time march breaks down" % v)
                continue
            if s.max_nut_ratio(last) < 1:
                log(dies)
                continue
            mid = [walls(t) for t in hist[steps // 3: 2 * steps // 3]]
            tail = [walls(t) for t in hist[2 * steps // 3:]]
            lo = {w: min(t[w] for t in tail) for w in tail[0]}
            hi = {w: max(t[w] for t in tail) for w in tail[0]}
            shape = []
            for w in lo:
                d = np.diff([t[w] for t in tail])
                how = "falling" if np.all(d <= 0) else "rising" if np.all(d >= 0) else "going up and down"
                shape.append("%s %.1e to %.1e (middle third %.1e to %.1e), %s"
                             % (w, lo[w], hi[w], min(t[w] for t in mid), max(t[w] for t in mid), how))
            log("  %7.3f  no steady solution reached; time march over %d turnovers, last third: %s"
                % (v, round(0.05 * steps), "; ".join(shape)))
    if not down:
        return
    log("\n%s: up against down, where both are steady (relative difference of each wall's friction)" % kind)
    for v in values:
        if ("up", v) in state and ("down", v) in state:
            a, b = state[("up", v)], state[("down", v)]
            log("  %7.3f  %s" % (v, "  ".join("%s %.1e" % (w, abs(a[w] / b[w] - 1)) for w in a)))
        else:
            log("  %7.3f  not steady in both directions" % v)


def first(kind, v):
    if kind == "rotating channel":
        return "rotch", rotating_channel_case, rot_point(v)
    return "pipe", rotating_pipe_case, pipe_point(v)


def rot_point(ro):
    pts = rotating_channel_points()
    p = dict(min(pts, key=lambda x: abs(x["Ro"] - ro)))
    p["Ro"] = ro
    return p


def pipe_point(n):
    pts = rotating_pipe_points()
    p = dict(min(pts, key=lambda x: abs(x["N"] - n)))
    p["N"] = n
    return p
