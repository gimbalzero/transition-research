"""POST-HOC DIAGNOSTIC for T10 (requested by the coordinator with the GO): where the matched pairs sit. Reuses the
frozen pairing function unchanged; changes no grade. Screen-grade."""
import numpy as np
import cs_data as cd
import t10_pressure_strain_locality as T


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC DIAGNOSTIC, SCREEN-GRADE"))
    flows = [T.flow(re) for re in (550, 950, 2000)]
    ret = {f["re"]: f["yp"][-1] / f["yd"][-1] for f in flows}
    for label, ymin in (("graded y+>=30", 30), ("ungraded y+>=5", 5)):
        P = T.pairs(flows, ymin)
        cross = [t for t in P if t[1] != t[3]]
        same = [t for t in P if t[1] == t[3]]
        print(f"{label}: pairs {len(P)}: cross-Re {len(cross)}, same-Re {len(same)}")
        for name, lst in (("cross-Re", cross), ("same-Re", same)):
            if not lst:
                continue
            yp = np.array([[t[2], t[4]] for t in lst])
            yd = np.array([[t[2] / ret[t[1]], t[4] / ret[t[3]]] for t in lst])
            combos = {}
            for t in lst:
                combos[(t[1], t[3])] = combos.get((t[1], t[3]), 0) + 1
            print(f"  {name}: y+ {yp.min():.1f}-{yp.max():.1f}; y/h {yd.min():.3f}-{yd.max():.3f}; "
                  f"max y+ ratio within a pair {np.max(yp.max(1) / yp.min(1)):.2f}; delta median {np.median([t[0] for t in lst]):.3f}; "
                  f"Re combos {combos}")
            hist = np.histogram(yd.ravel(), bins=[0, 0.05, 0.1, 0.2, 0.4, 0.8])[0]
            print(f"    points per y/h bin [0,.05,.1,.2,.4,.8]: {hist.tolist()}")


if __name__ == "__main__":
    main()
