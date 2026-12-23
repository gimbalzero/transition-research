"""Can plain shear fix c_D at all? (reports/turbmom_ops/b1d/v2_rapid_law.md, section 5; asked for by the judge.) Round stresses, no data file.
At given stresses and P/eps, for each c_D: D and Q* from their balance with form 1, then the best g1 for the three stress balances (11-22, 33, 12, over S k).
The misfit that is left is all that plain shear can say about c_D."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import fsolve

from turbmom_v2_rapid_law_steady import ISO, Law

L = Law()
CD = (2., 2.5, 3., 4., 5., 6., 8., 11., 15., 20., 30., 50., 100., 1000.)


def given_stress(b, lam, cD, start):
    F = lambda x: np.r_[L.averages(x)[1][:3] - b - ISO[:3], L.balance(x, 0, cD, cD, lam)[3:]]
    x = fsolve(F, start, xtol=1e-11)
    return x if abs(F(x)).max() < 1e-7 else None


def left(x, lam):
    """best g1 and what is left of the three balances, over S k"""
    three = lambda v: 2 * np.array([v[0] - v[1], -v[0] - v[1], v[2]])
    f = L.averages(x)[1]
    a, one = three(L.balance(x, 2., 2., 2., lam)[:3]), three(-(-2 * f[2]) / lam / 2 * (f[:3] - ISO[:3]))
    # 33 follows from the trace: dq^2/dt of the mean flow is the growth, so minus the sum of 11 and 22 is right for the balance too
    c = -(a @ one) / (one @ one)
    return 2 + c, a + c * one


if __name__ == "__main__":
    for b, lam in (((.20, -.15, -.15), 1.6), ((.18, -.13, -.15), 1.), ((.21, -.16, -.16), 1.6), ((.19, -.14, -.14), 1.8)):
        b = np.array(b)
        x, rows = np.r_[.3, -.5, -1., -1., .3, -.6, 0, 0, 0], {}
        order = sorted(CD, key=lambda c: abs(np.log(c / 6)))
        have = {}
        for c in order:
            starts = [have[k] for k in sorted(have, key=lambda k: abs(np.log(k / c)))][:3] + [np.r_[.3, -.5, -1., -1., .3, -.6, 0, 0, 0], np.zeros(9)]
            for s in starts:
                y = given_stress(b, lam, c, s)
                if y is not None:
                    have[c] = y
                    break
        print("stresses %+.2f %+.2f %+.2f, P/eps %.1f" % (*b, lam))
        print("   c_D      best g1   misfit x 1000: 11-22    33    12    rms   | D11 D22 D12 less 1/3   | rapid part 11-22 33 12" + ("  (the prediction at R = 0, stand-in stresses)" if lam == 1. else ""))
        for c in CD:
            if c not in have:
                print(f"   {c:6.1f}   no state")
                continue
            g, m = left(have[c], lam)
            print(f"   {c:6.1f}   {g:6.2f}             " + "  ".join(f"{1000*v:+5.0f}" for v in m) + f"  {1000*np.sqrt((m**2).mean()):5.0f}   | " + " ".join("%+.2f" % v for v in L.report(have[c])[1]) + "      | " + " ".join("%+.2f" % v for v in L.report(have[c])[3]), flush=True)
