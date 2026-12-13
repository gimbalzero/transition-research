"""fp11: curved shear flow with the scrambling rate tied to the measured dissipation, as frozen in LOOP7_FREEZE.md.

Owner sandbox, 2026-12-13. Screen-grade, NOT blind. Exits non-zero if the frozen criterion FAILS.
"""
import os
import re
import sys
import numpy as np
from scipy.optimize import brentq
from fp9_curved_predict import rdt, trap

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data", "curved_shear_holloway_tavoularis1992")
A_RATE = 0.32 / (2 * 0.0886)
names = ["uu/q2", "vv/q2", "ww/q2", "|uv|/q2"]

if __name__ == "__main__":
    print(f"a = {A_RATE:.3f} (fixed on straight shear, LOOP5)")
    npass = 0
    for c in "ABCDEF":
        lines = open(os.path.join(DATA, f"HOM27{c}.DAT")).read().splitlines()
        A = float(re.search(r"A\s*=\s*(-?\d+)", lines[1]).group(1))
        rows = [ln.split() for ln in lines[3:] if ln.strip() and re.match(r"\s*-?\d", ln)]
        last2 = np.array([[float(r[0])] + [float(x) for x in r[4:8]] for r in rows[-2:]]).mean(0)
        sc, meas, uv = last2[0], np.array([last2[1], last2[2], last2[3], abs(last2[4])]), last2[4]
        r4 = rows[-4:]
        t = np.array([abs(float(r[2])) for r in r4]) * (1 - sc)
        slope = np.polyfit(t, np.log([float(r[9]) for r in r4]), 1)[0]
        e = 2 * np.mean([abs(float(r[7])) for r in r4]) - slope
        label = f"{c} ({'stabilised' if A > 0 else 'destabilised'}, Sc {sc:+.3f})"
        if e <= 0:
            print(f"{label}: FAIL (inferred dissipation not positive: e = {e:+.3f})")
            continue
        s = A_RATE * e
        beta, G = rdt(-sc / (1 - sc), 0.0)
        tr = G[:, 0] + G[:, 1] + G[:, 2]
        F = lambda l: s * trap(tr * np.exp(-(s + l) * beta), beta) - 1.0
        if F(-s + 0.02) <= 0:
            print(f"{label}: FAIL (no exponential state at s = {s:.3f})")
            continue
        lam = brentq(F, -s + 0.02, 8.0)
        w = s * np.exp(-(s + lam) * beta)
        pred = np.array([trap(G[:, i] * w, beta) for i in range(4)])
        err = pred / meas - 1
        okr = [abs(err[0]) <= 0.25, abs(err[1]) <= 0.25, abs(err[2]) <= 0.25,
               abs(err[3]) <= 0.25 or (meas[3] < 0.05 and abs(pred[3] - meas[3]) <= 0.02)]
        sign = np.sign(uv) == -np.sign(A)
        ok = all(okr) and sign
        npass += ok
        print(f"{label}: {'PASS' if ok else 'FAIL'}  [growth of q2 {slope:+.3f}, e = {e:.3f}, s = {s:.3f}, model growth {lam:+.3f}]")
        print("     measured  " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, meas)))
        print("     predicted " + ", ".join(f"{n} {v:.3f} ({x:+.0%})" for n, v, x in zip(names, pred, err)))
    print(f"cases passed: {npass} of 6 (criterion: at least 5)")
    print("VERDICT: " + ("PASS" if npass >= 5 else "FAIL"))
    sys.exit(0 if npass >= 5 else 1)
