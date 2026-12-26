"""Why did a removal run blow up?  Proposal in blowup.md; NOT to be run on a switched run before the judge has ruled.
python blowup.py NAME OUTDIR | --selftest.   Prints for each setting: how long it lived and the energy that came from nowhere.  Never a flow number."""
import sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import run_switch as r
from switch_channel import Channel, cheb
SET = dict(frozen=(0.003, 73), half=(0.0015, 73), quarter=(0.00075, 73), heights=(0.003, 97), both=(0.0015, 97)); START = r.HERE / "second_start_A.npz"; LIFE = 24


def ledger(c):
    """energy of everything, work of the force per unit time, viscous loss (box averages over the height, wall frame)."""
    u = c.vel(); m0 = int(np.flatnonzero(c.group < 0)[0]); u[0, m0] += c.p["shift"]; h = c.herm[:, None]; du = u @ c.D.T
    q = lambda a: float((h * abs(a) ** 2 @ c.wq[:, None]).sum())
    return 0.5 * q(u), float((u[0, m0].real * c.wq).sum()), c.nu * (q(du) + q(np.sqrt(c.k2)[None, :, None] * u))


def life(a):
    """from the start state with one setting: units lived, state, and |energy change - work + loss| over the work, at its largest up to the last finite sample."""
    name, how, T = a; w, dead, o = {**r.marked(), **r.removals()}[name]; dt, N = SET[how]; g = r.GRID["A"]; c = Channel(r.RE, r.LX, r.LZ, g["Kx"], g["Kz"], N, dt, shift=9.0, real="float"); c.weights(w, dead)
    z = np.load(START); s = [z[k] for k in ("phi", "v", "g", "U", "W")]
    if N != 73:                                                        # the same polynomials on more heights
        n = 72; y, _, _ = cheb(N); t0, t = np.arccos(np.clip(c0 := cheb(73)[0], -1, 1)), np.arccos(np.clip(y, -1, 1)); M = np.linalg.solve(np.cos(np.outer(t0, np.arange(n + 1))), np.eye(n + 1)); M = np.cos(np.outer(t, np.arange(n + 1))) @ M
        v, e = [(q @ M.T)[:, 0] + 1j * (q @ M.T)[:, 1] for q in (s[1], s[2])]; c.from_v_g(v, e, M @ s[3], M @ s[4])
    else: c.set(s)
    k = round(0.03 / dt); E0, p, l = ledger(c); work = loss = off = 0.0; n = 0; state = "lived"
    with np.errstate(all="ignore"):
        while n * 0.03 < T:
            c.steps(k); E, p1, l1 = ledger(c); n += 1
            if not np.isfinite(E + p1 + l1) or E > 3700: state = "blew up"; break
            work += 0.015 * (p + p1); loss += 0.015 * (l + l1); p, l = p1, l1; off = max(off, abs(E - E0 - work + loss) / max(work, 1e-9)) if n * 0.03 >= 1 else off
    return f"{name:10s} {how:8s} step {dt} heights {N}: {state}, {n * 0.03:.2f} units; energy from nowhere {100 * off:.2f}% of the force's work"


if __name__ == "__main__":
    r.lib("float"); J = [("base", h, 2) for h in SET] if "--selftest" in sys.argv else [(sys.argv[1], h, LIFE) for h in SET]; t = time.time()
    with Pool(4) as P:
        for q in P.imap(life, J): print(q, flush=True)
    print(f"{(time.time() - t) / 60:.1f} min")
