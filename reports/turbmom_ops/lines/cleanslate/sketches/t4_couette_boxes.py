"""cleanslate T4 (rows A8, A15 for non-momentum stresses), frozen in ASSUMPTIONS.md amendment 3. Screen-grade.

Lee & Moser (2018) plane Couette, Re_tau ~ 500, boxes 20 pi and 100 pi, same y/delta grid. At every point with
y+ >= 5: rel = |a-b|/(|a+b|/2); z = |a-b|/sqrt(sa^2+sb^2) from the authors' stdev files (no stdev for U+).
A8 pass: every quantity at every point has rel <= 0.02 or z <= 3. A8 fail: some quantity has rel > 0.10 and z > 5 on
>= 5 consecutive grid points. Otherwise partial. A15 reading (non-momentum components): U+ passes (rel <= 0.02
everywhere) while some normal stress or k fails. Resolution check: every other grid point; R-statistics (max rel,
max z) reported on both grids; the comparison is pointwise on one shared grid, so thinning removes comparison
points without changing any value and cannot make the verdict inconclusive (amendment 3).
"""
import os
import numpy as np
import cs_data as cd

B = os.path.join(cd.D, "couette_dns_lee_moser2018", "LM_Couette_R0500_")


def load(box):
    m = cd._num(B + box + "_mean_prof.txt", 6)
    f = cd._num(B + box + "_vel_fluc_prof.txt", 9)
    fs = cd._num(B + box + "_vel_fluc_stdev.txt", 9)
    k = cd._num(B + box + "_RSTE_k_prof.txt", 9)
    ks = cd._num(B + box + "_RSTE_k_stdev.txt", 9)
    q = {"U": (m[:, 2], None), "uu": (f[:, 2], fs[:, 2]), "vv": (f[:, 3], fs[:, 3]), "ww": (f[:, 4], fs[:, 4]),
         "-uv": (-f[:, 5], fs[:, 5]), "k": (f[:, 8], fs[:, 8]), "P": (k[:, 2], ks[:, 2]), "eps": (k[:, 7], ks[:, 7])}
    return m[:, 0], m[:, 1], q


def compare(a, b, sel):
    out = {}
    for name in a:
        x, sx = a[name]
        y, sy = b[name]
        x, y = x[sel], y[sel]
        rel = np.abs(x - y) / (np.abs(x + y) / 2)
        z = None if sx is None else np.abs(x - y) / np.sqrt(sx[sel] ** 2 + sy[sel] ** 2)
        ok = rel <= 0.02 if z is None else (rel <= 0.02) | (z <= 3)
        bad = rel > 0.10 if z is None else (rel > 0.10) & (z > 5)
        run, best = 0, 0
        for v in bad:
            run = run + 1 if v else 0
            best = max(best, run)
        out[name] = dict(rel=rel, z=z, ok=bool(ok.all()), nbad=int((~ok).sum()), run=best)
    return out


def main():
    print(cd.header())
    print("# T4: Couette 20pi vs 100pi boxes (A8; A15 for non-momentum stresses)")
    yd1, yp1, a = load("020PI")
    yd2, yp2, b = load("100PI")
    assert np.allclose(yd1, yd2), "grids differ"
    print(f"Re_tau from grids: 20pi {yp1[-1]/yd1[-1]:.2f}, 100pi {yp2[-1]/yd2[-1]:.2f}")
    sel = yp2 >= 5
    full = compare(a, b, sel)
    ia = np.arange(len(yd1))[::2]
    thin = compare({k: (v[0][ia], None if v[1] is None else v[1][ia]) for k, v in a.items()},
                   {k: (v[0][ia], None if v[1] is None else v[1][ia]) for k, v in b.items()}, sel[ia])
    ysel = yd2[sel]
    for name, r in full.items():
        mr, tr = r["rel"].max(), thin[name]["rel"].max()
        line = (f"{name:4s} max rel {mr:.4f} at y/delta={ysel[r['rel'].argmax()]:.3f}; points failing pass-rule "
                f"{r['nbad']}/{len(ysel)}; longest run rel>0.10&z>5: {r['run']}; thinned max rel {tr:.4f}")
        if r["z"] is not None:
            line += f"; max z {r['z'].max():.2f} (thinned {thin[name]['z'].max():.2f})"
        print(line)
    for yq in (0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 0.99):
        i = int(np.argmin(np.abs(yd2 - yq)))
        print(f"  y/delta={yd2[i]:.3f}: " + "  ".join(f"{n}:{a[n][0][i]:.4g}/{b[n][0][i]:.4g}" for n in a))
    passA8 = all(r["ok"] for r in full.values())
    failA8 = any(r["run"] >= 5 for r in full.values())
    v = "PASS" if passA8 else ("FAIL" if failA8 else "PARTIAL")
    print(f"VERDICT T4 A8 (screen-grade): {v}")
    Uok = full["U"]["ok"]
    stress_fail = [n for n in ("uu", "vv", "ww", "k") if full[n]["run"] >= 5]
    print(f"A15 reading: U+ same to 2% everywhere: {Uok}; normal stresses or k failing: {stress_fail} -> "
          f"{'mean-equal, stress-different pair (non-momentum components)' if Uok and stress_fail else 'no such pair'}")
    print("Resolution note: the grid is shared, so thinning removes comparison points only; "
          "max statistics are reported for both grids.")


if __name__ == "__main__":
    main()
