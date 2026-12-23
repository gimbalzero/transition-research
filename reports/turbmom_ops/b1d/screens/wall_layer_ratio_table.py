"""Ratios for the growers of idea round two: shear and mixing length at fixed y+ over the channel's at Re_tau 5186.
Simulations alone: no model, no fit, no candidate, no row's data.  Asked for by the round's lead because the channel files can't be fetched from every machine.
Channel 109 and 150: K. Iwamoto, Y. Suzuki, N. Kasagi, database of fully developed channel flow, THTLAB, CH12__PG.WL6 and WL7 (thtlab.jp/DNS); Iwamoto (2002), THTLAB ILR-0201;
Iwamoto, Suzuki & Kasagi (2002), Int. J. Heat Fluid Flow 23, 678-689.  The files stay local (data/sources/kasagi); only ratios to two decimals are printed.
Pipe: El Khoury et al. (2013).  Plate: Schlatter & Orlu (2010).  Reference: Lee & Moser (2015).
l+ = sqrt(-uv+)/S+ with each file's own -uv+; the reference's from the exact balance.
   python reports/turbmom_ops/b1d/screens/wall_layer_ratio_table.py > reports/turbmom_ops/b1d/screens/wall_layer_ratio_table_output.txt"""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data"
AT = np.array([5, 7, 10, 15, 20, 30, 40.0])
FINE = np.linspace(5, 40, 71)


def kasagi(name):
    t = {}
    head = None
    for line in open(D / "sources/kasagi" / name):
        w = line.split()
        if line.startswith("# j"):
            if head and "d(u_mean)/dy" in head:
                break
            head = w[1:]
            t = {}
        elif head and not line.startswith("#") and len(w) == len(head):
            t[int(w[0])] = [float(v) for v in w[1:]]
    a = np.array([t[k] for k in sorted(t)])
    y, uv, S = a[:, 1], a[:, head.index("-uv") - 1], a[:, head.index("d(u_mean)/dy") - 1]
    return y, S / S[0], uv, a[-1, 1]


def pipe(name):
    a = np.loadtxt(D / "wall_budget_dns/pipe_el_khoury" / name)
    return a[:, 1], -a[:, 6], a[:, 5], a[-1, 1] / a[-1, 0]


def plate(name):
    a = np.loadtxt(D / "bl_dns" / name, comments="%")
    return a[:, 1], a[:, 12], -a[:, 6], None


def at(y, v, x):
    return np.exp(np.interp(np.log(x), np.log(y[1:]), np.log(np.maximum(v[1:], 1e-12))))


t = np.loadtxt(D / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
Re0 = t[-1, 1] / t[-1, 0]


def ref(x):
    s = at(t[:, 1], t[:, 3], x)
    return s, np.sqrt(1 - x / Re0 - s) / s


CASES = [("channel 109", kasagi, "CH12__PG.WL6"), ("channel 150", kasagi, "CH12__PG.WL7"), ("pipe 181", pipe, "pipe_180.dat"), ("pipe 361", pipe, "pipe_360.dat"),
         ("pipe 550", pipe, "pipe_550.dat"), ("pipe 1000", pipe, "pipe_1000.dat"), ("plate 252", plate, "vel_0670_dns.prof"), ("plate 359", plate, "vel_1000_dns.prof")]
print("ratio to the channel at Re_tau 5186, at equal y+")
print("y+                    ", *(f"{a:5.0f}" for a in AT), "   mean ln, y+ 10-40   mean ln, y+ 5-40   own balance off by at most, y+ 5-40")
for name, reader, f in CASES:
    y, S, uv, Re = reader(f)
    for q in ("S+", "l+"):
        r = []
        for x in (AT, FINE):
            s, u = at(y, S, x), at(y, uv, x)
            s0, l0 = ref(x)
            r.append(s / s0 if q == "S+" else np.sqrt(u) / s / l0)
        g = np.log(r[1])
        off = "" if Re is None or q == "l+" else f"{np.max(np.abs(at(y, S, FINE) + at(y, uv, FINE) - 1 + FINE / Re)):.3f}"
        print(f"{name:12s} {q} ratio ", *(f"{v:5.2f}" for v in r[0]), f"   {g[FINE >= 10].mean():+.3f}              {g.mean():+.3f}             {off}")
