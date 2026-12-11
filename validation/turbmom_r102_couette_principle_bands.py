"""Result 102 (assumption test P1): exact band attribution of the principle's plane Couette drag deficit.

Reservation: reports/turbmom_results/R102.md (frozen at bd1f391). With tau = 1 the principle's
S = (sqrt(1 + 4 l^2) - 1) / (2 l^2), l = kappa y+ (1 - exp(-y+/A)), is local, so the centre-velocity error is
the sum of band end-point differences [U_model]_band - [U_DNS]_band.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402
from turbmom.data import load_all  # noqa: E402
from turbmom.principle import CONST  # noqa: E402
from turbmom.rans1d import grid  # noqa: E402

LM = ROOT / "data/couette_dns_lee_moser2018"
SCORECARD_K = {"couette170": -3.5, "couette258": -3.9, "couette509": -7.0, "couette989": -6.3,
               "couette1033": -5.5, "couette1975": -2.7}      # validation/turbmom_scorecard_k.log, Principle
BANDS = ("B1 y+<30", "B2 30<=y+, y/h<0.2", "B3 0.2<=y/h<0.5", "B4 0.5<=y/h<=1")


def out(s=""):
    print(s, flush=True)


def model_U(yp):
    k, A = CONST["kappa"], CONST["A"]
    l = k * yp * (1.0 - np.exp(-yp / A))
    l2 = np.maximum(l * l, 1e-300)
    S = np.where(l2 < 1e-12, 1.0 - l2, (np.sqrt(1.0 + 4.0 * l2) - 1.0) / (2.0 * l2))
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
    return U


def analyse(name, re_tau, yd, Ud, uc_dns, n):
    yp = grid(re_tau, n=n)
    Um = model_U(yp)
    edges = [0.0, 30.0, 0.2 * re_tau, 0.5 * re_tau, re_tau]
    um = np.interp(edges, yp, Um)
    ud = np.interp(edges, yd, Ud)
    ud[-1] = uc_dns
    dub = np.diff(um) - np.diff(ud)
    duc = Um[-1] - uc_dns
    err = (uc_dns / Um[-1]) ** 2 - 1.0
    return dict(name=name, re=re_tau, dub=dub, duc=duc, err=err, ucm=Um[-1], ucd=uc_dns, yp=yp, Um=Um)


def lm_case():
    f = LM / "LM_Couette_R0500_100PI_mean_prof.txt"
    head = f.read_text().splitlines()
    u_tau = float(next(ln for ln in head if "u_tau =" in ln).split("=")[1])
    re_tau = float(next(ln for ln in head if "Re_tau =" in ln).split("=")[1])
    a = np.loadtxt(f, comments="%")
    return re_tau, a[:, 1], a[:, 2], 1.0 / u_tau


def row(r):
    sh = r["dub"] / r["duc"]
    pts = -2.0 * r["dub"] / r["ucm"] * 100
    return sh, pts


def main():
    out("Result 102: band attribution of the principle's plane Couette drag deficit (assumption P1)")
    out(f"constants kappa {CONST['kappa']} A {CONST['A']}; bands: " + "; ".join(BANDS))
    cases = []
    for q in load_all():
        if q.geometry == "couette":
            cases.append((q.name, q.Re_tau, q.yp, q.U, q.U[-1], q.source))
    re_lm, y_lm, U_lm, uc_lm = lm_case()
    cases.append(("LM501_100pi", re_lm, y_lm, U_lm, uc_lm, "Lee & Moser (2018), 100pi box"))

    out("\nControls C1 (analytic vs sigma.parallel closure 'principle') and C2 (drag error vs scorecard K)")
    ok_all = True
    res = {}
    for name, re, yd, Ud, ucd, src in cases:
        r = analyse(name, re, yd, Ud, ucd, 600)
        r2 = analyse(name, re, yd, Ud, ucd, 1200)
        yp = r["yp"]
        s = SG.parallel(yp, np.ones_like(yp), 1.0, "symmetry", None, closure="principle")
        c1 = abs(s["U"][-1] / r["ucm"] - 1.0)
        sc = SCORECARD_K.get(name)
        c2 = None if sc is None else abs(100 * r["err"] - sc)
        sumok = abs(r["dub"].sum() - r["duc"]) < 1e-9
        c3 = np.max(np.abs(r2["dub"] - r["dub"]))
        c3tol = max(0.02 * abs(r["duc"]), 0.01)
        ok = c1 <= 1e-3 and (c2 is None or c2 <= 0.2 + 0.05) and sumok and c3 <= c3tol
        ok_all &= ok
        res[name] = (r, src)
        out(f"  {name:12s} Re_tau {re:7.1f}  U_c+ model {r['ucm']:.3f} DNS {ucd:.3f}  drag err {100*r['err']:+.2f}%"
            f"  C1 {c1:.1e}  C2 {'n/a' if c2 is None else f'{c2:.2f}pt (scorecard {sc:+.1f}, 1 dp)'}"
            f"  sum {'ok' if sumok else 'FAIL'}  C3 max|d| {c3:.4f} (tol {c3tol:.3f})  {'OK' if ok else 'FAIL'}")
    out(f"controls: {'ALL PASS' if ok_all else 'FAILURE'}")

    out("\nBand contributions dU_b (U+; positive = model velocity rise too large = drag too low)")
    out("| case | source | Re_tau | dU_c+ | " + " | ".join(BANDS) + " |")
    out("|---|---|---|---|" + "---|" * 4)
    for name, (r, src) in res.items():
        out(f"| {name} | {src} | {r['re']:.0f} | {r['duc']:+.3f} | " + " | ".join(f"{d:+.3f}" for d in r["dub"]) + " |")
    out("\nShares dU_b/dU_c+ and linearised drag points (-2 dU_b/U_c,model x 100)")
    out("| case | " + " | ".join(BANDS) + " |")
    out("|---|" + "---|" * 4)
    for name, (r, src) in res.items():
        sh, pts = row(r)
        out(f"| {name} | " + " | ".join(f"{s:+.2f} ({p:+.2f} pt)" for s, p in zip(sh, pts)) + " |")

    out("\nVerdict (frozen thresholds, Re_tau ~500: couette509 Pirozzoli and LM501_100pi)")
    v = []
    for name in ("couette509", "LM501_100pi"):
        sh, _ = row(res[name][0])
        if sh[3] >= 0.5:
            v.append("CORE")
        elif sh[1] + sh[2] >= 0.5:
            v.append("LOG")
        elif sh[0] >= 0.5:
            v.append("WALL")
        else:
            v.append("MIXED")
        out(f"  {name}: B1 {sh[0]:+.2f} B2 {sh[1]:+.2f} B3 {sh[2]:+.2f} B4 {sh[3]:+.2f} -> {v[-1]}")
    verdict = v[0] if v[0] == v[1] else "MIXED"
    out(f"VERDICT: {verdict}" + ("" if v[0] == v[1] else f" (sources disagree: {v[0]} vs {v[1]})"))
    b4 = {n: res[n][0]["dub"][3] for n in res}
    out("Re trend of B4 (U+): " + ", ".join(f"{n} {d:+.3f}" for n, d in b4.items()))
    ref = b4["couette509"]
    within = all(abs(b4[n] / ref - 1) <= 0.4 for n in ("couette989", "couette1033", "couette1975")) if ref else False
    out(f"B4 roughly constant (+-40% of the 509 value) from 509 to 1975: {within}")


if __name__ == "__main__":
    main()
