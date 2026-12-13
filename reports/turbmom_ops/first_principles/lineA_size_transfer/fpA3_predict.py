"""fpA3_predict: length scales and growth rates of the LOOPA2 base state, as frozen in LOOPA3_FREEZE.md.
Reads no measured data. Writes fpA3_prediction.json. Sandbox line A, screen-grade."""
import json
import os
import numpy as np
from multiprocessing import Pool
import la_shear as ls

HERE = os.path.dirname(os.path.abspath(__file__))
NH = 5
P = {}


def block(j0):
    lam, eta0, delta, b = P["lam"], P["eta0"], P["delta"], P["b"]
    G = ls.G
    S4, lnmag, dt, nt, g = G["S4"], G["lnmag"], G["dt"], G["nt"], G["grid"]
    N = g.N
    lk0 = np.log(ls.KMIN) + (j0 + 0.5) * delta
    bj = b[j0]                                                    # (N, 3)
    W = np.ones(N)
    H = np.zeros((3, 3, NH)); R = np.zeros(4)
    k0 = g.k
    for s in range(0, nt, 250):
        idx = np.arange(s, min(s + 250, nt))
        tm = (idx + 0.5) * dt
        lk = lk0 + lnmag[idx].astype(float) + 0.5 * lam * tm[:, None]
        h = eta0 * np.exp(lk * (2.0 / 3.0))
        cum = np.cumsum(h * dt, 0)
        dwell = W[None] * np.exp(-(cum - h * dt)) * np.exp(-lam * tm)[:, None] * (-np.expm1(-h * dt)) / h
        e = np.einsum("tn,tncs,nc->tns", dwell, S4[idx].astype(float), bj)       # uu, vv, ww, -uv at each point
        R += e.sum((0, 1))
        ky = k0[None, :, 1] - tm[:, None] * k0[None, :, 0]
        mag = np.exp(lnmag[idx].astype(float))
        nvec = [np.abs(np.broadcast_to(k0[None, :, 0], ky.shape)) / mag, np.abs(ky) / mag, np.abs(np.broadcast_to(k0[None, :, 2], ky.shape)) / mag]
        ek = e[..., :3] * np.exp(-lk)[..., None]
        for l in range(3):
            ib = np.minimum((nvec[l] * NH).astype(int), NH - 1).ravel()
            for a in range(3):
                H[l, a] += np.bincount(ib, ek[..., a].ravel(), NH)
        W = W * np.exp(-cum[-1])
        if s + 250 < nt and np.max(W) * np.exp(-lam * tm[-1]) * np.max(G["trmax"][idx[-1]:]) < 1e-9:
            break
    return H, R


if __name__ == "__main__":
    base = json.load(open(os.path.join(HERE, "fpA2_base.json")))
    st = np.load(os.path.join(HERE, "fpA2_base_state.npz"))
    g = ls.precompute(16, 32, 0.02)
    nb = len(base["kap"])
    P.update(lam=float(st["lam"]), eta0=base["eta0"], delta=base["delta"], b=st["b"].astype(float).reshape(nb, g.N, 3))
    with Pool(4) as pool:
        res = pool.map(block, range(nb), chunksize=1)
    H = sum(r[0] for r in res); R = sum(r[1] for r in res)
    w = 1.0 / NH
    p0 = H[:, :, 0] / (2 * w); p1 = H[:, :, 1] / (2 * w)
    pe = (9 * p0 - p1) / 8                                        # even extrapolation to zero
    L = np.pi * pe / R[None, :3]; Lfirst = np.pi * p0 / R[None, :3]   # L[l, a] = L_aa,l
    lam = P["lam"]
    print(f"consistency: stresses from this pass uu vv ww -uv = {R[0]:.4f} {R[1]:.4f} {R[2]:.4f} {R[3]:.4f} (P/eps of the base run {base['PE']:.4f})")
    names = dict(A1="L11,1 eps/u1'^3", A2="L11,2/L11,1", A3="L11,3/L11,1", A4="L22,1/L11,1", A5="L33,1/L11,1", B1="d ln q2/d(St)",
                 B2="d ln L11,1/d(St)", SL="S L11,1/u1'", R1="L22,2/L11,1", R2="L33,3/L11,1")

    def groups(L):
        return dict(A1=L[0, 0] / R[0]**1.5, A2=L[1, 0] / L[0, 0], A3=L[2, 0] / L[0, 0], A4=L[0, 1] / L[0, 0], A5=L[0, 2] / L[0, 0],
                    B1=lam, B2=lam / 2, SL=L[0, 0] / R[0]**0.5, R1=L[1, 1] / L[0, 0], R2=L[2, 2] / L[0, 0])

    ge, gf = groups(L), groups(Lfirst)
    out = {}
    for k in names:
        spread = abs(gf[k] / ge[k] - 1)
        out[k] = dict(name=names[k], value=float(ge[k]), first_bin=float(gf[k]), predicted=bool(spread <= 0.15))
        print(f"{k}  {names[k]:>20s} = {ge[k]:.4f}   (first bin alone {gf[k]:.4f}, difference {spread:.1%}{'' if spread <= 0.15 else ': NOT PREDICTED'})")
    print("histogram of (energy/kappa) of u against |k_x|/|k| (the 5 bins, relative):", " ".join(f"{v:.3f}" for v in H[0, 0, :5] / H[0, 0, 0]))
    json.dump(out, open(os.path.join(HERE, "fpA3_prediction.json"), "w"), indent=1)
