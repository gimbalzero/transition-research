"""D67 (data only): F_needed = l_m/(kappa y D) against (tau, y/Y). Criterion frozen in the derivation (f392bd44)."""
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
K, A, C = 0.401, 25.2, 1.118


def fneed(eta, yp, uvp, dudyp):
    tau = np.maximum(uvp + dudyp, 1e-12)
    D = 1 - np.exp(-yp * np.sqrt(tau) / A)
    lm = np.sqrt(np.maximum(uvp, 0)) / np.maximum(np.abs(dudyp), 1e-12)
    m = (yp >= 30) & (eta <= 0.7) & (uvp > 0)
    return tau[m], (eta / C)[m], (lm / (K * yp * D))[m]


pts = []   # (source, station, tau, yY, F)
meta = {}  # source -> descriptors
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{case}.npz"); nu = float(d["nu"][0])
    B, H, G, YP = [], [], [], []
    for j, i in enumerate(d["idx"]):
        x = float(d["x"][i])
        if not 1500 <= x <= 2300:
            continue
        y = d["y"][j]; U = d["U"][j]; uv = d["uv"][j]; ut = float(d["ut"][i]); d99 = float(d["delta99"][i])
        mm = (y > 0) & (y <= d99); y, U, uv = y[mm], U[mm], uv[mm]
        du = np.gradient(U, y)
        eta, yp, uvp, dup = y / d99, y * ut / nu, -uv / ut**2, du * nu / ut**2
        t, yy, F = fneed(eta, yp, uvp, dup)
        pts += [(case, j, a, b, c) for a, b, c in zip(t, yy, F)]
        tau = uvp + dup
        k30 = int(np.argmin(np.abs(yp - 30)))
        B.append(float(d["beta"][i])); H.append(float(d["deltas"][i] / d["theta"][i]))
        G.append(float(np.gradient(tau, yp)[k30]) * 1e3); YP.append(float(eta[np.argmax(tau)] / C))
    meta[case] = dict(beta=np.mean(B), H=np.mean(H), grad=np.mean(G), ypeak=np.mean(YP))
for f in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
    re_ = int(f.name[4:8])
    if re_ < 1000:
        continue
    d = np.loadtxt(f, comments="%")
    t, yy, F = fneed(d[:, 0], d[:, 1], -d[:, 6], d[:, 12])
    pts += [("zpg", re_, a, b, c) for a, b, c in zip(t, yy, F)]
meta["zpg"] = dict(beta=0.0, H=1.40, grad=0.0, ypeak=0.0)
for Re in (550, 950, 2000):
    d = np.loadtxt(ROOT / f"data/channel_dns/hoyas_jimenez_Re{Re}.prof", comments="%")
    eta, yp, uvp, dup = d[:, 0], d[:, 1], -d[:, 10], np.gradient(d[:, 2], d[:, 1])
    tau = np.maximum(uvp + dup, 1e-12); D = 1 - np.exp(-yp * np.sqrt(tau) / A)
    lm = np.sqrt(np.maximum(uvp, 0)) / np.maximum(np.abs(dup), 1e-12)
    m = (yp >= 30) & (eta <= 0.7) & (uvp > 0)
    pts += [("channel", Re, a, 0.0, c) for a, c in zip(tau[m], (lm / (K * yp * D))[m])]
meta["channel"] = dict(beta=float("nan"), H=float("nan"), grad=float("nan"), ypeak=0.0)

src = np.array([p[0] for p in pts]); st = np.array([str(p[1]) for p in pts])
T = np.array([p[2] for p in pts]); Yy = np.array([p[3] for p in pts]); F = np.array([p[4] for p in pts])
ti = np.floor(T / 0.25).astype(int); yi = np.floor(Yy / 0.05).astype(int)
between, within, binmean = [], [], {}
rows = []
for key in sorted(set(zip(ti, yi))):
    m = (ti == key[0]) & (yi == key[1])
    srcs = sorted(set(src[m]))
    means = {s: float(np.mean(F[m & (src == s)])) for s in srcs}
    binmean[key] = float(np.mean(list(means.values())))
    if len(srcs) >= 3:
        vals = np.array(list(means.values()))
        between.append((vals.max() - vals.min()) / vals.mean())
        for s in srcs:
            stmeans = [float(np.mean(F[m & (src == s) & (st == q)])) for q in sorted(set(st[m & (src == s)]))]
            if len(stmeans) >= 2:
                within.append(np.std(stmeans) / np.mean(stmeans))
        rows.append((key, srcs, means))
mb, mw = float(np.median(between)), float(np.median(within))
print(f"bins with >= 3 sources: {len(between)}; median between-source range {mb:.3f}; median within-source spread {mw:.3f}")
coll = mb <= 0.10 or mb <= 2 * mw
print(f"COLLAPSE (frozen criterion): {'YES' if coll else 'NO'}")
print("example bins (tau, y/Y) -> source means:")
for key, srcs, means in rows[:: max(1, len(rows) // 12)]:
    print(f"  tau {key[0] * 0.25:.2f}-{key[0] * 0.25 + 0.25:.2f}, y/Y {key[1] * 0.05:.2f}-{key[1] * 0.05 + 0.05:.2f}: " +
          ", ".join(f"{s} {v:.2f}" for s, v in means.items()))
# residual per source over shared bins
res = {}
for s in set(src):
    m = src == s
    r = F[m] / np.array([binmean[(a, b)] for a, b in zip(ti[m], yi[m])])
    res[s] = float(np.mean(r))
apg = ["b1n", "b2n", "m13n", "m16n", "m18n", "zpg"]
print("mean residual F/binmean per source: " + ", ".join(f"{s} {res[s]:.3f}" for s in sorted(res)))
for var in ("beta", "H", "grad", "ypeak"):
    x = [meta[s][var] for s in apg]; yv = [res[s] for s in apg]
    rho = spearmanr(x, yv).correlation
    print(f"Spearman(residual, {var}) over the 5 APG cases + ZPG: {rho:+.2f}   values: " +
          ", ".join(f"{s} {meta[s][var]:.3g}" for s in apg))
# the surface shape where it is defined: mean F_needed by y/Y for tau<=1 (ZPG + channel) and tau>1 (APG)
for lab, sel in (("tau <= 1", T <= 1), ("1 < tau <= 2", (T > 1) & (T <= 2)), ("tau > 2", T > 2)):
    print(f"F_needed mean by y/Y, {lab}: " + ", ".join(
        f"{b * 0.05:.2f}:{np.mean(F[sel & (yi == b)]):.2f}" for b in range(0, 13) if np.any(sel & (yi == b))))
# within-bin ordering: Spearman of the APG source means against each descriptor, over bins with >= 3 APG cases
for var in ("beta", "H", "grad", "ypeak"):
    rhos = []
    for key, srcs, means in rows:
        ss = [s for s in srcs if s in ("b1n", "b2n", "m13n", "m16n", "m18n")]
        if len(ss) >= 3:
            rhos.append(spearmanr([meta[s][var] for s in ss], [means[s] for s in ss]).correlation)
    print(f"within-bin Spearman(F_needed, {var}) over {len(rhos)} bins: mean {np.mean(rhos):+.2f}, min {np.min(rhos):+.2f}")
print("rank order of the five APG cases by each descriptor: " + "; ".join(
    f"{v}: " + "<".join(sorted(("b1n", "b2n", "m13n", "m16n", "m18n"), key=lambda s: meta[s][v])) for v in ("beta", "H", "grad", "ypeak")))
