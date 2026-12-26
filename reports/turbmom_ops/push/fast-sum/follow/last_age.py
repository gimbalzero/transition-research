"""What the memory does at its last age, wave by wave, on kept states of a run: no solve, nothing written to the run's folder. Asked for by Ada while net A ran; decides no ruled word.
usage: last_age.py <net> <copy of the states' folder> <stem> <number of a state> [...]
Printed: energies, survivors, cuts, shares, rates; no friction, profile, bulk velocity or Re_b."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pickle, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; sys.path.insert(0, str(ROOT / "src"))
from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
from turbmom.pair_sum_bench import cap_one
from turbmom.v2_follow import Follow
BORDER = 1e-6; h = B.herm


DONE = []
def one(job): got = cap_one(job); DONE.append((got[2], float(np.linalg.eigvalsh(got[0])[0]))); return got


class Seen(K.Cap):
    """the bench's cap, which also notes what it cut: motions cut and the smallest eigenvalue of M, by wave and age, from the cap's own answers"""
    def __init__(self, *a): super().__init__(*a); self.pool = None; Seen.last = self; self.log = []
    def __call__(self, G, birth=None):
        DONE.clear(); got = super().__call__(G, birth); n = np.zeros(G.shape[1], int); low = np.ones(G.shape[1]); jobs = []
        for (s, w), v in self.V.items():                                     # the same question the bench asks before it calls the cap, in the same order
            X = h(v) @ G[s, w]; q = np.sqrt(self.e[s, w])
            if np.linalg.eigvalsh(X @ (self.R[s, w] / self.tops[s, w]) @ h(X) / q[:, None] / q)[-1] > 1 + 1e-9: jobs.append(w)
        assert len(jobs) == len(DONE)
        for w, (c, l) in zip(jobs, DONE): n[w] += max(c, 1); low[w] = min(low[w], l)
        self.log.append((n, low)); return got


K.Cap, K.one = Seen, one
net, folder, stem = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; Kx, Kz, box, Nv = Go.SIZES["test" if net == "first" else net]; Re = 20. if net == "first" else 150.
ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re, threads=1); s = B.ages(*Go.AGES["plan"]); w = B.weights(s); Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1)
print("commit", subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True).stdout.strip(), "| net", net, "|", len(s), "ages to", round(s[-1], 3), "| waves", ch.kx.size - 1)
rate = lambda A: np.abs(np.linalg.eigvalsh(A)).sum((0, -1))


def left(R, G):
    """largest eigenvalue of R^-1/2 G R G^H R^-1/2, motions above the border, by wave"""
    e, V = np.linalg.eigh(R); top = np.maximum(e[..., -1:], 1e-300); q = np.where(e > BORDER * top, 1 / np.sqrt(np.maximum(e, BORDER * top)), 0)
    return np.linalg.eigvalsh(q[..., None] * (h(V) @ G @ R @ h(G) @ V) * q[..., None, :])[..., -1].max(0)


def energy(R, G): return np.einsum("swab,swbc,swac->w", G, R, G.conj()).real / np.maximum(np.einsum("swaa->w", R).real, 1e-300)


for k in map(int, sys.argv[4:]):
    a = pickle.load(open(folder / f"{stem}_{k:03d}.one", "rb")); U, R = a["U"], a["R"]
    out = {}
    for cap in (True, False):
        F = Follow(ch, B.Form1c(cap=cap, border=BORDER), s, w, Q1); ev, L, _, _ = F.look(U, R, a["q"]); out[cap] = ev
    ev = out[True]; ages = np.array([n for n, _ in Seen.last.log]); low = np.array([l for _, l in Seen.last.log]); Y = lambda ev, m: sum(ev["w"][j] * (ev["F"][j] + ev["S"][j] @ R) @ h(ev["G"][j]) for j in np.flatnonzero(m))
    late = s > .75 * s[-1]; sym = lambda A: A + h(A); parts = [(ch.mult * rate(sym(Y(e, m)))) for e in (ev, out[False]) for m in (late, s >= 0)]; E = ch.mult * np.einsum("swaa->w", R).real; E = E / E[1:].sum()
    slow = np.linalg.eigvals(L).real.max((0, -1)); feed = np.linalg.eigvalsh((L + h(L)) / 2)[..., -1].max(0); half = int(np.argmin(abs(s - s[-1] / 2)))
    print(f"\nstate {k + 1}: energy {ch.total(R):.4f}, stirring {a['q']:+.5f}; share of the exchange from the last quarter of ages: with cap {parts[0][1:].sum() / parts[1][1:].sum():.3f}, without {parts[2][1:].sum() / parts[3][1:].sum():.3f} (that quarter is {w[late].sum() / w.sum():.2f} of the ages); exchange over viscous loss {parts[1][1:].sum() / (ch.mult * rate(sym(-ch.visc / 2 @ R)))[1:].sum():.4f}; maps {ev['info']['maps']}, uncertified {ev['info']['uncertified']}")
    c1, c2, c0 = left(R[:, 1:], ev["G"][-1][:, 1:]), left(R[:, 1:], ev["G"][half][:, 1:]), left(R[:, 1:], out[False]["G"][-1][:, 1:]); e1, e0 = energy(R[:, 1:], ev["G"][-1][:, 1:]), energy(R[:, 1:], out[False]["G"][-1][:, 1:])
    print("  (kx, kz)     energy  | survivors over R, worst motion: half age, last age, last without cap | energy left at last age: with, without cap | most cut at one age, ages cut, smallest eigenvalue of M | share of late ages in its exchange | slowest rate, fastest feeding")
    order = np.argsort(-E[1:])
    for i in order[:14] if k != int(sys.argv[-1]) else order: j = i + 1; print(f"  ({ch.kx[j]:4.1f},{ch.kz[j]:5.1f}) {E[j]:8.1e} | {c2[i]:7.1e} {c1[i]:7.1e} {c0[i]:7.1e} | {e1[i]:7.1e} {e0[i]:7.1e} | {ages[:, j].max():2d} {(ages[:, j] > 0).sum():2d}/{len(s) - 1} {low[:, j].min():.3f} | {parts[0][j] / parts[1][j]:.2f} | {slow[j]:+.2f} {feed[j]:+.1f}", flush=True)
    z = ch.kx[1:] == 0
    for name, m in (("kx = 0", z), ("others", ~z)): print(f"  {name}: energy {E[1:][m].sum():.3f}; waves whose worst motion survives above 0.99 at the last age {(c1[m] > .99).sum()} of {m.sum()}, above 0.01 {(c1[m] > .01).sum()}; waves ever cut {(ages[:, 1:][:, m].max(0) > 0).sum()}")
    # the same state seen with longer memory: no solve, U and R held
    base = None
    for times in (1, 2, 4):
        t = s if times == 1 else B.ages(0.01, 1.15, 1.5 * times); wt = B.weights(t); row = []
        for cap in (True, False):
            F = Follow(ch, B.Form1c(cap=cap, border=BORDER), t, wt, Q1); ev, L, res, _ = F.look(U, R, a["q"]); y = sym(sum(wt[j] * (ev["F"][j] + ev["S"][j] @ R) @ h(ev["G"][j]) for j in range(len(t))))[:, 1:]; row.append((y, res, energy(R[:, 1:], ev["G"][-1][:, 1:]), ev["info"].get("maps", 0)))
        base = base or [r[0] for r in row]; size = lambda y: float((ch.mult[1:] * rate(y)).sum()); supply = abs(-2 * float((ch.w[:ch.nh] * ch.stress(R) * (ch.dphi @ U)[:ch.nh]).sum())) + abs(a["q"])
        print(f"  ages to {t[-1]:5.2f}: " + "; ".join(f"{n}: exchange changes by {100 * size(y - b) / size(b):.1f}%, what is left of the balance over the supply {float((ch.mult * rate(res)).sum() / 2 / supply):.1e}, energy left in wave (0, 4) {e[0 if ch.kz[1] > 0 and ch.kx[1] == 0 else int(np.argmax(E[1:]))]:.2f}, maps {mp}" for n, (y, res, e, mp), b in zip(("with cap", "without"), row, base)), flush=True)
