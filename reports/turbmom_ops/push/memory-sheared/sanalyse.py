"""python sanalyse.py scatter DIR_GLOB THEORY.npz S     prints half widths and cost only (pilots): no average, no sign
python sanalyse.py words   DIR_GLOB THEORY.npz S OUT.json   the readings and words of plan.md, section 4
Reading of a class or size: c = area under the first-order tensor answer / area under the unsheared answer (same class, same lags), lags up to where 1c's unsheared curve is at 5%.
chi = (c fluid - c size) / (c 1c - c size): 0 = shear acts through linear motion alone, 1 = the change of forgetting is form 1c's."""
import glob, json, re, sys
import numpy as np
NAME = ["trio L", "trio M", "trio E", "trio S", "single 2.5-5", "single 5-8", "single 8-12.7", "single 16-"]; COL = (1, 2, 3, 5); NB = 4000


def load(pat, S):
    f = sorted(glob.glob(pat), key=lambda s: tuple(map(int, re.findall(r"w_(\d+)_(\d+)", s)[0]))); z = [np.load(x) for x in f]; F = {q: np.array([x["F" + q] for x in z]) for q in "pm0"}; G = {q: np.array([x["G" + q] for x in z])[:, :, :3][..., COL] for q in "pm0"}
    R = {q: np.concatenate([F[q].transpose(0, 2, 1, 3), G[q].transpose(0, 3, 1, 2)], 1) for q in "pm0"}                       # window, reading, lag, (energy, direction, tensor)
    turn = np.array([(x["Gp"] - x["Gm"])[:, 3][..., COL] / 2 / S for x in z]).transpose(0, 2, 1); two = [np.array([x["Q" + q] for x in z])[..., COL].transpose(0, 3, 1, 2) for q in "pm0"]
    return {"odd": (R["p"] - R["m"])[..., 1:] / 2 / S, "even": (R["p"] + R["m"] - 2 * R["0"])[..., 0] / 2 / S**2, "base": R["0"][..., 0], "turn": turn, "twodir": (two[0] - two[1])[..., 1] / 2 / S, "twobase": two[2][..., 0], "eps": np.array([x["eps"] for x in z])}, np.array([int(re.findall(r"w_(\d+)_", x)[0]) for x in f])


def weights(t, base):
    """trapezoid up to the first lag at which the theory's unsheared curve is at 5%"""
    n = next((i + 1 for i, v in enumerate(base) if v <= 0.05), len(t)); w = np.zeros(len(t)); w[:n] = t[1] - t[0]; w[0] /= 2; w[n - 1] /= 2; return w


def main():
    mode, pat, th, S = sys.argv[1], sys.argv[2], np.load(sys.argv[3]), float(sys.argv[4]); d, seed = load(pat, S); n = len(seed); t = th["t"]; rng = np.random.default_rng(0)
    bl = [np.nonzero(seed == s)[0][a:a + 3] for s in np.unique(seed) for a in range(0, (seed == s).sum(), 3)]; bl = [np.array([i]) for i in range(n)] if mode == "scatter" else bl; draws = [np.concatenate([bl[j] for j in rng.integers(0, len(bl), len(bl))]) for _ in range(NB)]; res = {}
    print("%d windows, %d groups, dissipation / stirring %.2f" % (n, len(bl), d["eps"].mean()))
    for j, nm in enumerate(NAME):
        w = weights(t, th["1cX_base"][j]); I = lambda x: x @ w; B = I(d["base"][:, j]); line = []
        for v, lab in ((1, "tensor"), (0, "direction"), (2, "mean")):
            x = I(d["even"][:, j]) if v == 2 else I(d["odd"][:, j, :, v]); c = x.mean() / B.mean(); b = np.array([x[q].mean() / B[q].mean() for q in draws]); T = {q: (I(th[q + "_even"][j]) if v == 2 else I(th[q + "_odd"][j, :, v])) / I(th[q + "_base"][j]) for q in ("1cX", "size")}; gap = T["1cX"] - T["size"]
            if mode == "scatter": line.append("%s: sd of c %.4f, gap of the theories %+.4f, sd of chi %.2f" % (lab, b.std(), gap, b.std() / abs(gap))); continue
            chi, cb = (c - T["size"]) / gap, (b - T["size"]) / gap; lo, hi = np.percentile(cb, [2.5, 97.5]); res[nm + " " + lab] = {"c": c, "ci": np.percentile(b, [2.5, 97.5]).tolist(), "1c": T["1cX"], "size": T["size"], "chi": chi, "chi_ci": [lo, hi], "draws": cb.tolist()}
            line.append("%-9s c %+.4f [%+.4f, %+.4f], 1c %+.4f, size %+.4f; chi %+.2f [%+.2f, %+.2f]" % (lab, c, *np.percentile(b, [2.5, 97.5]), T["1cX"], T["size"], chi, lo, hi))
        print("%-14s" % nm, ("\n" + " " * 15).join(line))
    if mode != "scatter": json.dump(res, open(sys.argv[5], "w"))


if __name__ == "__main__": main()
