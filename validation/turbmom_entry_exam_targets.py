"""Standing entry exam for new turbmom foundations: measured targets (data readings only, no model).

Infrastructure script (no law is tested, no solver is run). It reads committed DNS tables and prints the
measured targets that a new foundation must reproduce on paper or by a cheap script before it gets a session
(reports/turbmom_ops/entry_exam.md). Every number below is a reading of DNS data, never a model result, and
never evidence for a law.

Notation (all flows): u = streamwise, v = the direction of the mean gradient (wall-normal / cross-stream),
w = the third direction; uu, vv, ww normal stresses; tau = -uv; k = (uu + vv + ww)/2; N = uu - vv;
S = dU/dy; P = tau S; eps = TKE dissipation (positive). delta = channel half-height, Couette half-gap h,
pipe radius R, boundary-layer delta99.

E1  Couette over channel at matched local state. Point pairs (channel point i, Couette point j) with
    |(Sk/eps)_ch / (Sk/eps)_cou - 1| < 0.05 and |(P/eps)_ch - (P/eps)_cou| < 0.05, both points in
    y+ >= 30, 0.1 <= y/delta <= 0.95. Channel: Lee-Moser 1000, 5200. Couette: Lee-Moser 500 (20pi and 100pi
    boxes), Hoyas-Oberlack 2000 (eps from the 2024 component budgets, lower half). Reported: ratio Couette/channel
    of N/k, vv/k and (identity check) -uv/k; median and [min, max] over pairs per combination, then the median and
    [min, max] of the six combination medians.
E2  Log-layer band L: y+ >= 30 and 0.1 <= y/delta <= 0.3. Per case the median over band points of -uv/k,
    vv/(-uv), N/(-uv) and P/eps; per flow the median of case medians and [min, max] across cases.
    Stress ratios use every committed DNS stress profile; P/eps only cases with a published DNS dissipation.
E3  Free and homogeneous shear: Rogers-Moser 1994 mixing layer at the centreline (|xi| <= 1, xi = y/delta_m)
    and Rogers-Moin 1987 homogeneous shear (AGARD HOM23) at St >= 8.
Resolution check: every quantity recomputed on every second source point (profiles and budgets thinned
together); the relative change of each median is printed. Thinning tests sampling/interpolation sensitivity
only; it cannot establish DNS convergence.

Run: .venv/bin/python validation/turbmom_entry_exam_targets.py > validation/turbmom_entry_exam_targets.log
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
D = ROOT / "data"
OUT_JSON = HERE / "turbmom_entry_exam_targets.json"

BAND_L = (0.1, 0.3)       # E2 band in y/delta (plus y+ >= 30)
BAND_E1 = (0.1, 0.95)     # E1 region in y/delta (plus y+ >= 30)
YPLUS_MIN = 30.0
MATCH_SK = 0.05           # relative tolerance on Sk/eps
MATCH_PE = 0.05           # absolute tolerance on P/eps
ST_MIN = 8.0              # homogeneous shear: "large St"
XI_MAX = 1.0              # mixing layer: centreline region |xi| <= 1
HIGH_RE = 900.0           # high-Re subset of E2: Re_tau >= 900


def ld(path, **kw):
    return np.loadtxt(path, comments=kw.pop("comments", "%"), **kw)


def case(name, flow, eta, yp, uu, vv, ww, tau, shear, eps=None, eps_src=None):
    return dict(name=name, flow=flow, eta=np.asarray(eta), yp=np.asarray(yp), uu=np.asarray(uu), vv=np.asarray(vv),
                ww=np.asarray(ww), tau=np.abs(np.asarray(tau)), S=np.asarray(shear),
                eps=None if eps is None else np.asarray(eps), eps_src=eps_src,
                retau=float(np.median(np.asarray(yp)[np.asarray(eta) > 0.05] / np.asarray(eta)[np.asarray(eta) > 0.05])))


def on_grid(eta, eta_b, eps_b):
    if eta_b[0] > 0.1 or eta_b[-1] < 0.95 * min(1.0, eta[-1]):
        raise ValueError("budget grid does not cover the region")
    return np.interp(eta, eta_b, eps_b)


# ---------------------------------------------------------------- loaders (stride = every n-th source point)
def lm_channel(st):
    out = []
    for re_ in (1000, 5200):
        pre = D / "wall_budget_dns/channel_lee_moser" / f"LM_Channel_{re_}_"
        m, f, b = (ld(str(pre) + s)[::st] for s in ("mean_prof.dat", "vel_fluc_prof.dat", "RSTE_k_prof.dat"))
        assert np.array_equal(m[:, :2], f[:, :2]) and np.array_equal(m[:, :2], b[:, :2])
        out.append(case(f"Lee-Moser channel {re_}", "channel", f[:, 0], f[:, 1], f[:, 2], f[:, 3], f[:, 4], f[:, 5],
                        m[:, 3], b[:, 7], "DNS k budget"))
    return out


def hj_channel(st):
    out = []
    for re_ in (550, 950, 2000):
        p = ld(D / f"channel_dns/hoyas_jimenez_Re{re_}.prof")[::st]
        b = ld(D / f"channel_dns/hoyas_jimenez_Re{re_}.bal.kbal")[::st]
        out.append(case(f"Hoyas-Jimenez channel {re_}", "channel", p[:, 0], p[:, 1], p[:, 3] ** 2, p[:, 4] ** 2,
                        p[:, 5] ** 2, p[:, 10], p[:, 6], on_grid(p[:, 0], b[:, 0], np.abs(b[:, 2])), "DNS k budget"))
    p = ld(D / "channel_dns/lozano_jimenez_Re4200.prof")[::st]
    out.append(case("Lozano-Jimenez channel 4200", "channel", p[:, 0], p[:, 1], p[:, 3] ** 2, p[:, 4] ** 2,
                    p[:, 5] ** 2, p[:, 10], p[:, 6]))
    return out


def lm_couette(st):
    out = []
    for box in ("020PI", "100PI"):
        pre = D / "couette_dns_lee_moser2018" / f"LM_Couette_R0500_{box}_"
        m, f, b = (ld(str(pre) + s)[::st] for s in ("mean_prof.txt", "vel_fluc_prof.txt", "RSTE_k_prof.txt"))
        assert np.array_equal(m[:, :2], f[:, :2]) and np.array_equal(m[:, :2], b[:, :2])
        out.append(case(f"Lee-Moser Couette 500 {box.lower()}", "Couette", f[:, 0], f[:, 1], f[:, 2], f[:, 3], f[:, 4],
                        f[:, 5], m[:, 3], b[:, 7], "DNS k budget"))
    return out


def ho_couette(st):
    out = []
    m = ld(D / "couette_dns/Cou1000.16pi.avg.txt")
    m = m[m[:, 0] <= 1.0 + 1e-9][::st]
    out.append(case("Hoyas-Oberlack Couette 1000", "Couette", m[:, 0], m[:, 1], m[:, 3] ** 2, m[:, 4] ** 2,
                    m[:, 5] ** 2, m[:, 6], m[:, 7]))
    m = ld(D / "couette_dns/Cou2000.16pi.avg.txt")
    m = m[m[:, 0] <= 1.0 + 1e-9][::st]
    comp = [ld(D / f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt") for c in ("uu", "vv", "ww")]
    assert all(np.allclose(comp[0][:, 0], c[:, 0], rtol=0, atol=1e-6) for c in comp)
    lo = comp[0][:, 0] <= 1.0 + 1e-9
    eta_b = comp[0][lo, 0][::st]
    eps_b = (-0.5 * sum(c[:, 2] for c in comp))[lo][::st]   # y/h only: the uu file's y+ column is wrong (audit)
    out.append(case("Hoyas-Oberlack Couette 2000", "Couette", m[:, 0], m[:, 1], m[:, 3] ** 2, m[:, 4] ** 2,
                    m[:, 5] ** 2, m[:, 6], m[:, 7], on_grid(m[:, 0], eta_b, eps_b), "DNS component budgets (+-5%)"))
    return out


def pirozzoli_couette(st):
    out = []
    for re_ in (171, 260, 507, 986):
        p = ld(D / f"couette_dns/coue{re_}.dat", comments=None, skiprows=18)[::st]
        out.append(case(f"Pirozzoli Couette {re_}", "Couette", p[:, 0], p[:, 1], p[:, 3] ** 2, p[:, 4] ** 2,
                        p[:, 5] ** 2, p[:, 6], np.gradient(p[:, 2], p[:, 1])))
    return out


def elkhoury_pipe(st):
    out = []
    for re_ in (180, 360, 550, 1000):
        a = ld(D / f"wall_budget_dns/pipe_el_khoury/pipe_{re_}.dat", comments="#")[::st]
        out.append(case(f"El Khoury pipe {re_}", "pipe", a[:, 0], a[:, 1], a[:, 4] ** 2, a[:, 2] ** 2, a[:, 3] ** 2,
                        a[:, 5], -a[:, 6], -0.5 * (a[:, 7] + a[:, 8] + a[:, 9]), "DNS component budgets"))
    return out


def pirozzoli_pipe(st):
    out = []
    for lab, retau in ((180, 180.3), (500, 495.3), (1140, 1136.6), (2000, 1976.0), (3000, 3028.1), (6000, 6019.4)):
        q = ld(D / f"wall_budget_dns/pipe_pirozzoli2021/Pipe_profiles_Retau{lab}.dat")[::st]
        yp = q[:, 0]
        out.append(case(f"Pirozzoli pipe {lab}", "pipe", yp / retau, yp, q[:, 3], q[:, 4], q[:, 5], q[:, 6],
                        np.gradient(q[:, 1], yp)))
    return out


def sillero_zpg(st):
    out = []
    for re_ in (4000, 6500):
        pre = D / "wall_budget_dns/zpg_sillero" / f"Re_theta.{re_}"
        p = ld(str(pre) + ".prof")[::st]
        comp = [ld(str(pre) + f".bal.{c}") for c in ("uu", "vv", "ww")]
        assert all(np.array_equal(comp[0][:, :2], c[:, :2]) for c in comp)
        eps_b = (-0.5 * sum(c[:, 6] for c in comp))[::st]
        out.append(case(f"Sillero ZPG Re_theta {re_}", "ZPG BL", p[:, 0], p[:, 1], p[:, 2] ** 2, p[:, 3] ** 2,
                        p[:, 4] ** 2, p[:, 5], p[:, 17], on_grid(p[:, 0], comp[0][::st, 0], eps_b),
                        "DNS component budgets (own averaging window)"))
    return out


def schlatter_zpg(st):
    out = []
    for bp in sorted((D / "wall_budget_dns/zpg").glob("bud_*_dns_k.prof")):
        lab = bp.name.split("_")[1]
        p = ld(D / f"bl_dns/vel_{lab}_dns.prof")
        table = bp.read_text().split("Wall-normal profiles:", 1)[1].strip().split("\n", 1)[1]
        b = np.loadtxt(table.splitlines())
        assert np.allclose(p[:, :2], b[:, :2], rtol=2e-6, atol=1e-7)
        p, b = p[::st], b[::st]
        out.append(case(f"Schlatter-Orlu ZPG Re_theta {int(lab)}", "ZPG BL", p[:, 0], p[:, 1], p[:, 3] ** 2,
                        p[:, 4] ** 2, p[:, 5] ** 2, p[:, 6], p[:, 12], -b[:, 4], "DNS k budget"))
    return out


def wall_cases(st):
    return (lm_channel(st) + hj_channel(st) + lm_couette(st) + ho_couette(st) + pirozzoli_couette(st)
            + elkhoury_pipe(st) + pirozzoli_pipe(st) + sillero_zpg(st) + schlatter_zpg(st))


# ---------------------------------------------------------------- reductions
def mask(c, lo, hi):
    return (c["yp"] >= YPLUS_MIN) & (c["eta"] >= lo) & (c["eta"] <= hi) & (c["tau"] > 0)


def point_state(c, lo, hi):
    m = mask(c, lo, hi)
    k = 0.5 * (c["uu"] + c["vv"] + c["ww"])[m]
    n = (c["uu"] - c["vv"])[m]
    st = dict(eta=c["eta"][m], k=k, tau=c["tau"][m], vv=c["vv"][m], N=n)
    if c["eps"] is not None:
        eps = c["eps"][m]
        if np.any(eps <= 0):
            raise ValueError(f"non-positive dissipation in region for {c['name']}")
        st["sk"] = c["S"][m] * k / eps
        st["pe"] = c["tau"][m] * c["S"][m] / eps
    return st


RATIOS = ("-uv/k", "vv/(-uv)", "N/(-uv)", "P/eps")


def ratios(s):
    r = {"-uv/k": s["tau"] / s["k"], "vv/(-uv)": s["vv"] / s["tau"], "N/(-uv)": s["N"] / s["tau"]}
    if "pe" in s:
        r["P/eps"] = s["pe"]
    return r


def e1(st):
    ch = [c for c in lm_channel(st)]
    co = [c for c in lm_couette(st) + ho_couette(st) if c["eps"] is not None]
    rows = []
    for a in ch:
        A = point_state(a, *BAND_E1)
        for b in co:
            B = point_state(b, *BAND_E1)
            ii, jj = np.nonzero((np.abs(A["sk"][:, None] / B["sk"][None, :] - 1) < MATCH_SK)
                                & (np.abs(A["pe"][:, None] - B["pe"][None, :]) < MATCH_PE))
            if len(ii) == 0:
                rows.append(dict(channel=a["name"], couette=b["name"], n=0))
                continue
            rN = (B["N"][jj] / B["k"][jj]) / (A["N"][ii] / A["k"][ii])
            rV = (B["vv"][jj] / B["k"][jj]) / (A["vv"][ii] / A["k"][ii])
            rS = (B["tau"][jj] / B["k"][jj]) / (A["tau"][ii] / A["k"][ii])
            rows.append(dict(channel=a["name"], couette=b["name"], n=int(len(ii)),
                             eta_ch=(float(A["eta"][ii].min()), float(A["eta"][ii].max())),
                             eta_cou=(float(B["eta"][jj].min()), float(B["eta"][jj].max())),
                             sk=(float(A["sk"][ii].min()), float(A["sk"][ii].max())),
                             pe=(float(A["pe"][ii].min()), float(A["pe"][ii].max())),
                             Nk_ch=float(np.median(A["N"][ii] / A["k"][ii])), Nk_cou=float(np.median(B["N"][jj] / B["k"][jj])),
                             vk_ch=float(np.median(A["vv"][ii] / A["k"][ii])), vk_cou=float(np.median(B["vv"][jj] / B["k"][jj])),
                             rN=mmm(rN), rV=mmm(rV), rS=mmm(rS)))
    return rows


def mmm(x):
    x = np.asarray(x, float)
    return (float(np.median(x)), float(x.min()), float(x.max()))


def e2(st):
    res = []
    for c in wall_cases(st):
        s = point_state(c, *BAND_L)
        if len(s["k"]) < 3:
            res.append(dict(name=c["name"], flow=c["flow"], retau=c["retau"], npts=int(len(s["k"])), vals={}))
            continue
        r = ratios(s)
        res.append(dict(name=c["name"], flow=c["flow"], retau=c["retau"], npts=int(len(s["k"])),
                        eps_src=c["eps_src"], vals={q: float(np.median(v)) for q, v in r.items()}))
    return res


def mixing_layer(st):
    rows = {}
    for line in (D / "mixing_layer_rogers_moser1994/fig14_normal_stresses.csv").read_text().splitlines()[2:]:
        comp, cs, xi, val = line.split(",")
        rows.setdefault(cs, {}).setdefault(comp, []).append((float(xi), float(val)))
    grid = np.arange(-XI_MAX, XI_MAX + 1e-9, 0.25)
    out = {}
    for cs in ("TBL", "FTBL", "GTBL", "BM"):
        comps = {}
        for comp in ("u2", "v2", "w2"):
            a = np.array(sorted(rows[cs][comp]))[::st]
            comps[comp] = np.interp(grid, a[:, 0], a[:, 1])
        k = 0.5 * (comps["u2"] + comps["v2"] + comps["w2"])
        out[cs] = {"N/k": float(np.median((comps["u2"] - comps["v2"]) / k)), "vv/k": float(np.median(comps["v2"] / k)),
                   "uu/k": float(np.median(comps["u2"] / k)), "ww/k": float(np.median(comps["w2"] / k))}
    return out


def homogeneous_shear(st):
    out = {}
    for run in ("x", "u", "w"):
        path = D / f"homogeneous_shear_rogers_moin1987/hom23{run}U.dat"
        lines = path.read_text().splitlines()
        shear = float(lines[1].split("SHEAR =")[1].split()[0])
        a = np.array([[float(x) for x in ln.split()] for ln in lines[4:] if ln.strip()])
        a = a[a[:, 0] >= ST_MIN][::st]
        St, uu, vv, ww, uv, eps = a.T
        k = 0.5 * (uu + vv + ww); tau = -uv
        out[f"C128{run.upper()}"] = dict(St=(float(St.min()), float(St.max())), npts=int(len(St)), shear=shear,
                                         vals={"-uv/k": float(np.median(tau / k)), "vv/(-uv)": float(np.median(vv / tau)),
                                               "N/(-uv)": float(np.median((uu - vv) / tau)),
                                               "P/eps": float(np.median(tau * shear / eps)),
                                               "Sk/eps": float(np.median(shear * k / eps)),
                                               "N/k": float(np.median((uu - vv) / k)), "vv/k": float(np.median(vv / k))})
    return out


# ---------------------------------------------------------------- report
def rel(a, b):
    return abs(a / b - 1) if b != 0 else float("inf")


def flow_summary(res, q, flows, retau_min=0.0):
    out = {}
    for fl in flows:
        v = [r["vals"][q] for r in res if r["flow"] == fl and q in r["vals"] and r["retau"] >= retau_min]
        out[fl] = mmm(v) + (len(v),) if v else None
    return out


def main():
    print("Data readings only: no model, no law, no solver. Screen targets for ideas; never evidence for a law.")
    print(f"Regions: y+ >= {YPLUS_MIN:g}; E1 {BAND_E1[0]} <= y/delta <= {BAND_E1[1]}; E2 band L {BAND_L[0]} <= y/delta <= {BAND_L[1]}")
    J = {"notes": [], "E1": {}, "E2": {}, "E3": {}}
    flows = ("channel", "Couette", "pipe", "ZPG BL")

    # ---- E1
    E1 = {st: e1(st) for st in (1, 2)}
    print("\n=== E1: Couette / channel at matched local state ===")
    print(f"pairs: |Sk/eps ratio - 1| < {MATCH_SK}, |d P/eps| < {MATCH_PE}; ratio = Couette value / channel value")
    for r, r2 in zip(E1[1], E1[2]):
        if r["n"] == 0:
            print(f"  {r['channel']:<24s} x {r['couette']:<30s} n=0 (no matched pairs)")
            continue
        print(f"  {r['channel']:<24s} x {r['couette']:<30s} n={r['n']:4d}  y/d ch {r['eta_ch'][0]:.2f}-{r['eta_ch'][1]:.2f}"
              f" cou {r['eta_cou'][0]:.2f}-{r['eta_cou'][1]:.2f}  Sk/eps {r['sk'][0]:.2f}-{r['sk'][1]:.2f}  P/eps {r['pe'][0]:.2f}-{r['pe'][1]:.2f}")
        print(f"      N/k  ch {r['Nk_ch']:.3f} cou {r['Nk_cou']:.3f}  ratio {r['rN'][0]:.3f} [{r['rN'][1]:.3f}, {r['rN'][2]:.3f}]"
              f"   (every 2nd point: {r2['rN'][0]:.3f}, n={r2['n']}, change {100 * rel(r2['rN'][0], r['rN'][0]):.1f}%)")
        print(f"      vv/k ch {r['vk_ch']:.3f} cou {r['vk_cou']:.3f}  ratio {r['rV'][0]:.3f} [{r['rV'][1]:.3f}, {r['rV'][2]:.3f}]"
              f"   (every 2nd point: {r2['rV'][0]:.3f}, change {100 * rel(r2['rV'][0], r['rV'][0]):.1f}%)")
        print(f"      -uv/k ratio {r['rS'][0]:.3f} [{r['rS'][1]:.3f}, {r['rS'][2]:.3f}]  (identity: matched Sk/eps and P/eps fix -uv/k)")
    for st in (1, 2):
        ok = [r for r in E1[st] if r["n"] > 0]
        J["E1"][f"stride{st}"] = {"combinations": E1[st]}
        for key, lab in (("rN", "N/k"), ("rV", "vv/k"), ("rS", "-uv/k")):
            s = mmm([r[key][0] for r in ok])
            J["E1"][f"stride{st}"][lab] = s
            if st == 1:
                s2 = mmm([r[key][0] for r in E1[2] if r["n"] > 0])
                print(f"  E1 TARGET {lab:6s} Couette/channel: median of {len(ok)} combination medians {s[0]:.3f}"
                      f" [{s[1]:.3f}, {s[2]:.3f}]; every 2nd point {s2[0]:.3f} (change {100 * rel(s2[0], s[0]):.1f}%)")

    # ---- E2
    R = {st: e2(st) for st in (1, 2)}
    print(f"\n=== E2: band L, y+ >= {YPLUS_MIN:g} and {BAND_L[0]} <= y/delta <= {BAND_L[1]}; per-case medians ===")
    print(f"  {'case':<34s} {'Re_tau':>7s} {'npts':>4s} " + " ".join(f"{q:>9s}" for q in RATIOS) + "  max change (every 2nd point)")
    for r, r2 in zip(R[1], R[2]):
        if not r["vals"]:
            print(f"  {r['name']:<34s} {r['retau']:7.0f} {r['npts']:4d}  (fewer than 3 points in band; skipped)")
            continue
        ch = max(rel(r2["vals"][q], r["vals"][q]) for q in r["vals"]) if r2["vals"] else float("nan")
        print(f"  {r['name']:<34s} {r['retau']:7.0f} {r['npts']:4d} "
              + " ".join(f"{r['vals'][q]:9.3f}" if q in r["vals"] else f"{'--':>9s}" for q in RATIOS) + f"  {100 * ch:.1f}%")
    J["E2"]["cases"] = R[1]
    J["E2"]["cases_stride2"] = R[2]
    for lab, rmin in (("all cases", 0.0), (f"Re_tau >= {HIGH_RE:g}", HIGH_RE)):
        print(f"\n  E2 TARGETS ({lab}): flow median of case medians [min, max] (n cases); every 2nd point median")
        J["E2"][lab] = {}
        for q in RATIOS:
            s1, s2 = flow_summary(R[1], q, flows, rmin), flow_summary(R[2], q, flows, rmin)
            J["E2"][lab][q] = s1
            cells = []
            for fl in flows:
                if s1[fl] is None:
                    cells.append(f"{fl}: --")
                else:
                    cells.append(f"{fl}: {s1[fl][0]:.3f} [{s1[fl][1]:.3f}, {s1[fl][2]:.3f}] ({s1[fl][3]}; {s2[fl][0]:.3f})")
            print(f"    {q:9s} " + " | ".join(cells))

    # ---- E3
    print("\n=== E3: free and homogeneous shear ===")
    ML = {st: mixing_layer(st) for st in (1, 2)}
    print(f"Mixing layer, Rogers & Moser 1994 fig. 14 (digitised by eye, +-0.0007; xi origin +-0.3), |xi| <= {XI_MAX:g}:")
    for cs in ML[1]:
        a, b = ML[1][cs], ML[2][cs]
        tag = {"TBL": "DNS", "FTBL": "DNS", "GTBL": "DNS, not self-similar (flag)", "BM": "experiment, Bell & Mehta 1990"}[cs]
        print(f"  {cs:5s} ({tag}): N/k {a['N/k']:.3f}  vv/k {a['vv/k']:.3f}  uu/k {a['uu/k']:.3f}  ww/k {a['ww/k']:.3f}"
              f"   every 2nd point N/k {b['N/k']:.3f} vv/k {b['vv/k']:.3f}")
    print("  -uv/k, vv/(-uv), N/(-uv), P/eps: UNAVAILABLE (the committed directory has normal stresses only;"
          " no uv profile and no dissipation)")
    J["E3"]["mixing_layer"] = ML[1]
    J["E3"]["mixing_layer_stride2"] = ML[2]
    HS = {st: homogeneous_shear(st) for st in (1, 2)}
    print(f"Homogeneous shear, Rogers & Moin 1987 (AGARD HOM23), St >= {ST_MIN:g}, median over saved times:")
    for run in HS[1]:
        a, b = HS[1][run], HS[2][run]
        ch = max(rel(b["vals"][q], a["vals"][q]) for q in a["vals"])
        print(f"  {run} (St {a['St'][0]:.0f}-{a['St'][1]:.0f}, {a['npts']} times): "
              + "  ".join(f"{q} {v:.3f}" for q, v in a["vals"].items()) + f"   every 2nd time max change {100 * ch:.1f}%")
    for q in ("-uv/k", "vv/(-uv)", "N/(-uv)", "P/eps", "Sk/eps", "N/k", "vv/k"):
        s = mmm([HS[1][r]["vals"][q] for r in HS[1]])
        print(f"  E3 TARGET homogeneous shear {q:9s} median of runs {s[0]:.3f} [{s[1]:.3f}, {s[2]:.3f}]")
    J["E3"]["homogeneous_shear"] = HS[1]
    J["E3"]["homogeneous_shear_stride2"] = HS[2]

    notes = [
        "Pirozzoli Couette (2014) and Pirozzoli pipe (2021): dissipation exists only as a digitised reconstruction;"
        " P/eps is not computed for them (stress ratios only, from the DNS tables). They are not in E1.",
        "Lozano-Jimenez channel 4200 and Hoyas-Oberlack Couette 1000: no committed dissipation; stress ratios only.",
        "Hoyas-Oberlack Couette 2000: eps = -(sum of component dissipations)/2 from the 2024 budgets on the y/h grid"
        " (the uu file's y+ column implies the wrong Re_tau; audit 2026-12-12); dissipation usable to about +-5%.",
        "Sillero ZPG: mean and budget files use slightly different streamwise averaging windows; eps interpolated in"
        " y/delta99.",
        "Mixing layer: fig. 14 normal stresses only (digitised); GTBL is not self-similar; BM is experiment.",
        "The Xiao periodic-hill 'dissipation' column is never used (not read by this script).",
        "Matching on both Sk/eps and P/eps fixes -uv/k = (P/eps)/(Sk/eps): agreement of -uv/k in E1 is an identity,"
        " not a test.",
        "Thinning to every second point tests sampling and interpolation, not DNS convergence.",
    ]
    print("\nCaveats:")
    for n in notes:
        print("  - " + n)
    J["notes"] = notes
    OUT_JSON.write_text(json.dumps(J, indent=1, sort_keys=True, default=float) + "\n")


if __name__ == "__main__":
    main()
