"""fp24: extract the wall-parallel eddy-shape measures frozen in SHAPE_FREEZE.md from the two-dimensional spectra of
the Hoyas-Jimenez channels (binary files from torroja.dmt.upm.es/channels/data/spectra, not committed: about 0.7 GB).
Usage: python -I fp24_shape_extract.py <directory with Re*.spe.j??>. Writes the compact derived tables in
data/channel_spectra_shape/. No model. The scoring is done by fp25_shape_score.py from those tables."""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "..", "data", "channel_spectra_shape")
PROF = os.path.join(HERE, "..", "..", "..", "data", "channel_dns")
PLANES = [(550, 8), (550, 9), (950, 8), (950, 9), (950, 10), (2000, 8), (2000, 9), (2000, 10), (2000, 11), (2000, 12), (2000, 13)]
NAMES = ["uu", "vv", "ww", "uv"]
NB, LO, HI = 48, np.log(1e-3), np.log(1e3)


def read(path):
    b = np.fromfile(path, dtype=np.uint8)
    pos, recs = 0, []
    while pos < len(b):
        n = int(np.frombuffer(b[pos:pos + 4].tobytes(), "<i4")[0])
        recs.append(b[pos + 4:pos + 4 + n]); pos += n + 8
    h = recs[0].tobytes()
    utau, re, alp, bet = np.frombuffer(h[:16], "<f4")
    mx, my, mz, nplan, nacum, jind, nvar = np.frombuffer(h[16:], "<i4")
    y = np.frombuffer(recs[1].tobytes()[4 * nplan:], "<f4")[jind - 1]
    nx1, nz1 = mx // 2, (mz + 1) // 2
    sp = [np.frombuffer(recs[2 + v].tobytes(), "<f4").reshape(nz1, nx1).astype(float) for v in range(4)]
    return dict(utau=float(utau), alp=float(alp), bet=float(bet), nacum=int(nacum), y=float(y), sp=sp)


def measures(q, kx, kz, y, cut=1.0):
    nz1, nx1 = q.shape
    nzc, nxc = int(nz1 * cut), int(nx1 * cut)
    q = q[:nzc, :nxc]; KX, KZ = np.meshgrid(kx[:nxc], kz[:nzc])
    # convention settled on uu of Re 550 plane 8 and then held: the stored one-quadrant spectrum sums directly to
    # the profile value (the doubled-weight alternative overshoots by a factor 3.9), so every mode has weight one.
    w = np.ones_like(KX)
    w[0, 0] = 0.0
    K2 = KX**2 + KZ**2; K2[0, 0] = 1.0
    wq = w * q
    tot = wq.sum()
    a = (wq * KX**2 / K2).sum() / tot
    K = np.sqrt(K2).ravel(); o = np.argsort(K); c = np.cumsum(wq.ravel()[o]) / tot
    m = y * K[o][np.searchsorted(c, 0.5)]
    return tot, a, m, wq, KX, KZ


if __name__ == "__main__":
    src = sys.argv[1]
    tag = ""
    if len(sys.argv) > 2:      # optional: planes as "re:j,re:j,..." and an output tag (used for the blind planes of fp26)
        PLANES = [tuple(int(v) for v in t.split(":")) for t in sys.argv[2].split(",")]
        tag = "_" + sys.argv[3]
    rows, dists = [], {}
    for re, j in PLANES:
        d = read(os.path.join(src, f"Re{re}.spe.j{j:02d}"))
        nz1, nx1 = d["sp"][0].shape
        kx, kz = d["alp"] * np.arange(nx1), d["bet"] * np.arange(nz1)
        prof = np.loadtxt(os.path.join(PROF, f"hoyas_jimenez_Re{re}.prof"), comments="%")
        f = lambda c: float(np.interp(d["y"], prof[:, 0], prof[:, c]))
        ref = [f(3)**2, f(4)**2, f(5)**2, f(10)]
        yplus = f(1)
        for v, name in enumerate(NAMES):
            tot, a, m, wq, KX, KZ = measures(d["sp"][v], kx, kz, d["y"])
            _, a34, m34, *_ = measures(d["sp"][v], kx, kz, d["y"], cut=0.75)
            # the Re 950 header has nacum = 1 (its README says the count was lost); the stored values are already averaged
            norm = d["nacum"] * d["utau"]**2
            ok = (KX > 0) & (KZ > 0)
            H, _, _ = np.histogram2d(np.log(KX[ok] * d["y"]), np.log(KZ[ok] * d["y"]), bins=NB, range=[[LO, HI], [LO, HI]], weights=wq[ok])
            dists[f"Re{re}_j{j:02d}_{name}"] = (H / tot).astype(np.float32)
            rows.append([re, j, d["y"], yplus, name, a, m, a34, m34, tot / norm, ref[v],
                         float(wq[:, 0].sum() / tot), float(wq[0, :].sum() / tot), d["nacum"]])
        print(f"Re {re} plane {j}: y/h {d['y']:.4f}, y+ {yplus:.0f} done", flush=True)
    with open(os.path.join(OUT, f"shape_measures{tag}.csv"), "w") as f:
        f.write("Re_tau,plane,y_over_h,y_plus,quantity,a,m,a_three_quarter_cut,m_three_quarter_cut,spectrum_sum_plus,"
                "profile_value,fraction_at_kx0,fraction_at_kz0,nacum\n")
        for r in rows:
            f.write(",".join(str(x) if isinstance(x, (int, str)) else f"{x:.6g}" for x in r) + "\n")
    np.savez_compressed(os.path.join(OUT, f"shape_distributions{tag}.npz"), log_lo=LO, log_hi=HI, nbins=NB, **dists)
