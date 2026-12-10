"""Result 81, step 1 (a priori, data only): bounded / local-stress pressure-gradient forms of the damping, screened
on the Bobke et al. (2017) APG LES profiles before any solve.

For each station: l_DNS = sqrt(-uv)/|dU/dy| (wall units) against the principle's
   l+ = kappa y+ (1 - exp(-y+ sqrt(t_D)/A_eff)) min(tau^p, 1 - y/(c delta99))
with the measured total stress tau = dU+/dy+ - uv+ (as in Result 73, step 1). The forms change only the damping:
   F0 principle            t_D = tau(y),                           A_eff = A
   F1 Kays-Crawford (R73)  t_D = tau(y),                           A_eff = A/(1 + 20.59 p+)          (p+ > 0)
   F2 Cebeci-Smith         t_D = tau(y),                           A_eff = A/sqrt(1 + 11.8 p+)       (p+ > 0)
   F3 edge stress          t_D = max(tau(y), tau(y_e)) for y+ < y_e+ = A (the principle's own A), else tau(y)
                           (no new constant; the stress the sublayer eddies see at the sublayer edge)
   F4 Nickels (2004)       A_eff = A y_c+(p+)/y_c+(0),  p+ y_c^3 + y_c^2 = 12^2   (critical sublayer Reynolds number)
   F5 Kays-Moffat lag      F1 with p+ replaced by p+_eff, d p+_eff/dx+ = (p+ - p+_eff)/4000 from the march start x 347
p+ = nu (dp/dx)/u_tau^3 = -nu U_e dU_e/dx / u_tau^3 of the station.
Metrics per station: l_M/l_DNS at y+ 10, 20, 50, 100; E = mean |ln(l_M/l_DNS)| over y+ 10-100 (log-spaced);
a-priori inner velocity shift dU+(100) = int_0^100 [S(l_M) - S_DNS] dy+ at fixed stress, and the implied drag proxy
-2 dU+/U_e+ (%).  SELECTION (committed in R81.md): the form with the smallest mean E over the stations x < 1500
(x 700-1450, all five layers); stations x >= 1500 are reported but are held out of the choice.
Run: python3 validation/turbmom_apg_damping_apriori_r81.py   (writes .log and .json alongside; seconds)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.principle import CONST                  # noqa: E402

K = dict(CONST)
LOG = []
CASES = ("b1n", "b2n", "m13n", "m16n", "m18n")
FORMS = ("F0", "F1", "F2", "F3", "F4", "F5")
NAMES = dict(F0="principle", F1="Kays-Crawford linear (R73)", F2="Cebeci-Smith sqrt", F3="edge stress, y_e+ = A",
             F4="Nickels critical Re", F5="Kays-Moffat lag (C 4000) + KC")


def out(s=""):
    print(s); LOG.append(s)


def yc_nickels(pp):
    """p+ y^3 + y^2 = 144 (y_c+ = 12 at p+ = 0); smallest positive root."""
    if pp == 0:
        return 12.0
    r = np.roots([pp, 1.0, 0.0, -144.0])
    r = r[np.isreal(r)].real
    return float(np.min(r[r > 0]))


def l_form(form, yp, tau, eta, pp, ppeff):
    t = np.maximum(tau, 1e-12)
    A = K["A"]
    tD = t
    if form == "F1":
        A = A / (1 + 20.59 * max(pp, 0.0))
    elif form == "F2":
        A = A / np.sqrt(1 + 11.8 * max(pp, 0.0))
    elif form == "F3":
        te = float(np.interp(K["A"], yp, t))
        tD = np.where(yp < K["A"], np.maximum(t, te), t)
    elif form == "F4":
        A = A * yc_nickels(max(pp, 0.0)) / 12.0
    elif form == "F5":
        A = A / (1 + 20.59 * max(ppeff, 0.0))
    F = np.minimum(t ** K["p"], np.maximum(1 - eta / K["c"], 0.0))
    return K["kappa"] * yp * (1 - np.exp(-yp * np.sqrt(tD) / A)) * F


def S_of_l(l, tau):
    t = np.maximum(tau, 0.0)
    return 2 * t / (1 + np.sqrt(1 + 4 * l**2 * t))


def main():
    res = {}
    YQ = np.geomspace(10, 100, 25)
    out("Result 81 step 1: a-priori screen of pressure-gradient damping forms on the Bobke et al. (2017) APG LES")
    out("forms: " + "; ".join(f"{k} {v}" for k, v in NAMES.items()))
    out("columns: x, beta, p+, p+_eff(lag) | per form: E = mean|ln lM/lD| (y+ 10-100), lM/lD at y+ 10/50, drag proxy %")
    for case in CASES:
        d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
        x = d["x"].astype(float); nu = float(d["nu"][0]); ut = d["ut"].astype(float); Ue = d["Ue"].astype(float)
        pp_all = -nu * Ue * np.gradient(Ue, x) / ut**3
        # Kays-Moffat lag along x from the march start (x 347): d pe / dx+ = (p+ - pe)/4000, dx+ = dx u_tau/nu
        i0 = int(np.argmin(np.abs(x - 347.0)))
        pe = np.full_like(x, np.nan); pe[i0] = pp_all[i0]
        for i in range(i0 + 1, len(x)):
            dxp = (x[i] - x[i - 1]) * 0.5 * (ut[i] + ut[i - 1]) / nu
            pe[i] = pe[i - 1] + (1 - np.exp(-dxp / 4000.0)) * (pp_all[i] - pe[i - 1])
        out(f"--- {case}")
        for j, i in enumerate(d["idx"]):
            X = x[i]
            if X < 690 or X > 2310:
                continue
            y = d["y"][j].astype(float); u = d["U"][j].astype(float); uv = d["uv"][j].astype(float)
            yp = y * ut[i] / nu; Up = u / ut[i]; uvp = uv / ut[i]**2
            Sp = np.gradient(Up, yp); tau = Sp - uvp
            Re = d["delta99"][i] * ut[i] / nu
            m = (yp > 0) & (yp <= 1.3 * Re)
            yp, Up, uvp, Sp, tau = yp[m], Up[m], uvp[m], Sp[m], tau[m]
            eta = yp / Re
            with np.errstate(divide="ignore", invalid="ignore"):
                lD = np.sqrt(np.maximum(-uvp, 0.0)) / np.abs(Sp)
            ue = float(np.interp(d["delta99"][i], y, u)) / ut[i]
            rec = dict(case=case, x=float(X), beta=float(d["beta"][i]), pp=float(pp_all[i]), ppeff=float(pe[i]),
                       train=bool(X < 1500))
            line = f"x {X:6.0f} b {d['beta'][i]:5.2f} p+ {pp_all[i]:.4f} pe {pe[i]:.4f} |"
            w = yp <= 100
            for f in FORMS:
                lM = l_form(f, yp, tau, eta, pp_all[i], pe[i])
                r = np.interp(YQ, yp, lM / lD)
                E = float(np.mean(np.abs(np.log(r))))
                dU = float(np.trapezoid((S_of_l(lM, tau) - Sp)[w], yp[w]))
                rec[f] = dict(E=E, r10=float(r[0]), r20=float(np.interp(20, YQ, r)), r50=float(np.interp(50, YQ, r)),
                              r100=float(r[-1]), dU100=dU, drag=-200 * dU / ue)
                line += f" {f} {E:.3f} {r[0]:.2f}/{np.interp(50, YQ, r):.2f} {-200 * dU / ue:+5.1f}"
            out(line)
            res[f"{case}:{X:.0f}"] = rec
    out()
    out("SUMMARY (mean over stations).  train = x 700-1450 (selection set); held = x 1500-2300 (not used to choose)")
    best = None
    for f in FORMS:
        tr = [r[f] for r in res.values() if r["train"]]
        he = [r[f] for r in res.values() if not r["train"]]
        Et, Eh = np.mean([q["E"] for q in tr]), np.mean([q["E"] for q in he])
        r10 = np.mean([q["r10"] for q in tr]); r50 = np.mean([q["r50"] for q in tr])
        dr = np.mean([q["drag"] for q in tr]); drh = np.mean([q["drag"] for q in he])
        out(f"  {f} {NAMES[f]:<32s} E train {Et:.4f} held {Eh:.4f} | train lM/lD y+10 {r10:.3f} y+50 {r50:.3f} | "
            f"drag proxy train {dr:+6.2f}% held {drh:+6.2f}%")
        if f != "F0" and (best is None or Et < best[1]):
            best = (f, Et)
    out()
    out("Per-layer train E (m18n is the strongest-gradient layer):")
    for f in FORMS:
        out(f"  {f} " + " ".join(f"{c} {np.mean([r[f]['E'] for r in res.values() if r['train'] and r['case'] == c]):.3f}"
                                 for c in CASES))
    out(f"SELECTED (smallest train E among F1-F5): {best[0]} {NAMES[best[0]]} (E {best[1]:.4f})")
    Path(__file__).with_suffix(".json").write_text(json.dumps(res, indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
