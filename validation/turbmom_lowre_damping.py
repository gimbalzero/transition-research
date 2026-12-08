"""Result 37: the low-Reynolds-number failure (channel Re_tau 180 +10%, supersonic Re_tau* ~ 145
+8-14%, annulus Re_tau ~ 160 +4%).

PRE-REGISTERED RULE (written before any held-out case below was solved):
  near-wall damping thickened by a stress that falls away from the wall, in the form of Kays &
  Crawford's favourable-pressure-gradient van Driest modification,
      A_eff = A / (1 + B p+)   for p+ < 0,     A_eff = A  for p+ >= 0,
  p+ = d tau / d y+ at the wall (gradient of the forcing-set stress in own-wall units; channel,
  open channel, pipe: -1/Re_tau; Couette and the zero-pressure-gradient boundary layer: 0, so
  they are unchanged by construction; annulus: each wall's own gradient; compressible: the same in
  local semi-local units, p* = -(mu^/sqrt(rho^))/Re_tau). Adverse gradients are not addressed.
  Variants:
    V0  zero fitted constants: B = 7.1 x 4.25 = 30.2 (Kays & Crawford's published favourable value)
    V1  one new constant: B fixed so that the channel at Re_tau 186.3 (Hoyas & Jimenez, read with
        its own grid, see the audit below) has zero drag error. Designated case: that one only.
  kappa, A, p, q, c frozen. Held out: every other flow in the scorecard, pipe 180 and 495
  (rotating-pipe DNS, N = 0), the eight supersonic channels and pipes, the Zhao annuli and the 16
  Orlandi annuli.
  The choice of d tau/dy+ over the pressure-gradient parameter nu dP/dx/(rho u_tau^3) (which is
  -2/Re_tau in a pipe) was made on the a-priori section (2), which uses the DNS mixing length only.

    python validation/turbmom_lowre_damping.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, fsolve, minimize_scalar
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all, _numeric_rows
from turbmom import rans1d, principle, compressible as CM

C = dict(principle.CONST); C["q"] = 0.3524
K, A0, P0, Q = C["kappa"], C["A"], C["p"], C["q"]
out = []
def say(s=""):
    out.append(s); print(s, flush=True)
geom = lambda p: "channel" if p.geometry == "open_channel" else p.geometry
def cf_err(p, B):
    return rans1d.compare(p, rans1d.solve(principle.closure({**C, "Bp": B} if B else C), geom(p), p.Re_tau))["Cf_err"]

# ---------------------------------------------------------------- 1. data audit
say("1. DATA AUDIT: channel Re_tau, header value against the file's own grid (y+/(y/h) at the centre row)")
OLD = {p.name: p for p in load_all()}
NEW = load_all(channel_re_from_grid=True)
say(f"{'file':10s} {'header':>7s} {'grid':>7s} {'eta_max (header)':>17s} {'Ub+ DNS header/grid':>20s} {'drag err header/grid':>21s}")
for p in [q for q in NEW if q.geometry == "channel"]:
    o = [q for q in OLD.values() if q.geometry == "channel" and abs(q.yp[-1] - p.yp[-1]) < 1e-9][0]
    say(f"{o.name:10s} {o.Re_tau:7.1f} {p.Re_tau:7.1f} {o.eta[-1]:17.4f} {o.bulk():9.3f} /{p.bulk():7.3f}   "
        f"{100*cf_err(o,0):+7.1f}% /{100*cf_err(p,0):+6.1f}%")
say("The Re180 file is at Re_tau = 186.3: with the header value the DNS bulk velocity is integrated to")
say("eta = 1.035 (3.5% too high) and the model is solved at the wrong Re. Most of the '+10%' is this.")
say("")

# ---------------------------------------------------------------- 2. a priori
say("2. A PRIORI: damping constant that fits each DNS mixing length l = sqrt(-uv)/(dU/dy) over y+ 5-30")
say("   (kappa, p, q and the tau^p, sqrt(tau) dependence frozen; only A free)")
rows = []
for p in NEW:
    S = np.gradient(p.U, p.yp); lm = np.sqrt(np.maximum(-p.uv, 0)) / np.maximum(S, 1e-9)
    m = (p.yp >= 5) & (p.yp <= 30); t = p.tau[m]; y = p.yp[m]
    F = t**P0 * ((1 - p.eta[m])**Q if p.geometry == "pipe" else 1)
    A = minimize_scalar(lambda A: np.mean(np.log(K*y*(1-np.exp(-y*np.sqrt(t)/A))*F/lm[m])**2),
                        bounds=(10, 60), method="bounded").x
    dt = principle.wall_pplus(p.geometry, p.Re_tau)
    pp = 2 * dt if p.geometry == "pipe" else dt
    rows.append((p.name, dt, pp, A, np.interp(30, p.yp, p.U)))
say(f"{'flow':16s} {'dtau/dy+':>9s} {'nu dP/dx':>9s} {'A fit':>6s} {'U+(30) DNS':>10s}")
for n, dt, pp, A, u30 in rows:
    say(f"{n:16s} {dt:+9.5f} {pp:+9.5f} {A:6.2f} {u30:10.2f}")
r = np.array([x[1:4] for x in rows])
for lab, x in (("stress gradient d tau/dy+", r[:, 0]), ("pressure gradient nu dP/dx/(rho u_tau^3)", r[:, 1])):
    c = np.polyfit(x, 1 / r[:, 2], 1); Af = 1 / c[1]; Bf = c[0] * Af
    say(f"  A = A_inf/(1 + B x) with x = {lab}: A_inf = {Af:.2f}, B = {Bf:.1f}, rms residual in A {np.sqrt(np.mean((r[:,2]-Af/(1+Bf*x))**2)):.2f}")
say("  Couette (p+ = 0) has the same buffer layer at every Re (U+(30) = 13.28, A fit 25.8-26.7); channel,")
say("  open channel and pipe thicken it as 1/Re_tau grows. The low-Re change is set by the stress")
say("  gradient, not by Re_tau: this is why Couette 170 needs nothing. The stress gradient collapses")
say("  the pipe better than the pressure gradient, so it is the input (rule above).")
say("")

# ---------------------------------------------------------------- 3. designated case
ch = [p for p in NEW if p.name == "channel186"][0]
B1 = brentq(lambda B: cf_err(ch, B), 0, 100)
BKC = principle.BP_KAYS_CRAWFORD
VAR = [("none", 0.0), ("V1", B1), ("V0", BKC)]
say(f"3. DESIGNATED CASE channel Re_tau 186.3: B = {B1:.2f} (V1).  V0 (Kays-Crawford, no fit): B = {BKC:.1f}")
s0 = rans1d.solve(principle.closure(C), "channel", ch.Re_tau); s1 = rans1d.solve(principle.closure({**C, "Bp": B1}), "channel", ch.Re_tau)
sK = rans1d.solve(principle.closure({**C, "Bp": BKC}), "channel", ch.Re_tau)
say("   U+ at y+:       " + " ".join(f"{y:>6.0f}" for y in (10, 20, 30, 50, 100, 186)))
for lab, s in (("DNS", None), ("none", s0), ("V1", s1), ("V0", sK)):
    say(f"   {lab:14s}" + " ".join(f"{(np.interp(y, ch.yp, ch.U) if s is None else np.interp(y, s['yp'], s['U'])):6.2f}" for y in (10, 20, 30, 50, 100, 186)))
say("   The a-priori buffer-layer fit asks for B ~ 23, but the drag only for ~5: the model's low-Re")
say("   buffer-layer deficit (-0.6 in U+ at y+ 20-30) is mostly paid back in the outer layer (+0.5 at")
say("   the centre), so fixing the buffer layer alone (V0) over-shoots the drag.")
say("")

# ---------------------------------------------------------------- 4. scorecard, held out
say("4. HELD OUT: scorecard flows (channels read with their own grid), drag error")
say(f"{'flow':16s} {'header-Re (old)':>15s} " + " ".join(f"{l:>8s}" for l, _ in VAR))
for p in NEW:
    o = ([q for q in OLD.values() if q.geometry == "channel" and abs(q.yp[-1] - p.yp[-1]) < 1e-9][0]
         if p.geometry == "channel" else OLD[p.name])
    old = f"{100*cf_err(o,0):+14.1f}%"
    say(f"{p.name:16s} {old:>15s} " + " ".join(f"{100*cf_err(p,B):+7.1f}%" for _, B in VAR))
say("ZPG boundary layer and Couette: p+ = 0, unchanged by construction (scorecard log stands).")
say("")

# ---------------------------------------------------------------- 5. pipe at Re_tau 180 and 495 (rotating-pipe DNS, N = 0)
say("5. HELD OUT: pipe, Xiao et al. 2024 (N = 0), solved at the DNS Re_b; error in lambda")
summ = _numeric_rows(ROOT / "data" / "rotating_pipe_dns" / "summary_all_cases.dat")
for row in summ[(summ[:, 2] == 0)][:2]:
    Reb, lam = row[8], row[11] * 1e-3
    res = []
    for _, B in VAR:
        cl = principle.closure({**C, "Bp": B} if B else C)
        Re = brentq(lambda R: 2 * R * rans1d.solve(cl, "pipe", R)["Ub"] - Reb, 50, 3000, xtol=1e-6)
        res.append(8 / rans1d.solve(cl, "pipe", Re)["Ub"] ** 2 / lam - 1)
    say(f"   Re_tau {row[9]:6.1f}  Re_b {Reb:7.0f}  lambda {lam:.5f}: " + " ".join(f"{l} {100*e:+.1f}%" for (l, _), e in zip(VAR, res)))
say("")

# ---------------------------------------------------------------- 6. supersonic channels and pipes
say("6. HELD OUT: supersonic isothermal-wall channels and pipes (Modesti & Pirozzoli), step A (DNS")
say("   density and viscosity) and step B (temperature predicted), C_f error at the DNS Re_b")
D = ROOT / "data" / "compressible_dns"
CASES = [("supchan_CH15A", "channel", 1.5), ("supchan_CH15B", "channel", 1.5), ("supchan_CH15C", "channel", 1.5),
         ("supchan_CH3", "channel", 3.0), ("suppipe_P15A", "pipe", 1.5), ("suppipe_P15B", "pipe", 1.5),
         ("suppipe_P15C", "pipe", 1.5), ("suppipe_P3", "pipe", 3.0)]
def load_c(name, geo):                                   # as validation/turbmom_compressible.py
    a = _numeric_rows(D / f"{name}.dat")
    eta, U, T, mu = a[:, 0], a[:, 3], a[:, 11], a[:, 12]
    rho = a[:, 10] ** 2 if geo == "channel" else a[:, 10]
    e = np.r_[0.0, eta, 1.0] if eta[0] > 0 else np.r_[eta, 1.0]
    pad = lambda v, w0: (np.r_[w0, v, v[-1]] if eta[0] > 0 else np.r_[v, v[-1]])
    return a, e, pad(U, 0.0), pad(rho, 1.0), pad(mu, 1.0)
say(f"{'case':14s} {'Re_tau*':>7s} | step A: " + " ".join(f"{l:>7s}" for l, _ in VAR) + " | step B: " + " ".join(f"{l:>7s}" for l, _ in VAR))
for name, geo, M in CASES:
    a, e, U, rho, mu = load_c(name, geo)
    m, rb = CM.bulk(e, U, rho, geo); Re_t = a[3, 1] / a[3, 0]
    Re_b = 2 * Re_t * m; ub = m / rb; cfd = 2 / (rb * ub**2)
    eA = [CM.solve_props(Re_b, e, rho, mu, geo, const={"Bp": B} if B else None)["Cf"] / cfd - 1 for _, B in VAR]
    eB = [CM.solve_full(Re_b, M, geo, omega=0.683, const={"Bp": B} if B else None)["Cf"] / cfd - 1 for _, B in VAR]
    say(f"{name:14s} {Re_t*np.sqrt(rho[-1])/mu[-1]:7.0f} | " + "        " + " ".join(f"{100*x:+6.1f}%" for x in eA)
        + " |         " + " ".join(f"{100*x:+6.1f}%" for x in eB))
say("")

# ---------------------------------------------------------------- 7. annulus
def annulus(eps, Re_b, B, n=4000):
    """validation/turbmom_annulus.py, circumference form (r/r_wall)^q, with the optional p+ term:
    p+ of each wall = d(tau/tau_w)/dy+ at that wall."""
    nu = 1.0 / Re_b; ri = eps if np.isfinite(eps) else 1e6; ro = ri + 2.0
    y = 1 - np.cos(np.linspace(0, np.pi, n)); r = ri + y
    def profile(G, Cc):
        tau = -0.5 * G * r + Cc / r
        twi, two = abs(tau[0]), abs(tau[-1]); j0 = np.argmin(np.abs(tau))
        ni = np.arange(n) <= j0; d = np.where(ni, y, 2 - y); tw = np.where(ni, twi, two)
        t = np.maximum(np.abs(tau) / np.maximum(tw, 1e-30), 1e-12)
        ww = np.where(ni, r / ri, r / ro)
        Aeff = A0
        if B:
            ppi = (t[1] - t[0]) / ((y[1] - y[0]) * np.sqrt(twi) / nu)
            ppo = (t[-2] - t[-1]) / ((y[-1] - y[-2]) * np.sqrt(two) / nu)
            Aeff = np.where(ni, principle.damping_A(A0, B, ppi), principle.damping_A(A0, B, ppo))
        l = K * d * (1 - np.exp(-d * np.sqrt(tw) / nu * np.sqrt(t) / Aeff)) * t**P0 * ww**Q
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        return np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(r))]), tau
    def res(x):
        U, _ = profile(*x); return [U[-1] * 100, np.trapezoid(U * r, r) / np.trapezoid(r, r) - 1.0]
    tw0 = (188 / Re_b) ** 2; G0 = 2 * tw0
    sol, _, ier, _ = fsolve(res, [G0, 0.5 * G0 * (ri + 1) ** 2], xtol=1e-13, full_output=True)
    _, tau = profile(*sol)
    ok = ier == 1 or max(abs(np.array(res(sol)))) < 1e-6
    return np.sqrt(abs(tau[0])) * Re_b, np.sqrt(abs(tau[-1])) * Re_b, ok
say("7. HELD OUT: annulus. Zhao et al. (Re_b = 3000 on the half gap), Re_tau error inner / outer")
for eps, (Di, Do) in {np.inf: (188, 188), 2.0: (193, 183), 1.0: (198, 183), 0.2: (230, 182)}.items():
    rr = [annulus(eps, 3000.0, B) for _, B in VAR]
    say(f"   eps {eps:4.1f}: " + " | ".join(f"{l} {100*(ri/Di-1):+5.1f}% / {100*(ro/Do-1):+5.1f}%" + ("" if ok else " (nc)") for (l, _), (ri, ro, ok) in zip(VAR, rr)))
say("   Orlandi, Soldati & Pirozzoli 2025 (R_b = 5000), C_f error inner / outer, and the ratio")
T = _numeric_rows(ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")
say(f"   {'r_i/gap':>7s} " + " ".join(f"{l + ': Cf_i   Cf_o  ratio':>26s}" for l, _ in VAR))
agg = {l: [] for l, _ in VAR}
for ri_, al, Rb, Ci, Co in T:
    cells = []
    for l, B in VAR:
        a_, b_, ok = annulus(2 * ri_, Rb / 2, B)
        ci = 2 * (a_ / (Rb / 2)) ** 2; co = 2 * (b_ / (Rb / 2)) ** 2
        e3 = (ci / Ci - 1, co / Co - 1, (ci / co) / (Ci / Co) - 1); agg[l].append(e3)
        cells.append(f"{100*e3[0]:+6.1f}% {100*e3[1]:+6.1f}% {100*e3[2]:+6.1f}%" + ("" if ok else "*"))
    say(f"   {ri_:7.3f}  " + "   ".join(cells))
for l, _ in VAR:
    e = np.array(agg[l]) * 100; big = T[:, 0] >= 0.25
    say(f"   {l}: r_i/gap >= 0.25: Cf_i {e[big,0].min():+.1f}..{e[big,0].max():+.1f}%  Cf_o {e[big,1].min():+.1f}..{e[big,1].max():+.1f}%  "
        f"ratio {e[big,2].min():+.1f}..{e[big,2].max():+.1f}%;  all: mean |Cf_i| {np.abs(e[:,0]).mean():.1f}%, mean |Cf_o| {np.abs(e[:,1]).mean():.1f}%")
say("   (* = annulus solve not converged; (nc) likewise)")
Path(__file__).with_suffix(".log").write_text("\n".join(out) + "\n")
