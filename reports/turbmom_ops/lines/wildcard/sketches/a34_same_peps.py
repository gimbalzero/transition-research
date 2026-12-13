"""a34 (coordinator ruling on proposal 16d7271, step 1): frozen, replayable check of the statement

    S: "Plane channel and plane Couette flow sit at the same P/eps in the outer/log region, with -uv/k about 0.26
        against 0.20; so no local plane-shear closure that maps P/eps to the stress anisotropy can hold for both."

Data only (committed DNS); screen-grade line check, no law is tested. The frozen text is in STATE.md (a34).

Region (both flows): y+ >= 30 and 0.1 <= y/delta <= 0.9 (delta = half-height, radius, or Couette half-gap h).
Point quantities: P/eps = tau*S/eps, s = -uv/k = tau/k, Re_t = k^2/(nu eps) (wall units, nu = 1).
Reading A (as audition 30): per station the median over the region; per flow the median over stations; the
  Reynolds-number spread of a flow is the interval [min, max] of its station medians.
Reading B (matched P/eps): only region points with |P/eps - 1| <= 0.10; station median of s (station kept if it
  has >= 5 such points); spread = [min, max] over kept stations.
Kill (S withdrawn if any holds, on either resolution):
  K1 the channel and Couette flow medians of P/eps (reading A) differ by more than 10%;
  K2 the channel and Couette s intervals of reading A overlap;
  K3 the channel and Couette s intervals of reading B overlap, or either flow keeps fewer than 2 stations in B;
  K4 the verdict differs between the native grid and every second point (resolution check).
Pipe (El Khoury) and mixing layer (Rogers-Moser 1994) are reported rows, not part of the kill.
Run once, on the pinned interpreter: python3 reports/turbmom_ops/lines/wildcard/sketches/a34_same_peps.py
"""
import importlib.util, os, sys
import numpy as np
import scipy

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../../.."))
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("wb", os.path.join(ROOT, "validation/turbmom_wall_budget_dns.py"))
WB = importlib.util.module_from_spec(spec); spec.loader.exec_module(WB)
import a24_common as C

D = os.path.join(ROOT, "data")
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")


def load(p):
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if line.lstrip().startswith("%") or not line.strip():
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def station(eta, yplus, k, tau, shear, eta_b, eps_b, st):
    s = slice(None, None, st)
    eta, yplus, k, tau, shear = eta[s], yplus[s], k[s], tau[s], shear[s]
    eps = np.interp(eta, eta_b, eps_b)
    ok = (k > 0) & (tau > 0) & (shear > 0) & (eps > 0) & (yplus >= 30) & (eta >= 0.1) & (eta <= 0.9)
    pe = tau[ok] * shear[ok] / eps[ok]; sk = tau[ok] / k[ok]; ret = k[ok] ** 2 / eps[ok]; e = eta[ok]
    return dict(pe=pe, s=sk, ret=ret, eta=e)


def wall_flows(st):
    F = {"channel": [], "Couette": [], "pipe": []}
    for name, mean, terms in WB.lee_moser_cases():
        F["channel"].append((name, "tab", station(*mean, terms[0], terms[1], st)))
    for re_ in (550, 950, 2000):
        p = np.loadtxt(os.path.join(D, f"channel_dns/hoyas_jimenez_Re{re_}.prof"), comments="%")
        b = np.loadtxt(os.path.join(D, f"channel_dns/hoyas_jimenez_Re{re_}.bal.kbal"), comments="%")
        k = (p[:, 3] ** 2 + p[:, 4] ** 2 + p[:, 5] ** 2) / 2
        F["channel"].append((f"Hoyas-Jimenez {re_}", "tab", station(p[:, 0], p[:, 1], k, np.abs(p[:, 10]), p[:, 6], b[:, 0], np.abs(b[:, 2]), st)))
    for box in ("020PI", "100PI"):
        pre = os.path.join(D, f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_")
        m = np.loadtxt(pre + "mean_prof.txt", comments="%"); f = np.loadtxt(pre + "vel_fluc_prof.txt", comments="%")
        b = np.loadtxt(pre + "RSTE_k_prof.txt", comments="%")
        F["Couette"].append((f"Lee-Moser Couette 500 {box}", "tab", station(m[:, 0], m[:, 1], f[:, 8], np.abs(f[:, 5]), m[:, 3], b[:, 0], np.abs(b[:, 7]), st)))
    bud = {c: load(os.path.join(D, f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt")) for c in ("uu", "vv", "ww")}
    yh_b = bud["uu"][:, 0]; E = -0.5 * sum(bud[c][:, 2] for c in bud); lo = yh_b <= 1.0 + 1e-9
    m = load(os.path.join(D, "couette_dns/Cou2000.16pi.avg.txt")); yhm, ypm, U, ur, vr, wr, uv, dU = m.T[:8]
    lm_ = yhm <= 1.0 + 1e-9
    F["Couette"].append(("Hoyas-Oberlack Couette 1974", "tab", station(yhm[lm_], ypm[lm_], 0.5 * (ur ** 2 + vr ** 2 + wr ** 2)[lm_], -uv[lm_], dU[lm_], yh_b[lo], E[lo], st)))
    for name, mean, budget in WB.pirozzoli_couette_cases(st):
        eta_b, eps_b, _ = budget
        F["Couette"].append((name, "digitised", station(*mean, eta_b, eps_b, 1)))
    for re_ in (180, 360, 550, 1000):
        a = np.loadtxt(os.path.join(D, f"wall_budget_dns/pipe_el_khoury/pipe_{re_}.dat"), comments="#")
        k = (a[:, 2] ** 2 + a[:, 3] ** 2 + a[:, 4] ** 2) / 2; eps = -(a[:, 7] + a[:, 8] + a[:, 9]) / 2
        F["pipe"].append((f"El Khoury pipe {re_}", "tab", station(a[:, 0], a[:, 1], k, np.abs(a[:, 5]), -a[:, 6], a[:, 0], eps, st)))
    return F


def mixing_layer(st):
    out = []
    for case in ("case1", "case2", "case3"):
        sts = C._shl05(case); n = len(sts)
        for s_ in sts[n // 2:]:
            f = s_["label"]; txt = open(os.path.join(D, f"free_shear_r85/rogers_moser1994_shl05/{case}/{f}")).read().split("---End of Header---", 1)[1]
            a = np.array([[float(v) for v in l.split()[:9]] for l in txt.splitlines() if l.strip() and not l.lstrip().startswith("#")])[::st]
            y, U, uv, k, eps = a[:, 0], a[:, 1], a[:, 6], (a[:, 3] + a[:, 4] + a[:, 5]) / 2, np.abs(a[:, 8])
            dUdy = np.gradient(U, y); shear = np.abs(dUdy); tau = -uv * np.sign(dUdy)
            dw = (U.max() - U.min()) / shear.max(); z = (y - y[int(np.argmax(np.abs(uv)))]) / dw
            ok = (np.abs(z) <= 1) & (k > 0) & (tau > 0) & (eps > 0) & (shear > 0)
            out.append((f"RM94 {case} {f}", dict(pe=tau[ok] * shear[ok] / eps[ok], s=tau[ok] / k[ok])))
    return out


def med(x):
    return float(np.median(x)) if len(x) else np.nan


def readings(F):
    R = {}
    for fl in ("channel", "Couette", "pipe"):
        A = [(nm, med(d["pe"]), med(d["s"]), med(d["ret"]), len(d["s"])) for nm, _, d in F[fl]]
        B = []
        for nm, _, d in F[fl]:
            sel = np.abs(d["pe"] - 1) <= 0.10
            B.append((nm, int(sel.sum()), med(d["s"][sel]) if sel.sum() >= 5 else np.nan, med(d["ret"][sel]) if sel.sum() >= 5 else np.nan))
        R[fl] = (A, B)
    return R


def interval(v):
    v = np.array([x for x in v if np.isfinite(x)])
    return (float(v.min()), float(v.max()), len(v)) if len(v) else (np.nan, np.nan, 0)


def overlap(a, b):
    return not (a[1] < b[0] or b[1] < a[0])


def verdict(R, out=True):
    (Ac, Bc), (Au, Bu) = R["channel"], R["Couette"]
    pe_c = med([r[1] for r in Ac]); pe_u = med([r[1] for r in Au])
    k1 = abs(pe_c / pe_u - 1) > 0.10
    iAc, iAu = interval([r[2] for r in Ac]), interval([r[2] for r in Au])
    iBc, iBu = interval([r[2] for r in Bc]), interval([r[2] for r in Bu])
    k2 = overlap(iAc, iAu)
    k3 = overlap(iBc, iBu) or iBc[2] < 2 or iBu[2] < 2
    if out:
        print(f"  K1 flow-median P/eps: channel {pe_c:.3f}, Couette {pe_u:.3f}, ratio-1 {pe_c / pe_u - 1:+.3f} -> {'TRIGGERED' if k1 else 'clear'}")
        print(f"  K2 reading A -uv/k: channel [{iAc[0]:.3f}, {iAc[1]:.3f}] (n {iAc[2]}), Couette [{iAu[0]:.3f}, {iAu[1]:.3f}] (n {iAu[2]}) -> {'TRIGGERED' if k2 else 'clear'}")
        print(f"  K3 reading B -uv/k: channel [{iBc[0]:.3f}, {iBc[1]:.3f}] (n {iBc[2]}), Couette [{iBu[0]:.3f}, {iBu[1]:.3f}] (n {iBu[2]}) -> {'TRIGGERED' if k3 else 'clear'}")
    return (k1, k2, k3), dict(pe_c=pe_c, pe_u=pe_u, A=(iAc, iAu), B=(iBc, iBu))


res = {}
for st, lab in ((1, "native grid"), (2, "every second point")):
    F = wall_flows(st); R = readings(F)
    print(f"\n=== {lab} ===")
    for fl in ("channel", "Couette", "pipe"):
        A, B = R[fl]
        for (nm, pe, s, ret, n), (_, nb, sb, retb) in zip(A, B):
            src = dict((x[0], x[1]) for x in F[fl])[nm]
            print(f"  {fl:8} {nm:32} [{src:9}] A: P/eps {pe:.3f} -uv/k {s:.3f} Re_t {ret:7.0f} (n {n:3d}) | B: n {nb:3d} -uv/k {sb:.3f} Re_t {retb:7.0f}")
    if st == 1:
        print("  report: reading A P/eps and -uv/k by y/delta bin (0.1-0.2 .. 0.8-0.9), median over stations")
        for fl in ("channel", "Couette", "pipe"):
            rowp, rows = [], []
            for a in np.arange(0.1, 0.9, 0.1):
                rowp.append(med([med(d["pe"][(d["eta"] >= a) & (d["eta"] < a + 0.1)]) for _, _, d in F[fl] if np.any((d["eta"] >= a) & (d["eta"] < a + 0.1))]))
                rows.append(med([med(d["s"][(d["eta"] >= a) & (d["eta"] < a + 0.1)]) for _, _, d in F[fl] if np.any((d["eta"] >= a) & (d["eta"] < a + 0.1))]))
            print(f"    {fl:8} P/eps " + " ".join(f"{v:.2f}" for v in rowp) + " | -uv/k " + " ".join(f"{v:.3f}" for v in rows))
        print("  report: reading-B points, -uv/k by Re_t bin (all stations pooled per flow)")
        edges = [0, 100, 200, 400, 800, 1600, 1e9]
        for fl in ("channel", "Couette", "pipe"):
            pe = np.concatenate([d["pe"] for _, _, d in F[fl]]); s = np.concatenate([d["s"] for _, _, d in F[fl]]); rt = np.concatenate([d["ret"] for _, _, d in F[fl]])
            sel = np.abs(pe - 1) <= 0.10
            print(f"    {fl:8} " + "  ".join(f"Re_t {edges[i]}-{edges[i + 1] if edges[i + 1] < 1e8 else 'inf'}: {med(s[sel & (rt >= edges[i]) & (rt < edges[i + 1])]):.3f} (n {int((sel & (rt >= edges[i]) & (rt < edges[i + 1])).sum())})" for i in range(len(edges) - 1)))
        tabonly = {fl: ([r for r in R[fl][0] if dict((x[0], x[1]) for x in F[fl])[r[0]] == "tab"], None) for fl in ("Couette",)}
        iA = interval([r[2] for r in tabonly["Couette"][0]])
        print(f"  label: Couette reading A -uv/k with tabulated-eps stations only: [{iA[0]:.3f}, {iA[1]:.3f}] (n {iA[2]}); the kill uses all stations (wider interval, stricter for S)")
        ml = mixing_layer(1)
        print("  report: mixing layer (RM94, |y - y_pk| <= delta_omega): station medians P/eps, -uv/k")
        for nm, d in ml:
            sel = np.abs(d["pe"] - 1) <= 0.10
            print(f"    {nm:24} P/eps {med(d['pe']):.2f}  -uv/k {med(d['s']):.3f}  | B: n {int(sel.sum())} -uv/k {med(d['s'][sel]) if sel.sum() >= 5 else np.nan:.3f}")
        print(f"  pipe vs channel reading A -uv/k intervals overlap: {overlap(interval([r[2] for r in R['pipe'][0]]), interval([r[2] for r in R['channel'][0]]))} (report)")
    print(f"  --- kill evaluation ({lab}) ---")
    res[st] = verdict(R)

k_n, v_n = res[1]; k_h, v_h = res[2]
k4 = (k_n != k_h)
withdrawn = any(k_n) or any(k_h) or k4
print(f"\n  K4 resolution: native {k_n}, every second point {k_h} -> {'TRIGGERED' if k4 else 'clear'}")
for key in ("pe_c", "pe_u"):
    print(f"  resolution change {key}: {100 * abs(v_h[key] / v_n[key] - 1):.2f}%")
print(f"\nFROZEN-RULE VERDICT: statement S {'WITHDRAWN' if withdrawn else 'STANDS'} "
      f"(K1 {'x' if k_n[0] or k_h[0] else '-'}, K2 {'x' if k_n[1] or k_h[1] else '-'}, K3 {'x' if k_n[2] or k_h[2] else '-'}, K4 {'x' if k4 else '-'})")
