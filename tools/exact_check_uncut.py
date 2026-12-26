"""Form 1c without its cut on box D, a diagnosis (reports/turbmom_ops/push/exact-check/plan_scale.md, conditions N1 to N8).  No words, no table by class.

    form OUT --name NAME ...           one run, the options of tools/exact_check.py form; OUT holds links to the sums
    prepare SUMS OUT HASHES            links the block sums of SUMS into OUT after checking every file of SUMS against HASHES
    change SUMS OUT HASHES LOG         N's r and d, the change N minus 1c; LOG: the committed output of `word` (E1 to E3, E6, the wobble)
Nothing in tools/exact_check.py or src/turbmom/exact_check.py is changed: form 1c's path is the same file."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exact_check as t  # noqa: E402
import numpy as np  # noqa: E402

ec, herm, QS, ALL = t.ec, t.herm, t.QS, (*t.QS, "whole matrix")
S4 = (("ages", "main"), ("border5", "ages"), ("border7", "ages"), ("modes", "ages"))
LABELS = ('"One box at one resolution, without marks of its own: not known whether its averages are converged. The program\'s main box A: M1, M2, M5 pass; M4 undecided at y+ 5; M3 fails at y+ 5 and is undecided there and at y+ 15; not settled at y+ 5."',
          '"D (C) is a flow of its own, one resolution, not known whether converged. Against A: rms v and w at y+ 5 -17% and -14% (C: -9% and -7%), rms u in the middle -12% (C: +5%); box and grid both differ, the cause isn\'t separated. Neither a miss, nor its size, nor the height where it sits carries over to A or to a channel."',
          "Diagnosis, planned after form 1c's words on D were read.")


class Uncut(ec.Form1c):
    """form 1c's step with the least change M replaced by 1; the projection on motions above the border stays at the start and after every age.
    breach: per age, in how many blocks G R G^H exceeds R as the cap counts it, and the largest excess over R (0: none)"""
    def start(self, ch, Um, R):
        G = super().start(ch, Um, R)
        self.kept, self.cap, self.maps, self.bad, self.cuts, self.breach = self.cap, self, 0, 0, [], []
        return G

    def __call__(self, G):
        G, over, top = G.copy(), 0, 0.0
        for (s, w), v in self.kept.V.items():
            X = herm(v) @ G[s, w]
            q = np.sqrt(self.kept.e[s, w])
            S = X @ (self.R[s, w] / self.kept.tops[s, w]) @ herm(X)
            most = float(np.linalg.eigvalsh(S / q[:, None] / q)[-1]) - 1
            over, top = over + (most > 1e-9), max(top, most)
            G[s, w] = v @ X
        self.breach.append((over, top))
        self.cuts.append(0)
        return G

    def info(self):
        return {**self.kept.info(), "maps": 0, "uncertified": 0}

    def state(self):
        return {**super().state(), "breach": np.array(self.breach)}

    def resume(self, z):
        self.breach = [tuple(b) for b in z["breach"].tolist()]
        return super().resume(z)


def hashes(folder, listed):
    """every file of the list, whole"""
    n = 0
    for line in Path(listed).read_text().splitlines():
        want, name = line.split()
        with open(folder / name, "rb") as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == want, f"{name} isn't the file of the log"
        n += 1
    print(f"{n} files of {folder} equal the committed sha256 list", flush=True)


def prepare(p):
    hashes(p.sums, p.hashes)
    p.out.mkdir(parents=True, exist_ok=True)
    for f in [*sorted(p.sums.glob("block*_*.npz")), p.sums / "run.txt"]:
        if not (p.out / f.name).exists():
            os.symlink(f.resolve(), p.out / f.name)


def form(p):
    made = []

    def make(border, pool, tell):
        made.append(Uncut(border, pool, tell))
        return made[-1]
    real, ec.Form1c = ec.Form1c, make
    try:
        t.form(p)
    finally:
        ec.Form1c = real
    if made:
        b = np.array(made[0].breach)
        t.put(p.out / f"breach_{p.name}.npz", breach=b)
        print(f"{p.name}: G R G^H exceeds R in, by age: " + " ".join(f"{int(n)}" for n, _ in b))
        print(f"{p.name}: largest excess over R, by age: " + " ".join(f"{x:.2g}" for _, x in b))


def halves(main, base, left, runs):
    """N6: noise by leaving out, C1's shift, and the sum of the four moves; each of (r, d) apart"""
    return t.interval(left), t.shift(left, base), sum(np.abs(np.array(a) - np.array(b)) for a, b in runs), main


def change(p):
    log = Path(p.log).read_text()
    lines = {k: next(x for x in log.splitlines() if x.startswith(k)) for k in ("E1", "E2", "E3", "E6", "the wobble")}
    assert lines["E1"].endswith("| hold") and lines["E2"].endswith("| hold") and lines["E3"].count("misses") == 3, "E1 to E3 don't all hold"
    hashes(p.sums, p.hashes)

    def load(folder, name):
        with np.load(folder / f"form_{name}.npz") as z:
            return {k: z[k] for k in z.files}
    names = ["main", "ages", "border5", "border7", "modes", *(f"left{g}" for g in range(t.FIFTHS))]
    n_made, finite = {}, True
    got = {"N": {}, "1c": {}}                                            # r and d of every run against the exact side that belongs to it
    files, n = t.blocks(p.out, p.Nv)
    everything = set(range(len(files)))
    G = t.groups(len(files))
    ch = t.setup((p.out / "run.txt").read_text(), p.Nv, pressure=False)[1]
    full = t.mean_of(files, n, everything, ["N"])["N"]
    for name in names:
        a, b = load(p.out, name), load(p.sums, name)
        assert int(a["Nv"]) == int(b["Nv"]) and int(a["leave"]) == int(b["leave"])
        n_made[name], finite = float(a["made"]), finite and bool(np.isfinite(a["N"]).all())
        if name == "main":
            last = ec.compare(ch, a["short"].astype(complex), a["N"].astype(complex))
        if name == "modes":
            continue
        x = t.mean_of(files, n, everything - G[int(a["leave"])], ["N"])["N"] if name.startswith("left") else full
        for who, z in (("N", a), ("1c", b)):
            got[who][name] = ec.compare(ch, z["N"].astype(complex), x)
    del ch, full, x
    a, b = load(p.out, "modes"), load(p.sums, "modes")                   # both sides on the finer basis
    ch = t.setup((p.out / "run.txt").read_text(), int(a["Nv"]), pressure=False)[1]
    files, n = t.blocks(p.out, int(a["Nv"]))
    x = t.mean_of(files, n, everything, ["N"])["N"]
    for who, z in (("N", a), ("1c", b)):
        got[who]["modes"] = ec.compare(ch, z["N"].astype(complex), x)

    print("\n".join(LABELS))
    with np.load(p.out / "breach_main.npz") as z:
        breach = z["breach"]
    print(f"N's two-time averages are impossible in {int(breach[0, 0])} of {2 * (ch.nw - 1)} blocks at the first age.")
    print("    by age, blocks: " + " ".join(f"{int(k)}" for k, _ in breach))
    print("    by age, largest excess over R: " + " ".join(f"{e:.2g}" for _, e in breach))
    print("From the committed log of the words: " + "\n    ".join(["", *lines.values()]))
    worst = max(n_made.values(), key=abs)
    print(f"N: energy made at most {abs(worst):.1e} of what is moved, all numbers finite: {finite}")
    print("N: d of the last three ages: " + ", ".join(f"{q} {last[q][1]:.4f}" for q in ALL))
    out = {}
    for q in ALL:
        g = {who: {k: np.array(v[q]) for k, v in got[who].items()} for who in got}
        g["change"] = {k: g["N"][k] - g["1c"][k] for k in names}
        moves = {k: g["N"][k] - g["N"][ref] for k, ref in S4}
        print(f"\n{q}\n    N moved by (r, d): " + ", ".join(f"{k} {m[0]:+.4f} {m[1]:+.4f}" for k, m in moves.items()))
        for who in ("N", "change"):
            h, b, e, m = halves(g[who]["main"], g[who]["ages"], [g[who][f"left{i}"] for i in range(t.FIFTHS)], [(g[who][k], g[who][ref]) for k, ref in S4])
            out[f"{q}: {who}"] = dict(value=m.tolist(), noise=h.tolist(), shift=b.tolist(), numerics=e.tolist())
            print(f"    {who:6} " + ", ".join(f"{s} {m[i]:+.3f} +- {h[i]:.3f} (noise) +- {b[i]:.3f} (its shift) +- {e[i]:.3f} (numerics)" for i, s in enumerate("rd")))
        failed = [w for w, bad in (("the energy made", abs(worst) > 1e-4), ("a number that isn't finite", not finite), ("the last three ages", not last[q][1] <= 0.01),
                                   ("the numerics move it by more than 0.02", not all(np.abs(m).max() <= 0.02 for m in moves.values()))) if bad]
        if q not in QS:
            print("    (no sentence for the whole matrix)")
        elif failed:
            print(f'    "No answer for N on [{q}], because of {", ".join(failed)}."')
        else:
            half = h + b + e                                             # of the change, the last of the two
            for i, s in enumerate("rd"):
                if abs(m[i]) > half[i]:
                    print(f'    "In the flow in D, leaving out form 1c\'s cut changes {s} on [{q}] by {m[i]:+.3f} +- {half[i]:.3f}. This doesn\'t choose between having the cut and not having it."')
                else:
                    print(f'    "In the flow in D, leaving out form 1c\'s cut changes {s} on [{q}] by less than {abs(m[i]) + half[i]:.3f}."')
    (p.out / "change.json").write_text(json.dumps(out, indent=1))


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = q.add_subparsers(dest="job", required=True)
    a = sub.add_parser("prepare")
    b = sub.add_parser("form")
    c = sub.add_parser("change")
    for x in (a, c):
        x.add_argument("sums", type=Path)
    for x in (a, b, c):
        x.add_argument("out", type=Path)
    for x in (a, c):
        x.add_argument("hashes", type=Path)
    c.add_argument("log", type=Path)
    b.add_argument("--name", required=True)
    b.add_argument("--first", type=float, default=0.0025)
    b.add_argument("--ratio", type=float, default=1.1)
    b.add_argument("--border", type=float, default=1e-6)
    b.add_argument("--leave", type=int)
    for x in (b, c):
        x.add_argument("--Nv", type=int, default=48)
    p = q.parse_args()
    dict(prepare=prepare, form=form, change=change)[p.job](p)


if __name__ == "__main__":
    main()
