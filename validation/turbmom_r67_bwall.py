"""Result 67: does B = -uv/v'^2 in wall flows follow y/delta (wall blocking) or tau_hat (local stress fraction)?

Rule (committed in reports/turbmom_results/R67.md, b87bc0b, before this script was run):
  (a) B = B_f + (B_0 - B_f) exp(-(y/delta)/c)
  (b) B = B_f + (B_0 - B_f) tau_hat^p
  (c) B = B_f + (B_0 - B_f) tau_hat^(s/2) exp(-(y/delta)/(2s))
  constants fitted on channel Re_tau 2000 only (least squares in ln B), region y+ >= 50 and -uv >= 0.15 max(-uv).
  Decisive: one form within +-10% at every region point in Couette (986, 2000), pipe 2000, ZPG BL (2000, 4060),
  APG BL (b1n b2n m13n m16n m18n at x ~ 2000), AND B_f in 0.44-0.55.

    .venv/bin/python validation/turbmom_r67_bwall.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
sys.path.insert(0, str(ROOT / "validation"))
sys.path.insert(0, str(ROOT / "src"))
import turbmom_r66_vprime as R66  # noqa: E402  (channel loader, mask)
from turbmom.data import _numeric_rows  # noqa: E402

LOG, OUT = [], {}
MASK = R66.MASK
TOL = 0.10
FREE = (0.44, 0.55)
X_APG = 2000.0


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


# ------------------------------------------------------------------------------------------------ loaders
# each returns dict(yd=y/delta, yp=y+, uv=-u'v'+ (positive), v2=v'^2+, tau=tau/tau_w)
def channel(fn, stride):
    yh, yp, dU, uv, k, v2, eps = R66.channel(fn, stride)
    return dict(yd=yh, yp=yp, uv=uv, v2=v2, tau=uv + dU)


def couette(fn, stride):
    a = _numeric_rows(D / "couette_dns" / fn)[::stride]
    yh, yp, U, vp, uv = a[:, 0], a[:, 1], a[:, 2], a[:, 4], -a[:, 6]
    dU = a[:, 7] if a.shape[1] >= 8 else np.gradient(U, yp)
    m = (yh > 0) & (yh <= 1.0)
    return dict(yd=yh[m], yp=yp[m], uv=uv[m], v2=(vp ** 2)[m], tau=(uv + dU)[m])


def pipe(fn, stride):
    txt = (D / "pipe_dns" / fn).read_text(errors="replace")
    re_tau = float(re.search(r"Friction Reynolds number\s*=\s*([\d.Ee+-]+)", txt).group(1))
    a = _numeric_rows(D / "pipe_dns" / fn)[::stride]
    yp, U, ur2, uzur = a[:, 0], a[:, 1], a[:, 4], a[:, 6]
    uv = np.abs(uzur)   # flux is towards the wall (src/turbmom/data.py convention)
    dU = np.gradient(U, yp)
    return dict(yd=yp / re_tau, yp=yp, uv=uv, v2=ur2, tau=uv + dU)


def zpg(fn, stride):
    a = _numeric_rows(D / "bl_dns" / fn)[::stride]
    # y/d99 y+ U+ urms vrms wrms uv ... dU+/dy+ (col 12)
    yd, yp, vp, uv, dU = a[:, 0], a[:, 1], a[:, 4], -a[:, 6], a[:, 12]
    m = yp > 0
    return dict(yd=yd[m], yp=yp[m], uv=uv[m], v2=(vp ** 2)[m], tau=(uv + dU)[m])


def apg(case, stride, x0=X_APG):
    d = np.load(D / "apg_bl_dns" / f"bobke2017_{case}.npz")
    idx = d["idx"]
    j = int(np.argmin(np.abs(d["x"][idx] - x0)))
    i = int(idx[j])
    ut, nu, d99 = float(d["ut"][i]), float(d["nu"][i]), float(d["delta99"][i])
    y = d["y"][j].astype(float)[::stride]
    U = d["U"][j].astype(float)[::stride]
    uv = -d["uv"][j].astype(float)[::stride] / ut ** 2
    v2 = d["vv"][j].astype(float)[::stride] / ut ** 2
    dU = np.gradient(U, y) * nu / ut ** 2
    m = y > 0
    meta = dict(x=float(d["x"][i]), beta=float(d["beta"][i]), Reth=float(d["Reth"][i]), d99=d99)
    return dict(yd=(y / d99)[m], yp=(y * ut / nu)[m], uv=uv[m], v2=v2[m], tau=(uv + dU)[m], meta=meta)


def region(f):
    return (f["yp"] >= 50) & (f["uv"] >= MASK * f["uv"].max())


# ------------------------------------------------------------------------------------------------ forms
def form(name, th, yd, tau):
    B0, Bf, s = th
    t = np.clip(tau, 1e-6, None)
    if name == "a":
        g = np.exp(-yd / s)
    elif name == "b":
        g = t ** s
    else:
        g = t ** (s / 2) * np.exp(-yd / (2 * s))
    return Bf + (B0 - Bf) * g


def fit(name, f):
    R = region(f)
    yd, tau, B = f["yd"][R], f["tau"][R], f["uv"][R] / f["v2"][R]
    res = least_squares(lambda th: np.log(np.clip(form(name, th, yd, tau), 1e-6, None)) - np.log(B),
                        x0=[0.85, 0.5, 0.5], bounds=([0.01, 0.0, 1e-3], [5.0, 5.0, 50.0]))
    rms = float(np.sqrt(np.mean(res.fun ** 2)))
    return res.x, rms


def dev(name, th, f):
    R = region(f)
    B = f["uv"][R] / f["v2"][R]
    e = form(name, th, f["yd"][R], f["tau"][R]) / B - 1.0
    return dict(maxabs=float(np.max(np.abs(e))), rms=float(np.sqrt(np.mean(e ** 2))), mean=float(np.mean(e)),
                n=int(R.sum()))


def binned(f, edges=(0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2)):
    R = region(f)
    B = f["uv"] / f["v2"]
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = R & (f["yd"] >= lo) & (f["yd"] < hi)
        if m.sum():
            out.append((lo, hi, float(np.median(B[m])), float(np.median(f["tau"][m])), int(m.sum())))
    return out


# ------------------------------------------------------------------------------------------------ main
def cases(stride):
    c = {
        "channel Re2000": channel("hoyas_jimenez_Re2000.prof", stride),
        "channel Re950": channel("hoyas_jimenez_Re950.prof", stride),
        "channel Re4200": channel("lozano_jimenez_Re4200.prof", stride),
        "Couette Re986": couette("coue986.dat", stride),
        "Couette Re2000": couette("Cou2000.16pi.avg.txt", stride),
        "pipe Re2000": pipe("Pipe_profiles_Retau2000.dat", stride),
        "ZPG Reth2000": zpg("vel_2000_dns.prof", stride),
        "ZPG Reth4060": zpg("vel_4060_dns.prof", stride),
    }
    for k in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        c[f"APG {k}"] = apg(k, stride)
    return c


# Disclosed amendment (after the first run): b2n's vv field is not v'^2 (vv/uu up to 10, vv/u_tau^2 ~ 90 at
# x = 2000; every other case has vv/uu 0.3-0.6). It is reported but excluded from the decisive set.
DEFECT = ["APG b2n"]
TESTS = ["Couette Re986", "Couette Re2000", "pipe Re2000", "ZPG Reth2000", "ZPG Reth4060",
         "APG b1n", "APG m13n", "APG m16n", "APG m18n"]
CHECKS = ["channel Re950", "channel Re4200"]


def run(stride):
    c = cases(stride)
    out = dict(fits={}, dev={})
    for nm in "abc":
        th, rms = fit(nm, c["channel Re2000"])
        out["fits"][nm] = dict(B0=float(th[0]), Bf=float(th[1]), shape=float(th[2]), rms_ln=rms)
        out["dev"][nm] = {k: dev(nm, th, c[k]) for k in ["channel Re2000"] + CHECKS + TESTS + DEFECT}
    return c, out


def main():
    emit("Result 67: B = -uv/v'^2 in wall flows: f(y/delta) vs f(tau_hat) (rule committed in R67.md, b87bc0b)")
    emit(f"Region: y+ >= 50 and -uv >= {MASK} max(-uv). Tolerance +-{TOL:.0%}. Free-shear B range {FREE}")
    c1, r1 = run(1)
    c2, r2 = run(2)
    for k, f in c1.items():
        if "meta" in f:
            emit(f"  {k}: station x = {f['meta']['x']:.0f}, beta = {f['meta']['beta']:.2f}, "
                 f"Re_theta = {f['meta']['Reth']:.0f}")

    emit("\nData check, max over region of v'^2/u'^2-like ratio vv/uu is not available for all; APG vv/uu at x~2000:")
    for k in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(D / "apg_bl_dns" / f"bobke2017_{k}.npz")
        j = int(np.argmin(np.abs(d["x"][d["idx"]] - X_APG)))
        uu, vv = d["uu"][j].astype(float), d["vv"][j].astype(float)
        emit(f"  {k}: max(vv)/max(uu) = {vv.max() / uu.max():.2f}")
    emit("\n== B(y) profiles (median per y/delta bin over the region; stride 1): y/delta bin  B  tau_hat  n ==")
    for k, f in c1.items():
        emit(f"-- {k}")
        for lo, hi, B, t, n in binned(f):
            emit(f"   {lo:4.2f}-{hi:4.2f}  B {B:.3f}  tau_hat {t:.3f}  n {n}")

    emit("\n== Fitted constants on channel Re2000 (stride 1 | stride 2) ==")
    worst = 0.0
    for nm in "abc":
        a, b = r1["fits"][nm], r2["fits"][nm]
        for q in ("B0", "Bf", "shape"):
            # relative change; absolute for B_f (it sits on its bound 0 in two forms)
            worst = max(worst, abs(a[q] - b[q]) if q == "Bf" else abs(a[q] / b[q] - 1))
        emit(f"form ({nm}): B0 {a['B0']:.4f}|{b['B0']:.4f}  Bf {a['Bf']:.4f}|{b['Bf']:.4f}  "
             f"shape {a['shape']:.4f}|{b['shape']:.4f}  rms(ln) {a['rms_ln']:.4f}|{b['rms_ln']:.4f}")

    emit("\n== Deviation of predicted B from data over the region: max|e| rms(e) mean(e) [stride 1 | max|e| stride 2] ==")
    verdict = {}
    for nm in "abc":
        emit(f"-- form ({nm})")
        ok_all = True
        for k in ["channel Re2000"] + CHECKS + TESTS + DEFECT:
            d, d2 = r1["dev"][nm][k], r2["dev"][nm][k]
            ok = d["maxabs"] <= TOL
            if k in TESTS:
                ok_all &= ok
            tag = "test" if k in TESTS else ("fit" if k == "channel Re2000" else ("DATA?" if k in DEFECT else "check"))
            emit(f"   {k:16s} [{tag:5s}] max {d['maxabs']:.3f} rms {d['rms']:.3f} mean {d['mean']:+.3f} n {d['n']:4d}"
                 f" | {d2['maxabs']:.3f}  {'ok' if ok else 'MISS'}")
        Bf = r1["fits"][nm]["Bf"]
        lim = FREE[0] <= Bf <= FREE[1]
        verdict[nm] = dict(collapse=bool(ok_all), Bf=Bf, Bf_in_range=bool(lim), pass_=bool(ok_all and lim))
        emit(f"   collapse within +-10% in all tests: {ok_all};  B_f = {Bf:.3f} in {FREE}: {lim}"
             f"  -> {'PASS' if ok_all and lim else 'FAIL'}")

    emit("\n== Selection: rms deviation (a) vs (b) ==")
    sel = {}
    for k in TESTS:
        ra, rb = r1["dev"]["a"][k]["rms"], r1["dev"]["b"][k]["rms"]
        sel[k] = "a" if ra < rb else "b"
        emit(f"   {k:16s} rms (a) {ra:.3f}  (b) {rb:.3f}  -> selects ({sel[k]})")

    # resolution check on deviations
    rworst = max(abs(r1["dev"][nm][k]["maxabs"] - r2["dev"][nm][k]["maxabs"]) for nm in "abc" for k in TESTS)
    emit(f"\nResolution: worst change of fitted constants stride 1 vs 2 (relative; absolute for B_f) = {worst:.4f}; "
         f"worst absolute change of max|e| = {rworst:.4f}")
    passed = [nm for nm in "abc" if verdict[nm]["pass_"]]
    emit(f"DECISIVE: {'PASS (' + ','.join(passed) + ')' if passed else 'FAIL'}")
    OUT.update(stride1=r1, stride2=r2, verdict=verdict, selection=sel, resolution_const=worst,
               resolution_dev=rworst, decisive="PASS" if passed else "FAIL",
               profiles={k: binned(f) for k, f in c1.items()})


if __name__ == "__main__":
    main()
    base = Path(__file__).with_suffix("")
    base.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    base.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))
