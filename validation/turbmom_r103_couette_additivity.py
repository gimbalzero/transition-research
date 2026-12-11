"""Result 103 (assumption test, ledger #2/#2b): are the outer-cap and core-length contributions to the cpflow D7
plane Couette drag deficit additive? Reservation: reports/turbmom_results/R103.md; design:
reports/turbmom_ops/discriminator/R103_design.md.

  g(y) = [1 + (a y/2)^2]^-1/2 (cap W = h, n = 2), m(y) = (1-w) + w Lam_DNS/(a y), w = clip((y-0.35)/0.10, 0, 1)
  DEF native D7; DEFo oracle a y g (control); R1 cap none; R2 oracle a y m (R99 r2_len);
  X_b oracle a y g m (reverse order); X_d oracle [(a y m)^-2 + 2^-2]^-1/2 (blend-form diagnostic)
  I = (X_b - DEF) - (R2 - R1), drag-error points, n = 1600.
"""
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r98_couette_oracle as R98  # noqa: E402
import turbmom_r99_couette_decomposition as R99  # noqa: E402
import turbmom_r101_couette_lm501 as R101  # noqa: E402

A = R99.A_LEN
GRIDS = (800, 1600)
R99_REF = {("couette509", "DEF"): -16.02, ("couette509", "R1"): -7.15, ("couette509", "R2"): -3.83,
           ("couette989", "DEF"): -14.76, ("couette989", "R1"): -6.43, ("couette989", "R2"): -3.22}
B_PRED = {"couette509": -11.78, "couette989": -10.62}        # discriminator k-fixed estimate (SEEN)
XD_GAP = {"couette509": 2.36, "couette989": 2.31}             # gate 3 correction             # k-fixed X_b - X_d
PRINCIPLE = {"couette509": -7.0, "couette989": -6.3}
KW2006 = {"couette509": -13.3, "couette989": -12.5}
LINES = []


def out(s=""):
    LINES.append(s)
    print(s, flush=True)


def g(y):
    y = np.asarray(y, float)
    return (1.0 + (A * y / 2.0) ** 2) ** -0.5


def m_fun(lam_dns):
    r2 = R99.r2_len(lam_dns)

    def m(y):
        y = np.asarray(y, float)
        return np.where(y > 0, r2(y) / np.maximum(A * y, 1e-300), 1.0)
    return m


def lengths(c):
    m = m_fun(c["lam_dns"])
    return {"DEFo": lambda y: A * np.asarray(y, float) * g(y),
            "R2": R99.r2_len(c["lam_dns"]),
            "X_b": lambda y: A * np.asarray(y, float) * g(y) * m(y),
            "X_d": lambda y: ((A * np.asarray(y, float) * m(y)) ** -2.0 + 2.0 ** -2.0) ** -0.5}


def solve(c, name, n):
    if name == "DEF":
        return R99.run(c, n)
    if name == "R1":
        return R99.run(c, n, cap="none")
    return R99.run(c, n, oracle=lengths(c)[name])


def main():
    t0 = time.time()
    out("Result 103: cap/core additivity in cpflow D7 plane Couette (reservation reports/turbmom_results/R103.md)")
    out(f"a = 2 LW7 = {A:.6f}; grids {GRIDS}; scored at n 1600")
    allc = R98.cases()
    lm, _ = R101.lm_case("100PI")
    cases = {"couette509": allc["couette509"], "couette989": allc["couette989"], "LM501_100pi": lm,
             "channel1000": allc["channel1000"]}
    plan = {"couette509": ("DEF", "DEFo", "R1", "R2", "X_b", "X_d"), "couette989": ("DEF", "DEFo", "R1", "R2", "X_b", "X_d"),
            "LM501_100pi": ("DEF", "R1", "R2", "X_b"), "channel1000": ("DEF",)}
    out("\nLengths Lam_u/h at y/h (n-independent)")
    pts = np.r_[0.1, 0.3, 0.45, 0.6, 0.8, 1.0]
    out("y/h                 " + " ".join(f"{x:6.2f}" for x in pts))
    for tag in ("couette509", "couette989"):
        L = lengths(cases[tag])
        out(f"{tag:12s} g      " + " ".join(f"{v:6.3f}" for v in g(pts)))
        out(f"{tag:12s} m      " + " ".join(f"{v:6.3f}" for v in m_fun(cases[tag]['lam_dns'])(pts)))
        for nm in ("DEFo", "R2", "X_b", "X_d"):
            out(f"{tag:12s} {nm:6s} " + " ".join(f"{v:6.3f}" for v in L[nm](pts)))

    out("\nSolves: err = drag error % (R99 metric); vel = U_c+ ; conv = stop test met")
    S = {}
    for tag, runs in plan.items():
        for n in GRIDS:
            for nm in runs:
                s = solve(cases[tag], nm, n)
                S[(tag, nm, n)] = s
                r = s["r"]
                out(f"{tag:12s} {nm:5s} {n:5d} vel {s['vel']:9.4f} C_f {1e3 * s['cf']:8.5f}e-3 err {s['err']:+7.2f} "
                    f"it {r['it']:5d} conv {bool(r['converged'])} mask {r['mask_off']}")
    E = {(t, nm): S[(t, nm, 1600)]["err"] for t, runs in plan.items() for nm in runs}

    out("\nControls")
    ok = True
    for key, ref in R99_REF.items():
        d = E[key] - ref
        ok &= abs(d) <= 0.1
        out(f"C1 {key[0]:12s} {key[1]:4s} {E[key]:+7.2f} R99 {ref:+7.2f} diff {d:+6.3f} {'ok' if abs(d) <= 0.1 else 'FAIL'}")
    for t in ("couette509", "couette989"):
        d = E[(t, "DEFo")] - E[(t, "DEF")]
        ok &= abs(d) <= 0.01
        out(f"C2 {t:12s} DEFo - DEF {d:+.4f} {'ok' if abs(d) <= 0.01 else 'FAIL'}")
    d = E[("channel1000", "DEF")]
    ok &= abs(d) <= 0.1
    out(f"C3 channel1000 DEF {d:+.3f} {'ok' if abs(d) <= 0.1 else 'FAIL'}")
    c4 = True
    for t, runs in plan.items():
        for nm in runs:
            a, b = S[(t, nm, 800)], S[(t, nm, 1600)]
            dd = abs(a["cf"] / b["cf"] - 1)
            good = dd <= 0.02 and a["r"]["converged"] and b["r"]["converged"]
            c4 &= good
            out(f"C4 {t:12s} {nm:5s} C_f change {100 * dd:6.3f}% {'ok' if good else 'FAIL'}")
    ok &= c4
    out(f"controls: {'ALL PASS' if ok else 'FAILURE (verdict void)'}")
    R101_REF = {"DEF": -15.14, "R1": -6.17, "R2": -2.58}
    out("LM501 reproduction (reported only, gate 8): " + "  ".join(
        f"{k} {E[('LM501_100pi', k)]:+.2f} (R101 {v:+.2f})" for k, v in R101_REF.items()))

    out("\nInteraction I = (X_b - DEF) - (R2 - R1), points")
    I = {}
    for t in ("couette509", "couette989", "LM501_100pi"):
        for n in GRIDS:
            e = {nm: S[(t, nm, n)]["err"] for nm in ("DEF", "R1", "R2", "X_b")}
            I[(t, n)] = (e["X_b"] - e["DEF"]) - (e["R2"] - e["R1"])
            vel = {nm: S[(t, nm, n)]["vel"] for nm in ("DEF", "R1", "R2", "X_b")}
            Iv = (vel["X_b"] - vel["DEF"]) - (vel["R2"] - vel["R1"])
            out(f"{t:12s} n {n:5d}  cap DEF->R1 {e['R1'] - e['DEF']:+6.2f}  core fwd R1->R2 {e['R2'] - e['R1']:+6.2f}  "
                f"core rev DEF->X_b {e['X_b'] - e['DEF']:+6.2f}  I {I[(t, n)]:+6.3f}  (velocity units I_v {Iv:+6.3f})")

    out("\nDiagnostic (not a criterion): model k at y/h 0.1-0.9, n 1600")
    diag = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
    for t in ("couette509", "couette989"):
        for nm in plan[t]:
            r = S[(t, nm, 1600)]["r"]
            out(f"{t:12s} {nm:5s} k " + " ".join(f"{v:6.3f}" for v in np.interp(diag, r["s"], r["k"])))

    out("\nAgainst baselines (n 1600)")
    for t in ("couette509", "couette989"):
        for nm in plan[t]:
            out(f"{t:12s} {nm:5s} err {E[(t, nm)]:+7.2f}  -DEF {E[(t, nm)] - E[(t, 'DEF')]:+7.2f}  "
                f"-principle {E[(t, nm)] - PRINCIPLE[t]:+7.2f}  -kw2006 {E[(t, nm)] - KW2006[t]:+7.2f}")

    out("\nVerdict (frozen windows, n 1600, Pirozzoli 509 and 989)")
    add = {t: E[(t, "DEF")] + E[(t, "R2")] - E[(t, "R1")] for t in B_PRED}
    for t in B_PRED:
        out(f"{t}: X_b {E[(t, 'X_b')]:+.2f}  additive prediction {add[t]:+.2f}  B prediction {B_PRED[t]:+.2f}  "
            f"|I| {abs(I[(t, 1600)]):.3f}  |X_b - B| {abs(E[(t, 'X_b')] - B_PRED[t]):.3f}")
    A_ok = all(abs(I[(t, 1600)]) <= 0.3 for t in B_PRED)
    B_ok = all(abs(E[(t, "X_b")] - B_PRED[t]) <= 0.3 for t in B_PRED)
    C_ok = any(abs(E[(t, "X_b")] - B_PRED[t]) >= 0.6 for t in B_PRED) and not A_ok
    grid = any(abs(I[(t, 1600)] - I[(t, 800)]) > 0.1 or abs(S[(t, "X_b", 1600)]["err"] - S[(t, "X_b", 800)]["err"]) > 0.1
               for t in B_PRED)
    v = "ADDITIVE (A)" if A_ok else "ALGEBRAIC INTERACTION (B)" if B_ok else "DEPARTS FROM THE K-FIXED ESTIMATE (C)" if C_ok else "UNRESOLVED"
    if grid:
        v = "GRID-LIMITED (" + v + ")"
    if not ok:
        v = "VOID (control failed; would have been " + v + ")"
    out(f"VERDICT: {v}")

    out("\nReported, not part of the verdict")
    dF = I[('couette509', 1600)] - I[('couette989', 1600)]
    out(f"F: I(509) - I(989) = {dF:+.3f} (B -0.02; flag if |.| > 0.3: {'FLAG' if abs(dF) > 0.3 else 'no flag'})")
    out("D: rival D predicts the same as B in every cell; a B outcome does not exclude D")
    for t in B_PRED:
        gap = E[(t, "X_b")] - E[(t, "X_d")]
        out(f"D: {t} X_b - X_d = {gap:+.2f} (k-fixed {XD_GAP[t]:.2f} +- 0.4)")
    out(f"G: LM501_100pi I = {I[('LM501_100pi', 1600)]:+.3f} (scaled B estimate +1.0 +- 0.4)")
    out(f"\nrun time {time.time() - t0:.0f} s")
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
