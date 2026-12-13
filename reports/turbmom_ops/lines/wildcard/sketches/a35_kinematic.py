"""a35 kinematic stage (frozen; see STATE.md section "a35 paper", tests KD1-KD3, KR, KA, K-res). Data only, no eps.

Split (A1 universal active structure, A3 inactive horizontal with R^i_12 = R^i_22 = 0, A4 beta = 1/2). Per station,
medians over a band of u = uu/(-uv), q = vv/(-uv), w = ww/(-uv), n = (uu - vv)/(-uv), r = -uv/k.
Band L: y+ >= 30, 0.1 <= y/delta <= 0.4 (channel, Couette, pipe). Band C (Couette core): 0.7 <= y/delta <= 0.9.
Flow value = median over its stations; Reynolds-number spread = [min, max] of station medians (reported).
Constants for KA from sketches/a35_constants.log (HOM23, fixed before this script was written).
Run once, after the ACK: python3 reports/turbmom_ops/lines/wildcard/sketches/a35_kinematic.py
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../../.."))
D = os.path.join(ROOT, "data")
print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
R_A = (0.320, 0.293, 0.333); N_A = (2.359, 2.025, 3.891); Q_A = (0.980, 0.708, 1.207)   # median, min, max (a35_constants.log)


def load(p):
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if line.lstrip()[:1] in ("%", "#", "*") or not line.strip():
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def stn(eta, yp, uu, vv, ww, uv, st):
    s = slice(None, None, st); eta, yp, uu, vv, ww, tau = eta[s], yp[s], uu[s], vv[s], ww[s], -uv[s]
    out = {}
    for band, (lo, hi) in (("L", (0.1, 0.4)), ("C", (0.7, 0.9))):
        m = (yp >= 30) & (eta >= lo) & (eta <= hi) & (tau > 0)
        k = (uu + vv + ww)[m] / 2; t = tau[m]
        out[band] = dict(u=np.median(uu[m] / t), q=np.median(vv[m] / t), w=np.median(ww[m] / t), n=np.median((uu - vv)[m] / t),
                         r=np.median(t / k), inv_r=np.median(k / t), npts=int(m.sum()))
    return out


def flows(st):
    F = {"channel": [], "Couette": [], "pipe": []}
    for re_ in (1000, 5200):
        f = load(os.path.join(D, f"wall_budget_dns/channel_lee_moser/LM_Channel_{re_}_vel_fluc_prof.dat"))
        F["channel"].append((f"Lee-Moser {re_}", stn(f[:, 0], f[:, 1], f[:, 2], f[:, 3], f[:, 4], f[:, 5], st)))
    for nm, path in (("Hoyas-Jimenez 550", "hoyas_jimenez_Re550.prof"), ("Hoyas-Jimenez 950", "hoyas_jimenez_Re950.prof"),
                     ("Hoyas-Jimenez 2000", "hoyas_jimenez_Re2000.prof"), ("Lozano-Jimenez 4200", "lozano_jimenez_Re4200.prof")):
        p = load(os.path.join(D, "channel_dns", path))
        F["channel"].append((nm, stn(p[:, 0], p[:, 1], p[:, 3] ** 2, p[:, 4] ** 2, p[:, 5] ** 2, p[:, 10], st)))
    for box in ("020PI", "100PI"):
        f = load(os.path.join(D, f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_vel_fluc_prof.txt"))
        F["Couette"].append((f"Lee-Moser Couette 500 {box}", stn(f[:, 0], f[:, 1], f[:, 2], f[:, 3], f[:, 4], f[:, 5], st)))
    m = load(os.path.join(D, "couette_dns/Cou2000.16pi.avg.txt")); lo = m[:, 0] <= 1.0 + 1e-9; m = m[lo]
    F["Couette"].append(("Hoyas-Oberlack Couette 1974", stn(m[:, 0], m[:, 1], m[:, 3] ** 2, m[:, 4] ** 2, m[:, 5] ** 2, m[:, 6], st)))
    for re_ in (171, 260, 507, 986):
        p = np.loadtxt(os.path.join(D, f"couette_dns/coue{re_}.dat"), skiprows=18)
        F["Couette"].append((f"Pirozzoli Couette {re_}", stn(p[:, 0], p[:, 1], p[:, 3] ** 2, p[:, 4] ** 2, p[:, 5] ** 2, p[:, 6], st)))
    for re_ in (180, 360, 550, 1000):
        a = np.loadtxt(os.path.join(D, f"wall_budget_dns/pipe_el_khoury/pipe_{re_}.dat"), comments="#")
        F["pipe"].append((f"El Khoury pipe {re_}", stn(a[:, 0], a[:, 1], a[:, 4] ** 2, a[:, 2] ** 2, a[:, 3] ** 2, -np.abs(a[:, 5]), st)))
    return F


def fv(F, fl, band, key):
    v = [s[band][key] for _, s in F[fl]]
    return float(np.median(v)), float(min(v)), float(max(v))


def evaluate(F, out):
    ch = {k: fv(F, "channel", "L", k)[0] for k in ("u", "q", "w", "n", "inv_r")}
    cu = {k: fv(F, "Couette", "L", k)[0] for k in ("u", "q", "w", "n", "inv_r")}
    qC = fv(F, "Couette", "C", "q")[0]
    du, dq, dw, dn, dir_ = (cu[k] - ch[k] for k in ("u", "q", "w", "n", "inv_r"))
    kd1 = abs(cu["q"] / ch["q"] - 1) > 0.10
    beta = du / (du + dw) if (du + dw) > 0 else np.nan
    kd2 = not (0.35 <= beta <= 0.65) if np.isfinite(beta) else True
    kd3 = abs(dn - dir_) > 0.3
    kr = abs(qC / ch["q"] - 1) > 0.10
    r_ch = fv(F, "channel", "L", "r")[0]
    n_lo = N_A[1] + (1 / r_ch - 1 / R_A[1]); n_hi = N_A[2] + (1 / r_ch - 1 / R_A[2])
    n_lo, n_hi = min(n_lo, n_hi), max(n_lo, n_hi)
    ka = (not (Q_A[1] <= ch["q"] <= Q_A[2])) or (not (n_lo <= ch["n"] <= n_hi))
    if out:
        print(f"  KD1 q = vv/(-uv), band L: channel {ch['q']:.3f}, Couette {cu['q']:.3f}, ratio-1 {cu['q'] / ch['q'] - 1:+.3f} -> {'TRIGGERED' if kd1 else 'clear'}")
        print(f"  KD2 beta = du/(du+dw): du {du:+.3f}, dw {dw:+.3f}, beta {beta:.3f} (needs 0.35-0.65 and du+dw > 0) -> {'TRIGGERED' if kd2 else 'clear'}")
        print(f"  KD3 dn {dn:+.3f} against d(1/r) {dir_:+.3f} (beta = 1/2), |diff| {abs(dn - dir_):.3f} (limit 0.3) -> {'TRIGGERED' if kd3 else 'clear'}")
        print(f"  KR  Couette core q (band C) {qC:.3f} against channel band-L q {ch['q']:.3f}, ratio-1 {qC / ch['q'] - 1:+.3f} -> {'TRIGGERED' if kr else 'clear'}")
        print(f"  KA  channel q {ch['q']:.3f} in HOM23 [{Q_A[1]:.3f}, {Q_A[2]:.3f}]; channel n {ch['n']:.3f} in predicted [{n_lo:.3f}, {n_hi:.3f}] (r {r_ch:.3f}) -> {'TRIGGERED' if ka else 'clear'}")
    return (kd1, kd2, kd3, kr, ka)


res = {}
for st, lab in ((1, "native grid"), (2, "every second point")):
    F = flows(st)
    print(f"\n=== {lab} ===")
    for fl in ("channel", "Couette", "pipe"):
        for nm, s in F[fl]:
            a, c = s["L"], s["C"]
            print(f"  {fl:8} {nm:30} L(n {a['npts']:3d}): u {a['u']:.3f} q {a['q']:.3f} w {a['w']:.3f} n {a['n']:.3f} r {a['r']:.3f} | C(n {c['npts']:3d}): q {c['q']:.3f} n {c['n']:.3f} r {c['r']:.3f}")
        for band in ("L", "C"):
            print(f"  {fl:8} FLOW band {band}: " + "  ".join(f"{k} {fv(F, fl, band, k)[0]:.3f} [{fv(F, fl, band, k)[1]:.3f}, {fv(F, fl, band, k)[2]:.3f}]" for k in ("u", "q", "w", "n", "r")))
    print(f"  --- tests ({lab}) ---")
    res[st] = evaluate(F, True)
kres = res[1] != res[2]
dead = any(res[1]) or any(res[2]) or kres
names = ("KD1", "KD2", "KD3", "KR", "KA")
print(f"\n  K-res: native {res[1]}, every second point {res[2]} -> {'TRIGGERED' if kres else 'clear'}")
print("\nFROZEN-RULE VERDICT: a35 kinematic stage " + ("FAILS" if dead else "SURVIVES") + " ("
      + ", ".join(f"{n} {'x' if res[1][i] or res[2][i] else '-'}" for i, n in enumerate(names)) + f", K-res {'x' if kres else '-'})")
