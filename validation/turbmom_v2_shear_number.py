"""S k/eps flow by flow, from simulation profiles held in data/: where "our shear" really is. For reports/turbmom_ops/ideas/v2_next.md.
Reads no scored friction value and prints none; the injection and suction flow is not used. Distance d from a wall is over the half gap (pipe: radius).
S = |mean shear| (curved flow: dU/dr - U/r). eps: from the source where given (channel, pipe, Couette). Curved and Couette-Poiseuille files have no
dissipation: there the value is k/|uv|, which is S k/eps if production equals dissipation ("P = eps"). Its error is shown where eps is known.
Kasagi's rotating channel (rights reserved, not in the repository) is printed only with --kasagi and only as medians; it is not in the log."""
import contextlib
import io
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
num = lambda p: np.array([[float(x) for x in l.split()] for l in Path(p).read_text(errors="replace").splitlines()
                          if l.strip() and not l.lstrip().startswith(("#", "%", "*")) and all(c in "0123456789.+-eEdD \t\r" for c in l)])
BANDS = ((0.1, 0.3), (0.3, 0.7))
out = {}


def show(name, d, S, k, uv, eps=None):
    """Medians of S k/eps, P/eps and of k/|uv| in the two bands."""
    line = []
    for a, b in BANDS:
        s = (d >= a) & (d <= b)
        est = float(np.median(k[s] / np.maximum(abs(uv[s]), 1e-12)))
        if eps is None:
            line.append(f"   -      -    {est:5.1f}" if est < 100 else "   -      -    >100 ")
            out[name, a] = est
        else:
            x = S[s] * k[s] / eps[s]
            line.append(f"{np.median(x):5.1f}  {np.median(abs(uv[s]) * S[s] / eps[s]):5.2f}  {est:5.1f}")
            out[name, a] = float(np.median(x))
    print(f"{name:<52} | " + " | ".join(line))


print(f"{'':<52} |  d 0.1 to 0.3        |  d 0.3 to 0.7")
print(f"{'flow':<52} | S k/e  P/e  P = eps | S k/e  P/e  P = eps")
for re in (950, 2000):
    p, b = num(D / f"channel_dns/hoyas_jimenez_Re{re}.prof"), num(D / f"channel_dns/hoyas_jimenez_Re{re}.bal.kbal")
    k = 0.5 * (p[:, 3]**2 + p[:, 4]**2 + p[:, 5]**2)
    show(f"plane channel, Re_tau {re}", p[:, 0], np.gradient(p[:, 2], p[:, 1]), k, p[:, 10], -b[:, 2])

ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec((ROOT / "reports/turbmom_ops/ideas/inventor/2026-12-22_stabilised_scripts/dpipe.py").read_text().replace("/home/user/transition-research/", str(ROOT) + "/"), ns)
load = ns["load"]
for N in ("0", "0.25", "0.5", "1", "2", "4"):
    ns["load"] = lambda Re, _n, N=N: load(Re, N)
    c = ns["case"](1140, float(N))
    show(f"rotating pipe, Re_tau0 1140, N {N} (axial shear)", c["y"], abs(c["dU"]), c["k"], c["rz"], c["eps"])

L = D / "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_"
f, m, b = (num(str(L) + x) for x in ("vel_fluc_prof.txt", "mean_prof.txt", "RSTE_k_prof.txt"))
show("plane Couette, Re_tau 500", f[:, 0], m[:, 3], f[:, 8], f[:, 5], b[:, 7])
a = num(D / "couette_dns/Cou2000.16pi.avg.txt")
e = [num(D / f"couette_budget_hoyas2024/Cou2000.16pi6pi.{q}.txt") for q in ("uu", "vv", "ww")]
eps = 0.5 * sum(np.interp(a[:, 0], x[:, 0], abs(x[:, 2])) for x in e)
show("plane Couette, Re_tau 2000", a[:, 0], abs(a[:, 7]), 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2), a[:, 6], eps)

for rc in ("40", "20", "10", "6", "3"):
    c = num(D / f"curved_channel_dns/R{rc}_Re40000_stats_out.dat")
    k, y = 0.5 * (c[:, 5]**2 + c[:, 6]**2 + c[:, 7]**2), c[:, 1]
    for wall, d in (("convex", 2 * y), ("concave", 2 * (1 - y))):
        show(f"curved channel, Re_b 40000, r_c/H {rc}, {wall}", d, abs(c[:, 9]), k, c[:, 8])

for i in (1, 2, 3):
    c = num(D / f"couette_poiseuille_kkh/kkh_cp{i}.dat")
    k = 0.5 * (c[:, 2]**2 + c[:, 3]**2 + c[:, 4]**2)
    for wall, d in (("fixed", c[:, 0]), ("moving", 2 - c[:, 0])):
        show(f"Couette-Poiseuille, Kuroda CP{i}, {wall} wall", d, None, k, c[:, 6])
for q in ("3000a", "6000a", "12000a"):
    c = num(D / f"couette_poiseuille_cpqs/cpqs_C{q}.dat")
    k = 0.5 * (c[:, 2]**2 + c[:, 3]**2 + c[:, 4]**2)
    for wall, d in (("loaded", 1 + c[:, 0]), ("zero-friction", 1 - c[:, 0])):
        show(f"Couette-Poiseuille, Coleman C{q}, {wall} wall", d, None, k, c[:, 5])

# pipe with the whole mean shear, axial and azimuthal, and the error of the "P = eps" estimate
print("\nRotating pipe with S = sqrt(axial^2 + A^2), A = r d(V/r)/dr")
for N in ("0.25", "0.5", "1", "2", "4"):
    ns["load"] = lambda Re, _n, N=N: load(Re, N)
    c = ns["case"](1140, float(N))
    show(f"rotating pipe, Re_tau0 1140, N {N} (whole shear)", c["y"], np.hypot(c["dU"], c["dV"] - c["Vr"]), c["k"], c["rz"], c["eps"])

if "--kasagi" in sys.argv:
    print("\nControl: S k/eps at equal y+ in each wall's own units, medians of y+ bins; Kasagi, rotating against not rotating")
    bins = ((12, 20), (20, 30), (30, 45), (45, 70), (70, 110))
    print(f"{'':<34}" + "".join(f"  y+ {a}-{b}".rjust(12) for a, b in bins) + "   wall's own Re_tau (y+ at the half gap)")
    for case, wall in (("WL7", "wall"), ("WL1", "suction"), ("WL1", "pressure"), ("WL8", "wall"), ("WL5", "suction"), ("WL5", "pressure")):
        c = np.genfromtxt(D / f"rotating_channel_budgets_kasagi/{case}_{wall}.csv", delimiter=",", names=True)
        u = np.sqrt((c["U"][1] - c["U"][0]) / (c["yp"][1] - c["yp"][0]))                  # this wall's u_tau in the file's velocity unit
        y, k = c["yp"] * u, 0.5 * (c["uu"] + c["vv"] + c["ww"])
        x = np.gradient(c["U"], c["yp"]) * k / (-0.5 * (c["uu_D"] + c["vv_D"] + c["ww_D"]))
        med = [np.median(x[(y >= a) & (y < b)]) if ((y >= a) & (y < b)).any() else np.nan for a, b in bins]
        print(f"{case + ' ' + {'wall': 'not rotating', 'suction': 'stable', 'pressure': 'unstable'}[wall]:<34}" + "".join(f"{m:12.1f}" for m in med) + f"   {y.max() / c['y_d'].max():.0f}")
if "--kasagi" in sys.argv:
    for case, h in (("WL1", None), ("WL5", None)):
        for wall in ("pressure", "suction"):
            c = np.genfromtxt(D / f"rotating_channel_budgets_kasagi/{case}_{wall}.csv", delimiter=",", names=True)
            k = 0.5 * (c["uu"] + c["vv"] + c["ww"])
            eps = -0.5 * (c["D_uu"] + c["D_vv"] + c["D_ww"]) if "D_uu" in c.dtype.names else -0.5 * (c["uu_D"] + c["vv_D"] + c["ww_D"])
            show(f"rotating channel, Kasagi {case}, {wall} wall", c["y_d"], abs(np.gradient(c["U"], c["yp"])), k, c["uv"], eps)
