"""Can the 1-D benchmark's targets all be met at once? (reports/turbmom_ops/b1d/target_consistency.md)

Run:  python validation/turbmom_b1d_target_consistency.py
Data only: no model is run or read.  "Present" limits are those of the first edition (b1d/edition1/). Parts marked "after the audit" answer
reports/turbmom_ops/judge/b1d_target_consistency_audit.md and were not in the criteria. Criteria committed beforehand in
reports/turbmom_ops/b1d/target_consistency_criteria.md. F4 (injection/suction) rows are never touched.
"""
import json
import os
import re

import numpy as np
from scipy.optimize import linprog, minimize_scalar

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "data")


def load_rows():
    out = {}
    for f in ("rows.json", "rows_f7_f5t.json"):
        for r in json.load(open(os.path.join(ROOT, "reports", "turbmom_ops", "b1d", "edition1", f)))["rows"]:
            if r["family"] != "F4":
                out[r["row_id"]] = r
    return out


R = load_rows()


def rows(prefix):
    return [r for k, r in R.items() if k.startswith(prefix)]


def numbers(path, ncol=2):
    """Rows of the file that hold at least ncol numbers and nothing else."""
    out = []
    for line in open(path, errors="replace"):
        try:
            v = [float(x) for x in line.split()]
        except ValueError:
            continue
        if len(v) >= ncol:
            out.append(v)
    return out


def verdict(g, u):
    if g + u <= 1:
        return "consistent"
    if g - u > 1:
        return "CONTRADICTORY"
    if u >= 1 and abs(g - 1) <= u:
        return "can't tell"
    return "marginal"


def minimax(X, y, tol):
    """(largest |X c - y| / tol at its smallest, c)."""
    X, y, tol = np.asarray(X, float), np.asarray(y, float), np.asarray(tol, float)
    n = X.shape[1]
    A = np.block([[X, -tol[:, None]], [-X, -tol[:, None]]])
    res = linprog(np.r_[np.zeros(n), 1.0], A_ub=A, b_ub=np.r_[y, -y], bounds=[(None, None)] * n + [(0, None)])
    assert res.status == 0, res.message
    return float(res.x[-1]), res.x[:n]


FORMS = {"a + b ln Re": lambda re_: np.c_[np.ones_like(re_), np.log(re_)],
         "a + b ln Re + c/Re": lambda re_: np.c_[np.ones_like(re_), np.log(re_), 1.0 / re_]}


def group(name, ret, up, wrel, forms=FORMS):
    """One law U+(Re_tau) through a group of rows; returns the fitted forms."""
    ret, up, wrel = np.array(ret, float), np.array(up, float), np.array(wrel, float)
    fits = {}
    for f, X in forms.items():
        g, c = minimax(X(ret), up, wrel * up)
        fits[f] = (g, c, X)
    gs = [v[0] for v in fits.values()]
    g, u = 0.5 * (max(gs) + min(gs)), 0.5 * (max(gs) - min(gs))
    print("  %-34s %2d rows | largest miss/limit by form: %s | %s"
          % (name, len(up), ", ".join("%.2f" % v for v in gs), verdict(g, u)))
    if g - u > 1:
        for f, (gg, c, X) in fits.items():
            miss = (up - X(ret) @ c) / (wrel * up)
            print("      %-20s row minus law over limit, by Re_tau: %s"
                  % (f, ", ".join("%.0f %+.2f" % (a, b) for a, b in sorted(zip(ret, miss)))))
        for i in np.argsort(ret):
            keep = np.arange(len(up)) != i
            rest = [minimax(X(ret[keep]), up[keep], (wrel * up)[keep])[0] for X in forms.values()]
            if max(rest) <= 1:
                print("      without the row at Re_tau %.0f every form fits: %s"
                      % (ret[i], ", ".join("%.2f" % v for v in rest)))
        richer = minimax(np.c_[np.ones_like(ret), np.log(ret), 1 / ret, 1 / ret**2], up, wrel * up)[0]
        print("      a form not listed beforehand, a + b ln Re + c/Re + d/Re^2: %.2f" % richer)
    return fits


def law_value(fit, ret):
    return float((fit[2](np.atleast_1d(ret)) @ fit[1])[0])


def pair(name, t1, t2_by_bridge, w1, w2, unit=""):
    t2 = np.array(list(t2_by_bridge), float)
    mid = 0.5 * (t2.max() + t2.min())
    g = abs(t1 - mid) / (w1 + w2)
    u = 0.5 * (t2.max() - t2.min()) / (w1 + w2)
    print("  %-48s %10.5g against %s%s | gap %.2f, bridge %.2f (limit units) | %s"
          % (name, t1, " / ".join("%.5g" % v for v in t2), unit, g, u, verdict(g, u)))
    return g, u


def at_reb(fit, reb):
    """Re_tau at which the law gives Re_b = Re_tau U+."""
    x = reb / 20.0
    for _ in range(60):
        x = reb / law_value(fit, x)
    return x


# ------------------------------------------------------------------ Part A: Corenflos
CP = os.path.join(DATA, "couette_poiseuille_corenflos")
ST = os.path.join(DATA, "couette_poiseuille_corenflos_stations")
H, NU = 0.0297, 1.5e-5
CASES = {line.split()[0]: [float(v) for v in line.split()[1:]]
         for line in open(os.path.join(CP, "corenflos_cases.dat")) if line.strip() and not line.startswith("#")}
# name: (profile files, station file, sign of the shear on the moving wall)
FILES = {"pure_poiseuille": (["poispur1"], None, -1), "poiseuille_type": (["typpoi5"], "etabtp", -1),
         "intermediate_type": (["typint5"], "etabti", 0), "couette_type": (["typcou4", "typcou5"], "etabtc", 1)}
LAWS = ((0.41, 5.0), (0.40, 5.5), (0.384, 4.17))


def reichardt(yp, k, B):
    return np.log1p(k * yp) / k + (B - np.log(k) / k) * (1 - np.exp(-yp / 11) - yp / 11 * np.exp(-yp / 3))


def profile(name):
    a = np.array(numbers(os.path.join(CP, "corenflos_%s.dat" % name), 9))
    a = a[np.argsort(a[:, 0])]
    return dict(zip(("y", "U", "V", "W", "u", "v", "w", "uv", "uw"), a.T))


def stress_balance(p, case, ut_f):
    """Total stress (units of the tabulated fixed-wall u_tau^2) fitted by a line: values at the moving and fixed walls."""
    Re_q = CASES[case][0]
    Uq = Re_q * NU / H
    have = np.isfinite(p["U"])
    y, U = p["y"][have], p["U"][have]
    dU = np.gradient(U, y)
    sel = np.isfinite(p["uv"]) & (p["y"] >= 0.1) & (p["y"] <= 0.9)
    S = p["uv"][sel] - NU * Uq / (H * ut_f**2) * np.interp(p["y"][sel], y, dU)
    c = np.polyfit(p["y"][sel], S, 1)
    rms = float(np.sqrt(np.mean((np.polyval(c, p["y"][sel]) - S)**2)))
    return np.polyval(c, 0.0), np.polyval(c, 1.0), rms


def wall_points(p, case, wall, ut):
    Re_q, Re_w = CASES[case][:2]
    Uq = Re_q * NU / H
    have = np.isfinite(p["U"])
    y, U = p["y"][have], p["U"][have] * Uq
    if wall == "fixed":
        dist, vel = (1 - y) * H, U
    else:
        dist, vel = y * H, np.abs(Re_w * NU / H - U)
    yp = dist * ut / NU
    sel = (yp > 5) & (yp < 100) & (dist <= 0.25 * H)
    o = np.argsort(dist[sel])
    return dist[sel][o], vel[sel][o]


def fit_ut(dist, vel, law, ymin=5.0, nominal=None):
    if nominal is not None:
        keep = dist * nominal / NU > ymin
        dist, vel = dist[keep], vel[keep]
    res = minimize_scalar(lambda u: np.sum((vel / u - reichardt(dist * u / NU, *law))**2), bounds=(0.01, 0.4),
                          method="bounded", options={"xatol": 1e-7})
    return float(res.x), len(dist)


def dns_profile(kind):
    if kind == "couette":
        a = np.array(numbers(os.path.join(DATA, "couette_dns", "coue171.dat"), 7))
    else:
        a = np.array(numbers(os.path.join(DATA, "channel_dns", "hoyas_jimenez_Re180.prof"), 7))
    return a[:, 1], a[:, 2]                                       # y+, U+


def control_bias(dist, ut, kind, law, ymin):
    """The same fit on DNS values taken at the experiment's points: fitted u_tau over true."""
    yp, Up = dns_profile(kind)
    vel = ut * np.interp(dist * ut / NU, yp, Up)
    return fit_ut(dist, vel, law, ymin, nominal=ut)[0] / ut


def part_a():
    print("A. Corenflos: routes to u_tau against the source page's table (value of the route / tabulated - 1)")
    summary = {}
    for case, (files, station, msign) in FILES.items():
        Re_q, Re_w, _, um, uf = CASES[case]
        print("\n  %s: Re_q %.0f, Re_w %.0f, tabulated u_tau moving %.3f, fixed %.3f m/s" % (case, Re_q, Re_w, um, uf))
        for fn in files:
            p = profile(fn)
            S0, S1, rms = stress_balance(p, case, uf)
            em, ef = np.sign(S0) * np.sqrt(abs(S0)) * uf, np.sqrt(S1) * uf
            want = {-1: "-", 0: "about 0", 1: "+"}[msign]
            print("    %-8s stress balance: total stress at moving wall %+.3f (tabulated %+.3f, sign expected %s), at "
                  "fixed wall %+.3f (tabulated +1); rms about the line %.3f"
                  % (fn, S0, msign * (um / uf)**2, want, S1, rms))
            summary[(case, "fixed", fn, "stress")] = ef / uf - 1
            if um >= 0.07:
                summary[(case, "moving", fn, "stress")] = abs(em) / um - 1
            for wall, ut in (("fixed", uf), ("moving", um)):
                if ut < 0.07:
                    print("    %-8s wall law, %s wall: not applied (tabulated u_tau %.3f m/s)" % (fn, wall, ut))
                    continue
                kind = "couette" if case == "couette_type" else "channel"
                dist, vel = wall_points(p, case, wall, ut)
                for ymin in (5.0, 30.0):
                    out = []
                    for law in LAWS:
                        u, n = fit_ut(dist, vel, law, ymin, nominal=ut)
                        bias = control_bias(dist, ut, kind, law, ymin)
                        out.append((u / ut - 1, bias - 1, (u / bias) / ut - 1, n))
                    print("    %-8s wall law, %-6s wall, y+ > %2.0f (%2d points): %s" % (fn, wall, ymin, out[0][3], "; ".join(
                        "(%.3g, %.3g) %+.1f%% [control %+.1f%%] -> %+.1f%%" % (law[0], law[1], 100 * o[0], 100 * o[1], 100 * o[2])
                        for law, o in zip(LAWS, out))))
                    if ymin == 5.0:
                        summary[(case, wall, fn, "law")] = [o[2] for o in out]
            # three-dimensionality, centre values
            mid = (p["y"] > 0.2) & (p["y"] < 0.8)
            print("    %-8s 3-D: largest |W/Uq| %.4f, |uw|/u_tau,f^2 %.3f over 0.2 < y/h < 0.8"
                  % (fn, np.nanmax(np.abs(p["W"][mid])), np.nanmax(np.abs(p["uw"][mid]))))
        if station:
            stations(case, station)
    return summary


def station_data(name):
    """{station: (y, U)}"""
    out = {}
    cur = None
    for line in open(os.path.join(ST, "corenflos_%s.dat" % name)):
        m = re.search(r"Measurement Station (\d)", line)
        if m:
            cur = int(m.group(1))
        if not line.strip() or line.startswith("#"):
            continue
        v = [float(x) for x in line.split()]
        if name == "etabtp":                                      # stations side by side, the later ones may run out
            for i in range(len(v) // 3):
                out.setdefault(i + 1, []).append(v[3 * i:3 * i + 2])
        else:
            out.setdefault(cur, []).append(v[:2])
    return {s: tuple(np.array(sorted(a)).T) for s, a in out.items()}


def stations(case, name):
    Re_q, Re_w = CASES[case][:2]
    Uw = Re_w / Re_q
    d = station_data(name)
    flow = {}
    for s, (y, U) in sorted(d.items()):
        yy, UU = np.r_[0.0, y, 1.0], np.r_[Uw if s > 1 else 0.0, U, 0.0]
        flow[s] = float(np.sum(0.5 * (UU[1:] + UU[:-1]) * np.diff(yy)))
    print("    flow rate, integral of U/Uq (1 if two-dimensional): %s"
          % ", ".join("station %d %.3f" % (s, v) for s, v in flow.items()))
    y4, U4 = d[4]
    y5, U5 = d[5]
    mid = (y5 > 0.02) & (y5 < 0.98)
    diff = (U5[mid] - np.interp(y5[mid], y4, U4)) / Uw
    half = float(np.interp(0.5, y5, U5))
    print("    station 5 - station 4: largest |dU|/U_w %.3f, mean %+.3f | U(h/2)/U_w at stations 4, 5: %.3f, %.3f"
          % (np.abs(diff).max(), diff.mean(), np.interp(0.5, y4, U4) / Uw, half / Uw))


# ------------------------------------------------------------------ Part B
def part_b():
    print("\nB. groups of rows, one law per group")
    ch = rows("channel.Ub")
    chf = group("channel", [r["parameters"]["Re_tau_grid"] for r in ch], [r["value_centre"] for r in ch], [r["w"] for r in ch])
    pi = rows("pipe.Ub")
    pif = group("pipe (DNS)", [r["parameters"]["Re_tau"] for r in pi], [r["value_centre"] for r in pi], [r["w"] for r in pi])
    sp = rows("superpipe")
    spre = [r["parameters"]["Re_tau"] for r in sp]
    spu = [np.sqrt(8 / r["value_centre"]) for r in sp]
    spw = [r["w"] / 2 for r in sp]
    spf = group("Superpipe", spre, spu, spw)
    both = group("pipe DNS and Superpipe together", [r["parameters"]["Re_tau"] for r in pi] + spre,
                 [r["value_centre"] for r in pi] + spu, [r["w"] for r in pi] + spw)
    oc = rows("open_channel")
    group("open channel", [r["parameters"]["Re_tau"] for r in oc], [r["value_centre"] for r in oc], [r["w"] for r in oc])
    co = rows("couette.Cf")
    cof = group("plane Couette", [r["parameters"]["Re_tau"] for r in co], [np.sqrt(2 / r["value_centre"]) for r in co],
                [r["w"] / 2 for r in co])

    print("\n  comparisons through a bridge")
    ssp = [r for r in ch if "934" in r["row_id"]][0]
    # control for Part A: the experiment's pure Poiseuille inflow against the channel rows (not a scored row)
    reb = CASES["pure_poiseuille"][0] / 2
    pred = [at_reb(f, reb) for f in chf.values()]
    tab = CASES["pure_poiseuille"][3] * (H / 2) / NU
    print("  control: Corenflos pure Poiseuille tabulated Re_tau %.1f; channel law at U_b h/nu %.0f: %s (%+.1f%%)"
          % (tab, reb, " / ".join("%.1f" % v for v in pred), 100 * (tab / np.mean(pred) - 1)))
    # annulus at radius ratio 0.99 against the channel law at the same bulk Reynolds number (R_b on the full gap)
    for wall in ("i", "o"):
        r = R["annulus_axial.Cf_%s.alpha0.99" % wall]
        reh = r["parameters"]["R_b"] / 2
        pred = [2 / law_value(f, at_reb(f, reh))**2 for f in chf.values()]
        pair("annulus 0.99, C_f %s wall / channel law (Re_tau %.0f)" % (wall, at_reb(list(chf.values())[0], reh)),
             r["value_centre"], pred, r["w"] * r["value_centre"], R["channel.Ub.Re186"]["w"] * 2 * r["value_centre"])
    # rotation to zero: the rotating-channel source's Ro = 0 cases
    tab = np.array(numbers(os.path.join(DATA, "rotating_channel_dns", "brethouwer2017_table1.dat"), 5))
    for reb, ro, ret in ((31600, 0, None), (20000, 0, None)):
        ret = tab[(tab[:, 0] == reb) & (tab[:, 1] == 0), 2][0]
        pred = [at_reb(f, reb) for f in chf.values()]
        pair("rotating channel source at Ro 0, Re_b %d: Re_tau" % reb, ret, pred, 0.005 * ret, ssp["w"] * ret)
    # rotation to zero in the pipe: the source's N = 0 cases against the pipe rows at the same Re_b
    summ = np.array([[float(v) if v != "-" else np.nan for v in line.split()]
                     for line in open(os.path.join(DATA, "rotating_pipe_dns", "summary_all_cases.dat"))
                     if line.strip() and not line.startswith("#")])
    for r in pi:
        sel = summ[(np.abs(summ[:, 8] - r["parameters"]["Re_b"]) < 5) & (summ[:, 2] == 0)]
        if len(sel):
            lam = 8 / r["value_centre"]**2
            pair("rotating-pipe source N 0 / pipe row, Re_b %.0f: lambda" % r["parameters"]["Re_b"], sel[0, 11] * 1e-3,
                 [lam], 0.01 * lam, 2 * r["w"] * lam)
    pred = []
    for f in both.values():
        x = at_reb(f, 133000 / 2)                                  # radius-based: Re_tau U+ = Re_b / 2
        pred.append(8 / law_value(f, x)**2)
    pair("rotating-pipe source N 0 / pipe and Superpipe law, Re_b 133000", 16.5007e-3, pred, 0.01 * 16.5e-3, 0.01 * 16.5e-3)
    # Couette-Poiseuille zero-stress wall: CPQS against Cheng in the common Re = U h / nu
    cp = {r["row_id"].split(".")[-1]: r for r in rows("cp_cpqs")}
    tau = {k: r["parameters"]["tau_APG_over_tau_FPG"] for k, r in cp.items()}

    def zeroed(a, b):
        wa = -tau[b] / (tau[a] - tau[b])
        return wa * cp[a]["value_centre"] + (1 - wa) * cp[b]["value_centre"]

    reu = np.array([3000.0, 6000.0, 12000.0])
    val = np.array([cp["C3000a"]["value_centre"], zeroed("C6000a", "C6000b"), zeroed("C12000a", "C12000b")])
    print("  CPQS at zero residual stress: Re_tau %s at Re %s" % (np.round(val, 1), reu.astype(int)))
    for name in ("Re4000", "Re6000"):
        r = R["cp_cheng.Retau_top." + name]
        rec = r["parameters"]["Re"] * np.cos(np.radians(r["parameters"]["theta_c_deg"]))
        pred = []
        for X in FORMS.values():                                   # U/u_tau as a law in ln Re_tau
            _, c = minimax(X(val), reu / val, 0.005 * reu / val)
            x = rec / 20.0
            for _ in range(60):
                x = rec / float((X(np.atleast_1d(x)) @ c)[0])
            pred.append(x)
        pred.append(float(np.exp(np.polyfit(np.log(reu[:2]), np.log(val[:2]), 1) @ [np.log(rec), 1])))
        pair("Cheng %s (U_c h/nu %.0f) / CPQS" % (name, rec), r["value_centre"], pred, 0.005 * r["value_centre"],
             0.005 * r["value_centre"])
    # Couette-type Corenflos row against the Couette rows
    rec = 5.0 / 2 * (H / 2) / NU
    pred = [at_reb(f, rec) for f in cof.values()]
    for wall in ("fixed", "moving"):
        r = R["cp_corenflos.Retau_%s.couette_type.typcou4" % wall]
        pair("Corenflos Couette-type, %s wall / Couette law at U_c h/nu %.0f" % (wall, rec), r["value_centre"], pred,
             0.01 * r["value_centre"], 0.005 * r["value_centre"])
    # fully rough pipe
    ro = rows("rough_pipe")
    lr = np.log10([r["parameters"]["r_over_k"] for r in ro])
    y = np.array([r["value_centre"]**-0.5 for r in ro])
    tol = np.array([r["w"] / 2 for r in ro]) * y
    g1, c1 = minimax(np.c_[np.ones_like(lr), lr], y, tol)
    g2, c2 = minimax(np.ones((len(lr), 1)), y - 2 * lr, tol)
    print("  rough pipe, 1/sqrt(lambda) = a + b log10(r/k): b free %.3f -> miss/limit %.2f; b = 2 (a %.3f) -> %.2f | %s"
          % (c1[1], g1, c2[0], g2, verdict(0.5 * (g1 + g2), 0.5 * abs(g2 - g1))))
    a, b = R["rough_channel.dU.Retau750.kplus75"], R["rough_channel.dU.Retau1000.kplus100"]
    d = b["value_centre"] - a["value_centre"]
    pair("rough channel dU+(k+ 100) - dU+(k+ 75) / log law slope", d,
         [np.log(100 / 75) / k for k in (0.38, 0.42)], a["w"], b["w"])
    pair("mixing layers, S at r = 0 / r = 0.6", R["free_shear.S.mixing_r0"]["value_centre"],
         [R["free_shear.S.mixing_r06"]["value_centre"]],
         R["free_shear.S.mixing_r0"]["w"] * R["free_shear.S.mixing_r0"]["value_centre"],
         R["free_shear.S.mixing_r06"]["w"] * R["free_shear.S.mixing_r06"]["value_centre"])
    compressible(chf, pif)


def compressible(chf, pif):
    """Mach to 0: the source's own transformed bulk velocity against the incompressible law of the same geometry."""
    print("\n  supersonic against incompressible: Delta C_f = -2 Delta U_b+ of the transformed profile from the law of "
          "the incompressible rows\n  bridges: van Driest (law at Re_tau) and Trettel-Larsson (law at the semi-local "
          "Re_tau at the centre)")
    for geo, sub, law, names in (("channel", "supchan", chf, ("CH15A", "CH15B", "CH15C", "CH3")),
                                 ("pipe", "suppipe", pif, ("P15A", "P15B", "P15C"))):
        for n in names:
            a = np.array(numbers(os.path.join(DATA, "compressible_dns", "%s_%s.dat" % (sub, n)), 18 if geo == "channel" else 13))
            a = a[np.argsort(a[:, 0])]
            y = a[:, 0]

            def bulk(q):
                wgt = (1 - y) if geo == "pipe" else np.ones_like(y)
                f = q * wgt
                return np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(y)) / np.sum(0.5 * (wgt[1:] + wgt[:-1]) * np.diff(y))

            r = R["compressible_%s.Cf.%s" % (geo, n)]
            dev = []
            for col, ret in ((4, r["parameters"]["Re_tau"]), (5, a[-1, 2])):
                devs = [-2 * (bulk(a[:, col]) / law_value(f, ret) - 1) for f in law.values()]
                dev.append(float(np.mean(devs)))
            tol = r["w"] + 0.01
            g, u = abs(0.5 * sum(dev)) / tol, 0.5 * abs(dev[0] - dev[1]) / tol
            print("  %-6s M %.1f Re_tau %4.0f: Delta C_f van Driest %+.1f%%, Trettel-Larsson %+.1f%% | gap %.2f, bridge "
                  "%.2f | the rule applied mechanically says %s" % (n, r["parameters"]["M_b"], r["parameters"]["Re_tau"],
                                                                 100 * dev[0], 100 * dev[1], g, u, verdict(g, u)))
    print("  reported as can't tell: these rows are not a limit of the incompressible ones (M 1.5 and 3, not M to 0), "
          "so any smooth dependence on M fits them; the transforms are models of that dependence, not bridges")


def extra():
    """Added after computing the listed groups: near-zero stress on the moving wall."""
    print("\n  added after computing: near-zero moving-wall stress, fixed wall Re_tau against U_c h/nu")
    pts = {"Cheng Re 1000": (1000 * np.cos(np.radians(33.5)), 89.8), "Cheng Re 4000": (4000 * np.cos(np.radians(36.0)), 304.0)}
    (x0, y0), (x1, y1) = pts.values()
    kkh, cor = R["cp_kkh.Retau_fixed.CP3"], R["cp_corenflos.Retau_fixed.intermediate_type"]
    for name, r, rec in (("KKH CP3", kkh, 3000 / 2.0), ("Corenflos intermediate", cor, 3.0 / 2 * (H / 2) / NU)):
        power = y0 * (rec / x0)**(np.log(y1 / y0) / np.log(x1 / x0))
        lin = y0 + (y1 - y0) * (rec - x0) / (x1 - x0)
        print("  %-24s U_c h/nu %.0f: row %.1f; zero-friction family interpolated %.1f (power) / %.1f (linear)"
              % (name, rec, r["value_centre"], power, lin))


def row_table(summary):
    print("\nsource against itself, scored Corenflos rows (largest |route / tabulated - 1|; limit of each row 1%)")
    for wall, case in (("fixed", "poiseuille_type"), ("fixed", "intermediate_type"), ("fixed", "couette_type"),
                       ("moving", "poiseuille_type"), ("moving", "couette_type")):
        files = ["typcou4"] if case == "couette_type" else [FILES[case][0][0]]     # the station the row reads
        sb = [summary[(case, wall, f, "stress")] for f in files]
        law = [v for f in files for v in summary[(case, wall, f, "law")]]
        print("  %-6s %-18s stress balance %+.1f%% | wall law %+.1f%% to %+.1f%% | with itself %.1f%%"
              % (wall, case, 100 * sb[0], 100 * min(law), 100 * max(law), 100 * max(map(abs, sb + law))))


# ------------------------------------------------------------------ after the audit
KKH = {"CP1": (148.0, 79.0), "CP2": (152.0, 49.0), "CP3": (154.0, 17.7)}


def kkh_case(n):
    """(Re_w, Re_q) on the full gap, and the file."""
    a = np.array(numbers(os.path.join(DATA, "couette_poiseuille_kkh", "kkh_%s.dat" % n.lower()), 7))
    y, U = a[:, 0], a[:, 1]
    uf = KKH[n][0]
    re_q = float(np.sum(0.5 * (U[1:] + U[:-1]) * np.diff(y))) * uf      # U+ integrated over y/delta in 0..2
    return 2 * R["cp_kkh.Retau_fixed." + n]["case_inputs"]["Uw_delta_over_nu"], re_q, a


def point_by_point(case="couette_type", fn="typcou4"):
    print("\n  after the audit: u_tau over tabulated at each near-wall point of %s, inverted against Couette DNS (y+ with "
          "the tabulated value)" % fn)
    Re_q, Re_w, _, um, uf = CASES[case]
    yp_d, Up_d = dns_profile("couette")
    p = profile(fn)
    for wall, ut in (("fixed", uf), ("moving", um)):
        dist, vel = wall_points(p, case, wall, ut)
        out = []
        for d, v in zip(dist, vel):
            res = minimize_scalar(lambda u: (u * np.interp(d * u / NU, yp_d, Up_d) - v)**2, bounds=(0.02, 0.4),
                                  method="bounded", options={"xatol": 1e-8})
            out.append("y+ %.0f %+.0f%%" % (d * ut / NU, 100 * (res.x / ut - 1)))
        have = np.isfinite(p["U"])
        y, U = p["y"][have], p["U"][have] * Re_q * NU / H
        d_all, v_all = ((1 - y) * H, U) if wall == "fixed" else (y * H, np.abs(Re_w * NU / H - U))
        near = np.argsort(d_all)[:2]
        print("    %-6s wall: %s" % (wall, ", ".join(out)))
        print("    %-6s wall, U+ cannot exceed y+: the two points nearest the wall need u_tau at least %s from tabulated"
              % (wall, " and ".join("%+.1f%%" % (100 * (np.sqrt(v_all[i] * NU / d_all[i]) / ut - 1)) for i in near)))


STRESS = {}
NEW = {}


def fit_windows():
    print("\n  after the audit: the stress-balance route with other fit windows, value / tabulated - 1")
    windows = ((0.0, 1.0), (0.1, 0.9), (0.2, 0.8), (0.3, 0.7), (0.1, 0.5), (0.5, 0.9))
    for case, fn in (("poiseuille_type", "typpoi5"), ("intermediate_type", "typint5"), ("couette_type", "typcou4")):
        Re_q, _, _, um, uf = CASES[case]
        p = profile(fn)
        Uq = Re_q * NU / H
        have = np.isfinite(p["U"])
        dU = np.gradient(p["U"][have], p["y"][have])
        vals = {"fixed": [], "moving": []}
        for lo, hi in windows:
            sel = np.isfinite(p["uv"]) & (p["y"] >= lo) & (p["y"] <= hi)
            S = p["uv"][sel] - NU * Uq / (H * uf**2) * np.interp(p["y"][sel], p["y"][have], dU)
            c = np.polyfit(p["y"][sel], S, 1)
            vals["fixed"].append(np.sqrt(abs(np.polyval(c, 1.0))) - 1)
            vals["moving"].append(np.sqrt(abs(np.polyval(c, 0.0))) * uf / um - 1)
        for wall in ("fixed", "moving"):
            if wall == "fixed" or um >= 0.07:
                print("    %-18s %-6s wall: %+.1f%% to %+.1f%% over windows about the centre, %+.1f%% to %+.1f%% with "
                      "the half-gap windows too" % (case, wall, 100 * min(vals[wall][:4]), 100 * max(vals[wall][:4]),
                                                     100 * min(vals[wall]), 100 * max(vals[wall])))
                STRESS[(case, wall)] = (max(map(abs, vals[wall][:4])), max(map(abs, vals[wall])))


def kkh_control():
    print("\n  after the audit: the wall-law route with the KKH case of matching stress profile as control, y+ > 5, "
          "constants (0.41, 5)")
    law = LAWS[0]
    for case, fn, wall, kk in (("poiseuille_type", "typpoi5", "moving", "CP1"), ("poiseuille_type", "typpoi5", "fixed", "CP1"),
                               ("intermediate_type", "typint5", "fixed", "CP1"),
                               ("intermediate_type", "typint5", "fixed", "CP3")):
        _, _, a = kkh_case(kk)
        y, U = a[:, 0], a[:, 1]                                    # y/delta from KKH's fixed wall
        uf, um = KKH[kk]
        if wall == "fixed":
            yp, Up = y * uf, U
        else:
            o = np.argsort(2 - y)
            yp, Up = (2 - y[o]) * um, np.abs(U[-1] - U[o]) * uf / um
        ut = CASES[case][3] if wall == "moving" else CASES[case][4]
        dist, vel = wall_points(profile(fn), case, wall, ut)
        u = fit_ut(dist, vel, law, 5.0, nominal=ut)[0]
        true_vel = ut * np.interp(dist * ut / NU, yp, Up)
        bias = fit_ut(dist, true_vel, law, 5.0, nominal=ut)[0] / ut
        print("    %-18s %-6s wall, control KKH %s (bias %+.1f%%): %+.1f%%"
              % (case, wall, kk, 100 * (bias - 1), 100 * (u / bias / ut - 1)))


def carried(re_w, re_q):
    """KKH carried to a case (Re_w, Re_q): Re_tau / Re_q^n as a function of r = Re_q / Re_w, several bridges."""
    cases = {n: kkh_case(n)[:2] for n in KKH}
    r = np.array([cases[n][1] / cases[n][0] for n in ("CP3", "CP2", "CP1")])
    out = {"fixed": [], "moving": []}
    for n_exp in (0.875, 0.92):
        for wall, i, pw in (("fixed", 0, 1.0), ("moving", 1, 2.0)):
            F = np.array([(KKH[n][i] / cases[n][1]**n_exp)**pw for n in ("CP3", "CP2", "CP1")])   # stress for moving
            x = re_q / re_w
            j = 0 if x < r[1] else 1
            line = F[j] + (F[j + 1] - F[j]) * (x - r[j]) / (r[j + 1] - r[j])
            quad = np.polyval(np.polyfit(r, F, 2), x)
            for v in (line, quad):
                out[wall].append(max(v, 0.0)**(1 / pw) * re_q**n_exp)
    return out


def kkh_comparison():
    print("\n  after the audit (replaces 'can't tell'): KKH carried to Corenflos' flow rate and wall speed")
    for n in KKH:
        rw, rq, _ = kkh_case(n)
        print("    KKH %s: Re_w %.0f, Re_q %.0f (full gap)" % (n, rw, rq))
    res = {}
    for case, walls in (("intermediate_type", ("fixed",)), ("poiseuille_type", ("fixed", "moving"))):
        Re_q, Re_w = CASES[case][:2]
        c = carried(Re_w, Re_q)
        for wall in walls:
            r = R["cp_corenflos.Retau_%s.%s" % (wall, case)]
            v = np.array(c[wall])
            d = v / r["value_centre"] - 1
            other = {("intermediate_type", "fixed"): 0.005, ("poiseuille_type", "fixed"): 0.0090894,
                     ("poiseuille_type", "moving"): 0.0843078}[(case, wall)]
            tol = (0.01 + other) * r["value_centre"]
            g, u = abs(np.mean(v) - r["value_centre"]) / tol, 0.5 * (v.max() - v.min()) / tol
            print("    %-18s %-6s: row %.1f, KKH carried %.1f to %.1f (%+.1f%% to %+.1f%%) | gap %.1f, bridge %.1f | %s"
                  % (case, wall, r["value_centre"], v.min(), v.max(), 100 * d.min(), 100 * d.max(), g, u, verdict(g, u)))
            res[(case, wall)] = d
    return res


def amendment(res):
    """Limits under the two one-parameter readings of SPEC 5 b's "within 2%", and what they do to each pair."""
    print("\n  after the audit: SPEC 5 b with a reference within 2%% in ONE parameter; difference after removing that "
          "parameter's difference with a Re^n trend (n 0.875 shown; n 0.92 differs by under 0.2 points)")
    name = {"poiseuille_type": "poiseuille_type", "intermediate_type": "intermediate_type"}
    lim = {}
    for reading, idx, kk, case in (("wall speed", 1, "CP3", "intermediate_type"), ("flow rate", 0, "CP2", "poiseuille_type")):
        rw, rq, _ = kkh_case(kk)
        kv, cv = (rw, CASES[case][1]) if reading == "wall speed" else (rq, CASES[case][0])
        print("    %s reading: KKH %s against Corenflos %s, parameter %.1f%% apart" % (reading, kk, name[case],
                                                                                    100 * abs(kv / cv - 1)))
        for wall, i, um in (("fixed", 0, CASES[case][4]), ("moving", 1, CASES[case][3])):
            k = R["cp_kkh.Retau_%s.%s" % (wall, kk)]
            c = um * (H / 2) / NU
            d_cor = abs(k["value_centre"] * (cv / kv)**0.875 / c - 1)
            d_kkh = abs(c * (kv / cv)**0.875 / k["value_centre"] - 1)
            scored = "cp_corenflos.Retau_%s.%s" % (wall, case) in R
            lim[(reading, case, wall)] = (max(d_cor, 0.01), max(d_kkh, k["w"]))
            print("      %-6s wall: Corenflos row %s; KKH row %.2f%% -> %.2f%%"
                  % (wall, "1%% -> %.1f%%" % (100 * max(d_cor, 0.01)) if scored else "(not scored; value %.1f)" % c,
                     100 * k["w"], 100 * max(d_kkh, k["w"])))
    print("    does a pair still miss? gap of the KKH-carried comparison in the new limits (above 1: still contradictory)")
    stress = {("intermediate_type", "fixed"): 0.01, ("poiseuille_type", "fixed"): 0.039}
    for case in ("intermediate_type", "poiseuille_type"):
        d = float(np.mean(res[(case, "fixed")]))
        kw = 0.005 if case == "intermediate_type" else 0.009
        sets = {"SPEC as written (both)": (0.01, kw), "with the stress route": (stress[(case, "fixed")], kw),
                "wall-speed reading": lim.get(("wall speed", case, "fixed"), (stress[(case, "fixed")], kw)),
                "flow-rate reading": lim.get(("flow rate", case, "fixed"), (stress[(case, "fixed")], kw))}
        print("      %-18s fixed wall, difference %+.1f%%: %s" % (case, 100 * d, ", ".join(
            "%s %.2f" % (k, abs(d) / (a + b)) for k, (a, b) in sets.items())))
    rec = 5.0 / 2 * (H / 2) / NU
    co = rows("couette.Cf")
    ret = np.array([r["parameters"]["Re_tau"] for r in co])
    up = np.array([np.sqrt(2 / r["value_centre"]) for r in co])
    pred = [at_reb((0, minimax(X(ret), up, np.array([r["w"] / 2 for r in co]) * up)[1], X), rec) for X in FORMS.values()]
    for wall, w in (("fixed", 0.011), ("moving", 0.024)):
        c = R["cp_corenflos.Retau_%s.couette_type.typcou4" % wall]["value_centre"]
        print("      couette_type %-6s wall with the stress route (%.1f%%) against the Couette rows: gap %.1f"
              % (wall, 100 * w, abs(np.mean(pred) / c - 1) / (w + 0.005)))


def superpipe_local():
    print("\n  after the audit: Superpipe against the pipe simulations by local interpolation in ln Re_D (the input of "
          "both); quadratic through three neighbours as the check")
    pi = sorted(rows("pipe.Ub"), key=lambda r: r["parameters"]["Re_b"])
    sp = sorted(rows("superpipe"), key=lambda r: r["parameters"]["Re_D"])
    lx = np.log([r["parameters"]["Re_b"] for r in pi])
    ux = np.array([r["value_centre"] for r in pi])
    ls = np.log([r["parameters"]["Re_D"] for r in sp])
    us = np.array([np.sqrt(8 / r["value_centre"]) for r in sp])

    def interp(x, xs, vs):
        line = float(np.interp(x, xs, vs))
        i = int(np.clip(np.argmin(np.abs(xs - x)), 1, len(xs) - 2))
        quad = float(np.polyval(np.polyfit(xs[i - 1:i + 2], vs[i - 1:i + 2], 2), x))
        return line, quad

    new = {}
    for side, rs, xs, vs, ox, ov, lam in (("Superpipe", sp, ls, us, lx, ux, True), ("pipe DNS", pi, lx, ux, ls, us, False)):
        for r, x, v in zip(rs, xs, vs):
            if not ox[0] <= x <= ox[-1]:
                print("    %-9s %-24s not reached by the other side: limit unchanged %.2f%%"
                      % (side, r["row_id"].split(".", 1)[1], 100 * r["w"]))
                new[r["row_id"]] = r["w"]
                continue
            line, quad = interp(x, ox, ov)
            d = [(v / o)**2 - 1 if lam else o / v - 1 for o in (line, quad)]    # lambda = 8 / U+^2
            w = max(r["w"], abs(d[0]))
            new[r["row_id"]] = w
            print("    %-9s %-24s other side / row - 1 = %+.2f%% (quadratic %+.2f%%) in %s; limit %.2f%% -> %.2f%%"
                  % (side, r["row_id"].split(".", 1)[1], 100 * d[0], 100 * d[1], "lambda" if lam else "U_b+",
                     100 * r["w"], 100 * w))
    NEW.update(new)
    for label, lim in (("present limits", {r["row_id"]: r["w"] for r in pi + sp}), ("with the cross-source part", new)):
        ret = np.array([r["parameters"]["Re_tau"] for r in pi + sp])
        up = np.r_[ux, us]
        wr = np.array([lim[r["row_id"]] for r in pi] + [lim[r["row_id"]] / 2 for r in sp])
        print("    one law through all 12, %-26s: %s" % (label, ", ".join(
            "%.2f" % minimax(X(ret), up, wr * up)[0] for X in FORMS.values())))


def proposal(res):
    """The amendment draft's numbers (the coordinator's three directions)."""
    print("\n  draft amendment: proposed limits, full precision, and what they do")
    lim = {}
    for case, wall in (("poiseuille_type", "fixed"), ("intermediate_type", "fixed"), ("poiseuille_type", "moving")):
        rid = "cp_corenflos.Retau_%s.%s" % (wall, case)
        w_c, half = STRESS[(case, wall)]
        lim[(case, wall)] = max(R[rid]["w"], w_c)
        print("    %-52s w_c %.6f (with the half-gap windows %.4f), w %.4f -> %.4f"
              % (rid, w_c, half, R[rid]["w"], lim[(case, wall)]))
    for k, v in NEW.items():
        if v > R[k]["w"]:
            print("    %-52s w_ii %.6f, w %.4f -> %.4f" % (k, v, R[k]["w"], v))
    for (case, wall), kw in ((("intermediate_type", "fixed"), 0.005), (("poiseuille_type", "fixed"), 0.0090894),
                             (("poiseuille_type", "moving"), 0.0843078)):
        d = float(np.mean(res[(case, wall)]))
        print("    gap to KKH carried, %-18s %-6s: %.2f" % (case, wall, abs(d) / (lim[(case, wall)] + kw)))
    ids = [r["row_id"] for r in json.load(open(os.path.join(ROOT, "reports", "turbmom_ops", "b1d", "edition1", "rows.json")))["rows"]]
    base = {k: (R[k]["w_set"], R[k]["w"]) for k in ids if k in R}         # the wall-bounded rows without F4
    drop = [k for k in base if "couette_type" in k]
    new_set = {k: v[0] for k, v in base.items() if k not in drop}
    for k, v in NEW.items():
        if v > R[k]["w"]:
            new_set[k] = "w_ii"
    for case, wall in lim:
        if lim[(case, wall)] > 0.01:
            new_set["cp_corenflos.Retau_%s.%s" % (wall, case)] = "w_c"
    for label, sets in (("present, %d rows" % len(base), {k: v[0] for k, v in base.items()}), ("proposed, %d rows" % len(new_set), new_set)):
        print("    what sets the limit, %-24s %s" % (label, ", ".join(
            "%s %d" % (k, sum(1 for v in sets.values() if v == k)) for k in sorted(set(sets.values())))))


def other_after_audit():
    co = rows("couette.Cf")
    ret = np.array([r["parameters"]["Re_tau"] for r in co])
    up = np.array([np.sqrt(2 / r["value_centre"]) for r in co])
    tol = np.array([r["w"] / 2 for r in co]) * up
    g = minimax(np.c_[np.ones_like(ret), np.log(ret), np.log(ret)**2], up, tol)[0]
    print("\n  after the audit: Couette rows, quadratic in ln Re_tau (not a listed form): %.2f" % g)
    ch = rows("channel.Ub")
    x = np.array([r["parameters"]["Re_tau_grid"] for r in ch])
    y = np.array([r["value_centre"] for r in ch])
    mean = 0.5 * sum(R["curved_channel.Cf_%s.R40.5.Re87000" % w]["value_centre"] for w in ("convex", "concave"))
    pred = []
    for X in FORMS.values():
        _, c = minimax(X(x), y, np.array([r["w"] for r in ch]) * y)
        fit = (0, c, X)
        pred.append(2 / law_value(fit, at_reb(fit, 87000 / 2))**2)
    print("  after the audit (bridge replaced: the least curved case, not a straight one): R 40.5 mean of the two walls' "
          "C_f %.5f against the channel rows' law %s" % (mean, " / ".join("%.5f" % v for v in pred)))


# ------------------------------------------------------------------ the general part b (second gate of the amendment)
def span_test():
    print("\n  span in every input, KKH against Corenflos: inputs (Re_w, Re_q) on the full gap")
    pts = np.array([kkh_case(n)[:2] for n in KKH])
    lo, hi = pts.min(0), pts.max(0)
    print("    KKH cases %s; range Re_w %.0f-%.0f, Re_q %.0f-%.0f"
          % (", ".join("(%.0f, %.0f)" % tuple(v) for v in pts), lo[0], hi[0], lo[1], hi[1]))
    A = np.c_[np.ones(3), np.log(pts)]
    for case in ("poiseuille_type", "intermediate_type", "couette_type"):
        q_ = np.array(CASES[case][1::-1])                                   # (Re_w, Re_q)
        box = bool(np.all((q_ >= lo) & (q_ <= hi)))
        bary = np.linalg.solve(np.c_[np.ones(3), np.log(pts)].T, np.r_[1.0, np.log(q_)])
        line = "    %-18s (%.0f, %.0f): inside each range separately %s; inside the hull %s (weights %s)" % (
            case, q_[0], q_[1], box, bool(np.all(bary >= -1e-9)), ", ".join("%+.1f" % b for b in bary))
        if box:
            for wall, i in (("fixed", 0), ("moving", 1)):
                c = np.linalg.solve(A, np.log([KKH[n][i] for n in KKH]))
                v = float(c @ np.r_[1.0, np.log(q_)])
                line += "; plane through the three, %s %s" % (wall, "%.1f" % np.exp(v) if v < 9 else "above 8000 (no sense)")
        print(line)


def annulus_pair():
    print("\n  the annulus pair at radius ratio 0.1: Wang et al. against the row source")
    w = {}
    for line in open(os.path.join(DATA, "annulus_wang2026", "wang2026_cases.dat")):
        s = line.split()
        if s and not line.startswith("#"):
            w[s[0]] = [float(x) for x in s[1:6]]
    a = np.array(numbers(os.path.join(DATA, "annulus_dns", "orlandi2025_axial.dat"), 5))
    lx = np.log(a[:, 1])
    rb = float(np.interp(np.log(0.1), lx, a[:, 2]))
    for col, wcol, name in ((3, 3, "inner"), (4, 4, "outer")):
        lo_, hi_ = w["3-6"], w["7"]
        cf = lambda c: 2 * (c[wcol] / c[2])**2
        n = np.log(cf(hi_) / cf(lo_)) / np.log(hi_[2] / lo_[2])
        carried_w = cf(lo_) * (rb / (2 * lo_[2]))**n
        line = float(np.interp(np.log(0.1), lx, a[:, col]))
        near = np.argsort(np.abs(lx - np.log(0.1)))[:3]
        quad = float(np.polyval(np.polyfit(lx[near], a[near, col], 2), np.log(0.1)))
        print("    %-5s wall, R_b %.0f: Wang %.5f (C_f ~ R_b^%.3f) against row source %.5f / %.5f: %+.1f%% / %+.1f%%"
              % (name, rb, carried_w, n, line, quad, 100 * (carried_w / line - 1), 100 * (carried_w / quad - 1)))
    print("    how good is an interpolation across Wang's spacing? The row source's own C_f at its alpha 0.111 and 0.5, "
          "interpolated to 0.2:")
    for col, name in ((3, "inner"), (4, "outer")):
        i, j = [int(np.argmin(np.abs(a[:, 1] - v))) for v in (0.111, 0.5)]
        k = int(np.argmin(np.abs(a[:, 1] - 0.2)))
        for label, x in (("in alpha", a[:, 1]), ("in ln alpha", lx)):
            v = a[i, col] + (a[j, col] - a[i, col]) * (x[k] - x[i]) / (x[j] - x[i])
            print("      %-5s wall, %-11s: %+.1f%% from the source's own value" % (name, label, 100 * (v / a[k, col] - 1)))


def step2_check():
    """SPEC section 4 step 2: min(0.1 %, w/5).  Does any row's grid limit move between the two editions?"""
    b1d_dir = os.path.join(ROOT, "reports", "turbmom_ops", "b1d")
    doc = json.load(open(os.path.join(b1d_dir, "edition1", "rows.json")))["rows"]
    second = {r["row_id"]: r for r in json.load(open(os.path.join(b1d_dir, "rows.json")))["rows"]}
    table_ = {e["row_id"]: e for e in
              json.load(open(os.path.join(ROOT, "reports", "turbmom_ops", "b1d", "amendment_bands_draft.json")))}
    moved, seen, narrow = [], 0, []
    for r in doc:
        if r["family"] == "F4":
            continue
        seen += 1
        e = table_[r["row_id"]]
        new = second[r["row_id"]]["w"]                                # the second edition as frozen
        assert e["new"] is None or abs(e["new"] - new) <= 1e-9 * new
        unit = abs(r["value_centre"]) if r["value_unit"].startswith("absolute") else 1.0
        if min(1e-3, r["w"] / unit / 5) != min(1e-3, new / unit / 5):
            moved.append(r["row_id"])
        if new < r["w"] - 1e-9:
            narrow.append(r["row_id"])
    print("\n  step-2 limit min(0.1 %%, w/5), %d wall-bounded rows without F4: moved on %d %s; limits narrowed on %d"
          % (seen, len(moved), moved, len(narrow)))
    print("  a widening cannot move it where the present w is 0.5 %% or more; rows with a smaller present w: %s"
          % ", ".join("%s (%.2f%%%s)" % (r["row_id"], 100 * r["w"],
                                         "" if table_[r["row_id"]]["new"] in (None, r["w"]) else ", CHANGES")
                      for r in doc if r["family"] != "F4" and not r["value_unit"].startswith("absolute")
                      and r["w"] < 0.005 - 1e-12) )


def with_proposed_limits(res):
    table_ = json.load(open(os.path.join(ROOT, "reports", "turbmom_ops", "b1d", "amendment_bands_draft.json")))
    set_aside = []
    for e in table_:
        if e["new"] is None:
            set_aside.append(e["row_id"])
        else:
            R[e["row_id"]]["w"] = e["new"]
    print("\n========== every pair again with the proposed limits (amendment_bands_draft.json); set aside: %s ==========" %
          ", ".join(set_aside))
    part_b()
    print("\n  KKH carried against Corenflos with the proposed limits (gap; above 1: still contradictory)")
    for case, wall in (("intermediate_type", "fixed"), ("poiseuille_type", "fixed"), ("poiseuille_type", "moving")):
        c = R["cp_corenflos.Retau_%s.%s" % (wall, case)]
        k = R["cp_kkh.Retau_%s.%s" % (wall, "CP3" if case == "intermediate_type" else "CP2")]
        d = abs(float(np.mean(res[(case, wall)])))
        print("    %-18s %-6s: difference %.1f%%, limits %.2f%% and %.2f%%: gap %.2f"
              % (case, wall, 100 * d, 100 * c["w"], 100 * k["w"], d / (c["w"] + k["w"])))


if __name__ == "__main__":
    summ_a = part_a()
    part_b()
    extra()
    row_table(summ_a)
    point_by_point()
    fit_windows()
    kkh_control()
    carried_res = kkh_comparison()
    amendment(carried_res)
    superpipe_local()
    proposal(carried_res)
    other_after_audit()
    span_test()
    annulus_pair()
    step2_check()
    with_proposed_limits(carried_res)
