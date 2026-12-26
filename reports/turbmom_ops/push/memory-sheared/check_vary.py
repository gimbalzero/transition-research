"""python check_vary.py run KIND STATE.npz SEED OUT.npz : one window from a given field, same nudges, no kicks, at +S and -S.  KIND: base, step (half step), shear (half S), grid (N 128, field and nudges padded, same cut for all classes)
python check_vary.py compare THEORY.npz DIR OUT.json : largest change of each first-order reading against base, in units of the gap between the two theories. Prints differences only."""
import glob, json, sys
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
    th = np.load(sys.argv[2]); t = th["t"]; J = [0, 1, 2, 4, 5, 6]; W = {j: weights(t, th["size_base"][j]) for j in J}; bad = 0      # the readings that are used; class S isn't run
    def c(f):
        """tensor c of every reading in J"""
        z = np.load(f); d = [(z[x + "p"] - z[x + "m"]) / 2 / z["S"] for x in "FG"]; b = [(z[x + "p"] + z[x + "m"]) / 2 for x in "FG"]; return np.array([(d[0][:, j, 2] @ W[j]) / (b[0][:, j, 0] @ W[j]) if j < 3 else (d[1][:, 2, COL[j - 4]] @ W[j]) / (b[1][:, 0, COL[j - 4]] @ W[j]) for j in J])
    out = {}; gap = np.array([(th["1cX_odd"][j, :, 1] - th["size_odd"][j, :, 1]) @ W[j] / (th["size_base"][j] @ W[j]) for j in J]); print("%d fields per check; change of the tensor reading in units of the gap between the two theories" % len(glob.glob(sys.argv[3] + "/base_*.npz")))
    for kind in ("step", "shear", "grid"):
        D = np.array([(c(f) - c(f.replace(kind + "_", "base_"))) / gap for f in sorted(glob.glob(sys.argv[3] + "/" + kind + "_*.npz"))]); m, e = D.mean(0), D.std(0, ddof=1) / len(D)**.5
        for j, x, y in zip(J, m, e):
            ok = abs(x) <= (0.30 if j < 3 else 0.15) or (j < 3 and abs(x) < 2 * y); res = j >= 3 or 2 * y <= 0.30; bad += not ok; o = out.setdefault(NAME[j], {"largest": 0.0, "resolved": True, "passed": True}); o["largest"] = max(o["largest"], abs(float(x))); o["resolved"] &= bool(res); o["passed"] &= bool(ok)
            print("%-6s %-14s |mean| %.3f, its error %.3f  %s%s" % (kind, NAME[j], abs(x), y, "pass" if ok else "FAIL", "" if res else ", not resolved"))
    json.dump(out, open(sys.argv[4], "w"), indent=1)
    print("ALL PASS" if not bad else "%d FAILED" % bad)
