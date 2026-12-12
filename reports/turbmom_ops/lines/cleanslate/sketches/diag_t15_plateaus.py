"""POST-HOC DIAGNOSTIC for T15 (requested by the coordinator with the GO; not a frozen test). Screen-grade.
Per flow: the T15 plateau's y+ and y/delta range, its level and in-plateau spread (max-min over mean, and rms about
the mean); and, ungraded, the least-squares slope of Xi against y/delta over the whole T15 window (30 <= y+,
y/delta <= 0.25) and over 0.05 <= y/delta <= 0.25 (the published alternative to a plateau: Xi = 1/kappa + c y/delta)."""
import numpy as np
import cs_data as cd
import t15_overlap_layer as T


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC DIAGNOSTIC, SCREEN-GRADE"))
    for n, (yp, yd, xi) in T.flows(1).items():
        y1, y2, r, lev = T.plateau(yp, yd, xi)
        m = (yp >= y1) & (yp <= y2) & np.isfinite(xi)
        sp = (xi[m].max() - xi[m].min()) / xi[m].mean()
        rms = np.sqrt(np.mean((xi[m] - xi[m].mean()) ** 2)) / xi[m].mean()
        w = (yp >= 30) & (yd <= 0.25) & np.isfinite(xi)
        s1 = np.polyfit(yd[w], xi[w], 1)
        w2 = (yd >= 0.05) & (yd <= 0.25) & (yp >= 30) & np.isfinite(xi)
        s2 = np.polyfit(yd[w2], xi[w2], 1) if w2.sum() > 3 else (np.nan, np.nan)
        print(f"{n}: plateau y+ {y1:.1f}-{y2:.1f}, y/delta {yd[m].min():.4f}-{yd[m].max():.4f}; level {lev:.4f} "
              f"(1/level {1/lev:.4f}); spread {sp:.4f}, rms {rms:.4f}; slope dXi/d(y/delta) window {s1[0]:+.3f} "
              f"(intercept {s1[1]:.3f}), 0.05-0.25 {s2[0]:+.3f} (intercept {s2[1]:.3f})")


if __name__ == "__main__":
    main()
