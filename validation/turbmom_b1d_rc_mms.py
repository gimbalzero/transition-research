"""S-A-RC / SST-RC, check (b) of SPEC section 8: manufactured solutions.

The base operator is check (b) of the frozen solver (turbmom_b1d_solver_mms.operator); the correction term is added
here from the matrix form of the published tensor formula (common.tensors) on differences of the analytic fields.
Nothing of the solver's residual or closed form is used for the source.  n = 100, 200, 400, 800.  Pass: max error /
max field < 1e-3 at n = 800 and observed order log2(e400 / e800) >= 1.8.  Errors in units of 1e-4.
'low': weak shear; 'high': strong shear (the neutral point dU/dy = 2 Om lies inside the rotating-channel field).
"""
import math

import numpy as np

import turbmom_b1d_solver_mms as mms
from turbmom_b1d_rc_common import fr1_tensor, tensors
from turbmom_b1d_solver_common import solver_tag
from turbmom import b1d, b1d_rc

BASE = mms.operator
D = mms.D


def operator(model, su, f, r, wallfn):
    L = BASE(model, su, f, r, wallfn)
    rr = np.where(r == 0, 1e-4, r) if su.m else r
    planar = su.m == 0
    zero = 0 * rr
    a = D(f["u"], rr) if "u" in su.mom else zero
    dw, om_t = (D(f["w"], rr), f["w"](rr) / rr) if "w" in su.mom else (zero, zero)
    if "w" not in su.mom:
        L.pop("w", None)
    elif "u" in su.mom:
        L["w"] = L["w"] - su.G + su.Gw                     # the base operator drives w with G (azimuthal flows only)
    if planar:
        grad, turn = {(0, 1): a}, zero
    else:
        grad, turn = {(1, 0): dw, (0, 1): -om_t, (2, 0): a}, om_t
    S2, w2, N = tensors(rr.shape, float, grad, turn, su.frame)
    S, W = (np.abs(a), np.abs(a)) if planar else (np.sqrt(a**2 + (dw - om_t) ** 2), np.sqrt(a**2 + (dw + om_t) ** 2))
    if model == "sa":
        nt, d, nu = f["nt"](rr), wallfn(rr), su.nu
        fr = fr1_tensor("sa", S2, w2, N)
        chi = nt / nu
        fv1 = chi**3 / (chi**3 + 7.1**3)
        Sb = nt * (1 - chi / (1 + chi * fv1)) / (0.41**2 * d**2)
        St = np.where(Sb >= -0.7 * W, W + Sb, W + W * (0.49 * W + 0.9 * Sb) / ((0.9 - 1.4) * W - Sb))
        L["nt"] = L["nt"] + 0.1355 * (fr - 1) * np.maximum(St, 1e-10) * nt
        return L
    k, om, d = f["k"](rr), f["om"](rr), wallfn(rr)
    fr = fr1_tensor("sst", S2, w2, N, om)
    kdw = D(f["k"], rr) * D(f["om"], rr)
    CD = np.maximum(2 * 0.856 * kdw / om, 1e-20)
    t = np.sqrt(k) / (0.09 * om * d)
    v = 500 * su.nu / (d**2 * om)
    F1 = np.tanh(np.minimum(np.minimum(np.maximum(t, v), 4 * 0.856 * k / (CD * d**2)), 50) ** 4)
    F2 = np.tanh(np.minimum(np.maximum(2 * t, v), 50) ** 2)
    mut = 0.31 * k / np.maximum(0.31 * om, W * F2)
    al = lambda be, sw: be / 0.09 - sw * 0.41**2 / 0.3
    L["k"] = L["k"] + (fr - 1) * np.minimum(mut * W**2, 1.8 * om * k)
    L["om"] = L["om"] + (fr - 1) * (F1 * al(0.075, 0.5) + (1 - F1) * al(0.0828, 0.856)) * W**2
    return L


def cases():
    S = b1d.Setup
    nu, ut = 0.01, (3.0, 3.0)
    swirl = lambda amp: (lambda r: amp * r * (0.6 + 0.3 * np.cos(2 * r)))
    for level, amp in (("low", 0.3), ("high", 6.0)):
        su = S(0, 1, ("wall", "wall"), nu, ut, 1.0, ubc=(0.3, 0.9), G=1.0)
        su.frame = 0.8
        yield f"rotating channel {level}", su, mms.fields("wall", 0, 1, level)
        su = S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, mom=("w",), G=0.5)
        su.frame = 0.0
        yield f"curved channel {level}", su, mms.fields("wall", 1, 2, level)
        su = S(0, 1, ("sym", "wall"), nu, ut, 1.0, m=1, mom=("u", "w"), G=1.0)
        su.frame = 0.8
        f = mms.fields("pipe", 0, 1, level)
        f["w"] = swirl(amp)
        yield f"rotating pipe {level}", su, f


def main():
    mms.operator, mms.Sourced = operator, b1d_rc.RCProblem
    ns = (100, 200, 400, 800)
    print("S-A-RC / SST-RC manufactured solutions: max error / max field, units of 1e-4, at n = 100 200 400 800; "
          "order 400->800" + solver_tag("b1d_rc"))
    bad = 0
    for name, su, f in cases():
        for model in b1d_rc.MODELS:
            res = [mms.run(name, model, su, f, n) for n in ns]
            conv = all(r[0] for r in res)
            for v in res[0][1]:
                e = [r[1][v] for r in res]
                if e[-1] < 1e-9:
                    print(f"{name:24s} {model:4s} {v:3s} exact to round-off PASS")
                    continue
                order = math.log2(e[2] / e[3])
                passed = conv and e[3] < 1e-3 and order >= 1.8
                bad += not passed
                print(f"{name:24s} {model:4s} {v:3s} " + " ".join(f"{x / 1e-4:9.3f}" for x in e)
                      + f"  order {order:5.2f} {'PASS' if passed else 'FAIL'}" + ("" if conv else " (not converged)"),
                      flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
