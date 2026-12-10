"""Result 65: state-dependent C_mu = a1^2 eps/P (Bradshaw's identity) in R64's integral closed-form screen.

Rule (committed in reports/turbmom_results/R65.md before this script was run):
  nu_t = C_mu k^2/eps, eps_int = int k^1.5 dA/(C L), C_mu = a1^2/(P_int/eps_int)
  -> momentum  S = a1 q^2 Pi,  Pi = sqrt(g^/(b^ m^))   (C cancels)
  -> k budget  a1 Pi a^ q^2 - (g^/C) q + a1 Pi b^ = 0    (two branches)
  eliminating q: a1(x)^2 = K x (1 - x), x = P/eps, K = g^2/(Pi^2 a^ b^ C^2).
  Form A: a1 constant.  Form B: Rodi ASM, a1^2 = (2/3)(1-c2)(c1-1+c2 x) x/(c1-1+x)^2, c1 = 1.8, c2 = 0.6.
  Calibration: plane wake (W&M S = 0.085, k-shape A).  Hats (a^, b^, g^, m^, q) from R64's functions.

    .venv/bin/python validation/turbmom_r65_cmu_state.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_round_wake_budget as R64  # noqa: E402  (R64 profiles, hats and loaders)

LOG, OUT = [], {}
C1R, C2R = 1.8, 0.6
TARGET = dict(wj=(0.55, 1.05), rp=(2.6, 9.4), rw=(0.27, 0.68), pj=(0.100, 0.110), rj=(0.086, 0.102))


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def a_rodi(x):
    x = np.asarray(x, float)
    return np.sqrt((2 / 3) * (1 - C2R) * (C1R - 1 + C2R * x) * x / (C1R - 1 + x) ** 2)


def plane_jet(n):
    e, U, dU, uv, k = R64.plane_jet_profiles()
    if n == len(e):
        return e, U, dU, uv, k
    e2 = np.linspace(0, e[-1], n)
    U2, uv2, k2 = (np.interp(e2, e, a) for a in (U, uv, k))
    w = max(1, int(round(5 * n / len(e))))
    Us = np.convolve(np.pad(U2, w // 2, mode="edge"), np.ones(w) / w, mode="valid")[:n]
    return e2, U2, np.gradient(Us, e2), uv2, k2


def round_jet(n, S=0.094):
    xi = np.linspace(0, 0.25 / S, n)
    e = xi * S
    U = R64._round_fit("U", e)
    U = U / U[0]
    uv = np.abs(R64._round_fit("uv", e))
    k = 0.5 * (R64._round_fit("u^2", e) + R64._round_fit("v^2", e) + R64._round_fit("w^2", e))
    r12 = float(np.interp(-0.5, -U, xi))
    eta = xi / r12
    return eta, U, np.gradient(U, eta), uv, k


def flows(nw, nj, ck=1.25):
    """Return {name: (metrics, S_measured, uv, k, mask)} for the five flows."""
    eta = np.linspace(0, 4.0, nw)
    S_disk = R64.R12 * R64.A_DISK / (3 * R64.B_DISK)
    S_dns = R64.R12 * R64.A_DNS / (3 * R64.B_DNS)
    umx = np.array([float(r[2]) for r in R64.umax if r[0] == "dns" and float(r[1]) >= 1000])
    sc_dns = umx.mean() / R64.prof_u[:, 3].max()
    kpk = float(np.mean([0.5 * (r[1] + r[2] + r[3]) for r in
                         np.loadtxt(R64.D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat") if r[0] > 400]))
    out = {}
    for name, S, sc in (("round wake disk", S_disk, 1.0), ("round wake DNS", S_dns, sc_dns)):
        f, df, uv, k = R64.round_wake(S, sc, ck, eta)
        out[name] = (R64.wake_metrics(eta, f, df, uv, k, S, "round"), S, uv, k)
    f, df, uv, k = R64.plane_wake(0.085, eta, kpk, "A")
    out["plane wake"] = (R64.wake_metrics(eta, f, df, uv, k, 0.085, "plane"), 0.085, uv, k)
    e, U, dU, uv, k = plane_jet(nj)
    out["plane jet"] = (R64.jet_metrics(e, U, dU, uv, k, 0.100, "plane"), 0.100, uv, k)
    e, U, dU, uv, k = round_jet(nj)
    out["round jet"] = (R64.jet_metrics(e, U, dU, uv, k, 0.094, "round"), 0.094, uv, k)
    return out


def Pi(h):
    return np.sqrt(h["g"] / (h["b"] * h["m"]))


def Kfac(h, C):
    return h["g"] ** 2 / (Pi(h) ** 2 * h["a"] * h["b"] * C ** 2)


def roots(h, C, form, a1=None):
    """All self-similar states: list of (x = P/eps, a1, q, S)."""
    K = Kfac(h, C)
    xs = np.linspace(1e-4, 1 - 1e-4, 20001)
    af = (lambda x: a1 + 0 * x) if form == "A" else a_rodi
    g = af(xs) ** 2 - K * xs * (1 - xs)
    res = []
    for i in np.nonzero(np.sign(g[:-1]) != np.sign(g[1:]))[0]:
        x = brentq(lambda t: float(af(t)) ** 2 - K * t * (1 - t), xs[i], xs[i + 1], xtol=1e-14)
        a = float(af(x))
        q = a * Pi(h) * h["b"] * C / (x * h["g"])
        res.append((x, a, q, a * q * q * Pi(h)))
    return res


def q_input(h, C, form, a1=None):
    """S with the measured intensity q as input. Form B: x from the fixed point x = a1(x) Pi b^ C/(q g^)."""
    q = h["q"]
    if form == "A":
        x = a1 * Pi(h) * h["b"] * C / (q * h["g"])
        return x, a1, a1 * q * q * Pi(h)
    fx = lambda t: t - float(a_rodi(t)) * Pi(h) * h["b"] * C / (q * h["g"])
    x = brentq(fx, 1e-8, 5.0)
    a = float(a_rodi(x))
    return x, a, a * q * q * Pi(h)


def screen(F, tag, verbose=True):
    """Run both forms on flow set F with the plane-wake calibration; return dict of key numbers."""
    hp = F["plane wake"][0]["hat"]
    a1p = 0.085 / (hp["q"] ** 2 * Pi(hp))
    Cp = F["plane wake"][0]["Leps_over_L"]
    res = {}
    # form B calibration: C such that the production branch (largest x) of the plane wake gives S = 0.085
    def sB(C):
        r = roots(hp, C, "B")
        return (max(r)[3] if r else np.nan) - 0.085
    Cs = np.linspace(0.3 * Cp, 3 * Cp, 541)
    v = np.array([sB(c) for c in Cs])
    ok = np.isfinite(v)
    idx = [i for i in range(len(Cs) - 1) if ok[i] and ok[i + 1] and np.sign(v[i]) != np.sign(v[i + 1])]
    CB = brentq(sB, Cs[idx[0]], Cs[idx[0] + 1], xtol=1e-13) if idx else np.nan
    for form, a1, C0 in (("A", a1p, Cp), ("B", None, CB)):
        for fac in (0.9, 1.0, 1.1):
            C = C0 * fac
            row = {}
            for fl in F:
                h = F[fl][0]["hat"]
                row[fl] = dict(roots=roots(h, C, form, a1))
                if fl.startswith("round wake"):
                    row[fl]["qin"] = q_input(h, C, form, a1)
            Spw = max(row["plane wake"]["roots"])[3] if row["plane wake"]["roots"] else np.nan
            Spj = max(row["plane jet"]["roots"])[3] if row["plane jet"]["roots"] else np.nan
            Srj = max(row["round jet"]["roots"])[3] if row["round jet"]["roots"] else np.nan
            row["Spw"], row["Spj"], row["Srj"] = Spw, Spj, Srj
            row["wj"] = Spw / Spj
            row["rp_disk"] = row["round wake disk"]["qin"][2] / Spw
            row["rp_dns"] = row["round wake DNS"]["qin"][2] / Spw
            res[(form, fac)] = row
            if verbose:
                emit(f"[{tag}] form {form} C = {C:.4f} (x{fac}){'' if form == 'B' else f', a1 = {a1:.4f}'}")
                for fl in F:
                    rs = "; ".join(f"x {x:.3f} a1 {a:.3f} q {q:.3f} S {S:.4f}" for x, a, q, S in row[fl]["roots"])
                    emit(f"    {fl:16s} roots: {rs if rs else 'NONE (no self-similar state)'}")
                    if "qin" in row[fl]:
                        x, a, S = row[fl]["qin"]
                        emit(f"    {'':16s} q input {F[fl][0]['hat']['q']:.3f}: P/eps {x:.3f} a1 {a:.3f} S {S:.4f} "
                             f"(measured {F[fl][1]:.3f})")
                emit(f"    plane wake S {Spw:.4f}; plane jet S {Spj:.4f}; round jet S {Srj:.4f}; "
                     f"wake/plane jet {row['wj']:.3f}; round/plane (q input) disk {row['rp_disk']:.2f} "
                     f"DNS {row['rp_dns']:.2f}")
    return res, a1p, Cp, CB


def main():
    emit("Result 65: state-dependent C_mu = a1^2 eps/P, closed-form integral screen with measured shapes")
    emit("(rule committed in R65.md, d8bb17f)")
    F = flows(4001, 400)

    # ---------------------------------------------------------------- step 1: a priori a1
    emit("")
    emit("== Step 1: a priori structure parameter a1 = -uv/k per flow (k/u'^2 = 1.25 for the round wake) ==")
    emit(f"{'flow':16s} {'core med':>9s} {'pk/pk':>7s} {'integral':>9s} {'P/eps':>7s} {'Rodi a1(P/eps)':>15s} "
         f"{'C_mu proxy':>11s}")
    a1tab = {}
    for fl, (d, S, uv, k) in F.items():
        m = uv >= R64.MASK * uv.max()
        core = float(np.median(uv[m] / k[m]))
        pk = float(uv.max() / k.max())
        h = d["hat"]
        integ = S / (h["q"] ** 2 * Pi(h))
        x = d["P_over_eps"]
        a1tab[fl] = dict(core=core, peak=pk, integral=integ, P_over_eps=x, rodi=float(a_rodi(x)))
        emit(f"{fl:16s} {core:9.3f} {pk:7.3f} {integ:9.3f} {x:7.3f} {float(a_rodi(x)):15.3f} "
             f"{d['M']/d['Leps_over_L']:11.3f}")
        emit(f"{'':16s} check: sqrt(proxy x P/eps) = {np.sqrt(d['M']/d['Leps_over_L']*x):.3f}")
    for key in ("core", "peak", "integral"):
        v = np.array([a1tab[f][key] for f in a1tab])
        emit(f"spread max/min of a1 ({key}): {v.max()/v.min():.2f}  (quick-screen bound 1.2)")
    rr = np.array([a1tab[f]["rodi"] / a1tab[f]["integral"] for f in a1tab])
    emit("Rodi a1(measured P/eps) / integral a1: " + ", ".join(f"{f} {a1tab[f]['rodi']/a1tab[f]['integral']:.2f}"
                                                               for f in a1tab)
         + f"  (max deviation {100*np.max(np.abs(rr-1)):.0f}%)")
    emit("k/u'^2 bracket (round wake integral a1):")
    for ck in (1.0, 1.5):
        Fk = flows(4001, 400, ck)
        emit("  k/u'^2 = " + f"{ck}: " + ", ".join(
            f"{fl} {Fk[fl][1]/(Fk[fl][0]['hat']['q']**2*Pi(Fk[fl][0]['hat'])):.3f}" for fl in Fk if "round wake" in fl))
    OUT["a1"] = a1tab

    # ---------------------------------------------------------------- step 2: closed-form screen
    emit("")
    emit("== Step 2: closed-form screen, plane-wake calibration (K = g^2/(Pi^2 a^ b^ C^2); states: a1(x)^2 = K x(1-x)) ==")
    for fl in F:
        h = F[fl][0]["hat"]
        emit(f"  hats {fl:16s} q {h['q']:.4f} m^ {h['m']:.4f} a^ {h['a']:.4f} b^ {h['b']:.4f} g^ {h['g']:.4f} "
             f"Pi {Pi(h):.4f}")
    res, a1p, Cp, CB = screen(F, "n4001/400")
    emit(f"calibration: form A a1 = {a1p:.4f}, C = {Cp:.4f}; form B C = {CB:.4f}")
    emit("Form B: K needed per flow vs K delivered with C_B (state exists iff max_x a1(x)^2/(x(1-x)) ... see roots)")
    for fl in F:
        emit(f"  {fl:16s} K(C_B) = {Kfac(F[fl][0]['hat'], CB):.4f}; K(C_A) = {Kfac(F[fl][0]['hat'], Cp):.4f}; "
             f"form A needs K >= 4 a1^2 = {4*a1p**2:.4f}")

    # ---------------------------------------------------------------- k/u'^2 bracket on the round-wake rows
    emit("")
    emit("== k/u'^2 bracket on the round-wake q-input rows (central constants) ==")
    for ck in (1.0, 1.5):
        rk, *_ = screen(flows(4001, 400, ck), f"ck {ck}", verbose=False)
        for form in ("A", "B"):
            r = rk[(form, 1.0)]
            emit(f"  k/u'^2 {ck} form {form}: round/plane disk {r['rp_disk']:.2f} DNS {r['rp_dns']:.2f}; "
                 f"S disk {r['round wake disk']['qin'][2]:.3f} DNS {r['round wake DNS']['qin'][2]:.3f}")

    # ---------------------------------------------------------------- resolution check
    emit("")
    emit("== Resolution check: wake grid 4001 -> 2001, jet grid 400 -> 800 ==")
    r2, *_ = screen(flows(2001, 800), "n2001/800", verbose=False)
    worst = 0.0
    for key in res:
        for q in ("wj", "rp_disk", "rp_dns", "Spj", "Srj"):
            a, b = res[key][q], r2[key][q]
            if np.isfinite(a) and np.isfinite(b):
                worst = max(worst, abs(b / a - 1))
            emit(f"  form {key[0]} C x{key[1]} {q:8s} {a:.4f} / {b:.4f}") if key[1] == 1.0 else None
    emit(f"largest relative change of the screened quantities: {100*worst:.2f}% (criterion 2%)")

    # ---------------------------------------------------------------- verdict
    emit("")
    emit("== Decisive criterion (plane-wake calibration, central C, q input for the round wake) ==")
    verdict = {}
    for form in ("A", "B"):
        r = res[(form, 1.0)]
        c1 = TARGET["wj"][0] <= r["wj"] <= TARGET["wj"][1]
        c2 = all(TARGET["rp"][0] <= r[k] <= TARGET["rp"][1] for k in ("rp_disk", "rp_dns"))
        c3 = bool(r["plane jet"]["roots"])
        verdict[form] = c1 and c2 and c3
        emit(f"form {form}: (1) wake/plane jet {r['wj']:.3f} in 0.55-1.05: {c1}; (2) round/plane disk "
             f"{r['rp_disk']:.2f}, DNS {r['rp_dns']:.2f} in 2.6-9.4: {c2}; (3) plane-jet root exists: {c3} "
             f"-> {'PASS' if verdict[form] else 'FAIL'}")
    OUT["verdict"] = verdict
    OUT["screen"] = {f"{k[0]}|{k[1]}": {kk: (vv if not isinstance(vv, dict) else vv) for kk, vv in v.items()}
                     for k, v in res.items()}
    OUT["calibration"] = dict(a1_A=a1p, C_A=Cp, C_B=CB)
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
