"""Sketch S3 (screen-grade): finite-horizon optimal energy gain (declared in STATE.md).

Condition: max over wavenumbers of the optimal energy gain G(T; R_T) = G*, with the similarity eddy viscosity on the
disturbance (R_T = k/S, exact for each uniform-nu_T similarity solution) and the horizon one spreading time,
T = c / S in half-width / velocity-scale units. Two constants (c, G*). Decisive: round/plane and wake/jet.
"""
import sys
import itertools
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import transient as T

LN2 = np.log(2.0)
cl = lambda y: np.clip(y, -300, 300)
sech2 = (lambda y: 1 / np.cosh(cl(y)) ** 2, lambda y: -2 * np.sinh(cl(y)) / np.cosh(cl(y)) ** 3, None)
schl = (lambda r: (1 + r * r) ** -2, lambda r: -4 * r * (1 + r * r) ** -3)
gauss = (lambda y: -np.exp(-LN2 * y * y), lambda y: 2 * LN2 * y * np.exp(-LN2 * y * y), None)
# per flow: (half-width in profile units, k in R_profile = k/S)
FLOW = {"plane jet": (0.8814, 3.5255), "round jet": (np.sqrt(np.sqrt(2) - 1), 8 * np.sqrt(np.sqrt(2) - 1)),
        "plane wake": (1.0, 2 * LN2)}
BAND = {"plane jet": (0.100, 0.110), "round jet": (0.086, 0.102), "plane wake": (0.060, 0.105)}
Ss = np.geomspace(0.02, 0.6, 14)
Cs = np.array([0.25, 0.5, 1.0, 2.0, 4.0])
Gstars = np.array([2.0, 3.0, 5.0, 10.0, 30.0, 100.0])
N = int(sys.argv[1]) if len(sys.argv) > 1 else 80


def gmax(flow, S, ts):
    h, k = FLOW[flow]
    R = k / S
    best = np.zeros(len(ts))
    if flow == "round jet":
        for a, n in itertools.product((0.0, 0.2, 0.45, 0.7, 1.0), (1, 2, 3)):
            om, W = T.round3d(*schl, a, n, R, N=N)
            best = np.maximum(best, T.gain(om, W, ts))
    else:
        for a, b, sym in itertools.product((0.0, 0.2, 0.5, 1.0), (0.0, 0.5, 1.0, 2.0), ("sinuous", "varicose")):
            if a == 0 and b == 0:
                continue
            om, W = T.plane3d(*(gauss if flow == "plane wake" else sech2), a, b, R, sym=sym, N=N)
            best = np.maximum(best, T.gain(om, W, ts))
    return best


G = {}
for flow in FLOW:
    h = FLOW[flow][0]
    G[flow] = np.array([gmax(flow, S, Cs * h / S) for S in Ss])       # [iS, ic]; T in profile units
    print(flow)
    for iS, S in enumerate(Ss):
        print(f"  S = {S:.4f}  R = {FLOW[flow][1]/S:7.2f}  G(T=c/S) for c = {Cs}: {np.round(G[flow][iS], 2)}")


def solve_S(flow, ic, Gs):
    """Largest S with G >= Gs (G falls as S rises: shorter horizon, more damping). None if never reached."""
    g = np.log(G[flow][:, ic])
    above = np.where(g >= np.log(Gs))[0]
    if len(above) == 0:
        return None
    i = above.max()
    if i == len(Ss) - 1:
        return np.inf
    f = (g[i] - np.log(Gs)) / (g[i] - g[i + 1])
    return float(np.exp(np.log(Ss[i]) + f * (np.log(Ss[i + 1]) - np.log(Ss[i]))))


print("\nS solving G(c/S; k/S) = G*, and whether all three flows are in band")
for ic, c in enumerate(Cs):
    for Gs in Gstars:
        sol = {f: solve_S(f, ic, Gs) for f in FLOW}
        ok = all(v is not None and np.isfinite(v) and BAND[f][0] <= v <= BAND[f][1] for f, v in sol.items())
        txt = "  ".join(f"{f}: {('-' if v is None else f'{v:.3f}')}" for f, v in sol.items())
        rp = (sol['round jet'] / sol['plane jet']) if all(sol[f] not in (None, np.inf) for f in ('round jet', 'plane jet')) else float('nan')
        wp = (sol['plane wake'] / sol['plane jet']) if all(sol[f] not in (None, np.inf) for f in ('plane wake', 'plane jet')) else float('nan')
        print(f"c = {c:4.2f} G* = {Gs:6.1f}  {txt}  round/plane {rp:.2f}  wake/jet {wp:.2f}  {'ALL IN BAND' if ok else ''}")
