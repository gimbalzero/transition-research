"""D39 check script (D39 closed as a scoped negative; reports/turbmom_derivations.md): consistency checks of the R61
formulas that extend to 2-D at formula level, and sizes of withdrawn readings.

Consistency checks only (not evidence for the law). No solve of the backward-facing step with the new closure.
  A  algebra: chord omega gives the harmonic length; the front-owned length equals unify._lam_sym (algebra only,
     inside the front)
  B  the forcing-set ratio is invariant under t -> -t
  C  parallel identity: the 2-D wall-owned length equals unify.closure_parallel_r60 point by point
  C2 channel with a front at the centre: a milder form of a withdrawn front reading (one grid)
  D  2-D solver: periodic channel Re_tau 550 with the 2-D rule (rans2d + r61_2d.R61Wall2D) vs rans1d R61, two grids
  E  boundary layer: on R61's own ZPG march (scorecard 'r61' settings) the 2-D formulas reproduce
     bl.stress_length_nut; U_I front = delta99; the local v_E vs the march's smoothed v_E (window mean)
  F  every marched R61 row has min(tau_F/tau_w, 1) = 1 (ZPG: dp/dx = 0; APG: sign of dU_e/dx in the LES data)
  G  exact consequences at separation (tau_w = 0) and in reverse flow, both readings of the cap
Run: python validation/turbmom_d39_step_rule.py > validation/turbmom_d39_step_rule.log
"""
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import bl, rans1d, unify  # noqa: E402
from turbmom import r61_2d as M  # noqa: E402
from turbmom import rans2d as R  # noqa: E402
from turbmom import scorecard as SC  # noqa: E402

RE = 550.0
OK = lambda b: "PASS" if b else "FAIL"  # noqa: E731


def part_A():
    print("A. algebra")
    d1, d2 = sp.symbols("d1 d2", positive=True)
    om = d2 / (d1 + d2)
    print(f"   d_o * omega_chord - d1 d2/(d1+d2) = {sp.simplify(d1 * om - d1 * d2 / (d1 + d2))}  (sympy)")
    a, Y = sp.symbols("a Y", positive=True)
    e = sp.simplify((Y - a) * (Y + a) / (2 * Y) - (Y - a) * ((Y + a) / (2 * Y)))
    print(f"   plane jet: R52's omega (Yv+a)/(2Yv) is the chord omega with d_o = Yv-a, d_opp = Yv+a: residual {e}")
    rng = np.random.default_rng(1)
    Yv = 2.0 + rng.random(200); a = rng.random(200) * Yv; th = rng.random(200) * 1.2
    l1 = unify._lam_sym(a, Yv, th, 0.0, M.KAPPA, M.P)
    l2 = M.front_owned_length(Yv - a, th, M.omega_chord(Yv - a, Yv + a))
    print(f"   max |front_owned_length - unify._lam_sym| over 200 random points = {np.max(np.abs(l1 - l2)):.1e}"
          f"  {OK(np.max(np.abs(l1 - l2)) < 1e-14)}")


def part_B():
    print("B. orientation invariance of the forcing-set ratio")
    rng = np.random.default_rng(2)
    d = rng.random(100); tw = rng.normal(size=100); g = rng.normal(size=100)
    r1 = M.forcing_ratio(d, tw, g, "abs"); r2 = M.forcing_ratio(d, -tw, -g, "abs")
    c1 = M.forcing_ratio(d, tw, g, "clip"); c2 = M.forcing_ratio(d, -tw, -g, "clip")
    print(f"   max change under t -> -t: abs {np.max(np.abs(r1 - r2)):.1e}, clip {np.max(np.abs(c1 - c2)):.1e}")


def part_C():
    print("C. parallel identity (wall units, nu = 1, tau_w = 1): 2-D wall-owned length vs unify.closure_parallel_r60")
    for geo in ("channel", "couette"):
        yp = rans1d.grid(RE); eta = yp / RE
        tau = np.ones_like(eta) if geo == "couette" else 1 - eta
        S = np.abs(np.sin(3 * eta)) + 0.1                       # any shear: the identity is in l
        f = unify.closure_parallel_r60()
        nut1 = f(yp, eta, S, dict(geometry=geo, tau=tau))
        dpt = 0.0 if geo == "couette" else -1.0 / RE           # dp/dx in wall units (h = Re_tau)
        l2 = M.wall_owned_length(yp, 1.0, dpt, 1.0, 1.0)
        nut2 = l2**2 * S
        m = eta < 1 - 1e-12                                     # the centre point: R61 floors tau at 1e-12
        rel = np.max(np.abs(nut2[m] - nut1[m]) / np.maximum(nut1[m], 1e-300))
        print(f"   {geo:8s}: max relative difference in nu_t (excluding eta = 1) = {rel:.1e}  {OK(rel < 1e-12)};"
              f" at eta = 1: R61 {nut1[~m][0]:.2e}, 2-D {nut2[~m][0]:.2e} (tau floor 1e-12 vs clip 0)")


def part_C2():
    print("C2. channel with a front placed at the centre (a milder form of the withdrawn ray-maximum front, which put")
    print("    s_F at the first 0.99 U_c cell, before the centre, with l = 0 beyond): v_E = 0, omega = 1 - eta,")
    print("    l = kappa D y min((1-eta)^p, 1-eta); C_f change against R61 (rans1d, default grid, one grid only)")
    base = unify.closure_parallel_r60({"q": 0.3524})

    def lit(yp, eta, S, ctx):
        tau = np.minimum(np.maximum(ctx["tau"], 1e-12), 1.0)
        D = 1.0 - np.exp(-yp * np.sqrt(tau) / M.A)
        l = M.KAPPA * D * yp * np.minimum(tau ** M.P, np.clip(1.0 - eta, 0.0, 1.0))
        return l**2 * np.abs(S)
    for Re in (550.0, 2000.0, 5200.0):
        c0 = 2 / rans1d.solve(base, "channel", Re)["Ub"] ** 2
        c1 = 2 / rans1d.solve(lit, "channel", Re)["Ub"] ** 2
        print(f"   Re_tau {Re:6.0f}: C_f R61 {c0:.6f}, centre front {c1:.6f} ({c1 / c0 - 1:+.4f})")


def run_channel(ny, y1p):
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    s = R.Solver(np.linspace(0, 0.4, 5), yf, nu=1 / RE, S=R.Side.uniform(4, R.WALL), N=R.Side.uniform(4, R.WALL),
                 periodic_x=True, fx=1.0, closure=M.R61Wall2D(), nut_relax=0.5)
    it = s.solve(iters=3000, tol=1e-10, anderson=8)
    Ub = np.sum(s.cell_u()[1] * s.dy) / 2
    yc = 0.5 * (yf[1:] + yf[:-1])
    pts = np.concatenate([[0.0], (yc[yc < 0] + 1) * RE, [RE]])
    g = s.grads()
    sxy = g["dudy"] + g["dvdx"]
    low = yc < 0
    own_ok = bool(np.all(sxy[:, low] > 0) and np.all(sxy[:, ~low] < 0))   # no sign change between foot and point
    return 2 / Ub**2, it, s.history[-1][0], pts, own_ok


def part_D():
    print("D. rans2d periodic channel, Re_tau 550, 2-D rule (wall-owned branch, omega = 1) vs rans1d R61")
    f = unify.closure_parallel_r60({"q": 0.3524})
    c0 = 2 / rans1d.solve(f, "channel", RE)["Ub"] ** 2
    print(f"   rans1d R61 default grid C_f = {c0:.6f}")
    print(f"   {'cells':>5} {'y1+':>5} {'iters':>5} {'C_f 2-D':>9} {'vs 1-D default':>14} {'C_f 1-D same pts':>16}"
          f" {'2-D vs same pts':>15} {'residual':>9} {'ownership':>9}")
    out = []
    for ny, y1 in [(96, 0.5), (192, 0.25)]:
        c2, it, res, pts, own = run_channel(ny, y1)
        cs = 2 / rans1d.solve(f, "channel", RE, yp=pts)["Ub"] ** 2
        out.append(c2)
        print(f"   {ny:5d} {y1:5.2f} {it:5d} {c2:9.6f} {c2 / c0 - 1:+14.4f} {cs:16.6f} {c2 / cs - 1:+15.4f}"
              f" {res:9.1e} {'ok' if own else 'CHANGE':>9}")
    print(f"   grid change 96 -> 192: {out[1] / out[0] - 1:+.4f} (2% rule: {OK(abs(out[1] / out[0] - 1) < 0.02)})")


def part_E():
    print("E. boundary layer: R61's ZPG march (scorecard 'r61': beta 0.390604, geometric W, forcing set, dx 0.02)")
    B, y, u0, s0, l0, nut0 = SC._zpg_inflow()
    C = SC.SG.CONST
    kw = dict(cap=C["c"], kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5)
    beta = M.BETA_R61
    r = bl.march(u0, nut0, y, 2200.0, closure="stress_length", closure_kw=dict(kw), dx_frac=0.02,
                 r60_beta=beta, r60_geometric=True, record=[2001.0])
    xs, Rt = r["x"], r["Re_theta"]
    win = (Rt >= 1800) & (Rt <= 2200)
    idx = np.flatnonzero(win)
    # same deterministic march again, profiles stored at every step of the window
    r2 = bl.march(u0, nut0, y, 2200.0, closure="stress_length", closure_kw=dict(kw), dx_frac=0.02,
                  r60_beta=beta, r60_geometric=True, record_x=list(xs[max(idx[0] - 1, 0):idx[-1] + 1]))
    det = np.max(np.abs(r2["cf"] - r["cf"]))
    print(f"   march repeated: max |dC_f| between the two runs = {det:.1e} (deterministic)")
    # E1: formula identity at Re_theta 2001
    pr = r["profiles"][2001.0]
    k = int(np.argmax(Rt >= 2001.0))
    c = float(r["c_eff"][k - 1])                       # the cap active during that step
    u, nut = pr["u"], pr["nut"]
    nut_r61 = bl.stress_length_nut(y, u, nut, cap=c, kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5, tau_forcing=0.0)
    S = np.gradient(u, y); tw = S[0]
    d99 = bl.delta99(y, u)
    om = M.omega_chord(y, np.maximum(c * d99 - y, 0.0))
    l2 = M.wall_owned_length(y, tw, 0.0, om, 1.0, kappa=C["kappa"], p=C["p"], A=C["A"])
    nut2 = l2**2 * np.abs(S)
    rel = np.max(np.abs(nut2 - nut_r61)) / np.max(nut_r61)
    print(f"   E1 Re_theta 2001: c_eff = {c:.4f}; max |nu_t(2-D formulas) - nu_t(bl.stress_length_nut)| / max nu_t"
          f" = {rel:.1e}  {OK(rel < 1e-12)}")
    # E1b: labelled alternative (not frozen): interpolated front; D39 freezes the grid-point front (R61 cap code)
    d99i = bl._delta99_interp(y, u)
    l3 = M.wall_owned_length(y, tw, 0.0, M.omega_chord(y, np.maximum(c * d99i - y, 0.0)), 1.0,
                             kappa=C["kappa"], p=C["p"], A=C["A"])
    nut3 = l3**2 * np.abs(S)
    print(f"   E1b interpolated delta99 {d99i:.6g} vs grid-point {d99:.6g} ({d99i / d99 - 1:+.2e}); max |nu_t(interp."
          f" front) - nu_t(R61)| / max nu_t = {np.max(np.abs(nut3 - nut_r61)) / np.max(nut_r61):.1e}")
    # E2 (near-tautological: p = 0 across the layer, P0 = U_e^2/2 by construction): U_I front with uniform pressure across the layer (the march's pressure) is delta99
    Ue = u[-1]; P0 = 0.5 * Ue**2; p = np.zeros_like(u)
    UI = M.inviscid_velocity(p, P0)
    j = int(np.argmax(~M.inside_front(u, p, P0)))
    print(f"   E2 U_I/U_e - 1 = {np.max(np.abs(UI / Ue - 1)):.1e}; first point outside the 99% front y = {y[j]:.6g},"
          f" delta99 (bl) = {d99:.6g}  {OK(y[j] == d99)}")
    # E3: local v_E (no smoothing) against the march's smoothed v_E over the beta window
    xr = sorted(r2["x_rec"]); prs = [r2["x_rec"][q] for q in xr]
    Q = np.array([bl._flux99(y, q["u"]) for q in prs]); X = np.array(xr)
    um = []
    for q in prs:
        tfl = np.abs((1.0 + q["nut"]) * np.gradient(q["u"], y)); di = bl._delta99_interp(y, q["u"])
        um.append(np.sqrt(tfl[y < di].max()))
    um = np.array(um)
    raw = np.diff(Q) / np.diff(X) / um[1:]
    filt = r["vE_um"][win]
    print(f"   E3 v_E/u_m over Re_theta 1800-2200: local (unsmoothed) mean {raw.mean():.4f} (step scatter sd"
          f" {raw.std():.4f}, n {len(raw)}); march smoothed mean {filt.mean():.4f}; ratio - 1 = "
          f"{raw.mean() / filt.mean() - 1:+.4f}")
    dd = np.diff([bl._delta99_interp(y, q["u"]) for q in prs]) / np.diff(X)
    print(f"   E4 front slope d(delta99)/dx in the window: {dd.mean():.4f}; per-arc vs per-x entrainment factor"
          f" sqrt(1 + slope^2) - 1 = {np.sqrt(1 + dd.mean()**2) - 1:.1e}")
    print(f"   Reduction tolerance carried into lambda_E (beta re-fixed with the local v_E would change by "
          f"{filt.mean() / raw.mean() - 1:+.4f})")


def part_F():
    print("F. marched R61 rows: is min(tau_F/tau_w, 1) = 1 everywhere? (tau_F/tau_w = 1 + y dp/dx/tau_w)")
    print("   ZPG: dp/dx = 0 exactly, ratio = 1 at every y.")
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(SC.ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
        x, Ue = d["x"], d["Ue"]
        m = (x >= 347.0) & (x <= 2300.0)
        dU = np.diff(Ue[m])
        print(f"   {case}: LES U_e points x 347-2300: {m.sum()}, dU_e/dx > 0 on {np.sum(dU > 0)} intervals"
              f" (max +{max(dU.max(), 0):.1e} per interval); U_e falls by {Ue[m][0] - Ue[m][-1]:.4f}")


def part_G():
    print("G. exact consequences of R61's wall factor where tau_w <= 0 (illustrative numbers, nu = 1/36000)")
    nu = 1 / 36000.0
    d = np.array([0.001, 0.01, 0.03, 0.1, 0.3, 1.0])
    for tw, g, lab in [(1e-30, 0.02, "tau_w -> 0+ (separation)"), (-5e-4, 0.02, "reverse flow, dp/dx > 0"),
                       (5e-4, -0.02, "attached, favourable")]:
        for mode in ("clip", "abs"):
            th = M.forcing_ratio(d, tw, g, mode)
            D = M.damping(d, tw, th, nu)
            print(f"   {lab:27s} {mode:4s}: th = " + " ".join(f"{t:.3f}" for t in th)
                  + " | D = " + " ".join(f"{q:.3f}" for q in D))
    print(f"   zero of the forcing set in reverse flow: d0 = |tau_w|/|dp/dx| = {5e-4 / 0.02:.3f} H"
          f" for C_f = -1e-3, dC_p/dx = 0.04/H (illustrative)")
    print(f"   tau_w = 0 exactly: D = {float(M.damping(0.5, 0.0, 1.0, nu)):.1f} on the whole foot-normal line")


if __name__ == "__main__":
    print("D39 (closed negative): consistency checks of the R61 formulas that extend to 2-D; no step solve")
    for fpart in (part_A, part_B, part_C, part_C2, part_D, part_E, part_F, part_G):
        fpart()
