"""fpA3b: convergence check of the LOOPA3 predictions (two resolutions within 2%, standing rule). The LOOPA2 state is
recomputed on the half-bin-width grid (LOOPA2 convergence configuration (a), unchanged solver) and the LOOPA3
model-side procedure (fpA3_predict.block, unchanged) is applied to it; each quantity is compared with the committed
prediction table fpA3_prediction.json. Reads no measured data. Sandbox line A, screen-grade."""
import json
import os
import numpy as np
from multiprocessing import Pool
import la_shear as ls
import fpA3_predict as fp

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    m = ls.Model(m=8)
    r = m.solve(bracket=(0.140, 0.148))
    ls.show("bins (recomputed)", r)
    nb = m.nb
    fp.P.update(lam=r["lam"], eta0=m.eta0, delta=m.delta, b=r["b"].reshape(nb, m.N, 3))
    with Pool(4) as pool:
        res = pool.map(fp.block, range(nb), chunksize=1)
    H = sum(x[0] for x in res); R = sum(x[1] for x in res)
    w = 1.0 / fp.NH
    p0 = H[:, :, 0] / (2 * w); p1 = H[:, :, 1] / (2 * w)
    L = np.pi * ((9 * p0 - p1) / 8) / R[None, :3]
    lam = r["lam"]
    vals = dict(A1=L[0, 0] / R[0]**1.5, A2=L[1, 0] / L[0, 0], A3=L[2, 0] / L[0, 0], A4=L[0, 1] / L[0, 0], A5=L[0, 2] / L[0, 0],
                B1=lam, B2=lam / 2)
    pred = json.load(open(os.path.join(HERE, "fpA3_prediction.json")))
    worst = 0.0
    for k, v in vals.items():
        d = v / pred[k]["value"] - 1
        worst = max(worst, abs(d))
        print(f"{k} {pred[k]['name']:>20s}: base grid {pred[k]['value']:.4f}, half bin width {v:.4f} ({d:+.1%}): {'within 2%' if abs(d) < 0.02 else 'NOT within 2%'}")
    print(f"worst change {worst:.1%}; convergence of the LOOPA3 predictions (2%): {'PASS' if worst < 0.02 else 'FAIL'}")
