"""Result 86: blind test of the R81 + R84(b) option set on self-similar (equilibrium) boundary layers.
Rule, targets and pass criteria are committed in reports/turbmom_results/R86.md BEFORE this script was run.

Models (sigma.march, principle closure; tau_hat = momentum-balance flux / tau_w, the scorecard's sigma path;
C_f = 2 tau_w / U_e^2 with tau_w = nu du/dy at the wall):
  principle : the wall principle (defaults)
  opt       : R81 lagged Kays-Crawford damping (Bp_adv 20.59, Cp_lag 4000) + R84 outer form (b),
              outer84 = "b", lam84 = 0.06889 (constants frozen as in validation/turbmom_apg_outer_r84.py)
Targets (data READMEs):
  sink flows, Spalart 1986 (data/sink_flow_spalart1986/targets.csv): K = 1.5e-6, 2.5e-6, 2.75e-6; nu = 1, U_e(x) =
    1/(1 - K x) from U_e = 1, marched to U_e = 8; values at the end; drift = end vs U_e = 6.4.
  Kitsios et al. 2017 (data/apg_kitsios2017/stations.dat): beta 1 and beta 39; U_e(x) set by feedback so that the
    Clauser beta = -(delta*/tau_w) U_e dU_e/dx equals the middle station's beta (1.05; 43.06) at every step
    (slope from the previous station); compared at the middle station's Re_delta* (5265; 25357).
Starts: A = Schlatter & Orlu Re_theta 677 profile (the scorecard's ZPG inflow); B = Re_theta 4061 (sink) or 2001
  (Kitsios; below the target Re_delta*). Steps dx 0.005 / 0.0025 (fraction of the integral width), grid n 320 (sink) /
  340 (Kitsios); grid check: n doubled at dx 0.0025, start A.
Also: ZPG rows (Re_theta 1007-4061) at dx 0.005 / 0.0025 and parallel + KKH rows (bit-identity), as Result 84 (ii).
Run: python3 validation/turbmom_selfsimilar_r86.py   (writes .log and .json alongside)
"""
from __future__ import annotations

import csv
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import bl                     # noqa: E402
from turbmom import scorecard as SC        # noqa: E402
from turbmom import sigma as SG            # noqa: E402

LOG = []
NW = {"Bp_adv": 20.59, "Cp_lag": 4000.0}
MODELS = {"principle": dict(closure="principle"),
          "opt": dict(closure="principle", const=dict(NW, outer84="b", lam84=0.06889))}
DXS = (0.005, 0.0025)
NU_K = 0.000285714
U_END = 8.0
STARTS = {"sink": {"A": "bl252", "B": "bl1270"}, "kit": {"A": "bl252", "B": "bl671"}}


def out(s=""):
    print(s, flush=True); LOG.append(s)


def start_profile(name, y):
    p = [q for q in SC.load_all(include_bl=True) if q.geometry == "bl" and q.name == name][0]
    ut = np.sqrt(p.meta["cf"] / 2)
    u0 = np.interp(y * ut, p.yp, p.U, right=p.U[-1]) * ut
    return u0 / u0[-1]


def sink_targets():
    return {float(r["K"]): dict(Re_theta=float(r["Re_theta"]), H=float(r["H"]), Cf=float(r["Cf"]))
            for r in csv.DictReader(open(ROOT / "data" / "sink_flow_spalart1986" / "targets.csv"))}


def kitsios_targets():
    rows = [ln.split() for ln in (ROOT / "data" / "apg_kitsios2017" / "stations.dat").read_text().splitlines()
            if ln.strip() and not ln.startswith("#")]
    T = {}
    for cs in ("beta1", "beta39"):
        st = [[float(v) for v in r[1:]] for r in rows if r[0] == cs]
        vals = []
        for x, ut, d99, ds, th, Rt, beta, Ue in st:
            vals.append(dict(Cf=2 * (ut / Ue) ** 2, H=ds / th, dsd=ds / d99, Red=ds * Ue / NU_K, beta=beta))
        T[cs] = dict(mid=vals[1], all=vals)
    return T


class BetaUe:
    """U_e(x) piecewise linear; the slope is reset after each accepted step so that beta stays at its target."""
    def __init__(self, beta, red1):
        # amendment 1 (disclosed in R86.md): beta ramps linearly in ln Re_delta* from 0 at the start to its value at
        # red1 = 0.5 x the target Re_delta*, then is held (the full beta at the start Re means p+ ~ 0.9: separation)
        self.beta = beta; self.red1 = red1; self.red0 = None; self.xk = [0.0]; self.uk = [1.0]; self.s = 0.0

    def beff(self, red):
        if self.red0 is None or self.red1 <= self.red0:
            return self.beta
        return self.beta * float(np.clip(np.log(red / self.red0) / np.log(self.red1 / self.red0), 0.0, 1.0))

    def __call__(self, x):
        if x <= self.xk[-1]:
            return float(np.interp(x, self.xk, self.uk))
        return self.uk[-1] + self.s * (x - self.xk[-1])

    def update(self, r):
        if r is None:
            return
        x = r["x"]
        if x > self.xk[-1]:
            ue = self(x); self.xk.append(x); self.uk.append(ue)
        red = r["dstar"] * r["ue"]
        if self.red0 is None:
            self.red0 = red
        self.s = -self.beff(red) * r["tw"] / (r["dstar"] * r["ue"])


def job(args):
    fam, case, name, dx, start, ngrid = args
    t0 = time.time()
    try:
        if fam == "sink":
            K = case
            y = bl.make_grid(ymax=4.0e5, n=ngrid)
            u0 = start_profile(STARTS["sink"][start], y)
            ue = lambda x, K=K: 1.0 / (1.0 - K * x)
            h, _ = SG.march(y, u0, (1.0 - 1.0 / U_END) / K, "wall", ue, dx_frac=dx, **MODELS[name])
            U = np.array([r["ue"] for r in h])

            def at(Uv):
                i = int(np.argmin(np.abs(U - Uv))); r = h[i]
                return dict(Ue=r["ue"], Re_theta=r["theta"] * r["ue"], H=r["dstar"] / r["theta"],
                            Cf=2 * r["tw"] / r["ue"] ** 2)
            res = dict(end=at(U_END), mid=at(0.8 * U_END))
        else:
            T = kitsios_targets()[case]["mid"]
            y = bl.make_grid(ymax=1.0e6, n=ngrid)
            u0 = start_profile(STARTS["kit"][start], y)
            ue = BetaUe(T["beta"], 0.5 * T["Red"])
            stop = lambda r: (ue.update(r), r is not None and r["dstar"] * r["ue"] > 1.15 * T["Red"])[1]
            h, _ = SG.march(y, u0, 1e12, "wall", ue, dx_frac=dx, stop=stop, **MODELS[name])
            Red = np.array([r["dstar"] * r["ue"] for r in h])
            g = lambda f: float(np.interp(T["Red"], Red, np.array([f(r) for r in h])))
            res = dict(end=dict(Cf=g(lambda r: 2 * r["tw"] / r["ue"] ** 2), H=g(lambda r: r["dstar"] / r["theta"]),
                                dsd=g(lambda r: r["dstar"] / r["d99"]),
                                Re_theta=g(lambda r: r["theta"] * r["ue"]), Ue=g(lambda r: r["ue"])),
                       Red_max=float(Red[-1]))
            # beta actually achieved (from the stored U_e knots), at the target Re_delta*
            xs = np.array([r["x"] for r in h])
            xt = float(np.interp(T["Red"], Red, xs))
            dU = float(np.interp(xt, ue.xk[1:], np.gradient(ue.uk[1:], ue.xk[1:])))
            j = int(np.argmin(np.abs(xs - xt)))
            res["end"]["beta"] = -h[j]["dstar"] / h[j]["tw"] * h[j]["ue"] * dU
        return (fam, case, name, dx, start, ngrid, res, None, time.time() - t0)
    except Exception as e:
        return (fam, case, name, dx, start, ngrid, None, repr(e), time.time() - t0)


def cfg(**kw):
    c = dict(SC.FULL, sim=(), mix=(), walljet=False, wake_march=False)
    c.update(kw)
    return c


def vals(r):
    return {k: (v[0] if isinstance(v, (tuple, list)) else v) for k, v in r["values"].items()}


def main():
    t0 = time.time()
    ST = sink_targets(); KT = kitsios_targets()
    out("Result 86: self-similar layers, principle vs opt = R81 + R84(b) (constants frozen)")
    out("Targets (from the data READMEs):")
    for K, t in ST.items():
        out(f"  sink K {K:.2e}: Re_theta {t['Re_theta']:.0f}, H {t['H']:.3f}, C_f {t['Cf']:.3e}")
    for cs, t in KT.items():
        m = t["mid"]; cfs = [v["Cf"] for v in t["all"]]
        out(f"  Kitsios {cs}: mid station C_f {m['Cf']:.4e} (3-station range {min(cfs):.4e}-{max(cfs):.4e}), "
            f"H {m['H']:.3f}, delta*/delta99 {m['dsd']:.4f}, Re_delta* {m['Red']:.0f}, beta {m['beta']:.2f}")
    jobs = []
    for fam, cases, ng in (("sink", list(ST), 320), ("kit", list(KT), 340)):
        for case in cases:
            for nm in MODELS:
                for dx in DXS:
                    jobs.append((fam, case, nm, dx, "A", ng))
                jobs.append((fam, case, nm, DXS[1], "B", ng))
            jobs.append((fam, case, "opt", DXS[1], "A", 2 * ng))
    jobs.sort(key=lambda j: (-j[5], j[3]))            # longest first
    R = {}
    with Pool(4) as P:
        for r in P.imap_unordered(job, jobs):
            fam, case, nm, dx, st, ng, res, exc, dt = r
            R[(fam, case, nm, dx, st, ng)] = res if res is not None else exc
            # progress only (completion order and run time vary between runs): stdout, not the log
            print(f"  done {fam} {case} {nm} dx {dx} start {st} n {ng}: {dt:.0f} s"
                  + ("" if res is not None else f" FAILED {exc}"), flush=True)
            if res is None:
                out(f"  FAILED {fam} {case} {nm} dx {dx} start {st} n {ng}: {exc}")
    out(f"elapsed {time.time() - t0:.0f} s")

    def err(fam, case, nm, dx, st, ng, key="Cf"):
        r = R[(fam, case, nm, dx, st, ng)]
        if not isinstance(r, dict):
            return np.nan
        tgt = ST[case][key] if fam == "sink" else KT[case]["mid"][key]
        return (r["end"][key] / tgt - 1) * 100

    out()
    out("C_f error % vs target. Per model: start A dx 0.005 | dx 0.0025 | start B dx 0.0025 | n x2 (opt) ; pass")
    out("(pass: both dx within +-5%, step pair within 2%, start B within 2% of start A)")
    count = {nm: 0 for nm in MODELS}; worse = []; table = {}
    rows = [("sink", K, 320) for K in ST] + [("kit", c, 340) for c in KT]
    for fam, case, ng in rows:
        line = f"  {fam} {case!s:<8s}"
        for nm in MODELS:
            a = err(fam, case, nm, DXS[0], "A", ng); b = err(fam, case, nm, DXS[1], "A", ng)
            c = err(fam, case, nm, DXS[1], "B", ng)
            conv = abs((1 + b / 100) / (1 + a / 100) - 1) < 0.02
            sind = abs((1 + c / 100) / (1 + b / 100) - 1) < 0.02
            ok = abs(a) <= 5 and abs(b) <= 5 and conv and sind
            count[nm] += ok
            g = err(fam, case, nm, DXS[1], "A", 2 * ng) if nm == "opt" else np.nan
            table[f"{fam}:{case}:{nm}"] = dict(dx005=a, dx0025=b, startB=c, grid2=g, ok=bool(ok), conv=bool(conv),
                                               start_indep=bool(sind))
            line += f" | {nm} {a:+6.2f} {b:+6.2f} {c:+6.2f}" + (f" {g:+6.2f}" if nm == "opt" else "") + \
                    f" {'Y' if ok else 'N'}"
        p = err(fam, case, "principle", DXS[1], "A", ng); o = err(fam, case, "opt", DXS[1], "A", ng)
        if abs(o) - abs(p) > 2.0:
            worse.append(f"{fam} {case} ({p:+.2f} -> {o:+.2f})")
        out(line)
    out()
    out("Other quantities (start A, dx 0.0025): value (target)")
    for fam, case, ng in rows:
        for nm in MODELS:
            r = R[(fam, case, nm, DXS[1], "A", ng)]
            if not isinstance(r, dict):
                out(f"  {fam} {case} {nm}: failed"); continue
            e = r["end"]
            if fam == "sink":
                t = ST[case]; m = r["mid"]
                out(f"  sink {case:.2e} {nm:<9s} C_f {e['Cf']:.4e} ({t['Cf']:.2e})  H {e['H']:.3f} ({t['H']:.3f})  "
                    f"Re_theta {e['Re_theta']:.0f} ({t['Re_theta']:.0f})  drift U_e 6.4->8: C_f "
                    f"{(e['Cf'] / m['Cf'] - 1) * 100:+.2f}%, H {(e['H'] / m['H'] - 1) * 100:+.2f}%, "
                    f"Re_theta {(e['Re_theta'] / m['Re_theta'] - 1) * 100:+.2f}%")
            else:
                t = KT[case]["mid"]
                out(f"  Kitsios {case:<6s} {nm:<9s} C_f {e['Cf']:.4e} ({t['Cf']:.4e})  H {e['H']:.3f} ({t['H']:.3f})  "
                    f"delta*/delta99 {e['dsd']:.4f} ({t['dsd']:.4f})  beta achieved {e['beta']:.2f} ({t['beta']:.2f})"
                    f"  Re_theta {e['Re_theta']:.0f}  U_e {e['Ue']:.4f}")
        for nm in MODELS:
            rb = R[(fam, case, nm, DXS[1], "B", ng)]
            ra = R[(fam, case, nm, DXS[1], "A", ng)]
            if isinstance(ra, dict) and isinstance(rb, dict):
                out(f"    start dependence {nm}: B vs A  C_f {(rb['end']['Cf'] / ra['end']['Cf'] - 1) * 100:+.2f}%  "
                    f"H {(rb['end']['H'] / ra['end']['H'] - 1) * 100:+.2f}%")
    # sink-flow sign of response
    cf_opt = [R[("sink", K, "opt", DXS[1], "A", 320)]["end"]["Cf"] for K in sorted(ST)]
    cf_p = [R[("sink", K, "principle", DXS[1], "A", 320)]["end"]["Cf"] for K in sorted(ST)]
    sign_ok = bool(cf_opt[0] < cf_opt[1] < cf_opt[2])
    out()
    out(f"Sink-flow response C_f(K) 1.5/2.5/2.75e-6: DNS 5.04/5.28/5.52e-3 (rising); principle "
        + "/".join(f"{c * 1e3:.3f}" for c in cf_p) + "; opt " + "/".join(f"{c * 1e3:.3f}" for c in cf_opt)
        + f" -> sign {'right' if sign_ok else 'WRONG'}")
    out(f"Targets passing (5): principle {count['principle']}, opt {count['opt']} (need opt >= principle + 2)")
    out(f"Targets where opt |err| exceeds the principle's by > 2 points (dx 0.0025, start A): {worse if worse else 'none'}")
    dec = count["opt"] >= count["principle"] + 2 and not worse and sign_ok
    out(f"DECISIVE (blind self-similar criterion): {'PASS' if dec else 'FAIL'}")
    out(f"elapsed {time.time() - t0:.0f} s")
    # ZPG and parallel rows, as Result 84 (ii)
    zres = {}
    for zdx in DXS:
        Z = SC.score_many(MODELS, mode="full", processes=2, cfg=cfg(par=(), kkh=(), apg=(), zpg_dx=zdx))
        for nm in MODELS:
            zres[f"{nm}_dx{zdx}"] = {k: v for k, v in vals(Z[nm]).items() if k.startswith("zpg:")}
    Pz = SC.score_many(MODELS, mode="full", processes=4, cfg=cfg(apg=(), zpg=False))
    par = {nm: {k: v for k, v in vals(Pz[nm]).items() if k.startswith(("par:", "kkh:"))} for nm in MODELS}
    out()
    out("ZPG C_f error %: principle / opt at dx 0.005 | 0.0025")
    dmax = 0.0; pmax = 0.0
    for k in zres[f"principle_dx{DXS[0]}"]:
        a, b = zres[f"principle_dx{DXS[0]}"][k], zres[f"opt_dx{DXS[0]}"][k]
        c, d = zres[f"principle_dx{DXS[1]}"][k], zres[f"opt_dx{DXS[1]}"][k]
        dmax = max(dmax, abs(b - a), abs(d - c)); pmax = max(pmax, abs((1 + d / 100) / (1 + b / 100) - 1) * 100)
        out(f"  {k:<10s} {a:+6.2f} / {b:+6.2f} | {c:+6.2f} / {d:+6.2f}   diff {b - a:+.2f} | {d - c:+.2f}")
    pd = max(abs(par["opt"][k] - par["principle"][k]) for k in par["principle"])
    zok = dmax <= 1.0 and pmax <= 2.0 and pd == 0
    out(f"  max |ZPG difference| {dmax:.2f} points (<= 1); opt step pair max {pmax:.2f}% (<= 2); parallel + KKH "
        f"max |difference| {pd:.3g} (0)")
    out(f"ZPG/parallel clause: {'PASS' if zok else 'FAIL'}")
    out(f"OVERALL (all committed clauses): {'PASS' if dec and zok else 'FAIL'}")
    out(f"elapsed {time.time() - t0:.0f} s")
    js = dict(table=table, count=count, worse=worse, sign_ok=sign_ok, decisive=dec, zpg_ok=zok,
              runs={"|".join(map(str, k)): v for k, v in R.items()}, zpg=zres, par_maxdiff=pd)
    Path(__file__).with_suffix(".json").write_text(json.dumps(js, indent=1, default=float))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
