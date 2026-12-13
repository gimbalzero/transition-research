"""fpB6: does -uv/vv differ between wall flows only away from the wall? As frozen in LOOPB6_FREEZE.md (d4f4285).
Owner sandbox, line B, 2026-12-13. Screen-grade. No model is run. Exits non-zero if the frozen criterion FAILS."""
import csv
import glob
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data")
PRED = 0.127 / 0.182


def rows(path, mincol=6):
    out = []
    for ln in open(path, errors="replace"):
        try:
            v = [float(t) for t in ln.split()]
        except ValueError:
            continue
        if len(v) >= mincol:
            out.append(v)
    n = max(set(len(r) for r in out), key=[len(r) for r in out].count)
    return np.array([r for r in out if len(r) == n])


def load(kind, path):
    """Returns Re_tau, y/delta, y+, uu, vv, ww, |uv| (wall units)."""
    if kind == "sillero":
        a = np.array([[float(v) for v in r] for r in list(csv.reader(open(path)))[1:]])
        yd, yp, uu, vv, ww, uv = a[:, 0], a[:, 1], a[:, 4], a[:, 5], a[:, 6], np.abs(a[:, 7])
        k = int(np.argmin(np.abs(yd - 1)))
        return yp[k] / yd[k], yd, yp, uu, vv, ww, uv
    a = rows(path)
    if kind == "pipe":
        yp, uu, vv, ww, uv = a[:, 0], a[:, 3], a[:, 4], a[:, 5], np.abs(a[:, 6])
    elif kind == "open":                                 # y+, U+, u2, v2, w2, uv
        yp, uu, vv, ww, uv = a[:, 0], a[:, 2], a[:, 3], a[:, 4], np.abs(a[:, 5])
    elif kind == "lm":                                   # y/delta, y+, u'u', v'v', w'w', u'v'
        return a[-1, 1] / a[-1, 0], a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], np.abs(a[:, 5])
    else:                                                # y/h, y+, U+, u', v', w', ..., uv (r.m.s.)
        j = 10 if kind == "channel" else 6
        yd, yp, uu, vv, ww, uv = a[:, 0], a[:, 1], a[:, 3] ** 2, a[:, 4] ** 2, a[:, 5] ** 2, np.abs(a[:, j])
        k = int(np.argmax(yp))
        return yp[k] / abs(yd[k]), np.abs(yd), yp, uu, vv, ww, uv
    ret = yp.max()
    return ret, yp / ret, yp, uu, vv, ww, uv


P = lambda *p: os.path.join(DATA, *p)
sets = [("pipe", "pipe", P("pipe_dns", f"Pipe_profiles_Retau{r}.dat"), "used as median") for r in (2000, 3000, 6000, 12000)]
sets += [("channel", "channel", P("channel_dns", "hoyas_jimenez_Re2000.prof"), "used as median"),
         ("channel", "channel", P("channel_dns", "lozano_jimenez_Re4200.prof"), "used as median"),
         ("channel", "lm", P("wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_vel_fluc_prof.dat"), "used as median"),
         ("Couette", "couette", P("couette_dns", "Cou2000.16pi.avg.txt"), "used as median")]
sets += [("open channel", "open", P("open_channel_dns", f"oc_Retau{r}_profiles.dat"), "unused") for r in (2000, 3000, 6000)]
sets += [("boundary layer", "sillero", f, "unused") for f in sorted(glob.glob(P("bl_zpg_sillero2013", "profile_ReTheta_*.csv")))]
print(f"prediction: -uv/vv = {PRED:.3f} in every flow; differences between flows only away from the wall")
print("flow            file                               Re_tau   inner (pts)    outer (pts)   full window   status")
vals = {}
for flow, kind, path, status in sets:
    ret, yd, yp, uu, vv, ww, uv = load(kind, path)
    r = uv / vv
    inner = (yp >= 100) & (yd <= 0.06)
    outer = (yd >= 0.10) & (yd <= 0.15)
    full = (yp > 3 * np.sqrt(ret)) & (yd < 0.15)
    if ret < 1900:
        print(f"{flow:15s} {os.path.basename(path):34s} {ret:6.0f}   below Re_tau 1900, not scored; full window {np.median(r[full]):.3f} ({np.median(r[full])/PRED-1:+.1%})   {status}")
        continue
    if inner.sum() < 3 or outer.sum() < 3:
        print(f"{flow:15s} {os.path.basename(path):34s} {ret:6.0f}   fewer than 3 points in a sub-window ({inner.sum()}, {outer.sum()}): FAIL of execution")
        sys.exit(1)
    vi, vo, vf = np.median(r[inner]), np.median(r[outer]), np.median(r[full])
    vals.setdefault(flow, []).append((vi, vo, vf))
    print(f"{flow:15s} {os.path.basename(path):34s} {ret:6.0f}   {vi:.3f} ({inner.sum():3d})    {vo:.3f} ({outer.sum():3d})   {vf:.3f} ({vf/PRED-1:+.1%})   {status}")
flows = list(vals)
fi = np.array([np.mean([v[0] for v in vals[f]]) for f in flows])
fo = np.array([np.mean([v[1] for v in vals[f]]) for f in flows])
print("flow values:    " + ";  ".join(f"{f}: inner {a:.3f} ({a/PRED-1:+.1%}), outer {b:.3f} ({b/PRED-1:+.1%})" for f, a, b in zip(flows, fi, fo)))
sp = lambda v: float((v.max() - v.min()) / v.mean())
si, so = sp(fi), sp(fo)
a_ok, b_ok = si <= 0.03, si <= 0.5 * so
print(f"B6-a: spread of the {len(flows)} flow values in the inner sub-window {si:.1%} (limit 3%): {'PASS' if a_ok else 'FAIL'}")
print(f"B6-b: inner spread {si:.1%} against outer spread {so:.1%} (limit: at most half): {'PASS' if b_ok else 'FAIL'}")
nc = [i for i, f in enumerate(flows) if f != "Couette"]
print(f"reported: without Couette, inner spread {sp(fi[nc]):.1%}, outer spread {sp(fo[nc]):.1%}; inner mean of all flows {fi.mean():.3f} ({fi.mean()/PRED-1:+.1%})")
ok = a_ok and b_ok and len(flows) == 5
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
