"""Exploration, screen-grade: how long momentum-carrying motion is kept, and by which clock, in the flows open for choosing an idea.  Page with the definition, pushed before the numbers:
reports/turbmom_ops/ideas/v2_memory_across_flows.md"""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[1] / "data"


def table(path):
    rows = []
    for line in path.read_text(errors="replace").splitlines():
        try:
            rows.append([float(x) for x in line.replace("D", "E").split()])
        except ValueError:
            continue
    n = max(map(len, rows))
    return np.array([r for r in rows if len(r) == n])


def walls():
    out = []
    for name, res in (("channel", (550, 950, 2000)), ("pipe", (500, 1140, 2000, 6000))):
        for Re in res:
            if name == "channel":
                a = table(D / f"channel_dns/hoyas_jimenez_Re{Re}.prof")
                b = table(D / f"channel_dns/hoyas_jimenez_Re{Re}.bal.kbal")
                y, U, uu, vv, ww, uv = a[:, 1], a[:, 2], a[:, 3] ** 2, a[:, 4] ** 2, a[:, 5] ** 2, -a[:, 10]
                eps = np.interp(y, b[:, 1], abs(b[:, 2]))
                h = y[-1] / a[-1, 0]
            else:
                a = table(D / f"pipe_dns/Pipe_profiles_Retau{Re}.dat")
                y, U, uu, vv, ww, uv = a[:, 0], a[:, 1], a[:, 3], a[:, 4], a[:, 5], abs(a[:, 6])
                h, eps = y[-1], np.full(len(y), np.nan)
            keep = y > 1
            y, U, uu, vv, ww, uv, eps = (x[keep] for x in (y, U, uu, vv, ww, uv, eps))
            S = np.gradient(U, y)
            k = (uu + vv + ww) / 2
            with np.errstate(divide="ignore", invalid="ignore"):
                T = uv / (vv * S)
            for region, m in (("wall", (y > 15) & (y < 30)), ("middle", (y > 100) & (y < 0.3 * h)), ("core", (y > 0.4 * h) & (y < 0.7 * h))):
                if m.sum() < 3:
                    continue
                out.append((f"{name} {Re}", region, *[np.median(x) for x in (T[m] * S[m], (T * eps / k)[m], (T * eps / vv)[m], (T * np.sqrt(vv) / y)[m], S[m] * k[m] / eps[m])]))
    return out


def shears():
    out = []
    a = table(D / "homogeneous_shear_tavoularis_corrsin1981/HOM21A.DAT")
    r = a[:, 4] * np.sqrt(a[:, 1] / a[:, 2])
    out.append(("Tavoularis-Corrsin", "steady form", np.median(r[-5:]), *[np.nan] * 4))
    runs = [("Tavoularis-Karnik " + c, table(D / f"homogeneous_shear_agard_hom21_hom22/HOM22KT{c}.DAT")[:, :6]) for c in "ABCD"]
    for c in "uwx":
        path = D / f"homogeneous_shear_rogers_moin1987/hom23{c}U.dat"
        S = float(path.read_text().split("SHEAR =")[1].split()[0])
        b = table(path)
        q = b[:, 1:4].sum(1)
        runs.append((f"Rogers-Moin S {S:.0f}", np.column_stack([b[:, 0], q, b[:, 1] / q, b[:, 2] / q, b[:, 3] / q, -b[:, 4] / q, b[:, 5] / S])))
    a = table(D / "agard_ar345_homogeneous/HOM24/velocity.dat")
    runs.append(("Sarkar", np.column_stack([a[:, 0], 2 * a[:, 1], a[:, 3] + 1 / 3, a[:, 4] + 1 / 3, a[:, 0] * 0, -a[:, 5], a[:, 1] / a[:, 6]])))
    for name, a in runs:
        t, q, vv, uv = a[:, 0], a[:, 1], a[:, 3], a[:, 5]
        g = np.gradient(np.log(uv * q + (uv <= 0)), t)
        gk = np.gradient(np.log(q), t)
        n = max(3, len(t) // 3)
        late = slice(-n - 1, -1) if len(t) > 4 else slice(None)
        T = 1 / (vv / uv - g)                                            # in units of 1/S
        e = a[:, 6] / (q / 2) if a.shape[1] > 6 else 2 * uv - gk          # loss over energy, in units of S: given, or from the energy balance
        out.append((name, "late", *[np.median(x[late]) for x in (T, T * e, T * e / (2 * vv), T * np.nan, 1 / e)]))
    return out


if __name__ == "__main__":
    rows = walls() + shears()
    print("%-22s %-12s %8s %10s %10s %14s %9s" % ("flow", "region", "T S", "T eps/k", "T eps/vv", "T sqrt(vv)/y", "S k/eps"))
    for r in rows:
        print("%-22s %-12s %8.2f %10.3f %10.2f %14.2f %9.1f" % r)
    away = [r for r in rows if r[1] != "wall"]
    for name, use in (("all", rows), ("without the wall layer", away), ("same, only flows with a known loss", [r for r in away if np.isfinite(r[3])])):
        x = np.array([r[2:6] for r in use])
        print("spread of ln, %s: " % name + "  ".join("%s %.2f (%d)" % (c, np.nanstd(np.log(x[:, i])), np.isfinite(x[:, i]).sum()) for i, c in enumerate(("1/S", "k/eps", "vv/eps", "y/sqrt(vv)"))))
