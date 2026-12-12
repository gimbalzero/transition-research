"""I12 audition, Couette core (screen-grade): d_op = 2 pi/(4.7 beta*) at y_c = 0.3 h and 0.5 h from meanop.optimal_map
(symmetric operator; parity -1 channel, +1 Couette), Re_tau about 550 / 507. Usage: N keep bratio nT"""
import sys, time
import numpy as np
from turbmom import meanop
from turbmom.data import _numeric_rows

R = "/home/user/transition-research/data/"
N, keep, br, nT = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])


def prof(kind):
    if kind == "channel":
        a = np.array([[float(v) for v in l.split()] for l in open(R + "channel_dns/hoyas_jimenez_Re550.prof")
                      if l.strip() and not l.lstrip().startswith("%")])
        eta, U = a[:, 0], a[:, 2]; Re = a[-1, 1] / a[-1, 0]
    else:
        a = _numeric_rows(R + "couette_dns/coue507.dat"); eta, U = a[:, 0], a[:, 2]; Re = a[-1, 1] / a[-1, 0]
    dU = np.gradient(U, eta)
    return (lambda e: np.interp(e, eta, dU)), Re


def dop(m, yq):
    T, bs, G, yc, wd = np.array(m).T
    idx = np.where((yc[:-1] - yq) * (yc[1:] - yq) <= 0)[0]
    if len(idx) == 0:
        return np.nan, False
    i = idx[0]; f = (yq - yc[i]) / (yc[i + 1] - yc[i]) if yc[i + 1] != yc[i] else 0.0
    b = np.exp(np.log(bs[i]) + f * (np.log(bs[i + 1]) - np.log(bs[i])))
    return 2 * np.pi / (4.7 * b), bool(np.all(np.diff(yc[: i + 2]) >= 0))


betas = np.exp(np.arange(np.log(0.8), np.log(60) + 1e-9, np.log(br)))
Tp = np.geomspace(20, 6e4, nT)
out = {}
for kind, par in (("channel", -1), ("couette", 1)):
    t0 = time.time(); f, Re = prof(kind)
    m = meanop.optimal_map(f, Re, N, betas, Tp, parity=par, keep=keep)
    yc = np.array(m)[:, 3]
    out[kind] = {yq: dop(m, yq) for yq in (0.3, 0.5)}
    print(f"{kind}: Re_tau {Re:.0f}; y_c range {yc.min():.3f}-{yc.max():.3f}; d_op(0.3) {out[kind][0.3][0]:.4f} (mono {out[kind][0.3][1]}), "
          f"d_op(0.5) {out[kind][0.5][0]:.4f} (mono {out[kind][0.5][1]}) ({time.time() - t0:.0f} s)", flush=True)
for yq in (0.3, 0.5):
    print(f"d_op(Couette)/d_op(channel) at y/h {yq}: {out['couette'][yq][0] / out['channel'][yq][0]:.3f}  (KILL if < 1.2)")
print(f"settings N {N} keep {keep} beta ratio {br} T points {nT}")
