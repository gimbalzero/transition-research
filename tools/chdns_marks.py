"""The marks M1 to M6 of reports/turbmom_ops/push/truth-library/plan.md with the judge's conditions C1 to C3, committed before any production
average was read.

    python tools/chdns_marks.py A B [--published FILE] [--finer F] [--also C=C D=D]        (A stands for A_profiles.npz, A_budget_*.npz)

Intervals: Student t, from blocks of 5, 10 and 20 time units, only lengths that give at least four blocks; the widest counts.  Where only
blocks of 5 fit, the interval is doubled.  A bulk speed is printed only if the row guard says clear for it.

FILE is a local copy of the published case (its rights are reserved: it is never committed, and only rounded percentages of the
difference are printed, never a value of it nor anything from which one could be worked out).
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import t as student

sys.path.insert(0, str(Path(__file__).resolve().parent))
from b1d_row_guard import RowGuard  # noqa: E402

YP = (5.0, 15.0, 30.0, 60.0, 100.0, 150.0)
SIGN = {"uv": -1}


class Run:
    def __init__(self, stem):
        self.f = {}
        for part in ("profiles", "budget_uu", "budget_vv", "budget_ww", "budget_uv"):
            self.f.update(np.load(f"{stem}_{part}.npz"))
        self.t, self.y, self.nu = self.f["t"], self.f["y"], 1 / float(self.f["Re_tau"])
        self.span = self.t[-1] - self.t[0] + float(np.median(np.diff(self.t)))
        U = self.f["U"].mean(0)
        self.f["uu_all"] = self.f["uu"] + self.f["UU"] - 2 * U * self.f["U"] + U**2      # about the average over plane AND time (C2)
        W = self.f["W"].mean(0)
        self.f["ww_all"] = self.f["ww"] + self.f["WW"] - 2 * W * self.f["W"] + W**2
        self.f["vv_all"] = self.f["vv"]                                                  # <v> is zero at every instant
        self.clear = RowGuard("channel marks").check("plane", Re_tau=1 / self.nu, Re_b=float(self.f["Ub"].mean()) / self.nu) is True

    def at(self, name, yp):
        """[snapshot] values at one height, through a spline over the whole gap"""
        s = SIGN.get(name[:2], 1)
        y, v = np.r_[self.y, 2 - self.y[::-1]], np.concatenate([self.f[name], s * self.f[name][:, ::-1]], 1)
        return CubicSpline(y, v, axis=1)(min(yp * self.nu, 1.0))

    def raw(self, name, over_time=False):
        """the series in time of the averaged quantity, and the function that turns its average into what is quoted"""
        kind, _, h = name.partition("@")
        if kind == "bulk speed":
            return self.f["Ub"], lambda x: x
        if kind == "U":
            return self.at("U", float(h)), lambda x: x
        if kind == "-uv":
            return -self.at("uv", float(h)), lambda x: x
        if kind[:3] == "rms":
            return self.at(kind[4] * 2 + ("_all" if over_time else ""), float(h)), lambda x: np.sqrt(np.maximum(x, 0))
        return 0.5 * self.nu * sum(self.at(f"{c}_{kind}", float(h)) for c in ("uu", "vv", "ww")), lambda x: x      # of k, wall units

    def half_width(self, x, t=None, span=None):
        """95% half-width of the average of a series (C1)"""
        t, span = self.t if t is None else t, self.span if span is None else span
        out = {}
        for size in (5.0, 10.0, 20.0):
            n = int(span / size + 1e-6)
            if n >= 4:
                b = np.minimum(((t - t[0]) / span * n).astype(int), n - 1)
                m = np.array([x[b == i].mean() for i in range(n)])
                out[size] = student.ppf(0.975, n - 1) * m.std(ddof=1) / np.sqrt(n)
        if not out:
            return np.inf
        return max(out.values()) * (2 if list(out) == [5.0] else 1)

    def value(self, name, over_time=False):
        """value and 95% half-width"""
        x, g = self.raw(name, over_time)
        m, half = x.mean(), self.half_width(x)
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


def show(name, x, form, clear):
    return form.format(x) if clear or name != "bulk speed" else "(row guard)".rjust(len(form.format(0.0)))


def compare(A, F):
    """[(name, difference in %, joint half-width in %)] of F against A"""
    out = []
    for n in names():
        (a, ha), (b, hb) = A.value(n), F.value(n)
        out.append((n, 100 * (b / a - 1), 100 * np.hypot(ha, hb) / abs(a)))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--published")
    p.add_argument("--finer")
    p.add_argument("--also", nargs="*", default=[])
    q = p.parse_args()
    A, B = Run(q.a), Run(q.b)
    nu, w, words = A.nu, A.f["weight"], {}
    for k, r in (("A", A), ("B", B)):
        x, cut = r.f["Ub"], r.t < r.t[0] + r.span / 4
        h = np.hypot(r.half_width(x[cut], r.t[cut], r.span / 4), r.half_width(x[~cut], r.t[~cut], 0.75 * r.span))
        d = x[cut].mean() - x[~cut].mean()
        print(f"{k}: t {r.t[0]:.2f} to {r.t[-1]:.2f}, {len(r.t)} snapshots; row guard on its bulk number: {'clear' if r.clear else 'NOT CLEAR'}; "
              f"drift (first quarter minus the rest, bulk speed) {d:+.3f} +- {h:.3f}: {'too short to tell' if not np.isfinite(h) else 'none seen' if abs(d) <= h else 'DRIFTS'}")

    avg = {k: v.mean(0) for k, v in A.f.items() if np.ndim(v) and len(v) == len(A.t)}
    miss = np.abs(nu * avg["dU"] - avg["uv"] - (1 - A.y)).max()
    words["M1"] = "PASS" if miss <= 0.01 else "FAIL"
    print(f"M1 total stress against the straight line, largest miss {100 * miss:.2f}% of the wall stress (1%): {words['M1']}")
    loss_mean, loss = w @ (nu * (A.f["dU"] ** 2).mean(0)), w @ sum(0.5 * avg[f"{c}_loss"] for c in ("uu", "vv", "ww"))
    e = (loss_mean + loss) / A.f["Ub"].mean() - 1
    each, text = [abs(e) <= 0.01], [f"work against losses {100 * e:+.2f}%"]
    for c in ("uu", "vv", "ww", "uv"):
        T = [avg[f"{c}_{x}"] for x in ("prod", "turb", "pdiff", "pstrain", "visc")] + [-avg[f"{c}_loss"]]
        r = np.sqrt(w @ sum(T) ** 2) / max(np.sqrt(w @ x**2) for x in T)
        text.append(f"{c} {100 * r:.2f}%")
        each.append(r <= 0.01)
    words["M2"] = "PASS" if all(each) else "FAIL"
    print(f"M2 {', '.join(text)} (1%): {words['M2']}")

    others = {"B": B, **({"finer": Run(q.finer)} if q.finer else {}), **{x.split("=")[0]: Run(x.split("=")[1]) for x in q.also}}
    table = {k: compare(A, r) for k, r in others.items()}
    print("\nDifference from A in %, with the joint 95% half-width; rms about the momentary plane average\nquantity@y+        A      +-  " + "".join(f"{k:>22s}" for k in others))
    wide = {"A": [], "B": []}
    for i, n in enumerate(names()):
        a, ha = A.value(n)
        b, hb = B.value(n)
        wide["A"].append(100 * ha / abs(a))
        wide["B"].append(100 * hb / abs(b))
        print(f"{n:12s} {show(n, a, '{:8.4f}', A.clear)} {ha:7.4f}" + "".join(
            f"{show(n, table[k][i][1], '{:+10.2f}', A.clear and r.clear)} +- {table[k][i][2]:4.2f}   " for k, r in others.items()))
    v = [(n, verdict(d, h, 2), abs(d)) for n, d, h in table["B"]]
    words["M3"] = joint([x[1] for x in v])
    print(f"\nM3 two resolutions, A and B, 2%: {words['M3']}; largest {max(x[2] for x in v):.2f}%; not passed: "
          + (", ".join(f"{n} {x}" for n, x, _ in v if x != "PASS") or "none"))
    if q.finer:
        words["finer"] = "PASS" if all(abs(d) + h <= 2 for _, d, h in table["finer"]) else "FAIL"
        print(f"   finer run within 2% of A with its whole joint interval: {words['finer']}")
    print("   so A is " + ("converged" if words["M3"] == "PASS" or words.get("finer") == "PASS" else "NOT CONVERGED"))
    for k, x in wide.items():
        words["M6 " + k] = "PASS" if max(x) <= 2 else "not settled"
        print(f"M6 95% half-widths in {k}, 2%: {words['M6 ' + k]}; largest {max(x):.2f}% ({names()[int(np.argmax(x))]})")
    if q.published:
        P, rows = Published(q.published), []
        for n in names():
            a, ha = A.value(n, over_time=True)
            rows.append((n, 100 * (a / P.value(n) - 1), 100 * ha / abs(a)))
        v = [(n, verdict(d, h, 2), abs(d), h) for n, d, h in rows]
        words["M4"] = joint([x[1] for x in v])
        print(f"M4 published case, 2%, rms about the average over plane and time: {words['M4']}; median {half_percent(np.median([x[2] for x in v]))}, largest {half_percent(max(x[2] for x in v))}")
        print("   size of each difference in % rounded up to 0.5 (no sign), +- its interval, by height:")
        for kind in dict.fromkeys(n.split("@")[0] for n in names()):
            r = [x for x in v if x[0].split("@")[0] == kind]
            print(f"   {kind:11s}" + "".join(f" {half_percent(x[2])} +- {x[3]:.2f} {x[1]:9s}" for x in r) if A.clear or kind != "bulk speed" else f"   {kind}: withheld")
        for k, name in (("prod", "production"), ("loss", "dissipation")):
            v = []
            for h in YP:
                if k == "prod" and h == 150:
                    continue                                                     # zero by symmetry
                a, ha = A.value(f"{k}@{h:g}")
                x = 100 * (a / P.value(f"{k}@{h:g}") - 1)
                v.append((verdict(x, 100 * ha / abs(a), 5), abs(x)))
            words["M5 " + name] = joint([x[0] for x in v])
            print(f"M5 {name} of energy, 5%: {words['M5 ' + name]}; median {half_percent(np.median([x[1] for x in v]))}, largest {half_percent(max(x[1] for x in v))}")
    stop = [k for k in ("M1", "M2", "M4") if words.get(k) == "FAIL"]
    print("\nIn one line: " + ", ".join(f"{k} {v}" for k, v in words.items()) + (f".  {', '.join(stop)} failed: no team uses any run until the cause is found, repaired and judged" if stop else ""))


if __name__ == "__main__":
    main()
