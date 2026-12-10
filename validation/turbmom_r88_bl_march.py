"""Result 88 (reports/turbmom_results/R88.md): the D7 k-L rule marched forward in the Schlatter & Orlu ZPG boundary
layer, with the energy equation including mean advection and W taken from the solution at each station.
Solver: src/turbmom/klbl.py (rule and constants in its docstring and in R88.md, committed before solving).
  (A) D7 as written;  (B) D7 with nu_t <= a1 k/|S|, a1 = 0.30.
Convergence: grids n 320/640 x steps dx_frac 0.02/0.01; start-independence: inflow Re_theta 677 vs 1007.
Comparison: the principle (scorecard model, sigma.march closure 'principle', same 677 inflow), dx 0.02/0.01.
Ducts: candidate B in the D4/D7 parallel solver (a1lim 0.30) against D7 (a1lim None).
Usage: python validation/turbmom_r88_bl_march.py > validation/turbmom_r88_bl_march.log"""
import re
import sys
import time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import bl, klbl, sigma as SG
from turbmom import data as DT
import turbmom_d5_width_length as D5

STATIONS = ["1000", "1410", "2000", "2540", "3030", "3270", "3630", "3970", "4060"]
END = 4100.0
A1 = 0.30


def dns(rt):
    f = ROOT / "data" / "bl_dns" / f"vel_{rt}_dns.prof"
    txt = f.read_text()
    num = lambda key: float(re.search(key + r"\s*=\s*([\d.Ee+-]+)", txt).group(1))
    return D5.rows(f), dict(Re_theta=num(r"Re_\{\\theta\}"), cf=num("c_f"), H=num(r"H_\{12\}"), Re_tau=num(r"Re_\{\\tau\}"))


def inflow(rt, n):
    """u/U_e and k (nu = 1, U_e = 1) from the DNS profile; k cut beyond 1.3 delta99 (to the free-stream floor)."""
    a, m = dns(rt)
    ut = np.sqrt(m["cf"] / 2); eta, yp, U = a[:, 0], a[:, 1], a[:, 2]
    kk = 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2); kk[eta > 1.3] = 0.0
    y = bl.make_grid(n=n); Y = y * ut
    u = np.interp(Y, yp, U, right=U[-1]) * ut; u /= u[-1]
    k = np.interp(Y, yp, kk, right=0.0) * ut**2
    return y, u, k


def job_kl(args):
    cand, n, dxf, start, kinf = args
    t0 = time.time()
    y, u, k = inflow(start, n)
    a1 = A1 if cand == "B" else None
    tg = [dns(s)[1]["Re_theta"] for s in STATIONS]
    r = klbl.march(u, k, y, END, a1=a1, dx_frac=dxf, kinf=kinf, record=[tg[-1]])
    out = dict(Rt=r["Re_theta"], cf=r["cf"], H=r["H"], W=r["W"] / r["d99"], it=int(r["it"].max()), sec=time.time() - t0)
    p = r["profiles"][tg[-1]]
    yy, uu, kk, nt = p["y"], p["u"], p["k"], p["nut"]
    S = np.gradient(uu, yy); tw = (uu[1] - uu[0]) / (yy[1] - yy[0]); d99 = bl._delta99_interp(yy, uu)
    bound = (a1 is not None) & (nt * np.abs(S) >= 0.999 * (a1 or 0) * kk) if a1 else np.zeros(len(yy), bool)
    out["prof"] = dict(eta=yy / d99, kp=kk / tw, ratio=nt * S / np.maximum(kk, 1e-300), Sd=S * d99,
                       L=klbl.length(yy, p["W"], klbl.consts()) / d99, j0=yy[p["j0"]] / d99, bound=bound,
                       Up=uu / np.sqrt(tw), yp=yy * np.sqrt(tw))
    return args, out


def job_principle(dxf):
    t0 = time.time()
    B = [p for p in DT.load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); u0 = np.interp(y * ut, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    xs = np.arange(2000.0, 3.0e6, 2000.0)
    h, fin = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=dxf, closure="principle", record_x=list(xs),
                      stop=lambda r: r is not None and r["theta"] > END)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    th, H = [], []
    for x_, rec in sorted(fin["xrec"].items()):
        a, b = klbl.integrals(rec["y"], rec["u"], 1.0)
        th.append(a); H.append(b / a)
    return dxf, dict(Rt=Rt, cf=cf, thR=np.array(th), HR=np.array(H), sec=time.time() - t0)


def duct_rows():
    import turbmom_d4_stage1_wall as M
    M.CK = np.sqrt(2 / (M.C * M.CD)); M.LW = M.KAP / (M.C * np.sqrt(M.CK))
    prof = DT.by_name(DT.load_all())
    W = dict(channel=0.5, pipe=1 / 3)
    lines = []
    for nm, p in prof.items():
        g = p.geometry
        if g not in W or p.Re_tau < 500:
            continue
        e = {}
        for a1 in (None, A1):
            r = []
            for N in (400, 800):
                yv, U, d = M.solve(g, p.Re_tau, N, blend=2.0, width=W[g] / M.LW, eps_ratio=2.0, a1lim=a1)
                r.append(100 * (M.bulk(g, yv, U, p.Re_tau) / float(p.bulk()) - 1))
            e[a1] = r
            if a1 is not None:
                k, nut, S = d["k"], d["nut"], d["S"]
                rmax = float(np.max(nut * S / np.maximum(k, 1e-300)))
        lines.append(f"  {nm:14s} A (D7) {e[None][0]:+.3f} / {e[None][1]:+.3f}   B (a1 0.30) {e[A1][0]:+.3f} / {e[A1][1]:+.3f}"
                     f"   B - A {e[A1][1] - e[None][1]:+.4f} point   max model -uv/k {rmax:.3f}")
    return lines


if __name__ == "__main__":
    T0 = time.time()
    tgt = {s: dns(s)[1] for s in STATIONS}
    jobs = [(c, n, dxf, "0670", 1e-8) for c in ("A", "B") for n in (320, 640) for dxf in (0.02, 0.01)]
    jobs += [(c, 320, 0.01, "1000", 1e-8) for c in ("A", "B")] + [("A", 320, 0.01, "0670", 1e-6)]
    with Pool(4) as pool:
        pr = pool.map_async(job_principle, (0.02, 0.01))
        res = dict(pool.map(job_kl, jobs))
        prin = dict(pr.get())
    print("Result 88: D7 k-L rule marched in the ZPG boundary layer (Schlatter & Orlu DNS)")
    c = klbl.consts()
    print(f"constants: C {c['C']}, C_D {c['CD']}, sigma_k {c['sk']}, kappa {c['kappa']}, A {c['A']}, y+ interface {c['Y0']}, "
          f"L_eps/L {c['eps_ratio']}, k+_log {c['CK']:.4f}, L/y {c['LW']:.4f}; candidate B a1 {A1}")
    hdr = "Re_theta      " + " ".join(f"{tgt[s]['Re_theta']:7.0f}" for s in STATIONS)

    def at(o, key, rt):
        return float(np.interp(rt, o["Rt"], o[key]))

    for cand in ("A", "B"):
        print(f"\n=== candidate {cand} ===  (error % against DNS; grid n / dx_frac / inflow)")
        print(hdr)
        for qty in ("cf", "H"):
            for j in jobs:
                if j[0] != cand:
                    continue
                o = res[j]
                e = [100 * (at(o, qty, tgt[s]["Re_theta"]) / tgt[s][qty] - 1) for s in STATIONS]
                lab = f"{qty:2s} n{j[1]} dx{j[2]} in{j[3]}" + (" kinf1e-6" if j[4] != 1e-8 else "")
                print(f"{lab:31s}" + " ".join(f"{v:+7.2f}" for v in e) + f"   (iters max {o['it']}, {o['sec']:.0f} s)")
        ref = res[(cand, 640, 0.01, "0670", 1e-8)]
        conv = dict(step=0.0, grid=0.0, start=0.0, kinf=0.0)
        for s in STATIONS:
            rt = tgt[s]["Re_theta"]
            for qty in ("cf", "H"):
                v = at(ref, qty, rt)
                conv["step"] = max(conv["step"], abs(at(res[(cand, 640, 0.02, "0670", 1e-8)], qty, rt) / v - 1),
                                   abs(at(res[(cand, 320, 0.02, "0670", 1e-8)], qty, rt) / at(res[(cand, 320, 0.01, "0670", 1e-8)], qty, rt) - 1))
                conv["grid"] = max(conv["grid"], abs(at(res[(cand, 320, 0.01, "0670", 1e-8)], qty, rt) / v - 1))
                if rt >= 1400:
                    conv["start"] = max(conv["start"], abs(at(res[(cand, 320, 0.01, "1000", 1e-8)], qty, rt) /
                                                           at(res[(cand, 320, 0.01, "0670", 1e-8)], qty, rt) - 1))
                if cand == "A":
                    conv["kinf"] = max(conv["kinf"], abs(at(res[("A", 320, 0.01, "0670", 1e-6)], qty, rt) /
                                                         at(res[("A", 320, 0.01, "0670", 1e-8)], qty, rt) - 1))
        ecf = [100 * (at(ref, "cf", tgt[s]["Re_theta"]) / tgt[s]["cf"] - 1) for s in STATIONS]
        eH = [100 * (at(ref, "H", tgt[s]["Re_theta"]) / tgt[s]["H"] - 1) for s in STATIONS]
        print(f"max relative change: step {100*conv['step']:.2f}%, grid {100*conv['grid']:.2f}%, "
              f"start (Re_theta >= 1421) {100*conv['start']:.2f}%" + (f", k_inf 1e-6 {100*conv['kinf']:.2f}%" if cand == "A" else ""))
        nc = sum(abs(v) <= 3 for v in ecf); nh = sum(abs(v) <= 3 for v in eH)
        print(f"PASS COUNT (n640 dx0.01): C_f within 3% {nc}/9 (range {min(ecf):+.2f} to {max(ecf):+.2f}); "
              f"H within 3% {nh}/9 (range {min(eH):+.2f} to {max(eH):+.2f}); converged (all < 2%): "
              f"{max(conv['step'], conv['grid'], conv['start']) < 0.02}")
        print(f"W/delta99 over the march: {ref['W'][len(ref['W'])//10:].min():.3f} - {ref['W'][len(ref['W'])//10:].max():.3f}")
        pf = ref["prof"]; a, _ = dns("4060")
        eta, kd, rd = a[:, 0], 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2), -a[:, 6] / np.maximum(0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2), 1e-30)
        Sd = a[:, 12] * a[:, 1][1] / a[:, 0][1] * np.sqrt(tgt["4060"]["cf"] / 2)    # dU/dy delta99 / U_e
        print(f"profiles at Re_theta {tgt['4060']['Re_theta']:.0f} (interface y/delta99 {pf['j0']:.3f}); "
              f"bound active (B) at y/delta99 >= {pf['eta'][pf['bound']].min() if pf['bound'].any() else float('nan'):.2f} inside 1.2"
              if cand == "B" else f"profiles at Re_theta {tgt['4060']['Re_theta']:.0f} (interface y/delta99 {pf['j0']:.3f})")
        print("  y/d99   k+ rule   k+ DNS   -uv/k rule  -uv/k DNS   dU/dy d99/U_e rule  DNS   L/d99 rule")
        for e in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
            f = lambda arr: float(np.interp(e, pf["eta"], arr))
            print(f"  {e:5.2f}  {f(pf['kp']):7.2f}  {np.interp(e, eta, kd):7.2f}   {f(pf['ratio']):9.3f}  {np.interp(e, eta, rd):9.3f}"
                  f"   {f(pf['Sd']):12.3f}  {np.interp(e, eta, Sd):6.3f}   {f(pf['L']):7.3f}")
        print("  U+ at y+ 100 / 300 / 1000:  rule " + " ".join(f"{np.interp(q, pf['yp'], pf['Up']):6.2f}" for q in (100, 300, 1000))
              + "   DNS " + " ".join(f"{np.interp(q, a[:, 1], a[:, 2]):6.2f}" for q in (100, 300, 1000)))

    print("\n=== the principle (sigma.march, closure 'principle', inflow 677, n 320) ===")
    print(hdr)
    for dxf in (0.02, 0.01):
        o = prin[dxf]
        ecf = [100 * (float(np.interp(tgt[s]["Re_theta"], o["Rt"], o["cf"])) / tgt[s]["cf"] - 1) for s in STATIONS]
        eH = [100 * (float(np.interp(tgt[s]["Re_theta"], o["thR"], o["HR"])) / tgt[s]["H"] - 1) for s in STATIONS]
        print(f"{'cf dx' + str(dxf):31s}" + " ".join(f"{v:+7.2f}" for v in ecf) + f"   ({o['sec']:.0f} s)")
        print(f"{'H  dx' + str(dxf):31s}" + " ".join(f"{v:+7.2f}" for v in eH))

    print("\n=== ducts: bulk velocity error % (grid 400 / 800); A is D7, B adds nu_t <= 0.30 k/|S| ===")
    for l in duct_rows():
        print(l)
    print(f"\nrun time {time.time() - T0:.0f} s")
