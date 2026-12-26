"""The marks M1 to M6 of reports/turbmom_ops/push/truth-library/plan.md, written before any production average was looked at.

    python tools/chdns_marks.py A_profiles.npz B_profiles.npz [--published FILE] [--also C=C_profiles.npz ...]

FILE is a local copy of the published case (its rights are reserved: it is never committed, and only rounded percentages of the
difference are printed, never a value of it nor anything from which one could be worked out).
"""
import argparse
import re

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import t as student

YP = (5.0, 15.0, 30.0, 60.0, 100.0, 150.0)
BLOCK = 5.0
SIGN = {"uv": -1}


class Run:
    def __init__(self, path):
        self.f = dict(np.load(path))
        self.t, self.y, self.nu = self.f["t"], self.f["y"], 1 / float(self.f["Re_tau"])
        n = max(2, round((self.t[-1] - self.t[0]) / BLOCK))
        self.block = np.minimum(((self.t - self.t[0]) / (self.t[-1] - self.t[0] + 1e-9) * n).astype(int), n - 1)
        self.n = n

    def at(self, name, yp):
        """[snapshot] values at one height, through a spline over the whole gap"""
        s = SIGN.get(name[:2], 1)
        y, v = np.r_[self.y, 2 - self.y[::-1]], np.concatenate([self.f[name], s * self.f[name][:, ::-1]], 1)
        return CubicSpline(y, v, axis=1)(min(yp * self.nu, 1.0))

    def quantity(self, name):
        """block averages of the raw quantity and the function that turns an average into what is quoted"""
        kind, _, h = name.partition("@")
        if kind == "bulk speed":
            raw, g = self.f["Ub"], lambda x: x
        elif kind in ("U", "-uv"):
            raw, g = (self.at("U", float(h)) if kind == "U" else -self.at("uv", float(h))), lambda x: x
        elif kind[:3] == "rms":
            raw, g = self.at(kind[4] * 2, float(h)), lambda x: np.sqrt(np.maximum(x, 0))
        else:                                                                    # production or loss of k, wall units
            raw = 0.5 * self.nu * sum(self.at(f"{c}_{kind}", float(h)) for c in ("uu", "vv", "ww"))
            g = lambda x: x  # noqa: E731
        return np.array([raw[self.block == b].mean() for b in range(self.n)]), g

    def value(self, name):
        """value and 95% half-width"""
        b, g = self.quantity(name)
        m, half = b.mean(), student.ppf(0.975, self.n - 1) * b.std(ddof=1) / np.sqrt(self.n)
        return float(g(m)), float(0.5 * (g(m + half) - g(m - half)))


class Published:
    def __init__(self, path):
        text = open(path, encoding="latin-1").read()
        head = {k: float(re.search(rf"{k} = [^\n]*?= *([0-9.]+)", text)[1]) for k in ("Re_tau", "Re_m")}
        self.bulk = head["Re_m"] / 2 / head["Re_tau"]
        self.tab = {}
        for key, mark in (("mean", "# 4.1.1 Mean"), ("rms", "# 4.1.2 Rms"), ("uv", "d(u_mean)/dy"), ("k", "# Budget for k")):
            rows = []
            for line in text[text.index(mark):].split("\n")[1:]:
                if line.startswith("#") or not line.strip():
                    if rows:
                        break
                    continue
                rows.append([float(x) for x in line.split()])
            self.tab[key] = np.array(rows)

    def value(self, name):
        kind, _, h = name.partition("@")
        if kind == "bulk speed":
            return self.bulk
        tab, col, sg = {"U": ("mean", 3, 1), "-uv": ("uv", 3, 1), "rms u": ("rms", 3, 1), "rms v": ("rms", 4, 1), "rms w": ("rms", 5, 1),
                        "prod": ("k", 3, 1), "loss": ("k", 8, -1)}[kind]
        T = self.tab[tab]
        return sg * float(CubicSpline(T[:, 2], T[:, col])(min(float(h), T[-1, 2])))


def names():
    out = ["bulk speed"]
    for q in ("U", "rms u", "rms v", "rms w", "-uv"):
        out += [f"{q}@{h:g}" for h in YP if not (q == "-uv" and h == 150)]
    return out


def verdict(d, half, line):
    return "PASS" if abs(d) <= line else "undecided" if abs(d) - half <= line else "FAIL"


def joint(words):
    return "FAIL" if "FAIL" in words else "undecided" if "undecided" in words else "PASS"


def half_percent(x):
    return f"{np.ceil(2 * abs(x)) / 2:.1f}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--published")
    p.add_argument("--also", nargs="*", default=[])
    q = p.parse_args()
    A, B = Run(q.a), Run(q.b)
    nu, w = A.nu, A.f["weight"]
    print(f"A: t {A.t[0]:.2f} to {A.t[-1]:.2f}, {len(A.t)} snapshots, {A.n} blocks;  B: t {B.t[0]:.2f} to {B.t[-1]:.2f}, {len(B.t)} snapshots, {B.n} blocks")
    Ub = A.quantity("bulk speed")[0]
    m = A.n // 4
    d = Ub[:m].mean() - Ub[m:].mean()
    half = student.ppf(0.975, A.n - 2) * np.sqrt(Ub[:m].var(ddof=1) / m + Ub[m:].var(ddof=1) / (A.n - m)) if m > 1 else np.inf
    print(f"settled: first quarter minus the rest, bulk speed {d:+.3f}, joint 95% interval +-{half:.3f}: {'yes' if abs(d) <= half else 'NO'}")

    avg = {k: v.mean(0) for k, v in A.f.items() if np.ndim(v) and len(v) == len(A.t)}
    miss = np.abs(nu * avg["dU"] - avg["uv"] - (1 - A.y)).max()
    print(f"M1 total stress against the straight line, largest miss {100 * miss:.2f}% of the wall stress (1%): {'PASS' if miss <= 0.01 else 'FAIL'}")
    loss_mean, loss = w @ (nu * (A.f["dU"] ** 2).mean(0)), w @ sum(0.5 * avg[f"{c}_loss"] for c in ("uu", "vv", "ww"))
    e = (loss_mean + loss) / Ub.mean() - 1
    words = ["PASS" if abs(e) <= 0.01 else "FAIL"]
    text = [f"work against losses {100 * e:+.2f}%"]
    for c in ("uu", "vv", "ww", "uv"):
        T = [avg[f"{c}_{x}"] for x in ("prod", "turb", "pdiff", "pstrain", "visc")] + [-avg[f"{c}_loss"]]
        r = np.sqrt(w @ sum(T) ** 2) / max(np.sqrt(w @ x**2) for x in T)
        text.append(f"{c} {100 * r:.2f}%")
        words.append("PASS" if r <= 0.01 else "FAIL")
    print(f"M2 {', '.join(text)} (1%): {joint(words)}")

    P = Published(q.published) if q.published else None
    also = {x.split("=")[0]: Run(x.split("=")[1]) for x in q.also}
    res3, res4, err = [], {}, []
    print("\nquantity@y+     A          +-      B - A in %  +- in %   word" + "".join(f"   {k} - A in %" for k in also))
    for n in names():
        (a, ha), (b, hb) = A.value(n), B.value(n)
        d, h = 100 * (b / a - 1), 100 * np.hypot(ha, hb) / abs(a)
        res3.append((verdict(d, h, 2), abs(d)))
        err.append(100 * ha / abs(a))
        if P:
            x = 100 * (a / P.value(n) - 1)
            res4.setdefault(n.split("@")[0], []).append((verdict(x, 100 * ha / abs(a), 2), abs(x)))
        print(f"{n:12s} {a:8.4f} {ha:8.4f}   {d:+8.2f}  {h:8.2f}   {res3[-1][0]:9s}" + "".join(f"   {100 * (r.value(n)[0] / a - 1):+8.2f}" for r in also.values()))
    print(f"\nM3 two resolutions, 2%: {joint([x[0] for x in res3])}; largest {max(x[1] for x in res3):.2f}%, outside the line: "
          + (", ".join(n for n, x in zip(names(), res3) if x[0] != "PASS") or "none"))
    print(f"M6 95% half-widths in A, 2%: {'PASS' if max(err) <= 2 else 'not settled'}; largest {max(err):.2f}% ({names()[int(np.argmax(err))]})")
    if P:
        rows = [x for v in res4.values() for x in v]
        print(f"M4 published case, 2%: {joint([x[0] for x in rows])}; differences rounded up to 0.5%: median {half_percent(np.median([x[1] for x in rows]))}, largest {half_percent(max(x[1] for x in rows))}")
        for k, v in res4.items():
            print(f"     {k:11s} {joint([x[0] for x in v]):9s}" + (f" largest {half_percent(max(x[1] for x in v))}" if len(v) > 1 else ""))
        for k, name in (("prod", "production"), ("loss", "dissipation")):
            v = []
            for h in YP:
                if k == "prod" and h == 150:
                    continue                                                     # zero by symmetry
                a, ha = A.value(f"{k}@{h:g}")
                x = 100 * (a / P.value(f"{k}@{h:g}") - 1)
                v.append((verdict(x, 100 * ha / abs(a), 5), abs(x)))
            print(f"M5 {name} of energy, 5%: {joint([x[0] for x in v])}; rounded up to 0.5%: median {half_percent(np.median([x[1] for x in v]))}, largest {half_percent(max(x[1] for x in v))}")


if __name__ == "__main__":
    main()
