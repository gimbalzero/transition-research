"""cleanslate T2 (row A29), frozen in ASSUMPTIONS.md section 2 at 78f1af7. Screen-grade.

P/eps at y/delta in {0.05,0.10,0.15,0.20} (kept where y+ >= 30) and {0.3,0.4,0.5}; linear interpolation on each
source grid. Pass |P/eps-1| <= 0.10 everywhere in a region, fail >= 0.25 anywhere; regions graded separately.
Resolution check: every other source point, > 2% change of P/eps -> inconclusive.
"""
import numpy as np
import cs_data as cd

LOG = [0.05, 0.10, 0.15, 0.20]
OUT = [0.3, 0.4, 0.5]


def ratio(d, yd):
    return np.interp(yd, d["yd"], d["P"]) / np.interp(yd, d["yd"], d["eps"])


def main():
    flows = {"ch1000": cd.lm_channel(1000), "ch5200": cd.lm_channel(5200), "cou500": cd.lm_couette(),
             "pipe1000": cd.ek_pipe(1000), "zpg4060": cd.zpg_bl("4060")}
    print(cd.header())
    print("# T2: P/eps = 1 point by point? (A29)")
    res = {"log": [], "outer": []}
    for name, d in flows.items():
        rng = (d["yd"] >= 0.04) & (d["yd"] <= 0.55)
        ok = bool(np.all(d["eps"][rng] > 0))
        print(f"{name}: eps > 0 on 0.04<=y/delta<=0.55: {ok}")
        if not ok:
            print(f"  {name} UNUSABLE")
            continue
        t = cd.thin(d)
        for region, pts in (("log", LOG), ("outer", OUT)):
            for yd in pts:
                yp = float(np.interp(yd, d["yd"], d["yp"]))
                if region == "log" and yp < 30:
                    print(f"  {name} y/delta={yd:.2f} y+={yp:.1f} < 30: dropped")
                    continue
                r, rt = float(ratio(d, yd)), float(ratio(t, yd))
                ch = abs(rt - r) / abs(r)
                res[region].append((name, yd, yp, r, ch))
                print(f"  {name:8s} {region:5s} y/delta={yd:.2f} y+={yp:7.1f} P/eps={r:.3f} "
                      f"|P/eps-1|={abs(r-1):.3f} thinned change {100*ch:.2f}%")
    for region, lst in res.items():
        dev = [abs(r - 1) for _, _, _, r, _ in lst]
        unres = [x for x in lst if x[4] > 0.02]
        worst = max(lst, key=lambda x: abs(x[3] - 1))
        if unres:
            v = "INCONCLUSIVE (unresolved points: " + ", ".join(f"{x[0]}@{x[1]}" for x in unres) + ")"
        elif max(dev) <= 0.10:
            v = "PASS"
        elif max(dev) >= 0.25:
            v = "FAIL"
        else:
            v = "PARTIAL"
        print(f"\nregion {region}: max |P/eps-1| = {max(dev):.3f} at {worst[0]} y/delta={worst[1]}; "
              f"points beyond 0.10: {sum(d > 0.10 for d in dev)}/{len(dev)}, beyond 0.25: {sum(d >= 0.25 for d in dev)}")
        print(f"VERDICT T2 {region} (screen-grade): {v}")


if __name__ == "__main__":
    main()
