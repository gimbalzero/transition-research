"""Result 96, row 6 (Couette-Poiseuille; reports/turbmom_results/R96.md): candidate K1 in cpflow (cap W per region,
eps_cap 1, const C 0.12366, C_D 0.8371), Result 92's 21 cases with Result 89's gates as coded in
validation/turbmom_r93_cp_*.py. E_ch: K1's own channel table (validation/turbmom_r96_ducts.json; primary) and the
committed D7 table (reading B). lambda: 1 (primary); for cases whose solved stress has no interior zero (one layer,
cpflow.region_length) also lambda = 1/sqrt2 (reading L; wfac; Zhang: at the angles theta with one layer only).
Grids 800 / 1600.
    python validation/turbmom_r96_cp.py -> .log (+ .json)"""
from multiprocessing import Pool
import numpy as np
import turbmom_r96_common as M
import turbmom_r89_common as R89
from turbmom import cpflow as CP

K1 = M.K1
solved = R89.solved


def cp(**kw):
    return CP.solve(eps_cap=1.0, const=K1, cap="W", **kw)


def layers(o):
    return len(CP.region_length(o["T1"], o["G"])[1])


# ---------------- KKH ----------------
KKH = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556, 1.471), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813, 1.659),
       "CP3": (3000, 1.33e-3, 154, 17.7, 1.974, 1.974)}


def kkh(a):
    nm, wf = a
    Re, al, Rf, Rm, y0, ym = KKH[nm]
    Vd, rd = Re / Rf, -(Rm / Rf) ** 2
    res = []
    for n in M.GRIDS:
        o = cp(Re=Re, mode="G", U0=0.0, U2=1.0, G=al, n=n, ret=Rf, wfac=wf)
        T1, T2 = o["T1"][0], o["T2"][0]
        res.append((1 / np.sqrt(T1), T2 / T1, o["ssp"], o))
    (V8, r8, z8, o8), (V, r, z, o) = res
    cv = M.conv(V, V8) and (abs(r8 - r) <= 0.02 * max(abs(r), 0.1)) and abs(z - z8) < 0.02 and solved(o) and solved(o8)
    eV = 100 * (V / Vd - 1); er = 100 * (r / rd - 1)
    pr = (abs(er) <= 5) if abs(rd) >= 0.1 else (abs(r - rd) <= 0.005)
    pz, pm = abs(z - y0) <= 0.05, abs(z - ym) <= 0.05
    gates = lambda e: abs(eV - e) <= 2 and pr and pz and pm and cv
    e1, e2 = M.E_ch(Rf), M.E_ch(Rf, "D7")
    line = (f"V DNS {Vd:.3f} model {V8:.3f}/{V:.3f} err {eV:+.2f}% (E_ch {e1:+.2f}, diff {eV-e1:+.2f}; B diff {eV-e2:+.2f}) | "
            f"ratio DNS {rd:+.4f} model {r8:+.4f}/{r:+.4f} err {er:+.1f}% {'ok' if pr else 'FAIL'} | zero-stress DNS {y0} model {z:.3f} "
            f"{'ok' if pz else 'FAIL'} | U max DNS {ym} {'ok' if pm else 'FAIL'} | caps {R89.fcap(o['caps'][0])} {R89.fcap(o['caps'][1])} | conv {cv}")
    return a, dict(ok=gates(e1), okB=gates(e2), layers=layers(o), line=line)


# ---------------- Coleman, Cheng (zero skin friction at wall 2) ----------------
COL = {3000: 0.0044, 6000: float(np.mean([0.0037836, 0.0038240 + (0.0039440 - 0.0038240) * 3.4e-3 / (3.4e-3 + 1.5e-3)])),
       12000: 0.0034514 + (0.0034514 - 0.0032894) * 1.6e-3 / (6.5e-3 - 1.6e-3)}
CH = [(4000, 304, 36.0), (6000, 433, 36.7), (1e4, 685, 37.0), (2e4, 1256, 37.7)]


def zsf(re_tau, n, wf):
    o = cp(Re=re_tau, mode="tau", T1=1.0, G=0.5, U0=0.0, n=n, ret=re_tau, wfac=wf)
    dU = o["U"][-1, 0]
    return dU / 2, o["Ub"][0] - dU / 2, o


def coleman(a):
    Re, wf = a
    P = COL[Re]
    Vd = 1 / np.sqrt(2 * P); Rtd = Re * np.sqrt(2 * P)
    res = []
    for n in M.GRIDS:
        Rt = R89.zsf_root(lambda x: x * zsf(x, n, wf)[0] - Re, Re / 30, Re / 6)
        Uw, Ub, o = zsf(Rt, n, wf)
        res.append((Uw, Rt, o))
    (V8, Rt8, o8), (V, Rt, o) = res
    cv = M.conv(V, V8) and solved(o) and solved(o8)
    eV = 100 * (V / Vd - 1); e1, e2 = M.E_ch(Rtd), M.E_ch(Rtd, "D7")
    line = (f"V DNS {Vd:.3f} model {V8:.3f}/{V:.3f} err {eV:+.2f}% (E_ch {e1:+.2f}, diff {eV-e1:+.2f}; B diff {eV-e2:+.2f}) | "
            f"Re_tau DNS {Rtd:.1f} model {Rt:.1f} | conv {cv}")
    return a, dict(ok=abs(eV - e1) <= 2 and cv, okB=abs(eV - e2) <= 2 and cv, layers=layers(o), line=line)


def cheng(a):
    i, wf = a
    Re, Rtd, thd = CH[i]
    V1d, V2d = Re / Rtd, np.tan(np.radians(thd))
    res = []
    for n in M.GRIDS:
        Rt = R89.zsf_root(lambda x: x * np.hypot(*zsf(x, n, wf)[:2]) - Re, Re / 30, Re / 6)
        Uc, Ub, o = zsf(Rt, n, wf)
        res.append((Re / Rt, Ub / Uc, o))
    (a8, b8, o8), (V1, V2, o) = res
    cv = M.conv(V1, a8) and M.conv(V2, b8) and solved(o) and solved(o8)
    e1v, e2v = 100 * (V1 / V1d - 1), 100 * (V2 / V2d - 1)
    c1, c2 = M.E_ch(Rtd), M.E_ch(Rtd, "D7")
    line = (f"V1 DNS {V1d:.3f} model {a8:.3f}/{V1:.3f} err {e1v:+.2f}% (E_ch {c1:+.2f}, diff {e1v-c1:+.2f}; B diff {e1v-c2:+.2f}) | "
            f"theta_c DNS {thd} model {np.degrees(np.arctan(V2)):.2f} | V2 err {e2v:+.2f}% | conv {cv}")
    return a, dict(ok=abs(e1v - c1) <= 2 and abs(e2v) <= 2 and cv, okB=abs(e1v - c2) <= 2 and abs(e2v) <= 2 and cv,
                   layers=layers(o), line=line)


# ---------------- Corenflos ----------------
HC, NU = 0.0297, 1.5e-5
COR = [("pure_poiseuille", 5100, 0, 0.162, 0.162, -1), ("poiseuille_type", 5080, 3960, 0.083, 0.145, -1),
       ("intermediate_type", 5020, 5940, 0.036, 0.141, 0), ("couette_type", 4800, 9900, 0.116, 0.116, +1)]


def corenflos(a):
    i, wf = a
    nm, Rq, Rw, um, uf, sg = COR[i]
    Uq = Rq * NU / HC; Vf, Vm = Uq / uf, Uq / um; rd = (um / uf) ** 2 * (sg if sg else 1)
    Rtf = uf * HC / 2 / NU
    res = []
    for n in M.GRIDS:
        o = cp(Re=Rq / 2, mode="bulk", U0=Rw / Rq, U2=0.0, Ub=1.0, n=n, ret=0.1 * Rq / 2, wfac=wf)
        T1, T2 = o["T1"][0], o["T2"][0]
        res.append((1 / np.sqrt(abs(T2)), 1 / np.sqrt(abs(T1)), T1 / T2, o))
    (f8, m8, r8, o8), (fV, mV, r, o) = res
    cv = M.conv(fV, f8) and M.conv(mV, m8) and abs(r - r8) <= 0.02 * max(abs(r), 0.1) and solved(o) and solved(o8)
    rc = r if sg else abs(r)
    ef, em = 100 * (fV / Vf - 1), 100 * (mV / Vm - 1); er = 100 * (rc / rd - 1)
    e1, e2 = M.E_ch(Rtf), M.E_ch(Rtf, "D7")
    pr = (abs(er) <= 5) if abs(rd) >= 0.1 else abs(rc - rd) <= 0.005
    extra, pz = "", True
    if nm == "poiseuille_type":
        z = o["ssp"] / 2
        pz = abs(z - 0.25) <= 0.025
        extra = f" | U max y/h DNS 0.25 model {z:.3f} {'ok' if pz else 'FAIL'}"
    line = (f"Vf exp {Vf:.2f} model {f8:.2f}/{fV:.2f} err {ef:+.2f}% (E_ch {e1:+.2f}, diff {ef-e1:+.2f}; B diff {ef-e2:+.2f}) | "
            f"Vm exp {Vm:.2f} model {mV:.2f} err {em:+.1f}% | ratio exp {rd:+.4f} model {r8:+.4f}/{r:+.4f} err {er:+.1f}% {'ok' if pr else 'FAIL'} | "
            f"split s {o['ssp']:.3f} caps {R89.fcap(o['caps'][0])} {R89.fcap(o['caps'][1])} | conv {cv}{extra}")
    return a, dict(ok=abs(ef - e1) <= 2 and pr and pz and cv, okB=abs(ef - e2) <= 2 and pr and pz and cv, layers=layers(o), line=line)


# ---------------- Zhang (skewed) ----------------
ZT = np.loadtxt(M.ROOT / "data/couette_poiseuille_zhang2024/zhang2024_fig2b.dat")
RZ = 6000.0


def zhang(a):
    i, wf = a
    phi_d, Dt, Db = ZT[i]
    phi = np.radians(phi_d)
    g = []; nl = []
    for n in M.GRIDS:
        rr = []
        for th_d in range(0, 91, 15):
            th = np.radians(th_d)
            kw = dict(Re=RZ, mode="bulk", U0=[np.cos(th), 0.0], U2=[-np.cos(th), 0.0],
                      Ub=[np.sin(th) * np.cos(phi), np.sin(th) * np.sin(phi)], n=n, ret=450)
            o = cp(**kw)
            nl.append(layers(o))
            if wf != 1.0 and nl[-1] < 2:          # reading L: lambda 1/sqrt2 only at the angles with one layer
                o = cp(wfac=wf, **kw)
            rr.append((th_d, np.sqrt(o["tw1"]) * RZ, np.sqrt(o["tw2"]) * RZ, solved(o)))
        g.append(rr)
    g8, g16 = g
    t8, b8 = max(r[1] for r in g8), max(r[2] for r in g8)
    t16, b16 = max(r[1] for r in g16), max(r[2] for r in g16)
    cv = M.conv(t8, t16) and M.conv(b8, b16) and all(r[3] for r in g8 + g16)
    et, eb = 100 * (Dt / t16 - 1), 100 * (Db / b16 - 1)
    c1t, c1b, c2t, c2b = M.E_ch(Dt), M.E_ch(Db), M.E_ch(Dt, "D7"), M.E_ch(Db, "D7")
    it = max(g16, key=lambda r: r[1])[0]; ib = max(g16, key=lambda r: r[2])[0]
    line = (f"t: DNS {Dt:.1f} model {t8:.1f}/{t16:.1f} V err {et:+.2f}% (E_ch {c1t:+.2f}, diff {et-c1t:+.2f}; B diff {et-c2t:+.2f}) | "
            f"b: DNS {Db:.1f} model {b8:.1f}/{b16:.1f} V err {eb:+.2f}% (E_ch {c1b:+.2f}, diff {eb-c1b:+.2f}; B diff {eb-c2b:+.2f}) | "
            f"theta of max t {it} b {ib} | conv {cv} | layers per theta (grid 1600) {nl[7:]}")
    return a, dict(ok=abs(et - c1t) <= 2 and abs(eb - c1b) <= 2 and cv, okB=abs(et - c2t) <= 2 and abs(eb - c2b) <= 2 and cv,
                   layers=min(nl[7:]), line=line)


FAM = [("kkh", kkh, list(KKH)), ("coleman", coleman, list(COL)), ("cheng", cheng, list(range(len(CH)))),
       ("corenflos", corenflos, list(range(len(COR)))), ("zhang", zhang, list(range(len(ZT))))]
LABEL = {"cheng": lambda i: f"Re {CH[i][0]:.0f}", "corenflos": lambda i: COR[i][0], "zhang": lambda i: f"phi {ZT[i][0]:.0f}"}


def run(a):
    fam, key, wf = a
    f = dict((nm, fn) for nm, fn, _ in FAM)[fam]
    return a, f((key, wf))[1]


if __name__ == "__main__":
    log = M.Log(__file__)
    jobs = [(fam, key, 1.0) for fam, _, keys in FAM for key in keys]
    with Pool(4) as pool:
        R = dict(pool.map(run, jobs))
        jobsL = [(fam, key, M.LAM_EDGE) for (fam, key, _), r in R.items() if r["layers"] < 2]
        RL = dict(pool.map(run, jobsL))
    log(f"RESULT 96, Couette-Poiseuille: K1 (C {M.C1:.5f}, C_D {M.CD1}), cpflow cap W, eps_cap 1; grids 800/1600; "
        "R89 gates; E_ch own (primary) / D7 table (B)")
    out = {}
    tot = dict(p=0, B=0, L=0)
    for fam, _, keys in FAM:
        log(f"\n{fam}:")
        cnt = dict(p=0, B=0, L=0)
        for key in keys:
            r = R[(fam, key, 1.0)]
            lab = LABEL.get(fam, str)(key)
            rl = RL.get((fam, key, M.LAM_EDGE))
            okL = rl["ok"] if rl else r["ok"]
            cnt["p"] += r["ok"]; cnt["B"] += r["okB"]; cnt["L"] += okL
            out[f"{fam} {lab}"] = dict(ok=bool(r["ok"]), okB=bool(r["okB"]), okL=bool(okL), layers=int(r["layers"]))
            log(f"  {lab:17s} lambda 1   | {r['line']} | layers {r['layers']} | {'PASS' if r['ok'] else 'FAIL'} (B {'PASS' if r['okB'] else 'FAIL'})")
            if rl:
                log(f"  {lab:17s} lambda 0.707 | {rl['line']} | {'PASS' if rl['ok'] else 'FAIL'} (B {'PASS' if rl['okB'] else 'FAIL'})")
        log(f"  {fam}: inside the gates {cnt['p']}/{len(keys)} (primary), {cnt['B']}/{len(keys)} (E_ch D7 table), "
            f"{cnt['L']}/{len(keys)} (lambda 1/sqrt2 on one-layer cases, own E_ch)")
        for k in tot:
            tot[k] += cnt[k]
    log(f"\nTOTAL inside the gates: {tot['p']}/21 (primary: lambda 1, own E_ch); {tot['B']}/21 (E_ch D7 table); "
        f"{tot['L']}/21 (lambda 1/sqrt2 where one layer)")
    M.save_json(__file__, out)
    log.save()
