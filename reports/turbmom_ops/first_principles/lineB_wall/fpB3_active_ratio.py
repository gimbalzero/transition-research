"""fpB3: -uv/vv in the log layer of unopened wall DNS against the wall-free LOOP4 value, as frozen in
LOOPB3_FREEZE.md (98d5768). Owner sandbox, line B, 2026-12-13. Screen-grade. No model is run.
Exits non-zero if the frozen criterion FAILS."""
import glob
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data")
PRED_VV, PRED_UV = 0.182, 0.127
PRED = PRED_UV / PRED_VV


def rows(path, mincol=7):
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


def stats(kind, path):
    a = rows(path)
    if kind == "pipe":                                   # y+, Uz, P, uz2, ur2, ut2, uzur
        yp, uu, vv, ww, uv = a[:, 0], a[:, 3], a[:, 4], a[:, 5], np.abs(a[:, 6])
        ret = yp.max()
        yd = yp / ret
    else:                                                # y/delta, y+, U+, u', v', w', ..., uv (r.m.s. values)
        j = 10 if kind == "channel" else 6
        yd, yp, uu, vv, ww, uv = a[:, 0], a[:, 1], a[:, 3] ** 2, a[:, 4] ** 2, a[:, 5] ** 2, np.abs(a[:, j])
        k = int(np.argmax(yp))
        ret = yp[k] / abs(yd[k])
    sel = (yp > 3 * np.sqrt(ret)) & (yp < 0.15 * ret) & (np.abs(yd) < 0.15 + 1e-12)
    if sel.sum() < 3:
        return ret, int(sel.sum()), None
    q2 = uu[sel] + vv[sel] + ww[sel]
    return ret, int(sel.sum()), (np.median(uv[sel] / vv[sel]), np.median(vv[sel] / q2), np.median(uv[sel] / q2), np.median(uu[sel] / q2), np.median(ww[sel] / q2))


sets = [("pipe", f) for f in sorted(glob.glob(os.path.join(DATA, "pipe_dns", "Pipe_profiles_Retau*.dat")))]
sets += [("couette", os.path.join(DATA, "couette_dns", f)) for f in ("coue171.dat", "coue260.dat", "coue507.dat", "coue986.dat", "Cou1000.16pi.avg.txt", "Cou2000.16pi.avg.txt")]
sets += [("channel", f) for f in sorted(glob.glob(os.path.join(DATA, "channel_dns", "*.prof")))]
sets += [("boundary layer", f) for f in sorted(glob.glob(os.path.join(DATA, "bl_dns", "vel_*_dns.prof")))]
print(f"prediction (LOOP4, wall-free): -uv/vv = {PRED:.3f}; vv/q2 = {PRED_VV}, -uv/q2 = {PRED_UV}")
print("flow            file                           Re_tau  pts  -uv/vv   error   vv/q2  -uv/q2   uu/q2   ww/q2  scored")
scored, ok_read = [], True
for kind, path in sets:
    try:
        ret, n, s = stats(kind, path)
    except Exception as e:                               # a file that cannot be read as frozen is reported
        print(f"{kind:15s} {os.path.basename(path):30s} could not be read: {e}")
        ok_read = False
        continue
    sc = ret >= 900
    if s is None:
        print(f"{kind:15s} {os.path.basename(path):30s} {ret:6.0f}  {n:3d}  window has fewer than 3 points" + ("  SCORED SET UNREADABLE" if sc else ""))
        ok_read &= not sc
        continue
    print(f"{kind:15s} {os.path.basename(path):30s} {ret:6.0f}  {n:3d}  {s[0]:.3f}  {s[0]/PRED-1:+6.1%}   {s[1]:.3f}  {s[2]:.3f}   {s[3]:.3f}   {s[4]:.3f}  {'yes' if sc else 'no'}")
    if sc:
        scored.append((kind, ret, s))
r = np.array([s[0] for _, _, s in scored])
lr = np.log([ret for _, ret, _ in scored])
worst = float(np.max(np.abs(r / PRED - 1)))
slope = float(np.polyfit(lr, r, 1)[0]) * np.log(10)
a_ok, b_ok = worst <= 0.10, abs(slope) <= 0.07
print(f"B3-a: {len(scored)} scored sets, mean {r.mean():.3f}, range {r.min():.3f} to {r.max():.3f}; worst error {worst:.1%} (limit 10%): {'PASS' if a_ok else 'FAIL'}")
print(f"B3-b: change of -uv/vv per decade of Re_tau {slope:+.3f} (limit 0.07): {'PASS' if b_ok else 'FAIL'}")
for kind in ("pipe", "couette", "channel", "boundary layer"):
    v = np.array([s[0] for k, _, s in scored if k == kind])
    if len(v):
        print(f"   {kind}: mean {v.mean():.3f} ({v.mean()/PRED-1:+.1%}), {len(v)} sets")
for name, j in (("vv/q2", 1), ("-uv/q2", 2), ("uu/q2", 3), ("ww/q2", 4)):
    v = np.array([s[j] for _, _, s in scored])
    print(f"   reported: {name} changes by {np.polyfit(lr, v, 1)[0]*np.log(10):+.3f} per decade of Re_tau (mean {v.mean():.3f})")
ok = a_ok and b_ok and ok_read
print("VERDICT: " + ("PASS" if ok else "FAIL") + ("" if ok_read else " (a scored set could not be read)"))
sys.exit(0 if ok else 1)
