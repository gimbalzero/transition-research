"""D88 (diagnosis, paper first): where in the profile does principle-c1's Superpipe friction miss live?
Diagnostics T1-T5 frozen in reports/turbmom_derivations.md D88 §0 (commit 8f89604) before this script was written.
Each diagnostic is an assumption test (A88.1-A88.7); none is evidence for a law.  No refit, no new rule.
    OMP_NUM_THREADS=1 python validation/turbmom_d88_superpipe.py > validation/turbmom_d88_superpipe.log
"""
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, scorecard as SC  # noqa: E402
from turbmom.data import bulk_velocity  # noqa: E402

MP = SC.MODELS["principle"]
LEVELS = (600, 1200)
HD = {12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 26}
ROUGH = {22, 23, 26}
ETAS = (0.2, 0.3, 0.5, 0.7, 0.9)
KD, BD = 0.421, 5.60                                   # McKeon et al. 2004 log law (README), sensitivity fill only


def c1(Rt, n):
    """principle-c1 pipe solve, exactly as validation/turbmom_r118_pipe.py."""
    from turbmom import rans1d
    yp = rans1d.grid(Rt, n=n)
    s = SG.parallel(yp, 1 - yp / Rt, 1.0, "symmetry", Rt - yp, **SC._sig_kw(MP))
    return yp, s["U"], bulk_velocity("pipe", yp, s["U"], Rt)


def at(ypm, Um, yq):
    """model U+ at y+ points, linear in ln y+ (model grid has y+ = 0 first)."""
    return np.interp(np.log(yq), np.log(ypm[1:]), Um[1:])


def load():
    fr = {}
    for r in csv.DictReader(open(ROOT / "data/superpipe_mckeon2004/friction.csv")):
        fr.setdefault(int(r["survey"]), (float(r["Re_tau"]), float(r["lambda"])))
    pr = {}
    for r in csv.DictReader(open(ROOT / "data/superpipe_mckeon2004/profiles.csv")):
        f = r["file"]
        if f[-2:] in ("bf", "cf", "df"):                 # surveys 4, 6: the 0.3 mm probe file 'a' only (README)
            continue
        s = int(f.rstrip("af"))
        pr.setdefault(s, []).append((float(r["y_over_R"]), float(r["y_plus"]), float(r["U_plus"]),
                                     float(r["UCLplus_minus_Uplus"])))
    out = []
    for s in sorted(fr):
        a = np.array(pr[s])
        a = a[a[:, 0] <= 1.0]                            # points past the axis dropped
        ucl = float(np.median(a[:, 2] + a[:, 3]))        # U_CL+ = U+ + (U_CL+ - U+), one value per file
        out.append(dict(s=s, Rt=fr[s][0], lam=fr[s][1], eta=a[:, 0], yp=a[:, 1], U=a[:, 2], ucl=ucl,
                        ucl_spread=float(np.ptp(a[:, 2] + a[:, 3]))))
    return out


def wall_law(yp):
    return np.where(yp < 11.0, yp, np.log(np.maximum(yp, 1e-12)) / KD + BD)


def ub_profile(d, ypm=None, Um=None):
    """T1: U_b+ = 2 int U+(1 - eta) d eta; below the first point the c1 profile (ypm, Um) or the wall law."""
    Rt = d["Rt"]
    if ypm is not None:
        m = (ypm > 0) & (ypm < d["yp"][0])
        yb, Ub = ypm[m], Um[m]
    else:
        yb = np.geomspace(1e-3, d["yp"][0], 400, endpoint=False)
        Ub = wall_law(yb)
    eta = np.concatenate([[0.0], yb / Rt, d["eta"], [1.0]])
    U = np.concatenate([[0.0], Ub, d["U"], [d["ucl"]]])
    return 2.0 * np.trapezoid(U * (1 - eta), eta)


def dgrid(d, ypm, Um):
    """dU+ on a dense grid in ln(eta) from the first data point to the axis (linear in ln y+ between data points)."""
    dU = at(ypm, Um, d["yp"]) - d["U"]
    ducl = Um[-1] - d["ucl"]
    eg = np.unique(np.concatenate([np.geomspace(d["eta"][0], 1.0, 40001), d["eta"]]))
    xd = np.concatenate([np.log(d["eta"]), [0.0]])
    yd = np.concatenate([dU, [ducl]])
    return eg, np.interp(np.log(eg), xd, yd)


def split(d, ypm, Um):
    """T2: shares of dU_b+ = 2 int dU+(1 - eta) d eta by region (E88.2)."""
    Rt = d["Rt"]
    dU = at(ypm, Um, d["yp"]) - d["U"]
    ducl = Um[-1] - d["ucl"]
    e1 = d["eta"][0]
    eg, dg = dgrid(d, ypm, Um)
    w = 2.0 * dg * (1 - eg)
    lo, hi = 3.0 * np.sqrt(Rt) / Rt, 0.15
    out = {}
    for name, m in (("inner", eg < lo), ("overlap", (eg >= lo) & (eg <= hi)), ("outer", eg > hi)):
        mm = m.copy()
        # integrate the piece exactly over its interval: trapezoid on the masked sub-grid plus boundary handling
        idx = np.where(mm)[0]
        if len(idx) < 2:
            out[name] = 0.0
            continue
        out[name] = float(np.trapezoid(w[idx], eg[idx]))
    # gaps between regions (one grid interval each) and the region below the first point
    tot_grid = float(np.trapezoid(w, eg))
    out["seams"] = tot_grid - out["inner"] - out["overlap"] - out["outer"]
    out["below"] = float(dU[0] * (2 * e1 - e1 ** 2))     # dU held at its first-point value below the first point
    out["total"] = tot_grid + out["below"]
    # multiplicative signature (R5b): weighted mean of dU/U_data per region
    rat = dU / d["U"]
    yp = d["yp"]
    for name, m in (("inner", yp < 3 * np.sqrt(Rt)), ("overlap", (yp >= 3 * np.sqrt(Rt)) & (yp <= 0.15 * Rt)),
                    ("outer", d["eta"] > 0.15)):
        out["r_" + name] = float(np.mean(rat[m])) if m.any() else float("nan")
    out["ducl"] = float(ducl)
    return out, dU


def fit_overlap(d, ypm, Um):
    """T3: U+ = (1/k) ln y+ + B on the overlap points (data and model); dU+ = a + b ln(y+/1000)."""
    Rt = d["Rt"]
    m = (d["yp"] >= 3 * np.sqrt(Rt)) & (d["yp"] <= 0.15 * Rt)
    n = int(m.sum())
    if n < 3:
        return dict(n=n)
    x = np.log(d["yp"][m])
    sd, Bd = np.polyfit(x, d["U"][m], 1)
    Umod = at(ypm, Um, d["yp"][m])
    sm, Bm = np.polyfit(x, Umod, 1)
    b, a = np.polyfit(x - np.log(1000.0), Umod - d["U"][m], 1)
    return dict(n=n, kd=1 / sd, Bd=Bd, km=1 / sm, Bm=Bm, a=a, b=b)


def defect(eta_d, U_d, ucl_d, eta_q):
    return ucl_d - np.interp(eta_q, eta_d, U_d)


def dns(Rt_name):
    p = ROOT / "data/pipe_dns" / f"Pipe_profiles_Retau{Rt_name}.dat"
    hdr = {}
    rows = []
    for line in p.read_text().splitlines():
        t = line.strip()
        if t.startswith("%"):
            if "Friction Reynolds" in t:
                hdr["Rt"] = float(t.split("=")[1])
            if "Friction factor" in t:
                hdr["lam"] = float(t.split("=")[1])
            continue
        if t:
            rows.append([float(v) for v in t.split()[:2]])
    a = np.array(rows)
    Rt = hdr["Rt"]
    yp, U = a[:, 0], a[:, 1]
    eta = yp / Rt
    ucl = float(U[-1])
    ub = 2.0 * np.trapezoid(np.concatenate([[0.0], U, [ucl]]) * (1 - np.concatenate([[0.0], eta, [1.0]])),
                            np.concatenate([[0.0], eta, [1.0]]))
    return dict(Rt=Rt, lam=hdr["lam"], yp=yp, U=U, eta=eta, ucl=ucl, ub=ub)


def main():
    D = load()
    M = {(d["s"], n): c1(d["Rt"], n) for d in D for n in LEVELS}
    print("D88 Superpipe diagnosis (frozen §0 at 8f89604). Model = principle-c1 pipe path at the survey's Re_tau,")
    print("levels rans1d.grid n 600 / 1200. dU+ = U+_model - U+_data at the data y+. Hd = headline; r? = README rough?.")
    print("Surveys 4, 6: probe file 'a' (0.3 mm). Points with y/R > 1 dropped; U_CL+ = median of U+ + (U_CL+ - U+).")

    print("\nT1 (A88.6, data only): U_b+ from the profile vs sqrt(8/lambda_file); fill below the first point by c1 (n 1200)")
    print(" or by the wall law (U+ = y+ below 11, else ln(y+)/0.421 + 5.60).  e = U_b,prof/sqrt(8/lam) - 1.")
    print(" surv   Re_tau   y+_1st   Ub_file    e(c1 fill)  e(wall-law fill)  U_CL spread  class")
    for d in D:
        ypm, Um, _ = M[(d["s"], 1200)]
        ubf = np.sqrt(8 / d["lam"])
        e1 = ub_profile(d, ypm, Um) / ubf - 1
        e2 = ub_profile(d) / ubf - 1
        cls = ("Hd" if d["s"] in HD else "Int") + (" r?" if d["s"] in ROUGH else "")
        print(f" {d['s']:4d} {d['Rt']:9.0f} {d['yp'][0]:8.1f} {ubf:9.4f}   {100 * e1:+7.3f}%     {100 * e2:+7.3f}%"
              f"        {d['ucl_spread']:.3f}     {cls}")

    print("\nT2 (A88.1-A88.4): dU_b+ split by region (E88.2); lambda share = -2 x share / U_b,model+ (E88.3), in %.")
    print(" Regions: below 1st point (dU held at first point); inner y+ < 3 Re_tau^0.5; overlap to 0.15 Re_tau; outer eta > 0.15.")
    print(" check = (U_b,model - U_b,prof(c1 fill)) - total (should be ~0: the split closes on the profile integral).")
    print(" surv  Re_tau  n    | dUb below  inner  overlap  outer  seams  total | lam%: below inner overlap outer | "
          "lam_err(prof) lam_err(file) | check")
    T2 = {}
    for d in D:
        for n in LEVELS:
            ypm, Um, ubm = M[(d["s"], n)]
            o, _ = split(d, ypm, Um)
            T2[(d["s"], n)] = (o, ubm)
            sh = {k: -200 * o[k] / ubm for k in ("below", "inner", "overlap", "outer")}
            ubp = ub_profile(d, ypm, Um)
            lp = 100 * ((ubp / ubm) ** 2 - 1)
            lf = 100 * (8 / ubm ** 2 / d["lam"] - 1)
            chk = (ubm - ubp) - o["total"]
            print(f" {d['s']:4d} {d['Rt']:8.0f} {n:5d} | {o['below']:+7.3f} {o['inner']:+7.3f} {o['overlap']:+7.3f} "
                  f"{o['outer']:+7.3f} {o['seams']:+6.3f} {o['total']:+7.3f} | {sh['below']:+6.2f} {sh['inner']:+6.2f} "
                  f"{sh['overlap']:+6.2f} {sh['outer']:+6.2f} | {lp:+7.2f}      {lf:+7.2f}     | {chk:+.4f}")

    print("\nT2b (R5b): mean dU+/U+_data per region (%), n 1200; a pure u_tau error gives one value in all three.")
    print(" surv  Re_tau   inner   overlap  outer   dU_CL+")
    for d in D:
        o, _ = T2[(d["s"], 1200)]
        print(f" {d['s']:4d} {d['Rt']:8.0f} {100 * o['r_inner']:+7.2f} {100 * o['r_overlap']:+7.2f} "
              f"{100 * o['r_outer']:+7.2f}  {o['ducl']:+6.3f}")

    print("\nT3 (A88.1, A88.2, A88.5): overlap fits. kappa_d, B_d (data); kappa_m, B_m (c1 at the same points);")
    print(" dU+ = a + b ln(y+/1000): b = slope difference (R1 predicts about +0.118), a = offset at y+ 1000.")
    print(" surv  Re_tau  npts | kappa_d  B_d    | kappa_m  B_m   (n600 / n1200 kappa_m) | a(1200)  b(600)  b(1200)")
    T3 = {}
    for d in D:
        f6 = fit_overlap(d, *M[(d["s"], 600)][:2])
        f12 = fit_overlap(d, *M[(d["s"], 1200)][:2])
        T3[d["s"]] = f12
        if f12["n"] < 3:
            print(f" {d['s']:4d} {d['Rt']:8.0f} {f12['n']:4d} | too few points")
            continue
        flag = "" if f12["n"] >= 5 else "  (<5 pts: not read)"
        print(f" {d['s']:4d} {d['Rt']:8.0f} {f12['n']:4d} | {f12['kd']:.4f} {f12['Bd']:6.3f} | {f12['km']:.4f} "
              f"{f12['Bm']:6.3f} ({f6['km']:.4f}/{f12['km']:.4f}) | {f12['a']:+.3f}  {f6['b']:+.4f}  {f12['b']:+.4f}{flag}")
    rd = [d for d in D if d["s"] in HD and T3[d["s"]]["n"] >= 5]
    x = np.log10([d["Rt"] for d in rd])
    kd = np.array([T3[d["s"]]["kd"] for d in rd])
    bb = np.array([T3[d["s"]]["b"] for d in rd])
    print(f" Hd surveys read: {len(rd)}.  kappa_d mean {kd.mean():.4f}, range {kd.min():.4f}-{kd.max():.4f}, "
          f"trend {np.polyfit(x, kd, 1)[0]:+.4f} per decade of Re_tau.")
    print(f" b mean {bb.mean():+.4f}, range {bb.min():+.4f} to {bb.max():+.4f}, trend {np.polyfit(x, bb, 1)[0]:+.4f} per decade.")
    nr = [d for d in rd if d["s"] in (17, 18, 19, 20, 21)]
    xa = np.log10([d["Rt"] for d in nr])
    aa = np.array([T3[d["s"]]["a"] for d in nr])
    pa = np.polyfit(xa, aa, 1)
    print(" R4 test: offset a at 22, 23, 26 against the linear trend (in log10 Re_tau) of surveys 17-21:")
    for d in D:
        if d["s"] in ROUGH:
            pred = np.polyval(pa, np.log10(d["Rt"]))
            print(f"   survey {d['s']}: a {T3[d['s']]['a']:+.3f}, trend {pred:+.3f}, jump {T3[d['s']]['a'] - pred:+.3f}"
                  f" (threshold 0.15)")

    print("\nT4 (A88.3, A88.4): defect error d(U_CL+ - U+) = model - data at eta (n 600 / n 1200 at eta 0.5).")
    print(" surv  Re_tau  " + "  ".join(f"eta {e:.1f}" for e in ETAS) + "  | eta 0.5 n600")
    for d in D:
        row = []
        for n in (1200, 600):
            ypm, Um, _ = M[(d["s"], n)]
            em = ypm / d["Rt"]
            row.append(defect(em, Um, Um[-1], np.array(ETAS)) - defect(d["eta"], d["U"], d["ucl"], np.array(ETAS)))
        print(f" {d['s']:4d} {d['Rt']:8.0f} " + " ".join(f"{v:+8.3f}" for v in row[0]) + f"  | {row[1][2]:+8.3f}")

    print("\nT4' (ADDED AFTER THE FIRST RUN, NOT FROZEN; disclosed in D88 §1): T4 is referenced to U_CL+, and the c1")
    print(" centreline value moves with the grid (core shear singular as l -> 0 on the axis). dU+ itself (model - data, no")
    print(" centreline reference) at eta, and the core excess: lambda share (%) of 2 int_0.6^1 (dU - dU(0.6))(1 - eta) d eta.")
    print(" surv  Re_tau  n    | dU eta 0.15  0.3     0.5     0.7     0.9    axis  | core-excess lam% | dU(0.5)-dU(0.15)")
    for d in D:
        for n in LEVELS:
            ypm, Um, ubm = M[(d["s"], n)]
            eg, dg = dgrid(d, ypm, Um)
            v = np.interp([0.15, 0.3, 0.5, 0.7, 0.9], eg, dg)
            m = eg >= 0.6
            d6 = float(np.interp(0.6, eg, dg))
            core = 2.0 * np.trapezoid((dg[m] - d6) * (1 - eg[m]), eg[m])
            print(f" {d['s']:4d} {d['Rt']:8.0f} {n:5d} | " + " ".join(f"{x:+7.3f}" for x in v) + f" {dg[-1]:+7.3f} |"
                  f" {-200 * core / ubm:+7.3f}          | {v[2] - v[0]:+7.3f}")

    print("\nT5 (A88.6, data only): pipe DNS (Pirozzoli 2024 series) against the bracketing Superpipe surveys.")
    byS = {d["s"]: d for d in D}
    for name, pair in (("6000", (9, 10)), ("12000", (11, 12))):
        q = dns(name)
        Rt = q["Rt"]
        lo, hi = byS[pair[0]], byS[pair[1]]
        t = (np.log(Rt) - np.log(lo["Rt"])) / (np.log(hi["Rt"]) - np.log(lo["Rt"]))
        lam_sp = float(np.exp((1 - t) * np.log(lo["lam"]) + t * np.log(hi["lam"])))
        print(f" DNS Re_tau {Rt:.1f}: lambda_file {q['lam']:.5f}, lambda from its U_b+ {8 / q['ub'] ** 2:.5f};"
              f" Superpipe (surveys {pair[0]}, {pair[1]}, ln-interpolated) {lam_sp:.5f}; "
              f"Superpipe/DNS - 1 = {100 * (lam_sp / q['lam'] - 1):+.2f}%")
        print(f"   U_b+ DNS {q['ub']:.3f} vs Superpipe sqrt(8/lam) {np.sqrt(8 / lam_sp):.3f}: "
              f"d = {np.sqrt(8 / lam_sp) - q['ub']:+.3f};  U_CL+ DNS {q['ucl']:.3f}")
        for s in pair:
            d = byS[s]
            parts = [f"   survey {s} (Re_tau {d['Rt']:.0f}): U_CL+ {d['ucl']:.3f};"]
            for ypq in (300.0, 1000.0):
                if 3 * np.sqrt(Rt) <= ypq <= 0.15 * Rt and 3 * np.sqrt(d["Rt"]) <= ypq <= 0.15 * d["Rt"]:
                    us = float(np.interp(np.log(ypq), np.log(d["yp"]), d["U"]))
                    ud = float(np.interp(np.log(ypq), np.log(q["yp"]), q["U"]))
                    parts.append(f" U+(y+ {ypq:.0f}) SP {us:.3f} DNS {ud:.3f} SP-DNS {us - ud:+.3f};")
            for e in (0.2, 0.5):
                dsp = float(defect(d["eta"], d["U"], d["ucl"], e))
                ddn = float(defect(q["eta"], q["U"], q["ucl"], e))
                parts.append(f" defect(eta {e}) SP {dsp:.3f} DNS {ddn:.3f} SP-DNS {dsp - ddn:+.3f};")
            print("".join(parts))
            # T5' (added after the first run, not frozen): buffer and lower overlap, inner form, and the ratio
            parts = [f"     T5' survey {s} vs DNS, (SP - DNS) and (SP/DNS - 1) in U+:"]
            for ypq in (50.0, 100.0, 300.0, 1000.0):
                if d["yp"][0] <= ypq <= 0.15 * min(Rt, d["Rt"]):
                    us = float(np.interp(np.log(ypq), np.log(d["yp"]), d["U"]))
                    ud = float(np.interp(np.log(ypq), np.log(q["yp"]), q["U"]))
                    parts.append(f" y+ {ypq:.0f}: {us - ud:+.3f} ({100 * (us / ud - 1):+.2f}%);")
            print("".join(parts))
        # c1 against the DNS, same T2 split
        for n in LEVELS:
            ypm, Um, ubm = c1(Rt, n)
            dd = dict(Rt=Rt, eta=q["eta"], yp=q["yp"], U=q["U"], ucl=q["ucl"])
            o, _ = split(dd, ypm, Um)
            print(f"   c1 vs DNS n {n}: lambda err {100 * ((q['ub'] / ubm) ** 2 - 1):+.2f}%; dU_b+ inner {o['inner']:+.3f} "
                  f"overlap {o['overlap']:+.3f} outer {o['outer']:+.3f} below {o['below']:+.4f} total {o['total']:+.3f};"
                  f" fit: " + ", ".join(f"{k} {v:.4f}" if isinstance(v, float) else f"{k} {v}"
                                         for k, v in fit_overlap(dd, ypm, Um).items()))
            print(f"     T5' (not frozen) c1 U_CL+ {Um[-1]:.3f} vs DNS {q['ucl']:.3f} (d {Um[-1] - q['ucl']:+.3f}); "
                  f"c1 U_b+ {ubm:.3f} vs DNS {q['ub']:.3f}")

    print("\nREV 1 (D88 §2, added after the judge's rev-0 and rev-1 reports; NOT FROZEN): numbers that rev 1 quotes.")
    q = dns("6000")
    lo, hi = byS[8], byS[9]
    t = (np.log(q["Rt"]) - np.log(lo["Rt"])) / (np.log(hi["Rt"]) - np.log(lo["Rt"]))
    lam89 = float(np.exp((1 - t) * np.log(lo["lam"]) + t * np.log(hi["lam"])))
    g89 = 100 * (lam89 / q["lam"] - 1)
    print(f" Bracketing pair at DNS Re_tau {q['Rt']:.1f}: surveys 8, 9 (t = {t:.3f}): Superpipe lambda {lam89:.6f};"
          f" Superpipe/DNS - 1 = {g89:+.2f}%")
    print(f" Gap uncertainty at 6008: quadrature of pairing (|5.01 - {g89:.2f}| = {abs(5.01 - g89):.2f}) and Superpipe"
          f" lambda 1.0: +-{np.hypot(abs(5.01 - g89), 1.0):.1f} points; at 12055: +-1.0 (DNS lambda uncertainty not stated)")
    for lab, keep in (("Hd without survey 26", lambda s: s in HD and s != 26),
                      ("surveys 12-21", lambda s: s in HD and s not in ROUGH)):
        rr = [d for d in D if keep(d["s"]) and T3[d["s"]]["n"] >= 5]
        xx = np.log10([d["Rt"] for d in rr])
        kk = np.array([T3[d["s"]]["kd"] for d in rr])
        print(f" kappa_d trend, {lab} ({len(rr)} surveys): {np.polyfit(xx, kk, 1)[0]:+.4f} per decade of Re_tau")


if __name__ == "__main__":
    main()
