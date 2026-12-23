"""Card 'the deductible' (idea round 2): screen-grade arithmetic.  Run from the repository root.

Law (F3):  S+ = tau * R(Theta),   -uv+ = tau * (1 - R(Theta)),   Theta = KAPPA y* (1 - exp(-y*/A)),   y* = y * v(y)
R = share of a lot viscosity keeps (mean lot Theta deductibles); v = lot speed / friction speed, built from where the lots are born.
Every solve is entered in tools/b1d_row_guard.py first (channel and pipe).  Plate profiles take the stress from the file.
"""
import sys
from contextlib import nullcontext
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

sys.path.insert(0, "tools")
from b1d_row_guard import RowGuard  # noqa: E402

KAPPA = 0.41                      # assumed
TAIL = 2.5                        # F3b: Pareto lot sizes, set by -uv ~ y^3
BAND = np.arange(10.0, 41.0, 2.0)
DATA = "data/"
COUNT = dict(solves=0, points=0)


def table(path):
    return np.array([[float(x) for x in ln.split()] for ln in open(DATA + path) if ln.strip() and ln[0] not in "%#"])


LM = table("wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat")          # y/h, y+, U+, S+
PLATE = {r: table(f"bl_dns/vel_{n}_dns.prof") for r, n in ((252, "0670"), (359, "1000"))}
PIPE = {r: table(f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat") for r, n in ((181, "180"), (361, "360"), (550, "550"))}
OBS = {("ch", 109): 0.140, ("ch", 150): 0.073, ("pipe", 181): None, ("pipe", 361): None, ("pipe", 550): None,
       ("bl", 252): None, ("bl", 359): None}                                          # channel 109, 150: the brief's numbers


def plate_tau(Re):
    a = PLATE[Re]
    return lambda h: np.interp(h, a[:, 1], a[:, 12] - a[:, 6], right=0.0)


def tau_of(kind, Re, y):
    return plate_tau(Re)(y) if kind == "bl" else np.clip(1.0 - y / Re, 0.0, None)


# ---- where the lots are born: lot speed v(y) -------------------------------------------------------------------------
def v_local(kind, Re, y):                                  # F1: a lot knows only the stress where it is
    return np.sqrt(tau_of(kind, Re, y))


def v_count(kind, Re, y):                                  # F3: births h >= y with density 2 y^2/h^3, closed forms
    eta = y / Re
    if kind == "ch":
        return 1.0 - eta                                   # mean stress of birth = tau^2 exactly
    if kind == "pipe":                                     # the lot spreads over (R-y)/(R-h) more wall-parallel area
        e = np.clip(eta, 1e-12, 1 - 1e-9)
        m = (1 - 4 * e + 3 * e**2 - 2 * e**2 * np.log(e)) / (1 - e)
        return np.sqrt(np.clip(m, 0.0, None))
    return np.sqrt([plate_mean(Re, yy, 1.0, "count") for yy in y])


def v_count_quad(kind, Re, yy):                            # second code for F3: adaptive quadrature
    def f(u):                                              # u = (y/h)^2 is uniform on (0,1]
        h = yy / np.sqrt(u)
        if h >= Re:
            return 0.0
        return (1 - h / Re) * ((Re - h) / (Re - yy) if kind == "pipe" else 1.0)
    return np.sqrt(quad(f, 0, 1, limit=400, points=[(yy / Re) ** 2])[0])


def plate_mean(Re, yy, power, law):
    q = (np.arange(2000) + 0.5) / 2000
    h = yy / np.sqrt(q) if law == "count" else yy - yy * np.log1p(-q)
    return np.mean(plate_tau(Re)(h) ** power) ** (1 / power)


def v_path(power):                                         # F2 (power 1/2) and F2b (power 1): free path, mean = y
    q = (np.arange(4000) + 0.5) / 4000
    path = -np.log1p(-q)

    def v(kind, Re, y):
        out = []
        for yy in y:
            h = yy * (1 + path)
            w = tau_of(kind, Re, h) ** power
            if kind == "pipe":
                w = w * np.clip(Re - h, 0, None) / (Re - yy)
            out.append(np.mean(w) ** (0.5 / power))
        return np.array(out)
    return v


# ---- how viscosity shares a lot --------------------------------------------------------------------------------------
def keep_exp(theta):                                       # exponential lot sizes (= one size drained on the way)
    return -np.expm1(-1.0 / np.maximum(theta, 1e-12))


def keep_pareto(theta):                                    # Pareto (Lomax) lot sizes with tail index TAIL
    return 1.0 - (1.0 + 1.0 / ((TAIL - 1) * np.maximum(theta, 1e-12))) ** (1 - TAIL)


def theta_of(ys):
    return KAPPA * ys * (-np.expm1(-ys / A[0]))


A = [26.0]


def shear(kind, Re, y, vfun, keep=keep_exp):
    COUNT["points"] += y.size
    return tau_of(kind, Re, y) * keep(theta_of(y * vfun(kind, Re, y)))


def grid(Re, n=600, top=None):
    top = top or Re
    return np.concatenate([[1e-6], np.geomspace(0.05, top, n)])


def solve(guard, kind, Re, vfun, keep=keep_exp, n=600, top=None):
    """mean profile; returns y, U+, bulk U+"""
    y = grid(Re, n, top)
    y[-1] = (top or Re) * (1 - 1e-7)
    if kind != "bl":
        ctx = guard.solve("plane" if kind == "ch" else "pipe", Re_tau=Re)
        s = ctx.__enter__()
    S = shear(kind, Re, y, vfun, keep)
    COUNT["solves"] += 1
    U = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    weight = 1 - y / Re if kind == "pipe" else np.ones_like(y)
    ub = np.trapezoid(U * weight, y) / np.trapezoid(weight, y)
    if kind != "bl":
        s.result(Re_tau=Re, Re_b=ub * Re * (2 if kind == "pipe" else 1))     # pipe Re_b is on the diameter
        ctx.__exit__(None, None, None)
    return y, U, ub


# F4: the lot's speed is read off the mean velocity it came through: v = 2 kappa <U(h) - U(y)>, births 2 y^2/h^3
def solve_gathered(guard, kind, Re, keep=keep_exp, n=500, tol=1e-6):
    y = grid(Re, n)
    y[-1] = Re * (1 - 1e-7)
    ctx = guard.solve("plane" if kind == "ch" else "pipe", Re_tau=Re)
    s = ctx.__enter__()
    v = v_count(kind, Re, y)
    q = (np.arange(400) + 0.5) / 400
    for it in range(300):
        S = tau_of(kind, Re, y) * keep(theta_of(y * v))
        COUNT["points"] += y.size
        U = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        h = y[:, None] / np.sqrt(q)[None, :]
        gain = np.where(h < Re, np.interp(h, y, U) - U[:, None], 0.0)
        if kind == "pipe":
            gain = gain * np.clip(Re - h, 0, None) / (Re - y)[:, None]
        new = 2 * KAPPA * gain.mean(axis=1)
        step = np.max(np.abs(new - v))
        v = 0.5 * v + 0.5 * new
        if step < tol:
            break
    COUNT["solves"] += 1
    weight = 1 - y / Re if kind == "pipe" else np.ones_like(y)
    ub = np.trapezoid(U * weight, y) / np.trapezoid(weight, y)
    s.result(Re_tau=Re, Re_b=ub * Re * (2 if kind == "pipe" else 1))
    ctx.__exit__(None, None, None)
    return y, U, S, v, it, step


# F3c, F3d: the same births with a floor (no lot born below H counts), and the lot speed multiplying the lot NUMBER
def v_floor(kind, Re, y, H):
    M = np.maximum(y, H)
    if kind == "ch":
        return np.clip(1 - M / Re, 0.0, None)
    if kind == "pipe":
        e = np.clip(M / Re, 1e-12, 1.0)
        return np.sqrt(np.clip((1 - 4 * e + 3 * e**2 - 2 * e**2 * np.log(e)) / (1 - np.clip(y / Re, 0, 1 - 1e-9)), 0.0, None))
    return np.sqrt([plate_mean(Re, q, 1.0, "count") for q in M])


def v_floor_quad(kind, Re, yy, H):
    M = max(yy, H)
    f = lambda u: 0.0 if M / np.sqrt(u) >= Re else (1 - M / np.sqrt(u) / Re) * ((Re - M / np.sqrt(u)) / (Re - yy) if kind == "pipe" else 1.0)
    return np.sqrt(quad(f, 0, 1, limit=400, points=[min((M / Re) ** 2, 1.0)])[0])


def floor_shear(kind, Re, y, H, keep):
    COUNT["points"] += y.size
    return tau_of(kind, Re, y) * keep(theta_of(y) * v_floor(kind, Re, y, H))


def floor_forms(guard, ub_data):
    """F3c: floor H = A (no new constant).  F3d: floor H = 40, assumed.  Both multiply the lot number by v."""
    def profile(kind, Re, H, keep, n):
        y = grid(Re, n)
        y[-1] = Re * (1 - 1e-7)
        with guard.solve("plane" if kind == "ch" else "pipe", Re_tau=Re) if kind != "bl" else nullcontext() as sv:
            S = floor_shear(kind, Re, y, H, keep)
            U = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
            w = 1 - y / Re if kind == "pipe" else np.ones_like(y)
            ub = np.trapezoid(U * w, y) / np.trapezoid(w, y)
            if sv is not None:
                sv.result(Re_tau=Re, Re_b=ub * Re * (2 if kind == "pipe" else 1))
        COUNT["solves"] += 1
        return ub, U[-1]

    ys = np.array([5, 10, 15, 20, 30, 40.0])

    def length(kind, Re, H, keep):
        S = floor_shear(kind, Re, ys, H, keep)
        return np.sqrt(np.clip(tau_of(kind, Re, ys) - S, 1e-300, None)) / S

    print("\nfloor forms (F3c: H = A; F3d: H = 40 assumed).  l+ shift is -ln(l+/own 5186) at y+ 5 10 15 20 30 40")
    for name, floor, keep in (("F3c exp H=A", None, keep_exp), ("F3c Pareto H=A", None, keep_pareto), ("F3c Pareto no floor", 0.0, keep_pareto),
                              ("F3d Pareto H=35", 35.0, keep_pareto), ("F3d Pareto H=40", 40.0, keep_pareto), ("F3d Pareto H=45", 45.0, keep_pareto)):
        def f(a):
            A[0] = a
            return profile("ch", 5186, a if floor is None else floor, keep, 600)[0] - ub_data
        a = A[0] = brentq(f, 5, 120, xtol=1e-4)
        H = a if floor is None else floor
        r = [np.mean(np.log(floor_shear(k, q, BAND, H, keep) / floor_shear("ch", 5186, BAND, H, keep)))
             for k, q in (("ch", 109), ("ch", 150), ("pipe", 181), ("pipe", 361), ("pipe", 550), ("bl", 252), ("bl", 359))]
        print(f"{name:20s} A {a:.2f}  rise ch109 {r[0]:+.3f} ch150 {r[1]:+.3f} pipe181 {r[2]:+.3f} 361 {r[3]:+.3f} 550 {r[4]:+.3f} bl252 {r[5]:+.3f} 359 {r[6]:+.3f}")
        for k, q in (("ch", 109), ("ch", 150), ("pipe", 181)):
            print(f"   l+ shift {k}{q}: " + " ".join(f"{x:+.3f}" for x in -np.log(length(k, q, H, keep) / length("ch", 5186, H, keep))))
        if floor == 40.0:
            print("   S+ 5186 at y+ 5 10 15 20 30 40 60 80 100 150 200: " + " ".join(f"{x:.3f}" for x in floor_shear("ch", 5186, np.array([5, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200.0]), H, keep)))
            for k, q in (("ch", 5186), ("ch", 109), ("ch", 150), ("pipe", 181), ("pipe", 361), ("pipe", 550), ("pipe", 1000), ("bl", 252), ("bl", 359)):
                one, two = profile(k, q, H, keep, 600), profile(k, q, H, keep, 2400)
                i = 1 if k == "bl" else 0
                print(f"   friction {k}{q}: {one[i]:.3f} {two[i]:.3f}")
            for k, q in (("ch", 109), ("pipe", 181)):
                with guard.solve("plane" if k == "ch" else "pipe", Re_tau=q) as sv:
                    n = 2 if k == "pipe" else 1
                    g = lambda yy: (1 - yy / q) * float(keep(theta_of(yy) * v_floor_quad(k, q, yy, H)))
                    ub = quad(lambda yy: g(yy) * (1 - yy / q) ** n, 1e-9, q * (1 - 1e-7), limit=300, points=[H])[0]
                    sv.result(Re_tau=q, Re_b=ub * q * (2 if k == "pipe" else 1))
                COUNT["solves"] += 1
                print(f"   second code friction {k}{q}: {ub:.3f};  v at y+ 25 closed {float(v_floor(k, q, np.array([25.0]), H)[0]):.6f} quad {v_floor_quad(k, q, 25.0, H):.6f}")


def rise(kind, Re, vfun, keep):
    return float(np.mean(np.log(shear(kind, Re, BAND, vfun, keep) / shear("ch", 5186, BAND, vfun, keep))))


def observed():
    ref = np.interp(BAND, LM[:, 1], LM[:, 3])
    out = dict(OBS)
    for r, p in PIPE.items():
        out[("pipe", r)] = float(np.mean(np.log(np.interp(BAND, p[:, 1], -p[:, 6]) / ref)))
    for r, a in PLATE.items():
        out[("bl", r)] = float(np.mean(np.log(np.interp(BAND, a[:, 1], a[:, 12]) / ref)))
    return out


def main():
    guard = RowGuard("deductible card", log=lambda *a: None)
    U_c = LM[-1, 2]
    y_d, U_d = LM[:, 1], LM[:, 2]
    ub_data = np.trapezoid(np.append(U_d, U_d[-1]), np.append(y_d, 5186.0)) / 5186.0
    print(f"channel 5186 data: bulk U+ {ub_data:.3f}, last point {U_c:.3f}")

    # one constant, A, set on the friction of the channel at 5186
    def fit(vfun, keep):
        def f(a):
            A[0] = a
            return solve(guard, "ch", 5186, vfun, keep)[2] - ub_data
        a = brentq(f, 5, 120, xtol=1e-4)
        A[0] = a
        return a

    forms = [("F1 local, exp", v_local, keep_exp), ("F2 path, exp", v_path(0.5), keep_exp), ("F2b path, exp", v_path(1.0), keep_exp),
             ("F3 count, exp", v_count, keep_exp), ("F3b count, Pareto", v_count, keep_pareto)]
    obs = observed()
    keys = list(obs)
    print("rise of S+, mean of ln ratio to own 5186, y+ 10..40")
    print(f"{'':20s}" + "".join(f"{k}{r:>5}  " for k, r in keys))
    print(f"{'data':20s}" + "".join(f"{obs[k]:+8.3f} " for k in keys))
    fitted = {}
    for name, v, keep in forms:
        a = fitted[name] = fit(v, keep)
        print(f"{name:20s}" + "".join(f"{rise(k, r, v, keep):+8.3f} " for k, r in keys) + f"  A {a:.2f}")

    print("\nfit of A: channel 5186 bulk; S+ at y+ 5 10 15 20 30 40 60 80 100 150 200")
    ys = np.array([5, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200.0])
    print(f"{'data':20s}" + " ".join(f"{x:.3f}" for x in np.interp(ys, y_d, LM[:, 3])))
    for name, v, keep in forms:
        A[0] = fitted[name]
        print(f"{name:20s}" + " ".join(f"{x:.3f}" for x in shear('ch', 5186, ys, v, keep)))

    for name, v, keep in forms[3:]:
        A[0] = fitted[name]
        print(f"\n{name}, A {A[0]:.2f}: friction (bulk or edge U+), two resolutions; data where free")
        for k, r in (("ch", 5186), ("ch", 109), ("ch", 150), ("pipe", 181), ("pipe", 361), ("pipe", 550), ("pipe", 1000), ("bl", 252), ("bl", 359)):
            a_, b_ = solve(guard, k, r, v, keep), solve(guard, k, r, v, keep, n=2400)
            line = f"  {k}{r}: {a_[2]:.3f} {b_[2]:.3f}"
            if k == "bl":
                d = PLATE[r]
                line = f"  bl{r}: U+ at d99 {a_[1][-1]:.3f} {b_[1][-1]:.3f}, data {np.interp(1.0, d[:, 0], d[:, 2]):.3f}"
            if k == "pipe":
                p = table(f"wall_budget_dns/pipe_el_khoury/pipe_{180 if r == 181 else 360 if r == 361 else r}.dat")
                yy, sh = p[:, 1], -p[:, 6]
                uu = np.concatenate([[0], np.cumsum(0.5 * (sh[1:] + sh[:-1]) * np.diff(yy))])
                w = np.clip(1 - yy / yy[-1], 0, None)
                line += f", data {np.trapezoid(uu * w, yy) / np.trapezoid(w, yy):.3f}"
            print(line)

    print("\nF4 lots gather the mean velocity they came through (A refitted)")
    def f4(a):
        A[0] = a
        out = solve_gathered(guard, "ch", 5186)
        return np.trapezoid(out[1], out[0]) / 5186 - ub_data
    try:
        a4 = brentq(f4, 5, 400, xtol=1e-2)
        A[0] = a4
        ref = solve_gathered(guard, "ch", 5186)
        print(f"  A {a4:.1f}, iterations {ref[4]}, step {ref[5]:.1e}; v at y+ 10 40 200: " + " ".join(f"{np.interp(q, ref[0], ref[3]):.2f}" for q in (10, 40, 200)))
        print("  S+ " + " ".join(f"{np.interp(q, ref[0], ref[2]):.3f}" for q in ys))
        for k, r in (("ch", 109), ("ch", 150), ("pipe", 181), ("pipe", 361)):
            o = solve_gathered(guard, k, r)
            print(f"  {k}{r}: rise {np.mean(np.log(np.interp(BAND, o[0], o[2]) / np.interp(BAND, ref[0], ref[2]))):+.3f}, iterations {o[4]}")
    except ValueError as e:
        print("  no A in 5..400 gives the friction:", e, "; at A 26 excess", f4(26.0))

    print("\nsecond code (adaptive quadrature, births by quadrature too): bulk U+ = int S (1-y/Re)^n dy, and rise at y+ 25")
    for name, keep in (("F3 count, exp", keep_exp), ("F3b count, Pareto", keep_pareto)):
        A[0] = fitted[name]
        def s_at(k, r, yy):
            return (1 - yy / r) * keep(theta_of(yy * float(v_count_quad(k, r, yy))))
        for k, r in (("ch", 109), ("ch", 150), ("pipe", 181), ("pipe", 361)):
            with guard.solve("plane" if k == "ch" else "pipe", Re_tau=r) as sv:
                n = 2 if k == "pipe" else 1
                ub = quad(lambda yy: s_at(k, r, yy) * (1 - yy / r) ** n, 1e-9, r * (1 - 1e-7), limit=200)[0]
                sv.result(Re_tau=r, Re_b=ub * r * (2 if k == "pipe" else 1))
            COUNT["solves"] += 1
            one = float(np.log(shear(k, r, np.array([25.0]), v_count, keep)[0] / shear("ch", 5186, np.array([25.0]), v_count, keep)[0]))
            two = float(np.log(s_at(k, r, 25.0) / s_at("ch", 5186, 25.0)))
            print(f"  {name} {k}{r}: bulk {ub:.3f}; rise at 25: {one:+.4f} {two:+.4f}")

    print("\npipe 181 against pipe 1000, mean of -ln ratio over y+ 10..40 (brief: -uv 0.21, vv 0.45)")
    A[0] = fitted["F3 count, exp"]
    uv = {r: (1 - BAND / r) - shear("pipe", r, BAND, v_count) for r in (181, 1000)}
    print(f"  F3 -uv {-np.mean(np.log(uv[181] / uv[1000])):.3f}; lot speed squared {-2 * np.mean(np.log(v_count('pipe', 181, BAND) / v_count('pipe', 1000, BAND))):.3f}")

    print("\nchecks")
    for k, r, yy in (("ch", 150, 25.0), ("ch", 109, 10.0), ("pipe", 181, 25.0), ("pipe", 361, 100.0)):
        print(f"  v {k}{r} y+{yy:.0f}: closed form {float(v_count(k, r, np.array([yy]))[0]):.6f}, quadrature {float(v_count_quad(k, r, yy)):.6f}")
    # stress rising from zero at the wall, tau = P y: F3 lot speed^2 = <P h> = 2 P y; far field S+ = P y/(kappa y sqrt(2 P y))
    P, yy = 1.0, 1e6
    m = quad(lambda u: P * yy / np.sqrt(u), 0, 1)[0]
    print(f"  zero wall stress: speed^2/(P y) = {m / (P * yy):.5f}; U = c sqrt(P y) with c = {np.sqrt(2) / KAPPA:.3f} (a local length: {2 / KAPPA:.3f})")
    A[0] = fitted["F3 count, exp"]
    print(f"  surprising number: channel at Re_tau 130, rise F3 {rise('ch', 130, v_count, keep_exp):+.4f}")
    A[0] = fitted["F3b count, Pareto"]
    print(f"  surprising number: channel at Re_tau 130, rise F3b {rise('ch', 130, v_count, keep_pareto):+.4f}")
    floor_forms(guard, ub_data)
    guard.close()
    print(f"profile solves {COUNT['solves']}, pointwise evaluations {COUNT['points']}")


if __name__ == "__main__":
    main()
