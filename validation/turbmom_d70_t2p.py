"""D70 T2' (frozen: reports/turbmom_derivations.md D70 §9.3-9.6 as amended by §9.12 rev 3 and §9.13 rev 3.1; judge
DERIVATION report 4 SOUND WITH LIMITS). Assumption test of ledger #90 only; no law, no solver change.

Construction M(D, x0): start from the dataset's measured profile at x0 (u = min(U, U_e(x0)), sigma0 = max(-uv, 0),
l0 = sqrt(sigma0)/(dU/dy), nu_t0 = -uv/(dU/dy), all zeroed above 1.3 delta(x0)); grid bl.make_grid with ymax = 4e5 nu
(Bobke, exactly as R115) or 77 delta(x0) (other sets); march with the dataset's own U_e(x) to x_end = x0 + 6 delta(x0)
(R3 and R4 ends as named in §9.4): Principle = scorecard sigma path (dx_frac 0.02, the scorecard default), S-A =
bl.march (nu_inf 3, dx_frac 0.005); k-omega 2006 reported only. Error Delta = 100 (C_f,m / C_f,t - 1) at x_end, excess
E = Delta - Z_off6(model, Re_theta,t(x_end)), with Z_off6 from R0 (6 delta ZPG marches from the Schlatter-Orlu DNS and
the Eitel-Amor LES stations) in this run.  Classes: D if E <= -6 - U, N if E >= -6 + U, I otherwise, with
U = u_x + u_num + s_off + sigma_t (points).  Controls: C1 (M at x0 = 347 reproduces R115's F8 implementation-check rows
to 0.01 points), C2 (start C_f within 1% of the target), C3 (dx/2 and 2n within 2% of C_f).

Units: velocities as in the dataset (U_e ~ 1), lengths in units of nu (y/nu, x/nu), as the scorecard's Bobke path.
    python validation/turbmom_d70_t2p.py   -> .log (stdout)
"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "data" / "separation_bubble_coleman2018"))
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402
from turbmom.data import load_all  # noqa: E402
import read_crs  # noqa: E402

MP = SC.MODELS["principle"]
DXP, DXS = 0.02, 0.005
LONG = {"Principle": (-6.28, -5.34), "S-A": (-6.996, -4.366)}      # long-march ZPG offsets at Re_theta 1000, 1410 (SEEN)


# ---------------------------------------------------------------- start builder (the scorecard's _apg_inflow, generalised)
def build(yd, Ud, uvd, delta0, ue, ymax, n=320):
    ya = bl.make_grid(ymax=ymax, n=n)
    lm, up = SC._mixing_length(Ud, uvd, yd)
    ua = np.minimum(np.interp(ya, yd, Ud, right=Ud[-1]), ue(0.0)); ua[-1] = ue(0.0)
    sa = np.interp(ya, yd, up, right=0.0); la = np.interp(ya, yd, lm, right=0.0)
    cut = ya > 1.3 * delta0
    sa[cut] = 0.0; la[cut] = 0.0
    S = np.gradient(Ud, yd); nutd = np.where(S > 1e-9, -uvd / np.maximum(S, 1e-9), 0.0)
    nutd[yd > 1.3 * delta0] = 0.0
    nut0 = np.interp(ya, yd, np.maximum(nutd, 0.0), right=0.0)
    return ya, ua, sa, la, nut0


def bobke(case, xt, n=320):
    d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - xt))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue = lambda xs, x=x, x0=x0, nu=nu, Ue=d["Ue"]: float(np.interp(x0 + xs * nu, x, Ue))
    g = build(d["y"][j].astype(float) / nu, d["U"][j].astype(float), d["uv"][j].astype(float),
              d["delta99"][i0] / nu, ue, 4.0e5, n)
    xend = x0 + 6.0 * float(d["delta99"][i0])
    return dict(name=f"Bobke {case} x0 {x0:.1f}", nu=nu, x0=x0, xend=xend, ue=ue, grid=g,
                cft=lambda xx: float(np.interp(xx, x, d["Cf"])), Ret=lambda xx: float(np.interp(xx, x, d["Reth"])),
                xs=x, cfs=d["Cf"])


RK = ROOT / "data" / "apg_bl_dns_rkein2023"


def rkein(x0t, xend, n=320, ue_sigma=None):
    ev = np.genfromtxt(RK / "evolution.csv", delimiter=",", names=True)
    cs = np.genfromtxt(RK / "cases.csv", delimiter=",", names=True, dtype=None, encoding="utf-8-sig")
    k = int(np.argmin(np.abs(cs["X"] - x0t))); x0 = float(cs["X"][k]); ut = float(cs["u_tau"][k])
    pr = np.genfromtxt(RK / str(cs["file_"][k]), delimiter=",", names=True)
    nu = 1.0 / 2000.0
    yd = np.concatenate([[0.0], pr["y_plus"] / ut])            # y/nu  (y = y+ nu/u_tau)
    Ud = np.concatenate([[0.0], pr["U_plus"] * ut]); uvd = np.concatenate([[0.0], pr["uv_plus"] * ut ** 2])
    ue = lambda xs, x0=x0, nu=nu: float(np.interp(x0 + xs * nu, ev["X"], ev["Ue"]))
    if ue_sigma:       # option (default None = unchanged): Gaussian-smoothed U_e table (sigma in X units), cubic spline
        from scipy.ndimage import gaussian_filter1d
        from scipy.interpolate import CubicSpline
        spl = CubicSpline(ev["X"], gaussian_filter1d(ev["Ue"], float(ue_sigma) / float(np.median(np.diff(ev["X"]))), mode="nearest"))
        ue = lambda xs, x0=x0, nu=nu, spl=spl: float(spl(x0 + xs * nu))
    d99 = float(cs["delta99"][k])
    g = build(yd, Ud, uvd, d99 / nu, ue, 77.0 * d99 / nu, n)
    cf = 2.0 * (ev["u_tau"] / ev["Ue"]) ** 2
    return dict(name=f"Rkein x0 {x0:.3f}", nu=nu, x0=x0, xend=float(xend), ue=ue, grid=g,
                cft=lambda xx: float(np.interp(xx, ev["X"], cf)), Ret=lambda xx: float(np.interp(xx, ev["X"], ev["Re_theta"])),
                xs=ev["X"], cfs=cf)


def coleman(case, x0t, xend, n=320):
    s = read_crs.surface(case); nu = read_crs.nu(case); cols = read_crs.columns(case)
    key = min(cols, key=lambda k: abs(k - x0t)); c = cols[key]; x0 = float(c["x"][0])
    o = np.argsort(c["y"]); yd = c["y"][o] / nu; Ud = c["U"][o]; uvd = c["uv"][o]
    if yd[0] > 0:
        yd = np.concatenate([[0.0], yd]); Ud = np.concatenate([[0.0], Ud]); uvd = np.concatenate([[0.0], uvd])
    ue = lambda xs, x0=x0, nu=nu: float(np.interp(x0 + xs * nu, s["x"], s["Ue"]))
    d0 = float(np.interp(x0, s["x"], s["d995"]))
    g = build(yd, Ud, uvd, d0 / nu, ue, 77.0 * d0 / nu, n)
    cfe = s["Cf"] / s["Ue"] ** 2
    return dict(name=f"Coleman {case} x0 {x0:.4f}", nu=nu, x0=x0, xend=float(xend), ue=ue, grid=g,
                cft=lambda xx: float(np.interp(xx, s["x"], cfe)), Ret=lambda xx: float(np.interp(xx, s["x"], s["Rtheta"])),
                xs=s["x"], cfs=cfe)


# ---------------------------------------------------------------- marches
def run(case, model, dxm=1.0):
    ya, ua, sa, la, nut0 = case["grid"]; nu = case["nu"]; L = (case["xend"] - case["x0"]) / nu
    ue = case["ue"] if not case.get("zpg") else None
    if model == "Principle":
        kw = dict(SC._sig_kw(MP), **SC._inflow_kw(MP, sa, la))
        h, _ = SG.march(ya, ua, L, "wall", ue if ue else 1.0, dx_frac=DXP * dxm, **kw)
        xm = np.array([r["x"] for r in h]); cm = np.array([2 * r["tw"] / r.get("ue", 1.0) ** 2 for r in h])
    elif model == "k-w 2006":
        h, _ = SG.march(ya, ua, L, "wall", ue if ue else 1.0, dx_frac=DXP * dxm, closure="komega")
        xm = np.array([r["x"] for r in h]); cm = np.array([2 * r["tw"] / r.get("ue", 1.0) ** 2 for r in h])
    else:
        r = bl.march(ua, nut0, ya, None, closure="sa", ue=ue, x_end=L, dx_frac=DXS * dxm, nu_inf=3.0)
        xm = np.array(r["x"]); cm = np.array(r["cf"])
    return float(np.interp(L, xm, cm))


def delta(case, model, dxm=1.0):
    return 100.0 * (run(case, model, dxm) / case["cft_end"] - 1.0)


def with_n(maker, n):
    return maker(n)


def sigma_t(case):
    xs, cf = np.asarray(case["xs"]), np.asarray(case["cfs"])
    m = (xs >= case["x0"]) & (xs <= case["xend"])
    if m.sum() < 4:
        return 0.0
    p = np.polyfit(xs[m], cf[m], 2)
    return float(100.0 * np.sqrt(np.mean((cf[m] - np.polyval(p, xs[m])) ** 2)) / case["cft_end"])


def start_cf(case):
    ya, ua = case["grid"][0], case["grid"][1]
    return 2.0 * (ua[1] - ua[0]) / (ya[1] - ya[0]) / case["ue"](0.0) ** 2


# ---------------------------------------------------------------- R0: ZPG baseline
def zpg_case(yp, U, uv, cf, Ret, Retau, table, n=320):
    ut = np.sqrt(cf / 2.0)
    yd = yp / ut; Ud = U * ut; uvd = uv * ut ** 2                       # nu = 1, U_inf = 1
    if yd[0] > 0:
        yd = np.concatenate([[0.0], yd]); Ud = np.concatenate([[0.0], Ud]); uvd = np.concatenate([[0.0], uvd])
    d99 = Retau / ut
    ue = lambda xs: 1.0
    g = build(yd, Ud, uvd, d99, ue, 77.0 * d99, n)
    L = 6.0 * d99
    R, C = table                                                        # dataset stations: Re_theta, c_f
    lnR, lnC = np.log(R), np.log(C)

    def cft(Rq):                                                        # ln-linear, extrapolated from the end pairs
        lr = np.log(Rq)
        if lr <= lnR[-1]:
            return float(np.exp(np.interp(lr, lnR, lnC)))
        s = (lnC[-1] - lnC[-2]) / (lnR[-1] - lnR[-2]); return float(np.exp(lnC[-1] + s * (lr - lnR[-1])))
    # target Re_theta at x_end: int_{Ret}^{Rt} 2/c_f,t dR = L  (nu = 1, U = 1)
    Rq, acc, dR = Ret, 0.0, 0.5
    while acc < L:
        acc += dR * 2.0 / cft(Rq + 0.5 * dR); Rq += dR
    Rq -= (acc - L) / (2.0 / cft(Rq))
    return dict(name=f"ZPG Re_theta {Ret:.0f}", nu=1.0, x0=0.0, xend=L, ue=ue, grid=g, zpg=True,
                cft_end=cft(Rq), Ret_end=Rq, xs=[], cfs=[])


def zpg_sets():
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    dns = {round(p.meta["Re_theta"]): p for p in B}
    tabD = (np.array([p.meta["Re_theta"] for p in B]), np.array([p.meta["cf"] for p in B]))
    out = {"DNS": [], "LES": []}
    for Rt in (670, 1000, 1410, 2000, 3030):
        p = min(B, key=lambda q: abs(q.meta["Re_theta"] - Rt))
        out["DNS"].append(lambda n=320, p=p: zpg_case(p.yp, p.U, p.uv, p.meta["cf"], p.meta["Re_theta"], p.Re_tau, tabD, n))
    E = ROOT / "data" / "bl_zpg_les_eitelamor2014"
    cs = np.genfromtxt(E / "cases.csv", delimiter=",", names=True, dtype=None, encoding=None)
    tabL = (cs["Re_theta"].astype(float), cs["c_f"].astype(float))
    for Rt in (1376, 2241, 3739, 5095, 6381, 7001, 8183):
        k = int(np.argmin(np.abs(cs["Re_theta"] - Rt)))
        f = E / f"profile_ReTau_{int(round(float(cs['Re_tau'][k]))):04d}.csv"
        pr = np.genfromtxt(f, delimiter=",", names=True)
        out["LES"].append(lambda n=320, pr=pr, k=k: zpg_case(pr["y_plus"], pr["U_plus"], pr["uv_plus"], float(cs["c_f"][k]),
                                                             float(cs["Re_theta"][k]), float(cs["Re_tau"][k]), tabL, n))
    return out


def measure(maker, model, tag):
    """Base, dx/2 and 2n; returns (Delta, u_num, ok_C3, startC2)."""
    c = maker(320)
    if "cft_end" not in c:
        c["cft_end"] = c["cft"](c["xend"])
    d0 = delta(c, model); d1 = delta(c, model, 0.5)
    c2 = maker(640); c2["cft_end"] = c["cft_end"]; d2 = delta(c2, model)
    cf0 = d0 / 100 + 1
    rel = max(abs((d1 / 100 + 1) / cf0 - 1), abs((d2 / 100 + 1) / cf0 - 1))
    un = max(abs(d1 - d0), abs(d2 - d0))
    return d0, un, rel <= 0.02, c


def main():
    print("D70 T2' (frozen D70 §9.3-9.6, §9.12, §9.13). Values: C_f error Delta and excess E in points (per cent of C_f).")
    # ---------------- C1
    print("\nC1: M at x0 = 347 (Bobke, F8 construction) against R115's F8 implementation-check rows (dx_frac 0.02, both models)")
    ref = {"b1n": ((-15.08, -6.57, -4.03), (-15.77, -4.28, -0.64)), "m18n": ((-18.65, 2.13, -3.80), (-20.66, -4.60, -6.34))}
    c1ok = True
    for case in ("b1n", "m18n"):
        c = bobke(case, 347.0); ya, ua, sa, la, nut0 = c["grid"]; nu = c["nu"]; x0 = c["x0"]
        kw = dict(SC._sig_kw(MP), **SC._inflow_kw(MP, sa, la))
        h, _ = SG.march(ya, ua, (2300 - x0) / nu, "wall", c["ue"], dx_frac=0.02, **kw)
        xp = x0 + np.array([r["x"] for r in h]) * nu; cp = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
        r = bl.march(ua, nut0, ya, None, closure="sa", ue=c["ue"], x_end=(2300 - x0) / nu, dx_frac=0.02, nu_inf=3.0)
        xs_ = x0 + np.array(r["x"]) * nu; cs_ = np.array(r["cf"])
        e = lambda xx, xm, cm: 100 * (float(np.interp(xx, xm, cm)) / c["cft"](xx) - 1)
        P = [round(e(xx, xp, cp), 2) for xx in (600, 1500, 2300)]; S = [round(e(xx, xs_, cs_), 2) for xx in (600, 1500, 2300)]
        ok = all(abs(a - b) <= 0.01 for a, b in zip(P + S, ref[case][0] + ref[case][1]))
        c1ok &= ok
        print(f"  {case}: Principle {P} | S-A {S}   R115: {list(ref[case][0])} | {list(ref[case][1])}   {'MATCH' if ok else 'MISMATCH'}")
    print(f"  C1: {'PASS' if c1ok else 'FAIL'}")
    if not c1ok:
        print("C1 failed: T2' is not run further (§9.9 item 4); the construction must be fixed and re-frozen.")
        return

    # ---------------- APG cells: layout-derived predictions first (target only, before any model output)
    cells = [("R1 b1n", lambda n: bobke("b1n", 200.7, n)), ("R1 m18n", lambda n: bobke("m18n", 200.7, n)),
             ("R2 b1n", lambda n: bobke("b1n", 600.6, n)), ("R2 m18n", lambda n: bobke("m18n", 600.6, n)),
             ("R3 r91", lambda n: rkein(91.125, 178.875, n)), ("R3 p179", lambda n: rkein(178.875, 310.0, n)),
             ("R4", lambda n: coleman("C", -4.0, -1.636, n)),
             ("R5 b1n", lambda n: bobke("b1n", 1500.0, n)), ("R5 m18n", lambda n: bobke("m18n", 1500.0, n))]
    print("\nR4 target-only quantities (computed before any model run; §9.12 item 4):")
    s = read_crs.surface("C"); xC = s["x"]; cfe = s["Cf"] / s["Ue"] ** 2
    Lam = -(s["dstar"] / s["Ue"]) * np.gradient(s["Ue"], xC); beta = 2.0 * Lam / np.maximum(cfe, 1e-12)
    xe = -1.636; de = float(np.interp(xe, xC, s["d995"]))
    b_end = float(np.interp(xe, xC, beta)); db6 = b_end - float(np.interp(xe - 6 * de, xC, beta)); cfe_end = float(np.interp(xe, xC, cfe))
    z2s_r4 = "D" if db6 >= 0.30 else ("N" if db6 <= 0.15 else "?")
    z7_r4 = "D" if cfe_end <= 0.0132 else "?"
    print(f"  beta(x_end) {b_end:.2f}, Delta beta_6 {db6:+.2f} -> Z2s R4 = {z2s_r4};  C_f,e(x_end) {cfe_end:.5f} (<= 0.0132?) -> Z7 R4 = {z7_r4}")
    PRED = {"Z0t": list("DDDDNNNNN"), "Z0g": list("DDDDDD?NN"), "Z1": list("NNDDNNNNN"),
            "Z2s/Z3": list("NNNDDN") + [z2s_r4] + list("NN"), "Z7": list("NNDDDD") + [z7_r4] + list("DD")}
    names = [c[0] for c in cells]
    print("  frozen predicted classes (" + ", ".join(names) + "):")
    for k, v in PRED.items():
        print(f"    {k:7s} " + " ".join(v))

    # ---------------- R0
    print("\nR0: ZPG 6-delta marches (Z_off6), per model; Re_theta,t at x_end from int 2/c_f,t dR = Delta x / nu")
    Z = {}
    sets = zpg_sets()
    for model in ("Principle", "S-A", "k-w 2006"):
        Z[model] = {}
        for ds, makers in sets.items():
            pts = []
            for mk in makers:
                d0, un, ok, c = measure(mk, model, ds)
                pts.append((c["Ret_end"], d0, un, ok))
                print(f"  {model:9s} {ds} {c['name']:22s} -> Re_theta,t(end) {c['Ret_end']:7.0f}  Delta {d0:+6.2f}  u_num {un:.2f}  C3 {'ok' if ok else 'FAIL'}")
            Z[model][ds] = pts

    def zoff(model, R):
        """ln-linear in Re_theta within each dataset's span of end Re_theta (Reading A); mean where both cover
        (s_off = half the difference); outside the union, the end value held, u_x = |hold - ln-linear extrapolation|."""
        vals = {}
        for ds, pts in Z[model].items():
            P = sorted((p[0], p[1]) for p in pts if p[3])
            if len(P) >= 2 and P[0][0] <= R <= P[-1][0]:
                vals[ds] = float(np.interp(np.log(R), np.log([p[0] for p in P]), [p[1] for p in P]))
        if len(vals) == 2:
            v = list(vals.values()); return 0.5 * (v[0] + v[1]), 0.0, 0.5 * abs(v[0] - v[1])
        if len(vals) == 1:
            return list(vals.values())[0], 0.0, 0.0
        allp = sorted((p[0], p[1], ds) for ds, pts in Z[model].items() for p in pts if p[3])
        lo, hi = allp[0], allp[-1]
        end = lo if R < lo[0] else hi
        P = sorted((p[0], p[1]) for p in Z[model][end[2]] if p[3])
        a, b = (P[0], P[1]) if end is lo else (P[-2], P[-1])
        ext = a[1] + (b[1] - a[1]) * (np.log(R) - np.log(a[0])) / (np.log(b[0]) - np.log(a[0]))
        return end[1], abs(end[1] - ext), 0.0

    z5 = {}
    for model in ("Principle", "S-A"):
        a, _, _ = zoff(model, 1000.0); b, _, _ = zoff(model, 1410.0)
        z5[model] = "Y" if (a <= LONG[model][0] - 6 and b <= LONG[model][1] - 6) else "N"
        print(f"  Z5 flag {model}: Z_off6(1000) {a:+.2f} vs long {LONG[model][0]:+.2f}; Z_off6(1410) {b:+.2f} vs long {LONG[model][1]:+.2f} -> {z5[model]}")

    # ---------------- APG cells
    print("\nAPG cells: x0 -> x_end, C2 (start C_f / target - 1), Delta, Z_off6, E, U = u_x + u_num + s_off + sigma_t, class")
    res = {"Principle": [], "S-A": [], "k-w 2006": []}
    for nm, mk in cells:
        c = mk(320); c["cft_end"] = c["cft"](c["xend"])
        c2 = 100 * (start_cf(c) / c["cft"](c["x0"]) - 1); st = sigma_t(c); Rt = c["Ret"](c["xend"])
        for model in ("Principle", "S-A", "k-w 2006"):
            d0, un, ok, _ = measure(mk, model, nm)
            zo, ux, so = zoff(model, Rt)
            E = d0 - zo; U = ux + un + so + st
            if abs(c2) > 1.0 or not ok:
                cl = "UNRESOLVED"
            else:
                cl = "D" if E <= -6 - U else ("N" if E >= -6 + U else "I")
            res[model].append(cl)
            print(f"  {nm:8s} {c['name']:24s} -> {c['xend']:9.3f}  C2 {c2:+5.2f}%  {model:9s} Delta {d0:+7.2f}  "
                  f"Z_off6({Rt:6.0f}) {zo:+6.2f}  E {E:+7.2f}  U {U:5.2f} (u_x {ux:.2f} u_num {un:.2f} s_off {so:.2f} "
                  f"sigma_t {st:.2f})  C3 {'ok' if ok else 'FAIL'}  -> {cl}"
                  + ("  [R2 caveat: Bobke LES momentum-integral residual x 400-700, D69]" if nm.startswith("R2") else ""))

    # ---------------- verdicts
    print("\nVerdict per model (nine APG cells; '?' never a miss; I/UNRESOLVED neither miss nor classified)")
    for model in ("Principle", "S-A"):
        obs = res[model]
        pred = {k: list(v) for k, v in PRED.items()}
        if z5[model] == "Y":
            for i in range(4):
                pred["Z0g"][i] = "?"
        ncl = sum(o in ("D", "N") for o in obs)
        miss = {k: sum(1 for o, p in zip(obs, v) if o in ("D", "N") and p in ("D", "N") and o != p) for k, v in pred.items()}
        zero = [k for k, m_ in miss.items() if m_ == 0]
        if ncl < 5:
            v = "NO VERDICT"
        elif len(zero) == 1:
            v = f"SUPPORTED: {zero[0]}"
        elif not zero:
            v = "NEGATIVE (none of the listed rivals as stated)"
        else:
            v = "UNSEPARATED: " + ", ".join(zero) + "; I cells: " + (", ".join(n for n, o in zip(names, obs) if o == "I") or "none")
        print(f"  {model}: observed " + " ".join(o if o != "UNRESOLVED" else "U" for o in obs)
              + f"  | classified {ncl} | misses " + ", ".join(f"{k} {m_}" for k, m_ in miss.items()) + f" | Z5 {z5[model]}")
        print(f"  VERDICT {model}: {v}")
    print(f"  k-w 2006 (reported only): observed " + " ".join(o if o != "UNRESOLVED" else "U" for o in res["k-w 2006"]))


if __name__ == "__main__":
    main()
