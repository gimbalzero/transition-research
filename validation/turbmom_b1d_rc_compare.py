"""S-A-RC / SST-RC, check (c) of SPEC section 8: the corrected solver against the second code's spectral elements
(turbmom.b1d_second) with the factor added here from the matrix form of the published tensor formula
(common.tensors), not from the first code's closed form.  Cases: common.CASES (none is a row).
Pass: every output within 0.1 %; each code must change by less than 0.02 % under its own refinement, otherwise the
pair is "not settled", which is not a pass.  Differences in units of 0.1 %.  One author wrote both factors.
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_rc_common import CASES, fr1_tensor, tensors
from turbmom_b1d_solver_common import both_starts, solver_tag
from turbmom import b1d_rc
from turbmom import b1d_second as second

Base = second.Problem


class Second(Base):
    def __init__(self, case, model, inertial=False, **kw):
        f = case["flow"]
        super().__init__(case, model, inertial=f == "rotating_channel", **kw)     # two walls
        self.Wsub = 0.0                                                          # production: relative vorticity
        self.frame = case["Ro"] / 2 if f == "rotating_channel" else case["N"] if f == "rotating_pipe" else 0.0

    def point(self, y, v, dv, g):
        A, B, M, ratio = super().point(y, v, dv, g)
        if self.model == "lam":
            return A, B, M, ratio
        du = dv["u"]
        zero = 0 * y
        if self.azim:
            u = v["u"]
            grad, turn = {(1, 0): du, (0, 1): -u / y}, u / y
            S, W = second.cabs(du - u / y), second.cabs(du + u / y)
        elif self.flow == "rotating_pipe":                                       # the second code has w = 0 exactly
            grad, turn = {(2, 0): du}, zero
            S = W = second.cabs(du)
        else:
            grad, turn = {(0, 1): du}, zero
            S = W = second.cabs(du)
        dtype = np.result_type(*grad.values(), y)
        S2, w2, N = tensors(np.shape(du), dtype, grad, turn + zero, self.frame)
        rm = y if self.m == 1 else 1.0
        d = self.dist(y)
        nu = self.nu
        if self.model == "sa":
            nt = v["nt"]
            fr = fr1_tensor("sa", S2, w2, N)
            chi = nt / nu
            fv1 = chi**3 / (chi**3 + 7.1**3)
            Sb = nt * (1 - chi / (1 + chi * fv1)) / (0.41**2 * d**2)
            br = np.real(Sb) >= -0.7 * np.real(W)
            St = np.where(br, W + Sb, W + W * (0.49 * W + 0.9 * Sb) / np.where(br, 1.0, (0.9 - 1.4) * W - Sb))
            B["nt"] = B["nt"] + rm * 0.1355 * (fr - 1) * second.cmax(St, 1e-10) * nt
        else:
            k, q = v["k"], v["q"]
            s, _ = self.sfun(y, g.get("ee"))
            om = np.exp(q) / s**2
            fr = fr1_tensor("sst", S2, w2, N, om)
            kp = second.cmax(k, 0.0)
            mut = ratio * nu
            dom = om * (dv["q"] - 2 * self.sfun(y, g.get("ee"))[1] / s)
            CD = second.cmax(2 * 0.856 * dv["k"] * dom / om, 1e-20)
            turb = np.sqrt(second.cmax(k, 1e-30)) / (0.09 * om * d)
            vs = 500 * nu / (d**2 * om)
            arg1 = second.cmin(second.cmax(turb, vs), 4 * 0.856 * kp / (CD * d**2))
            F1 = np.tanh(second.cmin(arg1, 10.0) ** 4)
            al = lambda be, sw: be / 0.09 - sw * 0.41**2 / 0.3
            B["k"] = B["k"] + rm * (fr - 1) * second.cmin(mut * W**2, 1.8 * om * kp)
            B["q"] = B["q"] + rm * (fr - 1) * (F1 * al(0.075, 0.5) + (1 - F1) * al(0.0828, 0.856)) * W**2 * s**4
        return A, B, M, ratio


def job(args):
    name, model = args
    np.seterr(all="ignore")
    case = CASES[name]
    with b1d_rc.corrected():
        states, _ = both_starts(case, model, limit=2e-4) if not (name.startswith(("rotating_channel", "published"))
                                                                  and model == "sst") else ({}, None)
    if not states:
        return False, None, {}, {}
    second.Problem = Second
    try:
        b = second.solve(case, model)
    except Exception as exc:                                   # noqa: BLE001 (a failure of the second code is a result)
        b = dict(converged=False, error=type(exc).__name__)
    finally:
        second.Problem = Base
    a_ok = all(st[0][0] in ("turbulent", "laminar") for st in states.values())
    a = {q: st[0][1] for (_, q), st in states.items()} if a_ok else {}
    change = float(b.get("change", 1.0))
    b_ok = bool(b.get("converged")) and change < 2e-4
    # a laminar answer: the second code calls it "not converged" (mu_t/mu < 1); its own refinement decides
    if a_ok and all(st[0][0] == "laminar" for st in states.values()):
        b_ok = change < 2e-4
    return a_ok, b_ok, a, {k: float(b[k]) for k in a} if a_ok and b_ok else {}


def main(names):
    jobs = [(n, m) for n in names for m in b1d_rc.MODELS]
    print("S-A-RC / SST-RC against the second code; diff in units of 0.1 % (pass <= 1.000)"
          + solver_tag("b1d_rc", "b1d_second"))
    count = dict(PASS=0, FAIL=0, unsettled=0)
    with Pool(4) as pool:
        for (name, model), (a_ok, b_ok, a, b) in zip(jobs, pool.imap(job, jobs, chunksize=1)):
            if a_ok is False and b_ok is None:
                count["unsettled"] += 1
                print(f"{name:22s} {model:4s} not run here: see turbmom_b1d_rc_grids.log", flush=True)
                continue
            if not (a_ok and b_ok):
                count["unsettled"] += 1
                who = " and ".join(w for w, ok in (("first", a_ok), ("second", b_ok)) if not ok)
                print(f"{name:22s} {model:4s} not settled ({who} code)", flush=True)
                continue
            for k in a:
                diff = abs(b[k] / a[k] - 1) / 1e-3
                tag = "PASS" if diff <= 1 else "FAIL"
                count[tag] += 1
                print(f"{name:22s} {model:4s} {k:16s} first {a[k]:.6g} second {b[k]:.6g} diff {diff:7.3f} {tag}",
                      flush=True)
    print(count)


if __name__ == "__main__":
    np.seterr(all="ignore")
    main(sys.argv[1:] or list(CASES))
