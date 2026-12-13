"""c_predict: frozen predictions for the blind battery LOOPC2 to LOOPC7 (see the LOOPC*_FREEZE.md files). Reads
c_inputs.json (positions, mean flow, q^2, eps) and never a stress component. Writes c_tables.json.
Line C sandbox, screen-grade. Exits non-zero if a solver self-check (K4) fails."""
import json
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from c_model import Pop, A_SHEAR, S_STAR, A_RATE, GRIDS, axisymmetric_start, march

HERE = os.path.dirname(os.path.abspath(__file__))
INP = json.load(open(os.path.join(HERE, "c_inputs.json")))
ROT = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, -1.0], [0.0, 1.0, 0.0]])          # dU2/dx3 = -Omega, dU3/dx2 = +Omega
ANISO = {"HOM05": 0.155, "HOM20": 0.159, "HOM14": 0.125, "HOM12": 0.12}


def const(A):
    return lambda t: A


def interp(t, v):
    t, v = np.asarray(t), np.asarray(v)
    return lambda s: float(np.interp(s, t, v))


def rule_e(d):
    return interp(d["t"], np.maximum(A_RATE * 2 * np.array(d["eps"]) / np.array(d["q2"]), 0.0))


def spinup(grid):
    nt, nph, cfl = GRIDS[grid]
    p = Pop(nt, nph)
    for _ in range(int(round(40.0 / cfl))):
        p.step(A_SHEAR, S_STAR, cfl)
    return p


def job(args):
    case, variant, grid = args
    nt, nph, cfl = GRIDS[grid]
    key = case[:5]
    if key in ("HOM05", "HOM20", "HOM14", "HOM12"):
        d = INP[case]
        pop = Pop(nt, nph)
        if not variant.endswith("_iso"):
            pop = axisymmetric_start(pop, ANISO[key])
        if key == "HOM05":
            D = 15.8
            A = const(np.array([[0, 0, 0], [0, 0, D], [0, D, 0.0]]))
        elif key == "HOM20":
            A = const(np.array([[0, 0, 0], [0, 0, 0], [0, 34.0, 0.0]]))
        elif key == "HOM14":
            D, Om = 31.4, 62.8
            A = const(np.array([[0, 0, 0], [0, 0, D - Om], [0, D + Om, 0.0]]))
        else:
            fD, fO = interp(d["t"], d["D"]), interp(d["t"], d["Omega"])
            A = lambda t: fD(t) * np.diag([1.0, -0.5, -0.5]) + fO(t) * ROT
        sig = rule_e(d) if variant.startswith("E") else const(S_STAR * 34.0)
        return args, march(pop, d["t"], A, sig, cfl).tolist()
    if key in ("HOM24", "HOM25"):
        d = INP[case]
        if variant == "S":
            sig = const(S_STAR)
        elif case == "HOM24":
            sig = interp(d["St"], A_RATE / np.array(d["SK_eps"]))
        else:
            sig = interp(d["St"], A_RATE * np.array(d["two_eps"]) / np.array(d["q2"]) / d["S"])
        return args, march(Pop(nt, nph), d["St"], const(A_SHEAR), sig, cfl).tolist()
    if key == "HOM26":
        d = INP[case]
        Go = {"a": 39.0 * 0.305 / 10.86, "b": 36.0 * 0.305 / 10.31}[case[-1]]
        x, U, S = (np.array(d[k]) for k in ("x", "U", "S"))
        tau = np.concatenate([[0.0], np.cumsum(Go * 0.5 * (1 / U[1:] + 1 / U[:-1]) * np.diff(x))])
        alpha = np.diff(U) / np.diff(x) / Go

        def A(t):
            i = int(np.clip(np.searchsorted(tau, t) - 1, 0, len(alpha) - 1))
            s = float(np.interp(t, tau, S))
            return np.array([[alpha[i], s, 0], [0, 0, 0], [0, 0, -alpha[i]]])

        sig = const(S_STAR) if variant == "C" else (lambda t: S_STAR * float(np.interp(t, tau, S)))
        return args, march(spinup(grid), tau, A, sig, cfl).tolist()
    raise ValueError(case)


def selfchecks():
    ok = True
    p = spinup("base")
    R = p.R()
    got = np.array([R[0, 0], R[1, 1], R[2, 2], -R[0, 1]])
    good = bool(np.max(np.abs(got / np.array([0.511, 0.182, 0.306, 0.127]) - 1)) < 0.02)
    ok &= good
    print("K4a straight shear, Rule S, total shear 40: " + " ".join(f"{v:.4f}" for v in got) + f" against (0.511, 0.182, 0.306, 0.127): {'PASS' if good else 'FAIL'}")
    for name, A in (("plane strain", np.diag([1.0, -1.0, 0.0])), ("axisymmetric strain", np.diag([1.0, -0.5, -0.5])), ("shear", A_SHEAR)):
        p = Pop(17, 34)
        for _ in range(10):
            p.step(A, 0.0, 0.001)
        b = (p.R() - np.eye(3) / 3) / 0.01
        ref = -(4.0 / 15.0) * 0.5 * (A + A.T)
        err = float(np.max(np.abs(b - ref)) / np.max(np.abs(ref)))
        good = err < 0.01
        ok &= good
        print(f"K4b rapid-distortion limit, {name}: largest deviation of db/dt from -(4/15) S_ij {err:.2%} (limit 1%): {'PASS' if good else 'FAIL'}")
    sys.path.insert(0, os.path.join(HERE, ".."))
    from fp15_curved_transient import Population
    old, new = Population("coupling", 0.45, 17, 34, 0.05), Pop(17, 34)
    for _ in range(40):
        old.step(0.0); new.step(A_SHEAR, S_STAR, 0.05)
    R = new.R()
    dif = float(np.max(np.abs(old.ratios()[0] - np.array([R[0, 0], R[1, 1], R[2, 2], abs(R[0, 1])]))))
    good = dif < 1e-6
    ok &= good
    print(f"K4c total shear 2 from isotropy against fp15 Population: largest difference {dif:.1e} (limit 1e-6): {'PASS' if good else 'FAIL'}")
    return ok


JOBS = ([("HOM05", v) for v in ("E", "E_iso")] + [("HOM20", v) for v in ("E", "S", "E_iso", "S_iso")]
        + [("HOM14", v) for v in ("E", "E_iso")] + [("HOM12" + c, v) for c in "abcd" for v in ("E", "E_iso")]
        + [(c, v) for c in ("HOM24", "HOM25") for v in ("E", "S")] + [("HOM26" + c, v) for c in "ab" for v in ("C", "L")])

if __name__ == "__main__":
    print(f"constants: s = {S_STAR}, eps/(S q2) = 0.0886, a = {A_RATE:.4f}")
    ok = selfchecks()
    sys.stdout.flush()
    jobs = [(c, v, g) for c, v in JOBS for g in ("base", "fine") if not (v.endswith("_iso") and g == "fine")]
    out = {}
    with ProcessPoolExecutor(4) as ex:
        for (c, v, g), tab in ex.map(job, jobs):
            out.setdefault(c, {}).setdefault(v, {})[g] = tab
            t = np.array(tab)
            print(f"done {c} {v} {g}: last station R11 R22 R33 R12 R23 = " + " ".join(f"{t[-1][i][j]:+.4f}" for i, j in ((0, 0), (1, 1), (2, 2), (0, 1), (1, 2))), flush=True)
    json.dump(out, open(os.path.join(HERE, "c_tables.json"), "w"))
    print("K4 self-checks: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
