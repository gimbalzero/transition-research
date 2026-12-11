"""Data-only check of the high-Reynolds-number wall-layer profiles added for D41 (no law is tested or proposed).

For every new profile (ZPG DNS, ZPG LES, ZPG PIV, APG DNS), and for the committed channel and pipe profiles
above Re_tau 2000 used for the family comparison, print:
  Re_tau, the peak of -uv+ and its height, and the diagnostic mixing length l/delta = sqrt(-uv)/(dU/dy)/delta
  at eta = y/delta = 0.3, 0.5, 0.7 (delta = delta99 for boundary layers, h for channels, R for pipes),
  plus a1 = -uv/k where k is available.
dU/dy and -uv at eta come from a least-squares quadratic in eta over |eta - eta0| <= w, with w = 0.05 (primary)
and w = 0.025 (check). "dl%" is the relative change of l between the two windows; rows over 2% are flagged "*".
The last block gives the spread between independent sources at matched Re_tau.

Inputs: data/bl_zpg_sillero2013, data/bl_zpg_les_eitelamor2014, data/bl_zpg_piv_knoop2025,
data/apg_bl_dns_rkein2023 (CSV written by each make_profiles.py), data/channel_dns, data/wall_budget_dns/
channel_lee_moser, data/pipe_dns. Run from the repository root:
    python3 validation/turbmom_highre_wall_targets.py > validation/turbmom_highre_wall_targets.log
"""
import csv
import os
import re

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, "data", *p)
ETAS = (0.3, 0.5, 0.7)
W1, W2 = 0.05, 0.025


def load_csv(path):
    with open(path) as f:
        r = csv.reader(f)
        head = next(r)
        a = np.array([[float(x) for x in row] for row in r])
    return {h: a[:, i] for i, h in enumerate(head)}


def cases(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def fit_at(eta, q, e0, w):
    m = np.abs(eta - e0) <= w
    c = np.polyfit(eta[m] - e0, q[m], 2)
    return c[2], c[1], int(m.sum())          # value, d/d eta, points


def diag(eta, U, muv, k=None):
    """eta = y/delta, U = U+, muv = -uv+ (positive), k = k+ or None."""
    out = []
    for e in ETAS:
        r = {}
        for w in (W1, W2):
            _, dU, n = fit_at(eta, U, e, w)
            t, _, _ = fit_at(eta, muv, e, w)
            r[w] = (np.sqrt(max(t, 0.0)) / dU, t, n)
        l1, l2 = r[W1][0], r[W2][0]
        a1 = r[W1][1] / np.interp(e, eta, k) if k is not None else float("nan")
        out.append((l1, 100.0 * (l2 - l1) / l1, a1, min(r[W1][2], r[W2][2])))
    i = int(np.argmax(muv))
    return out, float(muv[i]), float(eta[i])


def row(name, Ret, extra, d):
    out, pk, epk = d
    s = "%-30s %7.0f %6s %7.3f %7.4f" % (name, Ret, extra, pk, epk)
    flag = ""
    for l, dl, a1, n in out:
        s += " %7.4f %5.1f" % (l, dl)
        if abs(dl) > 2.0:
            flag = " *"
    s += "  " + " ".join("%5.3f" % o[2] if np.isfinite(o[2]) else "    -" for o in out)
    print(s + flag)
    return out, pk


HEAD = ("%-30s %7s %6s %7s %7s" % ("profile", "Re_tau", "beta", "pk-uv+", "eta_pk") +
        "".join(" %7s %5s" % ("l/d@%.1f" % e, "dl%") for e in ETAS) + "  " +
        " ".join("%5s" % ("a1@%.1f" % e) for e in ETAS))


def zpg_dns():
    print("\n[ZPG DNS] Sillero, Jimenez & Moser (2013), data/bl_zpg_sillero2013; delta = delta99 (code value)")
    print(HEAD)
    res = {}
    for c in cases(D("bl_zpg_sillero2013", "cases.csv")):
        p = load_csv(D("bl_zpg_sillero2013", "profile_ReTheta_%s.csv" % c["Re_theta_nominal"]))
        res["SJM %s" % c["Re_theta_nominal"]] = (float(c["Re_tau"]), row(
            "SJM Re_theta %s" % c["Re_theta_nominal"], float(c["Re_tau"]), "0",
            diag(p["y_over_d99"], p["U_plus"], -p["uv_plus"], p["k_plus"])))
    return res


def zpg_les():
    print("\n[ZPG LES] Eitel-Amor, Orlu & Schlatter (2014), data/bl_zpg_les_eitelamor2014; delta99 as supplied;"
          " Re_tau >= 1000 only")
    print(HEAD)
    res = {}
    for c in cases(D("bl_zpg_les_eitelamor2014", "cases.csv")):
        Ret = float(c["Re_tau"])
        if Ret < 1000:
            continue
        p = load_csv(D("bl_zpg_les_eitelamor2014", "profile_ReTau_%04d.csv" % round(Ret)))
        res["LES %04d" % round(Ret)] = (Ret, row("EOS LES Re_theta %.0f" % float(c["Re_theta"]), Ret, "0",
                                                   diag(p["y_over_d99"], p["U_plus"], -p["uv_plus"], p["k_plus"])))
    return res


def zpg_piv():
    print("\n[ZPG PIV] Knoop, Hassanein & Baars (2025) DU-BLF, data/bl_zpg_piv_knoop2025; delta99 recomputed"
          " (U = 0.99 Uinf); no k (2C PIV)")
    print(HEAD)
    res = {}
    for c in cases(D("bl_zpg_piv_knoop2025", "cases.csv")):
        p = load_csv(D("bl_zpg_piv_knoop2025", "profile_%s.csv" % c["case"]))
        Ret = float(c["Re_tau_d99"])
        res["PIV %s" % c["case"]] = (Ret, row("Delft PIV %s" % c["case"], Ret, "0",
                                              diag(p["y_over_d99"], p["U_plus"], -p["uv_plus"])))
        print("%-30s Re_tau with the file's delta (%.4f m): %.0f" % ("", float(c["delta_file_m"]),
                                                                    float(c["Re_tau_file"])))
    return res


def apg_dns():
    print("\n[APG DNS] Rkein & Laval (2023), data/apg_bl_dns_rkein2023; delta99 = 0.99 U_e, U_e from the"
          " vorticity integral; beta local")
    print(HEAD)
    res = {}
    for c in cases(D("apg_bl_dns_rkein2023", "cases.csv")):
        tag = c["file"][16:20]
        p = load_csv(D("apg_bl_dns_rkein2023", c["file"]))
        Ret = float(c["Re_tau"])
        res["APG %s" % tag] = (Ret, row("RL APG Re_theta %s (x %.0f)" % (tag, float(c["X"])), Ret,
                                        "%.2f" % float(c["beta"]),
                                        diag(p["y_over_d99"], p["U_plus"], -p["uv_plus"], p["k_plus"])))
    ev = load_csv(D("apg_bl_dns_rkein2023", "evolution.csv"))
    print("beta history (x: beta, Re_tau):", ", ".join(
        "%.0f: %.2f, %.0f" % (x, b, r) for x, b, r in zip(ev["X"], ev["beta"], ev["Re_tau"]) if x % 100 == 0))
    return res


def prof(path):
    txt = open(path, encoding="latin-1").read()
    a = np.array([l.split() for l in txt.splitlines() if l.strip() and not l.lstrip().startswith("%")],
                 dtype=float)
    return txt, a


def family():
    print("\n[Family, committed files] channels: delta = h (half height); pipe: delta = R; eta = y/delta")
    print(HEAD)
    for f in ("hoyas_jimenez_Re2000.prof", "lozano_jimenez_Re4200.prof"):
        txt, a = prof(D("channel_dns", f))
        Ret = float(re.search(r"Re_\{\\tau\}\s*=\s*([0-9.]+)", txt).group(1))
        # columns y/h, y+, U+, u'+, v'+, w'+, ..., uv'+ (11)
        k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
        row("channel " + f.split(".")[0], Ret, "-", diag(a[:, 0], a[:, 2], -a[:, 10], k))
    lm = D("wall_budget_dns", "channel_lee_moser")
    _, m = prof(os.path.join(lm, "LM_Channel_5200_mean_prof.dat"))
    _, v = prof(os.path.join(lm, "LM_Channel_5200_vel_fluc_prof.dat"))
    assert np.allclose(m[:, 0], v[:, 0])
    Ret = m[-1, 1] / m[-1, 0]
    row("channel lee_moser_5200", Ret, "-", diag(m[:, 0], m[:, 2], -v[:, 5], v[:, 8]))
    for R in (2000, 3000, 6000, 12000):
        txt, a = prof(D("pipe_dns", "Pipe_profiles_Retau%d.dat" % R))
        Ret = float(re.search(r"Friction Reynolds number\s*=\s*([0-9.]+)", txt).group(1))
        # columns y+, U_z+, P+, u_z^2, u_r^2, u_t^2, u_z u_r (= -uv+ with r toward the axis), p^2
        k = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5])
        row("pipe pirozzoli Re_tau %d" % R, Ret, "-", diag(a[:, 0] / Ret, a[:, 1], a[:, 6], k))


def spread(res):
    print("\n[Spread at matched Re_tau, independent sources] relative to the first entry of each group")
    groups = [("~1100", ["LES 1169", "PIV U05"]),
              ("~1350", ["SJM 4000", "LES 1367"]),
              ("~1950", ["SJM 6500", "LES 1937", "PIV U10"])]
    print("%-7s %-10s %7s %7s %8s %8s %8s" % ("group", "profile", "Re_tau", "pk-uv+", "dl@0.3%", "dl@0.5%",
                                                "dl@0.7%"))
    for g, keys in groups:
        ref = res[keys[0]]
        for kk in keys:
            Ret, (out, pk) = res[kk]
            print("%-7s %-10s %7.0f %7.3f %8.1f %8.1f %8.1f" % (
                g, kk, Ret, pk, *[100.0 * (o[0] - r[0]) / r[0] for o, r in zip(out, ref[1][0])]))
    print("Above Re_tau 2000 (delta99 based) only one independent ZPG source with measured -uv is open here:"
          " Delft PIV U15 (2782) and U20 (3590); EOS LES ends at 2479.")


def main():
    print("High-Re wall-layer targets: data-only diagnostics (no law tested).")
    print("l/d = sqrt(-uv)/(dU/dy)/delta from quadratic fits, window w = %.3f; dl%% = change with w = %.3f;"
          " a1 = -uv/k at w = %.3f" % (W1, W2, W1))
    res = {}
    res.update(zpg_dns())
    res.update(zpg_les())
    res.update(zpg_piv())
    res.update(apg_dns())
    family()
    spread(res)


if __name__ == "__main__":
    main()
