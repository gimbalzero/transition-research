"""Result 101: R99's Couette core share on tabulated Lee-Moser dissipation at Re_tau 501 (source vs Reynolds number).

Frozen setup: reports/turbmom_results/R101.md. Assumption test of ledger #2; no rule is proposed.
Runs DEF / R1 / R2 / ORA exactly as R99/R100 (imported unchanged) on the Lee & Moser (2018) plane Couette case
(100pi box primary; 20pi box as declared sensitivity), plus SWAP: LM501's mean and target with Pirozzoli-509's
Lam_DNS in R2. Means, stresses and k budget come from the same run and u_tau: no unit conversion.
"""
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r100_couette_tabulated as R100  # noqa: E402

R99, R98 = R100.R99, R100.R98
A_LEN = R100.A_LEN
GRIDS = (800, 1600)
LM = ROOT / "data" / "couette_dns_lee_moser2018"
RUNS = ("DEF", "R1", "R2", "ORA")
PROF = R100.PROF
LINES = []


def out(s=""):
    print(s)
    LINES.append(s)


def lm_case(box):
    f = lambda kind: LM / (f"LM_Couette_R0500_{box}_{kind}.txt" if kind.endswith("stdev") else f"LM_Couette_R0500_{box}_{kind}_prof.txt")
    mean = np.loadtxt(f("mean"), comments="%")
    fl = np.loadtxt(f("vel_fluc"), comments="%")
    bud = np.loadtxt(f("RSTE_k"), comments="%")
    head = f("mean").read_text().splitlines()
    u_tau = float(next(ln for ln in head if "u_tau =" in ln).split("=")[1])
    re_tau = float(next(ln for ln in head if "Re_tau =" in ln).split("=")[1])
    eta, yp, U, dU = mean[:, 0], mean[:, 1], mean[:, 2], mean[:, 3]
    k = fl[:, 8]
    uv = fl[:, 5]
    beta, eps = bud[:, 0], bud[:, 7]
    sfl = np.loadtxt(f("vel_fluc_stdev"), comments="%")
    sbud = np.loadtxt(f("RSTE_k_stdev"), comments="%")
    s_uv = np.abs(sfl[:, 5]) / np.maximum(np.abs(uv), 1e-30)
    s_eps = np.abs(sbud[:, 7]) / np.maximum(np.abs(eps), 1e-30)
    sig = np.sqrt((0.75 * s_uv) ** 2 + (0.25 * s_eps) ** 2)          # relative sigma of Lam_DNS (gate fix 6)
    retau_fr, b, lam, nut_h, ka, kb = R98.active_length(eta, yp, k, np.abs(uv), dU, beta, eps)
    lam_u, lam_dns, _ = R98.oracle_from(b, lam)
    target = 1.0 / u_tau            # U_c+ = half the wall-speed difference (walls at +-1) in wall units
    tgt_ok = abs(U[-1] / target - 1.0) <= 1e-3
    keep = np.isin(beta, b)
    sig_b = sig[keep]
    lam_u_p, lam_dns_p, _ = R98.oracle_from(b, lam * (1 + sig_b))
    lam_u_m, lam_dns_m, _ = R98.oracle_from(b, lam * (1 - sig_b))
    c = dict(geom="couette", retau=re_tau, lam_u=lam_u, lam_dns=lam_dns, beta=b, lam=lam, nut=nut_h, ka=ka, kd=kb,
             target=target, target_label="U_c+ = 1/u_tau", lam_dns_p=lam_dns_p, lam_dns_m=lam_dns_m)
    core = (beta >= 0.3) & (beta <= 0.9)
    sc = (b >= 0.45)
    info = dict(u_tau=u_tau, re_tau=re_tau, retau_fr=retau_fr, last_eta=eta[-1], last_U=U[-1], tgt_ok=tgt_ok,
                sig_core=(float(sig_b[sc].min()), float(np.median(sig_b[sc])), float(sig_b[sc].max())),
                closure=float(np.max(np.abs(bud[core, 8]) / bud[core, 7])),
                prod=float(np.max(np.abs(bud[core, 2] / np.interp(beta[core], eta, np.abs(uv) * dU) - 1))))
    return c, info


def solve_set(c, tag, hdr):
    out(hdr)
    sols = {}
    for n in GRIDS:
        for name in RUNS:
            s = R100.solve_named(c, name, n)
            sols[(name, n)] = s
            R100.row(tag, name, n, s)
    ok = True
    for name in RUNS:
        a, b = sols[(name, 800)], sols[(name, 1600)]
        d = abs(a["cf"] / b["cf"] - 1)
        good = d <= 0.001 and a["r"]["converged"] and b["r"]["converged"]
        ok &= good
        out(f"{tag:12s} {name:4s} C_f change n800/1600 (tol 0.1%) {100 * d:6.3f}%  {'converged' if good else 'UNCONVERGED'}")
    return {nm: sols[(nm, 1600)]["err"] for nm in RUNS}, ok


def main():
    t0 = time.time()
    R100.out = out  # route R100's row printer into this log
    out("Result 101: R99 Couette core share on tabulated Lee-Moser dissipation, Re_tau 501 (frozen setup, "
        "reports/turbmom_results/R101.md)")
    hdr = (f"{'case':12s} {'run':4s} {'n':>5s} {'vel+':>9s} {'C_f x1e3':>9s} {'err %':>7s} {'it':>5s} {'conv':>5s} "
           f"{'mask':>4s}")

    out("\nReproduction control: R99 construction, n 1600, must match R99's log within 0.1 point")
    allc = R98.cases()
    rep_ok = True
    for (tag, name), ref in R100.R99_REF.items():
        s = R100.solve_named(allc[tag], name, 1600)
        d = s["err"] - ref
        ok = abs(d) <= 0.1 and bool(s["r"]["converged"])
        rep_ok &= ok
        out(f"{tag:12s} {name:4s} {s['err']:+7.2f}  R99 {ref:+7.2f}  diff {d:+6.3f}  {'ok' if ok else 'FAIL'}")
    out(f"reproduction control passed: {rep_ok}")
    if not rep_ok:
        out("VERDICT: INCONCLUSIVE (reproduction control failed)")
        Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")
        return

    res, status = {}, {}
    cases = {}
    for box, tag in (("100PI", "lm501"), ("020PI", "lm501-20pi")):
        c, info = lm_case(box)
        cases[tag] = c
        out(f"\n{tag}: Re_tau {info['re_tau']:.3f} (header), {info['retau_fr']:.3f} (friction_reynolds); "
            f"target U_c+ = 1/u_tau = {c['target']:.4f}; last data row y/delta {info['last_eta']:.4f} U+ "
            f"{info['last_U']:.4f}")
        out(f"{tag}: core (y/delta 0.3-0.9) max |balance|/eps {info['closure']:.4f}; "
            f"max |P_budget/(-uv dU/dy) - 1| {info['prod']:.2e}")
        out(f"{tag}: target check (last row within 0.1% of 1/u_tau): {info['tgt_ok']}; sigma_Lam/Lam at y/h >= 0.45 "
            "min/median/max " + " ".join(f"{v:.4f}" for v in info["sig_core"]))
        E, ok = solve_set(c, tag, hdr)
        for sgn, key in (("+", "lam_dns_p"), ("-", "lam_dns_m")):
            s = R100.solve_named(dict(c, lam_dns=c[key]), "R2", 1600)
            E["R2" + sgn] = s["err"]
            R100.row(tag, "R2" + sgn, 1600, s)
        res[tag] = E
        status[tag] = ok and info["tgt_ok"]

    # SWAP: LM501 mean and target, Pirozzoli-509's Lam_DNS in R2 (reported, not gated)
    sw = dict(cases["lm501"])
    sw["lam_dns"] = allc["couette509"]["lam_dns"]
    out("\nSWAP (reported, not gated): lm501 mean/target, Pirozzoli-509 Lam_DNS in R2")
    out(hdr)
    swE = {}
    for name in ("R1", "R2"):
        s = R100.solve_named(sw, name, 1600)
        swE[name] = s["err"]
        R100.row("swap", name, 1600, s)

    out("\nLam_DNS/(a y), a = 2 LW7 (PCHIP of budget-grid values)")
    out("y/h                        " + " ".join(f"{x:6.2f}" for x in PROF))
    for tag, c in (("lm501 (LM 100pi)", cases["lm501"]), ("lm501-20pi (LM 20pi)", cases["lm501-20pi"]),
                   ("couette509 (Pirozzoli)", allc["couette509"])):
        out(f"{tag:26s} " + " ".join(f"{v:6.3f}" for v in c["lam_dns"](PROF) / (A_LEN * PROF)))

    out("\nAll numbers at n 1600 (drag error %), with R99's Pirozzoli-509 values")
    out(f"{'run':4s} {'lm501':>7s} {'20pi':>7s} {'R99 509':>8s}")
    for nm in RUNS:
        out(f"{nm:4s} {res['lm501'][nm]:+7.2f} {res['lm501-20pi'][nm]:+7.2f} {R100.R99_RUNS['couette509'][nm]:+8.2f}")
    for tag in ("lm501", "lm501-20pi"):
        E = res[tag]
        out(f"{tag:12s} cap share DEF - R1 {E['DEF'] - E['R1']:+6.2f}  R2 - R1 {E['R2'] - E['R1']:+6.2f}  "
            f"R2 - ORA {E['R2'] - E['ORA']:+6.2f}")
    out(f"swap         R2 - R1 {swE['R2'] - swE['R1']:+6.2f}  (R99 509: {R100.R99_CORE['couette509']:+.2f})")

    def band(E, r2="R2"):
        d_r1, d_ora = E[r2] - E["R1"], E[r2] - E["ORA"]
        if abs(d_ora) <= 1.0 and d_r1 >= 2.4:
            return "REPRODUCED AT MATCHED RE"
        if d_r1 < 1.5:
            return "NOT REPRODUCED AT MATCHED RE"
        return "MIXED"

    E = res["lm501"]
    out(f"lm501 measurement spread: R2 - R1 with Lam_DNS(1+sigma) {E['R2+'] - E['R1']:+6.2f}, "
        f"with Lam_DNS(1-sigma) {E['R2-'] - E['R1']:+6.2f}")
    b100, b20 = band(E), band(res["lm501-20pi"])
    bands_sig = {band(E, "R2+"), band(E, "R2-"), b100}
    out(f"\nDecisive (lm501 100pi, n 1600): band {b100}; at +-sigma {sorted(bands_sig)}; "
        f"20pi sensitivity band {b20} (usable: {status['lm501-20pi']})")
    out(f"reproduction control passed: {rep_ok}; lm501 converged and target check: {status['lm501']}")
    if not status["lm501"]:
        verdict = "INCONCLUSIVE"
    elif len(bands_sig) > 1:
        verdict = f"MIXED (within measurement spread: {sorted(bands_sig)})"
    elif status["lm501-20pi"] and b100 != b20:
        verdict = f"MIXED (box-sensitive: 100pi {b100}, 20pi {b20})"
    else:
        verdict = b100 + ("" if status["lm501-20pi"] else " (20pi sensitivity unavailable)")
    out(f"VERDICT: {verdict}")
    print(f"elapsed {time.time() - t0:.1f} s", file=sys.stderr)
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
