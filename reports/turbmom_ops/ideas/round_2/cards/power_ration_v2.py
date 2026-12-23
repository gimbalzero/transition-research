"""Astrid, second round. Screen-grade, wall units. Run from the repository root:
   python reports/turbmom_ops/ideas/round_2/cards/power_ration_v2.py
Every channel and pipe profile goes through ideas/round_2/starter.py."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "reports/turbmom_ops/ideas/round_2"))
from starter import solve, forced, control, table, AT  # noqa: E402

DATA = ROOT / "data"
load = lambda f: np.loadtxt(DATA / f, comments=("%", "#"))
B = "wall_budget_dns/channel_lee_moser/LM_Channel_5200_"
M, V = load(B + "mean_prof.dat"), load(B + "vel_fluc_prof.dat")
n = min(len(M), len(V)); YR, SR, UVR = M[:n, 1], M[:n, 3], -V[:n, 5]
UB = np.trapezoid(M[:, 2], M[:, 0])

lw = lambda y, A: 0.4 * y * -np.expm1(-y / A)
root = lambda tau, l: 2 * tau / (1 + np.sqrt(1 + 4 * l * l * tau))

def lam_of(y, tau, A, band, weight=lambda z: 1.0):
    """the ration over the band: integral of w (P - tau g) = 0. Larger root; nan if none."""
    z = np.linspace(*band, 801); t = np.interp(z, y, tau); l = lw(z, A); x = root(1.0, l); g = x * (1 - x); w = weight(z)
    def F(q):
        S = root(t, q * l); return np.trapezoid(w * (S * (t - S) - t * g), z)
    q = np.linspace(0.05, 2.5, 99); v = [F(a) for a in q]
    r = [brentq(F, q[i], q[i + 1], xtol=1e-10) for i in range(98) if v[i] * v[i + 1] <= 0]
    return r[-1] if r else np.nan

def law(A, band=(10, 40), weight=None, held=None, out=None):
    def shear(y, tau, h):
        q = held if held is not None else lam_of(y, tau, A, band, (lambda z: 1.0) if weight is None else (lambda z: weight(z, h)))
        if out is not None: out.append(q)
        return root(tau, q * lw(y, A))
    return shear

def run(flow, Re, A, **kw):
    q = []; y, S, U, Ub = solve(flow, Re, law(A, out=q, **kw)); return y, S, U, Ub, q[-1]

z = np.linspace(10, 40, 301)
rise = lambda y, S, y0, S0: float(np.mean(np.log(np.interp(z, y, S) / np.interp(z, y0, S0))))

def fitted(band):
    A = brentq(lambda a: run("channel", 5186, a, band=band)[3] - UB, 15, 45, xtol=1e-6)
    return A, run("channel", 5186, A, band=band)

def budgets():
    print("B. The energy account in simulations (data only, no formula): where production P equals dissipation, and where the export summed from the wall returns to 0")
    T = load(B + "RSTE_k_prof.dat"); files = {"channel 5186": (T[:, 1], T[:, 2], T[:, 7])}
    for k in (180, 360, 550, 1000):
        d = load(f"wall_budget_dns/pipe_el_khoury/pipe_{k}.dat")
        files[f"pipe {round(d[-1,1])}"] = (d[:, 1], -d[:, 6] * d[:, 5], -0.5 * d[:, 7:10].sum(1))
    for name, (y, P, e) in files.items():
        o = np.argsort(y); y, P, e = y[o], P[o], e[o]; k = y <= min(y[-1], 100); y, D = y[k], (P - e)[k]
        N = np.concatenate([[0], np.cumsum(.5 * (D[1:] + D[:-1]) * np.diff(y))])
        cross = [round(float(y[i]), 1) for i in range(1, len(y) - 1) if D[i] * D[i + 1] < 0 and y[i] > 1]
        back = [round(float(y[i]), 1) for i in range(1, len(y) - 1) if N[i] * N[i + 1] < 0 and y[i] > 1]
        print(f"  {name:13s} P = eps at y+ {cross}; export back to 0 at {back}; export through y+ 40: {np.interp(40, y, N):.3f}")

def premise():
    print("\nD. The ration tested on data alone: ln[ int P dy / int tau g dy ] over a band, g = P/tau of channel 5186 (channel 109, 150 from the packet's table)")
    TAB = {109: ([1.01,1.06,1.12,1.18,1.19,1.15,1.12], [.71,.72,.72,.71,.71,.72,.70]),
           150: ([1.01,1.03,1.07,1.10,1.09,1.07,1.06], [.80,.81,.82,.82,.82,.83,.80]),
           181: ([1.02,1.06,1.11,1.15,1.15,1.12,1.09], [.77,.78,.78,.78,.79,.80,.80]),
           361: ([1.01,1.02,1.04,1.05,1.04,1.02,1.02], [.89,.90,.91,.92,.92,.93,.92])}
    for Re, (S, l) in TAB.items():
        r = np.array(l)**2 * np.array(S)**3                                   # P/P_5186 = (l ratio)^2 (S ratio)^3
        line = f"  {'pipe' if Re > 150 else 'channel'} {Re}:"
        for band in [(10, 40), (5.9, 36), (5, 40), (7, 30), (15, 40)]:
            x = np.linspace(*band, 800); P = np.exp(np.interp(x, AT, np.log(r))) * np.interp(x, YR, SR * UVR)
            line += f"  {band}: {np.log(np.trapezoid(P, x) / np.trapezoid((1 - x / Re) * np.interp(x, YR, SR * UVR / (SR + UVR)), x)):+.3f}"
        print(line)

FREE = [("channel", 109), ("channel", 150), ("channel", 361), ("pipe", 181), ("pipe", 361), ("pipe", 550), ("pipe", 1000)]
BRIEF = {("channel", 109): .140, ("channel", 150): .073, ("pipe", 181): .110, ("pipe", 361): .034, ("pipe", 550): .018}

def main():
    budgets(); premise()
    dns = table(show=False)
    ctl = control(); yc, Sc, _, _ = solve("channel", 5186, ctl)
    print("\nL. The laws. 'held' = the same law with no ration (lambda fixed at its 5186 value). 'control' = starter.control()")
    for name, band in [("F2k band 10-40", (10, 40)), ("F2e band P>eps 5.9-36", (5.9, 36.0)), ("F2y self-contained 0-17.7", (0.0, 17.7))]:
        A, (yr, Sr, Ur, Ubr, qr) = fitted(band)
        print(f" {name}: A {A:.3f}, lambda(5186) {qr:.4f}")
        for flow, Re in FREE:
            x = np.linspace(0, Re, 4001)
            if np.isnan(lam_of(x, 1 - x / Re, A, band)):
                print(f"   {flow:7s} {Re:5d}: no root: no length factor delivers the ration"); continue
            y, S, U, Ub, q = run(flow, Re, A, band=band)
            yh, Sh, _, Ubh, _ = run(flow, Re, A, band=band, held=qr)
            y2, S2, _, Ub2 = solve(flow, Re, ctl)
            print(f"   {flow:7s} {Re:5d}: -ln(l/l5186) {-np.log(q/qr):.3f}  rise {rise(y,S,yr,Sr):+.3f} (held {rise(yh,Sh,yr,Sr):+.3f}, control {rise(y2,S2,yc,Sc):+.3f}; brief {BRIEF.get((flow,Re), float('nan')):.3f})  U_b+ {Ub:.2f} (held {Ubh:.2f}, control {Ub2:.2f})")
            if name.startswith("F2k") and f"{flow} {Re}" in dns:
                print("       ln S/S5186 at y+ 5,7,10,15,20,30,40: law", np.round(np.log(np.interp(AT, y, S) / np.interp(AT, yr, Sr)), 3))
                print("                                          data", np.round(dns[f"{flow} {Re}"][1], 3))

    A, (yr, Sr, Ur, Ubr, qr) = fitted((10, 40))
    print("\nP. Pipe with its areas in the account: ration weighted by (1 - y/R)")
    for Re in (181, 361, 550, 1000):
        q = run("pipe", Re, A)[4]; qa = run("pipe", Re, A, weight=lambda x, h: 1 - x / h)[4]
        print(f"  pipe {Re}: length change from the area weight, ln {np.log(qa/q):+.4f}  (wanted -0.04 to -0.08 near 181)")

    print("\nE. Thought experiments, ln(S/S of the law at channel 5186), mean over y+ 10-40")
    for w in ("E1", "E2"):
        q = []; y, tau, S = forced(w, law(A, out=q))
        print(f"  {w}: {rise(y,S,yr,Sr):+.3f}  lambda {q[-1]:.3f}")
    y0, S0, _, _, q0 = run("channel", 1400, A)
    q = []; y, tau, S = forced("E3", law(A, out=q))
    for at in (15, 25):
        print(f"  E3 y+ {at}: ln(S/S without dip) {np.log(np.interp(at,y,S)/np.interp(at,y0,S0)):+.3f}  (lambda {q[-1]:.4f} against {q0:.4f})")

    print("\nQ. Low Re: can the engine pay? int tau g / int tau^2/4 over 10-40 (above 1: no profile at all can), and the most one length factor can deliver, max int P / int tau g")
    x = np.linspace(10, 40, 801); xx = root(1.0, lw(x, A)); g = xx * (1 - xx)
    for Re in (50, 60, 70, 80, 85, 109):
        t = 1 - x / Re
        best = max(np.trapezoid(root(t, q * lw(x, A)) * (t - root(t, q * lw(x, A))), x) for q in np.linspace(0.05, 2.5, 491)) / np.trapezoid(t * g, x)
        print(f"  Re_tau {Re}: ration/ceiling {np.trapezoid(t*g, x)/np.trapezoid(t*t/4, x):.3f}; best delivery/ration {best:.3f}")

    print("\nS. Stress rising outward, tau = 1 + y/N (length factor and shear, mean over 10-40 against constant stress)")
    y = np.linspace(0, 45, 4501); l = lw(z, A); S0 = root(1.0, l)
    for N in (181, 109):
        q = lam_of(y, 1 + y / N, A, (10, 40)); r = float(np.mean(np.log(root(1 + z / N, q * l) / S0)))
        flip = brentq(lambda a: np.mean(np.log(root(1 + z / N, a * l) / S0)), 1.0, 2.0)
        print(f"  N {N}: ln lambda {np.log(q):+.3f}; shear {r:+.3f}; same length {np.mean(np.log(root(1+z/N, l)/S0)):+.3f}; the shear changes sign at ln lambda {np.log(flip):+.3f}")

    print("\nC. Thin cylinder (band factor only, no profile): tau = R/(R+y), area weight 1 + y/R")
    y = np.linspace(0, 45, 4501)
    for R in (21, 43):
        q = lam_of(y, R / (R + y), A, (10, 40), lambda x: 1 + x / R)
        print(f"  R+ {R}: tau(30) {R/(R+30):.2f}; ln(lambda) {np.log(q/qr):+.3f}")

if __name__ == "__main__":
    main()
