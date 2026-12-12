"""cleanslate T1 (rows A16-A18), frozen in ASSUMPTIONS.md section 2 at 78f1af7. Screen-grade.

N = -u'v'+/(dU+/dy+), zeta = y+^2 dU+/dy+, wall-side branch (wall to first local max of zeta), N >= 1,
bins of width 0.1 in ln zeta, per-bin per-flow median N, R = max/min over flows in bins with >= 2 flows.
Pass R_max <= 1.25, fail R_max >= 2.0. Resolution check: every other source point, > 2% change -> inconclusive.
"""
import numpy as np
import cs_data as cd

W = 0.1


def branch(d):
    yp, S, uv, yd = d["yp"], d["S"], d["uv"], d["yd"]
    m = yp > 0
    yp, S, uv, yd = yp[m], S[m], uv[m], yd[m]
    z = yp ** 2 * S
    stop = len(z)
    for i in range(1, len(z) - 1):
        if z[i] > z[i - 1] and z[i] > z[i + 1]:
            stop = i + 1
            break
    yp, S, uv, yd, z = yp[:stop], S[:stop], uv[:stop], yd[:stop], z[:stop]
    N = uv / S
    keep = (N >= 1) & (S > 0)
    return dict(z=z[keep], N=N[keep], yp=yp[keep], yd=yd[keep], top_yp=yp[-1], top_yd=yd[-1])


def analyse(flows):
    br = {k: branch(v) for k, v in flows.items()}
    bins = {}
    for name, b in br.items():
        idx = np.floor(np.log(b["z"]) / W).astype(int)
        for i in np.unique(idx):
            sel = idx == i
            bins.setdefault(i, {})[name] = (np.median(b["N"][sel]), np.median(b["yp"][sel]), np.median(b["yd"][sel]))
    rows = []
    for i in sorted(bins):
        if len(bins[i]) >= 2:
            Ns = [v[0] for v in bins[i].values()]
            rows.append((i, np.exp((i + 0.5) * W), max(Ns) / min(Ns), bins[i]))
    return br, rows


def main():
    flows = {"ch1000": cd.lm_channel(1000), "ch5200": cd.lm_channel(5200),
             "cou500": cd.lm_couette(), "pipe1000": cd.ek_pipe(1000)}
    print(cd.header())
    print("# T1: one local algebraic F(zeta) on the wall-side branch? (A16-A18)")
    br, rows = analyse(flows)
    for k, b in br.items():
        print(f"branch {k}: top of wall-side branch at y+={b['top_yp']:.1f}, y/delta={b['top_yd']:.3f}; "
              f"points with N>=1: {len(b['z'])}, zeta {b['z'].min():.3g}..{b['z'].max():.3g}")
    print("\n  zeta_mid   R     flows: median N (median y+, y/delta)")
    for i, zm, R, d in rows:
        s = "  ".join(f"{n}:{v[0]:.3g}({v[1]:.0f},{v[2]:.3f})" for n, v in d.items())
        print(f"{zm:10.4g} {R:6.3f}  {s}")
    Rmax = max(r[2] for r in rows)
    imax = max(rows, key=lambda r: r[2])
    _, rows_t = analyse({k: cd.thin(v) for k, v in flows.items()})
    Rmax_t = max(r[2] for r in rows_t)
    rel = abs(Rmax_t - Rmax) / Rmax
    # contiguous agreement from the lowest common bin
    agree_to = None
    for i, zm, R, d in rows:
        if R <= 1.25:
            agree_to = np.exp((i + 1) * W)
        else:
            break
    all4 = [r for r in rows if len(r[3]) == 4]
    agree4 = None
    for i, zm, R, d in all4:
        if R <= 1.25:
            agree4 = np.exp((i + 1) * W)
        else:
            break
    print(f"\nR_max = {Rmax:.3f} at zeta ~ {imax[1]:.4g}; thinned grid R_max = {Rmax_t:.3f} (change {100*rel:.1f}%)")
    print(f"contiguous agreement R<=1.25 from the lowest common bin up to zeta = {agree_to}")
    print(f"largest zeta up to which all four flows agree (R<=1.25, bins holding all four): {agree4}")
    if rel > 0.02:
        v = "INCONCLUSIVE (unresolved)"
    elif Rmax <= 1.25:
        v = "PASS"
    elif Rmax >= 2.0:
        v = "FAIL"
    else:
        v = "PARTIAL"
    print(f"VERDICT T1 (screen-grade): {v}")


if __name__ == "__main__":
    main()
