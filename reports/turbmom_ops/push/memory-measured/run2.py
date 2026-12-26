"""One chain of windows for the trio reading in the moving frame. python run2.py N nu seed nwin T dt nlag outdir [spin] [classes]
Spin-up, stirring, nudges, saving and resuming as in run.py; only the reading is new (trio.py). Prints progress only, no values."""
import os, sys, time
import numpy as np
from trio import Trios
from box import Box


def main():
    N, nu, seed, nwin, T, dt, nlag, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
    spin = float(sys.argv[9]) if len(sys.argv) > 9 else 12.0; C = sys.argv[10] if len(sys.argv) > 10 else "LMES"
    os.makedirs(out, exist_ok=True); b = Box(N, nu); every = int(round(T / nlag / dt)); assert abs(every * nlag * dt / T - 1) < 1e-6 and every % 2 == 0
    st = "%s/state_%d.npz" % (out, seed); w0 = 0
    if os.path.exists(st):
        z = np.load(st); u, w0 = z["u"], int(z["w"]); print("resumed at window", w0, flush=True)
    else:
        r = np.random.default_rng([seed, 999999]); u = b.random(r, lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k)); u = u * b.rt(np.sqrt(1.5 / b.energy(u)))
        for _ in range(int(spin / dt)): u, _x = b.step(u, [], dt, r)
        np.savez(st + ".tmp.npz", u=u, w=0); os.replace(st + ".tmp.npz", st); print("spun up", flush=True)
    iw = np.rint(b.k2).astype(int).ravel(); K2 = int((N / 3)**2)
    for w in range(w0, nwin):
        a = time.time(); r = np.random.default_rng([seed, w]); sg = [b.signs(r) for _ in C]; tang = [b.signed(c, u, q) for c, q in zip(C, sg)]; pt = Trios(b, len(C)); rec = {k: [] for k in ("dF", "E", "eps", "spec")}
        for i in range(nlag * every + 1):
            if i % 2 == 0:
                last = i == nlag * every; pt.advance(u, tang, 0 if last else 2 * dt)
                if i % every == 0:
                    rec["dF"].append(pt.read(C, sg)); rec["E"].append([b.energy(u)]); rec["eps"].append(b.eps(u))
                    rec["spec"].append(np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(u)**2).sum(0)).ravel(), K2 + 1)[:K2 + 1])
            if i < nlag * every: u, tang = b.step(u, tang, dt, None if os.environ.get("STIR") == "0" else r)
        f = "%s/w_%d_%04d" % (out, seed, w); np.savez(f + ".tmp.npz", **{k: np.array(v) for k, v in rec.items()}); os.replace(f + ".tmp.npz", f + ".npz")
        np.savez(st + ".tmp.npz", u=u, w=w + 1); os.replace(st + ".tmp.npz", st)
        print("window %d done, %.0f s, finite %s" % (w, time.time() - a, bool(np.isfinite(rec["dF"]).all())), flush=True)


if __name__ == "__main__":
    main()
