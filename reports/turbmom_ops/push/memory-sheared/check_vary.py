"""python check_vary.py run KIND STATE.npz SEED OUT.npz : one window from a given field, same nudges, no kicks, at +S and -S.  KIND: base, step (half step), shear (half S), grid (N 128, field and nudges padded, same cut for all classes)
python check_vary.py compare THEORY.npz DIR : largest change of each first-order reading against base, in units of the gap between the two theories. Prints differences only."""
import glob, sys
import numpy as np
NU, S, T, NL, DT = 0.0169, 0.5, 0.48, 10, 0.008


def pad(a, n, m, ct):
    o = np.zeros(a.shape[:-3] + (m, m, m // 2 + 1), ct); i = np.r_[0:n // 2, -(n // 2 - 1):0]; o[..., i[:, None], i[None], :n // 2] = a[..., i[:, None], i[None], :n // 2]; return o


if sys.argv[1] == "run":
    from sbox import SBox
    CLASSES = ("L", "M", "E")
    from srun import window
    kind, seed = sys.argv[2], int(sys.argv[4]); b = SBox(96, NU); u = np.load(sys.argv[3])["u"]; r = np.random.default_rng([seed, 5]); iw = np.rint(b.k20).astype(int); cnt = np.maximum(np.bincount(iw.ravel(), (b.w * b.keep).ravel()), 1)
    z = b.random(r, lambda k: k**2) * b.rt(96**1.5); d = (z * np.sqrt(np.bincount(iw.ravel(), (b.w * b.keep * 0.5 * (np.abs(u)**2).sum(0)).ravel()) / cnt)[iw]).astype(b.ct); sg = [b.signs(r) for _ in CLASSES]; tg = [b.signed(c, u, sg[j]) for j, c in enumerate(CLASSES)] + [d]; dt, s = DT, S
    if kind == "step": dt = DT / 2
    if kind == "shear": s = S / 2
    if kind == "grid": q = SBox(128, NU); u, tg, sg = pad(u, 96, 128, q.ct), [pad(x, 96, 128, q.ct) for x in tg], [pad(x, 96, 128, np.float32) for x in sg]; b = q; b.band = {n: v & (b.k20 <= 1024) for n, v in b.band.items()}
    o = {}
    for nm, x in (("p", s), ("m", -s)): o.update({k + nm: v for k, v in window(b, CLASSES, u, tg, sg, x, ((0, 1), (1, 2), (2, 0))[seed % 3], None, NL, int(round(T / NL / dt)), dt)[0].items()})
    np.savez(sys.argv[5], S=s, **o); print(kind, seed, "done")
else:
    from sanalyse import NAME, COL, weights
    th = np.load(sys.argv[2]); t = th["t"]; bad = 0
    def curves(f): z = np.load(f); F, G = ((z[x + "p"] - z[x + "m"]) / 2 / z["S"] for x in "FG"); B, H = ((z[x + "p"] + z[x + "m"])[:, :, 0] / 2 if x == "F" else (z[x + "p"] + z[x + "m"])[:, 0] / 2 for x in "FG"); return np.concatenate([F.transpose(1, 0, 2), G[:, :3][..., COL].transpose(2, 0, 1)])[..., 1:], np.concatenate([B.T, H[:, COL].T])
    for kind in ("step", "shear", "grid"):
        fs = sorted(glob.glob(sys.argv[3] + "/" + kind + "_*.npz")); D = []
        for f in fs: (a, x), (b, y) = curves(f), curves(f.replace(kind + "_", "base_")); W = np.array([weights(t, th["1cX_base"][j]) for j in range(8)]); D.append(((a - b) * W[..., None]).sum(1) / (y * W).sum(1)[:, None])
        D = np.array(D); gap = np.array([[((th["1cX_odd"][j, :, v] / 1 * W[j]).sum() / (th["1cX_base"][j] * W[j]).sum() - (th["size_odd"][j, :, v] * W[j]).sum() / (th["size_base"][j] * W[j]).sum()) for v in (0, 1)] for j in range(8)])
        print("%-6s %d fields, change of the tensor reading / gap: root mean square" % (kind, len(fs)), " ".join("%s %.3f" % (n.replace("single ", ""), v) for n, v in zip(NAME, np.sqrt((D[..., 1]**2).mean(0)) / np.abs(gap[:, 1]))), "  size of the mean", " ".join("%.3f" % v for v in np.abs(D[..., 1].mean(0)) / np.abs(gap[:, 1])))
