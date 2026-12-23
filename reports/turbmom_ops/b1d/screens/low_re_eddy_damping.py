"""Screen S-DAMP-1: damping by the eddy's own Reynolds number (ideas/v2_low_re_damping.md, section 5).  Screen-grade.
Lines, written and committed before the first run (constants of version 1, unchanged; one candidate form, version 1 beside it):
  L1  friction at equal bulk Reynolds number within 2% (channel Re_tau 150, pipe Re_b 5300) and 3% (channel Re_tau 109).
  L2  model length over the simulation's, sqrt(-uv)/|dU/dy|, averaged over y+ 10 to 40 at the simulation's Re_tau: within 10%
      of 1 and nearer to 1 than version 1, in all three flows.  Says whether the damping region is what is repaired.
  L3  U_c+ - U+(half depth) at the simulation's Re_tau within 1.5% of U_c+: the gain may not come from a laminar core.
  L4  no data: friction at equal bulk Reynolds number moves by at most 1% at Re_tau 1000 and 0.2% at 10000.
L1 or L2 missed: the form is not the repair.  L3 missed: whatever L1 says, nothing is claimed about the damping.
L4 missed: the high-Re layer is not kept and the form is rejected as it stands.
Data: Iwamoto, Suzuki & Kasagi 2002 (CH12__PG.WL6, .WL7; database terms: only percentages and ratios are printed), from
data/sources/kasagi/ or the directory given; El Khoury et al. 2013, committed.  No benchmark row is solved."""
raise RuntimeError("closed 2026-12-23: this script solves candidates at channel Re_tau 1000 (open-channel row 19) without the row guard, also when it is only "
                   "imported. Reason: reports/turbmom_ops/b1d/screens/low_re_unguarded.md. The version that made the committed output: commit b9253d58.")
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import eddy_damping as E  # noqa: E402

where = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "sources" / "kasagi"
FORMS = (("version 1", False), ("eddy damping", True))


def table(text, head):
    """the numeric block that follows the first comment line matching head."""
    lines = text.splitlines()
    i = next(k for k, s in enumerate(lines) if re.search(head, s))
    rows = []
    for s in lines[i + 1:]:
        try:
            rows.append([float(v) for v in s.split()])
        except ValueError:
            if rows:
                break
            continue
        if not rows[-1]:
            rows.pop()
            if rows:
                break
    return np.array(rows)


def kasagi(name):
    text = (where / name).read_text(errors="replace")
    Rt, Rm = (float(re.search(rf"{k} = 2?\*?delta\*\w+/nu = ([\d.]+)", text).group(1)) for k in ("Re_tau", "Re_m"))
    mean = table(text, r"# j +y/delta +y\+ +u_mean")
    flux = table(text, r"# j +y/delta +y\+ +-uv +d\(u_mean\)/dy")
    mean, flux = (t[np.argsort(t[:, 2])] for t in (mean, flux))
    return dict(Rt=Rt, half=Rm / 2, y=mean[:, 2], U=mean[:, 3], yf=flux[:, 2], uv=flux[:, 3], S=flux[:, 4], pipe=False)


def khoury():
    path = ROOT / "data/wall_budget_dns/pipe_el_khoury/pipe_180.dat"
    t = np.loadtxt(path)
    y, S, uv = t[:, 1], np.abs(t[:, 6]), np.abs(t[:, 5])
    U = np.r_[0.0, np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))]
    return dict(Rt=y.max() / t[:, 0].max(), half=2650.0, y=y, U=U, yf=y, uv=uv, S=S, pipe=True)


print("Screen S-DAMP-1 (screen-grade)")
for label, data in (("channel, Re_tau about 109", kasagi("CH12__PG.WL6")), ("channel, Re_tau about 150", kasagi("CH12__PG.WL7")),
                    ("pipe, Re_b 5300", khoury())):
    Rt, pipe = data["Rt"], data["pipe"]
    # the source against itself: total stress, and S against dU/dy
    total = data["S"] + data["uv"] - (1 - data["yf"] / Rt)
    slope = np.gradient(data["U"], data["y"])
    band = (data["yf"] > 10) & (data["yf"] < 40)
    off = np.max(np.abs(np.interp(data["yf"][band], data["y"], slope) / data["S"][band] - 1))
    print(f"\n{label}: source checks: total stress off by at most {100 * np.max(np.abs(total)):.2f}% of tau_w; "
          f"dU/dy against its table {100 * off:.1f}%")
    lt = np.sqrt(np.maximum(data["uv"], 0)) / np.abs(data["S"])
    Uc = data["U"][-1]
    core = Uc - np.interp(Rt / 2, data["y"], data["U"])
    for form, eddy in FORMS:
        cf = [E.wall_stress_change(E.friction_at_bulk(data["half"], Rt, n, pipe, eddy), Rt) for n in (800, 1600)]
        y, U, S, _ = E.linear_stress(Rt, 1600, pipe, eddy)
        lm = np.sqrt(np.maximum(1 - y / Rt - S, 0)) / np.maximum(S, 1e-300)
        ratio = np.interp(data["yf"][band], y, lm) / lt[band]
        mean = np.trapezoid(ratio, data["yf"][band]) / np.ptp(data["yf"][band])
        mine = U[-1] - np.interp(Rt / 2, y, U)
        print(f"  {form:13s} L1 friction {cf[0]:+.2f}% (800) {cf[1]:+.2f}% (1600) | L2 length ratio {mean:.3f} "
              f"(range {ratio.min():.3f} to {ratio.max():.3f}) | L3 core {100 * (mine - core) / Uc:+.2f}% of U_c")
print("\nL4, no data: friction change from version 1 at equal bulk Reynolds number")
for Rt in (1000.0, 10000.0):
    half = Rt * E.linear_stress(Rt, 3200)[3]
    out = [E.wall_stress_change(E.friction_at_bulk(half, Rt, n, False, True), E.friction_at_bulk(half, Rt, n)) for n in (1600, 3200)]
    print(f"  channel Re_tau {Rt:.0f}: {out[0]:+.3f}% (1600) {out[1]:+.3f}% (3200)")
