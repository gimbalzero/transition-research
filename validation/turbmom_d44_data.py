"""D44 assumption test T2 (data only; diagnostic, never evidence for a law): the eddy viscosity each free-shear row
requires at its half-width, in Result 61's own scales (u_m = sqrt(peak stress), W = R61's geometric width), and
whether one mean-flow group G orders it across plane jet, round jet, plane wake, mixing layers (r = 0, 0.6, 0.9) and
the wall-jet outer layer.

Ledger assumption named: #56 (the required nu_t / (u_m W) at the half-width is one function of one mean-flow group).
No solver is run. Every number comes from committed data and the exact similarity momentum balance:
  plane jet   Gutmark & Wygnanski 1976 (data/free_shear_agard/SHL31_planejet.dat), U/U_c tabulated to 2.5 y_1/2;
              Gaussian tail fitted over y/y_1/2 1.8-2.5 beyond. -uv/U_c^2 = S f F / 2, F = int_0^xi f.
  round jet   Hussein, Capp & George 1994 LDA curve fit (data/free_shear_agard/SHL30_roundjet.dat; valid to eta about
              0.2 = 2.1 r_1/2, used beyond as fitted). -uv/U_c^2 = S G f / xi, G = int_0^xi f xi'.
  plane wake  Gaussian deficit f = exp(-ln2 xi^2) (its momentum stress xi f / 2 peaks at 0.257 at y/b 0.42, inside
              Moser, Rogers & Ewing's 0.24-0.26: data/plane_wake_moser1998/README.md). -uv/u0^2 = S xi f.
  mixing      error-function profile U = U2 + dU (1 + erf(eta/d))/2 (Mehta 1991's own fit column equals erf to 4
  layers      digits: data/mixing_layer_mehta1991/README.md), F = int U d eta with its constant fixed by the exact
              edge condition tau(+inf) = 0; tau = -int F dU.
  wall jet    Eriksson, Karlsson & Persson 1998 LDV (data/wall_jet_ercoftac tables 7-9, x/b 100, 150, 200): measured
              U and uv; outer region above the zero of uv; v_E = dQ/dx between stations.
Measurement spread: the band of each row's spreading rate (the scorecard's) gives the interval of every
S-dependent quantity; for the wall jet, the station-to-station range. A required quantity at fixed shape scales as
sqrt(S) (nu_t ~ S, u_m ~ sqrt(S)).

Declared before computing (D44 section 6): T2 passes for a group G if the rows, ordered by G, admit one monotone
(non-decreasing or non-increasing) selection through their intervals of Y = nu_t(y_1/2) / (u_m W) (rows with equal G
must share a common value). Reported for W = R61's geometric width and, as a convention check, for W = y_1/2.

    python validation/turbmom_d44_data.py > validation/turbmom_d44_data.log
"""
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.special import erf, erfinv

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
XI = np.linspace(0.0, 6.0, 60001)
BANDS = {"plane jet": (0.100, 0.110), "round jet": (0.086, 0.102), "plane wake": (0.060, 0.105),
         "ml0": (0.06, 0.11), "ml0.6": (0.06, 0.11), "ml0.9": (0.06, 0.11)}


def cumtrapz(y, x):
    return np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))])


def gw_shape():
    blocks, cur = {}, None
    for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]; blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    U = np.array(blocks["U"]); uv = np.array(blocks["u'v'"])
    xi, f = U[:, 1], U[:, 2]
    m = (xi >= 1.8) & (xi <= 2.5)
    a, b = np.polyfit(xi[m] ** 2, np.log(f[m]), 1)            # ln f = a xi^2 + b on the tail
    tail = np.exp(a * XI ** 2 + b)
    fi = np.where(XI <= 2.5, PchipInterpolator(xi, f)(np.minimum(XI, 2.5)), tail)
    return fi, dict(tail_a=float(a), tail_b=float(b), uv_peak=float(uv[:, 2].max()), uv_xi=uv[:, 1], uv=uv[:, 2])


def hcg_shape():
    def fit(name, eta):
        for line in open(D / "free_shear_agard" / "SHL30_roundjet.dat"):
            t = line.split()
            if t and t[0] == name and len(t) == 10:
                c = [float(v) for v in t[1:9]]
                return sum(ci * eta ** i for i, ci in enumerate(c)) * np.exp(-float(t[9]) * eta ** 2)
        raise KeyError(name)
    eta = np.linspace(0, 0.6, 600001)
    U = fit("U", eta)
    eh = float(eta[np.argmax(U < 0.5)])
    return np.interp(XI, eta / eh, U), dict(eta_half=eh, uv_peak=float(np.max(fit("uv", eta))))


def symmetric_row(name, f, kind, S, extra=None):
    fp = np.gradient(f, XI)
    if kind == "plane jet":
        F = cumtrapz(f, XI); w = 0.5 * f * F
    elif kind == "round jet":
        Gi = cumtrapz(f * XI, XI); w = np.where(XI > 0, Gi * f / np.maximum(XI, 1e-12), 0.0)
    else:
        w = XI * f
    x01 = float(XI[np.argmax(f < 0.01)])
    i1 = int(np.argmin(np.abs(XI - 1.0)))
    wmax = float(w.max())
    um = np.sqrt(S * wmax)                      # u_m / U_s
    nut1 = S * w[i1] / abs(fp[i1])              # nu_t(y_1/2) / (U_s y_1/2), exact given S and the shape
    j = int(np.argmax(f < 0.01))
    if kind == "plane jet":
        vE = 0.5 * S * float(cumtrapz(f, XI)[j])                    # U_c S F(xi_f) / 2
        dlnQ = 0.5
    elif kind == "round jet":
        vE = S * float(cumtrapz(f * XI, XI)[j]) / x01               # U_c S G(xi_f) / xi_f
        dlnQ = 1.0
    else:
        vE = S * x01                                                # U_inf S xi_f (small deficit)
        dlnQ = 0.5
    stretch = 0.0
    if kind == "round jet":                                         # |V/r| / |dU/dr| at xi = 1 (exact continuity)
        Gi = cumtrapz(f * XI, XI)
        stretch = S * abs(Gi[i1] - f[i1]) / abs(fp[i1])
    return dict(row=name, S=S, x01=x01, W=x01, wmax=wmax, um=float(um), nut1=float(nut1), vE=float(vE),
                G1=float(vE / um), G2=float(vE), G3=float(um), G4=float(stretch), G5=dlnQ,
                Y_W=float(nut1 / (um * x01)), Y_h=float(nut1 / um), **(extra or {}))


def ml_row(r, S):
    """erf layer in eta = y/x, U1 = 1, U2 = r; S = (U_c/dU) (eta_0.9 - eta_0.1)."""
    dU, Uc = 1.0 - r, 0.5 * (1.0 + r)
    d = S * dU / Uc / (2.0 * erfinv(0.8))                            # eta_0.9 - eta_0.1 = 2 d erfinv(0.8)
    eta = np.linspace(-8 * d, 8 * d, 160001)
    g = 0.5 * (1 + erf(eta / d)); U = r + dU * g
    Up = dU * np.exp(-(eta / d) ** 2) / (np.sqrt(np.pi) * d)
    F0 = cumtrapz(U, eta)
    # tau(eta) = -int_{-inf}^{eta} (F0 + c) U' ; tau(+inf) = 0 fixes c
    c = -np.trapezoid(F0 * Up, eta) / np.trapezoid(Up, eta)
    F = F0 + c
    tau = -cumtrapz(F * Up, eta)
    k = int(np.argmax(tau))
    um = np.sqrt(tau[k])
    lo, hi = np.interp(0.01, g, eta), np.interp(0.99, g, eta)
    W = hi - lo
    nut_c = tau[k] / Up[k]                                           # at the stress peak (dividing streamline)
    half = 0.5 * (np.interp(0.9, g, eta) - np.interp(0.1, g, eta))   # half the 10-90 width, the y_1/2 analogue
    vE_hi, vE_lo = abs(np.interp(hi, eta, F)), abs(np.interp(lo, eta, F))
    return dict(row=f"ml{r:g}", S=S, W=float(W / half), um=float(um / dU), nut1=float(nut_c / (dU * half)),
                vE=float(vE_hi / dU), vE_lo=float(vE_lo / dU), G1=float(vE_hi / um), G1_lo=float(vE_lo / um),
                G2=float(vE_hi / dU), G3=float(um / dU), G4=0.0, G5=1.0,
                Y_W=float(nut_c / (um * W)), Y_h=float(nut_c / (um * half)), eta_peak_over_d=float(eta[k] / d))


def ekp_load(i):
    txt = (D / "wall_jet_ercoftac" / f"table{i}.dat").read_text().splitlines()
    rows = [list(map(float, l.split())) for l in txt if l.strip() and not l.startswith("#")]
    allU = np.array(sorted([r[:2] for r in rows]))
    full = np.array([r for r in rows if len(r) == 6])
    yf, inv = np.unique(full[:, 0], return_inverse=True)
    full = np.column_stack([yf] + [np.bincount(inv, full[:, c]) / np.bincount(inv) for c in range(1, 6)])
    xb = float(" ".join(txt[:6]).split("x/b =")[1].split()[0])
    return dict(xb=xb, yU=allU[:, 0] * 1e-3, U=allU[:, 1], y=full[:, 0] * 1e-3, uv=full[:, 5])


def ekp_station(d):
    yU, U = d["yU"], d["U"]
    im = int(np.argmax(U)); Um = float(U[im]); ymx = float(yU[im])
    j = im + int(np.argmax(U[im:] < 0.5 * Um))
    yh = float(np.interp(0.5 * Um, [U[j], U[j - 1]], [yU[j], yU[j - 1]]))
    # 1% edge: Gaussian tail fitted to U/Um over 1.3-2.0 y_1/2 above the maximum, if the data stop short
    m = (yU > 1.3 * yh) & (yU < 2.0 * yh) & (U > 0)
    a, b = np.polyfit(((yU[m] - ymx) / (yh - ymx)) ** 2, np.log(U[m] / Um), 1)
    de = ymx + (yh - ymx) * np.sqrt((np.log(0.01) - b) / a)
    y, uv = d["y"], d["uv"]
    # outer region: above the zero crossing of uv nearest the velocity maximum (sign of the outer stress at y_1/2)
    s_out = np.sign(np.interp(yh, y, uv))
    k = np.flatnonzero((y > 0.3 * ymx) & (y < yh))
    cross = [i for i in k[:-1] if np.sign(uv[i]) != s_out and np.sign(uv[i + 1]) == s_out]
    i0 = cross[-1] if cross else int(k[0])
    y0 = float(np.interp(0.0, [uv[i0] * s_out, uv[i0 + 1] * s_out], [y[i0], y[i0 + 1]]))
    outer = y > y0
    tmax = float(np.max(uv[outer] * s_out))
    # dU/dy at y_1/2: quadratic least squares over +-0.25 y_1/2
    mm = np.abs(yU - yh) < 0.25 * yh
    cq = np.polyfit(yU[mm] - yh, U[mm], 2)
    nut = float(np.interp(yh, y, uv) * s_out / abs(cq[1]))
    Q = float(np.trapezoid(np.append(U[yU < de], 0.01 * Um), np.append(yU[yU < de], de)))
    return dict(xb=d["xb"], Um=Um, ymax=ymx, yh=yh, de=float(de), y0=y0, W=float(de - y0), um=float(np.sqrt(tmax)),
                nut=nut, Q=Q)


def monotone_selection(order_vals, intervals):
    """True if, with rows ordered by G (ties grouped), a monotone sequence can be picked through the intervals.
    intervals: list of (lo, hi). Ties in G must share one value (intersection of their intervals)."""
    idx = np.argsort(order_vals, kind="stable")
    groups, cur, gv = [], [], None
    for i in idx:
        if gv is not None and abs(order_vals[i] - gv) > 1e-12:
            groups.append(cur); cur = []
        cur.append(i); gv = order_vals[i]
    groups.append(cur)
    iv = []
    for g in groups:
        lo = max(intervals[i][0] for i in g); hi = min(intervals[i][1] for i in g)
        if lo > hi:
            return False, "tied rows do not overlap"
        iv.append((lo, hi))
    for sgn in (1, -1):
        cur_v, ok = -np.inf, True
        for lo, hi in (iv if sgn == 1 else iv[::-1]):
            cur_v = max(cur_v, lo)
            if cur_v > hi:
                ok = False; break
        if ok:
            return True, "non-decreasing" if sgn == 1 else "non-increasing"
    return False, "no monotone selection"


if __name__ == "__main__":
    print("D44 data test T2: required nu_t at the half-width in Result 61's scales (u_m, W); data only, no solver.")
    print("Ledger #56. Intervals: the row's spreading-rate band (measurement spread), sqrt(S) scaling at fixed shape.\n")
    fgw, gw = gw_shape()
    fhcg, hcg = hcg_shape()
    fg = np.exp(-np.log(2) * XI ** 2)
    print(f"plane jet (GW): Gaussian tail ln f = {gw['tail_a']:.3f} xi^2 + {gw['tail_b']:.3f} beyond 2.5; "
          f"measured -uv/Uc^2 peak {gw['uv_peak']:.4f}")
    print(f"round jet (HCG fit): eta_1/2 {hcg['eta_half']:.4f}; fit -uv/Uc^2 peak {hcg['uv_peak']:.4f}\n")
    rows = {}
    for name, f, kind in (("plane jet", fgw, "plane jet"), ("round jet", fhcg, "round jet"),
                          ("plane wake", fg, "plane wake")):
        lo, hi = BANDS[name]
        rows[name] = [symmetric_row(name, f, kind, S) for S in (lo, np.sqrt(lo * hi), hi)]
    for r in (0.0, 0.6, 0.9):
        lo, hi = BANDS[f"ml{r:g}"]
        rows[f"ml{r:g}"] = [ml_row(r, S) for S in (lo, np.sqrt(lo * hi), hi)]
    st = [ekp_station(ekp_load(i)) for i in (7, 8, 9)]
    print("wall jet (EKP) stations: x/b, y_1/2 (mm), y0/y_1/2, delta_e/y_1/2 (Gaussian tail), u_m/U_m, nu_t(y_1/2)/(U_m y_1/2)")
    for s in st:
        print(f"   {s['xb']:5.0f}  {1e3 * s['yh']:.2f}  {s['y0'] / s['yh']:.3f}  {s['de'] / s['yh']:.3f}  "
              f"{s['um'] / s['Um']:.4f}  {s['nut'] / (s['Um'] * s['yh']):.5f}")
    xb = np.array([s["xb"] for s in st]); Q = np.array([s["Q"] for s in st])
    yh = np.array([s["yh"] for s in st]); Um = np.array([s["Um"] for s in st])
    b = 9.6e-3
    dQdx = np.gradient(Q, xb * b)
    dlnQ = np.gradient(np.log(Q), np.log(xb))
    Sw = np.gradient(yh, xb * b)
    wj = []
    for i, s in enumerate(st):
        um = s["um"] / s["Um"]; vE = dQdx[i] / s["Um"]
        wj.append(dict(row="wall jet", xb=s["xb"], S=float(Sw[i]), W=s["W"] / s["yh"], um=float(um),
                       nut1=s["nut"] / (s["Um"] * s["yh"]), vE=float(vE), G1=float(vE / um), G2=float(vE),
                       G3=float(um), G4=0.0, G5=float(dlnQ[i]),
                       Y_W=float(s["nut"] / (s["um"] * s["W"])), Y_h=float(s["nut"] / (s["um"] * s["yh"]))))
    rows["wall jet"] = wj
    print(f"   dy_1/2/dx {', '.join(f'{v:.4f}' for v in Sw)}; d ln Q / d ln x {', '.join(f'{v:.3f}' for v in dlnQ)}\n")

    print("| Row | S (lo / geo-mid / hi) | W/y_1/2 | u_m/U_s | v_E/U_s | G1 = v_E/u_m | G3 = u_m/U_s | G4 stretch | G5 dlnQ/dlnx "
          "| nu_t(y_1/2)/(U_s y_1/2) | Y_W = nu_t/(u_m W) | Y_h = nu_t/(u_m y_1/2) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    fmt3 = lambda key, rr: " / ".join(f"{q[key]:.4f}" for q in rr)
    for name, rr in rows.items():
        print(f"| {name} | {fmt3('S', rr)} | {fmt3('W', rr)} | {fmt3('um', rr)} | {fmt3('vE', rr)} | {fmt3('G1', rr)} | "
              f"{fmt3('G3', rr)} | {fmt3('G4', rr)} | {fmt3('G5', rr)} | {fmt3('nut1', rr)} | {fmt3('Y_W', rr)} | {fmt3('Y_h', rr)} |")
    print("(wall jet: the three entries are the stations x/b 100 / 150 / 200, not a band)\n")

    names = list(rows)
    out = {"rows": rows, "T2": {}}
    print("T2: does one group order the required Y across the seven rows? (monotone selection through the intervals)")
    for gk, gname in (("G1", "v_E/u_m (R61's group)"), ("G2", "v_E/U_s (entrainment / velocity difference)"),
                      ("G3", "u_m/U_s"), ("G4", "axisymmetric stretching |V/r|/|dU/dr| at y_1/2"),
                      ("G5", "d ln Q / d ln x (mass-flux growth at fixed momentum flux)")):
        g = [float(np.mean([q[gk] for q in rows[n]])) for n in names]
        for yk in ("Y_W", "Y_h"):
            iv = [(min(q[yk] for q in rows[n]), max(q[yk] for q in rows[n])) for n in names]
            ok, how = monotone_selection(g, iv)
            out["T2"][f"{gk}/{yk}"] = dict(pass_=ok, how=how)
            print(f"   {gk} {gname:55s} {yk}: {'PASS' if ok else 'FAIL'} ({how})")
        print("      order by G: " + ", ".join(f"{names[i]} {g[i]:.3f}" for i in np.argsort(g, kind="stable")))
    iv = [(min(q["Y_W"] for q in rows[n]), max(q["Y_W"] for q in rows[n])) for n in names]
    lo, hi = max(a for a, _ in iv), min(b_ for _, b_ in iv)
    print(f"\n   one constant Y_W for all seven rows (no group): intersection [{lo:.4f}, {hi:.4f}] "
          f"{'non-empty' if lo <= hi else 'EMPTY'}")
    iv = [(min(q["Y_h"] for q in rows[n]), max(q["Y_h"] for q in rows[n])) for n in names]
    lo, hi = max(a for a, _ in iv), min(b_ for _, b_ in iv)
    print(f"   one constant Y_h for all seven rows (no group): intersection [{lo:.4f}, {hi:.4f}] "
          f"{'non-empty' if lo <= hi else 'EMPTY'}")
    json.dump(out, open(Path(__file__).with_suffix(".json"), "w"), indent=1, default=float)
