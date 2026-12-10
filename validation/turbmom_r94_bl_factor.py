"""Result 94, post hoc (NOT adopted): factor f on T that treatment (W) would need in the ZPG boundary layer with
equal lengths (f T, f T) (eps_cap 1). f = 0.60 ... 1.00 in steps 0.05 on grid n 320 dx 0.02 (inflow 670); choice as
committed in R94.md (most C_f stations within +-2% with all H within +-2%; ties: smallest mean |C_f error|; if no f
meets the H clause, smallest mean |C_f error|), confirmed on n 640 dx 0.01.
python validation/turbmom_r94_bl_factor.py > validation/turbmom_r94_bl_factor.log"""
from multiprocessing import Pool
import numpy as np
import turbmom_r94_bl as B
from turbmom_r94_bl import R

FS = [round(0.60 + 0.05 * i, 2) for i in range(9)]

if __name__ == "__main__":
    tgt = {s: R.dns(s)[1] for s in R.STATIONS}
    ref = {q: np.array([tgt[s][q] for s in R.STATIONS]) for q in ("cf", "H")}
    jobs = [(f, 1.0, 320, 0.02, "0670") for f in FS]
    with Pool(4) as pool:
        res = dict(pool.map(B.job, jobs))
    print("Post hoc scan, pair (fT, fT), grid n320 dx0.02: error % at Re_theta " + " ".join(f"{tgt[s]['Re_theta']:.0f}" for s in R.STATIONS))
    score = {}
    for j in jobs:
        v = B.at_stations(res[j], tgt)
        e = {q: 100 * (v[q] / ref[q] - 1) for q in ("cf", "H")}
        ncf = int((np.abs(e["cf"]) <= 2).sum()); nH = int((np.abs(e["H"]) <= 2).sum()); m = float(np.mean(np.abs(e["cf"])))
        score[j[0]] = (ncf, nH, m)
        for q in ("cf", "H"):
            print(f"   f {j[0]:.2f} {q:2s} " + " ".join(f"{x:+6.2f}" for x in e[q]) + (f" | C_f in {ncf}/9, H in {nH}/9, mean|C_f err| {m:.2f}" if q == "H" else ""))
    ok = [f for f in FS if score[f][1] == 9]
    best = (max(ok, key=lambda f: (score[f][0], -score[f][2])) if ok else min(FS, key=lambda f: score[f][2]))
    print(f"chosen f = {best:.2f} ({'H within 2% at all 9' if ok else 'no f has all H within 2%: smallest mean |C_f error|'})")
    jf = (best, 1.0, 640, 0.01, "0670")
    _, r = B.job(jf)
    v = B.at_stations(r, tgt); c = B.at_stations(res[(best, 1.0, 320, 0.02, "0670")], tgt)
    for q in ("cf", "H"):
        e = 100 * (v[q] / ref[q] - 1)
        print(f"   f {best:.2f} n640 dx0.01 {q:2s} " + " ".join(f"{x:+6.2f}" for x in e)
              + f" | max grid diff {100 * np.max(np.abs(v[q] / c[q] - 1)):.2f}% | inside {int((np.abs(e) <= 2).sum())}/9")
