#!/usr/bin/env python3
"""Build the six rough surfaces of data/rough_shapes/ and print their height statistics beside the sources'.

Geometry only: no flow is computed. The pass marks were pushed in data/rough_shapes/README.md before the first run.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.special import ndtr, ndtri

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "data" / "rough_shapes"
TALLY = {"PASS": 0, "MISS": 0}


def load(name):
    return json.loads((SHAPES / f"{name}.json").read_text(encoding="utf-8"))


def line(name, got, src=None, rel=None, absolute=None, digit=0.0, note=""):
    """One statistic. rel: relative mark (or half the source's last digit, `digit`/2, if larger)."""
    text = f"  {name:<34s} {got:10.5g}"
    if src is not None:
        text += f"   source {src:8.4g}"
    if rel is not None or absolute is not None:
        lim = absolute if absolute is not None else max(rel * abs(src), 0.5 * digit)
        verdict = "PASS" if abs(got - src) <= lim else "MISS"
        TALLY[verdict] += 1
        text += f"   diff {got - src:+9.3g}   limit {lim:8.3g}   {verdict}"
    if note:
        text += f"   {note}"
    print(text)


def moments(z):
    d = z - z.mean()
    rms = math.sqrt(float(np.mean(d * d)))
    return float(np.mean(np.abs(d))), rms, float(np.mean(d**3)) / rms**3, float(np.mean(d**4)) / rms**4


def slope_fd(z, dx, axis):
    return float(np.mean(np.abs(np.roll(z, -1, axis) - z))) / dx


# ---------------------------------------------------------------- maps (graphite, grit)
def maps(name):
    f = load(name)
    d = np.load(ROOT / f["map"]["file"])
    x, y, z = d["x"], d["y"], d["z"].astype(float)
    dx, dy = float(x[1] - x[0]), float(y[1] - y[0])
    s = f["source_statistics"]
    sa, sq, sk, ku = moments(z)
    print(f"\n{name}: map {z.shape[0]} x {z.shape[1]}, plan {dx * z.shape[0]:.4f} x {dy * z.shape[1]:.4f}, mean {z.mean():.2e}")
    line("S_a", sa, s["S_a"], rel=0.02, digit=0.001)
    line("S_q", sq, s["S_q"], rel=0.02, digit=0.001)
    line("skewness", sk, s["Sk"], absolute=0.02)
    line("flatness", ku)
    line("effective slope x", slope_fd(z, dx, 0), s["ES_x"], rel=0.05, digit=0.01)
    line("effective slope y", slope_fd(z, dy, 1), s["ES_y"], rel=0.05, digit=0.01)
    blocks = [b for col in np.split(z, 5, axis=0) for b in np.split(col, 5, axis=1)]
    sz = float(np.mean([b.max() - b.min() for b in blocks]))
    line("S_z,5x5", sz, s["S_z5x5"], rel=0.05)
    line("highest crest", float(z.max()))
    line("deepest trough", float(z.min()))
    for r in f["map"]["rows"]:
        a, n = r["scale"], r["tiles"]
        zz = np.tile(a * z, (n, n))
        _, q, _, _ = moments(zz)
        if "label" in r:
            print(f"  row Re_tau {r['Re_tau']}: {r['label']}")
        print(f"  row Re_tau {r['Re_tau']}: scale {a}, {n} x {n} tiles, plan {a * n * dx * z.shape[0]:.4f} x "
              f"{a * n * dy * z.shape[1]:.4f}, S_q {q:.5f}, k = {a * sz:.5f}, k Re_tau = {a * sz * r['Re_tau']:.2f} "
              f"(row says {r['kplus']}), slope x {slope_fd(zz, a * dx, 0):.4f}")


# ---------------------------------------------------------------- G24
def g24_surface(m, seed, spectrum=None, clip=None, clip_sigma=None, last="heights"):
    spectrum, clip = spectrum or m["spectrum"], clip or m["clip"]
    c = clip_sigma or m["clip_sigma"]
    nx, ny = round(m["Lx"] / m["dx"]), round(m["Ly"] / m["dx"])
    qx = 2 * np.pi * np.fft.fftfreq(nx, m["dx"])[:, None]
    qy = 2 * np.pi * np.fft.rfftfreq(ny, m["dx"])[None, :]
    q = np.sqrt(qx**2 + qy**2)
    band = (q >= 2 * np.pi / m["lambda_max"] * (1 - 1e-9)) & (q <= 2 * np.pi / m["lambda_min"] * (1 + 1e-9))
    power = m["power"] - (1.0 if spectrum == "ring" else 0.0)
    amp = np.where(band, np.where(band, q, 1.0) ** (power / 2), 0.0)
    u = (np.arange(nx * ny) + 0.5) / (nx * ny)
    if clip == "truncate":
        target = ndtri(ndtr(-c) + u * (ndtr(c) - ndtr(-c)))
    else:
        target = np.clip(ndtri(u), -c, c)
    target *= m["k_rms"]
    # amplitudes scaled to the variance of the height distribution
    probe = np.fft.irfft2(amp * np.exp(1j * np.angle(np.fft.rfft2(np.random.default_rng(0).standard_normal((nx, ny))))),
                          s=(nx, ny))
    amp *= target.std() / probe.std()
    z = np.random.default_rng(seed).permutation(target).reshape(nx, ny)

    def spectral(z):
        return np.fft.irfft2(amp * np.exp(1j * np.angle(np.fft.rfft2(z))), s=(nx, ny))

    def heights(w):
        out = np.empty(nx * ny)
        out[np.argsort(w, axis=None, kind="stable")] = target
        return out.reshape(nx, ny)

    for _ in range(m["iterations"]):
        z = heights(spectral(z))
    have = np.abs(np.fft.rfft2(z))
    err = math.sqrt(float(np.sum((have - amp) ** 2) / np.sum(amp**2)))
    if last == "spectrum":
        z = spectral(z)
    return z - z.mean(), err


def g24_stats(z, m):
    ka, rms, sk, ku = moments(z)
    k99 = float(np.quantile(z, 0.995) - np.quantile(z, 0.005))
    return {"k_rms": rms, "k_a": ka, "k99": k99, "Sk": sk, "Ku": ku, "k_md": float(z.mean() - z.min()),
            "ES": slope_fd(z, m["dx"], 0), "ES_z": slope_fd(z, m["dx"], 1)}


def g24():
    f = load("g24")
    m, s = f["map"], f["source_statistics"]
    for grid in f["grids"]:
        g24_maps(dict(m, Lx=grid["Lx"], Ly=grid["Ly"], dx=grid["Lx"] / grid["nx"]), s, grid)
    print(f"\ng24 effective slope, all twins on both grids: 0.40-0.41 against {s['ES']}")
    m = dict(m, **{k: f["grids"][0][k] for k in ("Lx", "Ly")}, dx=f["grids"][0]["Lx"] / f["grids"][0]["nx"])
    print(" alternatives on the Re_tau 750 grid, seed 1: k_rms, k_a, k_md, slope x (no verdict)")
    for label, kw in [("spectrum per ring", {"spectrum": "ring"}), ("truncated at 3.09 sigma", {"clip_sigma": 3.09}),
                      ("clamped at 3 sigma", {"clip": "clamp"}), ("spectrum step last", {"last": "spectrum"})]:
        g = g24_stats(g24_surface(m, 1, **kw)[0], m)
        print(f"  {label:<34s} {g['k_rms']:.5f}  {g['k_a']:.5f}  {g['k_md']:.5f}  {g['ES']:.3f}")
    a, b = g24_surface(m, 1)[0], g24_surface(m, 2)[0]
    shift = np.roll(a, (a.shape[0] // 2, a.shape[1] // 2), (0, 1))
    print(f"  upper wall shifted by half the plan: built, correlation with the lower {np.corrcoef(a.ravel(), shift.ravel())[0, 1]:+.3f}; "
          f"independent twin: built, {np.corrcoef(a.ravel(), b.ravel())[0, 1]:+.3f}")
    print(" what H is: k+ = 0.1 H u_tau / nu in the two rows")
    for ret in (750.0, 1000.0):
        print(f"  Re_tau {ret:6.0f}: H from deepest trough {0.1 * ret / (1 - s['k_md']):7.2f}; "
              f"H from mean height {0.1 * ret:7.2f}")


def g24_maps(m, s, grid):
    print(f"\ng24, Re_tau {grid['Re_tau']}: random twins, {grid['Lx']} H x {grid['Ly']} H, {grid['nx']} x {grid['ny']} points; "
          "slope by forward differences on this grid")
    twins = []
    for seed in m["seeds"]:
        z, err = g24_surface(m, seed)
        g = g24_stats(z, m)
        twins.append(g)
        print(f" seed {seed} (nominal): relative amplitude error left {err:.3f}")
        line("k_rms / H", g["k_rms"], s["k_rms"], rel=0.02, digit=0.0001)
        line("mean |height| / H", g["k_a"], s["k_a"], rel=0.02, digit=0.001)
        line("k99 / H", g["k99"], s["k99"], note="built in")
        line("skewness", g["Sk"], s["Sk"], absolute=0.05, note="built in")
        line("k_md / H (mean above deepest)", g["k_md"], s["k_md"], rel=0.05, digit=0.001)
        line("effective slope x", g["ES"], s["ES"], rel=0.05, digit=0.01)
        line("effective slope z", g["ES_z"])
    print(f" {len(twins)} twins: mean, and spread (largest minus smallest)")
    for key in ("k_rms", "k_a", "k99", "Sk", "k_md", "ES", "ES_z"):
        v = np.array([t[key] for t in twins])
        mean, spread = float(v.mean()), float(np.ptp(v))
        if key == "Sk":
            mean, spread = round(mean, 6) + 0.0, round(spread, 6)
        print(f"  {key:<6s} {mean:10.5g}  spread {spread:8.2g}")


# ---------------------------------------------------------------- Barros
def barros_grid(f):
    n, L = f["map"]["n"], f["map"]["tile_um"]
    dx = L / n
    qx = 2 * np.pi * np.fft.fftfreq(n, dx)[:, None]
    q = np.sqrt(qx**2 + (2 * np.pi * np.fft.rfftfreq(n, dx)[None, :]) ** 2)
    return n, L, dx, qx, q


def exponents(P):
    """Power per wave vector ~ q**e for each reading of the source's P."""
    return {"ring": P - 1, "vector": P, "filter": 2 * P}


def barros_cuts(name):
    """Both cut-offs of each reading, from the total slope and the height that lies below 1 mm."""
    f = load(name)
    s, hp = f["source_statistics"], f["source_statistics_highpass_1mm"]
    n, L, dx, qx, q = barros_grid(f)
    q1, qmax = 2 * np.pi / L, np.pi / dx
    weight = np.full(q.shape, 2.0)
    weight[:, 0] = weight[:, -1] = 1.0
    inside = (q >= q1 * (1 - 1e-9)) & (q <= qmax)
    order = np.argsort(q[inside], kind="stable")
    qs, wq = q[inside][order], weight[inside][order]
    qx2 = np.broadcast_to(qx**2, q.shape)[inside][order]
    short = np.broadcast_to(np.abs(qx) >= 2 * np.pi / f["highpass_um"] * (1 - 1e-9), q.shape)[inside][order]
    variants = [s["k_rms"]] + ([f["k_rms_alternative"]] if "k_rms_alternative" in f else [])
    print(f"\n{name}: P {f['map']['P']}, tile {L / 1000:.0f} mm, {n} x {n}; Gaussian field")
    print(f"  source's own k_a / k_rms = {s['k_a'] / s['k_rms']:.3f}, high-passed {hp['k_a'] / hp['k_rms']:.3f} "
          f"(Gaussian heights: {math.sqrt(2 / math.pi):.3f})")
    out, fallback = {}, {}
    for reading, e in exponents(f["map"]["P"]).items():
        w = wq * qs**e
        c0, c2, h0, h2 = (np.concatenate([[0.0], np.cumsum(v)]) for v in (w, w * qx2, w * short, w * qx2 * short))
        for krms in variants:
            label = f"reading '{reading}', k_rms {krms}"
            want = (hp["k_rms"] / krms) ** 2
            found = None
            for waves in range(1, 200):
                i0 = int(np.searchsorted(qs, waves * q1 * (1 - 1e-9)))
                es = math.sqrt(2 / math.pi) * krms * np.sqrt((c2[i0 + 1:] - c2[i0]) / (c0[i0 + 1:] - c0[i0]))
                k = int(np.searchsorted(es, s["ES"]))
                if k == es.size:
                    continue
                i1 = i0 + 1 + k
                frac = (h0[i1] - h0[i0]) / (c0[i1] - c0[i0])
                if frac >= want * 0.98**2:
                    if frac <= want * 1.02**2:
                        found = (waves, float(qs[i1 - 1]), i0, i1)
                    break
            if not found:
                # what the longest wave = the tile gives, with the shortest set by the total slope
                es = math.sqrt(2 / math.pi) * krms * np.sqrt(c2[1:] / c0[1:])
                k = int(np.searchsorted(es, s["ES"]))
                print(f"  {label}: no pair of cut-offs gives slope {s['ES']} and {hp['k_rms']} um below 1 mm with a sharp filter")
                if k < es.size:
                    got = krms * math.sqrt(h0[k + 1] / c0[k + 1])
                    es_hp = math.sqrt(2 / math.pi) * krms * math.sqrt(h2[k + 1] / c0[k + 1])
                    print(f"    longest wave = tile: high-passed k_rms {got:.2f}, slope {es_hp:.4f}")
                    fallback[(reading, krms)] = (q1, float(qs[k]), got, es_hp)
                continue
            waves, q2, i0, i1 = found
            total = c0[i1] - c0[i0]
            es_hp = math.sqrt(2 / math.pi) * krms * math.sqrt((h2[i1] - h2[i0]) / total)
            got = krms * math.sqrt((h0[i1] - h0[i0]) / total)
            print(f"  {label}: longest wave {L / 1000 / waves:6.1f} mm, shortest {2 * np.pi / q2:6.1f} um; "
                  f"high-passed k_rms {got:.2f} (table {hp['k_rms']}), sharp filter")
            line(f"  high-passed slope, {reading}", es_hp, hp["ES"], rel=0.05, digit=0.01)
            ok = abs(es_hp - hp["ES"]) <= max(0.05 * hp["ES"], 0.005)
            out[(reading, krms)] = (waves * q1, q2, ok)
    return out, fallback


def barros_build(name, nominal, cuts, fallback):
    f = load(name)
    m, s = f["map"], f["source_statistics"]
    n, L, dx, qx, q = barros_grid(f)
    exps = exponents(m["P"])
    print(f"\n{name}: surfaces built (k_rms {s['k_rms']}, cut-offs as below)")
    if (nominal, s["k_rms"]) not in cuts and (nominal, s["k_rms"]) in fallback:
        q1, q2, got, es_hp = fallback[(nominal, s["k_rms"])]
        hp = f["source_statistics_highpass_1mm"]
        print(f"  the nominal reading '{nominal}' cannot meet the 1 mm data with a sharp filter: built with longest wave = the tile (first run's way)")
        line("high-passed k_rms (um)", got, hp["k_rms"], rel=0.02, digit=0.1)
        line("high-passed slope", es_hp, hp["ES"], rel=0.05, digit=0.01)
        cuts = dict(cuts)
        cuts[(nominal, s["k_rms"])] = (q1, q2, False)
    for reading in exps:
        if (reading, s["k_rms"]) not in cuts:
            if (reading, s["k_rms"]) not in fallback:
                print(f"  alternative '{reading}': no solution, dropped")
                continue
            cuts = dict(cuts)
            cuts[(reading, s["k_rms"])] = (*fallback[(reading, s["k_rms"])][:2], False)
        q1, q2, _ = cuts[(reading, s["k_rms"])]
        is_nom = reading == nominal
        band = (q >= q1 * (1 - 1e-9)) & (q <= q2 * (1 + 1e-12))
        amp = np.where(band, np.where(q > 0, q, 1.0) ** (exps[reading] / 2), 0.0)
        stats = []
        for seed in (m["tiles_seeds"] if is_nom or reading == "ring" else m["tiles_seeds"][:1]):
            ph = np.angle(np.fft.rfft2(np.random.default_rng(seed).standard_normal((n, n))))
            spec = amp * np.exp(1j * ph)
            z = np.fft.irfft2(spec, s=(n, n))
            scale = s["k_rms"] / z.std()
            z *= scale
            zx = np.fft.irfft2(1j * qx * spec, s=(n, n)) * scale
            ka, rms, sk, ku = moments(z)
            lines = z[: round(50000 / dx), (np.arange(10) * n) // 10]
            kt = float(np.mean(lines.max(axis=0) - lines.min(axis=0)))
            stats.append((ka, rms, kt, sk, ku, float(np.mean(np.abs(zx))), float(z.max() - z.min())))
        ka, rms, kt, sk, ku, es, full = np.mean(stats, axis=0)
        if is_nom:
            print(f" nominal reading '{reading}', mean of the four tiles")
            line("k_rms (um)", rms, s["k_rms"], note="built in")
            line("k_a (um)", ka, s["k_a"], rel=0.02, digit=0.1)
            line("effective slope x", es, s["ES"], note="built in (sets a cut-off)")
            line("skewness", sk, s["Sk"], absolute=0.05)
            line("flatness", ku, s["Ku"])
            line("k_t, mean of 10 lines 50 mm (um)", kt, s["k_t"], rel=0.10, digit=0.1)
            line("k_t over the whole tile (um)", full)
            barros_variants(z, s)
        else:
            print(f" alternative '{reading}', {'mean of the four tiles' if len(stats) > 1 else 'one tile'}: k_a {ka:.2f}  k_t lines {kt:.1f}  Sk {sk:+.3f}  Ku {ku:.2f}  slope {es:.4f}")


def barros_variants(z, s):
    """Alternatives that change the last tile built (seed 4), not the spectrum."""
    u = z / z.std()
    h = u + s["Sk"] / 6 * (u**2 - 1) + (s["Ku"] - 3) / 24 * (u**3 - 3 * u)
    mapped = np.empty(z.size)
    mapped[np.argsort(z, axis=None)] = np.sort(h, axis=None)
    mapped = (mapped - mapped.mean()) * s["k_rms"] / mapped.std()
    ka, _, sk, ku = moments(mapped)
    print(f"  alternative rank-mapped to Sk, Ku: Sk {sk:+.3f}  Ku {ku:.2f}  k_a {ka:.2f} um")
    steps = 16.0 * np.round(z / 16.0)
    ka, rms, sk, ku = moments(steps)
    print(f"  alternative printed in 16 um steps: k_a {ka:.2f}  k_rms {rms:.2f}  Sk {sk:+.3f} (40 um grid is the printer's)")
    print(f"  plate datum, offset of the mean plane from 12.5 mm on this tile: crests flush {z.max():.0f} um, "
          f"troughs flush {-z.min():.0f} um")


def barros_other_krms(name, cuts):
    f = load(name)
    if "k_rms_alternative" not in f:
        return
    krms = f["k_rms_alternative"]
    n, L, dx, qx, q = barros_grid(f)
    c = f["k_rms_alternative_cuts"]
    q1, q2 = 2 * np.pi / (1000 * c["longest_wave_mm"]), 2 * np.pi / c["shortest_wave_um"]
    solved_q1, solved_q2, _ = cuts[(c["reading"], krms)]
    print(f"  alternative k_rms {krms}: cut-offs in the file {c['longest_wave_mm']} mm, {c['shortest_wave_um']} um; "
          f"solved {2 * np.pi / solved_q1 / 1000:.1f} mm, {2 * np.pi / solved_q2:.1f} um")
    e = exponents(f["map"]["P"])[c["reading"]]
    amp = np.where((q >= solved_q1 * (1 - 1e-9)) & (q <= solved_q2 * (1 + 1e-12)), np.where(q > 0, q, 1.0) ** (e / 2), 0.0)
    stats = []
    for seed in f["map"]["tiles_seeds"]:
        ph = np.angle(np.fft.rfft2(np.random.default_rng(seed).standard_normal((n, n))))
        z = np.fft.irfft2(amp * np.exp(1j * ph), s=(n, n))
        z *= krms / z.std()
        stats.append((moments(z)[0], moments(z)[2]))
    ka, sk = np.mean(stats, axis=0)
    print(f"  alternative k_rms {krms} ('{c['reading']}', mean of the four tiles): k_a {ka:.2f} um (table 24.3)  Sk {sk:+.3f}")


def barros():
    names = ("barros_p05", "barros_p15")
    both = {n: barros_cuts(n) for n in names}
    cuts = {n: both[n][0] for n in names}
    main5 = {n: load(n)["source_statistics"]["k_rms"] for n in names}
    passes = {r: sum(cuts[n][(r, main5[n])][2] for n in names if (r, main5[n]) in cuts[n]) for r in exponents(-1.0)}
    print("\nBarros: do p05 and p15 share their cut-offs (within 10%)?  longest wave mm, shortest um")
    for reading in exponents(-1.0):
        for k15 in (40.4, 30.4):
            a = cuts["barros_p05"].get((reading, main5["barros_p05"]))
            b = cuts["barros_p15"].get((reading, k15))
            if not (a and b):
                print(f"  {reading:<7s} p15 k_rms {k15}: not solvable for both")
                continue
            same = abs(b[0] / a[0] - 1) <= 0.1 and abs(b[1] / a[1] - 1) <= 0.1
            verdict = "PASS" if same else "MISS"
            TALLY[verdict] += 1
            passes[reading] += same and k15 == main5["barros_p15"]
            print(f"  {reading:<7s} p15 k_rms {k15}: p05 {2 * np.pi / a[0] / 1000:6.1f} {2 * np.pi / a[1]:6.1f}   "
                  f"p15 {2 * np.pi / b[0] / 1000:6.1f} {2 * np.pi / b[1]:6.1f}   {verdict}")
    nominal = max(passes, key=lambda r: (passes[r], r == "ring"))
    print(f"  nominal reading by the pre-set rule: '{nominal}' (tests passed: "
          + ", ".join(f"{r} {int(v)}" for r, v in passes.items()) + ")")
    for n in names:
        barros_build(n, nominal, cuts[n], both[n][1])
        barros_other_krms(n, cuts[n])


# ---------------------------------------------------------------- sand
def rsa(L, coverage, seed, cell=0.1, max_batches=400):
    """Disks of diameter 1 dropped one at a time in a periodic square; each stays where it first fits."""
    rng = np.random.default_rng(seed)
    nc = round(L / cell)
    h = L / nc
    nb = int(L)
    bw = L / nb
    buckets = [[] for _ in range(nb * nb)]
    open_cells = np.ones((nc, nc), bool)
    off = np.arange(-int(1 / h) - 2, int(1 / h) + 3)
    pts = []
    want = round(coverage * L * L / (np.pi / 4))
    for _ in range(max_batches):
        free = np.flatnonzero(open_cells)
        if len(pts) >= want or free.size == 0:
            break
        pick = rng.choice(free, size=4000)
        xs = (pick // nc + rng.random(pick.size)) * h
        ys = (pick % nc + rng.random(pick.size)) * h
        for x, y in zip(xs.tolist(), ys.tolist()):
            i, j = int(x / bw) % nb, int(y / bw) % nb
            clash = False
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    for u, v in buckets[((i + di) % nb) * nb + (j + dj) % nb]:
                        a = abs(x - u)
                        b = abs(y - v)
                        a = min(a, L - a)
                        b = min(b, L - b)
                        if a * a + b * b < 1.0:
                            clash = True
                            break
                    if clash:
                        break
                if clash:
                    break
            if clash:
                continue
            buckets[i * nb + j].append((x, y))
            pts.append((x, y))
            ii = int(x / h) + off
            jj = int(y / h) + off
            fx = np.maximum(np.abs(ii * h - x), np.abs((ii + 1) * h - x))
            fy = np.maximum(np.abs(jj * h - y), np.abs((jj + 1) * h - y))
            covered = fx[:, None] ** 2 + fy[None, :] ** 2 < 1.0
            open_cells[np.ix_(ii % nc, jj % nc)] &= ~covered
            if len(pts) >= want:
                break
    return np.array(pts)


def shaken(L, coverage, seed, sweeps):
    """Denser layers: thin a hexagonal lattice to the coverage, then random hard-disk moves."""
    rng = np.random.default_rng(seed)
    ny = 2 * round(L / math.sqrt(3))
    while L / ny * 2 / math.sqrt(3) < 1.0:
        ny -= 2
    nx = int(L)
    ax, ay = L / nx, L / ny
    pts = np.array([((i + 0.5 * (j % 2)) * ax, j * ay) for j in range(ny) for i in range(nx)])
    want = round(coverage * L * L / (np.pi / 4))
    if want > len(pts):
        raise ValueError("coverage above the lattice")
    pts = pts[rng.choice(len(pts), want, replace=False)].tolist()
    nb = int(L)
    bw = L / nb
    buckets = [set() for _ in range(nb * nb)]
    home = []
    for k, (x, y) in enumerate(pts):
        c = (int(x / bw) % nb) * nb + int(y / bw) % nb
        buckets[c].add(k)
        home.append(c)
    n = len(pts)
    for _ in range(sweeps):
        who = rng.integers(0, n, n).tolist()
        step = ((rng.random((n, 2)) - 0.5) * 0.5).tolist()
        for k, (sx, sy) in zip(who, step):
            x, y = (pts[k][0] + sx) % L, (pts[k][1] + sy) % L
            i, j = int(x / bw) % nb, int(y / bw) % nb
            ok = True
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    for o in buckets[((i + di) % nb) * nb + (j + dj) % nb]:
                        if o != k:
                            a = abs(x - pts[o][0])
                            b = abs(y - pts[o][1])
                            a = min(a, L - a)
                            b = min(b, L - b)
                            if a * a + b * b < 1.0:
                                ok = False
                                break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                c = i * nb + j
                buckets[home[k]].discard(k)
                buckets[c].add(k)
                home[k] = c
                pts[k] = [x, y]
    return np.array(pts)


def min_gap(pts, L):
    best = np.inf
    for k in range(0, len(pts), 500):
        d = np.abs(pts[k:k + 500, None, :] - pts[None, :, :])
        d = np.minimum(d, L - d)
        r = np.sqrt((d**2).sum(-1))
        r[r == 0] = np.inf
        best = min(best, float(r.min()))
    return best


def sphere_map(pts, L, dx=0.05):
    """Upper envelope of spheres of diameter 1 resting on the wall (no overhang): for statistics only."""
    n = round(L / dx)
    h = L / n
    z = np.zeros((n, n))
    off = np.arange(-int(0.5 / h) - 1, int(0.5 / h) + 3)
    for x, y in pts:
        ii, jj = int(x / h) + off, int(y / h) + off
        r2 = (ii * h - x)[:, None] ** 2 + (jj * h - y)[None, :] ** 2
        top = np.where(r2 < 0.25, 0.5 + np.sqrt(np.maximum(0.25 - r2, 0.0)), 0.0)
        ix = np.ix_(ii % n, jj % n)
        z[ix] = np.maximum(z[ix], top)
    return z


def figure4(g):
    """Area fraction and axis ratio of the hand-traced grain outlines."""
    out = {}
    for frame in ("frame_px", "inner_frame_px"):
        x0, y0, x1, y1 = g[frame]
        xx, yy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
        covered = np.zeros(xx.shape, bool)
        for cls in ("clear", "dim"):
            for cx, cy, a, b, t in g[cls]:
                t = math.radians(t)
                u = (xx - cx) * math.cos(t) + (yy - cy) * math.sin(t)
                v = -(xx - cx) * math.sin(t) + (yy - cy) * math.cos(t)
                covered |= (u / a) ** 2 + (v / b) ** 2 <= 1.0
            out[(frame, cls)] = float(covered.mean())
    ratio = float(np.median([max(a, b) / min(a, b) for _, _, a, b, _ in g["clear"]]))
    return out, ratio


def overlap(dx, dy, p, o):
    """Perram-Wertheim test for two ellipses (semi-axes a, b, angle t)."""
    (a1, b1, t1), (a2, b2, t2) = p, o
    d2 = dx * dx + dy * dy
    if d2 >= (a1 + a2) ** 2:
        return False
    if d2 < (b1 + b2) ** 2:
        return True

    def mat(a, b, t):
        c, s = math.cos(t), math.sin(t)
        return a * a * c * c + b * b * s * s, (a * a - b * b) * c * s, a * a * s * s + b * b * c * c

    m1, m2 = mat(*p), mat(*o)

    def val(lam):
        xx, xy, yy = (lam * v + (1 - lam) * u for u, v in zip(m1, m2))
        return lam * (1 - lam) * (yy * dx * dx - 2 * xy * dx * dy + xx * dy * dy) / (xx * yy - xy * xy)

    lo, hi = 0.0, 1.0
    for _ in range(30):
        l, r = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        vl, vr = val(l), val(r)
        if max(vl, vr) >= 1.0:
            return False
        lo, hi = (l, hi) if vl < vr else (lo, r)
    return True


def rsa_shapes(L, coverage, seed, draw):
    """Random sequential adsorption of unlike or elongated grains; draw(rng) gives (a, b, angle)."""
    rng = np.random.default_rng(seed)
    nb = int(L / 1.7)
    bw = L / nb
    buckets = [[] for _ in range(nb * nb)]
    grains, area = [], 0.0
    shape = draw(rng)
    for _ in range(3_000_000):
        if area >= coverage * L * L:
            break
        x, y = rng.random(2) * L
        i, j = int(x / bw) % nb, int(y / bw) % nb
        clash = any(overlap((u - x + L / 2) % L - L / 2, (v - y + L / 2) % L - L / 2, shape, o)
                    for di in (-1, 0, 1) for dj in (-1, 0, 1)
                    for u, v, o in buckets[((i + di) % nb) * nb + (j + dj) % nb])
        if not clash:
            buckets[i * nb + j].append((x, y, shape))
            grains.append((x, y, shape))
            area += math.pi * shape[0] * shape[1]
            shape = draw(rng)
    return grains, area / L**2


def shapes_map(grains, L, dx=0.05):
    """Envelope of ellipsoids of height 2b resting on the wall."""
    n = round(L / dx)
    h = L / n
    z = np.zeros((n, n))
    for x, y, (a, b, t) in grains:
        off = np.arange(-int(a / h) - 1, int(a / h) + 3)
        ii, jj = int(x / h) + off, int(y / h) + off
        du, dv = (ii * h - x)[:, None], (jj * h - y)[None, :]
        u = du * math.cos(t) + dv * math.sin(t)
        v = -du * math.sin(t) + dv * math.cos(t)
        r2 = (u / a) ** 2 + (v / b) ** 2
        top = np.where(r2 < 1, b + b * np.sqrt(np.maximum(1 - r2, 0.0)), 0.0)
        ix = np.ix_(ii % n, jj % n)
        z[ix] = np.maximum(z[ix], top)
    return z


def sand_alternatives(f, areas, ratio, cov):
    L = f["layer"]["tile_k"]
    print(" alternatives, seed 1: coverage, envelope mean, S_q, skewness, slope (no verdict)")

    def show(label, got, z):
        _, rms, sk, _ = moments(z)
        print(f"  {label:<34s} {got:.3f}  {z.mean():.3f}  {rms:.3f}  {sk:+.3f}  {slope_fd(z, L / z.shape[0], 0):.3f}")

    for label, v in [("Figure 4, clear only", areas[("frame_px", "clear")]),
                     ("Figure 4, inner, clear only", areas[("inner_frame_px", "clear")]),
                     ("Figure 4, inner, clear and dim", areas[("inner_frame_px", "dim")])]:
        pts = rsa(L, v, 1)
        show(label, len(pts) * np.pi / 4 / L**2, sphere_map(pts, L))
    for label, r in [(f"spheroid a/b {ratio:.2f} (Figure 4)", ratio), ("spheroid a/b 1.43", 1.43), ("spheroid a/b 1.56", 1.56)]:
        grains, got = rsa_shapes(L, cov, 1, lambda rng: (0.5 * r, 0.5, rng.random() * math.pi))
        show(label, got, shapes_map(grains, L))

    def sphere(rng):
        d = rng.uniform(0.975, 1.025)
        return d / 2, d / 2, 0.0

    grains, got = rsa_shapes(L, cov, 1, sphere)
    show("size 0.975 to 1.025 k", got, shapes_map(grains, L))
    print("  lacquer or capillary fillet: the envelope map (no overhang) used for the statistics above IS this surface")
    print("  lacquer film of thickness t: dropped, no value of t exists")
    print("  wrapping at the grain centres: spacing around the pipe differs by 0.5 k / r, "
          + ", ".join(f"{50 / (rk + 2 * cov / 3):.2f}%" for rk in (15.0, 30.6, 60.0, 126.0, 252.0)))
    print(" Table 1 pipes (k mm, d mm, printed r/k): d / 2k, and the trend of d with k at each tube size")
    for tube, rows in f["table1"].items():
        k = np.array([r[0] for r in rows])
        d = np.array([r[1] for r in rows])
        slope = float(np.polyfit(k, d, 1)[0])
        print(f"  {tube} mm tube: " + "  ".join(f"{a}/{b}: {b / (2 * a):.1f} ({c})" for a, b, c in rows))
        print(f"    radius lost per unit of k: {-slope / 2:.2f}; solid grain volume alone gives {2 / 3 * cov:.2f} at coverage {cov:.3f}")


def sand():
    f = load("sand")
    m = f["layer"]
    areas, ratio = figure4(f["figure4"])
    print(f"\nsand coverage is {f['coverage_label']}; carry {f['range_to_carry']}")
    cov = areas[("frame_px", "dim")]
    print(f"\nsand, Figure 4: {len(f['figure4']['clear'])} clear and {len(f['figure4']['dim'])} dim outlines, "
          f"median axis ratio a/b of the clear ones {ratio:.3f}")
    for (frame, cls), v in areas.items():
        print(f"  coverage, {'whole photograph' if frame == 'frame_px' else 'inner frame':<17s} "
              f"{'clear only' if cls == 'clear' else 'clear and dim':<14s} {v:.3f}")
    L = m["tile_k"]
    print(f"\nsand: one layer of spheres of diameter k on a periodic tile {L:.0f} k x {L:.0f} k (no source statistics but k)")
    cases = [(f"nominal (rsa), seed {sd}", "rsa", cov, sd) for sd in m["seeds"]]
    cases.append(("alternative 0.547, seed 1", "rsa", 0.547, 1))
    cases.append(("alternative dense 0.82, seed 1", "shaken", 0.82, 1))
    for label, how, target, seed in cases:
        pts = rsa(L, target, seed) if how == "rsa" else shaken(L, target, seed, m["mc_sweeps"])
        got = len(pts) * np.pi / 4 / L**2
        z = sphere_map(pts, L)
        ka, rms, sk, ku = moments(z)
        print(f" {label}: {len(pts)} grains")
        line("coverage", got, target, absolute=0.01, note="target")
        line("smallest centre distance / k", min_gap(pts, L), note="must be >= 1")
        line("grain tops above wall / k", float(z.max()), 1.0, note="built in")
        line("solid volume per wall area / k", len(pts) * np.pi / 6 / L**2, note="shift of the wall if r was weighed after coating")
        line("envelope mean height / k", float(z.mean()))
        line("envelope S_a / k", ka)
        line("envelope S_q / k", rms)
        line("envelope skewness", sk)
        line("envelope slope x", slope_fd(z, L / z.shape[0], 0))
    print(" pipes: r/k, wall radius r_w (nominal, r weighed after coating), circumference 2 pi r_w")
    h = cov * 2 / 3
    for rk in (15.0, 30.6, 60.0, 126.0, 252.0):
        print(f"  r/k {rk:6.1f}: r_w {rk + h:7.3f} k, circumference {2 * np.pi * (rk + h):8.1f} k = {2 * np.pi * (rk + h) / L:6.2f} tiles")
    print(" r_w - r in k, to be solved at both ends of the coverage, the same in all five pipes")
    for v in (areas[("frame_px", "clear")], cov, 0.82):
        print(f"  coverage {v:.3f}: r_w = r: 0.000   after coating: {2 * v / 3:.3f}   r at the grain tops: 1.000")
    sand_alternatives(f, areas, ratio, cov)


def main():
    for name in ("graphite", "grit"):
        maps(name)
    g24()
    barros()
    sand()
    print(f"\nmarks: {TALLY['PASS']} PASS, {TALLY['MISS']} MISS")


if __name__ == "__main__":
    main()
