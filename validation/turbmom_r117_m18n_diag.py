"""Result 117 diagnostic (A86.3, named by P86a's one failure): where and why item 9' departs from today's wall anchor
on APG m18n at level R2x (apg_dx 0.01, cap multipliers). It reports the stations x (LES units) whose profile, taken
as the march hands it to sigma.edges, has a velocity maximum above the local U_e by more than 1% of max|u - U_e|,
and compares the C_f error of T (principle) and L (principle_lea) at the scored stations.
    python validation/turbmom_r117_m18n_diag.py   -> .log
"""
import sys
from pathlib import Path

import numpy as np

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import turbmom_r117_common as K  # noqa: E402
from turbmom import scorecard as SC, sigma as SG, numerics as NUM  # noqa: E402

L = []


def P(s=""):
    print(s, flush=True); L.append(s)


def run(mk):
    cfg, mult = K.LEVELS["R2x"]
    seen = []
    orig = SG.edges

    def rec(y, u, lower, U_lo, U_hi, c=K.C, anchor=None):
        out = orig(y, u, lower, U_lo, U_hi, c, anchor=anchor)
        if lower == "wall":
            today = orig(y, u, lower, U_lo, U_hi, c)
            lobe = orig(y, u, lower, U_lo, U_hi, c, anchor="lobe")
            dm = float(np.max(np.abs(u - U_hi)))
            seen.append((float(U_hi), float(np.max(u)), float(np.max(u) - U_hi) / dm, today[1], lobe[1]))
        return out
    SG.edges = rec
    NUM.reset(mult=mult)
    try:
        _, r = SC._call(SC.resolve(K.MODELS[mk]), "apg", "m18n", cfg)
    finally:
        SG.edges = orig; NUM.reset()
    return r, seen


rT, sT = run("T")
rL, sL = run("L")
P("APG m18n, level R2x: the profiles sigma.edges receives (T run), with today's and item 9' edges on each")
dep = [i for i, q in enumerate(sT) if q[3] != q[4]]
over = [i for i, q in enumerate(sT) if q[2] > 0.01]
P(f"edge calls {len(sT)}; calls with max(u) - U_e > 1% of max|u - U_e| (interior maximum above the stream): {len(over)};"
  f" calls where item 9' would move the edge: {len(dep)}")
P(f"departing calls are a subset of the overshoot calls: {set(dep) <= set(over)}")
if dep:
    i0, i1 = dep[0], dep[-1]
    P(f"first departing call {i0}: U_e {sT[i0][0]:.5f}, max u {sT[i0][1]:.5f}, overshoot {sT[i0][2] * 100:.1f}% of "
      f"max|u - U_e|, edge today {sT[i0][3]:.4f}, item 9' {sT[i0][4]:.4f}")
    P(f"last departing call {i1}: U_e {sT[i1][0]:.5f}, max u {sT[i1][1]:.5f}, overshoot {sT[i1][2] * 100:.1f}%")
    P(f"departing calls are calls {i0}-{i1} of {len(sT)}, i.e. near the end of the march (after the x 2100 station;"
      f" only the last scored station, x 2300, changes below)")
P(f"scored C_f errors at x {rT['x']}: T {[round(v, 6) for v in rT['err']]}")
P(f"                                L {[round(v, 6) for v in rL['err']]}")
P(f"max |L - T| {max(abs(a - b) for a, b in zip(rT['err'], rL['err'])):.2e} (units of the scored error, fraction of C_f)")
V.joinpath("turbmom_r117_m18n_diag.log").write_text("\n".join(L) + "\n")


# ---------------------------------------------------------------- reading on today's model (not an R117 claim)
def scan(case, lev):
    cfg, mult = K.LEVELS[lev]
    st = []
    orig = SG.edges

    def rec(y, u, lower, U_lo, U_hi, c=K.C, anchor=None):
        out = orig(y, u, lower, U_lo, U_hi, c, anchor=anchor)
        if lower == "wall" and out[1] is not None:
            st.append((out[1] > y[-1], float(np.max(u) - U_hi) / max(float(np.max(np.abs(u - U_hi))), 1e-300)))
        return out
    SG.edges = rec
    NUM.reset(mult=mult)
    try:
        SC._call(SC.resolve(K.MODELS["T"]), "apg", case, cfg)
    finally:
        SG.edges = orig; NUM.reset()
    return st


P()
P("Reading on today's model (principle), every APG case: share of edge calls whose edge lies beyond the domain top,"
  " and the largest velocity overshoot above U_e (fraction of max|u - U_e|)")
for case in SC.APG:
    for lev in ("B", "R2x"):
        st = scan(case, lev)
        P(f"  {case:5s} {lev:3s}: calls {len(st)}, edge beyond the domain top {sum(a for a, _ in st)}, "
          f"max overshoot {max(b for _, b in st) * 100:.1f}%")
V.joinpath("turbmom_r117_m18n_diag.log").write_text("\n".join(L) + "\n")
