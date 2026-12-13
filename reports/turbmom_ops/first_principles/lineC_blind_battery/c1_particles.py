"""c1: independent Monte Carlo particle implementation of the LOOP12 model (coupling form, s = 0.45) on the S-bend,
as frozen in LOOPC1_FREEZE.md. Shares no code with fp9/fp15/fp16. Line C sandbox, screen-grade, NOT blind.
Writes c1_particles_table.json. Exits non-zero if criterion B fails."""
import json
import os
import re
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FP = os.path.join(HERE, "..")
S_COUPLING, G = 0.45, 1.6
SEGMENTS = [(0.85, 5.07, -0.05), (5.07, 9.30, 0.06), (9.30, 12.32, 0.0)]   # HOM28A.DAT, negative entrance


def isotropic(n, rng):
    """n random modes: unit k uniform on the sphere, unit velocity uniform on the circle normal to k."""
    k = rng.standard_normal((n, 3))
    k /= np.linalg.norm(k, axis=1)[:, None]
    a = rng.standard_normal((n, 3))
    a -= np.sum(a * k, 1)[:, None] * k
    a /= np.linalg.norm(a, axis=1)[:, None]
    return k, a


def dudt(u, kx, ky, kz, omega):
    """Linearised inviscid equation for one mode, unit shear dU_x/dy, frame rotation omega about z."""
    k2 = kx * kx + ky * ky + kz * kz
    zxu0, zxu1 = -u[:, 1], u[:, 0]
    p = (2 * kx * u[:, 1] + 2 * omega * (kx * zxu0 + ky * zxu1)) / k2
    out = np.empty_like(u)
    out[:, 0] = -u[:, 1] - 2 * omega * zxu0 + kx * p
    out[:, 1] = -2 * omega * zxu1 + ky * p
    out[:, 2] = kz * p
    return out


def stresses(u):
    R = u.T @ u
    return R / np.trace(R)


def events(k, u, frac_dt, rng):
    Rh = stresses(u)
    n = k / np.linalg.norm(k, axis=1)[:, None]
    h = 3 * S_COUPLING * np.einsum("ni,ij,nj->n", n, Rh, n)
    hit = rng.random(len(h)) < -np.expm1(-h * frac_dt)
    m = int(hit.sum())
    if m:
        e = np.sqrt(np.sum(u[hit] ** 2, 1))
        kn, an = isotropic(m, rng)
        k[hit] = kn
        u[hit] = an * e[:, None]


def step(k, u, dt, omega, rng):
    events(k, u, dt / 2, rng)
    kx, ky, kz = k[:, 0], k[:, 1], k[:, 2]
    a = dudt(u, kx, ky, kz, omega)
    kyh = ky - 0.5 * dt * kx
    b = dudt(u + 0.5 * dt * a, kx, kyh, kz, omega)
    c = dudt(u + 0.5 * dt * b, kx, kyh, kz, omega)
    kyn = ky - dt * kx
    d = dudt(u + dt * c, kx, kyn, kz, omega)
    u += dt / 6 * (a + 2 * b + 2 * c + d)
    k[:, 1] = kyn
    u -= (np.sum(u * k, 1) / np.sum(k * k, 1))[:, None] * k      # remove round-off drift of k.u
    events(k, u, dt / 2, rng)
    u /= np.sqrt(np.sum(u * u) / len(u))


def ratios(u):
    R = stresses(u)
    return [float(R[0, 0]), float(R[1, 1]), float(R[2, 2]), float(-R[0, 1])]


def run(args):
    seed, npart, dt = args
    rng = np.random.default_rng(seed)
    k, u = isotropic(npart, rng)
    for _ in range(int(round(40.0 / dt))):
        step(k, u, dt, 0.0, rng)
    rows = [[0.85] + ratios(u)]
    for x0, x1, sc in SEGMENTS:
        n = int(np.ceil((x1 - x0) * G * (1 - sc) / dt))
        h = (x1 - x0) * G * (1 - sc) / n
        for i in range(n):
            step(k, u, h, -sc / (1 - sc), rng)
            rows.append([x0 + (i + 1) * (x1 - x0) / n] + ratios(u))
    return rows


def measured():
    rows = []
    for ln in open(os.path.join(HERE, "..", "..", "..", "..", "data", "curved_shear_sbend_chebbi1998", "HOM28B.DAT")):
        p = ln.split()
        if len(p) == 5 and all(re.fullmatch(r"-?\d*\.?\d+", t) for t in p):
            rows.append([float(t) for t in p])
    d = np.array(rows)
    d = d[(d[:, 0] >= 0.85) & (d[:, 0] <= 12.32)]
    return d[:, 0], d[:, 1:] / d[:, 1:4].sum(1)[:, None]


def at(tab, x):
    return np.array([[np.interp(xi, tab[:, 0], tab[:, j]) for j in range(1, 5)] for xi in x])


if __name__ == "__main__":
    NP, SEEDS = 400_000, [11, 12, 13, 14]
    with ProcessPoolExecutor(4) as ex:
        base = [np.array(r) for r in ex.map(run, [(s, NP, 0.025) for s in SEEDS])]
        fine = [np.array(r) for r in ex.map(run, [(s + 100, NP, 0.0125) for s in SEEDS])]
    x, meas = measured()
    names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]
    B = np.array([at(t, x) for t in base]); F = np.array([at(t, x) for t in fine])
    mb, sb = B.mean(0), B.std(0, ddof=1) / np.sqrt(len(SEEDS))
    mf, sf = F.mean(0), F.std(0, ddof=1) / np.sqrt(len(SEEDS))
    json.dump({"x": x.tolist(), "mean": mb.tolist(), "stderr": sb.tolist(), "mean_half_step": mf.tolist(),
               "stderr_half_step": sf.tolist(), "particles_per_seed": NP, "seeds": SEEDS},
              open(os.path.join(HERE, "c1_particles_table.json"), "w"))
    com = at(np.array(json.load(open(os.path.join(FP, "fp16_sbend_table.json")))["scored"]), x)
    ok = True

    spin = np.array([t[0, 1:] for t in base]).mean(0)
    c1 = bool(np.max(np.abs(spin / np.array([0.511, 0.182, 0.306, 0.127]) - 1)) < 0.02)
    ok &= c1
    print("1. spin-up state (mean of seeds): " + " ".join(f"{v:.4f}" for v in spin) + f" against (0.511, 0.182, 0.306, 0.127): {'PASS' if c1 else 'FAIL'}")

    print("   s/h  | committed uu vv ww -uv    | particles uu vv ww -uv   | 3 std. errors")
    for xi, c, p, s in zip(x, com, mb, sb):
        print(f"  {xi:5.2f} | " + " ".join(f"{v:.4f}" for v in c) + " | " + " ".join(f"{v:.4f}" for v in p) + " | " + " ".join(f"{3*v:.4f}" for v in s))
    diff = np.abs(mb - com) - 3 * sb
    rel = diff[:, :3] / com[:, :3]
    c2 = bool(rel.max() <= 0.02 and diff[:, 3].max() <= 0.004)
    ok &= c2
    raw = np.abs(mb - com)
    print(f"2. particles against the committed table at {len(x)} stations: largest difference uu {raw[:,0].max()/1:.4f} "
          f"({(raw[:,0]/com[:,0]).max():.1%}), vv {raw[:,1].max():.4f} ({(raw[:,1]/com[:,1]).max():.1%}), ww {raw[:,2].max():.4f} "
          f"({(raw[:,2]/com[:,2]).max():.1%}), -uv {raw[:,3].max():.4f} ({(raw[:,3]/com[:,3]).max():.1%}); "
          f"after the noise allowance: normal {max(rel.max(), 0):.1%} (limit 2%), -uv {max(diff[:,3].max(), 0):.4f} (limit 0.004): {'PASS' if c2 else 'FAIL'}")
    if not c2:
        bad = [f"{xi:.2f}" for xi, r, d in zip(x, rel, diff) if r.max() > 0.02 or d[3] > 0.004]
        print("   stations outside the limit: " + " ".join(bad))
    d3 = (np.abs(mf - mb) - 3 * np.sqrt(sb**2 + sf**2)) / mb
    c3 = bool(d3.max() < 0.02)
    ok &= c3
    print(f"3. half step: largest raw change {np.max(np.abs(mf - mb) / mb):.1%}, after the noise allowance {max(d3.max(), 0):.1%} (limit 2%): {'PASS' if c3 else 'FAIL'}")
    errs_c = np.mean(np.abs(com / meas - 1), 0); errs_p = np.mean(np.abs(mb / meas - 1), 0)
    c4 = bool(np.all(errs_p <= 0.15) and np.all(np.abs(errs_p - errs_c) <= 0.015))
    i0, i1, i2 = (int(np.argmin(np.abs(x - v))) for v in (0.85, 5.07, 9.30))
    for label, a, b in (("destabilising bend", i0, i1), ("stabilising bend", i1, i2)):
        dm, dp, dc = meas[b, 3] - meas[a, 3], mb[b, 3] - mb[a, 3], com[b, 3] - com[a, 3]
        good = bool(dm * dp > 0 and 0.5 <= dp / dm <= 2.0)
        c4 &= good
        print(f"   change in -uv/q2 over the {label}: measured {dm:+.3f}, committed {dc:+.3f}, particles {dp:+.3f}: {'PASS' if good else 'FAIL'}")
    ok &= c4
    for n, a, b in zip(names, errs_c, errs_p):
        print(f"   {n}: mean absolute error against HOM28B, committed table {a:.1%}, particles {b:.1%}")
    print(f"4. same verdict under the LOOP12 criterion, errors within 1.5 points: {'PASS' if c4 else 'FAIL'}")
    print("VERDICT (criterion B): " + ("PASS, no discrepancy" if ok else "DISCREPANCY"))
    sys.exit(0 if ok else 1)
