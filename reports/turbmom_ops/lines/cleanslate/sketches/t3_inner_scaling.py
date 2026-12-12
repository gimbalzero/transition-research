"""cleanslate T3 (row A22), frozen in ASSUMPTIONS.md section 2 at 78f1af7. Screen-grade.

Spread D = (max-min)/mean of U+ and k+ across channels Re_tau 550, 950, 2000 (Hoyas & Jimenez) and 1000, 5200
(Lee & Moser) at y+ in {5,10,15,30,50,100}. U+: pass D<=0.01 at y+<=30 and <=0.02 at 50,100; fail >=0.05.
k+: pass D<=0.03; fail >=0.10. Resolution check (amendment 1, made before the run): every other source point;
the 2% test applies to each case's interpolated U+ and k+; the change of D is printed for information.
"""
import numpy as np
import cs_data as cd

YP = [5, 10, 15, 30, 50, 100]


def main():
    cases = {"hj550": cd.hj_channel(550), "hj950": cd.hj_channel(950), "lm1000": cd.lm_channel(1000),
             "hj2000": cd.hj_channel(2000), "lm5200": cd.lm_channel(5200)}
    print(cd.header())
    print("# T3: U+ and k+ independent of Re_tau at y+ <= 100? (A22)")
    retau = {"hj550": 550, "hj950": 950, "lm1000": 1000, "hj2000": 2000, "lm5200": 5200}
    verdict = {}
    for q in ("U", "k"):
        print(f"\nquantity {q}+")
        worst, unres = 0.0, []
        fail = False
        okpass = True
        for yp in YP:
            v = {n: float(np.interp(yp, c["yp"], c[q])) for n, c in cases.items()}
            vt = {n: float(np.interp(yp, cd.thin(c)["yp"], cd.thin(c)[q])) for n, c in cases.items()}
            for n in v:
                if abs(vt[n] - v[n]) / abs(v[n]) > 0.02:
                    unres.append(f"{n}@y+={yp}")
            a = np.array(list(v.values()))
            at = np.array(list(vt.values()))
            Dv = (a.max() - a.min()) / a.mean()
            Dt = (at.max() - at.min()) / at.mean()
            order = sorted(v, key=lambda n: retau[n])
            mono = all(np.diff([v[n] for n in order]) >= 0) or all(np.diff([v[n] for n in order]) <= 0)
            if q == "U":
                tol = 0.01 if yp <= 30 else 0.02
                bad = 0.05
            else:
                tol, bad = 0.03, 0.10
            okpass &= Dv <= tol
            fail |= Dv >= bad
            worst = max(worst, Dv)
            vals = " ".join(f"{n}={v[n]:.4f}" for n in order)
            print(f"  y+={yp:4d} D={Dv:.4f} (pass<={tol}, fail>={bad}) monotone in Re_tau: {mono}; "
                  f"y+/Re_tau range {yp/5200:.4f}-{yp/550:.4f}; D thinned {Dt:.4f}\n      {vals}")
        if unres:
            verdict[q] = "INCONCLUSIVE (unresolved: " + ", ".join(unres) + ")"
        elif okpass:
            verdict[q] = "PASS"
        elif fail:
            verdict[q] = "FAIL"
        else:
            verdict[q] = "PARTIAL"
        print(f"VERDICT T3 {q}+ (screen-grade): {verdict[q]}  (max D = {worst:.4f})")


if __name__ == "__main__":
    main()
