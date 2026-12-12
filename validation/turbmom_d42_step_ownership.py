"""D42 assumption tests (data only; no new closure is solved anywhere). Derivation D42 in
reports/turbmom_derivations.md. Each part names the ledger assumption it tests (reports/turbmom_ops/discriminator/
assumptions.md, rows #40 on). None of this is evidence for a law.

PART A (ledger #40, wall- versus free-scaled length in the separated shear layer; D39 N1).
  Measured Driver & Seegmiller (1985) LDV profiles, roof angle 0 only (data/backstep_driver1985_profiles/
  profiles_alpha0.csv; the alpha = 6 deg profiles are NOT read). At stations 1 <= x/H <= 10:
  - heights where -u'v' changes sign and where dU/dy changes sign (counter-gradient zones);
  - the mixing length l = sqrt(|u'v'|)/|dU/dy| at the -u'v' peak and over the band -u'v' >= 0.5 max, divided by
    four candidate scales: y (lower wall), d_lip = |(x, y) - (0, 1)| (lip), delta_omega (local vorticity
    thickness) and 9 - y (upper wall). Reported: each ratio's spread across stations (max/min, coefficient of
    variation). No constant is fitted and no winner is picked.
  Uncertainty of l: sampling 0.5 sigma_uv/|uv| with sigma_uv = sqrt((uu vv + uv^2)/N), N = 10,000 (a lower bound;
  the LDV systematic uncertainty is not published), and the derivative-estimator spread (E1 second-order central
  difference against E2 the slope of a local five-point least-squares quadratic).

PART B (ledger #41-#43: ownership by stress sign; frame; uniqueness at the lip and at reattachment; D39 N8, N1).
  The committed SA step solution (rans2d.py, SA-noft2, the set-up of validation/turbmom_rans2d_backstep.py) on TMR
  levels 4 and 3. The SA model is the committed one; nothing new is solved. Walls: up = upstream floor y = 1,
  x < 0; face = step face x = 0, 0 < y < 1; dn = downstream floor y = 0; roof = y = 9. Components: L = up + face +
  dn (one connected solid boundary), R = roof. Every wall here is axis-parallel, so the wall-frame shear S_tn of
  every wall is the Cartesian S_xy = (du/dy + dv/dx)/2; the alternative frame is the streamline frame
  S_sn = S_xy cos 2theta - (du/dx) sin 2theta, theta = atan2(v, u).
  Candidate ownership rules (a segment test passes when the stress sign does not change over the cells the straight
  segment from the wall point to the cell centre crosses; a segment through a solid cell fails):
    P1    nearest wall point overall (its component), owned only if its segment passes (D39 P1)
    N8c   nearest COMPONENT among those whose nearest point passes (wall = connected solid boundary)
    N8f   nearest FACE among those whose nearest point passes (wall = smooth face)
    N8n   as N8f, but a face is a candidate only if the cell has a NORMAL foot in the face's interior (the reading
          that the carried-stress identity E4 of D42 requires; no vertex or end-point feet)
    N8p   nearest wall POINT among all wall points (face-element centres and the two vertices) that pass
    Ct    connectivity: the cell's same-sign region (4-connected) owns it; d_o = distance to the wall elements the
          region touches (D39 4A-ii, "touched portions")
    Cw    connectivity, d_o = distance to the whole component(s) the region touches
  Reported: region topology, frame dependence, owner and d_o on the shear-layer centre line at the LDV stations,
  discontinuities of d_o and owned/unowned boundaries by zone, the lip fan and the reattachment column, and the
  same at two grids.

PART C (ledger #41: the same candidates on every parallel scored row at formula level; bit-level test of d_o
  against Result 61's zero-stress split taken from sigma.parallel's own j0), plus the flat-plate pre-check
  (SA TMR flat plate: where S_xy first changes sign above the boundary layer, against delta99 and c_eff delta99).

Run: python validation/turbmom_d42_step_ownership.py > validation/turbmom_d42_step_ownership.log
(about 6 min, single thread; timings go to stderr.)
"""
import csv
import os
import sys
import time

import numpy as np
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from turbmom import rans2d as R  # noqa: E402
from turbmom import sigma as SG  # noqa: E402
from turbmom.scorecard import KKH  # noqa: E402
import turbmom_rans2d_backstep as BS  # noqa: E402
import turbmom_rans2d_flatplate as FP  # noqa: E402

KAPPA = 0.41
N_LDV = 10000
Y_ROOF = 9.0
STATIONS = [1, 1.5, 2, 2.5, 3, 4, 5, 5.5, 6, 6.5, 7, 8, 10]
T0 = time.time()


def tick(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", file=sys.stderr)


# ======================================================================================= PART A
def read_profiles():
    path = os.path.join(HERE, "..", "data", "backstep_driver1985_profiles", "profiles_alpha0.csv")
    with open(path) as f:
        rows = list(csv.DictReader([l for l in f if not l.startswith("#")]))
    out = {}
    for x in sorted(set(float(r["x_H"]) for r in rows)):
        d = [r for r in rows if float(r["x_H"]) == x]
        a = {k: np.array([float(r[k]) for r in d]) for k in ("y_H", "U", "uu", "vv", "uv")}
        o = np.argsort(a["y_H"])
        out[x] = {k: v[o] for k, v in a.items()}
    return out


def slope_e1(y, u):
    h1, h2 = y[1:-1] - y[:-2], y[2:] - y[1:-1]
    return (h1**2 * u[2:] - h2**2 * u[:-2] + (h2**2 - h1**2) * u[1:-1]) / (h1 * h2 * (h1 + h2))


def slope_e2(y, u):
    """Slope of the least-squares quadratic through up to five points centred on each interior point."""
    out = np.empty(len(y) - 2)
    for k in range(1, len(y) - 1):
        a, b = max(0, k - 2), min(len(y), k + 3)
        c = np.polyfit(y[a:b] - y[k], u[a:b], 2)
        out[k - 1] = c[1]
    return out


def zeros_of(y, f):
    k = np.where(f[:-1] * f[1:] < 0)[0]
    return [float(y[i] - f[i] * (y[i + 1] - y[i]) / (f[i + 1] - f[i])) for i in k], k


def spread(v):
    v = np.asarray(v, float)
    return v.min(), v.max(), v.max() / v.min(), v.std() / v.mean()


def part_a():
    print("=" * 110)
    print("PART A. Measured mixing length in the separated shear layer (D&S 1985, alpha = 0; ledger #40)")
    print("  l = sqrt(|u'v'|)/|dU/dy| (E1 central difference); band = interior points with -u'v' >= 0.5 x station max,"
          " y/H < 3")
    print("  sampling sigma_uv = sqrt((uu vv + uv^2)/N), N = 10,000 (lower bound; LDV systematic error not published)")
    P = read_profiles()
    print("\nA1. Sign changes (y/H) of -u'v' and of dU/dy (E1), y/H < 8.2; '*' = bracketing |uv| both > 2 sigma_uv")
    print(f"{'x/H':>5}  {'zeros of -uv':<34} {'zeros of dU/dy':<26} {'counter-gradient pts (y/H; -uv*dUdy<0, |uv|>2s)':<40}")
    res = {}
    for x in STATIONS:
        p = P[x]
        y, U, uv, uu, vv = p["y_H"], p["U"], p["uv"], p["uu"], p["vv"]
        sig = np.sqrt((uu * vv + uv**2) / N_LDV)
        zu, ku = zeros_of(y, -uv)
        lab = [f"{z:.2f}{'*' if min(abs(uv[k]), abs(uv[k + 1])) > 2 * max(sig[k], sig[k + 1]) else ''}"
               for z, k in zip(zu, ku)]
        yi, d1, d2 = y[1:-1], slope_e1(y, U), slope_e2(y, U)
        zd, _ = zeros_of(yi, d1)
        cg = [f"{yy:.2f}" for yy, a, b, s in zip(yi, -uv[1:-1], d1, sig[1:-1])
              if a * b < 0 and abs(a) > 2 * s and yy < 2.4]
        ncore = sum(1 for yy, a, b in zip(yi, -uv[1:-1], d1) if a * b < 0 and yy >= 2.4)
        if ncore:
            cg.append(f"core y>=2.4: {ncore} pts, max|-uv| {1e3 * np.abs(uv[y >= 2.4]).max():.2f}e-3")
        print(f"{x:5.1f}  {', '.join(lab):<34} {', '.join(f'{z:.2f}' for z in zd):<26} {', '.join(cg):<40}")
        # length, band, peak
        uvi, sgi = uv[1:-1], sig[1:-1]
        with np.errstate(divide="ignore"):
            l1 = np.sqrt(np.abs(uvi)) / np.abs(d1)
            l2 = np.sqrt(np.abs(uvi)) / np.abs(d2)
        below = yi < 3
        mx = (-uvi[below]).max()
        band = below & (-uvi >= 0.5 * mx)
        kp = int(np.argmax(np.where(below, -uvi, -np.inf)))
        sel = y <= 4
        umax, umin = U[sel].max(), U.min()
        dom = (umax - umin) / d1[yi <= 4].max()
        res[x] = dict(y=yi, l1=l1, l2=l2, band=band, kp=kp, dom=dom, samp=0.5 * sgi / np.maximum(np.abs(uvi), 1e-30), x=x)
    print("\nA2. Mixing length at the -u'v' peak and over the band; ratios to four candidate scales")
    print(f"{'x/H':>5} {'y_pk':>5} {'l_pk/H':>7} {'samp%':>6} {'E2-E1%':>7} {'d_om/H':>6} | {'l/y':>6} {'l/d_lip':>7}"
          f" {'l/d_om':>6} {'l/(9-y)':>7} | band medians: {'l/y':>6} {'l/d_lip':>7} {'l/d_om':>6} {'l/(9-y)':>7}"
          f" {'n':>2} {'E2-E1% med':>10}")
    tab = {k: [] for k in ("pk_y", "pk_lip", "pk_om", "pk_up", "b_y", "b_lip", "b_om", "b_up")}
    for x in STATIONS:
        r = res[x]
        y, l1, l2, b, k = r["y"], r["l1"], r["l2"], r["band"], r["kp"]
        dlip = np.hypot(x, y - 1.0)
        rows = dict(pk_y=l1[k] / y[k], pk_lip=l1[k] / dlip[k], pk_om=l1[k] / r["dom"], pk_up=l1[k] / (Y_ROOF - y[k]),
                    b_y=np.median(l1[b] / y[b]), b_lip=np.median(l1[b] / dlip[b]), b_om=np.median(l1[b] / r["dom"]),
                    b_up=np.median(l1[b] / (Y_ROOF - y[b])))
        for kk, v in rows.items():
            tab[kk].append(v)
        e21 = np.median(np.abs(l2[b] / l1[b] - 1)) * 100
        print(f"{x:5.1f} {y[k]:5.2f} {l1[k]:7.4f} {100 * r['samp'][k]:6.2f} {100 * (l2[k] / l1[k] - 1):+7.1f}"
              f" {r['dom']:6.3f} | {rows['pk_y']:6.3f} {rows['pk_lip']:7.4f} {rows['pk_om']:6.3f} {rows['pk_up']:7.4f}"
              f" |               {rows['b_y']:6.3f} {rows['b_lip']:7.4f} {rows['b_om']:6.3f} {rows['b_up']:7.4f}"
              f" {int(b.sum()):2d} {e21:10.1f}")
    print("\nA3. Spread of each ratio across the 13 stations x/H 1-10 (min, max, max/min, coefficient of variation)")
    names = dict(y="lower wall y", lip="lip distance d_lip", om="vorticity thickness d_om", up="upper wall 9-y")
    for s in ("y", "lip", "om", "up"):
        a, b = spread(tab["pk_" + s]), spread(tab["b_" + s])
        print(f"  {names[s]:<26} peak: {a[0]:.4f}-{a[1]:.4f}  x{a[2]:5.2f}  CV {a[3]:.2f}   band median:"
              f" {b[0]:.4f}-{b[1]:.4f}  x{b[2]:5.2f}  CV {b[3]:.2f}")
    for lo, hi in ((1, 5), (5.5, 10)):
        idx = [i for i, x in enumerate(STATIONS) if lo <= x <= hi]
        txt = "  ".join(f"{s}: x{spread([tab['b_' + s][i] for i in idx])[2]:.2f}" for s in ("y", "lip", "om", "up"))
        print(f"  band-median spread over x/H {lo}-{hi}: {txt}")
    pl = np.array(tab["pk_lip"])
    print(f"  l_pk/(kappa d_lip) = {(pl / KAPPA).min():.3f}-{(pl / KAPPA).max():.3f}  (a wall-owned kappa d with the lip"
          f" as foot is {1 / (pl / KAPPA).max():.0f}-{1 / (pl / KAPPA).min():.0f} x the measured peak length)")
    py = np.array(tab["pk_y"])
    print(f"  l_pk/(kappa y)     = {(py / KAPPA).min():.3f}-{(py / KAPPA).max():.3f}")
    # wall scaling near the floor after reattachment
    print("\nA4. Near-floor and outer l/(kappa y) after reattachment (x_r/H = 6.26 +- 0.10): lowest LDV heights")
    print("  (E1; E2 in brackets)")
    for x in (6.5, 7, 8, 10):
        r = res[x]
        y, l1, l2 = r["y"], r["l1"], r["l2"]
        txt = "  ".join(f"y={yy:.2f}:{ll / (KAPPA * yy):.2f}({mm / (KAPPA * yy):.2f})" for yy, ll, mm in zip(y, l1, l2)
                        if yy in (0.15, 0.2, 0.3, 0.5, 1.0))
        print(f"  x/H {x:4.1f}: {txt}")
    part_a4b(read_profiles())
    part_a5(read_profiles())
    return res


def part_a4b(P):
    """Robustness of the near-floor l/(kappa d) after reattachment (judge D42 finding 2): one-sided slopes, the
    largest adjacent slope, |S| with dU/dx from neighbouring stations, other heights, an upstream control at the same
    wall distance, and the downstream relaxation. d = y (floor) downstream, d = y - 1 upstream (wall at y/H = 1)."""
    xs = sorted(P)

    def at(x, y):
        p = P[x]
        k = int(np.argmin(np.abs(p["y_H"] - y)))
        return p, k

    print("\nA4b. Robustness of l/(kappa d) near the wall (d/H = 0.15 unless stated)")
    print(f"  {'x/H':>5} {'below':>7} {'above':>7} {'E1':>6} {'maxadj':>7} {'|S|+dUdx':>8}   (one-sided slope below/above, E1"
          f" central, largest adjacent slope, and sqrt(dU/dy^2 + 4 dU/dx^2) with dU/dx from the neighbour stations;"
          f" V-gradient terms omitted)")
    for x in (-4, -2, -1, 6.5, 7, 8, 10, 12, 14, 16, 20, 32):
        d0 = 0.15
        y0 = d0 + (1.0 if x < 0 else 0.0)
        p, k = at(x, y0)
        if abs(p["y_H"][k] - y0) > 1e-6 or k == 0 or k == len(p["y_H"]) - 1:
            print(f"  {x:5.1f}  no LDV point at d = {d0}")
            continue
        y, U, uv = p["y_H"], p["U"], p["uv"]
        sb = (U[k] - U[k - 1]) / (y[k] - y[k - 1])
        sa = (U[k + 1] - U[k]) / (y[k + 1] - y[k])
        e1 = slope_e1(y[k - 1:k + 2], U[k - 1:k + 2])[0]
        mx = max(abs(sb), abs(sa))
        q = np.sqrt(abs(uv[k])) / (KAPPA * d0)
        i = xs.index(x)
        dudx = np.nan
        if 0 < i < len(xs) - 1:
            ua = [float(np.interp(y[k], P[xs[i + s]]["y_H"], P[xs[i + s]]["U"])) for s in (-1, 1)]
            dudx = (ua[1] - ua[0]) / (xs[i + 1] - xs[i - 1])
        smag = np.sqrt(e1**2 + 4 * dudx**2) if np.isfinite(dudx) else np.nan
        f = lambda g: q / abs(g) if g != 0 else np.inf
        print(f"  {x:5.1f} {f(sb):7.2f} {f(sa):7.2f} {f(e1):6.2f} {f(mx):7.2f} {f(smag):8.2f}")
    print("  other heights (E1), x/H 6.5-10: " + "; ".join(
        f"y={yy}: " + ",".join(f"{np.sqrt(abs(P[x]['uv'][at(x, yy)[1]])) / abs(slope_e1(P[x]['y_H'][at(x, yy)[1] - 1:at(x, yy)[1] + 2], P[x]['U'][at(x, yy)[1] - 1:at(x, yy)[1] + 2])[0]) / (KAPPA * yy):.2f}" for x in (6.5, 7, 8, 10))
        for yy in (0.2, 0.3)))
    print("  limits: one experiment; LDV systematic uncertainty not published; no velocity-bias correction (ERCOFTAC)")


def read_table(name):
    path = os.path.join(HERE, "..", "data", "backstep_driver1985_profiles", name)
    with open(path) as f:
        return list(csv.DictReader([l for l in f if not l.startswith("#")]))


def part_a5(P):
    """Carried-stress test (ledger #42). Exact in a parallel flow: tau(y) = tau_w + y dp/dx (mean x-momentum with
    no convection). In 2-D the difference -u'v'(y) - tau_w - y dp/dx is the convective (and normal-stress) supply
    integrated from the wall. Wall data from the source tables (alpha = 0): C_f (Table 3, per-point uncertainty) and
    step-side C_p (Table 2, +-0.009 at 95%); tau_w = C_f/2, dp/dx = (dC_p/dx)/2 by the chord between the two table
    points bracketing x (uncertainty +-0.009 sqrt(2)/dx). Units U_ref^2 (both tables are referenced near x/H = -4)."""
    cf = [(float(r["x_H"]), float(r["Cf"]), float(r["dCf_over_Cf"])) for r in read_table("cf_table3.csv")
          if r["roof_angle_deg"] == "0"]
    cf = sorted(set(cf))
    cp = sorted((float(r["x_H"]), float(r["Cp"])) for r in read_table("cp_table2.csv")
                if r["wall"] == "step_side" and r["roof_angle_deg"] == "0")
    xcf, ccf, ucf = (np.array(v) for v in zip(*cf))
    xcp, ccp = (np.array(v) for v in zip(*cp))
    print("\nA5. Carried-stress test (ledger #42): measured -u'v' against the parallel-flow stress tau_c = tau_w + y dp/dx"
          " (x 1e-3, U_ref^2)")
    print(f"  {'x/H':>5} {'tau_w':>7} {'dp/dx':>12} | " + "  ".join(f"y={yy:.2f}: -uv  tau_c[min,max]  supplied (-uv-tau_c)/|tau_w|" for yy in (0.15, 0.5)))
    for x in (2, 3, 4, 5, 6.5, 7, 8, 10):
        tw = 0.5 * np.interp(x, xcf, ccf)
        utw = 0.5 * abs(np.interp(x, xcf, ccf)) * np.interp(x, xcf, ucf)
        k = int(np.searchsorted(xcp, x))
        a, b = (k - 1, k + 1) if xcp[k] == x else (k - 1, k)
        dpdx = 0.5 * (ccp[b] - ccp[a]) / (xcp[b] - xcp[a])
        udp = 0.5 * 0.009 * np.sqrt(2) / (xcp[b] - xcp[a])
        p = P[x]
        cells = []
        for yy in (0.15, 0.5):
            m = -float(np.interp(yy, p["y_H"], p["uv"]))
            tc = tw + yy * dpdx
            lo, hi = tc - utw - yy * udp, tc + utw + yy * udp
            cells.append(f"{1e3 * m:6.2f} {1e3 * tc:6.2f}[{1e3 * lo:5.2f},{1e3 * hi:5.2f}] {1 - tc / m:+6.2f}"
                         f" {(m - tc) / abs(tw):+7.1f}")
        print(f"  {x:5.1f} {1e3 * tw:7.3f} {1e3 * dpdx:6.3f}+-{1e3 * udp:4.2f} | " + "   ".join(cells))
    print("  supplied = 1 - tau_c/(-uv): the share of the local stress that the wall-to-point momentum balance does not"
          " account for (0 in any parallel flow)")


# ======================================================================================= PART B
FACES = [("up", "L", (-110.0, 1.0), (0.0, 1.0)), ("face", "L", (0.0, 1.0), (0.0, 0.0)),
         ("dn", "L", (0.0, 0.0), (50.0, 0.0)), ("roof", "R", (-110.0, Y_ROOF), (50.0, Y_ROOF))]
FACE_ID = {f[0]: k for k, f in enumerate(FACES)}
COMP_ID = {"L": 0, "R": 1}
BOX = (-3.0, 15.0)


def solve_step(level):
    xf = np.loadtxt(os.path.join(BS.DATA, f"grid_{level}levdn_x.txt"))
    yf = np.loadtxt(os.path.join(BS.DATA, f"grid_{level}levdn_y.txt"))
    xf = xf[np.searchsorted(xf, BS.X0 - 1e-9):]
    nu = 1.0 / BS.RE
    nx, ny = len(xf) - 1, len(yf) - 1
    xc, yc = 0.5 * (xf[1:] + xf[:-1]), 0.5 * (yf[1:] + yf[:-1])
    solid = (xc[:, None] < 0) & (yc[None, :] < 1)
    W = R.Side(np.where(yc > 1, R.INLET, R.WALL), np.where(yc > 1, 1.0, 0.0), np.zeros(ny),
               {"nut": np.full(ny, 3 * nu)})
    s = R.Solver(xf, yf, nu, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.WALL), solid=solid, closure=R.SA(cfl=3.0), nut_relax=0.3)
    it = s.solve(iters=4000, tol=1e-8, anderson=8, cfl=50.0)
    g = s.grads()
    cf = 2 * s.wall_shear("S")
    m = xc > 0
    z, _ = zeros_of(xc[m], cf[m])
    xr = max(q for q in z if 0.5 < q < 30)
    sxy = 0.5 * (g["dudy"] + g["dvdx"])
    th = np.arctan2(g["vc"], g["uc"])
    ssn = sxy * np.cos(2 * th) - g["dudx"] * np.sin(2 * th)
    return dict(level=level, xf=xf, yf=yf, xc=xc, yc=yc, solid=solid, sxy=sxy, ssn=ssn, nut=s.nut.copy(), xr=xr,
                it=it, res=s.history[-1], cfz=z, u=g["uc"])


def seg_dist(px, py, a, b):
    ax, ay = a
    bx, by = b
    tx, ty = bx - ax, by - ay
    traw = ((px - ax) * tx + (py - ay) * ty) / (tx * tx + ty * ty)
    t = np.clip(traw, 0.0, 1.0)
    fx, fy = ax + t * tx, ay + t * ty
    return np.hypot(px - fx, py - fy), fx, fy, (traw > 0) & (traw < 1)


class Field:
    def __init__(self, F, sign):
        self.F = F
        self.xf, self.yf, self.solid = F["xf"], F["yf"], F["solid"]
        self.sg = np.sign(sign)

    def cells(self, p0, p1):
        (x0, y0), (x1, y1) = p0, p1
        ts = [0.0, 1.0]
        if x1 != x0:
            t = (self.xf - x0) / (x1 - x0)
            ts.extend(t[(t > 0) & (t < 1)])
        if y1 != y0:
            t = (self.yf - y0) / (y1 - y0)
            ts.extend(t[(t > 0) & (t < 1)])
        ts = np.unique(ts)
        tm = 0.5 * (ts[1:] + ts[:-1])
        xm, ym = x0 + tm * (x1 - x0), y0 + tm * (y1 - y0)
        i = np.clip(np.searchsorted(self.xf, xm) - 1, 0, len(self.xf) - 2)
        j = np.clip(np.searchsorted(self.yf, ym) - 1, 0, len(self.yf) - 2)
        return i, j

    def passes(self, wall_pt, cell_pt):
        i, j = self.cells(wall_pt, cell_pt)
        if self.solid[i, j].any():
            return False
        s = self.sg[i, j]
        return not ((s > 0).any() and (s < 0).any())


def wall_elements(F):
    """Face elements (segment, face id) of the grid along each wall face, plus the two vertices."""
    xf, yf, solid = F["xf"], F["yf"], F["solid"]
    el = []
    for i in range(len(xf) - 1):
        xm = 0.5 * (xf[i] + xf[i + 1])
        if xm > 0:
            el.append(((xf[i], 0.0), (xf[i + 1], 0.0), FACE_ID["dn"]))
        else:
            el.append(((xf[i], 1.0), (xf[i + 1], 1.0), FACE_ID["up"]))
        el.append(((xf[i], Y_ROOF), (xf[i + 1], Y_ROOF), FACE_ID["roof"]))
    for j in range(len(yf) - 1):
        if yf[j + 1] <= 1.0 + 1e-12:
            el.append(((0.0, yf[j]), (0.0, yf[j + 1]), FACE_ID["face"]))
    return el


def classify(F, frame):
    """Owner (face id, -1 none) and d_o for every fluid cell in the box, for each candidate rule."""
    xc, yc, solid = F["xc"], F["yc"], F["solid"]
    fld = F[frame]
    FL = Field(F, fld)
    nx, ny = solid.shape
    ib = np.where((xc > BOX[0]) & (xc < BOX[1]))[0]
    X, Y = np.meshgrid(xc, yc, indexing="ij")
    out = {k: (np.full((nx, ny), -2), np.full((nx, ny), np.nan)) for k in ("P1", "N8c", "N8f", "N8n", "N8p", "Ct", "Cw")}
    # elements and the wall-point list for N8p (element centres in a window, plus the two vertices)
    el = wall_elements(F)
    pts = [((0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])), f) for a, b, f in el
           if BOX[0] - 10 < 0.5 * (a[0] + b[0]) < BOX[1] + 10]
    pts += [((0.0, 1.0), FACE_ID["up"]), ((0.0, 0.0), FACE_ID["dn"])]
    PX = np.array([p[0][0] for p in pts])
    PY = np.array([p[0][1] for p in pts])
    PF = np.array([p[1] for p in pts])
    # sign regions (4-connected, fluid cells), touched elements
    pos, npos = ndimage.label((fld > 0) & ~solid)
    neg, nneg = ndimage.label((fld < 0) & ~solid)
    lab = np.where(fld > 0, pos, np.where(fld < 0, neg + npos, 0))
    lab[solid] = 0
    i0 = int(np.searchsorted(xc, 0.0))
    touch = {}
    jtop = ny - 1
    for (a, b, f) in el:
        xm, ym = 0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])
        if f == FACE_ID["face"]:
            i, j = i0, int(np.searchsorted(F["yf"], ym) - 1)
        elif f == FACE_ID["roof"]:
            i, j = int(np.searchsorted(F["xf"], xm) - 1), jtop
        elif f == FACE_ID["dn"]:
            i, j = int(np.searchsorted(F["xf"], xm) - 1), 0
        else:
            i, j = int(np.searchsorted(F["xf"], xm) - 1), int(np.searchsorted(F["yf"], 1.0))
        L = lab[i, j]
        if L > 0:
            touch.setdefault(L, []).append((a, b, f))
    for i in ib:
        for j in range(ny):
            if solid[i, j]:
                continue
            p = (xc[i], yc[j])
            fd = []
            for k, (nm, comp, a, b) in enumerate(FACES):
                d, fx, fy, ins = seg_dist(p[0], p[1], a, b)
                fd.append((float(d), k, comp, (float(fx), float(fy)), bool(ins)))
            fd.sort()
            # P1 / N8c: components (nearest point of each component)
            comp_best = {}
            for d, k, comp, ft, ins in fd:
                if comp not in comp_best:
                    comp_best[comp] = (d, k, ft)
            cl = sorted(comp_best.values())
            d, k, ft = cl[0]
            if FL.passes(ft, p):
                out["P1"][0][i, j], out["P1"][1][i, j] = k, d
            else:
                out["P1"][0][i, j] = -1
            out["N8c"][0][i, j] = -1
            for d, k, ft in cl:
                if FL.passes(ft, p):
                    out["N8c"][0][i, j], out["N8c"][1][i, j] = k, d
                    break
            out["N8f"][0][i, j] = -1
            for d, k, comp, ft, ins in fd:
                if FL.passes(ft, p):
                    out["N8f"][0][i, j], out["N8f"][1][i, j] = k, d
                    break
            out["N8n"][0][i, j] = -1
            for d, k, comp, ft, ins in fd:
                if ins and FL.passes(ft, p):
                    out["N8n"][0][i, j], out["N8n"][1][i, j] = k, d
                    break
            out["N8p"][0][i, j] = -1
            dd = np.hypot(PX - p[0], PY - p[1])
            for q in np.argsort(dd, kind="stable"):
                if FL.passes((PX[q], PY[q]), p):
                    out["N8p"][0][i, j], out["N8p"][1][i, j] = PF[q], dd[q]
                    break
            L = lab[i, j]
            if L in touch:
                best = (np.inf, -1)
                comps = set()
                for a, b, f in touch[L]:
                    dq = float(seg_dist(p[0], p[1], a, b)[0])
                    best = min(best, (dq, f))
                    comps.add(FACES[f][1])
                out["Ct"][0][i, j], out["Ct"][1][i, j] = best[1], best[0]
                cb = min((d, k) for d, k, comp, ft, ins in fd if comp in comps)
                out["Cw"][0][i, j], out["Cw"][1][i, j] = cb[1], cb[0]
            else:
                out["Ct"][0][i, j] = out["Cw"][0][i, j] = -1
    return out, lab, touch


NAMES = {-1: "none", 0: "up", 1: "face", 2: "dn", 3: "roof"}


def zone(x, y, xr):
    if -0.5 <= x <= 1.5 and 0.5 <= y <= 1.5:
        return "lip"
    if abs(x - xr) <= 1.0 and y <= 2.0:
        return "reatt"
    if y > 2.0:
        return "core"
    return "other"


def discontinuities(F, own, frame):
    """Neighbour pairs of the SAME stress sign with |delta d_o| > 2 x centre spacing (both owned), and owned/unowned
    boundaries between same-sign cells, by zone. Pairs across a sign change are not counted: there the stress
    fraction, and with it R61's wall length, goes to zero, as at the zero-stress plane of a parallel flow."""
    xc, yc = F["xc"], F["yc"]
    o, d = own
    sg = np.sign(F[frame])
    res = {}
    Xc, Yc = np.meshgrid(xc, yc, indexing="ij")
    for di, dj in ((1, 0), (0, 1)):
        a = (slice(0, o.shape[0] - di), slice(0, o.shape[1] - dj))
        b = (slice(di, o.shape[0]), slice(dj, o.shape[1]))
        oa, ob, da, db = o[a], o[b], d[a], d[b]
        valid = (oa >= -1) & (ob >= -1) & (sg[a] * sg[b] > 0)
        X, Yv = 0.5 * (Xc[a] + Xc[b]), 0.5 * (Yc[a] + Yc[b])
        ds = np.hypot(Xc[b] - Xc[a], Yc[b] - Yc[a])
        jump = valid & (oa >= 0) & (ob >= 0) & (np.abs(da - db) > 2 * ds)
        edge = valid & ((oa >= 0) != (ob >= 0))
        for kind, msk in (("jump", jump), ("edge", edge)):
            for x, y in zip(X[msk], Yv[msk]):
                z = zone(x, y, F["xr"])
                res[(kind, z)] = res.get((kind, z), 0) + 1
    return res


def part_b(res_a):
    print("\n" + "=" * 110)
    print("PART B. Stress-sign regions and ownership candidates on the committed SA step field (ledger #41-#43)")
    out = {}
    for level in ("4", "3"):
        F = solve_step(level)
        tick(f"SA level {level} solved ({F['it']} it)")
        nx, ny = F["solid"].shape
        # iteration count and final stop-test residuals depend on the processor and the BLAS build: labelled iters /
        # dvel / dturb so that tools/verify_logs.py does not compare them (x_r/H and the sign changes are compared)
        print(f"\nB0. TMR level {level}: {nx}x{ny} cells, iters {F['it']}, final dvel {F['res'][0]:.1e},"
              f" dturb {F['res'][1]:.1e}; floor C_f sign changes x/H = {', '.join(f'{z:.3f}' for z in F['cfz'][:4])};"
              f" x_r/H = {F['xr']:.3f}")
        xc, yc, solid = F["xc"], F["yc"], F["solid"]
        box = (xc[:, None] > BOX[0]) & (xc[:, None] < BOX[1]) & ~solid
        smax = np.abs(F["sxy"][~solid]).max()
        dif = (np.sign(F["sxy"]) != np.sign(F["ssn"])) & box
        w = np.abs(F["sxy"] * F["nut"])
        print(f"B1. Frame: cells in the box {BOX[0]} < x/H < {BOX[1]} where sign(S_xy) != sign(S_sn): "
              f"{dif.sum()}/{box.sum()} = {dif.sum() / box.sum():.4f}; weighted by |nu_t S_xy|: "
              f"{(w * dif).sum() / (w * box).sum():.4f}")
        print("    zeros (y/H) of S_xy | S_sn | u at stations (bubble: the extra S_sn zeros sit where the flow turns"
              " vertical, theta near 90 deg, cos 2theta < 0)")
        for x in (1, 2, 3, 4, 5, 6, 8):
            i = int(np.argmin(np.abs(xc - x)))
            za, _ = zeros_of(yc, F["sxy"][i])
            zb, _ = zeros_of(yc, F["ssn"][i])
            zc, _ = zeros_of(yc, F["u"][i])
            print(f"    x/H {x:4.1f}: {', '.join(f'{q:.3f}' for q in za):<22} | {', '.join(f'{q:.3f}' for q in zb):<34}"
                  f" | {', '.join(f'{q:.3f}' for q in zc)}")
        for frame in ("sxy", "ssn"):
            own, lab, touch = classify(F, frame)
            tick(f"level {level} {frame} classified")
            out[(level, frame)] = (F, own)
            print(f"\nB2. [{level}, {frame}] sign regions (4-connected fluid cells, whole domain): label, sign, cells,"
                  f" x-range, y-range, max|S|/max|S_xy|, faces touched")
            X, Y = np.meshgrid(xc, yc, indexing="ij")
            fl = F[frame]
            small = []
            for L in range(1, lab.max() + 1):
                m = lab == L
                if not m.any():
                    continue
                n = int(m.sum())
                faces = sorted(set(NAMES[f] for a, b, f in touch.get(L, [])))
                rel = np.abs(fl[m]).max() / smax
                if n < 0.005 * (~solid).sum():
                    small.append((n, rel))
                    continue
                print(f"    {L:3d} {'+' if fl[m][0] > 0 else '-'} {n:6d}  x {X[m].min():8.2f} {X[m].max():6.2f}"
                      f"  y {Y[m].min():.3f} {Y[m].max():.3f}  {rel:.2e}  {','.join(faces) or '-'}")
            if small:
                print(f"    + {len(small)} small regions (< 0.5% of cells; {sum(s[0] for s in small)} cells; their"
                      f" max|S|/max|S_xy| up to {max(s[1] for s in small):.1e})")
            # shear-layer centre line at the LDV stations
            print(f"B3. [{level}, {frame}] owner/d_o at the shear-layer centre: model peak of nu_t S_xy (y/H < 3) and"
                  f" the measured -u'v' peak height (Part A)")
            print(f"    {'x/H':>4} {'y_mod':>5} " + " ".join(f"{k:>11}" for k in own) + "   |  measured y_pk: "
                  + " ".join(f"{k:>11}" for k in own))
            for x in STATIONS:
                i = int(np.argmin(np.abs(xc - x)))
                tau = np.where((yc < 3) & ~solid[i], F["nut"][i] * F["sxy"][i], -np.inf)
                jm = int(np.argmax(tau))
                ra = res_a[x]
                ym = ra["y"][ra["kp"]]
                jd = int(np.argmin(np.abs(yc - ym)))

                def cell(k, jj):
                    o, d = own[k]
                    return f"{NAMES[o[i, jj]]:>5}" + (f" {d[i, jj]:5.2f}" if o[i, jj] >= 0 else "      ")
                print(f"    {x:4.1f} {yc[jm]:5.2f} " + " ".join(cell(k, jm) for k in own) + "   |  "
                      + f"{ym:5.2f}  " + " ".join(cell(k, jd) for k in own))
            # census
            print(f"B4. [{level}, {frame}] census in the box: fraction of fluid cells owned by up/face/dn/roof/none;"
                  f" same-sign neighbour pairs with a d_o jump (> 2 spacings) and owned<->unowned edges, by zone"
                  f" (lip: -0.5<x<1.5, 0.5<y<1.5; reatt: |x-x_r|<1, y<2; core: y>2; other)")
            for k, (o, d) in own.items():
                m = o >= -1
                fr = " ".join(f"{NAMES[q]}:{(o[m] == q).sum() / m.sum():.3f}" for q in (0, 1, 2, 3, -1))
                dc = discontinuities(F, (o, d), frame)
                js = " ".join(f"{z}:{dc.get(('jump', z), 0)}" for z in ("lip", "reatt", "core", "other"))
                es = " ".join(f"{z}:{dc.get(('edge', z), 0)}" for z in ("lip", "reatt", "core", "other"))
                print(f"    {k:>4}  {fr}   jumps[{js}]  edges[{es}]")
            # lip fan and reattachment column
            fan = (X > 0) & (Y > 1) & (np.hypot(X, Y - 1) < 0.5) & ~solid
            print(f"B5. [{level}, {frame}] lip fan (x > 0, y > 1, within 0.5 H of the lip, {fan.sum()} cells):"
                  f" owner shares; and the column just above reattachment")
            for k, (o, d) in own.items():
                print(f"    {k:>4}  " + " ".join(f"{NAMES[q]}:{(o[fan] == q).sum()}" for q in (0, 1, 2, 3, -1)))
            for xs in (F["xr"] - 0.5, F["xr"] + 0.5):
                i = int(np.argmin(np.abs(xc - xs)))
                js = [int(np.argmin(np.abs(yc - yy))) for yy in (0.05, 0.2, 0.5, 0.8, 1.2, 2.0)]
                txt = "  ".join(f"{k}:" + ",".join(NAMES[own[k][0][i, jj]][0] for jj in js) for k in own)
                print(f"    x/H {xc[i]:5.2f} (y/H 0.05,0.2,0.5,0.8,1.2,2.0 -> owner initial): {txt}")
            pts = [(6.5, 0.15), (7.0, 0.15), (8.0, 0.15), (10.0, 0.15), (6.5, 0.3), (8.0, 0.3)]
            txt = []
            for xp, yp in pts:
                i, j = int(np.argmin(np.abs(xc - xp))), int(np.argmin(np.abs(yc - yp)))
                txt.append(f"({xp:g},{yp:g}): " + ",".join(f"{k}={NAMES[own[k][0][i, j]]}" for k in own))
            print("    A4 points on the SA sign field (owner): " + "; ".join(txt))
    # grid and frame comparison of the owner maps (common window via nearest cell of level 4 on level 3 centres)
    print("\nB6. Owner-map agreement (fraction of level-3 box cells): level 3 vs level 4 (sxy; level-4 cell containing"
          " the level-3 centre), and sxy vs ssn (level 3)")
    F3, o3 = out[("3", "sxy")]
    F4, o4 = out[("4", "sxy")]
    _, o3s = out[("3", "ssn")]
    i4 = np.clip(np.searchsorted(F4["xf"], F3["xc"]) - 1, 0, len(F4["xc"]) - 1)
    j4 = np.clip(np.searchsorted(F4["yf"], F3["yc"]) - 1, 0, len(F4["yc"]) - 1)
    for k in o3:
        a, da = o3[k]
        b, db = o4[k][0][np.ix_(i4, j4)], o4[k][1][np.ix_(i4, j4)]
        c, dc = o3s[k]
        m = (a >= -1) & (b >= -1)

        def agree(p, dp, q, dq, mm):
            same = (p == q) & ((p < 0) | (np.abs(dp - dq) <= 0.05 * np.maximum(dp, 1e-9)))
            return same[mm].sum() / mm.sum()
        print(f"    {k:>4}  grid (owner only; d_o is geometric given the owner): {(a == b)[m].sum() / m.sum():.3f}"
              f"   frame (owner, and d_o within 5%): {agree(a, da, c, dc, a >= -1):.3f}")
    return out


# ======================================================================================= PART C
def own1d(y, tau, walls):
    """1-D (parallel) versions of the candidates. walls: subset of ('lo', 'hi'). Returns dict rule -> (owner, d_o),
    owner 0 = lower wall, 1 = upper wall, -1 none. In a parallel flow every wall point's segment test reads the same
    stress interval as the foot's, so N8c = N8f = N8p, and Ct = Cw."""
    n = len(y)
    s = np.sign(tau)
    out = {}
    pass_lo = np.array([not ((s[:k + 1] > 0).any() and (s[:k + 1] < 0).any()) for k in range(n)])
    pass_hi = np.array([not ((s[k:] > 0).any() and (s[k:] < 0).any()) for k in range(n)])
    dlo, dhi = y - y[0], y[-1] - y
    has_hi = "hi" in walls
    # P1
    o = np.where((not has_hi) | (dlo <= dhi), 0, 1)
    ok = np.where(o == 0, pass_lo, pass_hi)
    out["P1"] = (np.where(ok, o, -1), np.where(o == 0, dlo, dhi))
    # N8
    o8 = np.full(n, -1)
    for k in range(n):
        cand = [(dlo[k], 0)] if pass_lo[k] else []
        if has_hi and pass_hi[k]:
            cand.append((dhi[k], 1))
        if cand:
            o8[k] = min(cand)[1]
    out["N8"] = (o8, np.where(o8 == 0, dlo, dhi))
    # connectivity: maximal same-sign run (zeros join both neighbours' runs)
    oc = np.full(n, -1)
    brk = np.where(s[:-1] * s[1:] < 0)[0]
    edges = [0] + list(brk + 1) + [n]
    for a, b in zip(edges[:-1], edges[1:]):
        t = []
        if a == 0:
            t.append(0)
        if b == n and has_hi:
            t.append(1)
        for k in range(a, b):
            c = [(dlo[k], 0)] if 0 in t else []
            if 1 in t:
                c.append((dhi[k], 1))
            oc[k] = min(c)[1] if c else -1
    out["C"] = (oc, np.where(oc == 0, dlo, dhi))
    return out


def r61_split(y, tau, nu, upper):
    """Result 61's own ownership: j0 from sigma.parallel (closure 'principle', one iteration; the split is computed
    before any iteration) and d_w exactly as sigma.parallel builds it."""
    r = SG.parallel(y, tau, nu, upper, None, closure="principle", iters=1)
    j0 = r["j0"]
    n = len(y)
    if upper == "wall":
        lower = np.arange(n) <= j0
        return np.where(lower, 0, 1), np.where(lower, y - y[0], y[-1] - y)
    return np.zeros(n, int), y - y[0]


def part_c():
    print("\n" + "=" * 110)
    print("PART C. Candidates on the parallel scored rows at formula level (ledger #41): owner and d_o against"
          " Result 61's zero-stress split (sigma.parallel j0)")
    s = np.linspace(0, 1, 1201)
    rows = []
    for name, (Re, a, _, _, y0) in KKH.items():
        yk = 1 - np.cos(np.pi * s)
        rows.append((f"KKH {name} (y0/delta {y0})", yk, a * y0 - a * yk, 1.0 / Re, "wall"))
    yk = 1 - np.cos(np.pi * s)
    rows.append(("channel, full gap (two walls)", yk, 1.0 - yk, 1e-3, "wall"))
    rows.append(("Couette, full gap", yk, np.ones_like(yk), 1e-3, "wall"))
    rows.append(("Couette, tau slightly linear (+-1e-3)", yk, 1.0 + 1e-3 * (1 - yk), 1e-3, "wall"))
    yh = 0.5 * (1 - np.cos(np.pi * s))          # half-domain rows as scored (wall + symmetry/axis/free surface)
    rows.append(("channel/pipe half (scored form)", yh, 1.0 - yh / yh[-1], 1e-3, "symmetry"))
    rows.append(("open channel / Couette half (scored)", yh, 1.0 - 0.0 * yh, 1e-3, "symmetry"))
    rows.append(("boundary layer (tau > 0 to the edge)", yh, (1.0 - yh / yh[-1]) ** 2, 1e-3, "symmetry"))
    print(f"{'row':<40} {'rule':>4} {'nodes differing (owner or d_o)':>31} {'max |tau|/tau_w there':>22} {'y/delta there':>14}")
    summary = {}
    for name, y, tau, nu, upper in rows:
        o61, d61 = r61_split(y, tau, nu, upper)
        walls = ("lo", "hi") if upper == "wall" else ("lo",)
        c = own1d(y, tau, walls)
        tw = abs(tau[0])
        for k, (o, d) in c.items():
            bad = (o != o61) | (d != d61)
            nb = int(bad.sum())
            summary[(name, k)] = nb
            th = f"{np.abs(tau[bad]).max() / tw:.2e}" if nb else "-"
            yy = ", ".join(f"{q:.4f}" for q in y[bad][:3]) + (" ..." if nb > 3 else "") if nb else "-"
            print(f"{name:<40} {k:>4} {nb:31d} {th:>22} {yy:>14}")
    print("  (P1 in KKH: owner -1 = unowned over delta < y < y0; N8 and C differ from j0 only at the node on the"
          " far side of the zero: sigma.parallel gives the node nearer the zero to the lower wall)")
    for name, (Re, a, _, _, y0) in KKH.items():
        nP1 = summary[(f"KKH {name} (y0/delta {y0})", "P1")]
        frac = (y0 - 1.0) / 2.0
        print(f"  KKH {name}: P1 unowned share of the gap (y0 - delta)/(2 delta) = {frac:.3f}; nodes {nP1}")


def part_c3():
    """The carried-stress cut (ledger #42) on the scored APG layers: Bobke et al. (2017) LES profiles
    (data/apg_bl_dns). tau_F = tau_w + y dp/dx with dp/dx = -U_e dU_e/dx (the forcing-set stress of R61's wall
    branch); tau_M = -u'v'. Reported: max over y < delta99 of (tau_M - tau_F)/tau_w at the profile station nearest
    each scored x (scorecard APG_X), and over all stations past the first 10% of the domain."""
    from turbmom.scorecard import APG, APG_X
    print("\nC3. Carried-stress cut on the scored APG layers (Bobke et al. 2017 LES; ledger #42): max_y (-u'v' - tau_F)/tau_w,"
          " tau_F = tau_w + y dp/dx")
    print(f"    {'case':>5} " + " ".join(f"{'x=' + str(x):>9}" for x in APG_X) + "   all stations: share > 0, x of first > 0")
    for c in APG:
        z = np.load(os.path.join(HERE, "..", "data", "apg_bl_dns", f"bobke2017_{c}.npz"))
        x, Ue, ut = z["x"].astype(float), z["Ue"].astype(float), z["ut"].astype(float)
        d99 = z["delta99"].astype(float)
        dpdx = -Ue * np.gradient(Ue, x)
        vals = []
        for k, i in enumerate(z["idx"]):
            y, uv = z["y"][k].astype(float), z["uv"][k].astype(float)
            tw = ut[i] ** 2
            m = y <= d99[i]
            vals.append((x[i], float(((-uv - tw - y * dpdx[i]) / tw)[m].max())))
        vals = np.array(vals)
        at = [vals[int(np.argmin(np.abs(vals[:, 0] - X))), 1] for X in APG_X]
        late = vals[vals[:, 0] >= x[0] + 0.1 * (x[-1] - x[0])]
        pos = late[late[:, 1] > 0]
        first = f"{pos[:, 0].min():.0f}" if len(pos) else "-"
        print(f"    {c:>5} " + " ".join(f"{v:+9.2f}" for v in at) + f"   {len(pos) / len(late):.2f}, {first}")
    print("    (> 0: the local stress exceeds the forcing-set stress, so a parameter-free carried-stress cut would disown"
          " the point; compare A5's last column on the step)")


def part_c_flatplate():
    print("\nC2. Flat-plate pre-check (TMR SA flat plate, 137x97 grid, committed set-up of turbmom_rans2d_flatplate.py):"
          " first sign change of S_xy above the plate, against delta99 and c_eff delta99 (c_eff = 1.118, R61 ZPG)")
    xf, yf = FP.grid("137")
    nu = 1.0 / FP.RE
    nx, ny = len(xf) - 1, len(yf) - 1
    xc, yc = 0.5 * (xf[1:] + xf[:-1]), 0.5 * (yf[1:] + yf[:-1])
    S = R.Side(np.where(xc > 0, R.WALL, R.SYM), np.zeros(nx), np.zeros(nx))
    W = R.Side.uniform(ny, R.INLET, un=1.0, nut=3 * nu)
    s = R.Solver(xf, yf, nu, W=W, E=R.Side.uniform(ny, R.OUTLET), S=S, N=R.Side.uniform(nx, R.OUTLET),
                 closure=R.SA(cfl=1.0))
    s.solve(iters=3000, tol=1e-9, anderson=8)
    tick("flat plate solved")
    g = s.grads()
    sxy = 0.5 * (g["dudy"] + g["dvdx"])
    u = g["uc"]
    print(f"    {'x':>6} {'delta99':>8} {'y(S_xy=0)':>9} {'ratio':>6} {'nu_t>0 edge':>11}")
    for x in (0.1, 0.25, 0.5, 0.97, 1.5):
        i = int(np.argmin(np.abs(xc - x)))
        ue = u[i, -1]
        j99 = int(np.argmax(u[i] >= 0.99 * ue))
        d99 = yc[j99 - 1] + (0.99 * ue - u[i, j99 - 1]) * (yc[j99] - yc[j99 - 1]) / (u[i, j99] - u[i, j99 - 1])
        z, _ = zeros_of(yc, sxy[i])
        z0 = z[0] if z else np.nan
        jn = np.where(s.nut[i] > 1e-3 * s.nut[i].max())[0]
        print(f"    {xc[i]:6.3f} {d99:8.5f} {z0:9.5f} {z0 / d99:6.3f} {yc[jn.max()] / d99:11.3f}")
    print("    (ratio < 1.118 would put the segment-test cut inside R61's wall band delta99 < y < c_eff delta99)")


def main():
    print("D42: which wall (or none) owns the separated shear layer behind a step. Assumption tests, data only.")
    print("No new closure is solved; the SA fields are the committed rans2d SA model on the committed set-ups.")
    res_a = part_a()
    tick("part A done")
    part_c()
    part_c3()
    tick("part C done")
    part_c_flatplate()
    part_b(res_a)
    tick("part B done")


if __name__ == "__main__":
    main()
