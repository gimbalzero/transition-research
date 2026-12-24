"""Reading S-DAMP-2: what shortens the near-wall length at low Re_tau, the falling stress or the end of the layer?  Screen-grade.
No model is solved.  l = sqrt(-uv)/(dU/dy) from simulations, over the same at channel Re_tau 5200 (Lee & Moser 2015), averaged
over y+ 5 to 15.  Deficit D = 1 - that mean.
Line, written before the first run.  In the zero-pressure-gradient layer the stress is nearly constant near the wall; in the pipe it
falls as 1 - y+/Re_tau.  With D at Re_tau about 360 (layer 359, pipe 360):
  D_layer / D_pipe below 0.5: the falling stress is the cause;  above 0.8: the layer's end (y/delta) is;  between: undecided.
  Void if D_pipe is under three times the spread of D_layer over Re_tau above 1000.
Second reading, no line: Re_tau D in channel and pipe.  p+ is twice as large in the pipe at equal stress gradient.
Data: Schlatter & Orlu 2010; El Khoury et al. 2013; Lee & Moser 2015; Iwamoto et al. 2002 (local only, ratios printed).
The ratio is also given for the length after dividing out version 1's own stress factors ("left over"), measured stress used."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_v1 as V  # noqa: E402

B = ROOT / "data/wall_budget_dns"
GRID = np.linspace(5, 15, 41)


def reading(y, S, uv, ratio=1.0):
    """length at GRID, and version 1's length on the measured total stress, wall units."""
    keep = (y > 1) & (y < 60)
    y, S, uv = y[keep], S[keep], np.abs(uv[keep])
    r = ratio if np.isscalar(ratio) else ratio[keep]
    return (np.interp(GRID, y, np.sqrt(uv) / S), np.interp(GRID, y, V.length(y, y, S + uv, r)), np.interp(30, y, S + uv))


def lee_moser(n):
    m = np.loadtxt(B / f"channel_lee_moser/LM_Channel_{n}_mean_prof.dat", comments="%")
    f = np.loadtxt(B / f"channel_lee_moser/LM_Channel_{n}_vel_fluc_prof.dat", comments="%")
    return reading(m[:, 1], m[:, 3], f[:, 5])


ref = lee_moser(5200)
cases = [("channel", 1000, lee_moser(1000))]
for n in (180, 360, 550, 1000):
    t = np.loadtxt(B / f"pipe_el_khoury/pipe_{n}.dat")
    cases.append(("pipe", t[:, 1].max() / t[:, 0].max(), reading(t[:, 1], np.abs(t[:, 6]), t[:, 5], 1 - t[:, 0])))
for path in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
    Rt = next(float(s.split("=")[1]) for s in path.read_text().splitlines() if "Re_{\\tau}" in s)
    t = np.loadtxt(path, comments="%")
    cases.append(("layer", Rt, reading(t[:, 1], t[:, 12], t[:, 6])))
kasagi = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/sources/kasagi"
if kasagi.is_dir():
    sys.path.insert(0, str(Path(__file__).parent))
    import contextlib
    import io
    argv, sys.argv = sys.argv, ["", str(kasagi)]
    with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
        import low_re_eddy_damping as first
    sys.argv = argv
    for name in ("CH12__PG.WL6", "CH12__PG.WL7"):
        k = first.kasagi(name)
        cases.append(("channel", k["Rt"], reading(k["yf"], k["S"], k["uv"])))

print("Reading S-DAMP-2 (screen-grade): deficit of the length at y+ 5 to 15 against channel Re_tau 5200")
print("flow     Re_tau  stress at y+ 30  deficit %  Re_tau x deficit  left over after version 1's stress factors %")
D = {}
for flow, Rt, (l, lv, t30) in sorted(cases, key=lambda c: (c[0], c[1])):
    d = 1 - np.mean(l / ref[0])
    left = 1 - np.mean((l / lv) / (ref[0] / ref[1]))
    D[flow, round(Rt)] = d
    print(f"{flow:8s} {Rt:6.0f}  {t30:12.3f}  {100 * d:9.1f}  {Rt * d:12.0f}  {100 * left:14.1f}")
layer = {k[1]: v for k, v in D.items() if k[0] == "layer"}
pipe = min((k for k in D if k[0] == "pipe"), key=lambda k: abs(k[1] - 360))
high = [v for r, v in layer.items() if r > 1000]
near = min(layer, key=lambda r: abs(r - 360))
print(f"\nD_layer/D_pipe at Re_tau about 360: {layer[near] / D[pipe]:.2f};  D_pipe over the layer's spread above Re_tau 1000: "
      f"{D[pipe] / max(np.ptp(high), 1e-12):.1f} (needs 3)")
