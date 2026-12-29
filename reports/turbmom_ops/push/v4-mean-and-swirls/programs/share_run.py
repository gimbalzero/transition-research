"""One run for share_lines.md: python share_run.py NET ARM M SEED T DIR [--h .01] [--border 0]
NET: A kx 1..2, 16 motions; B the box twice as long (kx .5..2), 16 motions; C as A with 24 motions. Re_tau 90, push 1, half gap 1.
Saves every 10 units of time; called again it goes on. The row guard's lines go to DIR/*.guard, which are not committed. Prints no value."""
import argparse, time; from share import *; from b1d_row_guard import RowGuard
q = argparse.ArgumentParser(); [q.add_argument(n, type=t) for n, t in (("net", str), ("arm", str), ("M", int), ("seed", int), ("T", float), ("dir", str))]
q.add_argument("--h", type=float, default=.01); q.add_argument("--border", type=int, default=0); o = q.parse_args(); os.makedirs(o.dir, exist_ok=True)
tag = "%s_%s%s_M%d_s%d%s" % (o.net, o.arm, o.border or "", o.M, o.seed, "" if o.h == .01 else "_h%g" % o.h); f = os.path.join(o.dir, tag + ".npz")
Mx, a, nv = dict(A=(2, 1., 8), B=(4, .5, 8), C=(2, 1., 12))[o.net]; c = cp.wall_case(90., Mx, 2, nv, nv, a=a)
for k in np.where(c.kx == 0)[0]: c.S[k] = np.diag(np.r_[np.ones(nv), np.zeros(nv)])          # third column of the series: energy of the rolls
s = Share(c, o.M, o.arm, draw=o.seed, seed=o.seed, border=o.border); s.set_a(field(c, o.M, o.seed)); cp.set_mean(s, lambda y: 45*(1 - y**2)); ser = np.zeros((0, 4)); used = 0.
if os.path.exists(f): z = np.load(f); s.y[:] = z["y"]; s.t = float(z["t"]); ser = z["ser"]; used = float(z["used"])
g = RowGuard("v4-share", log=lambda *x: print(*x, file=open(f[:-4] + ".guard", "a"), flush=True)); w = time.time()
with g.solve("plane", Re_tau=90.) as r:
    while s.t < o.T - 1e-6:
        ser = np.vstack([ser, s.run(int(round(10/o.h)), o.h, int(round(.5/o.h)))])
        if s.shared.any(): A = s.a.copy(); A[s.shared] = A[s.shared].mean(2, keepdims=True); s.set_a(A)          # rounding only
        np.savez(f + ".tmp.npz", y=s.y, t=s.t, ser=ser, used=used + time.time() - w); os.replace(f + ".tmp.npz", f)
        if not np.isfinite(ser[-1, 0]) or ser[-1, 0] < 1e-5: break
    r.result(Re_tau=90., Re_b=float(ser[len(ser)//2:, 3].mean())*90.)
g.close(); print("%s done, t %.0f, %.0f s" % (tag, s.t, used + time.time() - w))
