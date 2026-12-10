"""Result 62: Result 61's blind held-out tests (a) round-jet profiles vs Hussein, Capp & George 1994, (b) the plane-wake
stress shape vs Moser, Rogers & Ewing 1998 and S vs Wygnanski et al. 1986, (c) the mixing-layer momentum-thickness
growth vs Rogers & Moser 1994, scored for the transported closures of turbmom_r62_wakes.py with Result 61's
definitions (validation/turbmom_unify_r61.py). Test (b) reads the plane-wake solutions from turbmom_r62_wakes.json.

    .venv/bin/python -I validation/turbmom_r62_heldout.py -> .log and .json alongside
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r62_jobs as J  # noqa: E402

NAMES = ("principle", "r50", "r53", "r54", "komega", "sa")
NS = (1001, 2001)
HS = (1e-3, 5e-4)
MIXG = ((801, 0.01), (1601, 0.005))
MIXH = (1201, 2401)
RS = (0.0, 0.6, 0.9)
BRACKET = 49.0


def good(r):
    return np.isfinite(r["S"]) and r["S"] < BRACKET


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    jobs = [("sim", nm, "round_jet", n) for nm in NAMES for n in NS]
    jobs += [("hsig", "round_jet", J.HSIG_LAM, h) for h in HS]
    jobs += [("mix", nm, r, n, d) for nm in NAMES for r in RS for n, d in MIXG]
    jobs += [("mixh", r, n) for r in RS for n in MIXH]
    cost = {"mix": 0, "sim": 1, "hsig": 2, "mixh": 3}
    with Pool(4) as pool:
        R = dict(pool.imap_unordered(J.run, sorted(jobs, key=lambda j: (cost[j[0]], -j[-1] if j[0] == "sim" else 0))))
    out = {}

    emit("HELD-OUT (a): ROUND JET PROFILES vs Hussein, Capp & George 1994 LDA (eta = r/(x - x0)); similarity form, n 2001"
         " (H-sigma h 5e-4); nu_t = S w/|f'| from momentum")
    d = np.genfromtxt(J.HCG, delimiter=",", names=True)
    emit("  eta              " + " ".join(f"{x:7.3f}" for x in J.ETA_U))
    emit("  U/Uc data        " + " ".join(f"{float(np.interp(x, d['eta'], d['U_Uc'])):7.3f}" for x in J.ETA_U))
    rows = [(nm, R[("sim", nm, "round_jet", 1001)], R[("sim", nm, "round_jet", 2001)]) for nm in NAMES]
    rows.append(("hsig", R[("hsig", "round_jet", J.HSIG_LAM, HS[0])], R[("hsig", "round_jet", J.HSIG_LAM, HS[1])]))
    tab = []
    for nm, r1, r2 in rows:
        lab = J.LABEL[nm] if nm != "hsig" else "H-sigma lam 7.36"
        if not good(r2):
            emit(f"  {lab:24s} no bounded solution (S {r2['S']:.3g})"); continue
        st = "" if (r2["conv"] or r2["drift"] < 0.01) else "*"
        q, qm = r2["prof"]["own"], r2["prof"]["matched"]
        a1 = qm["dU"] <= 0.05
        a2 = abs(q["uv_peak"] / 0.0209 - 1) <= 0.15 and abs(q["eta_peak"] / 0.065 - 1) <= 0.20
        a3 = abs(q["nut_mean"] / 0.0029 - 1) <= 0.20
        emit(f"  {lab:24s} S {r1['S']:.4f}/{r2['S']:.4f}{st} (n1001/n2001; range 0.086-0.102)")
        emit("     U/Uc matched    " + " ".join(f"{v:7.3f}" for v in qm["U"]) + f"   max |dU| {qm['dU']:.3f}: a1 {a1}")
        emit(f"     -uv/Uc^2 peak {q['uv_peak']:.4f} at eta {q['eta_peak']:.3f} ({100 * (q['uv_peak'] / 0.0209 - 1):+.0f}%, "
             f"eta {100 * (q['eta_peak'] / 0.065 - 1):+.0f}%): a2 {a2};  nu_t/(Uc(x-x0)) at eta 0.02/0.04/0.06/0.08/0.10 "
             + " ".join(f"{v:.5f}" for v in q["nut"]) + f", mean {q['nut_mean']:.5f} ({100 * (q['nut_mean'] / 0.0029 - 1):+.0f}%): a3 {a3}")
        out[nm] = dict(a=dict(S=r2["S"], conv=r2["conv"] or r2["drift"] < 0.01, a1=a1, a2=a2, a3=a3, prof=r2["prof"]))
        tab.append((lab, a1, a2, a3))
    emit("  data: peak 0.0209 at eta 0.065; nu_t 0.00282/0.00296/0.00289 at eta 0.02/0.06/0.10, mean 0.00292")

    emit()
    emit("HELD-OUT (b): PLANE WAKE vs Moser, Rogers & Ewing 1998 (peak -uv/(U0^2 beta) 0.23-0.27 at y/b 0.40-0.50) and"
         " Wygnanski et al. 1986 (S 0.072-0.103); from turbmom_r62_wakes.json (similarity n 2001 / H-sigma h 5e-4;"
         " march S where the similarity solution is not converged)")
    W = json.loads((ROOT / "validation" / "turbmom_r62_wakes.json").read_text())
    for nm in NAMES + ("hsig",):
        if nm == "hsig":
            r = W["hsig"][str(J.HSIG_LAM)]["pw"][-1]; lab = "H-sigma lam 7.36"; Sb = r["S"]; src = "sim"
        else:
            r = W["sim"][nm]["pw"][1]; lab = J.LABEL[nm]
            okp = W["sim"][nm]["ok"][0]
            Sb, src = (r["S"], "sim") if okp else (W["wm"][nm]["pw"][1]["S"], "march")
        if not good(r):
            emit(f"  {lab:24s} similarity: no bounded solution; S ({src}) {Sb:.4f}: b2 {0.072 <= Sb <= 0.103}"); continue
        pk, yb = r["prof"]["peak"], r["prof"]["y_b"]
        b1 = 0.23 <= pk <= 0.27 and 0.40 <= yb <= 0.50; b2 = 0.072 <= Sb <= 0.103
        emit(f"  {lab:24s} peak {pk:.3f} at y/b {yb:.3f}: b1 {b1};   S ({src}) {Sb:.4f}: b2 {b2}")
        out.setdefault(nm, {})["b"] = dict(peak=pk, y_b=yb, b1=b1, S=Sb, b2=b2)

    emit()
    emit("HELD-OUT (c): MIXING LAYER r_m = S delta_m/(y09 - y01) vs Rogers & Moser 1994 (0.014 DNS; 0.014-0.022 experiments);"
         " marched (scorecard n 801/dx 0.01, refined n 1601/dx 0.005); H-sigma similarity form n 1201/2401")
    for nm in NAMES + ("hsig",):
        lab = J.LABEL[nm] if nm != "hsig" else "H-sigma lam 7.36"
        parts = []; res = {}
        for r in RS:
            if nm == "hsig":
                a, b = R[("mixh", r, MIXH[0])], R[("mixh", r, MIXH[1])]
            else:
                a, b = R[("mix", nm, r, *MIXG[0])], R[("mix", nm, r, *MIXG[1])]
            res[r] = (a, b)
            parts.append(f"r={r:g}: S {a['S']:.4f}/{b['S']:.4f} r_m {a.get('rm', np.nan):.4f}/{b.get('rm', np.nan):.4f}")
        a, b = res[0.9]
        conv = np.isfinite(b["S"]) and abs(b["S"] / a["S"] - 1) <= 0.02
        c1 = bool(np.isfinite(b.get("rm", np.nan)) and 0.014 <= b["rm"] <= 0.022)
        emit(f"  {lab:24s} " + "   ".join(parts))
        emit(f"  {'':24s} c1 (r = 0.9, finest: r_m {b.get('rm', np.nan):.4f}): {c1}   grid-converged (2%): {conv}"
             + (f"   ERROR {b['error']}" if "error" in b else ""))
        out.setdefault(nm, {})["c"] = dict(rm=b.get("rm"), S=b["S"], c1=c1, conv=conv,
                                           all={str(r): [res[r][0].get("rm"), res[r][1].get("rm")] for r in RS})
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))
