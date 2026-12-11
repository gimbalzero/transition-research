"""D43: assumption tests for a two-layer description of the recovery region behind the step, and the shear-layer
side of the ownership question (reports/turbmom_derivations.md, D43). Data only: no solver is run.

Parts (all declared in D43 section 4 before computing; the hump part before its PIV profiles were opened):
  E   algebra of the exact split l/(kappa y) = Sigma^(1/2)/Phi_m (sympy) and the reduction statement E4.
  S-a inner-layer markers on Driver & Seegmiller (1985) alpha = 0 after reattachment (ledger #45), with upstream
      controls, the Pitot log-slope check at x/H -4 and 36, and a flat-plate growth yardstick.
  S-b the separated shear layer x/H 1-6 (ledger #40, #46): R61's own wall factors on measured wall data (floor, lip
      foot, roof), width scaling against Mehta (1991) mixing layers, profile shape.
  H   the same on the NASA hump (Greenblatt et al. 2006, 2-D PIV): recovery x/c 1.2, 1.3; shear layer 0.8-1.0.
Run: python validation/turbmom_d43_recovery_layer.py > validation/turbmom_d43_recovery_layer.log
"""
import csv
import os
import sys
import time

import warnings

import numpy as np
import sympy as sp

warnings.filterwarnings("ignore", category=RuntimeWarning)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
from turbmom.principle import CONST  # noqa: E402
from turbmom import rans2d_curv as RC  # noqa: E402

KAPPA, A_PLUS, P_EXP, C_EFF = CONST["kappa"], CONST["A"], CONST["p"], CONST["c"]
RE_H = 36000.0
X_R = 6.26
UE_REF = {float(r["x_H"]): float(r["Ue_Uref"]) for r in csv.DictReader(
    l for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data",
                                 "backstep_driver1985_profiles", "stations.csv")) if not l.startswith("#"))
          if r["alpha"] == "0"}
DS = os.path.join(HERE, "..", "data", "backstep_driver1985_profiles")
HUMP = os.path.join(HERE, "..", "data", "hump_greenblatt2006")
MEHTA = os.path.join(HERE, "..", "data", "mixing_layer_mehta1991")
T0 = time.time()


def tick(msg):
    print(f"[{time.time() - T0:6.1f} s] {msg}", file=sys.stderr)


def rows_csv(path):
    with open(path) as f:
        return list(csv.DictReader([l for l in f if not l.startswith("#")]))


def slope_e1(y, u):
    h1, h2 = y[1:-1] - y[:-2], y[2:] - y[1:-1]
    return (h1**2 * u[2:] - h2**2 * u[:-2] + (h2**2 - h1**2) * u[1:-1]) / (h1 * h2 * (h1 + h2))


def slope_e2(y, u):
    out = np.empty(len(y) - 2)
    for k in range(1, len(y) - 1):
        a, b = max(0, k - 2), min(len(y), k + 3)
        out[k - 1] = np.polyfit(y[a:b] - y[k], u[a:b], 2)[1]
    return out


def half_band(y, f, floor_bound=False):
    """Heights where f falls to half its maximum on either side of the peak (linear interpolation). With
    floor_bound, a band that reaches the lowest point takes that point as its lower edge (b is then a lower bound)."""
    k = int(np.argmax(f))
    h = 0.5 * f[k]
    lo = y[0] if floor_bound and np.all(f[:k + 1] >= h) else np.nan
    hi = np.nan
    for i in range(k, 0, -1):
        if f[i - 1] < h <= f[i]:
            lo = y[i - 1] + (h - f[i - 1]) * (y[i] - y[i - 1]) / (f[i] - f[i - 1])
            break
    for i in range(k, len(y) - 1):
        if f[i + 1] < h <= f[i]:
            hi = y[i] + (f[i] - h) * (y[i + 1] - y[i]) / (f[i] - f[i + 1])
            break
    return k, lo, hi


# =============================================================================================== E
def part_e():
    print("=" * 112)
    print("PART E. Exact split and reduction (D43 section 3)")
    uv, S, y, ut, k = sp.symbols("uv S y u_tau kappa", positive=True)
    l = sp.sqrt(uv) / S
    split = sp.sqrt(uv / ut**2) / (k * y * S / ut)
    print(f"  E1: l/(kappa y) - Sigma^(1/2)/Phi_m simplifies to {sp.simplify(l / (k * y) - split)}")
    # E2: carried stress with l = kappa y (th = omega = D = 1) gives Phi_m = sqrt(tau/tau_w) = Sigma^(1/2)
    tau = sp.symbols("tau", positive=True)
    S_e2 = sp.sqrt(tau) / (k * y)
    print(f"  E2: with l = kappa y and stress tau: Phi_m = {sp.simplify(k * y * S_e2 / ut)}, "
          f"Sigma^(1/2) = sqrt(tau)/u_tau; both -> 1 as tau -> u_tau^2")
    # E3 (corrected after judge report 1): in a log layer U = u_tau(x) (ln(y u_tau/nu)/kappa + B), the
    # convective part of C, int_0^y d_x(U^2) dy' + U V, is of order y d_x(u_tau^2) ln^2 y, so C/tau_w -> 0.
    x_, nu, B = sp.symbols("x nu B", positive=True)
    utx = sp.Function("u")(x_)
    yy = sp.symbols("yy", positive=True)
    Ul = utx * (sp.log(yy * utx / nu) / k + B)
    conv = sp.integrate(sp.diff(Ul**2, x_), (yy, 0, y))
    V = -sp.integrate(sp.diff(Ul, x_), (yy, 0, y))
    Cc = sp.simplify(conv + Ul.subs(yy, y) * V)
    lead = sp.limit(sp.simplify(Cc / (y * sp.log(y) ** 2)), y, 0)
    print(f"  E3: C_conv/(y ln^2 y) as y -> 0 = {sp.simplify(lead)}  (finite: C = O(y d_x(u_tau^2) ln^2 y),"
          " so C/tau_w -> 0)")
    print("  E2 limit applies for y+ >> A (D -> 1), not at the wall itself")
    print("  E4: parallel rows have d(tau_w)/dx = 0 and attached layers tau_w > 0: no reattachment point exists, so a")
    print("      construction triggered only by a negative-to-positive sign change of tau_w along a wall is absent there.")


# =============================================================================================== data
def ds_profiles():
    out = {}
    rr = rows_csv(os.path.join(DS, "profiles_alpha0.csv"))
    for x in sorted(set(float(r["x_H"]) for r in rr)):
        d = [r for r in rr if float(r["x_H"]) == x]
        a = {k: np.array([float(r[k]) for r in d]) for k in ("y_H", "U", "uu", "vv", "uv")}
        o = np.argsort(a["y_H"])
        out[x] = {k: v[o] for k, v in a.items()}
    return out


def ds_walls():
    cf = [r for r in rows_csv(os.path.join(DS, "cf_table3.csv")) if r["roof_angle_deg"] == "0"]
    cfx = np.array([float(r["x_H"]) for r in cf])
    cfv = np.array([float(r["Cf"]) for r in cf])
    cfu = np.array([float(r["dCf_over_Cf"]) for r in cf])
    cp = [r for r in rows_csv(os.path.join(DS, "cp_table2.csv")) if r["roof_angle_deg"] == "0"]
    side = {w: (np.array([float(r["x_H"]) for r in cp if r["wall"] == w]),
                np.array([float(r["Cp"]) for r in cp if r["wall"] == w])) for w in set(r["wall"] for r in cp)}
    return (cfx, cfv, cfu), side


def cf_at(cft, x):
    cfx, cfv, cfu = cft
    return float(np.interp(x, cfx, cfv)), float(np.interp(x, cfx, cfu))


def dpdx_at(cpt, x):
    """d(P/rho)/dx in U_ref^2/H: half the C_p slope; central difference of the bracketing table points."""
    xs, cs = cpt
    return 0.5 * float(np.interp(x, xs, np.gradient(cs, xs)))


def mehta_ref():
    """l_pk/b_uv of the canonical mixing layer: Mehta 1991, r = 0.5, 0.6, 0.7 (files C01-C03), 8 stations each."""
    vals = []
    for f in ("SHL02_C01.dat", "SHL02_C02.dat", "SHL02_C03.dat"):
        blocks, cur = [], []
        for line in open(os.path.join(MEHTA, f)):
            s = line.split()
            if "LEGEND" in line:
                if cur:
                    blocks.append(cur)
                cur = []
            elif len(s) == 9:
                try:
                    cur.append([float(v) for v in s])
                except ValueError:
                    pass
        if cur:
            blocks.append(cur)
        for b in blocks:
            a = np.array(b)
            a = a[np.argsort(a[:, 0])]
            z, U, uv = a[:, 0], a[:, 1], a[:, 5]
            st = np.abs(uv)
            k, lo, hi = half_band(z, st)
            if not (np.isfinite(lo) and np.isfinite(hi)) or k == 0 or k == len(z) - 1:
                continue
            s1 = slope_e1(z, U)[k - 1]
            s2 = slope_e2(z, U)[k - 1]
            vals.append((f, np.sqrt(st[k]) / abs(s1) / (hi - lo), np.sqrt(st[k]) / abs(s2) / (hi - lo)))
    return vals


# =============================================================================================== S-a
SA_STATIONS = [-2, -1, 6.5, 7, 8, 10, 12, 14, 16, 20, 32]
SA_HEIGHTS = [0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5]


def part_sa(P, cft, cps):
    print("\n" + "=" * 112)
    print("PART S-a. Inner-layer markers after reattachment (D&S alpha = 0; ledger #45). d = y (floor) downstream,")
    print("  d = y - 1 upstream. R = l/(kappa d) (E1), Sig = -uv/u_tau^2, Phi = kappa d dU/dy/u_tau, SigF = -uv/tau_F,")
    print(f"  tau_F = tau_w + d dP/dx. kappa {KAPPA}. Bands: R [0.70, 1.15]; Phi, SigF 1 +- e, e = 0.10 + dCf/Cf (Phi:"
          " 0.10 + dCf/Cf/2). '-' = not evaluable (C_f <= 0 or dCf/Cf >= 0.3).")
    cpt = cps["step_side"]
    edges = {}
    for x in SA_STATIONS:
        p = P[x]
        off = 1.0 if x < 0 else 0.0
        y, U, uv = p["y_H"], p["U"], p["uv"]
        d = y - off
        s1, s2 = slope_e1(y, U), slope_e2(y, U)
        di, uvi = d[1:-1], -uv[1:-1]
        cf, du = cf_at(cft, x)
        ok = cf > 0 and du < 0.3
        ut = np.sqrt(cf / 2) if cf > 0 else np.nan
        ue_r = UE_REF.get(x, 1.0)
        dpdx = dpdx_at(cpt, x)
        X = x - X_R
        u1 = float(np.interp(1.0 + off, y, U))
        dref = 0.37 * X * (u1 * X * RE_H) ** -0.2 if X > 0 else np.nan
        yplus = 0.15 * ut * RE_H if ok else np.nan
        Dp = 1 - np.exp(-yplus / A_PLUS) if ok else np.nan
        print(f"\n  x/H {x:5.1f}: Cf {cf:+.5f} (dCf/Cf {du:.2f}), u_tau {ut:.4f}, dP/dx {dpdx:+.4f}, y+ at d=0.15:"
              f" {yplus:6.0f} (D {Dp:.4f}); delta_ref = {dref:.3f} H (X = {X:.2f})")
        print(f"   {'d':>5} {'R(E1)':>6} {'R(E2)':>6} {'Sig':>6} {'Phi':>6} {'SigF':>6}  {'-uv*1e3':>7}"
              f"   | C_f on local U_e (U_e/U_ref {ue_r:.3f}): {'Sig_e':>6} {'Phi_e':>6} {'SigF_e':>6}")
        mk = {"R": [], "Phi": [], "SigF": [], "SigFe": []}
        Rs = []
        eR = 0.15
        ePhi = 0.10 + du / 2
        eS = 0.10 + du
        for dd in SA_HEIGHTS:
            j = np.where(np.abs(di - dd) < 1e-6)[0]
            if len(j) == 0:
                continue
            j = j[0]
            R1 = np.sqrt(abs(uvi[j])) / abs(s1[j]) / (KAPPA * dd)
            R2 = np.sqrt(abs(uvi[j])) / abs(s2[j]) / (KAPPA * dd)
            if ok:
                Sig = uvi[j] / ut**2
                Phi = KAPPA * dd * s1[j] / ut
                tF = ut**2 + dd * dpdx
                SigF = uvi[j] / tF if tF > 0 else np.nan
                tFe = (ut * ue_r)**2 + dd * dpdx
                SigFe = uvi[j] / tFe if tFe > 0 else np.nan
            else:
                Sig = Phi = SigF = SigFe = np.nan
            mk["SigFe"].append((dd, abs(SigFe - 1) <= eS if ok and np.isfinite(SigFe) else None))
            mk["R"].append((dd, 0.70 <= R1 <= 1 + eR))
            Rs.append(R1)
            mk["Phi"].append((dd, abs(Phi - 1) <= ePhi if ok else None))
            mk["SigF"].append((dd, abs(SigF - 1) <= eS if ok and np.isfinite(SigF) else None))
            f = lambda v: f"{v:6.2f}" if np.isfinite(v) else f"{'-':>6}"
            print(f"   {dd:5.2f} {R1:6.2f} {R2:6.2f} {f(Sig)} {f(Phi)} {f(SigF)}  {1e3 * uvi[j]:7.2f}"
                  f"   |                                {f(Sig / ue_r**2)} {f(Phi / ue_r)} {f(SigFe)}")
        ed = {}
        for kk, lst in mk.items():
            if not lst or lst[0][1] is None:
                ed[kk] = "n/e"
                continue
            top = None
            for dd, inb in lst:
                if inb:
                    top = dd
                else:
                    break
            ed[kk] = "unres" if top is None else f"{top:.2f}"
        resolved = ed["R"] not in ("unres", "n/e") and (ed["Phi"] not in ("unres", "n/e")
                                                        or ed["SigF"] not in ("unres", "n/e"))
        above = [(not inb) and R > 1.15 for (dd, inb), R in zip(mk["R"], Rs) if dd <= 0.6]
        contrary = x > 0 and dref >= 0.3 and len(above) > 0 and all(above)
        oc = ("resolved" if resolved else "CONTRARY to #45" if contrary else
              "unresolved" if ed["R"] == "unres" else "-")
        if oc == "unresolved" and ed["SigF"] not in ("unres", "n/e"):
            oc = "not covered by the declared outcomes (delta_SigF resolved, delta_R not); listed as unresolved"
        edges[x] = (ed, dref, oc)
        print(f"   edges: delta_R {ed['R']}, delta_Phi {ed['Phi']}, delta_SigF {ed['SigF']} (C_f on local U_e:"
              f" {ed['SigFe']})  -> {oc}")
    print("\n  S-a summary (edges in H; 'unres' = lowest evaluable height out of band; n/e = not evaluable):")
    print(f"  {'x/H':>5} {'X=x-xr':>7} {'d_ref':>6} {'d_R':>6} {'d_Phi':>6} {'d_SigF':>6}  outcome (declared rule)")
    for x in SA_STATIONS:
        ed, dref, oc = edges[x]
        print(f"  {x:5.1f} {x - X_R:7.2f} {dref:6.3f} {ed['R']:>6} {ed['Phi']:>6} {ed['SigF']:>6}  {oc}")
    return edges


def part_pitot(cft):
    print("\n  Pitot log-slope check (step-side wall, centre line and z/H = +-2): Phi = kappa dU/d(ln y)/u_tau,")
    print("  local central slopes in ln y; u_tau/U_e = sqrt(Cf/2) U_ref/U_e with U_e/U_ref from the Pitot U_e over the")
    print("  x/H -4 Pitot U_e (A), or from the LDV station table (B: 1.000 at -4, 0.944 at x/H 32 used for 36)")
    rr = rows_csv(os.path.join(DS, "pitot_table4.csv"))
    th = rows_csv(os.path.join(DS, "pitot_theta_ue.csv"))
    ue = {(r["table"], r["profile"]): float(r["Ue_ms"]) for r in th}
    ue_ref = ue[("a", "step_z0")]
    out = {}
    print("  C: C_f taken on the local U_e (u_tau/U_e = sqrt(Cf/2)); the C_f reference velocity is not stated in")
    print("  raw/bakstp2.dat Table 3, so A/B (C_f on U_ref) and C bracket it. '*' = inside the declared band 1 +- e,")
    print("  e = 0.10 + dCf/Cf/2")
    for tab, x, xcf, ldv in (("a", -4, -3.956, 1.0), ("b", 36, 35.994, 0.944)):
        cf, du = cf_at(cft, xcf)
        eb = 0.10 + du / 2
        for prof in ("step_z0", "step_zm2", "step_zp2"):
            d = [r for r in rr if r["table"] == tab and r["profile"] == prof]
            y = np.array([float(r["y_mm"]) for r in d]) / 12.7
            u = np.array([float(r["U_Ue"]) for r in d])
            o = np.argsort(y)
            y, u = y[o], u[o]
            ly = np.log(y)
            sl = slope_e1(ly, u)
            ratA = ue[(tab, prof)] / ue_ref
            for lab, rat in (("A", ratA), ("B", ldv), ("C", 1.0)):
                ute = np.sqrt(cf / 2) / rat
                phi = KAPPA * sl / ute
                sel = (y[1:-1] >= 0.05) & (y[1:-1] <= 0.6)
                yp = y[1:-1] * np.sqrt(cf / 2) * RE_H
                txt = " ".join(f"{a:.2f}:{b:.2f}{'*' if abs(b - 1) <= eb else ' '}"
                               for a, b in zip(y[1:-1][sel], phi[sel]))
                if prof == "step_z0" or lab in ("A", "C"):
                    print(f"   x/H {x:3d} {prof:<8} {lab}: Cf {cf:.5f} Ue/Uref {rat:.3f}  y/H:Phi  {txt}"
                          f"  (y+ {yp[sel].min():.0f}-{yp[sel].max():.0f})")
                out[(x, prof, lab)] = (np.median(phi[sel]), phi[sel].min(), phi[sel].max())
    print("   medians of Phi over y/H 0.05-0.6: " + "; ".join(f"x/H {k[0]} {k[1]} {k[2]} {v[0]:.2f} ({v[1]:.2f}-{v[2]:.2f})"
                                                           for k, v in out.items() if k[2] in ("A", "C") or k[1] == "step_z0"))
    return out


def pitot_delta99(tab, prof):
    rr = [r for r in rows_csv(os.path.join(DS, "pitot_table4.csv")) if r["table"] == tab and r["profile"] == prof]
    y = np.array([float(r["y_mm"]) for r in rr]) / 12.7
    u = np.array([float(r["U_Ue"]) for r in rr])
    o = np.argsort(y)
    y, u = y[o], u[o]
    i = np.where(u >= 0.99)[0]
    if len(i) == 0:
        return float(y[-1]), False
    i = i[0]
    return float(y[i - 1] + (0.99 - u[i - 1]) * (y[i] - y[i - 1]) / (u[i] - u[i - 1])), True


# =============================================================================================== S-b
SB_STATIONS = [1, 1.5, 2, 2.5, 3, 4, 5, 5.5, 6]


def shear_layer(y, U, uv, ymax):
    sel = y < ymax
    y, U, uv = y[sel], U[sel], uv[sel]
    s1, s2 = slope_e1(y, U), slope_e2(y, U)
    st = -uv[1:-1]
    yi = y[1:-1]
    k, lo, hi = half_band(yi, st, floor_bound=True)
    l1 = np.sqrt(np.abs(st)) / np.abs(s1)
    l2 = np.sqrt(np.abs(st)) / np.abs(s2)
    band = (yi >= lo) & (yi <= hi)
    lfun = lambda yy: float(np.interp(yy, yi, l1))
    return dict(k=k, lo=lo, hi=hi, lo_bound=bool(np.all(st[:k + 1] >= 0.5 * st[k])), ypk=yi[k], lpk=l1[k], lpk2=l2[k], lb=np.median(l1[band]), lfun=lfun, yi=yi, l1=l1,
                st=st)


def part_sb(P, cft, cps, mref):
    print("\n" + "=" * 112)
    print("PART S-b. The separated shear layer, x/H 1-6 (D&S alpha = 0; ledger #40, #46)")
    cpt = cps["step_side"]
    # lip foot data
    tw_up = cf_at(cft, -0.804)[0] / 2
    xs, cs = cpt
    dp_up = 0.5 * (float(np.interp(0.0, xs, cs)) - float(np.interp(-0.5, xs, cs))) / 0.5
    d0_up = tw_up / abs(dp_up) if dp_up < 0 else np.inf
    d99_up, f_up = pitot_delta99("a", "step_z0")
    d99_r = max(pitot_delta99("a", "opp_z0")[0], pitot_delta99("b", "opp_z0")[0])
    tw_c = cf_at(cft, -1.0)[0] / 2
    dp_c = dpdx_at(cpt, -1.0)
    ca, cb = float(np.interp(-2.5, xs, cs)), float(np.interp(-0.5, xs, cs))
    dcp = cb - ca
    sec = [tw_c / (abs(dcp + e) / 2 / 2.0) for e in (0.0, 0.009 * np.sqrt(2), -0.009 * np.sqrt(2))]
    print(f"  control for the clip form at x/H -1 (attached; S-a 'resolved' wall-like at d 0.15-0.3): th = clip(1 + d"
          f" dP/dx/tau_w) vanishes beyond d0 = {tw_c / -dp_c:.2f} H with the nominal (np.gradient) slope, {sec[0]:.2f} H"
          f" with the secant over x/H -2.5 to -0.5, and {min(sec[1:]):.2f}-{max(sec[1:]):.2f} H within the C_p spread"
          f" (C_p change {dcp:+.4f} against 0.009 sqrt 2 = 0.0127: magnitude not established). The clip form with the"
          f" nominal slope under-predicts this attached layer, so the lip-foot clip column below is WITHDRAWN")
    print(f"  lip foot (end of the upstream wall): tau_w {tw_up:.5f}, dP/dx {dp_up:+.4f} (C_p x/H -0.5 to 0) ->"
          f" th_up = 0 beyond d0 = {d0_up:.3f} H (clip reading); delta99_up {d99_up:.3f} H"
          f"{'' if f_up else ' (lower bound)'} -> omega_up = 0 beyond c_eff delta99 = {C_EFF * d99_up:.3f} H")
    print(f"  roof: delta99_roof (max of x/H -4, 36 opposite-wall Pitot) {d99_r:.3f} H -> omega_roof = 0 for"
          f" 9 - y > {C_EFF * d99_r:.3f} H, i.e. y < {9 - C_EFF * d99_r:.3f}")
    print("  face (x = 0, 0 < y < 1): no measured wall data -> NOT TESTABLE (declared)")
    print(f"\n  {'x/H':>4} {'y_lo':>5} {'y_pk':>5} {'y_hi':>5} {'l_pk':>6} {'E2-E1%':>6} {'Cf':>9} {'dP/dx':>7}"
          f" {'y0_floor':>8} {'floor':>9} {'dlip_min':>8} {'lip(clip)':>9} {'lip(abs)':>8} {'roof':>6}"
          f" {'lpk/b':>6} {'lb/b':>6} {'q':>5} {'q_y':>5} {'q_lip':>5} {'q_roof':>6}")
    res = {}
    for x in SB_STATIONS:
        p = P[x]
        r = shear_layer(p["y_H"], p["U"], p["uv"], 3.0)
        cf, _ = cf_at(cft, x)
        tw = cf / 2
        dpdx = dpdx_at(cpt, x)
        cfx_, cfv_ = cft[0], cft[1]
        i = int(np.searchsorted(cfx_, x))
        sign_unc = cfv_[i - 1] * cfv_[i] <= 0 and not (x in cfx_)
        if sign_unc:
            y0 = np.nan
            floor = "sign?"
        elif tw < 0 and dpdx > 0:
            y0 = -tw / dpdx
            dcp = float(np.interp(x + 0.5, xs, cs) - np.interp(x - 0.5, xs, cs))
            floor = ("FAIL" if abs(dcp) > 0.009 * np.sqrt(2) else "FAIL(Cp?)") if y0 < r["lo"] else "not test"
        elif tw < 0 and dpdx <= 0:
            y0 = np.inf
            floor = "not test"
        else:
            y0 = (tw / -dpdx) if dpdx < 0 else np.inf
            floor = "FAIL" if y0 < r["lo"] else "not test"
        dl = np.hypot(x, np.array([r["lo"], r["hi"]]) - 1.0)
        dlmin = float(np.min(np.hypot(x, np.clip(np.linspace(r["lo"], r["hi"], 50), None, 1.0) - 1.0)))
        lipc = "FAIL" if dlmin > d0_up else "not test"
        lipa = "FAIL" if dlmin > C_EFF * d99_up else "not test"
        roof = "FAIL" if (9 - r["hi"]) > C_EFF * d99_r else "not test"
        b = r["hi"] - r["lo"]
        q = r["lfun"](r["hi"]) / r["lfun"](r["lo"])
        res[x] = dict(lpk_b=r["lpk"] / b, lb_b=r["lb"] / b, e21=r["lpk2"] / r["lpk"] - 1, r=r,
                      ry=r["lpk"] / (KAPPA * r["ypk"]), rlip=r["lpk"] / (KAPPA * np.hypot(x, r["ypk"] - 1)),
                      rroof=r["lpk"] / (KAPPA * (9 - r["ypk"])), floor=floor, lipc=lipc, lipa=lipa, roof=roof)
        print(f"  {x:4.1f} {r['lo']:5.2f}{'*' if r['lo_bound'] else ' '}{r['ypk']:5.2f} {r['hi']:5.2f} {r['lpk']:6.3f} {100 * res[x]['e21']:+6.1f}"
              f" {cf:+9.5f} {dpdx:+7.4f} {y0:8.3f} {floor:>9} {dlmin:8.3f} {lipc:>9} {lipa:>8} {roof:>6}"
              f" {res[x]['lpk_b']:6.3f} {res[x]['lb_b']:6.3f} {q:5.2f} {r['hi'] / r['lo']:5.2f} {dl[1] / dl[0]:5.2f}"
              f" {(9 - r['hi']) / (9 - r['lo']):6.2f}")
    print("  (FAIL(Cp?) = the C_p change over +-0.5 H is within the stated C_p uncertainty (+-0.009 per point), so the"
          " sign of dP/dx is not established)")
    print("  (* = the half-stress band reaches the lowest LDV point: y_lo is that point and b_uv a lower bound;"
          " 'sign?' = C_f interpolated between table points of opposite sign)")
    m1 = np.array([v[1] for v in mref])
    m2 = np.array([v[2] for v in mref])
    mlo, mhi = min(m1.min(), m2.min()), max(m1.max(), m2.max())
    print(f"\n  Mehta 1991 r = 0.5-0.7, {len(mref)} profiles: l_pk/b_uv E1 {m1.min():.3f}-{m1.max():.3f} (median"
          f" {np.median(m1):.3f}), E2 {m2.min():.3f}-{m2.max():.3f}; by file: " + ", ".join(
              f"{f[6:9]} {np.median([v[1] for v in mref if v[0] == f]):.3f}" for f in sorted(set(v[0] for v in mref))))
    idx = [x for x in SB_STATIONS if x <= 5]
    st = np.array([res[x]["lpk_b"] for x in idx])
    sp_ = np.median(np.abs([res[x]["e21"] for x in idx]))
    wlo, whi = mlo * (1 - sp_), mhi * (1 + sp_)
    inside = [(wlo <= v <= whi) for v in st]
    print(f"  step x/H 1-5: l_pk/b_uv {st.min():.3f}-{st.max():.3f}, max/min x{st.max() / st.min():.2f}; widened Mehta"
          f" range [{wlo:.3f}, {whi:.3f}] (E1/E2 median {100 * sp_:.1f}%); inside at {sum(inside)}/{len(inside)} stations")
    b2 = ("consistent with free-shear width scaling" if all(inside) and st.max() / st.min() <= 1.3 else
          "contrary" if not any(inside) else "mixed")
    print(f"  b2 outcome (declared rule): {b2}")
    for key, name in (("ry", "lower wall y"), ("rlip", "lip distance"), ("rroof", "roof 9 - y")):
        v = np.array([res[x][key] for x in idx])
        print(f"  l_pk/(kappa d), {name:<13}: {v.min():.3f}-{v.max():.3f}, max/min x{v.max() / v.min():.2f}")
    for key in ("floor", "lipc", "lipa", "roof"):
        print(f"  b1 {key:<5}: FAIL at x/H {[x for x in SB_STATIONS if res[x][key] == 'FAIL']}"
              f"{'  (withdrawn, see control)' if key == 'lipc' else ''}"
              f"{'; within C_p spread at ' + str([x for x in SB_STATIONS if res[x][key] == 'FAIL(Cp?)']) if key == 'floor' else ''}")
    return res, (mlo, mhi, wlo, whi)


# =============================================================================================== H
def part_h(mref):
    print("\n" + "=" * 112)
    print("PART H. NASA hump (Greenblatt et al. 2006, 2-D PIV; held back, declared before opening). Units c, U_inf.")
    X, Y = RC.read_plot3d_2d(os.path.join(HERE, "..", "data", "tmr_hump", "hump2newtop_noplenumZ409x109.p2dfmt.gz"))
    xw, yw = X[:, 0], Y[:, 0]

    def wall_dist(px, py):
        sel = np.abs(xw - px) < 0.3
        ax, ay = xw[sel], yw[sel]
        bx, by = ax[1:] - ax[:-1], ay[1:] - ay[:-1]
        t = np.clip(((px - ax[:-1]) * bx + (py - ay[:-1]) * by) / (bx**2 + by**2), 0, 1)
        return float(np.min(np.hypot(ax[:-1] + t * bx - px, ay[:-1] + t * by - py)))

    def load(name, ncol):
        out = []
        for line in open(os.path.join(HUMP, name)):
            s = line.split()
            if len(s) == ncol:
                try:
                    out.append([float(v) for v in s])
                except ValueError:
                    pass
        return np.array(out)

    cf = load("noflow_cf.exp.dat", 3)
    cp = load("noflow_cp.exp.dat", 2)
    cp = cp[np.argsort(cp[:, 0])]
    nu = 1 / 936000.0

    def dpdx(x):
        i = int(np.searchsorted(cp[:, 0], x))
        a, b = max(i - 2, 0), min(i + 2, len(cp) - 1)
        return 0.5 * float(np.polyfit(cp[a:b + 1, 0], cp[a:b + 1, 1], 1)[0])

    def cfx(x):
        return float(np.interp(x, cf[:, 0], cf[:, 1])), float(np.interp(x, cf[:, 0], cf[:, 2]))

    rr = rows_csv(os.path.join(HUMP, "profiles_piv.csv"))
    st = sorted(set(float(r["station"]) for r in rr))
    prof = {}
    for s in st:
        d = [r for r in rr if float(r["station"]) == s]
        a = {k: np.array([float(r[k]) for r in d]) for k in ("x_c", "y_c", "U", "uv")}
        o = np.argsort(a["y_c"])
        a = {k: v[o] for k, v in a.items()}
        a["d"] = np.array([wall_dist(px, py) for px, py in zip(a["x_c"], a["y_c"])])
        prof[s] = a
    print(f"  stations {st}; C_f data gap 0.62-0.75 (README); wall polyline from the TMR grid (j = 1)")
    # H-a
    print("\n  H-a (#45) recovery stations: lowest interior PIV points; R = l/(kappa d) (E1 along y), Sig, Phi")
    out_a = {}
    for s in (1.1, 1.2, 1.3):
        a = prof[s]
        y, U, uv, d = a["y_c"], a["U"], a["uv"], a["d"]
        s1 = slope_e1(y, U)
        di, st_ = d[1:-1], -uv[1:-1]
        c, cu = cfx(s)
        ut = np.sqrt(c / 2) if c > 0 else np.nan
        print(f"   x/c {s}: Cf {c:+.5f} +- {cu:.5f}, u_tau {ut:.4f}, dP/dx {dpdx(s):+.4f}; lowest PIV d = {d[0]:.4f} c"
              f" (y+ {d[0] * ut / nu if c > 0 else np.nan:.0f}), spacing {np.median(np.diff(y)):.4f} c, U(lowest) {U[0]:.3f}")
        rows = []
        dx_ = np.median(np.diff(y))
        near = lambda dd: dd <= d[0] + 2 * dx_ * (1 + 1e-3)   # "within 2 spacings" inclusive; 0.1% tolerance resolves the tie
        for j in range(min(14, len(di))):
            R = np.sqrt(abs(st_[j])) / abs(s1[j]) / (KAPPA * di[j]) if s1[j] > 0 else np.nan
            Sig = st_[j] / ut**2 if c > 0 else np.nan
            Phi = KAPPA * di[j] * s1[j] / ut if c > 0 else np.nan
            rows.append((di[j], R, Sig, Phi, s1[j] > 0, near(di[j])))
            print(f"     d {di[j]:.4f} (d/h {di[j] / 0.128:.3f}): R {R:6.2f}  Sig {Sig:6.2f}  Phi {Phi:6.2f}"
                  f"  -uv {1e3 * st_[j]:.2f}e-3{'' if s1[j] > 0 else '  [slope <= 0, excluded]'}"
                  f"{'  [within 2 PIV spacings of the lowest point, excluded by the declared rule]' if near(di[j]) else ''}")
        out_a[s] = ([r for r in rows if r[4] and np.isfinite(r[1]) and not r[5]],
                    [r for r in rows if r[4] and np.isfinite(r[1])])
    def outcome(which):
        cls = []
        for s in (1.2, 1.3):
            v = out_a[s][which][:2]
            if len(v) < 2:
                cls.append("insufficient")
            elif all(r[1] > 1.27 for r in v):
                cls.append("step-like")
            elif all(0.63 <= r[1] <= 1.27 for r in v):
                cls.append("wall-like")
            else:
                cls.append("mixed")
        tot = ("step-like" if all(c == "step-like" for c in cls) else
               "contrary" if all(c == "wall-like" for c in cls) else "mixed")
        return cls, tot
    cls, tot = outcome(0)
    print(f"   H-a outcome (declared rule: lowest two valid points after the declared exclusion): x/c 1.2 {cls[0]},"
          f" 1.3 {cls[1]} -> {tot}")
    cls2, tot2 = outcome(1)
    print(f"   sensitivity (labelled, not the declared rule): without the 2-spacing exclusion: {cls2} -> {tot2}")
    print("   note: x/c 1.2-1.3 is 0.7-1.5 h past reattachment, the analogue of D&S x/H 7-8 (imported stress), not of x/H 20-32")
    # H-b
    print("\n  H-b (#40, #46) shear-layer stations: band of -uv >= half peak (d < 0.25 c), th_floor zero d0, width ratio")
    mlo = min(min(v[1], v[2]) for v in mref)
    mhi = max(max(v[1], v[2]) for v in mref)
    hres = {}
    for s in (0.65, 0.66, 0.8, 0.9, 1.0, 1.1):
        a = prof[s]
        r = shear_layer(a["d"], a["U"], a["uv"], 0.25)
        c, cu = cfx(s)
        tw, g = c / 2, dpdx(s)
        y0 = -tw / g if (tw < 0 < g) else (tw / -g if (tw > 0 > g) else np.inf)
        floor = "FAIL" if y0 < r["lo"] else "not test"
        b = r["hi"] - r["lo"]
        e21 = r["lpk2"] / r["lpk"] - 1
        hres[s] = dict(lpk_b=r["lpk"] / b, e21=e21, floor=floor)
        print(f"   x/c {s:4.2f}: d_lo {r['lo']:.4f} d_pk {r['ypk']:.4f} d_hi {r['hi']:.4f}  l_pk {r['lpk']:.4f}"
              f" (E2-E1 {100 * e21:+.1f}%)  Cf {c:+.5f}+-{cu:.5f} dP/dx {g:+.4f} d0 {y0:.4f} floor {floor:<8}"
              f" l_pk/b {r['lpk'] / b:.3f}  l_pk/(kappa d_pk) {r['lpk'] / (KAPPA * r['ypk']):.3f}"
              f"  q {r['lfun'](r['hi']) / r['lfun'](r['lo']):.2f} (d ratio {r['hi'] / r['lo']:.2f})")
    sc = [0.8, 0.9, 1.0]
    v = np.array([hres[s]["lpk_b"] for s in sc])
    sp_ = np.median(np.abs([hres[s]["e21"] for s in sc]))
    wlo, whi = mlo * (1 - sp_) * 0.9, mhi * (1 + sp_) * 1.1
    inside = [(wlo <= q <= whi) for q in v]
    b2 = ("consistent with free-shear width scaling" if all(inside) and v.max() / v.min() <= 1.3 else
          "contrary" if not any(inside) else "mixed")
    print(f"   x/c 0.8-1.0: l_pk/b {v.min():.3f}-{v.max():.3f} (x{v.max() / v.min():.2f}); widened Mehta range"
          f" [{wlo:.3f}, {whi:.3f}] (E1/E2 {100 * sp_:.1f}%, PIV 10%): inside {sum(inside)}/3 -> {b2}")
    print(f"   b1 floor (hump surface): FAIL at x/c {[s for s in sc if hres[s]['floor'] == 'FAIL']}")
    return out_a, hres


def part_alpha6(P):
    """D43 section 6 (revised after judge report 1): the alpha = 6 estimator fixed unambiguously, its score on an
    exact log layer, and the alpha = 0 values under it. alpha = 6 data are NOT read here."""
    print("\n" + "=" * 112)
    print("PART A6. Estimator for the alpha = 6 expectation (D43 section 6); alpha = 6 data not read")
    print("  R_lo = sqrt(-uv)/(kappa d max(s_below, s_above)) with one-sided slopes s to the adjacent LDV points (the")
    print("  lower R); R_log = the same estimator applied to an exact log layer U = A ln y on the same three heights;")
    print("  R_rel = R_lo/R_log (an exact log layer with l = kappa y scores R_rel = 1 at every height)")
    def rlog(dm, d0, dp):
        sb, sa = np.log(d0 / dm) / (d0 - dm), np.log(dp / d0) / (dp - d0)
        return (1 / d0) / max(sb, sa)
    for x in (20, 32):
        p = P[x]
        y, U, uv = p["y_H"], p["U"], p["uv"]
        txt = []
        for dd in (0.15, 0.2, 0.3, 0.4):
            k = int(np.argmin(np.abs(y - dd)))
            sb = (U[k] - U[k - 1]) / (y[k] - y[k - 1])
            sa = (U[k + 1] - U[k]) / (y[k + 1] - y[k])
            Rlo = np.sqrt(abs(uv[k])) / (KAPPA * dd * max(sb, sa))
            Rl = rlog(y[k - 1], y[k], y[k + 1])
            txt.append(f"d {dd}: R_lo {Rlo:.2f} R_log {Rl:.2f} R_rel {Rlo / Rl:.2f}")
        print(f"  alpha = 0, x/H {x}: " + "; ".join(txt))
    hp = []
    for dm, d0, dp in ((0.1, 0.15, 0.2), (0.15, 0.2, 0.3), (0.2, 0.3, 0.4), (0.3, 0.4, 0.5)):
        sb, sa = (np.sqrt(d0) - np.sqrt(dm)) / (d0 - dm), (np.sqrt(dp) - np.sqrt(d0)) / (dp - d0)
        r_hp = (0.5 / np.sqrt(d0)) / max(sb, sa)
        hp.append(f"d {d0}: {r_hp / rlog(dm, d0, dp):.2f}")
    print("  normaliser bias: a half-power profile U = A y^(1/2) with l = kappa y exactly (strong-APG limit) scores R_rel "
          + ", ".join(hp) + " on the alpha = 0 grid (an exact log layer scores 1.00)")


def main():
    part_e()
    P = ds_profiles()
    cft, cps = ds_walls()
    part_sa(P, cft, cps)
    part_pitot(cft)
    tick("S-a done")
    mref = mehta_ref()
    part_sb(P, cft, cps, mref)
    tick("S-b done")
    part_h(mref)
    tick("H done")
    part_alpha6(P)


if __name__ == "__main__":
    main()
