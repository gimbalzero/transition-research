"""Validation report for the blunt-cone Navier-Stokes mean flow (hyptran.nose_flow).

Reads the cached solutions written by validation/nose_flow_solve.py:
    validation/nose_flow_Rn0.5.npz, validation/nose_flow_Rn0.05.npz   (full grid)
    validation/nose_flow_Rn0.5_coarse.npz, ..._Rn0.05_coarse.npz      (half grid)
and prints, for each nose radius:
  * bow shock: stagnation standoff and shape vs Billig (1967)           target ~10 %
  * stagnation pressure vs Rayleigh pitot                               target 1 %
  * stagnation heat flux vs Fay-Riddell                                 target 10-15 %
  * wall pressure downstream vs the Taylor-Maccoll cone value
  * Rn = 0.05 mm, s = 50 mm: U, T profiles vs boundary_layer.similarity_profile
  * grid refinement (half vs full grid) and Richardson error estimates
  * smoothness of the interpolated second derivatives
Usage:  python validation/nose_flow_check.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from hyptran import nose_flow as nf  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
M1, P1, T1, TW = 8.08, 448.8, 43.9, 298.0


def stag_quantities(mf):
    s, pw, qw, tw = mf.wall()
    # even in s about the axis: fit a + b s^2 over the first cells
    k = 4
    A = np.vstack([np.ones(k), s[:k] ** 2]).T
    p0 = np.linalg.lstsq(A, pw[:k], rcond=None)[0][0]
    q0 = np.linalg.lstsq(A, qw[:k], rcond=None)[0][0]
    return p0, q0


def shock_standoff(mf, which="mid"):
    raw = mf.shock_mid_raw if which == "mid" else mf.shock_up_raw
    s = mf.gd.s_c
    A = np.vstack([np.ones(4), s[:4] ** 2]).T
    return np.linalg.lstsq(A, raw[:4], rcond=None)[0][0]


def wall_p_at(mf, sq):
    s, pw, qw, tw = mf.wall()
    return np.interp(sq, s, pw) * P1 / mf.edge.p


def bl_compare(mf, s0, prof):
    """Max |U - U_sim| and |T - T_sim| (units of the reference edge values) for
    n < 1.5 delta99, with eta = n / L, L = sqrt(nu_e s / (3 U_e))."""
    e = mf.edge
    L = np.sqrt(e.nu * s0 * mf.l0 / (3 * e.U)) / mf.l0
    y99 = prof.y99 * L
    n = np.linspace(0, 1.5 * y99, 300)
    m = mf.fields(s0, n)
    Us, _, _, Ts, _, _ = prof.mean(n / L)
    dU = np.abs(m["U"] - Us).max()
    dT = np.abs(m["T"] - Ts).max() / Ts.max()
    # boundary-layer thickness of the NS profile (U = 0.99 U at the local edge)
    Ue = m["U"][np.argmin(np.abs(n - 1.5 * y99))]
    j = np.flatnonzero(m["U"] >= 0.99 * Ue)[0]
    return dict(dU=dU, dT_rel=dT, y99_ns=n[j], y99_sim=y99, Tmax_ns=m["T"].max(), Tmax_sim=Ts.max(),
                Ue_local=Ue, Pw=m["P"][0] * e.rho * e.U**2 / e.p)


def smoothness(mf, s0, nmax):
    n = np.linspace(0, nmax, 800)
    m = mf.fields(s0, n)
    out = {}
    for q in ("U_yy", "T_yy", "U_xx", "T_xy"):
        f = m[q]
        out[q] = np.abs(np.diff(f, 3)).max() / np.abs(f).max()
    return out


def report(Rn):
    fpath = os.path.join(HERE, f"nose_flow_Rn{Rn:g}.npz")
    cpath = os.path.join(HERE, f"nose_flow_Rn{Rn:g}_coarse.npz")
    if not os.path.exists(fpath):
        print(f"\n=== Rn = {Rn} mm: {fpath} missing")
        return
    sols = {"fine": nf.NoseMeanFlow.load(fpath)}
    if os.path.exists(cpath):
        sols["coarse"] = nf.NoseMeanFlow.load(cpath)
    mf = sols["fine"]
    geom, e = mf.geometry, mf.edge
    print(f"\n=================== Rn = {Rn} mm ===================")
    for k, m in sols.items():
        t = m.meta.get("time_s")
        print(f"  {k:6s} grid {m.gd.NI} x {m.gd.NJ} cells"
              + (f", cumulative solve time {float(t):.0f} s" if t is not None else ""))
    print(f"  Re_Rn (free stream) = {mf.freestream['rho1'] * mf.freestream['U1'] * Rn * 1e-3 / mf.gas.mu(T1):.0f}")
    p02 = nf.rayleigh_pitot(M1, 1.0)
    qfr = nf.fay_riddell(M1, P1, T1, TW, Rn * 1e-3, mf.gas)
    dl, Rc, f = nf.billig(M1, Rn, e.shock_angle_deg)
    rows = {}
    for k, m in sols.items():
        p0, q0 = stag_quantities(m)
        rows[k] = dict(standoff_mid=shock_standoff(m, "mid") / dl, standoff_up=shock_standoff(m, "up") / dl,
                       p0=p0 / p02, q0=q0 / qfr, pw20=wall_p_at(m, 20.0), pw50=wall_p_at(m, 50.0),
                       pw60=wall_p_at(m, 60.0))
    r = rows["fine"]
    ok = lambda c: "PASS" if c else "FAIL"
    print("\n  -- stagnation region")
    print(f"  Billig standoff {dl * 1e3:.2f} um; NS shock centre / Billig = {r['standoff_mid']:.3f} "
          f"[{ok(abs(r['standoff_mid'] - 1) < 0.10)}], upstream edge / Billig = {r['standoff_up']:.3f}")
    print(f"  p_stag / p_pitot(Rayleigh) = {r['p0']:.4f}  [{ok(abs(r['p0'] - 1) < 0.01)}, target 1 %]")
    print(f"  q_stag = {r['q0'] * qfr / 1e4:.1f} W/cm^2, Fay-Riddell {qfr / 1e4:.1f} W/cm^2, ratio {r['q0']:.3f}"
          f"  [{ok(abs(r['q0'] - 1) < 0.15)}, target 10-15 %]")
    print("\n  -- bow-shock shape (normal distance n_s, shock centre) vs Billig")
    worst = 0.0
    for sr in (0.25, 0.5, 1.0, 1.5, 2.0, 3.0):
        sq = sr * Rn
        nb = nf.billig_normal_distance(geom, M1, e.shock_angle_deg, [sq])[0]
        nm = np.interp(sq, mf.gd.s_c, mf.shock_mid_raw)
        worst = max(worst, abs(nm / nb - 1)) if sr <= 2.0 else worst
        print(f"   s/Rn = {sr:4.2f}: n_s/Rn = {nm / Rn:.4f}, Billig {nb / Rn:.4f}, ratio {nm / nb:.3f}")
    print(f"  max deviation for s/Rn <= 2: {100 * worst:.1f} %  [{ok(worst < 0.10)}]")
    for sq in (10.0, 30.0, 60.0):
        nb = nf.billig_normal_distance(geom, M1, e.shock_angle_deg, [sq])[0]
        nm = np.interp(sq, mf.gd.s_c, mf.shock_mid_raw)
        ns, dns = mf.shock(sq)
        print(f"   s = {sq:4.0f} mm: shock centre n = {nm:.3f} mm (Billig {nb:.3f}), upstream edge {float(ns):.3f},"
              f" dn_s/ds = {float(dns):.4f} (sharp-cone tan(beta-theta) = "
              f"{np.tan(np.radians(e.shock_angle_deg) - geom.thc):.4f})")
    print("\n  -- surface pressure / Taylor-Maccoll cone pressure")
    s, pw, qw, tw = mf.wall()
    for sq in (2, 5, 10, 20, 30, 40, 50, 60):
        print(f"   s = {sq:3d} mm: p_w/p_TM = {wall_p_at(mf, sq):.4f}")
    print("   (a few per cent above 1 far downstream is the viscous-interaction pressure:"
          f" chi = Me^3 sqrt(C/Re_x) = {e.M**3 * np.sqrt(0.8 / (e.U * 0.05 / e.nu)):.2f} at 50 mm)")
    prof = similarity_profile(e.M, e.T, TW, mf.gas)
    print("\n  -- boundary layer vs similarity_profile (sharp cone, x = s)")
    for s0 in (20.0, 50.0):
        for k, m in sols.items():
            b = bl_compare(m, s0, prof)
            print(f"   s = {s0:.0f} mm [{k:6s}]: max|U-U_sim| = {b['dU']:.4f}, max|T-T_sim|/T_max = {b['dT_rel']:.4f},"
                  f" T_max {b['Tmax_ns']:.3f} vs {b['Tmax_sim']:.3f}, d99 {b['y99_ns']:.3f} vs {b['y99_sim']:.3f} mm,"
                  f" U_e(local) {b['Ue_local']:.4f}, p_w/p_ref {b['Pw']:.4f}")
            if k == "fine" and s0 == 50.0:
                rows["fine"]["bl50"] = b
    if Rn <= 0.05:
        b = rows["fine"]["bl50"]
        print(f"  Rn=0.05 at s=50: U within {100 * b['dU']:.1f} %, T within {100 * b['dT_rel']:.1f} %"
              f"  [{ok(b['dU'] < 0.05 and b['dT_rel'] < 0.05)}, target: a few per cent]")
    if "coarse" in rows:
        print("\n  -- grid refinement (half grid -> full grid; Richardson error of the full grid, p = 2)")
        c = rows["coarse"]
        for key, lab in (("standoff_mid", "standoff/Billig"), ("p0", "p_stag/p_pitot"),
                         ("q0", "q_stag/q_FR"), ("pw20", "p_w(20)/p_TM"), ("pw50", "p_w(50)/p_TM"),
                         ("pw60", "p_w(60)/p_TM")):
            fv, cv = r[key], c[key]
            print(f"   {lab:16s}: coarse {cv:.4f}  fine {fv:.4f}  change {100 * (fv - cv) / fv:+.2f} %"
                  f"  est. fine error {100 * (fv - cv) / 3 / fv:+.2f} %")
    print("\n  -- smoothness of interpolated derivatives (max |3rd difference| / max |f| on 800 pts)")
    for s0 in (1.0 if Rn > 0.1 else 0.2, 20.0, 50.0):
        ns, _ = mf.shock(s0)
        sm = smoothness(mf, s0, 0.8 * float(ns))
        print(f"   s = {s0:5.1f} mm, n < 0.8 n_s: " + ", ".join(f"{k} {v:.1e}" for k, v in sm.items()))


if __name__ == "__main__":
    for Rn in (0.5, 0.05):
        report(Rn)
