"""python scatter.py DIR_GLOB S : scatter of one window for every reading, set beside the gap between the two theories (made-up spectrum). No average, no sign."""
import sys
import numpy as np
import glob
NAME = ["trio L", "trio M", "trio E", "trio S", "single 2.5-5", "single 5-8", "single 8-12.7", "single 16-"]


def load(pat, S):
    z = [np.load(f) for f in sorted(glob.glob(pat))]; R = {q: np.concatenate([np.array([x["F" + q] for x in z]).transpose(0, 2, 1, 3), np.array([x["G" + q] for x in z])[:, :, :3][..., (1, 2, 3, 5)].transpose(0, 3, 1, 2)], 1) for q in "pm0"}
    return {"odd": (R["p"] - R["m"])[..., 1:] / 2 / S, "even": (R["p"] + R["m"] - 2 * R["0"])[..., 0] / 2 / S**2, "base": R["0"][..., 0]}, z


GAP = dict(zip(NAME, zip((-.0145, -.0038, .0016, None, -.0333, -.0312, -.0305, None), (-.0039, .0033, .0065, None, -.0237, -.0187, -.0179, None), (-.0087, -.0116, -.0142, None, -.0077, -.0073, -.0067, None), (-.0111, -.0137, -.0161, None, -.0102, -.01, -.0089, None))))
d, s = load(sys.argv[1], float(sys.argv[2])); n = len(s); w = np.ones(d["base"].shape[-1]); w[[0, -1]] = .5; print("%d windows" % n)
for j, nm in enumerate(NAME):
    B = (d["base"][:, j] @ w); T = d["odd"][:, j, :, 1] @ w; D = d["odd"][:, j, :, 0] @ w; E = d["even"][:, j] @ w; sd = lambda x: np.std((x - B * x.mean() / B.mean()) / B.mean(), ddof=1); g = GAP[nm]
    print("%-13s sd of one window: tensor %.4f  direction %.4f  mean %.4f  unsheared %.3f" % (nm, sd(T), sd(D), sd(E), B.std(ddof=1) / B.mean()), "" if g[0] is None else " in units of the gap: tensor %.1f, mean %.1f" % (sd(T) / abs(g[1] - g[0]), sd(E) / abs(g[3] - g[2])))
