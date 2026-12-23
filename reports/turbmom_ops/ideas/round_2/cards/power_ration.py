"""Astrid's screen for the power ration (idea round 2). Screen-grade. Run from the repository root:
   python reports/turbmom_ops/ideas/round_2/cards/power_ration.py
Wall units. Every wall-flow solve goes through tools/b1d_row_guard.py."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
ROOT = Path.cwd(); sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard

KAPPA = 0.4; BAND = (10.0, 40.0); UB5186 = None
D = ROOT / "data"
table = lambda f: np.array([[float(x) for x in l.split()] for l in open(D / f) if l.strip() and l[0] not in "%#"])
m = table("wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat")
f = table("wall_budget_dns/channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat")
n = min(len(m), len(f)); REF = dict(y=m[:n, 1], S=m[:n, 3], uv=-f[:n, 5])
UB5186 = np.trapezoid(m[:, 2], m[:, 0])

def pipe_dns(k):
    a = table(f"wall_budget_dns/pipe_el_khoury/pipe_{k}.dat"); a = a[np.argsort(a[:, 1])]
    y, S, uv = a[:, 1], -a[:, 6], a[:, 5]
    U = np.concatenate([[0], np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))]); Re = y[-1]
    return dict(y=y, S=S, uv=uv, Re=Re, Ub=np.trapezoid(U * (Re - y), y) * 2 / Re**2)

grid = lambda Re: np.unique(np.concatenate([[0], np.geomspace(0.02, Re, 6000), [min(Re, BAND[0]), min(Re, BAND[1])]]))
length = lambda y, A: KAPPA * y * (1 - np.exp(-y / A))
shear = lambda tau, l: 2 * tau / (1 + np.sqrt(1 + 4 * l * l * tau))        # root of S + l^2 S^2 = tau
S_wall = lambda y, A: shear(1.0, length(y, A))
ration = lambda y, A: S_wall(y, A) * (1 - S_wall(y, A))                    # g(y) = P/tau at tau = 1

def lam_of(tauf, A, band=BAND, scan=(0.3, 2.5)):
    y = np.linspace(band[0], band[1], 1501); tau = tauf(y); g = ration(y, A); l = length(y, A)
    def F(q):
        S = shear(tau, q * l); return np.trapezoid(S * (tau - S) - tau * g, y)
    q = np.linspace(*scan, 111); v = [F(a) for a in q]
    r = [brentq(F, q[i], q[i + 1], xtol=1e-10) for i in range(110) if v[i] * v[i + 1] < 0]
    return (r[-1] if r else np.nan), len(r)

def solve(Re, A, geom, guard, lam=None, band=BAND):
    """F2k: channel/pipe, tau = 1 - y/Re. Returns profile, lambda, bulk velocity."""
    tauf = lambda y: 1 - y / Re
    if lam is None: lam, _ = lam_of(tauf, A, band)
    y = grid(Re); S = shear(tauf(y), lam * length(y, A))
    U = np.concatenate([[0], np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))])
    Ub = np.trapezoid(U, y) / Re if geom == "channel" else np.trapezoid(U * (Re - y), y) * 2 / Re**2
    return dict(y=y, S=S, lam=lam, Ub=Ub)

def guarded(Re, A, geom, guard, **kw):
    """the guard wants Re_tau for a channel and the bulk Reynolds number for a pipe"""
    if geom == "channel":
        with guard.solve("plane", Re_tau=Re) as s:
            out = solve(Re, A, geom, guard, **kw); s.result(Re_tau=Re, Re_b=out["Ub"] * Re)
        return out
    guess = 2 * Re * (2.5 * np.log(Re) + 2.0)
    with guard.solve("pipe", Re_b=guess) as s:
        out = solve(Re, A, geom, guard, **kw); s.result(Re_b=2 * Re * out["Ub"])
    return out

def rise(y, S, yr, Sr):
    z = np.linspace(*BAND, 301); return np.mean(np.log(np.interp(z, y, S) / np.interp(z, yr, Sr)))

def second_code(Re, A, geom):
    """lambda by Gauss-Legendre + bisection, U by an ODE integrator: no shared routine with solve()"""
    z, w = np.polynomial.legendre.leggauss(200); y = 25 + 15 * z
    def S1(v, q):
        t = 1 - v / Re; l = q * KAPPA * v * (1 - np.exp(-v / A))
        return t if l == 0 else (np.sqrt(1 + 4 * l * l * t) - 1) / (2 * l * l)
    def F(q):
        s = 0.0
        for v, wi in zip(y, w):
            v = float(v); t = 1 - v / Re; a = S1(v, q)
            x = 2 / (1 + np.sqrt(1 + 4 * (KAPPA * v * (1 - np.exp(-v / A)))**2))
            s += wi * (a * (t - a) - t * x * (1 - x))
        return s
    lo, hi = 0.5, 1.5
    for _ in range(50):
        mid = .5 * (lo + hi); lo, hi = (mid, hi) if F(mid) * F(lo) > 0 else (lo, mid)
    wt = (lambda v: 1.0) if geom == "channel" else (lambda v: 2 * (Re - v) / Re)
    sol = solve_ivp(lambda v, u: [S1(v, lo), u[0] * wt(v)], (0, Re), [0, 0], rtol=1e-10, atol=1e-12, max_step=Re / 50)
    return lo, sol.y[1, -1] / Re

def main():
    g = RowGuard("power ration screen")
    print("F0. The seed's claim point by point, data only: dln(P/tau) against channel 5186, and 4 g_ref/tau (above 1: no real shear)")
    z = np.array([5, 8, 10, 12, 15, 20, 30, 40.]); Pr = np.interp(z, REF["y"], REF["S"] * REF["uv"]); tr = np.interp(z, REF["y"], REF["S"] + REF["uv"])
    print("  y+        ", z)
    for k in (180, 360, 550, 1000):
        d = pipe_dns(k); P = np.interp(z, d["y"], d["S"] * d["uv"]); t = np.interp(z, d["y"], d["S"] + d["uv"])
        print(f"  pipe {d['Re']:5.0f}", np.round(np.log((P / t) / (Pr / tr)), 3))
        print(f"    ceiling ", np.round(4 * (Pr / tr) / t, 3), " shear rise", np.round(np.log(np.interp(z, d["y"], d["S"]) / np.interp(z, REF["y"], REF["S"])), 3))

    fit = lambda A: solve(5186, A, "channel", g)["Ub"] - UB5186
    with g.solve("plane", Re_tau=5186) as s:          # one entry for the whole root search at this Reynolds number
        A = brentq(fit, 20, 45, xtol=1e-6); ref = solve(5186, A, "channel", g); s.result(Re_tau=5186, Re_b=ref["Ub"] * 5186)
    print(f"\nF2k. A = {A:.3f} (set on U_b+ = {UB5186:.3f} of channel 5186), lambda there {ref['lam']:.4f}")
    cases = [(109, "channel"), (150, "channel"), (361, "channel"), (181, "pipe"), (361, "pipe"), (550, "pipe"), (1000, "pipe"),
             (3327.5, "pipe"), (19778, "pipe"), (127920, "pipe")]
    ubm = {181: pipe_dns(180)["Ub"], 361: pipe_dns(360)["Ub"], 550: pipe_dns(550)["Ub"], 1000: pipe_dns(1000)["Ub"], 3327.5: 21.725, 19778: 26.063, 127920: 30.512}
    for Re, geom in cases:
        s = guarded(Re, A, geom, g); b = guarded(Re, A, geom, g, lam=ref["lam"])
        line = f"  {geom:7s} {Re:8g}: -ln lambda {-np.log(s['lam']/ref['lam']):.3f}  rise {rise(s['y'], s['S'], ref['y'], ref['S']):+.3f} (lambda held: {rise(b['y'], b['S'], ref['y'], ref['S']):+.3f})  U_b+ {s['Ub']:.2f} (held {b['Ub']:.2f})"
        if geom == "pipe": line += f"  measured {ubm[Re]:.2f}, off {100*(s['Ub']/ubm[Re]-1):+.1f}%"
        print(line)
    for Re, geom in [(109, "channel"), (150, "channel"), (181, "pipe")]:
        with g.solve("plane" if geom == "channel" else "pipe", **({"Re_tau": Re} if geom == "channel" else {"Re_b": 2 * Re * 14.7})) as s:
            lo, ub = second_code(Re, A, geom); s.result(**({"Re_tau": Re, "Re_b": ub * Re} if geom == "channel" else {"Re_b": 2 * Re * ub}))
        print(f"  second code {geom} {Re}: lambda {lo:.5f}  U_b+ {ub:.3f}")

    print("\nBand dependence (same A): -ln lambda, and lambda for a stress RISING outward tau = 1 + y/N")
    for band in [(10, 40), (10, 30), (15, 40), (5, 40), (10, 60)]:
        row = []
        for N in (-109, -150, -181, 181, 109):
            q, k = lam_of(lambda y: 1 + y / N, A, band); row.append((N, round(float(-np.log(q)), 3), k))
        print(" ", band, row)
    z = np.linspace(*BAND, 301)
    for N in (181, 109):
        q, _ = lam_of(lambda y: 1 + y / N, A); S = shear(1 + z / N, q * length(z, A)); Sh = shear(1 + z / N, length(z, A)); S0 = shear(1.0, length(z, A))
        print(f"  tau = 1 + y/{N}: mean ln(S/S_const) over 10-40 = {np.mean(np.log(S/S0)):+.3f}; same length (lambda 1): {np.mean(np.log(Sh/S0)):+.3f}; lambda {q:.3f}")
    print("\nHow firmly the band fixes lambda: residual/ (band integral of the ration) at lambda 0.7, 0.85, 1.0, 1.15")
    for Re in (109, 181):
        y = np.linspace(*BAND, 1501); t = 1 - y / Re; gg = ration(y, A)
        print(" ", Re, [round(float(np.trapezoid(shear(t, q*length(y, A))*(t-shear(t, q*length(y, A))) - t*gg, y)/np.trapezoid(t*gg, y)), 3) for q in (.7, .85, 1., 1.15)])
    print("\nLow Reynolds number (the band needs Re_tau > 40):")
    for Re in (45, 60, 80):
        q, k = lam_of(lambda y: 1 - y / Re, A, BAND, (0.02, 2.5)); print(f"  Re_tau {Re}: lambda {q:.3f} roots {k}")

    print("\nF2p. flat plate, a priori: stress taken from the file, lambda from the same band")
    for name in ("0670", "1000"):
        a = np.array([[float(x) for x in l.split()] for l in open(D / f"bl_dns/vel_{name}_dns.prof") if l.strip() and l[0] != "%"])
        y, S, tau = a[:, 1], a[:, 12], a[:, 12] + np.abs(a[:, 6])
        q, _ = lam_of(lambda v: np.interp(v, y, tau), A); S2 = shear(np.interp(z, y, tau), q * length(z, A))
        print(f"  file {name}: lambda {q:.4f}, predicted rise {np.mean(np.log(S2/shear(1.0, length(z, A)))):+.3f}, file's own {np.mean(np.log(np.interp(z,y,S)/np.interp(z,REF['y'],REF['S']))):+.3f}")

    print("\nF1b (ration capped at the ceiling tau^2/4) and F3 (ration scaled by one factor until it just touches the ceiling)")
    y = np.concatenate([np.linspace(0.01, 100, 20000)]); g0 = ration(y, A); ys = y[np.argmin(np.abs(S_wall(y, A) - .5))]
    y = np.linspace(0.01, 40, 40000); g0 = ration(y, A)     # F1b, F3 judged on y+ <= 40
    ys = y[np.argmin(np.abs(S_wall(y, A) - .5))]
    for Re in (109, 150, 181):
        t = 1 - y / Re
        for nm, P in (("F1b", np.minimum(t * g0, t * t / 4)), ("F3 ", np.min(t / (4 * g0)) * t * g0)):
            root = np.sqrt(np.clip(1 - 4 * P / t**2, 0, None)); yc = ys if nm == "F1b" else y[np.argmax(4 * P / t**2)]
            S = t * np.where(y < yc, 1 + root, 1 - root) / 2; S0 = S_wall(y, A)
            zz = np.array([5, 10, 20, 40.])
            print(f"  {nm} Re_tau {Re}: rise 10-40 {rise(y, S, y, S0):+.3f}  at y 5,10,20,40", np.round(np.log(np.interp(zz, y, S) / np.interp(zz, y, S0)), 3), f" flat stretch at S=tau/2: {np.sum(root < 1e-6)*(y[1]-y[0]):.1f}")
        print(f"  F1  Re_tau {Re}: no real shear for y+ between", np.round(y[4 * g0 > t][[0, -1]], 1), f" and F3 factor {np.min(t / (4 * g0)):.3f}")
    print("\nF2n. the same ration with an outer length (Nikuradse): l = Re (0.14-0.08 e^2-0.06 e^4)(1-exp(-y/A)), e = 1-y/Re")
    def f2n(Re, A, lam=None, geom="channel"):
        y = grid(Re); e = 1 - y / Re; l = Re * (0.14 - 0.08 * e**2 - 0.06 * e**4) * (1 - np.exp(-y / A)); t = 1 - y / Re
        m = (y >= BAND[0]) & (y <= BAND[1]); gg = ration(y, A)
        F = lambda q: np.trapezoid((shear(t, q * l) * (t - shear(t, q * l)) - t * gg)[m], y[m])
        q = brentq(F, 0.8, 1.2, xtol=1e-10) if lam is None else lam
        S = shear(t, q * l); U = np.concatenate([[0], np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))])
        Ub = np.trapezoid(U, y) / Re if geom == "channel" else np.trapezoid(U * (Re - y), y) * 2 / Re**2
        return dict(y=y, S=S, lam=q, Ub=Ub)
    with g.solve("plane", Re_tau=5186) as s:
        A2 = brentq(lambda a: f2n(5186, a)["Ub"] - UB5186, 15, 40, xtol=1e-6); r2 = f2n(5186, A2); s.result(Re_tau=5186, Re_b=r2["Ub"] * 5186)
    print(f"  A = {A2:.3f}, lambda at 5186 {r2['lam']:.4f}")
    for Re, geom in [(109, "channel"), (150, "channel"), (361, "channel"), (181, "pipe"), (361, "pipe"), (550, "pipe"), (1000, "pipe")]:
        kw = {"Re_tau": Re} if geom == "channel" else {"Re_b": 2 * Re * (2.5 * np.log(Re) + 2.0)}
        with g.solve("plane" if geom == "channel" else "pipe", **kw) as s:
            o = f2n(Re, A2, geom=geom); h = f2n(Re, A2, lam=r2["lam"], geom=geom)
            s.result(**({"Re_tau": Re, "Re_b": o["Ub"] * Re} if geom == "channel" else {"Re_b": 2 * Re * o["Ub"]}))
        print(f"  {geom:7s} {Re}: -ln lambda {-np.log(o['lam']/r2['lam']):+.3f}  rise {rise(o['y'], o['S'], r2['y'], r2['S']):+.3f} (lambda held {rise(h['y'], h['S'], r2['y'], r2['S']):+.3f})  U_b+ {o['Ub']:.2f} (held {h['Ub']:.2f})")
    g.close()

if __name__ == "__main__":
    main()
