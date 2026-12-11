"""Result 98: Couette oracle. Is the Couette friction deficit a length problem or an energy-transport problem?

Setup frozen in reports/turbmom_results/R98.md (judge gate 3: FROZEN WITH LIMITS) before this script existed.
Solver: src/turbmom/cpflow.py, D7 closure. Oracle (cpflow.solve(oracle=...)) replaces the whole dissipation length:
    Lam(y) = D(y*) [ (1 - w) 2.86 y + w Lam_DNS(y) ],  w = 0 (y/h <= 0.05), (y/h - 0.05)/0.05, 1 (y/h >= 0.10)
    Lam_DNS = C_D k_a^1.5/eps,  k_a = sqrt(2 nu_t eps/(C C_D)) (D35, F = 2),  nu_t = |uv|/(dU/dy)
eps from validation/turbmom_wall_budget_dns.py (pirozzoli_couette_cases(1), lee_moser_cases), on the budget grid at
stride 1 (mean quantities interpolated onto it), PCHIP in y/h, mirrored about mid-gap; channel: Lam_DNS held at its
y/h = 0.90 value beyond 0.90. Driven at the computed friction Reynolds number (friction_reynolds of that script).
Metric: drag error % = (C_f,model/C_f,DNS - 1) x 100; Couette C_f = 2/U_c+^2 (scorecard convention: DNS U_c+ = last
row of the DNS file as loaded by turbmom.data), channel C_f = 2/U_b+^2 (U_b+ from LM_Channel_1000_mean_prof.dat).
Grids n = 800/1600, yp1 = 0.3, ret = Re_tau. Decisive cases: Couette 509, 989 and channel 1000 (control).
"""
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_wall_budget_dns as M  # noqa: E402
from turbmom import cpflow as CP  # noqa: E402
from turbmom.data import load_all  # noqa: E402

C, CD = 0.1374, 0.8371
LOG_LAYER = 2.86
GRIDS = (800, 1600)
TOL_BAND = 3.0           # +-3% (scorecard DNS band)
TREAT = 2.4              # Result 94 treatment difference: smaller margins are "not distinguishable"
DIAG_PTS = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
LINES = []


def out(s=""):
    LINES.append(s)
    print(s)


def active_length(eta, yplus, k, tau, shear, beta, eps):
    """Lam_DNS/h on the budget grid beta (y/h): mean quantities interpolated onto it."""
    retau = M.friction_reynolds(eta, yplus)
    tau_b, shear_b, k_b = (np.interp(beta, eta, q) for q in (tau, shear, k))
    ok = (beta > 0) & (eps > 0) & (tau_b > 0) & (shear_b > 0)
    nut = tau_b[ok] / shear_b[ok]                       # wall units
    ka = np.sqrt(2.0 * nut * eps[ok] / (C * CD))
    lam = CD * ka**1.5 / eps[ok] / retau                # half-gap units
    return retau, beta[ok], lam, nut / retau, ka, k_b[ok]


def oracle_from(beta, lam, hold=None):
    """PCHIP in y/h, mirrored about mid-gap; optional hold of Lam_DNS beyond y/h = hold."""
    x = np.concatenate([beta, 2.0 - beta[::-1]]); v = np.concatenate([lam, lam[::-1]])
    x, i = np.unique(x, return_index=True); v = v[i]
    f = PchipInterpolator(x, v, extrapolate=False)
    lam_hold = float(f(hold)) if hold is not None else None

    def lam_dns(y):
        y = np.asarray(y, float)
        yy = np.minimum(y, hold) if hold is not None else y
        return f(np.clip(yy, x[0], x[-1]))

    def lam_u(y):
        y = np.asarray(y, float)
        w = np.clip((y - 0.05) / 0.05, 0.0, 1.0)
        dns = np.where(w > 0, lam_dns(np.maximum(y, 0.05)), 0.0)
        return (1 - w) * LOG_LAYER * y + w * dns
    return lam_u, lam_dns, lam_hold


def cases():
    """name -> dict(geometry, Re_tau, oracle pieces, DNS diagnostics, target)."""
    prof = {q.name: q for q in load_all()}
    res = {}
    for (name, mean, bud), tag in zip(M.pirozzoli_couette_cases(1), ("couette170", "couette258", "couette509",
                                                                      "couette989")):
        eta, yplus, k, tau, shear = mean
        retau, beta, lam, nut_h, ka, kb = active_length(eta, yplus, k, tau, shear, bud[0], bud[1])
        lam_u, lam_dns, _ = oracle_from(beta, lam)
        p = prof[tag]
        res[tag] = dict(geom="couette", src=name, retau=retau, lam_u=lam_u, lam_dns=lam_dns, beta=beta, lam=lam,
                        nut=nut_h, ka=ka, kd=kb, target=float(p.U[-1]), target_label="U_c+ (DNS last row)",
                        target_alt=float(p.U[-1]), data_retau=float(p.Re_tau), decisive=tag in ("couette509",
                                                                                                 "couette989"))
    for name, mean, bud in M.lee_moser_cases():
        if "1000" not in name:
            continue
        eta, yplus, k, tau, shear = mean
        retau, beta, lam, nut_h, ka, kb = active_length(eta, yplus, k, tau, shear, bud[0], bud[1])
        lam_u, lam_dns, lam_hold = oracle_from(beta, lam, hold=0.90)
        U = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat",
                       comments="%")[:, 2]
        ub_trunc = float(np.trapezoid(U, yplus) / retau)                   # data end at y+ 997.4
        ub = float(np.trapezoid(np.append(U, U[-1]), np.append(yplus, retau)) / retau)   # dU/dy = 0 to centre
        res["channel1000"] = dict(geom="channel", src=name, retau=retau, lam_u=lam_u, lam_dns=lam_dns, beta=beta,
                                  lam=lam, nut=nut_h, ka=ka, kd=kb, target=ub, target_alt=ub_trunc,
                                  target_label="U_b+ (LM, to centre)", lam_hold=lam_hold, decisive=True)
    return res


def solve(c, n, oracle):
    rt = c["retau"]
    kw = dict(n=n, ret=rt, yp1=0.3, oracle=c["lam_u"] if oracle else None)
    if c["geom"] == "couette":
        r = CP.solve(rt, mode="tau", U0=0.0, U2=0.0, G=0.0, T1=1.0, **kw)
        vel = float(r["U"][-1, 0]) / 2.0 / np.sqrt(r["tw1"])          # U_c+ = half the wall-speed difference
    else:
        r = CP.solve(rt, mode="G", U0=0.0, U2=0.0, G=1.0, **kw)
        vel = float(r["Ub"][0]) / np.sqrt(r["tw1"])                    # U_b+
    err = 100.0 * ((c["target"] / vel) ** 2 - 1.0)
    return dict(r=r, vel=vel, cf=2.0 / vel**2, err=err, retau_model=rt * np.sqrt(r["tw1"]))


def main():
    t0 = time.time()
    out("Result 98: Couette oracle (frozen setup, reports/turbmom_results/R98.md)")
    out(f"D7: C {C}, C_D {CD}, log-layer dissipation length {LOG_LAYER} y; cpflow kappa 0.401, A 25.2")
    allc = cases()
    out("\nDNS active dissipation length Lam_DNS/h (D35, F = 2) and targets")
    out("y/h                 " + " ".join(f"{x:6.2f}" for x in np.r_[0.05, DIAG_PTS, 0.98]))
    for tag, c in allc.items():
        lam = c["lam_dns"](np.r_[0.05, DIAG_PTS, 0.98])
        out(f"{tag:14s} Lam/h " + " ".join(f"{v:6.3f}" for v in lam))
        out(f"{'':14s} Lam/y " + " ".join(f"{v:6.3f}" for v in lam / np.r_[0.05, DIAG_PTS, 0.98]))
    for tag, c in allc.items():
        extra = f"; Lam_DNS held at {c['lam_hold']:.4f} h beyond y/h 0.90" if "lam_hold" in c else ""
        alt = (f"; integral to data end only {c['target_alt']:.4f}" if c["geom"] == "channel"
               else f"; turbmom.data Re_tau {c['data_retau']:.3f}")
        out(f"{tag:14s} {c['src']}: computed Re_tau {c['retau']:.3f}; budget points {len(c['beta'])} "
            f"(y/h {c['beta'][0]:.4f}-{c['beta'][-1]:.4f}); target {c['target_label']} {c['target']:.4f}{alt}{extra}")

    out("\nSolves (cpflow, yp1 0.3, ret = Re_tau).  err = drag error %; conv = stop test met; grid = |C_f,800/C_f,1600 - 1|")
    out(f"{'case':14s} {'length':8s} {'n':>5s} {'Re_tau':>8s} {'vel+':>9s} {'C_f x1e3':>9s} {'err %':>7s} "
        f"{'it':>5s} {'conv':>5s} {'mask':>4s}")
    sols = {}
    for tag, c in allc.items():
        for length in ("D7", "oracle"):
            for n in GRIDS:
                s = solve(c, n, length == "oracle")
                sols[(tag, length, n)] = s
                r = s["r"]
                out(f"{tag:14s} {length:8s} {n:5d} {s['retau_model']:8.2f} {s['vel']:9.4f} {1e3 * s['cf']:9.5f} "
                    f"{s['err']:7.2f} {r['it']:5d} {str(bool(r['converged'])):>5s} {r['mask_off']:4d}")
                if not r["converged"]:
                    out(f"   not converged: last 20 residuals {r['last'][0]:.3e} - {r['last'][1]:.3e}; "
                        f"wall-stress spread {r['spread']:.3e}")

    out("\nGrid convergence of C_f (criterion: within 2% between n 800 and 1600, decisive cases)")
    conv = {}
    for tag, c in allc.items():
        for length in ("D7", "oracle"):
            a, b = sols[(tag, length, 800)], sols[(tag, length, 1600)]
            d = abs(a["cf"] / b["cf"] - 1)
            ok = d <= 0.02 and a["r"]["converged"] and b["r"]["converged"]
            conv[(tag, length)] = ok
            out(f"{tag:14s} {length:8s} change {100 * d:6.3f}%  {'converged' if ok else 'UNCONVERGED'}"
                f"{'' if c['decisive'] else '  (diagnostic)'}")

    out("\nDiagnostics at y/h 0.1-0.9 (n 1600; k in u_tau^2, nu_t in u_tau h)")
    out("y/h                     " + " ".join(f"{x:6.2f}" for x in DIAG_PTS))
    for tag, c in allc.items():
        kd = np.interp(DIAG_PTS, c["beta"], c["kd"]); ka = np.interp(DIAG_PTS, c["beta"], c["ka"])
        nd = np.interp(DIAG_PTS, c["beta"], c["nut"])
        out(f"{tag:14s} DNS k     " + " ".join(f"{v:6.3f}" for v in kd))
        out(f"{tag:14s} DNS k_a   " + " ".join(f"{v:6.3f}" for v in ka))
        out(f"{tag:14s} DNS nu_t  " + " ".join(f"{v:6.4f}" for v in nd))
        for length in ("D7", "oracle"):
            r = sols[(tag, length, 1600)]["r"]
            km = np.interp(DIAG_PTS, r["s"], r["k"]); nm = np.interp(DIAG_PTS, r["s"], r["nut"])
            out(f"{tag:14s} {length:6s} k  " + " ".join(f"{v:6.3f}" for v in km))
            out(f"{tag:14s} {length:6s} nut" + " ".join(f"{v:6.4f}" for v in nm))
            if length == "oracle":
                out(f"{tag:14s} model k/k_a " + " ".join(f"{v:6.3f}" for v in km / ka))
                out(f"{tag:14s} model nut/DNS " + " ".join(f"{v:6.3f}" for v in nm / nd))

    out("\nChecks of the decisive numbers (reported, not in the verdict)")
    c = allc["couette509"]
    rr = CP.solve(c["retau"], mode="tau", U0=0.0, U2=0.0, G=0.0, T1=1.0, n=1600, ret=c["retau"], yp1=0.3,
                  oracle=c["lam_u"], relax=0.2, tol=1e-12, maxit=20000)
    v = float(rr["U"][-1, 0]) / 2.0 / np.sqrt(rr["tw1"])
    out(f"couette509 oracle n 1600, relax 0.2, tol 1e-12: it {rr['it']}, converged {bool(rr['converged'])}, "
        f"U_c+ {v:.5f} (relax 0.4: {sols[('couette509', 'oracle', 1600)]['vel']:.5f})")
    prof = {q.name: q for q in load_all()}
    for t in ("couette509", "couette989"):
        q = prof[t]
        uc = q.U[-1] + (q.U[-1] - q.U[-2]) / (q.yp[-1] - q.yp[-2]) * (q.Re_tau - q.yp[-1])
        e1 = 100 * ((uc / sols[(t, "oracle", 1600)]["vel"]) ** 2 - 1)
        out(f"{t} target read at mid-gap (DNS last two rows extrapolated linearly to y/h 1): U_c+ {uc:.4f}; "
            f"oracle drag error {e1:+.2f}%")
    ch = allc["channel1000"]
    e1 = 100 * ((ch["target_alt"] / sols[("channel1000", "oracle", 1600)]["vel"]) ** 2 - 1)
    out(f"channel1000 target with U_b+ integrated only to the data end (y+ 997.4): {ch['target_alt']:.4f}; "
        f"oracle drag error {e1:+.2f}%")

    out("\nVerdict by the frozen criterion (n 1600 values; band +-3%)")
    e = {t: sols[(t, "oracle", 1600)]["err"] for t in ("couette509", "couette989", "channel1000")}
    e0 = {t: sols[(t, "D7", 1600)]["err"] for t in ("couette509", "couette989", "channel1000")}
    for t in e:
        out(f"{t:14s} oracle {e[t]:+7.2f}%   like-for-like default D7 {e0[t]:+7.2f}%   "
            f"change {e[t] - e0[t]:+6.2f} points")
    allconv = all(conv[(t, "oracle")] for t in e)
    ch_in = abs(e["channel1000"]) <= TOL_BAND
    co_in = [bool(abs(e[t]) <= TOL_BAND) for t in ("couette509", "couette989")]
    if not allconv or not ch_in:
        verdict, margin = "INCONCLUSIVE", None
    elif all(co_in):
        verdict = "PASS"
        margin = min(TOL_BAND - abs(v) for v in e.values())
    else:
        verdict = "FAIL"
        margin = max(abs(e[t]) - TOL_BAND for t in ("couette509", "couette989"))
    out(f"oracle cases converged: {allconv}; channel control within band: {ch_in} "
        f"(margin {TOL_BAND - abs(e['channel1000']):.2f} points); Couette within band: {co_in}")
    if margin is None:
        out(f"VERDICT: {verdict}")
    else:
        note = "  -- not distinguishable (margin < 2.4 points)" if margin < TREAT else ""
        out(f"VERDICT: {verdict} (margin {margin:.2f} points){note}")
    print(f"elapsed {time.time() - t0:.1f} s", file=sys.stderr)
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
